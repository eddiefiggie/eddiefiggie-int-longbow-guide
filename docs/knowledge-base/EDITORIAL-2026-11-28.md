# Editorial review — candidate 11-28-26.3

This is a reading-order and wording update to the selected 11-28-26.2 guide. It does not select different gear, feats, enhancements, destinies or life paths. It is a draft candidate, not a publication receipt.

## Starting point

Task-reported local inspection found the expected repository origin, clean worktree and initial HEAD `7cbf2c8b06a3216ae65c61474009b759efe21713`. Remote main matched the coordinating reviewer's approved `48dab2502140a90f64f989c4f487d004315b1273`. After the authorized fetch, branch `edit/new-player-guide-20261128` started at that exact main. This record is task-reported evidence, not an independent checkout attestation.

## Reading path

The opening now gives four first steps. Class choices, prerequisites, feats, skills, trees and the roadmap precede practical combat and survival. Gear follows, with current recipes intact. Past-life planning, historical bow comparisons, old crafting and optimizer experiments sit in advanced references.

Long ability explanations, cooldown tables, defence details, acquisition records and model ledgers remain available in labelled disclosures. The current gear recipe, alignment warning, crafting warnings, selected allocations, level gates and ordinary gameplay instructions stay at their point of use. Existing fragment links open the containing disclosure; printing opens all disclosures temporarily and restores the reader's state afterward.

## Claim-preservation map

The machine-readable [ledger](../../evidence/editorial-2026-11-28.json) records each edited passage's exact before/after text, reason and canonical destination. It also pins every original table, generated marker block, existing ID, retained prose block, historical snapshot and image. Those checks establish content retention, not game truth.

| Category | Canonical destination | Treatment |
|---|---|---|
| Character identity and first steps | `start-here`, `the-build-in-one-page`, `class-split` | Shorter introduction; life exceptions linked instead of an unconditional every-life promise. One-page table and schedules unchanged. |
| DEX, INT, tomes, BAB and feats | `dex-and-bab-check`, heroic/epic feat sections | Setup sentence shortened; exact assumptions, tables and conditional choices retained. |
| Skill training, prices, priorities and exceptions | `skills` | Retained literally, including incomplete budget/source qualifications. |
| 80 AP, 76 DP and gates | enhancement/destiny sections and roadmap | Tree introductions shortened; purchase rows, allocation records and gate exceptions unchanged. |
| Playing and survival | `playing-it`, rotation and survival routines | Routines moved before detailed ability references. Avoidance introduction shortened. Positioning paragraph retains 3-second activation/loss, 25 stacks with Improved Archer’s Focus, 1d4+4 stacks once per stationary period after 6 seconds, -4 moving hit penalty, stationary jumping and Point Blank applicability. The inconsistent “every second” paraphrase is removed in favor of its existing explicit three-second rule. |
| Leveling gear and crafting | `gear`, five level bands, preparation sheet | Exact tables and maintained recipe records unchanged; no new augment, craft or alternate selected. |
| Current endgame | `endgame-kit-ml35-36`, current reconciliation | Recipe, 13/34/83 component structure, typed totals, source boundaries, permanent crafts, Lawful caveat and conditional procurement retained. Acquisition and model detail are expandable. |
| Past lives | `past-life-priority` and its six subsections | Full content moved unchanged into advanced planning. |
| Historical models and crafting | `bow-damage-model`, `crafted-endgame-bow`, historical disclosures | Moved unchanged; still labelled historical. Historical budget test now checks containment in its actual recipe instead of requiring it to precede current gear. Negative placement checks retained. |
| Sources and audits | source index, audit log, optimizer appendix | Full source links, dated observations and historical evidence retained. No new independent Wiki research or mechanics certification. The ledger records the reviewer’s direct internal-Chrome observation of Precise Shot revision 731528 (Archer’s Focus redirect), relayed on 28 November, for the two positioning conditions. |
| Navigation and print | contents, sidebar, original fragment IDs | All old IDs retained; contents reordered; nested reference headings remain navigable. Print includes reference bodies. |

## Measurement and verification

[Rendered measurements](../../evidence/editorial-render-checks-2026-11-28.json) define visible main reading separately from the full document. Counts exclude navigation/scripts/styles, include visible tables and disclosure summaries, and exclude closed disclosure bodies. Full-document counts also include those bodies. Prose counts exclude tables. This distinguishes actual wording reduction from moving material out of the initial reading path.

At both widths, default visible main reading fell from **43,933 to 27,802 words (36.7%)**. Visible prose excluding tables fell from **23,499 to 16,204 (31.0%)**. The full document, including closed references, fell from **50,893 to 50,408 (485 words, 1.0%)**. Most of the shorter default path comes from organizing retained detail, not deleting facts.

Desktop 1440px and mobile 390px checks use headless system Chromium on the actual local Guide entry point. They exercise initial content, closed-reference deep links, direct loaded hashes, reopening the same hash, and the linked leveling preparation sheet. These are browser checks, not device or in-game testing. Full-print text coverage and selected page images are checked separately; printing is not a claim that every page received a visual inspection.

Exact local-suite and hosted-CI results are recorded in the PR against the tested head. Earlier releases' checks do not certify this candidate. Root review and publication remain separate.
