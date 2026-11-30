"""Day-zero check. Run it with:  python3 check_setup.py

Every line should say OK. If one says FAIL, it tells you what to do. The last check is
always your baseline.
"""

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent.resolve()
GREEN, RED, DIM, OFF = "\033[32m", "\033[31m", "\033[2m", "\033[0m"
results = []


def check(name, ok, fix=""):
    results.append(ok)
    print(f"  {GREEN + 'OK  ' if ok else RED + 'FAIL'}{OFF}  {name}")
    if not ok and fix:
        print(f"        {DIM}-> {fix}{OFF}")


def can_import(module):
    try:
        __import__(module)
        return True
    except ImportError:
        return False


def main():
    print("\nChecking your setup\n" + "-" * 46)
    v = sys.version_info
    check(f"Python {v.major}.{v.minor}.{v.micro}", (v.major, v.minor) >= (3, 12),
          "Install Python 3.12 or newer. See SETUP.md, step 1.")
    check("Virtual environment is active", sys.prefix != sys.base_prefix,
          "Run:  source .venv/bin/activate")
    for module in ("pytest", "bs4", "httpx"):
        check(f"{module} is installed", can_import(module), "Run:  pip install -r requirements.txt")
    installed = subprocess.run([sys.executable, "-c", "import seolab"], cwd=ROOT.parent,
                               capture_output=True).returncode == 0
    check("seolab can be imported from any folder", installed, "Run:  pip install -e .")
    check("git is installed", shutil.which("git") is not None, "Install git, then run this again.")
    baseline = ROOT / "logs" / "baseline.md"
    check("Your baseline is written (logs/baseline.md)",
          baseline.exists() and "_(" not in baseline.read_text(encoding="utf-8"),
          "Run the advisor (ai/advisor.md), and copy its answers into logs/baseline.md.")
    print("-" * 46)
    failed = results.count(False)
    if failed:
        print(f"\n{RED}{failed} check(s) failed.{OFF} Fix them, then run this again.\n")
        return 1
    print(f"\n{GREEN}All checks passed.{OFF} Next: open week-01/README.md\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
