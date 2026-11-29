# Player-focused trim — 11-29-26.7

Candidate based on exact main `e7c1c35ff18eb31e389ea84fd7237d86435be44a`. Repository identity and live main were checked with local Git remotes, HEAD/status and `ls-remote` before creating the isolated branch. This is an editorial candidate, not a deployment receipt.

## What changed

- Combined the repeated ability encyclopedia and button table. The table retains every effect/cooldown row; short notes retain practical use, armor restrictions, shared timers, save/DC conditions, stance behavior and buff overlaps.
- Shortened introductions, class-life explanations, threat/mitigation/healing prose and the future-life rationale. Removed repeated advice and rhetorical examples, not purchase choices.
- Put detailed danger troubleshooting behind a labeled disclosure. Combat and survival routines remain immediately available; Contents and old deep links open the reference.
- Moved the complete 83-row endgame acquisition catalog to `endgame-acquisition.html`, linked from its existing guide anchor. The current equipped recipe, all selected crafts/socket fills and separate 15-filigree plan remain in the guide. The catalog is generated from the same source by the stacking-audit builder; no component row was dropped.
- Retained all seven current planner images. They show the actual selections and are useful instructions, not redundant decoration.

## Claim-preservation map

| Category | Current destination and safeguard |
|---|---|
| Class split, feats, skills, ordinary/Scourge paths, AP/DP, tier/rank gates | Existing tables unchanged byte for byte; reviewed tree-source and sequence gate unchanged |
| Exact gear, crafts, augments, filigrees and typed totals | Existing recipe/bonus tables unchanged; maintained selection records and source evidence pinned |
| Farming locations and material prerequisites | All 83 original catalog rows preserved verbatim in the generated farming reference; return link to equipped recipe |
| Ability effects/cooldowns | `#buttons-and-timers-wiki`; every old table retained; `#abilities-explained` remains a visible compatibility anchor |
| Guidance timing and armor limits | Concise ability notes plus level-14 roadmap/purchases; current mutation tests reject earlier timing |
| Shadowstrike save and DC | Concise ability note plus unchanged destiny/button rows; all original source checks and save/DC/link mutation cases still run against actual current text |
| Archer's Focus, Quarry/Listen, Stealthy third rank, imbue/proc accounting | Existing dedicated notes and tables retained |
| Survival and exceptions | Practical routines upfront; `#what-kills-you`, defense and skull references remain linked and reachable |
| Past-life planning | Existing full tables retained; surrounding explanations shortened |
| Item eligibility and uncertain mechanics | Lawful penalty, ML gates, Gem reset warning, conditional HA63, bow-profile caveats and in-game limits retained |
| Historical evidence and images | Every previously tracked snapshot, image and evidence file pinned unchanged; an exact .7-to-.6 reversal supports older historical assertions only |

`tools/test_player_trim.py` checks all old IDs and link targets remain available across the guide/reference, every prior table survives literally, protected files and generated purchase/recipe blocks stay unchanged, and missing catalog content or key warnings fails. Historical wording tests use an explicit predecessor only where already historical; current mechanics tests were updated to the consolidated live paragraph, including their negative controls.

## Measurements and rendering

Local Chromium, same entry point and whitespace word-count method before/after:

| Measure | .6 | .7 | Reduction |
|---|---:|---:|---:|
| Main reading text (main cloned without details/script/style) | 25,105 | 23,378 | 1,727 (6.9%) |
| Entire guide, all details expanded (`main.innerText`) | 38,499 | 34,026 | 4,473 (11.6%) |

The relocated reference is 2,238 words including its new navigation/instructions (HTML text count). Thus the 11.6% figure includes relocation, not just deletion; roughly 2,200 words were removed through consolidation. This is not a claim that the same percentage of total reference material disappeared.

Checked at 1280×900 and 390×900: no document overflow; Contents links open/scroll to ability, danger and farming anchors; farming link and return navigation work; all 83 catalog rows exist; all seven current tree images decode; no JavaScript errors. The wide farming table scrolls horizontally on mobile and has an explicit hint. Full expanded A4 print PDF generated (118 pages, down from the previous 134-page check); complete print content is retained. The separate farming reference prints in nine A4 pages; its print links use black ink. Reduced-motion navigation was used; the previously observed smooth-scroll timing issue is not fixed by this editorial change. No game mechanics were newly verified or changed.

Full-suite and exact hosted CI outcomes are recorded on the draft PR after completion, not asserted here in advance.

## Independent-review follow-up

The previous “first stacks” summary conflicted with the unchanged journey: trips 1–18 complete all six Tier A triples; 19–25 contain seven one-off class lives; 26–37 complete Tier B triples. The revised introductory sentence now names exactly those blocks and links to the table. No life was reordered.

**Pre-existing issue for coordinator review:** the table labels trip 25 “Completionist,” but its listed sequence has no Barbarian, Paladin, Warlock or Bard life before trips 26–37. Under the table’s own “one life of every class or archetype” rule, that trip-25 milestone is not established by the listed fresh-start sequence. No prior ownership is assumed. The editorial task has not changed the table, its milestones or its recommendations; this inconsistency needs a separate explicit resolution before treating that milestone as reliable.

The condensed ability reference was compared with the removed prose and the retained table. Preserved: Precision 25% bypass; Prism/Stay Loud proc accounting via its linked note; Archer’s Focus timing, stacks and +125 RP; IPS stance/passive distinction; Haste and trance duration/typed overlaps; Mark debuffs, single-target scope and full-health Opening Shot order; all shot damage/cooldowns; shared Epic Strike timer, Pluck stun eligibility, Shadowstrike Fortitude/DC and Dark Imbuement window; boost/epic-moment effects; Misty Step/Tumble bonuses; Guidance’s selected level 14, duration, ally and armor rules; Dimension Door’s destination, once-per-rest limit and ten-minute cooldown. All selected ability/purchase tables remain literal. This confirms editorial retention, not a new mechanics certification.
