"""Runs the full ThkSolver pytest suite and prints a genuine statement-coverage report.

Uses Python's standard-library `trace` and `dis` modules so coverage works out-of-the-box
even in offline environments without `pytest-cov`. If `pytest-cov` is installed, you may
equivalently run: `pytest --cov=thksolver --cov-report=term-missing`.
"""
from __future__ import annotations

import dis
from pathlib import Path
import sys
import trace
import types
import pytest

TDD_DIR = Path(__file__).resolve().parent
SRC_DIR = TDD_DIR / "src"
PKG_DIR = SRC_DIR / "thksolver"


def _executable_lines(py_file: Path) -> set[int]:
    source = py_file.read_text(encoding="utf-8")
    code = compile(source, str(py_file), "exec")
    lines: set[int] = set()

    def walk(co: types.CodeType) -> None:
        for _, lineno in dis.findlinestarts(co):
            if lineno is not None and lineno > 0:
                lines.add(lineno)
        for const in co.co_consts:
            if isinstance(const, types.CodeType):
                walk(const)

    walk(code)
    return lines


def _format_ranges(lines: list[int]) -> str:
    if not lines:
        return ""
    ranges: list[str] = []
    start = prev = lines[0]
    for ln in lines[1:]:
        if ln == prev + 1:
            prev = ln
        else:
            ranges.append(f"{start}" if start == prev else f"{start}-{prev}")
            start = prev = ln
    ranges.append(f"{start}" if start == prev else f"{start}-{prev}")
    return ", ".join(ranges)


def main() -> int:
    if str(SRC_DIR) not in sys.path:
        sys.path.insert(0, str(SRC_DIR))

    # Pre-import package modules outside trace? No — clear cached thksolver modules
    # so module-level definitions (classes, dataclasses, enums) are also traced accurately.
    for name in list(sys.modules):
        if name == "thksolver" or name.startswith("thksolver."):
            del sys.modules[name]

    tracer = trace.Trace(count=True, trace=False)
    exit_code = tracer.runfunc(pytest.main, ["-v", "--no-header"])
    results = tracer.results()

    executed_by_file: dict[Path, set[int]] = {}
    for (filename, lineno), count in results.counts.items():
        if count > 0:
            p = Path(filename).resolve()
            executed_by_file.setdefault(p, set()).add(lineno)

    print("\n---------- coverage: thksolver (stdlib trace, term-missing) ----------")
    print(f"{'Name':<44} {'Stmts':>6} {'Miss':>6} {'Cover':>7}   Missing")
    print("-" * 78)

    total_stmts = 0
    total_miss = 0
    for py_file in sorted(PKG_DIR.rglob("*.py")):
        resolved = py_file.resolve()
        exec_lines = _executable_lines(resolved)
        hit_lines = executed_by_file.get(resolved, set()) & exec_lines
        missing = sorted(exec_lines - hit_lines)
        stmts = len(exec_lines)
        miss = len(missing)
        pct = 100.0 if stmts == 0 else (stmts - miss) / stmts * 100.0
        total_stmts += stmts
        total_miss += miss
        rel = py_file.relative_to(TDD_DIR).as_posix()
        print(f"{rel:<44} {stmts:>6} {miss:>6} {pct:>6.0f}%   {_format_ranges(missing)}")

    total_pct = 100.0 if total_stmts == 0 else (total_stmts - total_miss) / total_stmts * 100.0
    print("-" * 78)
    print(f"{'TOTAL':<44} {total_stmts:>6} {total_miss:>6} {total_pct:>6.1f}%")
    return int(exit_code)


if __name__ == "__main__":
    raise SystemExit(main())
