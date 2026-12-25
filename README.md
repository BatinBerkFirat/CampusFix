# CampusFix — CENG 497 Team Project (Phase 1 & Phase 2)

**Course:** CENG 497 – Software Engineering Principles  
**Team Name:** `CampusFix`  
**Project Topic:** Campus Facility Issue Reporting & Tracking System  
**Development Model:** Incremental Development  
**Baseline Tags:** `v1.0.0-phase1` (Phase 1) · `v2.3.0-phase2` (Phase 2)

---

## Team Registration Summary (Teams — Week 11)

| Team Member | Student Number | Phase 1 Lead Areas | Phase 2 Lead Areas |
| --- | --- | --- | --- |
| **Batın Berk Fırat** | `220444047` | Scope & Stakeholders, Process Model, Risk Register, Context Model | Software Architecture (C4 L1–L3), Quality & Privacy by Design, Maintenance Plan |
| **Zeynep Bahar Arık** | `220444080` | Requirements (`F1–F6`, `N1–N4`), Structured Spec, 5-Check Validation | Design Class Diagram, SOLID, Repository Pattern, Checklist Inspection |
| **Zeynep Naz Yüksel** | `220444021` | Use Case, Sequence, Domain Class & State Models, Iteration Tracking | Python TDD (4 Cycles, 24 Tests, 94.4% Coverage), SQLite Repo, CM & Rollback |
| **Pınar Çilek** | `230444081` | Phase 1 Wireframe Prototype, External Usability Evaluation & Revisions | WCAG AA Final Prototype (Live Camera, RBAC, Audit Log), 1-Page Help, Test Cases & RTM |

---

## Repository & Submission Structure

| Path | Description |
| --- | --- |
| `CampusFix_Phase1.zip` | Ready-to-upload Teams submission archive for **Phase 1 (40 pts)**: `report.pdf` (≤ 15 pages), `prototype/` (Phase 1 wireframe + PNG captures), `diagrams/` (5 `.svg` + 5 `.mmd`), and `README.md`. |
| `CampusFix_Phase2.zip` | Ready-to-upload Teams submission archive for **Phase 2 (60 pts)**: `report.pdf` (20 pages), `prototype/` (final WCAG AA interactive portal + 6 PNGs), `diagrams/` (6 `.svg` + 6 `.mmd`), `tdd/` (Python 3.11 + 24 pytest tests + 94.4% coverage + `README.txt`), and `README.md`. |
| `Phase1/` | Full working directory for Phase 1 deliverables. |
| `Phase2/` | Full working directory for Phase 2 deliverables. |

---

## Quick Verification Commands

### Run Phase 2 Automated TDD & Coverage Suite
```bash
cd Phase2/tdd
python run_tests_with_coverage.py
```
Expected result: **24 passed** and **94.4% statement coverage** across `src/campusfix/`.

### Preview Interactive Prototypes Locally
```bash
python -m http.server 8000
```
- **Phase 1 Wireframe Prototype:** `http://localhost:8000/Phase1/prototype/index.html`
- **Phase 2 Final Prototype (with PC/Mobile Live Camera):** `http://localhost:8000/Phase2/prototype/index.html`
