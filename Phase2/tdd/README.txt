ThkSolver — Phase 2 TDD & Integration Test Guide (Python + pytest)
=================================================================

Course: CENG 497 — Software Engineering Principles
Scope: Role-based issue lifecycle, safety-hazard escalation, photo metadata
validation, queues, notification failure handling and atomic persistence.

1. Setup
--------
Python 3.11 or newer (latest verification: Python 3.12.16).
Open a terminal inside Phase2/tdd/.

Windows PowerShell:
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt

macOS / Linux:
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

2. Run all automated tests and statement coverage
-------------------------------------------------
    python run_tests_with_coverage.py

Equivalent command:
    python -m pytest --cov=thksolver --cov-report=term-missing -v

Tests only:
    python -m pytest -v

Expected: 36 passing tests (30 unit, 6 integration), 99% rounded statement
coverage across src/thksolver/; 100% on models, validation, notification
port and in-memory repositories. Source: actual final_test_output.txt.
Coverage requires pytest-cov; it is not the historical stdlib trace metric.

3. Evidence and directory overview
----------------------------------
- src/thksolver/: domain models, repository interfaces and implementations,
  IssueService, IssueValidator and NotificationService.
- tests/: original tests, first review tests and test_followup_review.py.
- tdd_cycles_evidence.txt: historical cycle record; original dates and
  independent team authorship require team confirmation.
- baseline_final_test_output.txt: historical 24-test/trace result.
- review_red_output.txt and review_cycle*_*.txt: previous review runs.
- review1_final_test_output.txt: prior verbatim 29-test coverage run.
- followup_red_output.txt: six failures, one already passing, before fixes.
- followup_green_output.txt: seven passed after fixes.
- final_test_output.txt: full final suite and coverage output, unedited.
- browser_review.py / browser_review_output.txt: optional Chromium checks
  for photo re-encoding, assignment and department isolation. Install
  playwright and Pillow separately, then run playwright install chromium
  and python browser_review.py (or set CHROMIUM_PATH).

4. Follow-up behavior and limits
--------------------------------
- Facilities staff may list OPEN tickets; active technicians may list
  their own unfinished assigned tickets. Both queues sort critical first.
- A post-save notifier exception is logged and saved state returned.
  Delivery is best-effort; durable retries/outbox are not implemented.
- PhotoAttachment defaults to exif_stripped=False; only explicit True is
  accepted by the metadata validator. Real server-side verification of
  sanitized image bytes/storage is planned.
- Production concurrency, OIDC, actual SMTP, physical camera and full
  accessibility/device audit remain planned.
- AI-assisted changes and execution are disclosed in Phase 2 report §8.3;
  original logs are retained. The full revision requires team review.
