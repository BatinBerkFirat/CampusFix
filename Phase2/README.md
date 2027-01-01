# ThkSolver — CENG 497 Phase 2 Deliverables

**Course:** CENG 497 – Software Engineering Principles  
**Project:** ThkSolver — Campus Facility Issue Reporting & Tracking System  
**Architecture / Design Pattern:** Layered Architecture / Repository Pattern  
**Implementation Stack:** Python 3.11, `pytest`, SQLite, Accessible HTML5/CSS3  
**Historical Baseline Tag:** `v2.3.0-phase2` (review tag proposed after approval)

---

## Submission Contents (CENG 497 Section 6 Compliance)

| Path | Description |
| --- | --- |
| `report.pdf` | Complete 20-page academic Phase 2 report (within the 20-page ceiling), covering C4 Levels 1–3, UML Class Diagram, SOLID analysis, Repository Pattern, final RBAC UI screens, 1-page User Help Guide, Test Plan & RTM, 4-cycle TDD evidence, Checklist Document Inspection, Privacy by Design, Maintenance/CM/Rollback plan, Team Contributions, 1-page Reflection & Open Risks, References, and AI Disclosure. |
| `tdd/` | Runnable Python 3.11 source (`src/thksolver/`), 36 automated unit & SQLite integration tests (`tests/`), verbatim final test output (`final_test_output.txt`), genuine RED→GREEN→REFACTOR execution logs (`tdd_cycles_evidence.txt`), and `README.txt` with exact execution commands. |
| `diagrams/` | Vector `.svg` and editable Draw.io `.drawio` source files for C4 Context, C4 Container, C4 Component, UML Design Class Diagram, Issue State Machine, and Change Control / Git Workflow. |
| `prototype/` | Interactive WCAG-oriented HTML5/CSS3 prototype (`index.html`) covering all 6 RBAC-isolated screens (including live PC/mobile camera capture, desktop fallback, and Department Admin Maintenance Reports) plus exported PNG captures (`screens/*.png`). |

---

## Running the Automated TDD & Integration Suite (Single Command)

```bash
cd tdd
python -m pytest --cov=thksolver --cov-report=term-missing -v
```

Or with `pytest-cov` inside a virtual environment (see `tdd/README.txt`):

```bash
pytest -v --no-header --cov=thksolver --cov-report=term-missing
```

Expected result: **36 passed** (30 unit tests + 6 SQLite/In-Memory integration tests) and **99% statement coverage** across `src/thksolver/` (100% on `validation.py`).

---

## Running the Interactive UI Prototype (with PC / Mobile Live Camera)

Browsers restrict `navigator.mediaDevices.getUserMedia` to secure contexts (`https://` or `http://localhost`). To test live PC webcam capture (in addition to the desktop file-upload fallback), start a local HTTP server from this directory:

```bash
python -m http.server 8000
```

Then open: **http://localhost:8000/prototype/index.html**

*(Opening `prototype/index.html` directly via `file://` still works for all screens and displays a helpful secure-context notice directing you to `localhost` or the **Upload File (Fallback)** option.)*

---

## Team Members

| Member | Student Number | Primary Phase 2 Responsibilities |
| --- | --- | --- |
| Batın Berk Fırat | 220444047 | Section 1 (Layered Architecture, NFR & Component Decisions), Section 2 (Class Mapping, SOLID & Repository Pattern), Section 6 (Checklist Inspection, Quality & Privacy by Design), Section 7 (Maintenance, CM & Rollback) |
| Zeynep Bahar Arık | 220444080 | Section 3 (Accessible UI Prototype, Live Camera Capture, RBAC, WCAG AA Evidence & 1-Page Help) |
| Zeynep Naz Yüksel | 220444021 | Section 5 (Python TDD Core, 36 pytest Tests & 99% Coverage, SQLite Repo), Section 4.1 (Test Levels) |
| Pınar Çilek | 230444081 | System & Architecture Diagrams (C4 L1–L3, UML Class Diagram, Issue State Machine, Change Control Workflow), Section 4.2–4.3 (Test Cases & RTM); AI-assisted follow-up revision coordination |

---

## Pre-Submission Note

Before uploading to Microsoft Teams, verify that your submission archive filename matches your registered Teams team name (`<TeamName>_Phase2.zip`; currently packaged as `ThkSolver_Phase2.zip`) and that Section 3.2 and Section 8.1 remain aligned with your submitted Phase 1 report.

Follow-up verification: 36 tests passed; 99% statement coverage (coverage.py, rounded). Real SMTP/OIDC integration, server-side photo-byte validation, production concurrency, and full accessibility review remain planned. See the report AI disclosure and unedited test evidence. The proposed Git workflow is not the current branch topology. Team approval is required before submission.
