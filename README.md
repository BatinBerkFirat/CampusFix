# ThkSolver — CENG 497 Team Project (Phase 1 & Phase 2)

**Course:** CENG 497 – Software Engineering Principles  
**Team Name:** `ThkSolver`  
**Project Topic:** Campus Facility Issue Reporting & Tracking System  
**Development Model:** Incremental Development  
**Version scheme:** Proposed Phase 1 baseline `v1.0.0-phase1`; existing historical tag `v2.3.0-phase2`; proposed review release `v2.3.1-phase2` after approval.

---

## Team Registration Summary (Teams — Week 11)

| Team Member | Student Number | Phase 1 Lead Areas | Phase 2 Lead Areas |
| --- | --- | --- | --- |
| **Batın Berk Fırat** | `220444047` | Scope & Stakeholders, Process Model & Iteration Plan, Risk Register | Software Architecture (Layered Arch, NFR & Component Decisions), Software Design (SOLID & Repository Pattern), Checklist Inspection, Quality & Privacy by Design, Maintenance, CM & Rollback |
| **Zeynep Bahar Arık** | `220444080` | Requirements (`F1–F7`, `N1–N4`), Structured Spec, Assumptions & Constraints, 5-Check Validation | WCAG AA Final Prototype (Live Camera, RBAC), Accessibility Evidence & 1-Page User Help |
| **Zeynep Naz Yüksel** | `220444021` | Phase 1 Wireframe Prototype, External Usability Evaluation & Revisions | Python TDD Core (4 historical + review cycles and follow-up regressions, 36 Tests, 99% Coverage), SQLite Repo, Test Levels |
| **Pınar Çilek** | `230444081` | System Models & Diagrams (Context, Use Case, Sequence, State & Domain Class) | System & Architecture Diagrams (C4 L1–L3, UML Class, State Machine & Change Control Workflow), Test Cases & RTM; coordinated AI-assisted follow-up code, tests and report revisions |

---

## Repository & Submission Structure

| Path | Description |
| --- | --- |
| `ThkSolver_Phase1.zip` | Ready-to-upload Teams submission archive for **Phase 1 (40 pts)**: `report.pdf` (≤ 15 pages), `prototype/` (Phase 1 wireframe + PNG captures), `diagrams/` (5 `.svg` + 5 `.drawio`), and `README.md`. |
| `ThkSolver_Phase2.zip` | Ready-to-upload Teams submission archive for **Phase 2 (60 pts)**: `report.pdf` (20 pages), `prototype/` (final WCAG AA interactive portal + 6 PNGs), `diagrams/` (6 `.svg` + 6 `.drawio`), `tdd/` (Python 3.11 + 36 pytest tests + 99% coverage + `README.txt`), and `README.md`. |
| `Phase1/` | Full working directory for Phase 1 deliverables. |
| `Phase2/` | Full working directory for Phase 2 deliverables. |

---

## Quick Verification Commands

### Run Phase 2 Automated TDD & Coverage Suite
```bash
cd Phase2/tdd
python -m pytest --cov=thksolver --cov-report=term-missing -v
```
Expected result: **36 passed** and **99% statement coverage** across `src/thksolver/`.

### Preview Interactive Prototypes Locally
```bash
python -m http.server 8000
```
- **Phase 1 Wireframe Prototype:** `http://localhost:8000/Phase1/prototype/index.html`
- **Phase 2 Final Prototype (with PC/Mobile Live Camera):** `http://localhost:8000/Phase2/prototype/index.html`

Follow-up verification: 36 tests passed; 99% statement coverage (coverage.py, rounded). Real SMTP/OIDC integration, server-side photo-byte validation, production concurrency, and full accessibility review remain planned. See the report AI disclosure and unedited test evidence. The proposed Git workflow is not the current branch topology. Team approval is required before submission.
