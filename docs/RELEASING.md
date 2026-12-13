# Preparing a Continuity Studio release

## Identify the target

Distinguish the public preview, original desktop installation, active Explorer profile and isolated test builds. Review [status](../STATUS.md) and [security](../SECURITY.md). Record the exact commit, clean state, private manifest, launcher and package hashes. A changed document or executable requires reconciliation before proceeding. Keep staging outside the repository.

## Rehearse on Windows

1. Close other release rehearsals. Use the matching private archive and its supplied PowerShell 7 block from any directory. Keep the existing checkout, launchers, backend and previous profiles in place. Use Windows x64 with WebView2, .NET Framework 4.8, Git, Python 3.10 or later and PowerShell 7.4 or later for the current owner checks.
2. Confirm the block verifies the download and every staged file. Setup reads the installed baseline, copies only pinned engine inputs and exercises disposable projects. Let the rehearsal windows finish automatically. For the separate owner verification, review the strategic packet and confirm only the intended local export.
3. Require all suite totals without skips, both native phases and independent output comparisons. Check the workspace Git paths and revisions, Organization integrity and size mode, Deep member bytes and exclusions, original strategic packet bytes, exception reporting and absence of automatic pairing. Review the local receipt and retain private logs. Missing evidence is a hold.
4. If interrupted, keep the failed staging folder for diagnosis and use a fresh extraction. Never reuse a partial acceptance record. The original launcher continues to open the installed beta.

## Separate approvals

For side-by-side activation, verify the retained launcher and record whether a separate recovery copy exists. Before replacing an installation or migrating data, arrange a separately approved backup and compare a disposable restore with the recorded baseline. Verify which project registrations and strategic export the owner approves. Check project moves in both directions and resolve stale inventory or other owners' outstanding migration steps. Do not infer approval from a successful rehearsal.

Deploy only from a separately approved clean profile. Add a separate shortcut and retain the original launcher and profile. Verify every dependency pinned by the maintenance coordinator before and after the change. Check the current strategic packet against its clean local commit. Test the manual approval gate and compare the inner ZIP byte for byte. Record the exact switch and inverse, preserve existing preferences, then verify the real entry point and outputs in the authorized scope. If verification fails, close Explorer, resume through the retained launcher, preserve new reports and inspect differences before any restore. A launcher rollback alone cannot undo generated reports.

For documentation-only publication, limit the staged change to the reviewed Markdown files. Confirm that demo resources, runtime files and private records are absent from the diff. For publication, review the exact public diff in a clean checkout, run the [project checks](../AGENTS.md), verify the fictional demo offline and get separate approval. Keep all private operational source and records out of the public diff. Update [release notes](../CHANGELOG.md) only for the artifact actually shipped.
