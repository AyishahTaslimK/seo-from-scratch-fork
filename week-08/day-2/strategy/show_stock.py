# Given - shows what the owner says about each product, and what its page says. Invented.

from seolab import load_csv, load_json

if __name__ == "__main__":
    responses = load_json("week8/responses.json")
    for item in load_csv("week8/stock.csv"):
        r = responses[item["path"]]
        print(f"{item['path']}   owner: {item['state']} {item['replacement']}".rstrip())
        print(f"    status {r['status']} {r['location'] or ''}".rstrip())
        print(f"    page:   {r['text'] or '-'}\n    markup: {r['availability'] or '-'}")
