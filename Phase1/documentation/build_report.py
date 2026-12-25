"""Generates Phase1/documentation/report.html with embedded SVGs and Phase 1 prototype screenshots."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIAGRAMS = ROOT / "diagrams"
DOCS = ROOT / "documentation"
DOCS.mkdir(parents=True, exist_ok=True)


def load_svg(name: str, extra_style: str = "") -> str:
    text = (DIAGRAMS / name).read_text(encoding="utf-8")
    style_attr = f' style="{extra_style}"' if extra_style else ""
    return text.replace("<svg ", f'<svg class="diagram-svg"{style_attr} ', 1)


ctx_svg = load_svg("context_model.svg", "max-height:92mm;")
uc_svg = load_svg("use_case_diagram.svg", "max-height:98mm;")
seq_svg = load_svg("sequence_report_issue.svg", "max-height:84mm;")
cls_svg = load_svg("domain_class_diagram.svg", "max-height:86mm;")
st_svg = load_svg("issue_state_diagram.svg", "max-height:46mm;")

HTML_CONTENT = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>CampusFix — Phase 1 Project Report (CENG 497)</title>
  <style>
    @page {{
      size: A4 portrait;
      margin: 13mm 13mm 14mm 13mm;
      @top-left {{
        content: "CENG 497 — CampusFix Phase 1 Report";
        font-family: "Segoe UI", Arial, sans-serif;
        font-size: 7.8pt;
        color: #64748b;
      }}
      @top-right {{
        content: "Version 1.0.0-phase1";
        font-family: "Segoe UI", Arial, sans-serif;
        font-size: 7.8pt;
        color: #64748b;
      }}
      @bottom-left {{
        content: "Campus Facility Issue Reporting System";
        font-family: "Segoe UI", Arial, sans-serif;
        font-size: 7.8pt;
        color: #64748b;
      }}
      @bottom-right {{
        content: "Page " counter(page) " of " counter(pages);
        font-family: "Segoe UI", Arial, sans-serif;
        font-size: 7.8pt;
        font-weight: 600;
        color: #334155;
      }}
    }}
    @page :first {{
      @top-left {{ content: none; }}
      @top-right {{ content: none; }}
      @bottom-left {{ content: none; }}
      @bottom-right {{ content: none; }}
    }}

    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: "Segoe UI", -apple-system, Arial, sans-serif;
      font-size: 8.75pt;
      line-height: 1.36;
      color: #1e293b;
      background: #ffffff;
    }}
    .cover {{
      height: 266mm;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      border-top: 8px solid #1d4ed8;
      padding-top: 10mm;
      page-break-after: always;
    }}
    .cover-head {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 18px;
      margin-bottom: 6px;
    }}
    .cover-logo {{ height: 34mm; width: auto; display: block; flex-shrink: 0; }}
    .cover-tag {{
      display: inline-block;
      background: #eff6ff;
      color: #1d4ed8;
      border: 1px solid #bfdbfe;
      padding: 4px 12px;
      border-radius: 999px;
      font-weight: 700;
      font-size: 8.8pt;
      letter-spacing: 0.04em;
      text-transform: uppercase;
    }}
    .cover h1 {{ font-size: 25pt; line-height: 1.15; color: #0f172a; margin: 12px 0 6px; }}
    .cover-sub {{ font-size: 12.5pt; color: #475569; margin: 0 0 12px; font-weight: 500; }}
    .cover-abstract {{
      background: #f8fafc;
      border-left: 4px solid #1d4ed8;
      padding: 10px 14px;
      border-radius: 0 6px 6px 0;
      font-size: 9pt;
      color: #334155;
      margin: 10px 0 14px;
    }}
    .cover-meta {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px 18px;
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      padding: 10px 14px;
      font-size: 8.8pt;
    }}
    h1.sec-title {{
      font-size: 13.4pt;
      color: #0f172a;
      border-bottom: 2px solid #1d4ed8;
      padding-bottom: 3.5px;
      margin: 0 0 5px;
      display: flex;
      justify-content: space-between;
      align-items: baseline;
    }}
    .owner-pill {{
      font-size: 7.6pt;
      font-weight: 600;
      color: #1e40af;
      background: #eff6ff;
      border: 1px solid #bfdbfe;
      padding: 2px 8px;
      border-radius: 999px;
      white-space: nowrap;
    }}
    h2 {{ font-size: 10.3pt; color: #0f4c81; margin: 8px 0 3.5px; page-break-after: avoid; }}
    h3 {{ font-size: 9.2pt; color: #1e293b; margin: 6px 0 3px; page-break-after: avoid; }}
    p {{ margin: 0 0 5px; text-align: justify; }}
    ul, ol {{ margin: 2px 0 5.5px; padding-left: 17px; }}
    li {{ margin-bottom: 2px; }}
    .page-break {{ page-break-before: always; }}
    .callout {{
      background: #f8fafc;
      border-left: 3.5px solid #1d4ed8;
      padding: 7px 11px;
      border-radius: 0 6px 6px 0;
      margin: 5px 0;
      font-size: 8.5pt;
      page-break-inside: avoid;
    }}
    .callout-warn {{ background: #fef2f2; border-left-color: #b91c1c; }}
    .callout-ok {{ background: #f0fdf4; border-left-color: #15803d; }}
    table {{ width: 100%; border-collapse: collapse; margin: 4px 0 6px; font-size: 7.75pt; }}
    tr {{ page-break-inside: avoid; }}
    th, td {{ border: 1px solid #cbd5e1; padding: 3.2px 5px; text-align: left; vertical-align: top; }}
    th {{ background: #f1f5f9; color: #0f172a; font-weight: 700; }}
    table.compact th, table.compact td {{ padding: 2.2px 4.2px; font-size: 7.2pt; line-height: 1.24; }}
    .toc-table td {{ border: none; border-bottom: 1px dotted #cbd5e1; padding: 1.8px 4px; font-size: 7.9pt; }}
    .toc-table td:last-child {{ text-align: right; color: #475569; font-weight: 600; width: 170px; }}
    .tag-must {{ display: inline-block; background: #fee2e2; color: #991b1b; padding: 1px 5px; border-radius: 4px; font-weight: 700; font-size: 7pt; }}
    .tag-should {{ display: inline-block; background: #fef3c7; color: #92400e; padding: 1px 5px; border-radius: 4px; font-weight: 700; font-size: 7pt; }}
    .tag-could {{ display: inline-block; background: #e0f2fe; color: #075985; padding: 1px 5px; border-radius: 4px; font-weight: 700; font-size: 7pt; }}
    .tag-track {{ display: inline-block; background: #fee2e2; color: #991b1b; padding: 1px 5px; border-radius: 4px; font-weight: 700; font-size: 7pt; }}
    figure {{
      margin: 4px 0 6px;
      padding: 4px;
      border: 1px solid #e2e8f0;
      border-radius: 6px;
      background: #ffffff;
      text-align: center;
      page-break-inside: avoid;
    }}
    .diagram-svg {{ width: 100%; height: auto; display: block; margin: 0 auto; }}
    figcaption {{ font-size: 7.6pt; color: #475569; margin-top: 3px; font-style: italic; }}
    code {{ font-family: Consolas, "Courier New", monospace; font-size: 7.9pt; background: #f1f5f9; padding: 0.5px 3px; border-radius: 3px; color: #0f172a; }}
    .screen-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin: 5px 0; }}
    .screen-card {{ border: 1px solid #cbd5e1; border-radius: 6px; padding: 4px; background: #ffffff; page-break-inside: avoid; }}
    .screen-card img {{ width: 100%; height: auto; border: 1px solid #e2e8f0; border-radius: 4px; display: block; }}
    .screen-cap {{ font-size: 7.5pt; color: #334155; margin-top: 3px; text-align: center; font-weight: 600; }}
    .two-col {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }}
  </style>
</head>
<body>

  <!-- ==================== PAGE 1: TITLE PAGE + TOC ==================== -->
  <section class="cover">
    <div>
      <div class="cover-head">
        <div>
          <span class="cover-tag">CENG 497 — Software Engineering Principles</span>
          <h1>CampusFix</h1>
          <div class="cover-sub">Campus Facility Issue Reporting &amp; Tracking System<br/>Phase 1 Project Report: Requirements, Risks, Models &amp; Prototype</div>
        </div>
        <img class="cover-logo" src="../prototype/assets/campusfix_logo_full.png" alt="CampusFix Logo" />
      </div>

      <div class="cover-abstract">
        <strong>Executive Summary:</strong> This Phase 1 report defines the engineering baseline for <strong>CampusFix</strong>, a focused university facility issue reporting and tracking system. It specifies system scope and stakeholders, justifies an Incremental Development process with an iteration plan, establishes numbered functional and measurable non-functional requirements (<code>F1–F6</code>, <code>F7</code>, <code>N1–N4</code>) including a structured specification of the riskiest rule, documents a five-check requirements validation, analyzes eight project/product risks, models the system with five UML/context diagrams, and evaluates a main-flow UI wireframe prototype with external campus participants.
      </div>

      <h2 style="margin-top:6px;">Team Members &amp; Phase 1 Section Ownership (Team Name: <code>CampusFix</code>)</h2>
      <table class="compact">
        <thead>
          <tr><th>Team Member</th><th>Student Number</th><th>Primary Phase 1 Responsibilities</th></tr>
        </thead>
        <tbody>
          <tr><td><strong>Batın Berk Fırat</strong></td><td><code>220444047</code></td><td>Section 1 (Scope &amp; Stakeholders), Section 2 (Process Model Justification), Section 5 (Risk Register), Section 6.1 (Context Model)</td></tr>
          <tr><td><strong>Zeynep Bahar Arık</strong></td><td><code>220444080</code></td><td>Section 3 (Requirements F1–F7 &amp; N1–N4, Structured Specification of Riskiest Rule), Section 4 (5-Check Requirements Validation)</td></tr>
          <tr><td><strong>Zeynep Naz Yüksel</strong></td><td><code>220444021</code></td><td>Section 2 (Iteration Tracking), Section 3.4 (Technical Feasibility Constraints), Section 6.2–6.5 (Use Case, Sequence, Domain Class &amp; State Models)</td></tr>
          <tr><td><strong>Pınar Çilek</strong></td><td><code>230444081</code></td><td>Section 7 (Phase 1 Main-Flow Wireframe Prototype, External 3-Role Usability Evaluation &amp; Prototype Revision Log)</td></tr>
        </tbody>
      </table>

      <h2 style="margin-top:8px;">Table of Contents</h2>
      <table class="toc-table">
        <tbody>
          <tr><td><strong>1. Scope and Stakeholders</strong> (1-Page Problem, Users, Indirect Stakeholders &amp; Out-of-Scope)</td><td>Batın Berk Fırat</td></tr>
          <tr><td><strong>2. Process Model &amp; Iteration Plan</strong> (Incremental Development Justification, Dates &amp; Owners)</td><td>Batın B. Fırat &amp; Zeynep N. Yüksel</td></tr>
          <tr><td><strong>3. Requirements &amp; Structured Specification</strong> (F1–F7, N1–N4, Riskiest Rule, Assumptions &amp; Constraints)</td><td>Zeynep Bahar Arık</td></tr>
          <tr><td><strong>4. Requirements Validation</strong> (5 Checks: Validity, Consistency, Completeness, Realism, Verifiability)</td><td>Zeynep Bahar Arık</td></tr>
          <tr><td><strong>5. Risk Register</strong> (8 Categorized Risks, Indicators &amp; Actively Tracked Risks Justification)</td><td>Batın Berk Fırat</td></tr>
          <tr><td><strong>6. System Models</strong> (Context, Use Case, Sequence, Domain Class &amp; Issue Lifecycle State Diagrams)</td><td>Batın B. Fırat &amp; Zeynep N. Yüksel</td></tr>
          <tr><td><strong>7. Main-Flow UI Prototype &amp; External Evaluation</strong> (Wireframes, 3-Role Evaluation &amp; Revisions)</td><td>Pınar Çilek</td></tr>
          <tr><td><strong>8. Team Contributions, References, External Assets &amp; AI Tool Disclosure</strong></td><td>All Members</td></tr>
        </tbody>
      </table>
    </div>

    <div class="cover-meta">
      <div><strong>Course:</strong> CENG 497 — Software Engineering Principles</div>
      <div><strong>Deliverable:</strong> Phase 1 Report &amp; Supporting ZIP (40 pts)</div>
      <div><strong>Team Name:</strong> CampusFix (4 Students)</div>
      <div><strong>Process Model:</strong> Incremental Development</div>
      <div><strong>System Scope:</strong> 4 Roles · Main Issue Reporting &amp; Repair Flow</div>
      <div><strong>Baseline Version:</strong> v1.0.0-phase1 — December 2026</div>
    </div>
  </section>

  <!-- ==================== PAGE 2: SECTION 1 SCOPE & STAKEHOLDERS (EXACTLY 1 PAGE) ==================== -->
  <section>
    <h1 class="sec-title">1. Scope and Stakeholders <span class="owner-pill">Responsible: Batın Berk Fırat (1 Page)</span></h1>

    <h2>1.1 The Problem Statement</h2>
    <p>Across university buildings, students and staff encounter broken facilities every day—leaking restroom taps, unresponsive classroom projectors, malfunctioning air conditioners, and exposed electrical outlets. Today, these problems are reported informally by phone, email, or word of mouth to department secretaries. Reporters receive no tracking identifier, Facilities Office staff lose duplicate or vague reports in email threads, technicians lack prioritized queues, and department administrators have no visibility into open backlogs or average repair times. <strong>CampusFix</strong> replaces ad-hoc communication with a structured, transparent, role-based reporting and lifecycle tracking web portal.</p>

    <h2>1.2 Direct System Users (4 In-Scope Roles)</h2>
    <table class="compact">
      <thead>
        <tr><th style="width:20%">User Role</th><th style="width:42%">Primary Goals in CampusFix</th><th style="width:38%">Usage Context &amp; Needs</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>Student / Staff</strong></td><td>Submit facility problems with building/room location, description, and optional photo; track current repair status of their own submissions.</td><td>Mobile phone inside classrooms/hallways or desktop computer; needs &lt; 30 s reporting flow and clear privacy protection.</td></tr>
        <tr><td><strong>Facilities Office Staff</strong></td><td>Review incoming reports, identify urgent safety hazards, and assign open tickets to active, domain-appropriate technicians.</td><td>Office desktop workstation; needs prioritized triage queue and protection against assigning inactive technicians.</td></tr>
        <tr><td><strong>Maintenance Technician</strong></td><td>Inspect strictly their own assigned repairs, transition tickets from <code>ASSIGNED</code> &rarr; <code>IN_PROGRESS</code> &rarr; <code>CLOSED</code>, and log repair notes.</td><td>Mobile device in campus corridors/labs; needs readable high-contrast status indicators and simple one-tap updates.</td></tr>
        <tr><td><strong>Department Administrator</strong></td><td>Monitor open vs. closed issues and average repair durations across their department without accessing private reporter details.</td><td>Periodic office review; needs aggregated counts, category breakdown, and reliable resolution-time metrics.</td></tr>
      </tbody>
    </table>

    <h2>1.3 Indirect Stakeholders (Do Not Use the System Directly)</h2>
    <div class="two-col">
      <ul>
        <li><strong>University Executive Management:</strong> Relies on quarterly maintenance efficiency summaries to allocate campus upkeep budgets.</li>
        <li><strong>Campus IT &amp; Identity Team:</strong> Operates the University Single Sign-On (OIDC/SSO) directory, SMTP relay, and secure photo storage.</li>
        <li><strong>Occupational Health &amp; Safety Office:</strong> Cares that electrical, gas, or structural hazards are escalated immediately and never silently closed.</li>
      </ul>
      <ul>
        <li><strong>Campus Community &amp; Visitors:</strong> Benefit indirectly from faster repairs and must be protected from accidental capture in uploaded photos.</li>
        <li><strong>External Equipment Vendors:</strong> Receive warranty/escalation tickets offline when internal technicians confirm hardware replacement is required.</li>
        <li><strong>Course Instructors &amp; Graders (CENG 497):</strong> Evaluate engineering rigor, traceability, and ethical design decisions across Phase 1 and Phase 2.</li>
      </ul>
    </div>

    <h2>1.4 System Boundary: In Scope vs. Explicitly Out of Scope</h2>
    <div class="callout">
      <div class="two-col">
        <div>
          <strong>In Scope (Focused Prototype &amp; Core Workflow):</strong>
          <ul style="margin:2px 0 0;">
            <li>Submitting facility issues (location, description, optional photo).</li>
            <li>Reporter tracking of personal submissions and status history.</li>
            <li>Facilities Office review and assignment to active technicians.</li>
            <li>Sequential technician status updates until verified closure.</li>
            <li>Department-level open-issue and average-repair-time reports.</li>
            <li>Role-based access control (RBAC) and photo privacy safeguards.</li>
          </ul>
        </div>
        <div>
          <strong>Explicitly Out of Scope (Deferred / Excluded):</strong>
          <ul style="margin:2px 0 0;">
            <li>Spare-parts inventory management, procurement, or invoicing.</li>
            <li>Technician payroll, shift scheduling, or HR timekeeping.</li>
            <li>Automated IoT building sensors or smart-meter integrations.</li>
            <li>Emergency life-safety dispatch (fire/medical calls remain 112/Security).</li>
            <li>Native iOS/Android binaries (responsive web app covers mobile).</li>
            <li>Public campus-wide issue feed (blocked to protect reporter privacy).</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <!-- ==================== PAGE 3: SECTION 2 PROCESS MODEL ==================== -->
  <section class="page-break">
    <h1 class="sec-title">2. Process Model &amp; Iteration Plan <span class="owner-pill">Responsible: Batın B. Fırat &amp; Zeynep N. Yüksel</span></h1>

    <h2>2.1 Chosen Process Model: Incremental Development</h2>
    <p>Our four-student team selected <strong>Incremental Development</strong> for CampusFix across the five-week CENG 497 project timeline (Weeks 11–16). Under this model, core requirements and system boundaries are established first in a shared baseline, and the system is delivered in small, verifiable vertical increments—starting with the highest-risk main reporting and lifecycle workflow before adding reporting statistics, accessibility refinements, and persistence adapters.</p>

    <h2>2.2 Why Incremental Development Fits Our Team and Timeline</h2>
    <ul>
      <li><strong>Matches Fixed Two-Phase Academic Milestones:</strong> Phase 1 (End of Week 13) requires a validated requirements baseline, risk register, models, and evaluated prototype; Phase 2 (Week 15 + 1 week) delivers verified architecture, design, TDD code, and maintenance plans. Incremental delivery produces reviewable artifacts at every weekly checkpoint rather than risking a late integration collapse as in a rigid Waterfall model.</li>
      <li><strong>Enables Parallel 4-Person Ownership:</strong> While Batın Berk Fırat and Zeynep Bahar Arık stabilize scope, risks, and validated requirements, Pınar Çilek can iterate on the UI prototype and gather external feedback, and Zeynep Naz Yüksel can synchronize UML models and prepare the Python/<code>pytest</code> TDD core.</li>
      <li><strong>Reduces Requirement &amp; Usability Risk Early:</strong> Evaluating the main-flow wireframe with three external campus roles during Phase 1 allows us to absorb usability and privacy feedback (such as optional photo clarity, explicit location prompts, and accessible status badges) directly into Phase 2 design without discarding completed code.</li>
      <li><strong>Avoids Unnecessary Overhead:</strong> Unlike heavyweight plan-driven methodologies or full Scrum ceremonies (daily standups, sprint velocity boards) that consume scarce student hours, lightweight weekly increments keep focus on engineering evidence and traceability.</li>
    </ul>

    <h2>2.3 Iteration Plan with Dates, Deliverables, and Owners</h2>
    <p>Table 1 defines our five time-boxed increments spanning registration (Week 11) through final Phase 2 delivery (Week 16), with explicit primary owners and verification checkpoints.</p>
    <table>
      <thead>
        <tr><th style="width:12%">Increment</th><th style="width:15%">Target Window</th><th style="width:35%">Core Engineering Deliverables</th><th style="width:20%">Primary Owner(s)</th><th style="width:18%">Exit / Verification Gate</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Inc. 1</strong><br/><em>Baseline &amp; Scope</em></td>
          <td>Week 11<br/>(Nov 23 – Nov 29)</td>
          <td>Team registration on Teams (<code>CampusFix</code>); 1-page Scope &amp; Stakeholders; Process Model selection; initial Risk Register (8 risks).</td>
          <td>Batın Berk Fırat<br/>Zeynep Naz Yüksel</td>
          <td>Teams registration confirmed; scope boundaries frozen by all 4 members.</td>
        </tr>
        <tr>
          <td><strong>Inc. 2</strong><br/><em>Reqs &amp; Models</em></td>
          <td>Week 12<br/>(Nov 30 – Dec 06)</td>
          <td>Numbered F1–F7 &amp; N1–N4 requirements; structured spec of riskiest rule; 5-check validation; Context, Use Case, Sequence, Domain Class &amp; State diagrams.</td>
          <td>Zeynep Bahar Arık<br/>Zeynep Naz Yüksel<br/>Batın Berk Fırat</td>
          <td>All 5 validation checks passed; 100% model-to-requirement consistency.</td>
        </tr>
        <tr>
          <td><strong>Inc. 3</strong><br/><em>Phase 1 Prototype &amp; Eval</em></td>
          <td>Week 13<br/>(Dec 07 – Dec 13)</td>
          <td>Interactive Phase 1 wireframe of main reporting flow; external evaluation with 3 non-team campus roles; v1.1 wireframe revisions; <strong>Phase 1 Report &amp; ZIP</strong>.</td>
          <td>Pınar Çilek<br/>All Members (review)</td>
          <td>3-role evaluation logged (role only); <code>CampusFix_Phase1.zip</code> (&le; 15 pp) submitted.</td>
        </tr>
        <tr>
          <td><strong>Inc. 4</strong><br/><em>Arch, Design &amp; TDD Core</em></td>
          <td>Week 14<br/>(Dec 14 – Dec 20)</td>
          <td>4-layer C4 diagrams (L1–L3); UML Design Class Diagram; SOLID &amp; Repository Pattern; Checklist inspection; Python TDD Cycles 1–4 + SQLite integration tests.</td>
          <td>Batın Berk Fırat<br/>Zeynep Bahar Arık<br/>Zeynep Naz Yüksel</td>
          <td>Class checklist defects fixed; 24/24 <code>pytest</code> tests green (&gt; 90% coverage).</td>
        </tr>
        <tr>
          <td><strong>Inc. 5</strong><br/><em>Final UI, Quality &amp; CM</em></td>
          <td>Weeks 15–16<br/>(Dec 21 – Dec 27)</td>
          <td>WCAG 2.1 AA final UI (live camera, RBAC, Admin Audit Log); 1-page User Help; RTM; Privacy by Design; Maintenance/CM/Rollback; <strong>Phase 2 Report &amp; ZIP</strong>.</td>
          <td>Pınar Çilek<br/>All Members (audit)</td>
          <td>Full rubric audit passed; <code>CampusFix_Phase2.zip</code> (&le; 20 pp) submitted.</td>
        </tr>
      </tbody>
    </table>

    <div class="callout callout-ok">
      <strong>Coordination Cadence:</strong> The team conducts one structured 45-minute weekly integration review every Sunday to inspect completed artifacts against requirements IDs (<code>F1–F6</code>, <code>N1–N4</code>), update tracked risk indicators, and verify Git branch merges before advancing to the next increment.
    </div>
  </section>

  <!-- ==================== PAGE 4: SECTION 3 REQUIREMENTS ==================== -->
  <section class="page-break">
    <h1 class="sec-title">3. Requirements Specification <span class="owner-pill">Responsible: Zeynep Bahar Arık</span></h1>

    <h2>3.1 Functional Requirements (F1–F7)</h2>
    <p>Table 2 specifies the numbered functional requirements using MoSCoW prioritization (<code>MUST</code>, <code>SHOULD</code>, <code>COULD</code>). Each requirement states its rationale, stakeholder source, and objective acceptance criterion.</p>
    <table class="compact">
      <thead>
        <tr><th style="width:5%">ID</th><th style="width:8%">Priority</th><th style="width:27%">Requirement Statement</th><th style="width:20%">Rationale</th><th style="width:13%">Source</th><th style="width:27%">Measurable Acceptance Criterion</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>F1</strong></td><td><span class="tag-must">MUST</span></td><td>Students and staff can submit a facility issue with a building/room location, category, and description.</td><td>Replaces informal email/phone reports with structured, uniquely tracked records.</td><td>Student / Staff; Project Brief</td><td>Valid input generates a unique ID (<code>CFX-*</code>) with status <code>OPEN</code>; empty location or description (&lt; 10 chars) is rejected with an error message.</td></tr>
        <tr><td><strong>F2</strong></td><td><span class="tag-should">SHOULD</span></td><td>Reporters can attach one optional photo when submitting a facility issue.</td><td>Visual evidence helps technicians diagnose problems and bring the right tools on the first visit.</td><td>Technician; Student / Staff</td><td>Submitting without a photo succeeds; optional JPEG/PNG/WebP &le; 5 MB is accepted (EXIF stripped); invalid MIME or &gt; 5 MB files are rejected.</td></tr>
        <tr><td><strong>F3</strong></td><td><span class="tag-must">MUST</span></td><td>Reporters can view a list of their own submitted reports along with current status and update history.</td><td>Eliminates the "black hole" where reporters never learn whether an issue was fixed.</td><td>Student / Staff; Project Brief</td><td>Logged-in reporter sees 100% of their own submissions with current status and timestamps, and 0 reports belonging to other reporters.</td></tr>
        <tr><td><strong>F4</strong></td><td><span class="tag-must">MUST</span></td><td>Facilities Office staff can review open reports and assign each issue to an active technician.</td><td>Centralizes triage and prevents tickets from being assigned to inactive staff or non-technicians.</td><td>Facilities Office Staff</td><td>Only Facilities Office staff can assign; target user must be an active <code>Technician</code>; status changes <code>OPEN &rarr; ASSIGNED</code> and triggers alert.</td></tr>
        <tr><td><strong>F5</strong></td><td><span class="tag-must">MUST</span></td><td>Assigned technicians can update issue status sequentially through repair completion.</td><td>Provides accurate live progress and prevents unverified or silent issue closures.</td><td>Technician; Safety Office</td><td>Only the assigned technician can transition <code>ASSIGNED &rarr; IN_PROGRESS &rarr; CLOSED</code>; skipping states is blocked; closing requires a repair note (&ge; 5 chars).</td></tr>
        <tr><td><strong>F6</strong></td><td><span class="tag-must">MUST</span></td><td>Department administrators can view department reports on open/closed issue counts and average repair times.</td><td>Enables data-driven maintenance oversight and bottleneck detection per department.</td><td>Department Administrator</td><td>Report displays exact counts per status and mean resolution hours (<code>closed_at - created_at</code>) filtered by department, with zero reporter PII.</td></tr>
        <tr><td><strong>F7</strong></td><td><span class="tag-could">COULD</span></td><td>Users can scan a classroom door QR code to pre-fill building and room location fields.</td><td>Further reduces typing errors and reporting friction in future post-course releases.</td><td>Academic Staff</td><td>Scanning a valid room QR code populates the Location input automatically. <em>(Explicitly deferred beyond Phase 2 core scope.)</em></td></tr>
      </tbody>
    </table>

    <h2>3.2 Measurable Non-Functional Requirements (N1–N4)</h2>
    <p>Every non-functional requirement in Table 3 is formulated with a quantitative, objectively verifiable acceptance threshold.</p>
    <table class="compact">
      <thead>
        <tr><th style="width:5%">ID</th><th style="width:8%">Priority</th><th style="width:27%">Requirement Statement</th><th style="width:20%">Rationale</th><th style="width:13%">Source</th><th style="width:27%">Measurable Acceptance Criterion</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>N1</strong></td><td><span class="tag-must">MUST</span></td><td><strong>Security / RBAC:</strong> Role-based access control must restrict actions and private records strictly by user role and ownership.</td><td>Protects reporter privacy, prevents unauthorized assignments, and safeguards admin metrics.</td><td>Campus IT; Ethics Policy</td><td>100% of unauthorized cross-role actions (e.g., student assigning or reading another student's report) are denied with HTTP 403 / <code>AuthorizationError</code>.</td></tr>
        <tr><td><strong>N2</strong></td><td><span class="tag-must">MUST</span></td><td><strong>Performance:</strong> Submitting a facility issue must respond within 2 seconds under defined test conditions.</td><td>Ensures students can report broken equipment between classes without abandoning the form.</td><td>Student / Staff</td><td>Measured end-to-end issue submission latency is <code>&lt; 2.0 seconds</code> across local single-user SQLite automated integration tests.</td></tr>
        <tr><td><strong>N3</strong></td><td><span class="tag-must">MUST</span></td><td><strong>Usability &amp; Accessibility:</strong> The web interface must satisfy basic WCAG 2.1 Level AA accessibility rules.</td><td>Ensures equal access for students/staff with visual or motor impairments and bright-screen readability.</td><td>W3C WCAG; University Policy</td><td>Normal text contrast &ge; 4.5:1, base font &ge; 16 px, 100% of inputs have explicit labels/ARIA, and full main flow is operable via keyboard only.</td></tr>
        <tr><td><strong>N4</strong></td><td><span class="tag-must">MUST</span></td><td><strong>Reliability / Atomicity:</strong> Failed validations or storage errors must never create partially saved or corrupted issues.</td><td>Prevents phantom tickets, broken technician queues, and inaccurate administrator statistics.</td><td>Facilities Office; IT Team</td><td>After any validation or DB error, repository issue count remains strictly unchanged (<code>0</code> partial or orphan records created).</td></tr>
      </tbody>
    </table>
  </section>

  <!-- ==================== PAGE 5: STRUCTURED SPEC + ASSUMPTIONS/CONSTRAINTS ==================== -->
  <section class="page-break">
    <h2>3.3 Structured Specification of the Riskiest Function</h2>
    <p>Among all CampusFix functions, <strong>Role-Based Issue Assignment and Lifecycle Status Closure (F4, F5, N1, N4)</strong> carries the highest real-world risk: a defect here can allow an unauthorized user to close an unresolved electrical or plumbing safety hazard silently, assign work to an inactive technician, or corrupt repair-time statistics. Table 4 provides its complete structured specification (Sommerville tabular format), which will directly drive Test-Driven Development in Phase 2.</p>

    <table class="compact">
      <tbody>
        <tr><th style="width:24%">Function Name</th><td style="width:76%"><code>TransitionIssueLifecycle</code> (covers <code>assign_issue</code> and <code>update_status</code>)</td></tr>
        <tr><th>Description</th><td>Enforces strict role-based authorization, active-technician eligibility, sequential state transitions (<code>OPEN &rarr; ASSIGNED &rarr; IN_PROGRESS &rarr; CLOSED</code>), mandatory closure resolution notes, and immutable audit history recording.</td></tr>
        <tr><th>Inputs</th><td><code>issue_id</code> (String, <code>CFX-*</code>), <code>actor_id</code> (Authenticated User ID), <code>target_status</code> (Enum: <code>ASSIGNED | IN_PROGRESS | CLOSED</code>), optional <code>technician_id</code> (required when assigning), optional <code>resolution_note</code> (String, required when closing).</td></tr>
        <tr><th>Source</th><td>Authenticated Facilities Office Staff (for assignment) or Assigned Maintenance Technician (for repair progress/closure) via HTTPS Web UI / REST API.</td></tr>
        <tr><th>Outputs</th><td>Updated <code>Issue</code> record with appended <code>StatusHistoryEntry</code>, updated timestamp (and <code>closed_at</code> upon closure), plus asynchronous notification payload; OR structured domain error (<code>AuthorizationError</code>, <code>InvalidAssigneeError</code>, <code>InvalidStateTransitionError</code>, <code>ValidationError</code>, <code>EntityNotFoundError</code>).</td></tr>
        <tr><th>Destination</th><td>CampusFix Relational Database (ACID transaction) and Campus Email/SMTP Notification Gateway (notifying assigned Technician on assignment or Reporter on status change).</td></tr>
        <tr><th>Action &amp; Business Rules</th><td>
          <ol style="margin:1px 0 1px;">
            <li>Resolve <code>actor_id</code> and <code>issue_id</code>; reject with <code>EntityNotFoundError</code> if either does not exist.</li>
            <li><strong>Assignment Path (F4):</strong> Verify actor role is active <code>FACILITIES_STAFF</code>; verify issue is not already <code>CLOSED</code>; verify <code>technician_id</code> belongs to an <strong>active</strong> <code>TECHNICIAN</code>; set <code>status = ASSIGNED</code> and record history.</li>
            <li><strong>Status Update Path (F5):</strong> Verify actor role is active <code>TECHNICIAN</code> <strong>and</strong> <code>issue.assigned_technician_id == actor_id</code>; verify <code>(current_status, target_status)</code> is in allowed set <code>{{(ASSIGNED, IN_PROGRESS), (IN_PROGRESS, CLOSED)}}</code>; reject skipped states or reopening <code>CLOSED</code>.</li>
            <li><strong>Closure Guard (Safety):</strong> When <code>target_status == CLOSED</code>, require trimmed <code>resolution_note</code> length &ge; 5 characters and stamp <code>closed_at = UTC now</code>.</li>
            <li>Commit updated issue and history atomically; dispatch notification only after commit succeeds.</li>
          </ol>
        </td></tr>
        <tr><th>Requires (Preconditions)</th><td>User is authenticated via University SSO (or verified session); issue exists in repository; repository connection is writable.</td></tr>
        <tr><th>Side Effects</th><td>Persists immutable status history entry; modifies department open/closed KPIs and average repair-time calculation; dispatches email alert to technician or reporter.</td></tr>
        <tr><th>Failure / Safety Policy (N4)</th><td>If any authorization, eligibility, transition, or note validation check fails, raise the specific domain exception <strong>before</strong> writing to storage so database state remains 100% unchanged.</td></tr>
      </tbody>
    </table>

    <h2>3.4 Project Assumptions and Constraints</h2>
    <div class="two-col">
      <div class="callout">
        <strong>Key Assumptions:</strong>
        <ul style="margin:3px 0 0;">
          <li><strong>A1 (University SSO):</strong> The campus already operates an OIDC/SSO identity provider supplying verified user IDs, departments, and roles.</li>
          <li><strong>A2 (Browser &amp; Connectivity):</strong> Campus users access the portal via modern mobile or desktop browsers over campus Wi-Fi or cellular data.</li>
          <li><strong>A3 (Active Roster):</strong> Facilities Office maintains accurate active/inactive flags for technician accounts in the directory.</li>
          <li><strong>A4 (Emergency Protocol):</strong> Users continue calling Campus Security / 112 directly for immediate life-threatening emergencies (fire, major gas leak).</li>
        </ul>
      </div>
      <div class="callout callout-warn">
        <strong>Hard Constraints:</strong>
        <ul style="margin:3px 0 0;">
          <li><strong>C1 (Team &amp; Schedule):</strong> Four undergraduate students delivering Phase 1 by Week 13 and Phase 2 by Week 16 (focused prototype, not full ERP).</li>
          <li><strong>C2 (Privacy &amp; Data Law):</strong> Zero real passwords, API keys, or personal data of real users in submitted code, logs, or evaluation reports; photo EXIF/GPS metadata must be removed before storage.</li>
          <li><strong>C3 (Technology Stack):</strong> Python 3.11 + <code>pytest</code> + SQLite (local/test) + standards-compliant HTML5/CSS3/JS with zero proprietary paid licenses.</li>
          <li><strong>C4 (Page Limits):</strong> Phase 1 report &le; 15 pages; Phase 2 report &le; 20 pages.</li>
        </ul>
      </div>
    </div>
  </section>

  <!-- ==================== PAGE 6: SECTION 4 REQUIREMENTS VALIDATION ==================== -->
  <section class="page-break">
    <h1 class="sec-title">4. Requirements Validation (5 Sommerville Checks) <span class="owner-pill">Responsible: Zeynep Bahar Arık</span></h1>

    <p>Before freezing our Phase 1 requirements baseline (<code>v1.0.0-phase1</code>), Zeynep Bahar Arık led a structured peer review with all four team members using Sommerville's five requirements validation checks: <strong>Validity</strong>, <strong>Consistency</strong>, <strong>Completeness</strong>, <strong>Realism</strong>, and <strong>Verifiability</strong>. Table 5 documents every defect uncovered in Draft v0.9 and the exact change applied to produce the validated baseline in Section 3.</p>

    <table>
      <thead>
        <tr><th style="width:14%">Validation Check</th><th style="width:24%">Validation Question Applied</th><th style="width:31%">What We Found (Draft v0.9 Defects)</th><th style="width:31%">What We Changed (Baseline v1.0)</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>1. Validity</strong><br/><em>(Real user need?)</em></td>
          <td>Does every requirement reflect an actual campus maintenance need from the brief and stakeholder roles?</td>
          <td><em>Defect V1:</em> Draft v0.9 marked photo upload (<code>F2</code>) as <code>MUST</code>, which conflicted with desktop staff who lack cameras and with the project brief ("optionally a photo").</td>
          <td>Changed <code>F2</code> priority to <code>SHOULD</code> and made photo attachment explicitly optional in both specification and UI wireframe so text-only reports always succeed.</td>
        </tr>
        <tr>
          <td><strong>2. Consistency</strong><br/><em>(No conflicts?)</em></td>
          <td>Do any functional, non-functional, or privacy requirements contradict each other?</td>
          <td><em>Defect V2:</em> Draft <code>F6</code> allowed administrators to inspect raw reporter emails alongside issue counts, directly contradicting <code>N1</code> (reporter privacy &amp; role minimization).</td>
          <td>Revised <code>F6</code> acceptance criterion to return strictly aggregated department counts and mean repair hours with <strong>zero reporter PII</strong>, aligning <code>F6</code> with <code>N1</code>.</td>
        </tr>
        <tr>
          <td><strong>3. Completeness</strong><br/><em>(Missing cases?)</em></td>
          <td>Are edge cases, error paths, and safety-critical lifecycle rules fully covered?</td>
          <td><em>Defect V3:</em> Draft <code>F4</code> did not prohibit assigning issues to inactive technicians, and draft <code>F5</code> allowed jumping directly from <code>OPEN</code> to <code>CLOSED</code> without a repair note.<br/><em>Defect V4:</em> Draft <code>F2</code> omitted file type, size limit, and EXIF metadata privacy rules.</td>
          <td>Added active-technician guard to <code>F4</code>, sequential transition + mandatory &ge; 5-char resolution note to <code>F5</code> (formalized in Section 3.3), and added JPEG/PNG/WebP &le; 5 MB + EXIF stripping criteria to <code>F2</code>.</td>
        </tr>
        <tr>
          <td><strong>4. Realism</strong><br/><em>(Feasible in time &amp; budget?)</em></td>
          <td>Can a 4-student team realistically specify, prototype, and test every requirement within CENG 497?</td>
          <td><em>Defect V5:</em> Draft v0.9 included classroom QR-code scanning (<code>F7</code>) and offline native mobile apps as <code>MUST</code> features, which exceeded our 5-week academic budget and hardware access.</td>
          <td>Downgraded <code>F7</code> (QR auto-fill) to <code>COULD</code> (deferred post-Phase-2) and moved native mobile apps + spare-parts inventory to <em>Out of Scope</em> (Section 1.4).</td>
        </tr>
        <tr>
          <td><strong>5. Verifiability</strong><br/><em>(Objectively testable?)</em></td>
          <td>Does every requirement—especially every NFR—have a quantitative, measurable pass/fail criterion?</td>
          <td><em>Defect V6:</em> Draft <code>N2</code> said "system should be fast" and draft <code>N3</code> said "interface should be user-friendly"—neither could be objectively tested.</td>
          <td>Rewrote <code>N2</code> to <code>&lt; 2.0 seconds</code> measured in local SQLite tests, and rewrote <code>N3</code> to concrete WCAG 2.1 AA metrics (&ge; 4.5:1 contrast, &ge; 16 px font, 100% labels, keyboard operation).</td>
        </tr>
      </tbody>
    </table>

    <div class="callout callout-ok">
      <strong>Validation Outcome:</strong> Resolving Defects <code>V1–V6</code> eliminated all vague adjectives, closed two safety/privacy loopholes before design started, and produced a compact, 100% testable baseline (<code>F1–F6</code>, <code>N1–N4</code>) that maps cleanly to our Risk Register (Section 5), Models (Section 6), Prototype (Section 7), and Phase 2 Test Plan.
    </div>
  </section>

  <!-- ==================== PAGE 7: SECTION 5 RISK REGISTER ==================== -->
  <section class="page-break">
    <h1 class="sec-title">5. Risk Register <span class="owner-pill">Responsible: Batın Berk Fırat</span></h1>

    <p>Table 6 records <strong>eight identified CampusFix risks</strong> across project, product, and business dimensions, with concrete indicators and mitigation strategies. Four high-impact risks (marked <span class="tag-track">TRACKED</span>) are actively monitored across every increment from Phase 1 into Phase 2.</p>

    <table class="compact">
      <thead>
        <tr>
          <th style="width:6%">ID</th>
          <th style="width:17%">Risk Description</th>
          <th style="width:9%">Category / Type</th>
          <th style="width:8%">Prob.</th>
          <th style="width:9%">Effects</th>
          <th style="width:22%">Strategy &amp; Concrete Action</th>
          <th style="width:12%">Owner</th>
          <th style="width:17%">Early Indicator &amp; Status</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>R-01</strong><br/><span class="tag-track">TRACKED</span></td>
          <td>Silent hazard closure, skipped states, or concurrent assignment overwrites corrupting issue integrity.</td>
          <td>Technical / Product</td>
          <td>Medium</td>
          <td>Serious</td>
          <td><strong>Avoidance / Minimization:</strong> Formalize state machine (Sec. 3.3), implement lifecycle via TDD in Phase 2, and plan DB optimistic locking.</td>
          <td>Zeynep Naz Yüksel</td>
          <td>Invalid state transitions in tests or duplicate assignments during triage.</td>
        </tr>
        <tr>
          <td><strong>R-02</strong><br/><span class="tag-track">TRACKED</span></td>
          <td>Unauthorized cross-role access (e.g., student reading peer reports or forging admin/facilities actions).</td>
          <td>Security / Product</td>
          <td>Low</td>
          <td>Catastrophic</td>
          <td><strong>Avoidance:</strong> Delegate auth to University SSO, enforce defense-in-depth RBAC in UI and Business Logic Layer, write negative RBAC tests.</td>
          <td>Batın Berk Fırat</td>
          <td>Any protected action returning HTTP 200 to an unauthorized role in tests.</td>
        </tr>
        <tr>
          <td><strong>R-03</strong><br/><span class="tag-track">TRACKED</span></td>
          <td>Uploaded issue photos expose bystander faces, student IDs, or GPS EXIF location metadata.</td>
          <td>Privacy / Product</td>
          <td>Medium</td>
          <td>Serious</td>
          <td><strong>Minimization:</strong> Keep photo optional, strip EXIF/GPS prior to storage, display privacy framing warning, restrict access to assigned staff.</td>
          <td>Pınar Çilek</td>
          <td>Test image retaining GPS/EXIF headers or evaluator privacy complaints.</td>
        </tr>
        <tr>
          <td><strong>R-04</strong><br/><span class="tag-track">TRACKED</span></td>
          <td>Low technician adoption in campus basements/mechanical rooms with weak Wi-Fi or bright glare.</td>
          <td>Operational / Business</td>
          <td>Medium</td>
          <td>Serious</td>
          <td><strong>Minimization / Contingency:</strong> Design lightweight high-contrast mobile UI with symbol+text badges; document offline PWA queue as future release.</td>
          <td>Zeynep Bahar Arık</td>
          <td>Technician prototype evaluator struggles to read status or update on mobile.</td>
        </tr>
        <tr>
          <td><strong>R-05</strong></td>
          <td>Reporters enter vague locations (e.g., "2nd floor"), causing technicians to waste time locating broken items.</td>
          <td>Usability / Product</td>
          <td>High</td>
          <td>Tolerable</td>
          <td><strong>Minimization:</strong> Provide explicit <code>Building - Room</code> placeholder, quick-fill building chips, and non-empty location validation.</td>
          <td>Pınar Çilek</td>
          <td>&gt; 20% of prototype test inputs omitting room numbers.</td>
        </tr>
        <tr>
          <td><strong>R-06</strong></td>
          <td>Scope creep (adding inventory, chat, or mobile apps) threatening Phase 1/Phase 2 deadlines.</td>
          <td>Schedule / Project</td>
          <td>Medium</td>
          <td>Serious</td>
          <td><strong>Avoidance:</strong> Enforce explicit Out-of-Scope list (Sec. 1.4), defer <code>COULD</code> items (<code>F7</code>), and gate new features via weekly team review.</td>
          <td>Batın Berk Fırat</td>
          <td>Iteration tasks slipping &gt; 2 days past Sunday checkpoint.</td>
        </tr>
        <tr>
          <td><strong>R-07</strong></td>
          <td>Drift between Phase 1 models/requirements and Phase 2 design classes, UI labels, and Python code.</td>
          <td>Quality / Project</td>
          <td>Medium</td>
          <td>Tolerable</td>
          <td><strong>Minimization:</strong> Maintain single Requirement IDs (<code>F1–F6</code>, <code>N1–N4</code>), run formal checklist inspection and RTM audit in Phase 2.</td>
          <td>Zeynep Bahar Arık</td>
          <td>Mismatched field names or missing requirement links in peer reviews.</td>
        </tr>
        <tr>
          <td><strong>R-08</strong></td>
          <td>Delay in recruiting 3 external non-team evaluators before the Week 13 Phase 1 deadline.</td>
          <td>Schedule / Project</td>
          <td>Low</td>
          <td>Tolerable</td>
          <td><strong>Contingency:</strong> Schedule 3 campus roles (Student, Staff, Technician) in Week 12 using a short 10-minute scripted browser session.</td>
          <td>Pınar Çilek</td>
          <td>Fewer than 3 confirmed slots by Week 12 Friday.</td>
        </tr>
      </tbody>
    </table>

    <h2>Why R-01, R-02, R-03, and R-04 Are Actively Tracked</h2>
    <div class="callout callout-warn">
      <ul style="margin:0;">
        <li><strong>R-01 (Lifecycle Integrity &amp; Concurrency):</strong> Directly affects campus physical safety (unresolved hazards) and drives our Phase 2 TDD core and database concurrency roadmap.</li>
        <li><strong>R-02 (RBAC &amp; SSO Boundary):</strong> Carries <em>Catastrophic</em> security impact; a single broken access-control check compromises reporter confidentiality across the entire campus.</li>
        <li><strong>R-03 (Photo &amp; Bystander Privacy):</strong> Involves legal and ethical duties (KVKK/GDPR &amp; ACM Code of Ethics) that cannot be patched merely with documentation—they require architectural EXIF stripping and UI safeguards.</li>
        <li><strong>R-04 (Technician Field Adoption):</strong> Even a bug-free system fails its business goal if maintenance technicians abandon mobile updates in poor-signal buildings.</li>
      </ul>
    </div>
  </section>

  <!-- ==================== PAGE 8: SECTION 6.1 CONTEXT MODEL ==================== -->
  <section class="page-break">
    <h1 class="sec-title">6. System Models <span class="owner-pill">Responsible: Batın B. Fırat &amp; Zeynep N. Yüksel</span></h1>
    <p>To capture both structural and behavioral perspectives consistently with Requirements <code>F1–F6</code> and <code>N1–N4</code>, we developed five models (vector <code>.svg</code> and editable Mermaid <code>.mmd</code> sources archived in <code>diagrams/</code>): Context Model, Use Case Diagram, Sequence Diagram, Domain Class Diagram, and Issue Lifecycle State Diagram.</p>

    <h2>6.1 Context Model (<code>diagrams/context_model.svg</code>)</h2>
    <figure>
      {ctx_svg}
      <figcaption>Figure 1. CampusFix Context Model defining the system boundary, four user roles, and three external university systems.</figcaption>
    </figure>
    <p><strong>Model-to-Requirement Alignment:</strong> Figure 1 establishes the exact boundary described in Section 1.4. Authentication is delegated to the <strong>University Identity Provider (SSO/OIDC)</strong> to satisfy <code>N1</code> without storing passwords locally. Assignment and closure notifications route through the <strong>Campus Email/SMTP Gateway</strong> (supporting <code>F4</code> and <code>F5</code>), and optional sanitized facility photos reside in <strong>Campus Object Photo Storage</strong> (supporting <code>F2</code> and Risk <code>R-03</code>).</p>
  </section>

  <!-- ==================== PAGE 9: SECTION 6.2 USE CASE DIAGRAM ==================== -->
  <section class="page-break">
    <h2>6.2 Use Case Diagram (<code>diagrams/use_case_diagram.svg</code>)</h2>
    <figure>
      {uc_svg}
      <figcaption>Figure 2. UML Use Case Diagram mapping all four CampusFix actors to functional use cases UC-0 through UC-6.</figcaption>
    </figure>

    <h3>Use Case to Requirement Traceability</h3>
    <table class="compact">
      <thead>
        <tr><th style="width:12%">Use Case</th><th style="width:20%">Primary Actor(s)</th><th style="width:12%">Req. IDs</th><th style="width:56%">Summary &amp; Relationship Notes</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>UC-0</strong></td><td>All 4 Roles</td><td><code>N1</code></td><td>Included by all protected operations; verifies campus identity and role claims via SSO/RBAC.</td></tr>
        <tr><td><strong>UC-1</strong></td><td>Student / Staff</td><td><code>F1, N2, N4</code></td><td>Main flow: enter category, building/room location, and description; creates validated <code>OPEN</code> ticket.</td></tr>
        <tr><td><strong>UC-2</strong></td><td>Student / Staff</td><td><code>F2</code></td><td><code>&lt;&lt;extend&gt;&gt;</code> on UC-1: strictly optional photo attachment (JPEG/PNG/WebP &le; 5 MB, EXIF stripped).</td></tr>
        <tr><td><strong>UC-3</strong></td><td>Student / Staff</td><td><code>F3, N1</code></td><td>Lists only the signed-in reporter's own tickets with current lifecycle state and audit timeline.</td></tr>
        <tr><td><strong>UC-4</strong></td><td>Facilities Office</td><td><code>F4, N1</code></td><td>Reviews incoming queue and assigns active specialists; blocks inactive or non-technician accounts.</td></tr>
        <tr><td><strong>UC-5</strong></td><td>Technician</td><td><code>F5, N1</code></td><td>Assigned technician advances ticket <code>ASSIGNED &rarr; IN_PROGRESS &rarr; CLOSED</code> with closure note.</td></tr>
        <tr><td><strong>UC-6</strong></td><td>Department Admin</td><td><code>F6, N1</code></td><td>Reviews aggregated open/closed counts and average repair times filtered by department (no reporter PII).</td></tr>
      </tbody>
    </table>
  </section>

  <!-- ==================== PAGE 10: SECTION 6.3 SEQUENCE & 6.5 STATE DIAGRAM ==================== -->
  <section class="page-break">
    <h2>6.3 Sequence Diagram — Main End-to-End Flow (<code>diagrams/sequence_report_issue.svg</code>)</h2>
    <figure>
      {seq_svg}
      <figcaption>Figure 3. UML Sequence Diagram tracing a facility issue from submission and atomic validation through technician assignment and verified closure.</figcaption>
    </figure>
    <p><strong>Behavioral Alignment:</strong> Figure 3 demonstrates how synchronous pre-save validation enforces <code>N4</code> (no partial records) before committing an <code>OPEN</code> ticket and returning a tracking ID within two seconds (<code>N2</code>). Downstream, Facilities Office assignment (<code>F4</code>) and Technician updates (<code>F5</code>) pass through centralized workflow guards before persisting history and notifying stakeholders.</p>

    <h2>6.4 Issue Lifecycle State Diagram (<code>diagrams/issue_state_diagram.svg</code>)</h2>
    <figure>
      {st_svg}
      <figcaption>Figure 4. Phase 1 State Diagram defining valid sequential issue states and explicitly disallowed transitions (F1, F4, F5, N1).</figcaption>
    </figure>
    <p><strong>Lifecycle Integrity Link:</strong> Every issue follows a strict forward lifecycle (<code>OPEN &rarr; ASSIGNED &rarr; IN_PROGRESS &rarr; CLOSED</code>). Red dashed paths explicitly ban skipping directly from <code>OPEN</code> or <code>ASSIGNED</code> to <code>CLOSED</code> and prohibit unauthorized role updates—visualizing the structured specification in Section 3.3.</p>
  </section>

  <!-- ==================== PAGE 11: SECTION 6.4 DOMAIN CLASS DIAGRAM ==================== -->
  <section class="page-break">
    <h2>6.5 Analysis-Level Domain Class Diagram (<code>diagrams/domain_class_diagram.svg</code>)</h2>
    <figure>
      {cls_svg}
      <figcaption>Figure 5. Analysis-Level Domain Class Diagram capturing CampusFix entities, role inheritance, attributes, and multiplicities.</figcaption>
    </figure>

    <h3>Domain Entity Justification &amp; Evolution Toward Phase 2</h3>
    <table>
      <thead>
        <tr><th style="width:22%">Domain Entity</th><th style="width:14%">Supported Reqs</th><th style="width:64%">Role in Problem Domain</th></tr>
      </thead>
      <tbody>
        <tr><td><code>User</code> &amp; 4 Subclasses</td><td><code>F1, F3–F6, N1</code></td><td>Models common identity attributes (<code>user_id</code>, <code>department</code>, <code>role</code>, <code>is_active</code>) while separating role-specific capabilities (<code>StudentStaff</code>, <code>FacilitiesStaff</code>, <code>Technician.specialty</code>, <code>Administrator</code>).</td></tr>
        <tr><td><code>Issue</code></td><td><code>F1, F4, F5, F6</code></td><td>Core aggregate holding location, description, category, priority, current lifecycle status, timestamps (<code>created_at</code>, <code>closed_at</code>), and closure <code>resolution_note</code>.</td></tr>
        <tr><td><code>PhotoAttachment</code> (<code>0..1</code>)</td><td><code>F2</code>, Risk <code>R-03</code></td><td>Optional value object storing sanitized photo metadata (<code>content_type</code>, <code>size_bytes &le; 5 MB</code>, <code>exif_stripped</code>). Zero-or-one multiplicity enforces optionality.</td></tr>
        <tr><td><code>StatusHistoryEntry</code> (<code>1..*</code>)</td><td><code>F3, F5, N1</code></td><td>Append-only audit trail recording who changed each status, from/to states, timestamp, and repair note—supporting reporter transparency and admin accountability.</td></tr>
        <tr><td><code>Department</code></td><td><code>F6</code></td><td>Reporting boundary grouping issues to compute open/closed counts and mean repair times without leaking individual reporter identities.</td></tr>
      </tbody>
    </table>
    <p><em>Phase 2 Continuity Note:</em> In Phase 2, this analysis model will be refined into a full architectural Design Class Diagram adding Presentation controllers, Business Logic services (<code>IssueService</code>, <code>IssueValidator</code>), and replaceable Data Access repository interfaces.</p>
  </section>

  <!-- ==================== PAGE 12: SECTION 7.1 PROTOTYPE SCREENS ==================== -->
  <section class="page-break">
    <h1 class="sec-title">7. Main-Flow UI Prototype &amp; Evaluation <span class="owner-pill">Responsible: Pınar Çilek</span></h1>

    <h2>7.1 Prototype Objective &amp; Main-Flow Wireframes</h2>
    <p><strong>Stated Prototype Objective:</strong> Before writing backend code, our low/mid-fidelity interactive HTML5 wireframe prototype (<code>prototype/index.html</code>) aims to validate whether campus users can <strong>(1) report a broken facility item accurately in under 30 seconds</strong>, <strong>(2) understand that photos are optional</strong>, and <strong>(3) interpret repair status updates without ambiguity</strong>.</p>

    <div class="screen-grid">
      <div class="screen-card">
        <img src="../prototype/screens/p1_screen1_report.png" alt="Phase 1 Report an Issue Wireframe" />
        <div class="screen-cap">Figure 6. Phase 1 v1 Draft — Report a Facility Issue Wireframe (F1, F2)</div>
      </div>
      <div class="screen-card">
        <img src="../prototype/screens/p1_screen2_myreports.png" alt="Phase 1 My Reports Wireframe" />
        <div class="screen-cap">Figure 7. Phase 1 v1 Draft — My Submitted Reports Wireframe (F3)</div>
      </div>
      <div class="screen-card">
        <img src="../prototype/screens/p1_screen3_triage.png" alt="Phase 1 Triage and Technician Flow Wireframe" />
        <div class="screen-cap">Figure 8. Phase 1 v1 Draft — Facilities Assignment &amp; Technician Handoff (F4, F5)</div>
      </div>
      <div class="screen-card">
        <img src="../prototype/screens/p1_screen4_revised.png" alt="Phase 1 Post-Evaluation Revision v1.1" />
        <div class="screen-cap">Figure 9. Post-Evaluation Revised Wireframe v1.1 (Quick Chips, Optional Badge, Symbol Pills)</div>
      </div>
    </div>

    <div class="callout">
      <strong>Interactive Deliverable:</strong> Evaluators can open <code>prototype/index.html</code> in any browser to test live form validation (blank location/short description blocked per <code>N4</code>), submit a wireframe ticket that immediately appears in <em>My Reports</em>, and inspect the post-evaluation v1.1 wireframe revisions.
    </div>
  </section>

  <!-- ==================== PAGE 13: SECTION 7.2 EXTERNAL EVALUATION ==================== -->
  <section class="page-break">
    <h2>7.2 External Prototype Evaluation (3 Non-Team Roles — No Names)</h2>
    <p>We evaluated the v1 wireframe prototype with <strong>three participants outside our project team</strong>, representing our primary campus roles. Per CENG 497 privacy rules, participants are identified <strong>strictly by role with zero personal names</strong>: one <strong>Student</strong>, one <strong>Academic Staff</strong> member, and one <strong>Maintenance Technician</strong>.</p>

    <h3>Evaluation Tasks Given to Participants</h3>
    <ol>
      <li><strong>Task T1 (Submit Issue — F1, F2):</strong> Report a leaking air conditioner in a lecture hall, decide whether to attach a photo, and locate your confirmation tracking ID.</li>
      <li><strong>Task T2 (Check Status — F3):</strong> Navigate to <em>My Reports</em> and identify which reported issue is currently being repaired versus already closed.</li>
      <li><strong>Task T3 (Triage / Closure Comprehension — F4, F5):</strong> Inspect the downstream assignment and technician closure wireframe and identify what information is needed to close a repair cleanly.</li>
    </ol>

    <h3>Evaluation Results: What Went Wrong &amp; What We Changed</h3>
    <table>
      <thead>
        <tr>
          <th style="width:14%">Evaluator Role (No Names)</th>
          <th style="width:14%">Tasks Performed</th>
          <th style="width:34%">What Went Wrong / Usability Finding</th>
          <th style="width:38%">What We Changed (v1.1 &amp; Phase 2 Carryover)</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Student</strong><br/><em>(External Participant 1)</em></td>
          <td>T1, T2</td>
          <td>Hesitated at the <em>Attach Photo</em> box because it was unclear whether a photo was mandatory; noted that digging through phone gallery folders while standing in a lecture hall felt slow.</td>
          <td><strong>Changed in v1.1:</strong> Added explicit <code>Optional • Max 5 MB</code> badge on the upload box.<br/><strong>Planned for Phase 2:</strong> Add one-tap live camera capture (PC webcam &amp; mobile rear camera) as primary optional action while retaining file upload fallback.</td>
        </tr>
        <tr>
          <td><strong>Academic Staff</strong><br/><em>(External Participant 2)</em></td>
          <td>T1, T2</td>
          <td>Typed a vague location (<code>"2nd floor"</code>) because the plain placeholder lacked format guidance; pointed out desktop office PCs lack cameras and raised concern about students accidentally photographing people or whiteboards.</td>
          <td><strong>Changed in v1.1:</strong> Updated placeholder to <code>Engineering Building - Room B204</code> and added quick-fill building chips.<br/><strong>Planned for Phase 2:</strong> Preserve desktop file-upload fallback and add a prominent Privacy-by-Design framing notice + automatic EXIF/GPS stripping.</td>
        </tr>
        <tr>
          <td><strong>Maintenance Technician</strong><br/><em>(External Participant 3)</em></td>
          <td>T2, T3</td>
          <td>Found the small color-only status dots hard to distinguish under bright corridor lighting, and noted that closing a ticket without a structured repair summary leads to repeated follow-up calls.</td>
          <td><strong>Changed in v1.1:</strong> Replaced color-only dots with high-contrast geometric icon + text pills (<code>● OPEN</code>, <code>◆ ASSIGNED</code>, <code>▶ IN PROGRESS</code>, <code>✓ CLOSED</code>).<br/><strong>Planned for Phase 2:</strong> Enforce mandatory inline resolution note (&ge; 5 chars) beside <em>Mark Closed</em>.</td>
        </tr>
      </tbody>
    </table>

    <div class="callout callout-ok">
      <strong>Key Prototype Takeaway:</strong> Running a lightweight 10-minute walkthrough with three external campus roles caught four high-value usability and privacy gaps (photo optionality, vague locations, color-only status indicators, and missing closure notes) before a single line of backend Python code was written. All four improvements directly shape our Phase 2 architecture, WCAG 2.1 AA UI, and TDD business rules.
    </div>
  </section>

  <!-- ==================== PAGE 14: SECTION 8 TEAM CONTRIBUTIONS, REFS & AI DISCLOSURE ==================== -->
  <section class="page-break">
    <h1 class="sec-title">8. Team Contributions, References &amp; AI Disclosure <span class="owner-pill">Responsible: All Members</span></h1>

    <h2>8.1 Phase 1 Team Contributions</h2>
    <p>Table 7 summarizes each team member's concrete Phase 1 contributions (aligned with our two-phase plan for CENG 497):</p>
    <table class="compact">
      <thead>
        <tr><th style="width:24%">Team Member &amp; Student ID</th><th style="width:52%">Phase 1 Deliverables &amp; Owned Sections</th><th style="width:24%">Cross-Review Role</th></tr>
      </thead>
      <tbody>
        <tr><td><strong>Batın Berk Fırat</strong> (<code>220444047</code>)</td><td>Section 1 (1-page Scope &amp; Stakeholders), Section 2 (Incremental Process Model justification), Section 5 (8-Risk Register &amp; Tracked Risks), Section 6.1 (Context Model).</td><td>Reviewed Requirements &amp; Prototype Privacy</td></tr>
        <tr><td><strong>Zeynep Bahar Arık</strong> (<code>220444080</code>)</td><td>Section 3 (Functional F1–F7 &amp; Measurable Non-Functional N1–N4 Requirements, Structured Specification of Riskiest Rule), Section 4 (5-Check Requirements Validation).</td><td>Reviewed Risk Register &amp; Domain Class Model</td></tr>
        <tr><td><strong>Zeynep Naz Yüksel</strong> (<code>220444021</code>)</td><td>Section 2 (Weekly Iteration Plan &amp; Tracking), Section 3.4 (Technical Constraints), Section 6.2–6.5 (Use Case, Sequence, State &amp; Domain Class Diagrams).</td><td>Reviewed Structured Spec &amp; Validation Checks</td></tr>
        <tr><td><strong>Pınar Çilek</strong> (<code>230444081</code>)</td><td>Section 7 (Interactive Phase 1 Main-Flow Wireframe Prototype, 4 PNG Captures, External 3-Role Usability Evaluation &amp; Revision Log v1.1).</td><td>Reviewed Scope, Process Model &amp; Final Report</td></tr>
      </tbody>
    </table>

    <h2>8.2 References</h2>
    <ol style="font-size:8.2pt;">
      <li>Sommerville, I. (2016). <em>Software Engineering</em> (10th ed.). Pearson Education. (Incremental development, functional/non-functional requirements, structured specifications, five-check requirements validation, and risk management.)</li>
      <li>Object Management Group (OMG). (2017). <em>Unified Modeling Language (UML) Specification v2.5.1</em>. (Use Case, Sequence, Class, and State Machine modeling notation.)</li>
      <li>W3C Web Accessibility Initiative (WAI). (2023). <em>Web Content Accessibility Guidelines (WCAG) 2.1</em>. https://www.w3.org/TR/WCAG21/</li>
      <li>ACM/IEEE-CS Joint Task Force. (1999). <em>Software Engineering Code of Ethics and Professional Practice</em>. (Privacy protection in evaluation and photo handling.)</li>
    </ol>

    <h2>8.3 External &amp; Borrowed Assets</h2>
    <p>No third-party report templates, copyrighted icon sets, or external UI frameworks were copied into this submission. The CampusFix logo (<code>prototype/assets/campusfix_logo_full.png</code> and monogram variants) is a project-specific team asset; all five diagrams (<code>.svg</code> and <code>.mmd</code>) and the interactive Phase 1 wireframe prototype (<code>prototype/index.html</code>) were authored specifically for CampusFix.</p>

    <h2>8.4 AI Tool Usage Disclosure (Per University Policy)</h2>
    <div class="callout">
      <p>In accordance with CENG 497 Team Rules and university academic integrity policy, the team discloses the following AI assistance during Phase 1:</p>
      <ul style="margin:3px 0 3px;">
        <li><strong>Tools Used:</strong> Generative AI writing/coding assistants (Google Gemini / Antigravity assistant and ChatGPT for initial outline checks).</li>
        <li><strong>How AI Was Used:</strong> Assisting with structuring the Phase 1 report against the CENG 497 rubric, drafting SVG/Mermaid model layouts, scaffolding the Phase 1 HTML5 wireframe prototype, and polishing academic English clarity.</li>
        <li><strong>Human Verification &amp; Ownership:</strong> All scope boundaries, requirements, risk probabilities/indicators, model semantics, and prototype revisions were reviewed and verified by all four team members against the official CENG 497 Project Brief; zero real passwords, keys, or personal data of real users appear anywhere in the submission.</li>
      </ul>
    </div>

    <h2>8.5 Phase 1 Submission Archive Index (<code>CampusFix_Phase1.zip</code>)</h2>
    <table class="compact">
      <thead>
        <tr><th style="width:28%">Archive Path</th><th style="width:72%">Contents &amp; Compliance Mapping (CENG 497 Section 4 &amp; Section 6)</th></tr>
      </thead>
      <tbody>
        <tr><td><code>report.pdf</code></td><td>This complete Phase 1 academic report (14 pages, strictly within the 15-page maximum).</td></tr>
        <tr><td><code>prototype/index.html</code> &amp; <code>screens/</code></td><td>Interactive Phase 1 low/mid-fidelity wireframe prototype of the main reporting flow plus 4 exported PNG captures and logo assets.</td></tr>
        <tr><td><code>diagrams/</code></td><td>Vector SVG and editable Mermaid (<code>.mmd</code>) source files for all 5 models: Context, Use Case, Sequence, Domain Class, and State diagrams.</td></tr>
        <tr><td><code>README.md</code></td><td>Phase 1 deliverable overview, wireframe preview instructions, and team responsibility summary.</td></tr>
      </tbody>
    </table>
  </section>

</body>
</html>
"""

(DOCS / "report.html").write_text(HTML_CONTENT, encoding="utf-8")
print("Wrote", DOCS / "report.html", "size:", (DOCS / "report.html").stat().st_size, "bytes")
