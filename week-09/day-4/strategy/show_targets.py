# Given - shows each page that other sites link to and that may need a fix. Invented.

from seolab import load_csv

if __name__ == "__main__":
    for t in load_csv("week9/targets.csv"):
        if t["status"] != "200":
            print(f"{t['path']:26} status {t['status']}  goes to: {t['location'] or '-':18} "
                  f"owner says it was replaced by: {t['replacement'] or 'nothing'}")
