# Skill integration after the ruby release

Candidate 11-29-26.9 starts from `202ae304aeaae1059883fb94ca3464b4a04ab00e`, the published .8 ruby-note release. PR #64 was based on `1c96647627f7fc96ad09a9dc660cc3211f200a2c`; its different .8 snapshot caused a real add/add conflict after #65 merged. The published .8 snapshot is unchanged. The reviewed skill schedules are reproduced without selecting new compromises.

## Current behavior

Main and Scourge finish with Spot, Disable Device, Search, UMD, Open Lock and Tumble at 23 trained ranks, and Spellcraft at 11 effective ranks. An optional 11.5th purchased rank has no additional effective bonus. Scourge Open Lock/Tumble catch up at level 11. Jump 10 and Listen 13 remain secondary; Heal/Balance consume legal leftover points without a fixed priority between them. Fighter past lives remain a separate exception; no new compromise was chosen.

The ruby paragraph retains the published Cold/Electric alternative and same-type Spell Power overlap, and adds the selected Acid/Shock distinction and active-imbue rule. The coordinator's direct internal Chrome receipts for Acid 737802, Shock 737947, Frost 737860 and Arcane Archer 730899 replace the stale player-facing access-failure statement. The +166 Spell Power ruby evidence remains the retained evidence described in `evidence/bow-ruby-mechanics-2026-11-29.json`; this executor did not independently reread those pages or test game behavior.

## Preservation and validation

`skill_integration.py` produces exact historical views of both the published .8 and the earlier skill candidate. Existing historical mutation checks remain active; current skill/ruby assertions read the actual candidate. The published .8 snapshot has an independent fixed blob-hash assertion. The guide source gate still checks all seven current planner captures and every purchase sequence.

The original skill browser receipt is historical evidence for PR #64. `evidence/skill-integration-browser-2026-11-29.json` records the new candidate's desktop/mobile navigation, both schedules, seven images and print generation. Passing software checks does not validate in-game behavior. Final test counts and exact hosted CI are recorded in the candidate PR.

## Queued separate iteration

The approved PDF, title download link, endgame/reincarnation positioning, actionable How to Build overview, CON16 target, favored-enemy recommendations and Fey Countenance correction, life/reward terminology and blanket-disclaimer cleanup will follow in a separate reviewed revision. No such deferred change is implied by this skill integration.
