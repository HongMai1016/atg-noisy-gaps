"""Recreate the examples in isolation. Python 3.11+ and its standard library."""
from pathlib import Path
import csv
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent


def rows(path):
    with path.open(encoding="ascii", newline="") as source:
        return list(csv.reader(source))


def main():
    with TemporaryDirectory(prefix="atg-gaps-") as tmp:
        work = Path(tmp)
        for script, expected in (("recover.py", "recovery.txt"), ("verify.py", "run.txt")):
            shutil.copyfile(HERE / script, work / script)
            output = subprocess.check_output(
                [sys.executable, "-B", script], cwd=work, text=True, encoding="utf-8"
            )
            if output.splitlines() != (HERE / expected).read_text(encoding="ascii").splitlines():
                raise RuntimeError(f"{script} output differs from {expected}")
            print(f"PASS: {script} matches {expected}")
        data = rows(work / "examples.csv")
        if len(data) != 31 or data != rows(HERE / "examples.csv"):
            raise RuntimeError("Unexpected scale test table")
        print("PASS: all 30 rows match examples.csv")


if __name__ == "__main__":
    main()
