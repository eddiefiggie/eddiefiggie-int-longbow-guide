# Reader recipe and Field Guide preparation — 29 November 2026

Prepared from .9 candidate `e7481ffc4142ce85013eef10a1ce41959d6fc5d0`, while the coordinator reviews #66. Remote main was independently read with `git ls-remote` as `202ae304aeaae1059883fb94ca3464b4a04ab00e`. After #66 merged, remote main was verified as `7ab07122cd54b1e67d48d2923fa704a8d32a5931`. Its tree exactly matched the reviewed .9 candidate; the .10 commit was rebased without content conflicts. The Pacific date/suffix gate passed against this merged base. No merge or deployment is authorized here.

## Preservation ledger

| Area | Change and preserved meaning |
|---|---|
| Entry | Move the existing one-page build before the cover; give concrete feat and Favored Enemy recommendations, with links to the full rules and route exceptions. Keep all prior IDs and detailed progression. |
| Abilities | Owner-selected CON 16 practical target. Neutral 36-point example INT18/DEX14/CON16 costs 32, leaves four flexible; race adjustments and feat/tome requirements still apply. All level-ups remain INT. |
| Favored Enemies | Ordinary Elf/Undead; Scourge Elf/Lawful Outsider/Construct/Chaotic Outsider at Ranger1/5/10/15. These are recommendations, not a measured content-frequency ranking. Explain free Evil Outsider/Fey/Scourge Undead grants separately. |
| Fey Countenance | Correct base +1 save versus spells plus +1 per FE feat, and flat +2 ranged damage. Do not multiply damage by FE count. No purchase changes. |
| Reincarnation | 45 lives played, 90 past-life rewards. Preserve the exact route order and arithmetic; replace only reincarnation trip terminology. |
| Caveats | Remove generalized untested-recipe disclaimers at the owner's request. Preserve HA63 procurement, Gem reset destruction, irreversible crafts, eligibility and concrete conflicts. Build R10 viability is attributed to player experience. |
| PDF | Preserve the approved three-page cover/layout; generate current picks and gear from canonical records. Stable `field-guide.pdf`, title download button and page2/3 online return links. Online guide covers progression; PDF is the endgame field reference. |
| Unchanged | Classes, selected feats, AP/DP purchases and sequences, skills, gear, crafts, augments, filigrees, seven planner captures and published snapshots. Exact hashes in `tools/fixtures/field-guide/protected.json`. |

Historical checks restore the exact prior bytes using a bounded hunk ledger, rather than accepting changed hashes as history. Current semantic and mutation tests separately check the authorized changes. No archived files are rewritten.

## Source boundaries

The following are coordinator-relayed **direct internal Chrome observations**, not new executor observations or in-game tests:

- [Build points, revision 677820](https://ddowiki.com/index.php?title=Build_point&oldid=677820): 18 costs16, 14 costs6, 16 costs10; racial adjustments follow point buy. [Abilities, revision 524405](https://ddowiki.com/index.php?title=Ability&oldid=524405): CON contributes HP and Fortitude.
- [Horizon Walker, revision 721857](https://ddowiki.com/index.php?title=Horizon_Walker_enhancements&oldid=721857): Evil Outsider grant and marked-target interactions. The unchanged purchase schedule grants the selected FE at character11.
- [Shiradi, revision 720961](https://ddowiki.com/index.php?title=Shiradi_Champion&oldid=720961): Enemy of My Own grants Fey; Fey Countenance has flat +2 ranged damage and +1 saves versus spells plus +1 per FE feat.
- [Aasimar Scourge, revision 690304](https://ddowiki.com/index.php?title=Aasimar_Scourge&oldid=690304): free FE Undead. [Favored Enemy, revision 731132](https://ddowiki.com/index.php?title=Favored_Enemy&oldid=731132): matching distinct types stack. Content recommendations are practical judgment, not encounter prevalence measurements.

Approved PDF assets were transferred through the authorized GitHub connector: generator blob `84341bd7186540ec7907e6aa7f3f1f845606d7a3` (14,477 bytes), selection blob `f086d08991b336ea3942736c96e15a66765cd202` (27,914 bytes), cover blob `cba6dd4e634294387f7687ffd5bdd75398692d21` (499,890 bytes). Git blob hashes and sizes were checked. The supplied selection matches the maintained gear record. The portable generator retains the approved layout and uses current canonical facts instead of the supplied stale stamp/workspace paths. No private ownership or progress flags are published.

## Verification and measurement

The HTML text-node word count (scripts/styles excluded, expanded reference tables included) is 34,668 before and 35,060 after: +392 words. This is an actionable-entry/PDF integration, not another reduction pass. Existing long explanations are linked, not copied into a second full build section.

Local Chromium entry-point checks at 1280px and 390px verified keyboard download, exact downloaded PDF hash, seven loaded tree images, same-page anchors, the Favored Enemy reference link and no horizontal body overflow. Desktop/mobile top sections and PDF pages2/3 were visually inspected; three-page PDF content, versions and return links are checked automatically. Browser print output was generated; not every printed guide page was visually inspected. No live deployment or in-game mechanics test is claimed.

The required source/sequence gate remains intact. New checks bind PDF content and generator/source hashes, reject stale manifests and bytes, and enforce America/Los_Angeles date/suffix sequencing against the prior main. Exact final full-suite and hosted-CI results are recorded in the candidate PR; preparation checks are not represented as a deployment.

## Deployment review follow-up

Root review identified that PR-only date/PDF checks could be bypassed by a direct main push or a Pacific midnight rollover. Pages now checks both before upload and immediately before deploy. It compares with the published build; same-build administrative reruns require identical index bytes and a matching manifest of current root pages, display assets and PDF. Missing live evidence, changed same-stamp content or a stale manifest blocks deployment. Unique per-run/per-attempt artifact names and publishing permissions remain unchanged. The reference was the Optimizer deployment gate (workflow blob `117f28f677430c2128422618a82ddbb670f604b2`, gate blob `dd472fecff54d8dfa65273eb9d65098c4ed2695d`), read only; no cross-project dependency or edits. The Guide additionally compares same-build content instead of trusting equal stamps alone.

The FE explanation now explicitly applies +2 per acquired FE feat to attacks against favored targets, rather than tying each +2 solely to its individual named type. This follows the same coordinator-provided current Wiki semantics; no selections changed.

Root directly observed heroic Sinew revision699166 and Petrifying War Bow revision633944 in internal Chrome on this date. Added the missing ML11 Sinew ladder entry (DC45 Will, base20/x3, conditional Elasticity, Lawful negative level, quest chest), reconciled the 10–14 band pointer, and added a clearly optional ML12 Petrifying control row with confirmed-natural20/DC27 Fortitude and its exact three crafting ingredients. This supplies earlier carry guidance, not a gear-selection or PDF change.
