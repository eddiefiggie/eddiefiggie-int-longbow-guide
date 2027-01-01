Build **01-01-27.1** adds an endgame note comparing Downcast Vest and Gravekeeper’s Vest for offensive and defensive/trapper uses. The selected recipe, gear totals, feats and purchase plans are unchanged. See [armor comparison and sources](docs/knowledge-base/ARMOR-ALTERNATIVE-2027-01-01.md).

Build **12-21-26.1** synchronizes the approved 80 AP summary, corrects the first Epic Completionist milestone to life 39, and documents the Level 20 Epic Quiver of Alacrity’s conditional effects. Gear, feats, enhancement purchases and destiny plans are unchanged.

Previous build **12-07-26.2** selects Holy Strike at level 22 after the direct Wiki eligibility receipt, with Vision doubling to 10% dodge and fortification bypass at 23. Keep Pierce Adamantine as the material-DR fallback. AP plans, gear, skills and destinies are unchanged. See [source receipt](evidence/holy-strike-2026-12-07.json).

Candidate **11-29-26.14** makes the Field Guide a literal Aasimar Scourge reference: four readable pages, exact selected ranks and costs, and unchanged gear. Conditional INT/feat/source cases remain explicit. See [PDF revision and QA](docs/knowledge-base/FIELD-GUIDE-11-29-26.14.md). Based on exact published .13 main `fe63cc71aa64d809e6267cc238c0dce208577c11`; not a deployment receipt.

# INT Longbow Guide

Historical candidate **11-29-26.13** refreshes How to Play around the selected build’s situational opportunities and trims repeated instructions. All selections, source qualifications and the approved three-page PDF design remain unchanged. See the [play-guide preservation and QA report](docs/knowledge-base/PLAY-GUIDE-11-29-26.13.md). Based on published .12 main `1737240766c171172002e54707384a4224f8f39d`; not a deployment receipt.

Historical candidate **11-29-26.12** applies the [source-scoped Wiki audit](docs/knowledge-base/AUDIT-11-29-26.12.md), corrects non-full-BAB feat timing, qualifies the Seeker/INT conflicts, and synchronizes the three-page Field Guide. Gear and AP/DP choices are unchanged. The published level-36 Legendary Trick Shot choice is retained conditionally while slot evidence is clarified; no feat replacement is selected. Based on .11 main `ea94fbe7c3e9f49924f4a3ec0b6d488ea23f1b7a`; not a deployment receipt.

## Prior dated work

Historical candidate **11-29-26.10** puts the actionable build recipe first, adds the approved three-page [Field Guide](field-guide.pdf), and links concrete Favored Enemy recommendations to the grant/stacking reference. CON 16 is the practical 36-point target; purchases and gear remain unchanged. Based on merged .9 main `7ab07122cd54b1e67d48d2923fa704a8d32a5931`; this candidate is not a deployment receipt. See [preservation and source ledger](docs/knowledge-base/READER-RECIPE-2026-11-29.md).

Historical candidate **11-29-26.9** synchronizes main/Scourge trained skill targets, with legal catch-up, corrected creation/tome timing and a separate Fighter past-life exception. Run `python3 tools/build_skill_schedule.py` to regenerate the schedules. See [source receipts](evidence/skill-sync-sources-2026-11-29.json). No class split, feat, AP/DP or gear changes.

Published **11-29-26.8** clarified weapon damage versus Spell Power rubies; its snapshot is preserved. This candidate reconciles the separate skill work with that release.

Prior selected **11-29-26.7** trims repeated player instructions and links the complete endgame farming catalog as a separate generated reference. Build choices and recipes are unchanged. See [claim-preservation map and measurements](docs/knowledge-base/PLAYER-TRIM-2026-11-29.md).

Prior selected build **11-29-26.6** completes the narrow reader cleanup; selected builds and recipes are unchanged. See [preservation ledger](docs/knowledge-base/READER-FOLLOWTHROUGH-2026-11-29.md).

Prior selected build **11-29-26.5** removes superseded advice and comparisons from the current reader path. It also removes internal dataset/solver commentary and duplicate gear tables. It preserves the .4 build, gear and legal purchase sequences, and corrects the level-35 summary to **dodge bypass**. No allocation changes.

## Dated implementation history

Historical candidate **11-29-26.3** clarifies Harper tiers and enhancement rank caps, adds the ranger favored-enemy warning, and selects Skilled Navigator 2 as the approved R10 swap for Two Places at Once. All seven current tree images are rendered Guide planner captures with accessible text maps. A required independent source and purchase-sequence gate covers enhancements and destinies; this candidate is not a release or in-game certification. See [reviewed source records](tools/fixtures/tree-source-review/reference.json).

Historical candidate **11-29-26.4** explains why Corner/Banish remain damage picks without investing in Listen and why Stealthy’s third rank matters. The consolidated release also selects Technician 1 at29 and Jack 2 at25, with Jack3/Music1–2 at81–83, retains Stealthy as the Reflex alternative, and adds source-backed destiny planning notes. Current destiny captures use new .4 paths; historical images remain unchanged; see [source receipt](evidence/quarry-note-2026-11-29.json).

Historical candidate **11-29-26.2** replaces Arrow of Discord with Music of the Spider Queen 2 (+6 USP) at 76 DP; Sonata ranks 1–3 follow at 77–79. The conservative Master gate preserves the selected three cores and Master3. Run `python3 tools/build_fatesinger_plan.py` for the accessible map. See [source conflict and builder evidence](evidence/sonata-gate-investigation-2026-11-29.json). This is not a deployment receipt.

Historical candidate **11-29-26.1** adopts 41 HW / 12 DWS / 15 Harper / 12 AA, with an explicit Scourge keep-INT variant. Run `python3 tools/build_enhancement_plan.py` before the existing builders. The new maintained purchase record is `tools/fixtures/dps-enhancements/selection.json`; `hybrid-build/selection.json` preserves the preceding allocation. Current screenshots show the Guide planner, not the game.


Historical candidate **11-28-26.5** clarifies the Chords explanation: Pluck shares the Epic Strike cooldown, Arrow lists 15 seconds without an independence claim, and both stuns require a stunnable target. See the [relayed Chrome recheck](evidence/chords-precision-2026-11-28.json). No allocations or gear changed; publication is separate.

Historical candidate **11-28-26.4** adds a brief [Chords of Fate explanation](index.html#chords-of-fate) beside the Fatesinger allocation, using [relayed direct Chrome evidence](evidence/chords-of-fate-2026-11-28.json). Allocations and gear are unchanged. This is not a deployment receipt.

Build **11-28-26.3** reorganizes the selected guide around first steps, leveling and play, with advanced references kept accessible. Gear, AP/DP, feat choices and published snapshots are unchanged. See the [claim-preservation map and measurement method](docs/knowledge-base/EDITORIAL-2026-11-28.md). This candidate is not a deployment receipt.

Build **11-28-26.2** refines leveling gear in place: heroic skill gems at15, the approved ordinary weapon-ruby exception from20, and conditional alternatives. Endgame and AP/DP stay unchanged. See [leveling evidence](evidence/leveling-strategy-2026-11-28.json) and the [preparation sheet](leveling-gear-print.html). Run `python3 tools/build_leveling_strategy.py` before the existing builders when changing its maintained sections.

A complete plan for one Dungeons & Dragons Online character: an Intelligence-based longbow archer, levels 1-36 and Reaper 10, built as a reincarnation platform (Rogue 1 / Ranger 9 / ten levels of the past-life class).

**Read it:** https://eddiefiggie.github.io/eddiefiggie-int-longbow-guide/

Source-backed claims name their [DDO wiki](https://ddowiki.com) pages; model-only arithmetic, relayed observations and missing evidence are distinguished in the Guide and audit. Judgment calls are labelled *build decision*. Written for Update 82.0.1.

Build **11-28-26.1** replaces the endgame selection and updates the selected enhancement/destiny purchases. That update left the level-15 and level-20 recipes unchanged. The current gear record distinguishes transferred model results, retained source evidence, proposed filigrees and source checks that could not be completed. It is not a full-character DPS model or an in-game validation. See the [integration record](evidence/hybrid-integration-2026-11-28.json). Previous published selections and their evidence remain historical.

## Layout

| Path | What |
|---|---|
| `index.html` | The current guide (self-contained page; images in `img/`) |
| `versions/` | Every published build, one file each, named by build number (`10-29-26.8.html`; earlier ones `v32.html` … `v44.html`) |
| `img/` | Cover art, seven current Guide-planner tree captures, and preserved historical images |
| `tools/bowmodel.py` | The preserved historical speed-adjusted bow comparison model; not calibrated DPS or a simulation of the current Wisdom loadout |
| `tools/fixtures/wisdom-loadout/selection.json` | Shared current endgame recipe, reported query summary and model-only contributions; not a complete solver input |
| `tools/build_wisdom_loadout.py` | Generates the current recipe, priority table and one-page rows from that record |
| `tools/recipe_proofs.py` | Bounded, source-supported recipe proofs for the four selected Chains IDs; not a general inference or stacking engine |
| `tools/chains_type_proofs.py` | Exact Wiki/Nexus recipe bindings for the two selected Chains type definitions, preserving missing numeric fields and source limits |
| `tools/wisdom_ability_proofs.py` | Eight exact WIS/CON definition bindings, four named pairs and complete-family safeguards that retain the conflicting Skull |
| `tools/wisdom_doubleshot_proofs.py` | One selected Quickblade definition, six exact native Doubleshot pairs and five-member family/applicability safeguards |
| `tools/stacking_audit.py` | Historical Calamitous/Yeenoghu source-gated arithmetic; its default ledger does not describe the current hybrid |
| `tools/sinew_rocard.py` | Historical Sinew–Rocard report renderer |
| `tools/hybrid_loadout.py` | Current hybrid recipe and audit renderer; separates transferred model contributions from mechanics validation |

## Related

- [DDO Loadout Optimizer](https://eddiefiggie.github.io/ddo-loadout-optimizer/) — the gear solver; the previous exact query and practical manual refinements remain in the historical [Wisdom loadout record](docs/knowledge-base/WISDOM-ARTIFACT-LOADOUT.md); the current hybrid recipe is in [selection.json](tools/fixtures/wisdom-loadout/selection.json); the preceding report query and 37 analysis cuts remain historical evidence
- [ddo-gear-planner](https://github.com/eddiefiggie/ddo-gear-planner) — item and crafting data

## Updating

Edit `index.html` and set its displayed build to `MM-DD-YY.x` (x = iteration that day). The current selected recipe, priorities and one-page summary are generated: update their shared selection record and provenance deliberately, then run `python3 tools/build_wisdom_loadout.py`; do not hand-edit those marker blocks. Reconcile the selected evidence ledger without upgrading unsupported claims, then run `python3 tools/build_stacking_audit.py`. Regenerate the print reference with `python3 tools/build_crafting_sheet.py`, then run `python3 tools/build_snapshot.py` to create the matching new file in `versions/`, with relative image, evidence and print links rebased. Do not byte-copy the index or overwrite an existing published snapshot. Regenerate `field-guide.pdf` with `python3 tools/build_field_guide.py`, then run `python3 tools/check_field_guide.py` and the Pacific-date gate `python3 tools/check_release_stamp.py --base-ref <previous-main-sha>`. Install PDF dependencies from `tools/requirements-field-guide.txt`. Review all four pages; version matching alone does not establish content consistency. After all builders, run `python3 tools/check_pages_release.py --write` to record the current pages, display assets and PDF. Pages verifies this content against the published release and rechecks the Pacific date immediately before deployment. Same-build administrative reruns require identical reader content; missing evidence blocks publication. Run the checks before committing. GitHub Pages serves `main` from the repo root; a local update or PR is not a deployment.

## Testing

From the repository root, run `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tools -p 'test_*.py' -v` (install `tools/requirements-field-guide.txt` for PDF checks; Node.js is also required for the purchase-checkoff JavaScript execution tests).

The [Guide checks workflow](.github/workflows/guide-checks.yml) runs that same discovery command on pull requests, including drafts. It automates the existing internal regression and structural checks; passing them does not certify game mechanics. The workflow uses read-only repository access and does not persist checkout credentials. Pages deployment and branch-protection settings are unchanged.

`tools/test_guide_integrity.py` checks that the current snapshot exactly matches the deterministic builder output, IDs are unique, same-page anchors resolve, and local `href`/`src` files exist. `tools/test_snapshot_paths.py` also resolves the current snapshot's assets and fragment links from its own directory and rejects path/content regressions. These checks ignore external URLs and validate neither older snapshots nor game mechanics. A `<base>` element needs an explicit resolver update. CSS URLs, `srcset`, and browser rendering are outside these checks. Run them locally before committing; the Pages workflow independently enforces PDF consistency and the published-content/Pacific-date gate before upload and immediately before deployment.

## Audits

See [AUDITS.md](AUDITS.md) for dated Wiki checks, source scope, corrections and unresolved claims. Internal regression tests and optimizer arithmetic are not blanket mechanics certification; open an issue if a number does not match its stated source.

The [scoped offensive-mechanics inventory](evidence/wisdom-loadout/offensive-mechanics-2026-11-15.json)
records the current ability-modifier, imbue, critical-progression, alacrity and
Doubleshot corrections separately from preserved historical experiments. Its
source register contains transcribed browser observations and paraphrases, not
an exported raw DOM packet or new calculator-qualified component records.

### Historical draft checkpoint: selected-gear Doubleshot evidence

Build **11-16-26.2** qualifies one **Quickblade 15 Artifact Doubleshot**
contribution and adds exactly six named interactions among the four native
bonuses. Four existing Artifact-rule relationships complete the five-member
family: **9 Enhancement + 3 Quality + 5 Insight + 3 Profane + 15 Artifact =
35 percentage points** of selected-gear Doubleshot at the unchanged kit floor
of **level 36**. Level-35 full-kit results remain withheld. This is the same
gear contribution with improved evidence, not a new 35-point character gain.

Quickblade requires three distinct equipped hosts: the goggles' ordinary
Colorless socket, Chains' separately crafted Green socket, and Yeenoghu's
Green socket. Each augment is ML30; other selected fills make the whole kit
ML36. One three-piece set gives one reward. The selected configuration credits
no native named-set bonus on those hosts that Quickblade would suppress; this
does not establish an owned item's upgrade state. See the
[placement record](docs/knowledge-base/WISDOM-ARTIFACT-LOADOUT.md#current-selected-gear-doubleshot-integration--build-11-16-262).

The [source packet](evidence/wisdom-loadout/doubleshot-sources-2026-11-16.json)
keeps actual Wiki observations, reused-source identities and the Stack caveat.
The closed 17-rule profile is not a universal stacking default or a client test.
INT 37, WIS 18, CON subset 17/full `null`, Fortification 226 and direct Spot 27
remain unchanged. The [integration receipt](evidence/wisdom-loadout/doubleshot-integration-2026-11-16.json)
records actual precommit verification; [draft PR #47](https://github.com/eddiefiggie/eddiefiggie-int-longbow-guide/pull/47)
records the delivered commit and its CI outcome. A draft is not a published release.

### Historical .1 checkpoint: bounded Wisdom and Constitution evidence

Build **11-16-26.1** integrates eight standing-gear definitions and four exact
positive pairs. At the unchanged level-36 kit floor, selected-gear **Wisdom is
18** (`15 + 2 + 1`), while **Constitution has a supported subset of 17**
(`7 + 3 + 4 + 2 + 1`) and a complete result of `null`. The conflicting Skull
remains present and excluded, including from every public pair proof. Its
modeled 32 and own-page 33 Constitution cases remain separate and unchanged.

Exact three-member Wisdom and six-member Constitution guards prevent an omitted
or changed input from manufacturing completeness. Existing **INT 37,
Fortification 226% and direct Spot 27** remain unchanged; level-35 full-kit
results stay incomplete. These are existing gear contributions, not new ability
points, whole-character scores or HP/Spot/Will/DPS results.

The [source register](evidence/wisdom-loadout/wisdom-con-sources-2026-11-16.json)
preserves the completed audit's original observations, reused-source references,
Skull conflict and Stack caveat. The
[integration receipt](evidence/wisdom-loadout/wisdom-con-integration-2026-11-16.json)
records this later authorized change and actual verification/draft status.

### Historical .9 checkpoint: completed selected Fortification and Spot families

Build **11-15-26.9** qualifies the existing Chains **142 Enhancement
Fortification** and **20 Competence Spot** recipe contributions, using retained
Wiki values/host evidence and two exact Legendary recipe type definitions from
DDO Nexus. It adds only the Chains/Heroism and Chains/Luck Spot interactions.
At the unchanged level-36 kit floor, the derived selected-gear totals are
**226% Fortification** (`142 + 84`) and **+27 direct Spot** (`20 + 4 + 3`);
**+37 selected-gear INT** is unchanged. The level-35 full-kit results remain
incomplete. These are the existing gear sums, not additional character gains.

The [Chains type register](evidence/wisdom-loadout/chains-type-sources-2026-11-15.json)
retains the exact Nexus URLs, Spot Extra variant, observed markup and absent
numeric/client-version fields. Nexus is an unaffiliated beta reference; this is
a bounded multi-source derivation, not a primary client test or a universal
stacking rule. Whole-character scores and other mechanics gaps remain separate.
See the [integration receipt](evidence/wisdom-loadout/chains-type-integration-2026-11-15.json)
for actual verification and draft status.

### Historical .8 checkpoint: bounded Fortification and Spot evidence

Build **11-15-26.8** binds three selected definitions: Queen's 84 Insight
Fortification, Greater Heroism's 4 Morale Spot and Good Luck's 3 Luck Spot.
One named Heroism/Luck Spot interaction supports their combined **7**. At the
selected kit's level-36 applicability floor, **84 Fortification and 7 direct
Spot are supported subsets**; both complete selected-gear totals remain
`null` because the Chains inputs remain unknown and excluded. These are
existing contributions with improved evidence, not additional character bonuses.

The [new source register](evidence/wisdom-loadout/fort-spot-sources-2026-11-15.json)
retains the fresh review's 16 scoped browser observations, including separate
tooltip labels, exact fragments, category membership and provenance limits.
The [integration receipt](evidence/wisdom-loadout/fort-spot-integration-2026-11-15.json)
records verification and draft-update status separately. The existing closed INT
rule and family safeguards remain; this adds one exact Spot pair and bounded
Fortification/Spot completeness guards, not a general stacking default.

## Project maintenance

Build stamps follow **America/Los_Angeles**, including DST: start each new Pacific date at `MM-DD-YY.1`, then increment the suffix for later builds that day. Check the latest assigned build and the Pacific date again before publishing a new candidate. Never restamp live artifacts or historical archives. Regenerate the candidate’s current outputs and snapshot when its stamp changes.

See the [knowledge base](docs/knowledge-base/README.md) for build principles, evidence limits, open decisions, maintenance checks and a dated release checkpoint.

## Crafting print reference

`heroic-crafting-print.html` is generated from the three complete heroic crafting blocks in `index.html`, preserving their markup and pinned citations. After changing the Guide or its build stamp, run `python3 tools/build_crafting_sheet.py`; the full suite rejects a stale sheet. It excludes the session-only purchase checkoff. Actual print pagination must be reviewed separately from structural tests.

Current build 11-28-26.1 source update: see the [separately relayed direct Wiki review](evidence/hybrid-wiki-review-2026-11-28.json). The review does not certify in-game activation or resolve conditional HA63 procurement. Selection does not imply deployment.

### Required tree-source release gate

Run `PYTHONDONTWRITEBYTECODE=1 python3 tools/check_tree_sources.py` before the full suite and publication. The independent reviewed rows are in `tools/fixtures/tree-source-review/reference.json`; selected purchases remain separate. Refresh exact Wiki rows in internal Chrome when choices change. Missing receipts, names/selectors, rank caps, rank costs, progression, level/class prerequisites, image-source hashes or illegal purchase sequences block release. This checks source fidelity and modeled purchase legality, not in-game behavior.

Regenerate current purchase views with `python3 tools/build_enhancement_plan.py`, `python3 tools/build_fatesinger_plan.py` and `python3 tools/build_destiny_planner.py`. For changed maps, serve the repo over local HTTP and run `node tools/capture_tree_maps.cjs http://127.0.0.1:8767` (Playwright and Chromium required for capture). The capture script writes seven real rendered images and their source/text/hash receipt. Then run the remaining applicable builders and snapshot builder, the required tree-source gate, focused checks and the full suite. Do not update image hashes without capturing and reviewing the changed rendered map.

## Reader navigation — 11-30-26.1 candidate

The four-page Scourge PDF has section bookmarks and clickable page tabs, explicit
TRAIN/AUTO feat labels, unchanged rank/point columns, and labeled crafted choices
and augment slots. The online guide keeps its cover, adds five front jump links,
and moves the existing leveling roadmap ahead of the detailed explanations.
Optional theory remains accessible through disclosures and direct fragment links.
No selected build or gear facts change.

Run `python3 -m unittest discover -s tools -p 'test_pdf_navigation.py' -v` and the
existing PDF/tree/release gates. For a local browser check, serve this directory
and run `node tools/check_reader_navigation.cjs http://127.0.0.1:8898/` with
Playwright and Chromium installed. It tests desktop/390px jumps, direct disclosure
links, keyboard table scrolling, light/dark contrast, print expansion, and exact
PDF download bytes. PDF-reader navigation destinations are checked by
`tools/check_field_guide.py`; a fixed-layout PDF still needs zoom on a phone.
See [review evidence](evidence/reader-navigation-2026-11-30.json).
