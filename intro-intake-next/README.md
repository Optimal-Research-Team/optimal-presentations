# Introductory Meeting & Possible Intake: the redesign (preview)

A full visual redesign of [`../intro-intake/`](../intro-intake/), built to match
the new beoptimal.ca membership page (December 2026). It lives beside the deck
in use so the care coordinator's deck is untouched until this one is approved;
when it is, it replaces `intro-intake/` and the launcher keeps its link.

**Preview:** https://optimal-research-team.github.io/optimal-presentations/intro-intake-next/
(not linked from the launcher).

## What changed

- **Same words, fewer slides (22).** The original slides keep their words and
  order, but seven were cut or merged on December 6 because this is the longest
  deck in the launcher:
  - cut: "What happens next", "It starts with the Annual Longevity Exam", the
    system overview, and the standalone portal slide (step 5 shows the portal);
  - merged: "How we practice" into "This is Optimal"; "Goals of care" into the
    Part 2 divider; the Part 3 and Part 4 dividers into one; the two patient
    stories into "Substitute or supplement" (each side lists its three benefits).
  Labels that were tracked capitals are now sentence case.
- **New: the value stack** (just before the price): the membership page's own
  list of what the year includes, each at its value, and the total
  (~$3,995/year), which counts up as the rows land. "What's included" is the
  deck's label. The Annual Longevity Exam is a $895 value, as on the page.
- **New: the Optimal Health system** (slides 8 to 12, after the care team): one
  slide per step on the same computer and phone, in the membership page's own
  words. "Step N of 5" is the deck's. Moving from step to step, the devices stay
  put and only their screens change; the marker in the steps list slides down.
  1. Comprehensive testing: the sample results page ("One draw, four samples")
     on a computer and a phone, and the draw as an engraving that develops
     into its photograph.
  2. Annual longevity assessment: the LIVE sample dashboard
     (`assets/live/ale-sample.html`, synthetic patient, opened as the terrace
     `?hero=iso`): it holds on the 3-D terrace, then glides down to "Six to
     work on". Offline or still loading, its picture shows instead.
  3. Personalized health plan: a sample plan for a fictional member, open as a
     spread on the computer and scrolling on the phone.
  4. Quarterly body scans: an engraved member on the InBody 580 (woman, then
     man), pointers to three sample readings, the same readings on the phone.
  5. Member portal: demo pictures of the portal, played (a new message
     arrives, then the portal opens). A sample member and a placeholder NP.
- **The look:** cream paper, forest ink, engraved Ontario landscapes that
  develop into photographs, frosted glass only over photos and engravings,
  real clinic photographs, Castoro and Public Sans.
- **Motion:** slides crossfade (no white flash between them); Part numbers draw
  themselves in over a slow push into the photograph; the footer's progress
  line marks where each Part begins.

## Presenting

- Arrow keys, space or a click move through the deck.
- **B** (or **.**) fades to a blank cream screen when the conversation takes
  over; any key or a click brings the same slide back.
- The "All presentations" pill (top left, shown when the mouse moves) returns
  to the launcher.

## How it's built

`index.html` is GENERATED. Edit the pieces in `src/`, then run:

```bash
python3 tools/build.py
```

| Piece | What it is |
|---|---|
| `src/slides/NN-key.html` | One slide each, in file-name order. Its `<style>` is lifted into the page head; rules are scoped to the slide's class. |
| `src/kit.css` | The shared look: tokens, type, paper, glass, engravings, the develop effect, dividers, motion. |
| `src/covers.html`, `src/covers.css` | Preparation screen (front desk) and the personalised welcome. |
| `src/runtime.js` | Footer, page numbers and Part marks, slide activation (`.in-view`, crossfades, device continuity, steps marker), per-slide hooks (`data-hook`), count-ups (`data-count`, `data-count-delay`, `data-count-dur`), drawn Part numbers, the B blank screen, covers, fullscreen, PDF export. |
| `deck-stage.js` | The shared slide engine (unchanged). |

`python3 tools/build.py --only 13,14 --out build/x.html` builds a review page
with just those slides. Add `?dev` to the address to skip the cover screens
while reviewing (no name is ever read from the address).

Privacy: names typed on the preparation screen stay in the page; nothing is
stored or sent. Third parties: Google Fonts, and the live sample dashboard
loads three.js from cdnjs (it carries no patient data).
