"""Given - copy a few pages of a real site that you have written permission to work on.

    python3 -m seolab.live private/scope.json private/before
    python3 -m seolab.site_facts www.your-site.com --folder private/before

Week 12 only. It saves the copy as a site folder, so every tool in this course can read it
offline. No test uses the network. Copy scope.json from week-12/day-1/README.md.

It is careful on purpose:
  - it needs a recorded permission, and never fetches anything outside your list, except
    the home page, robots.txt, and the sitemap that robots.txt names
  - https only, one host, 30 URLs at most, and no query strings
  - it obeys robots.txt, says who it is, and waits 2 seconds between requests
  - it never logs in, sends cookies, runs JavaScript or follows a redirect
  - it reads 2 MB of each page at most, and only saves HTML
  - it stops if robots.txt cannot be read, or if the server says 429 or 5xx
  - it only writes to a new folder inside private/, which git ignores

It saves what the server sends. That is not always what Google sees after JavaScript runs,
so check that by hand. The copy has only the pages on your list, so "no page links here" means
"none of these pages".
"""

import json
import sys
import time
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path
from urllib.parse import urljoin, urlsplit

from seolab.robots import allowed

NAME = "SEOFromScratchStudent"
USER_AGENT = f"{NAME}/1.0 (course project; works only with the site owner's permission)"
MAX_URLS, MAX_BYTES, DELAY = 30, 2_000_000, 2.0


class Stop(Exception):
    """Something means that we must not continue."""


def read_scope(scope, today=None):
    """(host, paths) from a scope, or Stop. The home page is always first."""
    today = today or date.today()
    if not isinstance(scope, dict):
        raise Stop("scope.json must be one object, as in week 12, day 1")
    permission = scope.get("permission")
    permission = permission if isinstance(permission, dict) else {}
    for name in ("given_by", "date", "covers"):
        value = permission.get(name)
        if not isinstance(value, str) or not value.strip() or "REPLACE" in value:
            raise Stop(f"write down the permission first: {name!r} is missing")
    try:
        given = date.fromisoformat(permission["date"])
    except ValueError:
        raise Stop("write the permission's date as YYYY-MM-DD") from None
    if given > today:
        raise Stop("the permission's date is in the future")
    site = urlsplit(str(scope.get("site", "")))
    host = (site.netloc or "").lower()
    if site.scheme != "https" or not host or site.netloc.lower() != site.hostname or "." not in host:
        raise Stop("'site' must look like https://www.your-site.com, with no port or sign-in")
    urls = scope.get("urls")
    if not isinstance(urls, list) or not urls or not all(isinstance(u, str) for u in urls):
        raise Stop("'urls' must be a list of the pages to copy")
    paths = ["/"]
    for url in urls:
        parts = urlsplit(urljoin(f"https://{host}/", url))
        if parts.scheme != "https" or parts.netloc.lower() != host:
            raise Stop(f"{url} is not on https://{host}")
        if parts.query or parts.fragment:
            raise Stop(f"{url} has a query string or a fragment, so it cannot be copied safely")
        path = parts.path or "/"
        if "\\" in path or ".." in path.split("/") or "//" in path or path in ("/robots.txt", "/sitemap.xml", "/_server.json"):
            raise Stop(f"{url} cannot be copied")
        if path not in paths:
            paths.append(path)
    if len(paths) > MAX_URLS:
        raise Stop(f"choose {MAX_URLS} URLs or fewer, including the home page. You have {len(paths)}")
    return host, paths


def get(client, url, sleep):
    """(status, headers, text) for one URL. Never follows a redirect. Stops if the server is in trouble."""
    import httpx

    sleep(DELAY)
    body = b""
    try:
        with client.stream("GET", url, headers={"User-Agent": USER_AGENT}, follow_redirects=False) as response:
            for chunk in response.iter_bytes():
                body += chunk
                if len(body) >= MAX_BYTES:
                    body = body[:MAX_BYTES]
                    break
            status, headers, encoding = response.status_code, response.headers, response.encoding or "utf-8"
    except httpx.HTTPError as problem:
        raise Stop(f"could not fetch {url} ({type(problem).__name__})") from None
    if status == 429 or status >= 500:
        raise Stop(f"{url} returned {status}. Stop for today, and tell the site's owner")
    try:
        return status, headers, body.decode(encoding, errors="replace")
    except LookupError:
        return status, headers, body.decode("utf-8", errors="replace")


def target_file(folder, path):
    name = path.strip("/") or "index"
    file = (folder / (name if "." in name.rsplit("/", 1)[-1] else name + ".html")).resolve()
    return file if file.is_relative_to(folder.resolve()) else None


def copy_sitemap(client, host, robots, paths, folder, sleep):
    """Save the entries for our pages from the first sitemap in robots.txt that we can read."""
    for line in robots.splitlines():
        if not line.lower().startswith("sitemap:"):
            continue
        url = line.split(":", 1)[1].strip()
        parts = urlsplit(url)
        if parts.scheme != "https" or parts.netloc.lower() != host or parts.query or not allowed(robots, NAME, parts.path):
            continue
        status, _, text = get(client, url, sleep)
        try:
            root = ET.fromstring(text) if status == 200 else None
        except ET.ParseError:
            root = None
        if root is None or not root.tag.endswith("urlset"):
            return "could not read the sitemap (an index file, or not XML), so check it by hand"
        listed = {(e.text or "").strip() for e in root.iter() if e.tag.endswith("}loc")}
        kept = [f"https://{host}{p}" for p in paths if f"https://{host}{p}" in listed]
        (folder / "sitemap.xml").write_text(
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            + "".join(f"<url><loc>{u.replace('&', '&amp;')}</loc></url>" for u in kept) + "</urlset>\n", encoding="utf-8")
        return f"{len(kept)} of your pages are in the sitemap"
    return "robots.txt names no sitemap that we can read on this host"


def copy_site(scope, out, client=None, sleep=time.sleep, root=None):
    """Copy the pages in scope to the folder out. Returns lines that say what happened."""
    host, paths = read_scope(scope)
    private, out = (Path(root or ".") / "private").resolve(), Path(out).resolve()
    if out == private or not out.is_relative_to(private):
        raise Stop("the output folder must be inside private/, which git ignores")
    if out.exists():
        raise Stop(f"{out.name} already exists. Use a new folder, so that you keep the old copy")
    import httpx

    own = client is None
    client = client or httpx.Client(timeout=20)
    try:
        status, _, text = get(client, f"https://{host}/robots.txt", sleep)
        if 300 <= status < 400:
            raise Stop("robots.txt redirects. Use the host where the site really lives, such as the www one")
        robots = text if status == 200 else ""
        folder = out / host
        folder.mkdir(parents=True)
        server = {"redirects": {}, "status": {}, "headers": {}, "fetched": []}
        lines = []
        try:
            if status == 200:
                (folder / "robots.txt").write_text(robots, encoding="utf-8")
            for path in paths:
                url = f"https://{host}{path}"
                if not allowed(robots, NAME, path):
                    server["fetched"].append(path)  # a real crawler may be blocked too, and the bench checks that
                    lines.append(f"not fetched: robots.txt blocks {path}")
                    continue
                status, headers, text = get(client, url, sleep)
                tag = ", ".join(headers.get_list("x-robots-tag"))
                if tag:
                    server["headers"][path] = {"x-robots-tag": tag}
                if 300 <= status < 400 and headers.get("location"):
                    server["redirects"][path] = [status, urljoin(url, headers["location"])]
                elif status != 200:
                    server["status"][path] = status
                elif "html" not in headers.get("content-type", "").lower():
                    lines.append(f"not saved: {path} is not an HTML page")
                    continue
                else:
                    file = target_file(folder, path)
                    if file is None or file.exists():
                        lines.append(f"not saved: {path} needs the same file as another page")
                        continue
                    try:
                        file.parent.mkdir(parents=True, exist_ok=True)
                        file.write_text(text, encoding="utf-8")
                    except OSError:
                        lines.append(f"not saved: {path} does not fit with the other pages' names")
                        continue
                server["fetched"].append(path)
                lines.append(f"{status}  {path}")
            lines.append(copy_sitemap(client, host, robots, paths, folder, sleep))
        finally:
            # Write this even after a stop, so that missing pages never look like 404s.
            (folder / "_server.json").write_text(json.dumps(server, indent=2) + "\n", encoding="utf-8")
        return lines
    finally:
        if own:
            client.close()


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if len(argv) != 2:
        print("usage: python3 -m seolab.live private/scope.json private/NEW_FOLDER")
        return 2
    try:
        scope = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
        host, paths = read_scope(scope)
        print(f"Copying {len(paths)} URLs from {host}, about {len(paths) * DELAY:.0f} seconds or more.")
        print("\n".join(copy_site(scope, argv[1])))
    except (OSError, json.JSONDecodeError, Stop) as problem:
        print(f"Stopped: {problem}")
        return 1
    print(f"\nSaved in {argv[1]}. It may be private, so never commit it or paste it into an AI chat.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
