"""Type-check the Python code with mypy (strict, configured in pyproject.toml).

mypy names a file's module after its package path. The problem folders (`0001-two-sum`, ...)
are not valid package names, so every `problems/**/solution.py` would be the same top-level
module `solution` and mypy refuses to check them together. This script checks the package and
tests in one run, then each solution file on its own run, all in one process.

Usage (from anywhere): python python/tools/typecheck.py
"""

import os
import sys
from pathlib import Path

from mypy import api

ROOT = Path(__file__).resolve().parents[2]


def main() -> int:
    os.chdir(ROOT)  # so mypy picks up pyproject.toml and paths stay relative
    solutions = sorted(
        p.relative_to(ROOT).as_posix() for p in ROOT.glob("problems/*/*/solution.py")
    )
    runs = [[], *([path] for path in solutions)]  # [] = the `files` list from pyproject.toml

    failed = 0
    for args in runs:
        stdout, stderr, status = api.run(args)
        if status != 0:
            failed += 1
            sys.stdout.write(stdout)
            sys.stderr.write(stderr)

    print(f"mypy: package and tests + {len(solutions)} solution files, {failed} run(s) failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
