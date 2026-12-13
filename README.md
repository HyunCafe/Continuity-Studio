<div align="center">
  <img src="GUI/continuity-studio.png" width="88" alt="Continuity Studio icon" />

# Continuity Studio

**A streamlined Windows interface for workspace maps and AI development handoffs.**

*Public UI preview · Private Windows Explorer · Personal use*
</div>

![Continuity Studio interface showing a fictional Deep Project Handoff sample and its coverage result](assets/continuity-studio-preview.png)

> **What you're seeing:** This screenshot and the animation below were captured from the **public demo**, using fictional project names and simulated results. They do not depict real outputs or a public production release.

## Start here

Use the public preview below to explore three simulated workflows. Its screenshot and GIF describe the demo. The private **Explorer** installation adds a folder browser, change comparison and a fourth workflow for assembling a Co-Lead handoff from explicitly approved inputs. The owner verified all four workflows on Windows and activated Explorer alongside the earlier desktop version.

Check [current status](STATUS.md) for the next decision, [release notes](CHANGELOG.md) for user-facing changes and [release checks](docs/RELEASING.md) for the evidence required before any deployment. [Project instructions](AGENTS.md) cover development and testing.

## Three workflows in the public preview

| Workflow | Purpose |
| --- | --- |
| **Structure Map** | Orient another session to a whole development workspace or an individual project. |
| **Organization Audit** | Examine a readable folder hierarchy, collapsing technical clutter rather than deleting it. |
| **Deep Project Handoff** | Prepare project source, instructions, Git context, and coverage evidence for continuation. |

The UI includes searchable projects, dark/light themes, contextual settings, delayed plain-English hover help, and differentiated complete / needs-review / unknown / failure states.

### Interactive workflow preview

![Animated demo switching between Structure Map, Organization Audit and Deep Project Handoff with simulated outcomes](assets/workflows-demo.gif)

*Short silent GIF captured from the public HTML demo. No projects are scanned and no files are generated.*

## What you can run

**Public GitHub checkout — demo only.** This repository contains the user interface, a restricted Python standard-library host, synthetic tests, and docs. Its `Launch Preview.cmd` uses fictional project data and does **not** bundle or activate the PowerShell backend. It is not a live installer.

**Owner's local Windows Beta — working integration.** The interface has been integrated with the existing **AI Development Continuity v3.1.0-rc9** PowerShell engines. The GUI, host and relocated engines share a local installation. Its original launcher remains available. The previous installation was archived for rollback. **The local backend is not included in public Git commits.**

**Private Explorer installation.** Open Continuity Studio Explorer from Start. Select a folder or project in Development. Use Refresh HEADs to compare known repositories and Update folders after moves. The native window reuses the existing engines and adds Co-Lead Handoff. Its local supplement preserves the accepted strategic packet. Preparing a handoff never saves a strategic decision.

### Try the public demo

On Windows 11, double-click **`Launch Preview.cmd`**. Alternatively open **`GUI/index.html`** in a browser to explore the interface without a host.

The standalone window launcher uses **Python 3.10+** and **Microsoft Edge**. The Python host has no third-party package requirements, and the interface does not fetch remote fonts, scripts, or CDN assets.

To run the synthetic host suite, double-click **`Run Tests.cmd`**. Optional browser tests require separate Playwright tooling. No private workspace or live PowerShell engine is needed.

## Private Windows outputs

The Structure Map and Organization Audit produce their established Development-root files. Deep Project Handoff writes ZIPs and coverage evidence under the local backend's report directory. Backups, diagnostics, and generated output remain outside public Git commits.

## Validation and known limitations

**Explorer on Windows (December 13, 2026)**

The Start Menu shortcut opened the live folder index. A missing revision can mean an empty repository, a linked checkout or unreadable metadata. Compare the same paths in a Git-enabled Structure Map before treating a missing revision as lost history. A matching revision alone does not establish a clean working tree.

**Verified locally on Windows (November 18, 2026):**

- **40/40** relocated-host tests and **7/7** disposable real-engine sandbox scenarios passed.
- The live Windows application discovered real projects and generated outputs for all three workflows; the root launcher, engine hashes, and source Git checkpoint were checked during migration.
- Workspace reports correctly flagged an untraversed directory junction/link. Some repositories also lacked accessible Git metadata. **Needs Review** is an intentional coverage warning, not a GUI crash.
- A Deep Project Handoff of Continuity Studio itself produced its three files, but its coverage was **not safe to resume**: locally installed Git-ignored backend source and required README instructions were omitted. That limitation is not concealed by a successful process exit.

The local beta now supports reviewed inclusion of individually selected Git-ignored text files. In Deep Source mode, leave **Honor .gitignore** on, enter exact project-relative paths, preview them, inspect their contents, then approve the selection. The engine checks the approved bytes again during capture. Turning **Honor .gitignore** off is a separate advanced option that can include other eligible ignored files without individual review.

**Audit status:** Audit 01 (architecture and baseline integrity) was independently reconciled as **PASS WITH CONDITIONS**. It is not a general security certification or production release. The audit's source/publication boundary findings remain open for later sections. A tracked `/Backend/` ignore rule now reduces accidental staging, but Git ignore rules are not a confidentiality or distribution control.

See [audit status](docs/AUDIT-STATUS.md), [findings register](docs/AUDIT-REGISTER.csv), [test provenance](docs/TEST-PROVENANCE.md), [architecture](docs/ARCHITECTURE.md), and [roadmap](docs/ROADMAP.md) for the implementation boundaries, evidence and next steps.

## Structure Map enhancement — December 2, 2026

The private Windows backend now annotates both exhaustive and compact trees with Git branch, working-tree status, latest commit hash, commit date, and cached upstream status. Documentation pointers recognize `.ai/state.json` and exclude backup copies.

Owner-run Windows validation: **42 passed, 0 failed, 1 skipped** (symlink privileges unavailable). Live engine hashes were verified before and after installation, and actual workspace export acceptance was completed.

Upstream comparisons are offline and may be stale. Coverage exceptions remain explicit. The public preview does not include the private backend.

## Structure Map and commit tracking — December 6, 2026

The original desktop launcher opens on Structure Map. Generate a workspace map, then open `DEVELOPMENT-MAP.md`. The first Git-enabled scan establishes a baseline. Refresh the same scope to see which repositories changed HEAD, switched branch at the same commit, appeared or disappeared since the previous scan. The map links to a local report with up to five recent commit subjects, dates and hashes per repository. Commit subjects and the comparison snapshot stay outside the compact ZIP.

Each selected directory has its own baseline. Choosing **Skip Git details** preserves the last local checkpoint for the next Git-enabled refresh. A changed HEAD can indicate new commits, a checkout or a history rewrite. Upstream status still uses cached local refs.

The owner verified the December 6 host, local launcher and all three workflows on Windows before this commit-tracking update. The follow-up was exercised in a disposable workspace through the browser, local host and PowerShell engine.

### Local workflow changes · December 11, 2026

- If the project list fails to load, workspace maps remain available. Reload to retry the picker. Only the most recent run has live Open buttons.
- Structure Map recognizes the first commit after an empty branch was observed. A previously unreadable HEAD is labeled separately. Losing access to the Git executable preserves the last comparison baseline. Scans still use local refs.
- Keep personal notes outside the generated reports. Unexpected entries block inventory replacement. Organization lists skipped paths, flags incomplete size totals and checks for edits on refresh.
- Deep **Context only** includes documents, selected configuration files and metadata. Git patches are limited to **Source**. If Git ignore rules cannot be checked for a repository, the default capture withholds project files and patches. Review all packages for private material before sharing.

## License and sharing

This project is currently **publicly viewable but not licensed as open source**. There is no open-source license grant; ordinary copyright protections apply. We may evaluate a license after the first public-release review.

Copyright © 2026 HyunCafe. All rights reserved at this stage.
