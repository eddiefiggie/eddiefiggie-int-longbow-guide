# Selected choices and open questions

## Leveling refinement — 28 November 2026

Owner approved retaining both level15/20 kits, adding heroic skill gems at15 and the ordinary elemental weapon-ruby exception from20. No endgame or AP/DP changes. Optional quiver and crafts retain their speed/save opportunity costs. Solar Search/Spot at20 overlaps the larger Raven’s Eye Artifact bonus; no incremental benefit is counted. The source report’s original skill-only restriction is superseded only by the explicitly approved level20 exception. [Evidence and unresolved source checks](../../evidence/leveling-strategy-2026-11-28.json).

The [Guide](../../index.html) is the reference for selected feats, class routes, past-life sequence and equipment. On 15 November 2026 the owner requested the guide and prioritized affixes be updated from the completed Wisdom loadout. The [Wisdom artifact record](WISDOM-ARTIFACT-LOADOUT.md) defines that provisional modeled selection, exactly one Minor Artifact, the event exclusion/Festive exception, and the separate unverified ring-DEX option. This changes a gear-affix priority and selected equipment, not base ability allocation, class split, feats, enhancements, destinies or control mechanics. Implementation, PR, merge and deployment remain separate states.

The [A-074 Queen of Rot BASIC recipe](A-074-QUEEN-BASIC.md) remains the historical comparison baseline, preserved in build 11-09-26.5. Its relayed source limitations are not repaired merely because Queen remains in the new outfit. An owner-selected recipe is not a source-certified or globally optimal build.

## Selected build 11-28-26.1 — 28 November 2026

Historical implementation event (28 November 2026): the owner requested the specified enhancement/destiny updates and replacement of the published endgame gear. The approved immutable base is `6a2df06c585daac2ee00b567fc29c7a87a24e36a`; explicit remote sync, a fresh isolated branch and a draft PR are authorized. Merge and publication remain excluded from this task.

Current release selection: build **11-28-26.1**, not a statement of deployment. PR #51 was opened as a draft on 28 November; that review state is distinct from the selected build.

The selected 80 AP layout is 41 Horizon Walker / 15 Deepwood Stalker / 14 Harper / 10 Arcane Archer. Elemental Damage replaces two Thrill of the Hunt ranks. Flickering Fingers replaces Whirling Wrists at the same destiny cost. Patience remains the default; Epic Precision is a conditional offensive alternative requiring a target-specific comparison. Optional Metalline, destiny-feat and Scion alternatives remain conditional rather than simultaneous selected benefits.

The hybrid retains exactly one Minor Artifact, distinct rings and Paralyzing. Festive ability diamonds are the only event exception; no augment-set bonus is selected. The 13-item model does not select a quiver. Proposed filigrees and optional quiver utility stay outside gear totals. Level-15/20 recipes and unrelated class-life choices remain unchanged. Transferred solver results and retained Wiki evidence are not independent in-game validation. See the [integration record](../../evidence/hybrid-integration-2026-11-28.json).

## Selected recipe draft — 18 November 2026

The owner approved one bounded draft PR for the final level-15 Wallwatch, level-20 University and level-36 Sinew–Rocard recipes. Isolated work, delegation, commits and the draft PR are authorized; merge and deployment are not. The immutable base is `96e937aa57171be6a211136d50e01050b19cb744`.

The new endgame choice replaces the previous Salt/Calamitous/Yeenoghu selection; its historical optimizer receipts and source-qualified Quickblade proof must not be applied to the new kit. The new report-based model is not a replay or mechanics certification. The exact Skull +16/+15 INT and Quality Deadly +4/+3 alternatives remain visible, as do the Armor-Piercing46 versus normalized76 trade and conditional Healing Amplification63 procurement. See the [task evidence record](../../evidence/gear-recipes-2026-11-18.json).

## Approved acquisition-evidence exception — 15 November 2026

**Scope: Sapphire of Healing Amplification +63, minimum level 36, only.** The
owner reported that Randall Lyric appears to offer the augment and explicitly
accepted an exception to the missing independent acquisition evidence. Retaining
this exact augment in the selected Wisdom loadout no longer depends on obtaining
that acquisition capture; this one procurement-evidence gap is accepted, not
independently resolved.

Record the vendor as **owner-reported, not independently verified**. No exact
vendor location, price, current stock, in-game observation time or new Wiki
revision was supplied. The retained item page's missing location is not proof
that the item is event-only, nor does this decision establish that the Wiki is
incorrect. A later exact source capture may improve the evidence, but is not a
remaining requirement for this accepted procurement exception.

This is **not an additional event-item exception**: the no-event/limited-time
rule and existing Festive ability-diamond exception are unchanged. It does not
waive checks of the augment's effect, bonus type, stacking, level or sockets;
promote source grades or totals; change equipment or priorities; or close any
other crafting, provenance, conflict, character, DPS or browser-QA requirement.
PR #47 remains a draft; this decision does not authorize merge or publication.
Original evidence records retain their dated conclusions. See the
[current evidence map](../../evidence/wisdom-loadout/README.md) for the distinction
between the accepted acquisition risk and unchanged mechanics evidence.

## Approved bounded recipe-proof implementation — 15 November 2026

The owner selected option 1 after design review: implement a multi-source proof
route only for the four fixed selected Chains component IDs, check the remaining
source gaps, and integrate complete proofs into existing **draft PR #47**.
Routine implementation, source checks, tests and draft updates are authorized;
merge and publication are not.

The accepted contract separates host/channel, Legendary recipe and category
membership/type evidence, preserving their original contexts and provenance.
It rejects incomplete, asserted, unknown-version, hybrid or out-of-scope proofs,
including attempts to delete a Chains proof and fall back to an unrelated direct
source. Two complete proofs qualify Combustion and Quality INT; Fortification
and Spot remain withheld. Component qualification cannot create a stacking edge.

The selected gear, one Minor Artifact, 32 priorities, numeric/core tuples,
full-kit level36 floor and seven interaction rules remain unchanged. There is no
new solve, broader event/acquisition exception, crafting action, purchase,
critical-range or DPS claim. The [dated integration receipt](../../evidence/wisdom-loadout/recipe-proof-integration-2026-11-15.json)
and [mechanics boundary](MECHANICS.md#bounded-selected-recipe-proofs--draft-build-11-15-264)
distinguish the new source-derived qualification from unresolved live mechanics.

## Approved seven-INT evidence integration — 15 November 2026

After the consolidated read-only audit, the owner selected option 1: integrate
the seven source-supported INT definitions into the existing draft, record the
historical Slavers Spot evidence without promoting it, regenerate affected guide
outputs and run checks. The [integration receipt](../../evidence/wisdom-loadout/int-evidence-integration-2026-11-15.json)
records the implementation and actual verification separately from this approval.

The existing direct-source validator and all seven interaction rules are
unchanged. This decision does not approve a generic different-types-stack rule,
a current Chains Spot/Fortification qualification, a certified INT/DPS total, a
new solve, or changes to selected equipment, priorities or exceptions. Exactly
one Minor Artifact remains selected; the Festive-only event exception and narrow
HA63 procurement-evidence exception remain distinct. Routine draft integration
is authorized; merge and publication are not.

## Approved bounded INT-interaction integration — 15 November 2026

The owner selected option 1 after the read-only stacking/type audit: add the
ten-pair INT rule and fresh Fortification interaction evidence to **draft PR #47**,
preserve Chains exclusions, regenerate affected outputs and run checks. This
authorizes the narrow rule integration and draft update, not merge/publication.

The two new rules are additive. The original seven rules and source records
stay literal. Tip 179 is applied only to the ten pairs among five selected
gear-INT members; it is not a generic different-types default. Completeness
also requires the unchanged entire nine-definition INT family, including the
two suppressed inputs, with real source bytes checked by the public calculation
entrypoints. This safeguard closes the independent review's false-completeness
finding without widening the approved interaction scope.

The derived +37 is the existing selected-gear sum, not additional INT, a
character score or DPS/critical-range certification. The separately observed
Fortification interaction does not qualify Chains or Queen. Spot and
Fortification input gaps stay open. Gear, one Minor Artifact, all priorities,
model values, Festive-only event exception and HA63 acquisition-evidence
exception are unchanged. No new solve, crafting or purchase is authorized by
this selection. See the [current integration receipt](../../evidence/wisdom-loadout/int-stacking-integration-2026-11-15.json).

## Approved bounded offensive corrections — 15 November 2026

The owner selected option 1 after the completed read-only offensive audit:
integrate supported source records and current explanatory corrections into
**draft PR #47**, regenerate the required outputs and verify the change. This
authorizes the bounded draft update, not a new DPS-model design, optimizer solve,
merge or publication.

The current guide may reconcile Precise Shot plus Improved Precise Shot's 2×
operative ability modifier, separate Know the Angles, named imbue contributions
and their level/alignment/activation conditions, Feywild purchase timing and
representative critical bands, historical score units and limitations, current
armor alacrity overlap, Doubleshot damage language and the common-mitigation
Reaper rationale. Current illustrative arithmetic follows the corrected inputs;
frozen historical model bytes and complete results remain unchanged.

The level- 30 feat-and-tree imbue subtotal remains 4d6 while Chaotic / 2d6
otherwise. The Emerald-equipped subtotal is 5d6 / 3d6 only when its selected
ML34 boots are equipped; the full selected kit is ML36. Archived rankings and
superseded Summer's End notes retain their historical content.

Selected gear, crafts, sockets, one Minor Artifact, all 32 priorities, calculator
components/rules/results, original claim grades, snapshots and approved
exceptions remain unchanged. New source summaries do not automatically satisfy
the ledger's exact raw-source qualification contract. Fire Spell Power
applicability to selected Flaming is distinct from complete character damage,
weapon-rider/proc scaling or a winning bow. See the
[offensive integration receipt](../../evidence/wisdom-loadout/offensive-integration-2026-11-15.json)
for actual implementation and verification.

## Approved bounded Fortification/Spot integration — 15 November 2026

The owner selected option 1 after the completed read-only review: integrate
exactly `queen-fortification`, `heroism-spot` and `luck-spot`, plus the exact
Heroism/Luck Spot pair, into **draft PR #47**. Required regeneration and
verification are included. This authorizes the bounded draft update; merge,
publication, purchases, crafting and a new optimizer solve remain separate.

Queen's definition uses its actual own-item label/popup association. Each
augment's own skill-check definition is combined with separately retained
Skill/Spot membership and the unchanged selected placement. The approval does
not permit reconstructed quotations, a general stat synonym, a universal
different-types rule, or new qualifications for the Queen's other effects.
The [16-observation register](../../evidence/wisdom-loadout/fort-spot-sources-2026-11-15.json)
remains the exact investigation record, including its original read-only scope;
the later integration has its own receipt.

The existing nine rules and exact INT family guard are preserved. Add exact
two-ID Fortification and three-ID Spot family guards so an omitted, renamed,
duplicated or changed selected input cannot manufacture a complete total.
Both Chains IDs remain unknown/excluded. The level-36 supported subsets may
show **84 Fortification and 7 direct Spot**; both full selected-family totals
remain `null`. These are existing contributions whose evidence improved, not
additional character bonuses, whole-character totals or proof of trap success.

Selected gear, Yeenoghu's Reign as the sole Minor Artifact, all 32 priorities,
crafts, sockets, feats/AP, historical model results and original evidence are
unchanged. Preserve the Festive-only event exception and the narrow HA63
acquisition-evidence exception without extending either to other gaps. The
[integration receipt](../../evidence/wisdom-loadout/fort-spot-integration-2026-11-15.json)
records actual checks and draft status; approval and source review do not
themselves establish successful tests or live-game behavior.

## Approved bounded Chains type integration — 15 November 2026

The owner selected option 1 after the next evidence investigation: qualify
exactly `chains-fortification` as 142 Enhancement Fortification and
`chains-spot` as 20 Competence Spot, plus the exact Chains/Heroism and
Chains/Luck Spot pairs, in **draft PR #47**. Regeneration and verification are
included; merge and publication remain outside this approval.

The [frozen register](../../evidence/wisdom-loadout/chains-type-sources-2026-11-15.json)
permits a bounded Wiki/Nexus derivation. Retain the exact Legendary recipe URLs,
Spot Extra variant `0x7002C66B`, slot/ingredient associations, observed type
markup, absent numeric/client-version fields and source limitations. The
approval does not turn Nexus into an official client capture or permit a
general stat/type inference. Earlier .8 findings retain their historical
meaning; their source records and claim grades are unchanged.

The selected level-36 gear families may now derive **226% Fortification** and
**+27 direct Spot**. Existing **+37 gear INT**, all family guards, prior rules,
selected gear, sole Minor Artifact, 32 priorities, crafts/sockets, feats/AP and
historical model results remain unchanged. The level-35 full-kit results remain
incomplete. The sums improve evidence for existing contributions, not character
gain or a new solve. Preserve both the Festive-only event exception and the
narrow HA63 acquisition-evidence exception. The
[receipt](../../evidence/wisdom-loadout/chains-type-integration-2026-11-15.json)
records actual checks and draft status separately from authorization and source
support; purchases, crafting and primary client testing are not part of this work.

## Approved bounded Wisdom/Constitution integration — 16 November 2026

The owner selected option 1 after the completed read-only audit: integrate
the eight supported definitions and four exact positive pairs, preserve the
Skull conflict, add exact three-member Wisdom and six-member Constitution guards,
run required verification and update **draft PR #47** with CI review. This
approval excludes merge, publication and selection changes.

The adopted scope is recorded in the
[frozen source register](../../evidence/wisdom-loadout/wisdom-con-sources-2026-11-16.json)
and later [integration receipt](../../evidence/wisdom-loadout/wisdom-con-integration-2026-11-16.json).
The source register's original proposed/read-only status describes the completed
audit; it is not rewritten into an implementation receipt. Retain source bytes,
actual observation intervals, missing timing/version fields, earlier adoption
scopes and the Stack caveat. Do not create a global all-abilities alias or type
rule, or reconstruct missing source text.

The approved level-36 outcomes are complete selected-gear **Wisdom 18** and
**Constitution subset 17 with full result `null`**. Retain `skull-con` in the
family and reject every public proof involving it, including generic
Artifact/Exceptional routes. Keep its model 32/33 cases and all lower-level
applicability limits. Existing INT 37, Fortification 226 and direct Spot 27 stay
unchanged. These are existing gear contributions, not additional character gains.

Gear, sole Minor Artifact Yeenoghu's Reign, 32 priorities, crafts/sockets,
feats/AP, historical model results, original claim grades and snapshots remain
fixed. The Festive-only event and HA63 procurement-evidence exceptions remain
narrow. No whole-character score, HP/Spot/Will/DPS certificate, new solve,
crafting, purchase or live-game test is authorized by this implementation scope.
Successful tests and CI must be recorded from actual results.

## Approved bounded Doubleshot integration — 15 November 2026

After the completed read-only audit, the owner selected option 1: qualify only
Quickblade's selected **15 Artifact Doubleshot** contribution, add the six exact
native pairs under a 17-rule successor, verify preservation and update **draft
PR #47** with CI. The build is **11-16-26.2**; the user-facing date is November 15
in America/Los_Angeles, while the source observations and adoption record use
November 16 UTC. Merge, publication and selection changes remain excluded.

The [source packet](../../evidence/wisdom-loadout/doubleshot-sources-2026-11-16.json)
preserves the completed audit's original read-only interpretation separately
from this approval and the later
[integration receipt](../../evidence/wisdom-loadout/doubleshot-integration-2026-11-16.json).
No older evidence, observation time or source grade is repaired. The approved
result is the existing selected-gear **35** at kit ML36, with level 35 withheld:
9 Enhancement, 3 Quality, 5 Insight, 3 Profane and one 15 Artifact reward.

The definition remains conditional on three distinct equipped hosts, exact
ordinary sockets, Chains' one Green-slot construction prerequisite and the
selected set-suppression context. Tip 179 supports only six named native pairs
with the Stack caveat retained; four relationships reuse the existing Artifact
rule. No universal stacking or set-activation inference is approved.

Preserve the previous sixteen rules and old profiles, all five Doubleshot
members, INT 37, WIS 18, CON subset 17/full `null` with the Skull conflict,
Fortification 226 and direct Spot 27. The Wisdom recipe, sole Minor Artifact
Yeenoghu, all 32 priorities, crafts/sockets, feats/AP, original source grades,
historical outputs and Festive-only/HA63 exceptions remain fixed. No new solve,
crafting, purchase, whole-character or DPS claim follows. Required checks and
CI must be reported from actual outcomes, not the completed source audit.

## Issue register

The following repository issues were open at the [dated checkpoint](STATUS.md). Their existence does not mean their proposed mechanics or complete builds are validated, and an open documentation issue may include corrections already released.

| Issue | Scope still requiring a decision or evidence |
|---|---|
| [#1](https://github.com/eddiefiggie/eddiefiggie-int-longbow-guide/issues/1) | Community 8 past-life / 6 Dark Hunter / 6 Arcane Trickster bow chassis; separate from the selected INT chassis. |
| [#2](https://github.com/eddiefiggie/eddiefiggie-int-longbow-guide/issues/2) | Arcane Trickster 2/3, Mage Hand, INT scaling and attack non-interruption claims. |
| [#3](https://github.com/eddiefiggie/eddiefiggie-int-longbow-guide/issues/3) | Six Arcane Trickster levels, proposed 13 AP self-heal plan and Vistani overlap. |
| [#4](https://github.com/eddiefiggie/eddiefiggie-int-longbow-guide/issues/4) | Reader-facing corrections and their individual release status. |
| [#5](https://github.com/eddiefiggie/eddiefiggie-int-longbow-guide/issues/5) | Early equipment fillers and optional utility without assumed item availability. |

For a change, identify the problem, exact source/variant, prerequisites, tradeoffs and affected repeated instructions. A verified component does not validate an entire alternative build. Keep player-specific inventory out of this general reference and do not treat old local-candidate selections as released choices.

## DPS enhancements — 29 November 2026
Owner-approved ordinary 41/12/15/12. Scourge retains Harper INT when a modifier/trance breakpoint matters (41/12/17/10); otherwise uses DPS path. All paths retain survival purchases, gear, feats and destinies. Source record and generated planner: `tools/fixtures/dps-enhancements/selection.json`. No unrestricted DPS claim.

## 2026-11-29 — Arrow-free Fatesinger baseline

Owner approved the prerequisite-adjusted route: Music of the Spider Queen2 replaces Arrow2 at 76; Sonata1–3 at77–79. Keep35 Shiradi/27 Shadowdancer/14 Fatesinger and all AP/gear/feats. The Wiki tier-three heading and Master own-row progression conflict; pinned DDOBuilderV2 uses10 spent. The route meets that stricter gate. No in-game verification is claimed. Extra points finish35/28/28 at91; point88 is banked for Arcane Resonance at89. Arrow remains only an optional two-point swap.
