# Scourge Field Guide — 11-29-26.14

## Scope and startup

Task-reported startup evidence: remote repository `eddiefiggie/eddiefiggie-int-longbow-guide`; approved main `fe63cc71aa64d809e6267cc238c0dce208577c11` verified via GitHub and local fetched ref. Isolated worktree `/workspace/intiana-field14`, branch `docs/scourge-field-guide-14`, exact initial HEAD matches. Gate passed. No merge or deployment authorized for this candidate.

Before editing, production .13 was verified: Pages run [46308469413](https://github.com/eddiefiggie/eddiefiggie-int-longbow-guide/actions/runs/46308469413), deploy job 141489166315, all steps successful including preupload/predeploy gates. Public index/PDF returned HTTP200 and matched exact merged main bytes. PDF SHA256 `3f6f3537edc5143447178334a60638600d1e76787c14cac37ae382d4e904ffbd`.

## Reader change

The owner requested a literal Aasimar Scourge reference. The previous one-page build summary mixed ordinary and iconic routes and grouped several enhancement picks into prose. The new PDF has four pages: unchanged approved cover; Scourge setup, selected feats versus class grants, skill targets; 49 enhancement and 44 destiny rows with tier, selected/max ranks and actual point costs; unchanged complete gear/craft/socket/filigree page. Four pages allow explicit rows without reducing the existing gear-table text size. Return buttons remain on every content page; purchase-order and skill-schedule links lead to the canonical online tables.

The online guide remains multi-route. Only its download label, description, build stamp and two retained-source tactical lines change. Inexorable Advance's 30-second movement/IPS window and Sinew's save-dependent paralysis are explained without changing selections or promising R10 control/helplessness.

## Selections and qualifications

- Scourge: Ranger1, Rogue2, Ranger3–20 = Ranger19/Rogue1. Feats are extracted from the actual Scourge table, including Finesse12, Weapon Focus15, Power Critical18. Class-granted IPS12 is separate. Recommended Ranger FE choices remain Elf/Lawful Outsider/Construct/Chaotic Outsider at character1/6/11/16.
- INT18/DEX14/CON16 uses32 of36 points. Four points remain flexible; no fixed STR/WIS/CHA choice is invented. Retained Scourge receipt690304 supplies racial WIS+2. +8 tome timing/all level-ups into INT remain the existing assumptions.
- Literal default table uses canonical `scourge_dps` 41/12/15/12. `scourge_keep_int` 41/12/17/10 remains a conditional two-AP swap for an actual modifier/trance breakpoint, not a silently selected personal result. All seven tree purchases and extra DP77–91 remain unchanged.
- Skills, all13 gear hosts,34 fills,12 crafts/construction entries and15 filigrees unchanged. No combat sequence in PDF. Legendary Trick Shot/Arborea slot conflict, Master tier gate, Fey Sight bug, Seeker/Volley conflicts and HA63 procurement caveat remain explicit. Gear estimates continue excluding character/trance/filigrees.
- No fresh Wiki lookup or in-game observation occurred. Source facts use retained directly observed receipts, bound references and current canonical guide records; this is a presentation change, not mechanics certification. See [machine preservation ledger](../../evidence/field-guide-2026-11-29-14.json).

## Validation

52 focused tests passed, including PDF mutation checks for wrong feat level, tier, rank, AP cost and wrong socket host; reviewed source/purchase gate and Pacific release gate passed. The first focused command included two nonexistent module names; corrected invocation passed, no product failure concealed. All applicable reader/PDF/snapshot builders ran. Historical fixture bytes, published snapshots/images, selection records and source receipts are pinned unchanged; exact .14→.13 reversal preserves earlier assertions.

Desktop1440×1000 and mobile390×844 tested from the title download entry point: HTTP200 downloaded PDF exactly equals local candidate; no page overflow; How to Play anchor lands correctly. All four PDF pages rendered and visually inspected; cover content stream equals the approved cover; page2/3/4 return links and version labels checked. Content stays above the footer (lowest body bounds: setup136pt, tree105pt, gear51pt; footer starts28pt). Final exact-head hosted full suite is required before review; its result will be recorded in the PR rather than preclaimed here.

Candidate PDF SHA256: `46980ce5986d29b78b7f99aebc321ce3b2e5f7de9988a782123d4609c30cf55b`.

## Review correction: literal skill timing

Independent review caught the PDF’s incorrect assertion that secondary targets caught up by12. The canonical schedule actually has Jump7/Listen4 at12, Jump10 at13 and Listen13 at16. The PDF now derives “Open Lock/Tumble catch up at11; Jump10 at13 and Listen13 at16” from the actual Scourge allocation engine and its retained source rules. The manifest binds those milestones and the rule source; tests compare against the visible canonical table and reject wrong timing. Page3 is explicitly finished ranks, not level order, with tested links to both actual purchase schedules. No skill allocation changed. All pages rerendered after correction.
