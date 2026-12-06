# Introductory Meeting & Possible Intake: the redesign (preview)

A full visual redesign of [`../intro-intake/`](../intro-intake/), built to match
the new beoptimal.ca membership page (December 2026). It lives beside the deck
in use so the care coordinator's deck is untouched until this one is approved;
when it is, it replaces `intro-intake/` and the launcher keeps its link.

**Preview:** https://optimal-research-team.github.io/optimal-presentations/intro-intake-next/
(not linked from the launcher).

## What changed

- **Same slides, same words.** Every original slide is here, in the same order,
  with the same words, except the old standalone portal slide (step 5 now
  shows the portal). Labels that were tracked capitals are now sentence case.
- **New: the value stack** (slide 21, just before the price): the membership
  page's own list of what the year includes, each at its value, and the total
  (~$3,995/year). "What's included" is the deck's label. The Annual Longevity
  Exam is now a $895 value, as on the page.
- **New: the Optimal Health system** (slides 11 to 16, after "It starts with
  the Annual Longevity Exam"): an overview and one slide per step, in the
  membership page's own words. "Step N of 5" is the deck's.
  1. Comprehensive testing: the sample results page ("One draw, four samples")
     on a computer and a phone, and the draw as an engraving that develops
     into its photograph.
  2. Annual longevity assessment: the LIVE sample dashboard
     (`assets/live/ale-sample.html`, synthetic patient, opened as the terrace
     `?hero=iso`): it holds on the 3-D terrace, then glides down to "Six to
     work on". Offline or still loading, its picture shows instead.
  3. Personalized health plan: pages of a sample plan for a fictional member.
  4. Quarterly body scans: an engraved member on the InBody 580 (woman, then
     man), pointers to three sample readings.
  5. Member portal: demo pictures of the portal, played (home, then messages;
     a new message arrives). A sample member and a placeholder NP.
- **The look:** cream paper, forest ink, engraved Ontario landscapes that
  develop into photographs, frosted glass only over photos and engravings,
  real clinic photographs, Castoro and Public Sans.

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
| `src/runtime.js` | Footer and page numbers, slide activation (`.in-view`), per-slide hooks (`data-hook`), covers, fullscreen, PDF export. |
| `deck-stage.js` | The shared slide engine (unchanged). |

`python3 tools/build.py --only 12,13 --out build/x.html` builds a review page
with just those slides. Add `?dev` to the address to skip the cover screens
while reviewing (no name is ever read from the address).

Privacy: names typed on the preparation screen stay in the page; nothing is
stored or sent. Third parties: Google Fonts, and the live sample dashboard
loads three.js from cdnjs (it carries no patient data).
