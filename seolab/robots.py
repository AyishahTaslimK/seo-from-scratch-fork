"""robots.txt, given: which rule decides whether a crawler may fetch a URL.

    from seolab.robots import allowed, deciding_rule
    allowed(text, "Googlebot", "/plants?sort=price")
    deciding_rule(text, "Googlebot", "/plants")      "disallow: /plants", or None

Follows Google's description: the longest matching rule wins, allow wins a tie, "*"
matches anything and a final "$" anchors the end.
https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec
"""

import re


def _groups(text):
    groups, agents, rules = [], [], []
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if ":" not in line:
            continue
        field, value = (part.strip() for part in line.split(":", 1))
        field = field.lower()
        if field == "user-agent":
            if rules:
                agents, rules = [], []
            if not agents:
                groups.append((agents, rules))
            agents.append(value.lower())
        elif field in ("allow", "disallow") and agents:
            rules.append((field, value))
    return groups


def _matches(pattern, path):
    anchored = pattern.endswith("$")
    body = ".*".join(re.escape(part) for part in pattern.rstrip("$").split("*"))
    return re.match(body + ("$" if anchored else ""), path) is not None


def deciding_rule(text, user_agent, path):
    """The rule that decides this path, as "allow: /x" or "disallow: /x". None if no rule matches."""
    if path == "/robots.txt":
        return None
    token = user_agent.split("/")[0].strip().lower()
    groups = _groups(text)
    mine = [rules for agents, rules in groups if token in agents] or \
           [rules for agents, rules in groups if "*" in agents]
    hits = [(len(p), kind == "allow", kind, p)
            for rules in mine for kind, p in rules if p and _matches(p, path)]
    if not hits:
        return None
    _, _, kind, pattern = max(hits)
    return f"{kind}: {pattern}"


def allowed(text, user_agent, path):
    rule = deciding_rule(text, user_agent, path)
    return rule is None or rule.startswith("allow")
