# Architecture — public preview and local Windows beta

The public preview runs as standalone HTML or through a local Python host. The earlier private beta uses a browser and a local host. **The published demo and the owner’s local Windows installation are not functionally equivalent.**

## Explorer installation and compatibility

The public demo and installed beta retain their existing entry points. Their diagrams below describe those versions. The private installation hosts a local interface in WebView2. A WinForms shell passes structured commands to one Python worker over standard streams. Only the selected profile can use its controls. The approved workspace and Practice use separate output, preference and log locations.

| User action | Data source | Result and limit |
|---|---|---|
| Browse and compare | Completed inventory or explicit directory refresh, then known Git markers | Physical hierarchy and local HEAD history. A matching HEAD says nothing about pending edits. |
| Map or audit | Existing local publisher or audit engine | Established scope-specific reports. Links, unavailable Git data and unsupported files can limit coverage. |
| Capture a project | Existing Deep engine and selected Git project | Inspect coverage and the actual ZIP. Ignored source needs a fresh reviewed digest under the default policy. |
| Prepare a Co-Lead handoff | Explicit register, accepted packet and project-owned evidence | Local supplement plus the unmodified inner packet. Review before sharing. No strategic update or verification authority. |

A registration has a durable ID and a literal relative path. Display cleanup never renames a folder. Identity follows a reliable same-volume move. Ambiguous copies need review. A new location needs an updated approved register. Folder discovery alone grants no collection rights.

Explorer reads ordinary Git references directly and leaves Git pointer files unresolved. Structure Map uses Git and distinguishes branches with no commits from unavailable revisions. Compare paths and observation times before comparing totals.

### Decision recorded 2026-12-13

Workflow-first navigation grouped projects by change state and hid their physical context. Explorer keeps sibling order and empty folders. Change Desk offers comparison within that hierarchy. This supersedes change state as the primary grouping. Reusing the installed engines preserves advanced options, report ownership and rollback at the cost of checking their exact revisions on each deployment.

The automation coordinator remains responsible for execution verification. Project owners maintain technical records. The strategic owner controls acceptance, history and saving. Studio reads exported evidence and packages it locally. See [release gates](RELEASING.md).

## Public checkout: fictional demo

```text
HTML / CSS / JavaScript UI
           |
Python standard-library loopback host (or standalone HTML preview)
           |
Simulated results for fictional projects
```

The public `Launch Preview.cmd` uses demo mode. It does not include, install or execute the actual PowerShell backend.

## Owner’s local Windows beta: controlled live backend

```text
Development/Continuity Studio.cmd
              |
Continuity-Studio/Support/host.py
              |
HTML/CSS/JavaScript GUI in Edge standalone window
              |
Local authenticated 127.0.0.1 host / process controller
              |
Continuity-Studio/Backend/ (PowerShell 7 rc9 scripts)
      +----------------+----------------+
      |                |                |
 Structure Map    Organization     Deep Project
                  Audit            Handoff
      |                |                |
 Development root  Development root  Backend/Reports/
 maps / handoff ZIP organization map  ZIP + START-HERE + coverage
```

During local integration, the existing **AI Development Continuity v3.1.0-rc9** backend was moved from Shared Guides into `05-Utilities-and-Automation/Continuity-Studio/Backend`. The previous installation was archived for rollback, leaving a single GUI launcher in the Development root. The independent coding-workflow guide remains in Shared Guides.

## Privacy and distribution boundary

- `GUI/`, `Support/`, `Tests/`, `docs/` and the sanitized README visuals are public preview materials.
- `Backend/` remains **private operational source** and is excluded from public commits. The tracked root `.gitignore` now contains `/Backend/` as a portable **accidental-staging guardrail**, in addition to this owner's local `.git/info/exclude`. Ignore rules are **not security boundaries**: `git add -f` and other publication workflows can bypass them. Audit 08 must decide whether a structural private/public separation is needed. A fresh public clone does **not** contain the PowerShell backend.
- Reports, backups, logs, Git metadata and handoff outputs are local operational artifacts, not source files for public commits.
- The screenshots/GIF in `assets/` are captured from fictional preview data, never from real development folders.
- No public installer, security certification, or redistribution permission for the backend is implied.

## Execution, verification and coverage

The localhost host validates incoming requests before delegating controlled work to its PowerShell adapter in the local beta. Coverage interpretation is evidence-based: a process exiting with code 0 does not itself prove a complete result. The GUI distinguishes verified outputs from coverage warnings, unknowns, and failures.

Directory links/junctions are listed but not traversed to avoid loops and duplicated scans. Git metadata can be unavailable. The observed Deep Handoff excluded essential ignored backend source and reported `safe_to_resume: false`, with two ignored instruction READMEs accounting for its blockers. That result predates Audit 02. The current engine flags material ignored-source omissions and supports reviewed inclusion of exact ignored text paths. The owner verified the GUI-to-ZIP path on a disposable project. Review each project’s actual coverage and files before resuming.

The backend relocation is documented as having passed Windows sandbox acceptance, having been installed in parallel, and having undergone a reversible launcher cutover. Audit 01 verified supplied source and hash manifests but did not independently rerun the historical Windows backend suites. See [test provenance](TEST-PROVENANCE.md) for the evidence boundary. These earlier milestones do not replace a separate public-backend privacy audit, redistribution review, installer design, or security testing.

The live integrity manifest hashes the private engine files and `Backend/Run-Live.py`. Its trust in the public-tracked `Support/host.py` currently comes from source/Git provenance rather than the same live manifest. The significance of that split is reserved for Audits 05/08.

## Why Python + Edge?

The lightweight Python standard-library host keeps the existing HTML-based interface in a desktop-like window without a larger framework runtime. A distributable Windows installer and definitive taskbar/application identity remain separate release tasks.
