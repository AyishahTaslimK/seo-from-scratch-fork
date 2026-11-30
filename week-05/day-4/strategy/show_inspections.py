# Given - prints six invented inspection results. Their reasons are names that Search
# Console uses. The layout is the course's own, not a copy of Search Console's.

from seolab import load_json

if __name__ == "__main__":
    for item in load_json("week5/inspections.json"):
        print(item["page"])
        for key in ("indexed", "reason", "last_crawl", "your_canonical", "google_canonical"):
            print(f"    {key.replace('_', ' '):18}{item[key]}")
