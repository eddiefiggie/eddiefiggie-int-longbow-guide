# Skill synchronization — 11-29-26.8

## Scope and evidence

Main Rogue11/Ranger9 and Scourge Ranger19/Rogue1 retain their class order, feats, enhancement/destiny purchases and gear. Search, Spot, Disable Device and UMD retain their maxima. Open Lock and Tumble now target their full trained maxima; Spellcraft targets its legal cross-class maximum. Heal and Balance are optional leftover spending, without an imposed order. Jump10/Listen13 remain secondary targets. Fighter past-life priorities remain a separate exception; no replacement Fighter allocation was selected.

[Source receipts](../../evidence/skill-sync-sources-2026-11-29.json) are direct internal Chrome observations relayed by the coordinator on 29 November, with exact displayed revisions. This executor did not independently revisit Wiki or test the game. The Skill/tome pages explicitly place tome skill-point credit at the next training step; their level7/8 example is awkward, so the model conservatively uses the tome tier available at the previous character level. Creation INT18 excludes tomes. Level-up INT applies every four levels; gear/enhancement INT does not generate points.

The current selected schedule is in `tools/fixtures/skill-sync/selection.json`. `tools/skill_sync.py` computes rank purchases in half-rank units; its separate validator audits submitted rows against source prices, eligibility, caps, timing and budget. `tools/build_skill_schedule.py` renders the two schedules. The final source receipt is distinct from selected choices.

## Exact outcomes

- Main: 322 non-Human points across heroic levels; six full-cap skills reach23, Spellcraft11 effective ranks. Jump10 by8, Listen13 at12. Every primary skill stays at its legal ceiling through19; the optional last Spellcraft half-rank is not purchased at20.
- Scourge: 296 points; at Ranger1 DD/Open Lock cannot be trained. Search/Spot4, UMD/Tumble/Spellcraft2. Rogue at character2 has13 points versus19 for all desired caps: keep Search/Spot/DD/UMD5, Spellcraft2.5, Open Lock2/Tumble2. The six delayed OL/Tumble ranks cost12 points to recover on Ranger levels. Catch-up reaches14/14 at11, then23/23 at20; Jump10 at13, Listen13 at16. Levels2–11 leave no secondary points.
- Spellcraft stays cross-class throughout both routes. Literal purchased cap at20 is11.5 but gives only+11; selected11 saves one utility point. This is not a claim to reach23 Spellcraft ranks. Ability, gear and epic bonuses are separate.
- Fighter class life: creation48, total262; levels11–20 supply105 versus130 for seven literal maxima, a25-point deficit. Human adds10 in that interval, leaving15 short. Omitting the ineffective final Spellcraft half-rank saves one point, not enough to fix it. Earlier surplus cannot be banked or exceed earlier caps. The previous class-life target priorities are retained; no OL/Tumble sacrifice is newly chosen.
- Optional points must all be spent at the current level. Heal/Balance caps can prevent absorbing every leftover point, especially at creation; another eligible utility skill is then necessary. The schedule is exact for the seven target skills plus Jump/Listen, with explicitly unselected residual spending rather than a fabricated complete all-skills allocation.

## Preservation and verification

Existing snapshots, images, evidence and selection fixtures are hash-protected by `tools/fixtures/skill-sync/protected.json`. An exact .8→.7 reversal permits earlier historical assertions without applying stale priorities to current output. Only historical tests use that reversal; new tests read and mutate the current schedule. Existing literal class/feat tables and everything from Enhancements onward remain byte-identical.

Focused tests check every level, all caps and costs, source revisions, no tome at creation, next-level tome timing, Human bonus, literal-versus-effective Spellcraft, unavailable Scourge skills, delayed catch-up, and the Fighter lower-bound deficit. Mutations reject overspending, point banking, wrong classes, wrong prices, early tome credit and false Spellcraft caps. The existing tree-source/sequence/render gate passes unchanged.

Local Chromium checked the actual homepage Skills link and schedule disclosure at1280px/390px: two20-row schedules, no page errors/document overflow, all seven planner images decoded. Full expanded A4 print rendered119 pages. The tables retain the guide's horizontal scrolling layout on narrow screens. This does not test in-game training or certify every race/archetype's point budget. [Browser receipt](../../evidence/skill-sync-browser-2026-11-29.json).

Task-reported startup: origin `eddiefiggie/eddiefiggie-int-longbow-guide`, detached HEAD and live `refs/heads/main` both `1c96647627f7fc96ad09a9dc660cc3211f200a2c`, clean status, checked with local Git and ls-remote before creating `docs/skill-sync-20261129`. No merge or deployment. Exact final tests/CI are recorded in the draft PR, not presumed here.
