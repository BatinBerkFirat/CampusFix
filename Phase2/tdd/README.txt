ThkSolver — Phase 2 TDD & Integration Test Guide (Python + pytest)
==================================================================

Course: CENG 497 – Software Engineering Principles
Target Real-Risk Rule Implemented via TDD:
  Role-Based Issue Lifecycle, Safety-Hazard Escalation, Privacy EXIF Check
  & Atomic Validation (covering F1–F6, N1, N2, N4)

1. Required Environment
-----------------------
- Python 3.10 or higher (verified on Python 3.11.7)
- Dependencies listed in requirements.txt: pytest>=7.4.0, pytest-cov>=4.1.0

2. Virtual Environment (venv) & Dependency Setup
------------------------------------------------
Open a terminal inside this `tdd/` directory:

  [Windows PowerShell]
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    pip install -r requirements.txt

  [macOS / Linux]
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

3. Single-Command Test & Coverage Execution
-------------------------------------------
Run BOTH the 20 unit tests (tests/test_tdd_issue_lifecycle.py) AND the 4
SQLite/In-Memory integration tests (tests/test_repository_integration.py)
with statement coverage in a single command:

  Option A (with pytest-cov installed from requirements.txt):
    pytest -v --no-header --cov=thksolver --cov-report=term-missing

  Option B (zero extra coverage plugin required — uses Python stdlib trace):
    python -m pytest --cov=thksolver --cov-report=term-missing -v

  Option C (tests only, without coverage):
    pytest -v --no-header

4. Expected Output
------------------
- 29 passed (24 TDD lifecycle and review unit tests + 5 Repository Pattern integration tests)
- 98% total statement coverage across `src/thksolver/` (100% on validation,
  models, exceptions, repository ABCs, and notification port; archived verbatim
  in `final_test_output.txt`)

5. Directory Overview
---------------------
tdd/
  pytest.ini                           # Adds src/ to pythonpath
  requirements.txt                     # pytest & pytest-cov dependencies
  run_tests_with_coverage.py           # Offline-capable single-command test + coverage runner
  README.txt                           # This guide
  final_test_output.txt                # Verbatim 29/29 test + 98% coverage output
  tdd_cycles_evidence.txt              # Real RED -> GREEN -> REFACTOR outputs (Cycles 1-4)
  src/thksolver/
    models/                            # Domain entities, enums, and exceptions
    repositories/                      # IssueRepository & UserRepository ABCs + InMemory & SQLite
    services/                          # IssueService, IssueValidator, NotificationService
  tests/
    conftest.py                        # Shared synthetic role fixtures (zero personal data)
    test_tdd_issue_lifecycle.py        # 20 unit tests developed across 4 TDD cycles + EXIF/boundary checks
    test_repository_integration.py     # 4 integration & N2 latency tests (InMemory + SQLite)

REVIEW EVIDENCE
- 29 tests: 24 unit cases and 5 integration cases; 98% statement coverage
  (coverage.py, rounded). Historical 24-test result is retained in
  baseline_final_test_output.txt; its original trace metric is not comparable.
- review_red_output.txt: four tests initially failed, one passed.
- review_cycle{1,2,3}_{green,refactor}.txt: real focused execution logs.
- browser_review.py and browser_review_output.txt: optional Chromium
  regression checks for photo re-encoding, assignment and department isolation.
  Install playwright and Pillow separately; run playwright install chromium,
  then python browser_review.py (or set CHROMIUM_PATH).
- Full deployment, real device camera and screen-reader evaluation remain planned.
