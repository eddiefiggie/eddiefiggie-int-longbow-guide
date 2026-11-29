# AGENTS.md — INTiana Guide

Maintain the DDO Intelligence-based longbow/trapper guide, its gear recommendations, models, evidence, generated references and published history.

## Working approach

Use the owner's current task and global collaboration preferences as the authorization boundary. Work proactively and independently on routine research, implementation, tests, repairs, documentation and coordination within the assigned scope. Use judgment rather than mandatory paperwork or repeated approvals. Escalate material changes to scope, project direction, architecture, primary user workflows, significant security/privacy risks, destructive actions or financial commitments. Respect explicit limits, platform requirements and repository protections.

## DDO Wiki is the source of truth

- Confirm material game-mechanics claims directly against [DDO Wiki](https://ddowiki.com/): exact item and version, minimum level, bonuses and their types, stacking, prerequisites, eligibility, set bonuses, crafting, and interactions as relevant.
- Cite the precise pages, record observation dates or revisions where available, and distinguish directly verified facts, derived calculations, conditional results, assumptions and unknowns. Consult prior evidence before reopening a ruling; recheck current sources when evidence changes.
- Official release notes and in-game observations may clarify or identify conflicts in the Wiki; do not silently substitute another source or guess missing values. Disclose unresolved discrepancies and keep uncertain values out of certified totals or solver inputs until adequately supported.
- Verify mechanics independently of software results. Passing tests or an optimizer output proves software behavior, not game rules.

## Project knowledge and scope

- Consult relevant current implementation, `README.md`, `docs/knowledge-base/` (especially MECHANICS, PRINCIPLES, DECISIONS, MAINTENANCE), evidence, tests and GitHub Issues/PRs as needed. Historical records are context, not necessarily current instructions.
- Preserve selected build decisions, documented racial/iconic exceptions, feat identities and A-074 scope. Distinguish proposed alternatives from published recommendations. Validate gear selections, crafting and augment eligibility, conditional mechanics and bonus interactions independently against the Wiki, not just the DDO Loadout Optimizer.
- Preserve traceable evidence and distinguish certified totals from estimates. Maintain claim coverage honestly; verify applicable prerequisites and interactions before asserting a complete or 100% validated result. Reconcile affected prose, tables and generated outputs when mechanics change.

## Architecture and maintenance

- `index.html` is the current guide; `img/` holds images; `versions/` contains published snapshots; `heroic-crafting-print.html` is generated; `tools/` holds builders/tests; `evidence/` and `docs/knowledge-base/` hold source records.
- Prefer incremental, accessible changes. Preserve unrelated work, historical snapshots, source evidence and model invariants. Do not weaken tests or preservation safeguards merely to pass checks.
- For actual guide changes, follow the README's builder workflow: update applicable build stamp, audit outputs, crafting sheet and new snapshot. Use the snapshot builder (it rebases paths); do not overwrite published history. Documentation-only changes need not regenerate unrelated guide content.

## Verification and release

- Build IDs use the current date in `America/Los_Angeles` (Pacific time, including DST), never the executor’s UTC date. The first new build on each Pacific calendar day is `MM-DD-YY.1`; subsequent builds that day increment the suffix by one. Check the latest assigned build before choosing the next suffix. Never restamp already-live artifacts or historical archives. Recheck the Pacific date before publishing a new candidate; a date rollover requires a new candidate stamp and regenerated current outputs, not edits to published history.

- Apply focused checks appropriate to the change and run the documented suite as applicable:
  `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tools -p 'test_*.py' -v`.
- Check rendering, accessibility, print layout, source evidence and mechanical interactions where relevant; distinguish successful, failed, unrun and unavailable tests. Compare complete affected outputs when preserving model behavior.
- Use GitHub Issues and PRs as durable records. Resolve routine decisions autonomously within scope, inspect the diff and applicable CI/review checks, and follow existing release requirements. Guide checks run on PRs; Pages publishes from main, including documentation-only merges. Verify deployment and the live result when relevant, without assuming workflow existence proves enforcement.
- Preserve security and privacy, avoid secrets in GitHub, and keep personal and professional contexts separate. Use proportionate documentation and report the changes, verification and outstanding limitations.

## Required enhancement and destiny release gate

- Before every release, run `PYTHONDONTWRITEBYTECODE=1 python3 tools/check_tree_sources.py` and the full Guide suite. This gate compares selected nodes with independently reviewed Wiki reference records, then simulates every ordinary/Scourge enhancement purchase and destiny purchases through 91 points. A missing source field or conflicting unresolved prerequisite blocks release; a matching self-authored plan is not independent evidence.
- When purchases or source rules change, refresh the affected exact Wiki rows in internal Chrome, recording observer, observation date/revision, selector, tier/core, maximum ranks, each rank’s cost, progression and level/class/prerequisite gates. Retain discrepancies and distinguish conservative resolved gates from source text. Do not infer maximum ranks from selected ranks.
- Regenerate affected planner visuals from checked data; retain image/source hashes and label planner captures accurately. Verify current prose, tables, purchase order, accessible planners and image metadata against the reviewed references. Preserve published images and snapshots. Passing software tests is not in-game certification.

## Field guide and reader release contract

- Keep `field-guide.pdf` at its stable URL and link it below the title. Preserve the approved four-page Scourge layout (cover, setup/feats/skills, exact trees, gear) and its clickable online return link. Run `tools/build_field_guide.py` after relevant edits, then `tools/check_field_guide.py`. The gate compares selected classes/feats/skills, all seven tree picks, gear/augments and source hashes with the PDF manifest and extracted content; a matching version alone is insufficient. Refresh and review the frozen craft/filigree shorthand when the gear selection changes.
- Before publication, run `tools/check_release_stamp.py --base-ref <previous-main-sha>` using the actual previous main. The check uses America/Los_Angeles including DST and requires same-day increments or `.1` on a new day. Unchanged-guide administrative reruns and historical files are exempt. Recheck the candidate date at release; never restamp published history.
- Put concrete recommended choices first, with links to one detailed explanation. Use life/lives for characters played and past-life rewards for bonuses earned.

- Pages must run the PDF gate and `tools/check_pages_release.py` both before upload and immediately before deployment. The latter reads the published build, checks the current Pacific date, and permits a same-build administrative rerun only when `index.html` and the complete current content manifest match the published release. Regenerate `release-content.json` with `tools/check_pages_release.py --write` after all reader/PDF builders. Missing published evidence or stale content fails closed; keep unique run/attempt artifact names.
