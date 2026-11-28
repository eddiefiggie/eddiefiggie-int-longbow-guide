# Selected hybrid build — 28 November 2026

The current 80 AP recommendation is Horizon Walker 41, Deepwood Stalker 15,
Harper 14, Arcane Archer 10. Both former Thrill of the Hunt ranks fund AA
Elemental Damage (+2 bonus imbue dice/+5 Universal Spell Power). Favored Defense
remains the fifth low-tier Deepwood point; Sniper Shot and the early trapper
route remain intact. Awareness ranks 1–2 move to level 17; Favored Hunter 3
is bought at 18, Awareness rank 3 and Elemental Damage at 19, with one AP
banked for the level-20 capstone/core purchases. Racial/iconic delayed Ranger
eligibility and the Scourge Harper exception remain in the guide.

The 76 DP split remains Shiradi 35, Shadowdancer 27, Fatesinger 14. Flickering
Fingers 3 replaces Whirling Wrists 3 at level 27 for the same three points.
The maintained record is `tools/fixtures/hybrid-build/selection.json`; its
milestones include all heroic and epic cumulative budgets and banked points.
`tools/test_hybrid_build.py` checks budget arithmetic, the changed spend gates,
rendered purchase timing and bonus/base dice separation. It does not prove
all historical prerequisites or certify live game behavior.

Patience remains the default level-27 feat and the critical profile uses it.
Epic Precision, Metalline and alternative epic/legendary feats are conditional
choices, not simultaneous selected benefits. Spellcraft follows trapping and
UMD requirements; no universal per-life skill budget is newly certified.
Use Frost/Cold or Shock/Electric with matching gear support and target defenses.

Reported finished gear gives four bonus imbue dice; Scion one, AA two and
Shiradi three produce ten bonus dice plus one active base die on Neutral.
The supplied Harbinger selection adds two bonus dice while Chaotic, giving
12 bonus / 13 active dice. Optional Long Shadow +2 is separate: Neutral becomes
12 bonus / 13 active; Chaotic becomes 14 bonus / 15 active. Stay Loud's seven-bonus-dice
threshold excludes the base die. Dark Imbuement and weapon procs remain
separate damage channels; hypothetical per-hit arithmetic is not DPS.

## Source status

Observed 2026-11-28: the directly retrieved [AA Wiki page](https://ddowiki.com/page/Arcane_Archer_enhancements)
was a cached page marked 2.4 years old, with no revision available. It supports
Elemental Damage's 2 AP cost, two bonus dice, five Universal Spell Power and
five-spent/Tier-1 prerequisite, plus Morphic's Ranger-3/five-spent gate.
It is not evidence of fresh live behavior. Direct requests for Shiradi,
Deepwood, Epic Precision, Patience, Harbinger and Spellcraft failed via web;
a direct Shiradi HTTP request returned status 202 with zero bytes. Those
updated claims were initially attributed to supplied task reports. Subsequent
independent direct observations by the coordinating reviewer were relayed on
28 November and recorded in the [Wiki review receipt](../../evidence/hybrid-wiki-review-2026-11-28.json),
with exact page links and observation scope. This task did not perform those
successful browser observations. Do not convert passing software tests into
mechanics certification or claim a global DPS optimum.

Earlier screenshots and dated audits are historical where their selections
changed. The level-15 and level-20 gear recipes remain selected and unchanged
by the AP/DP update.
