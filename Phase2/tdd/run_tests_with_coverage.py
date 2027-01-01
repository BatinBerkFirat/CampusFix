"""Run the full regression suite with coverage.py via pytest-cov."""
from pathlib import Path
import subprocess
import sys

if __name__ == "__main__":
    raise SystemExit(subprocess.call(
        [sys.executable, "-m", "pytest", "--cov=thksolver",
         "--cov-report=term-missing", "-v"],
        cwd=Path(__file__).resolve().parent,
    ))
