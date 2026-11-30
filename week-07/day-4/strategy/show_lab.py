# Given - prints the invented lab runs. Times are in milliseconds from the start.

from seolab import load_json

if __name__ == "__main__":
    print(f"{'template':10}{'run':7}{'largest':9}{'ttfb':>6}{'load starts':>13}{'load ends':>11}{'lcp':>6}")
    for r in load_json("week7/lab.json"):
        print(f"{r['template']:10}{r['run']:7}{r['element']:9}{r['ttfb']:>6}{r['load_start'] or '-':>13}"
              f"{r['load_end'] or '-':>11}{r['lcp']:>6}")
