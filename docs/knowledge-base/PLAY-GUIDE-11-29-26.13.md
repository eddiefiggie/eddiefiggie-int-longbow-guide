# Player-first play guide — 11-29-26.13 candidate

Base: published main `1737240766c171172002e54707384a4224f8f39d` (.12). Startup used local Git remote/HEAD/worktree inspection and a GitHub main-ref read; the new isolated `docs/play-guide-13` worktree began at that exact SHA. These are task-reported observations. No merge or deployment is part of this task.

## What changed

The front recipe gives concrete choices and linked schedules. How to Play now asks what opportunity is available: a priority target, aligned pack, Epic Strike, sneak window or helpless target. It connects those decisions to selected gear, feats and abilities instead of prescribing one fixed sequence. Party/solo positioning, trapping and actual level unlocks have distinct short sections. Exact ability and defense tables remain canonical references.

Repeated preparation/rotation paragraphs were consolidated. Categorical claims that a potion is worthless above R3, that traps are safe by design, and a frequency ranking unsupported by encounter data were removed; exact healing percentages and conditional defenses remain. No new encounter-frequency or performance claim is made. Glossary, critical-profile arithmetic, Doubleshot accounting, gear-overlap detail and R10 arithmetic are expandable; existing deep links open the containing disclosures. All prior anchors and external source links remain.

## Claim preservation

The [machine-readable ledger](../../evidence/play-guide-2026-11-29.json) binds every pre-existing table except the revised four-step front navigation table, all selected input files, prior images and snapshots. New tests exercise actual current play conditions; the separate exact .13→.12 reconstruction preserves historical contracts rather than rewriting their baselines.

- No class, ability, feat, skill, AP/DP, gear, craft, augment or filigree selection changed.
- Ordinary and Scourge paths, 76–91 DP extension, source-reviewed purchase gates and all seven planner images remain unchanged.
- Legendary Trick Shot/Arborea slot qualification, Seeker type and Volley INT conflicts, HA63 procurement and other concrete limits remain intact.
- Source authority is retained direct-Chrome evidence supplied by the coordinator, not new browser research or in-game tests. See the .12 audit, destiny planning, Quarry and Chords receipts in the ledger. The situational advice is explicitly tactical judgment; source-backed rules remain linked to their detailed explanations.
- The 3-page PDF retains the cover, build reference and fully crafted/slotted endgame gear. Only its version/content digest is refreshed. It contains no combat sequence, and pages 2–3 keep visible return links.

## Verification

Measurements and final candidate checks are recorded after the final render. The draft PR records exact hosted CI status; this document does not preclaim it.

Final text counts (same Chromium DOM method, scripts/styles/navigation excluded): expanded body **33,189→32,864** (325 fewer, 0.98%); default visible reading **25,318→23,025** (2,293 fewer, 9.06%); expanded play section **5,013→4,705** (308 fewer, 6.14%). The default reduction includes moving reference detail into disclosures; the expanded reduction measures actual removal.

Desktop1440×1000 and mobile390×844: no JavaScript errors, no page overflow, all eight images load, prior IDs retained and reference deep links open disclosures. A fresh-click check exposed image layout shift: existing lazy tree images expanded above the target. Eight CSS aspect ratios now reserve their actual dimensions; cold-load clicks land at How to Play on both viewports. No image content or planner source changed. Browser print rendered; all three PDF pages were inspected, with unchanged cover bytes, clear return links and no overflow.

The initial local broad run was stopped after known current-wording contracts failed; it is not reported as a pass. Failures identified the condensed Shadow Loss paragraph, the retained Spectral level limit, marked Fortification prose, movement/escape wording and an additional valid Watchful Eye link. These were reconciled without changing source rules or removing negative controls. Final focused suites passed 84 tests; mandatory exact-head hosted full CI is reported in the PR.
