# Longevity Membership decks: the redesign

The Longevity decks, redesigned to match the new beoptimal.ca membership
page (December 2026) and built from one source:

| Deck | Path | Slides |
|---|---|---|
| Walk-in Visit (tour only) | [`tour/`](tour/) | 20 |
| Introductory Meeting (intro only) | [`intro/`](intro/) | 22 |
| Introductory Meeting & Possible Intake | [`intro-intake/`](intro-intake/) | 22 |
| Medical Intake (intake only) | [`intake/`](intake/) | 19 |
| Annual Review & Renewal (returning members) | [`renewal/`](renewal/) | 15 |

**Live:** https://optimal-research-team.github.io/optimal-presentations/longevity/intro-intake/
(and `/tour/`, `/intro/`, `/intake/`, `/renewal/`). All five are on the launcher
since Dec 6, 2026. The old preview address `intro-intake-next/` forwards here, and so
do the older decks' addresses at the repo root (`../tour/` and so on), which
were taken offline the same day.

**Each deck keeps its own words.** intro-intake is the reference; tour, intro
and intake change only what their old decks said differently: their title, agenda, Part
dividers and close (intro: pay first, intake later; tour: a care-coordinator
visit with a clinic tour and four paths; intake: "Where you are", the medical
intake, "How care works from here"). They share the redesign's slides
otherwise, including the five Optimal Health system steps. Tour skips the fine
print (cancellation, missed payment, rights); intake shows the value and price
slides (added Dec 6) but not cancellation or missed payment. The renewal deck
is new and has its own section below.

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

## Annual review & renewal (`renewal/`)

For a member coming back for the yearly exam, about 90 days before the
membership renews. About 15 minutes with the care coordinator, three parts:
the Optimal Health system again, what's new, the renewal.

| # | Slide | Notes |
|---|---|---|
| 1 | Title | A birch engraving develops into its photograph. |
| 2 | Agenda | Three parts. |
| 3 | Part 1 · The Optimal Health system | Tree rings. |
| 4–8 | The five system steps | The shared slides, word for word. |
| 9 | Part 2 · What's new at Optimal | A fern unfurling. |
| 10 | What's new since you joined | Up to four cards, from `whats-new.json`. |
| 11 | Part 3 · Your renewal | First light over a lake. |
| 12–14 | What's included, the price, the fine print | The shared slides. |
| 15 | Next steps | Until the next review. |

**Only the name is typed.** The preparation screen asks for the member's name
and the date (filled in with today), as every deck does. No counts, results,
goals or renewal dates are entered or shown. (A first version had a "year in
review" part with optional fields; both were cut on Dec 6.)

**Family discount switch.** The preparation screen has one extra control,
Family discount: Off / On (`src/variants/renewal/prep-extra.html`,
`deck.js`). Off, the price slide is the shared one: $1,495 a year, with the
family plan noted beside it. On, it shows the family price, $1,345.50 a year
per adult (the Stripe price "Longevity Membership Core - Family Discount"),
and the family pane says it is applied. The switch is a class on the slide:
not stored, not sent, not in the address; a reload sets it back to Off. "Edit
name" on the welcome screen goes back to it; once the deck has begun, only a
reload does. Both prices are set once, as `LIST_PRICE` and `FAMILY_PRICE` at
the top of `tools/build.py`, and feed the price slide and the switch's hint
alike. If the list price on the shared price slide ever changes, the build
stops (and writes none of the five decks) until both are checked.

**What's new changes; the rest doesn't.** `src/variants/renewal/whats-new.json`
is the one list of new services. Each item has a `start` and a `retire` date,
whether it is `included` in membership, what it costs and how to book it. A
build shows the items live that day, newest first, four at most, and stops if
there are none (it also stops on a mistyped date or a missing picture, and says
which items it left off when more than four are live). Nothing retires by
itself: a card stays on the live deck until someone rebuilds and pushes. Review
the list each quarter: add what launched, check each `retire` date, and
rebuild. Only list something a member can book today.

```bash
python3 tools/build.py --deck renewal                    # as of today, into renewal/index.html
python3 tools/build.py --deck renewal --date 2027-06-01  # preview a later date
python3 tools/build.py --deck tour --only 05,29          # preview just those slides
```

`--date` and `--only` are previews. They write to `preview/index.html`
(git-ignored; open `/longevity/preview/` on the local server) and never touch a
live deck.

The card pictures in `assets/new/` are the live site's own pictures of each
service. A deck's variant folder may also hold `deck.css`, `deck.js` and
`prep-extra.html` (a control placed above the preparation screen's buttons);
the build adds them to that deck only.

**The nature pictures** (`assets/ink/birch`, `rings`, `fern`, `dawn`) are generated photographs, each with an engraved twin traced
from it line for line, so the engraving can develop into the photograph in
place. `tools/make_renewal_art.py SOURCE_DIR OUT_DIR CHECK_DIR` turns each
photograph and its twin into the two files (see its first lines). None of them shows the clinic.

Not in the deck: other members' stories, loyalty pricing and the monthly plan.

## Presenting

- Arrow keys, space or a click move through the deck.
- **B** (or **.**) fades to a blank cream screen when the conversation takes
  over; any key or a click brings the same slide back.
- The "All presentations" pill (top left, shown when the mouse moves) returns
  to the launcher.

## How it's built

The five `*/index.html` pages are GENERATED. Edit the pieces in `src/`, then run:

```bash
python3 tools/build.py              # all five
python3 tools/build.py --deck tour  # one
```

| Piece | What it is |
|---|---|
| `src/slides/NN-key.html` | The shared slides. Its `<style>` is lifted into the page head; rules are scoped to the slide's class. |
| `src/variants/<deck>/NN-key.html` | Slides only one deck has (tour's "What happens next", intake's "Where you are"), or a deck's own copy of a shared slide (same name wins). |
| `tools/build.py` → `DECKS` | Each deck's slide list, in order, and the words it changes on shared slides. Every edit must match exactly once, so a reworded slide stops the build instead of leaving one deck with stale words. |
| `src/kit.css` | The shared look: tokens, type, paper, glass, engravings, the develop effect, dividers, motion, the geese. |
| `src/covers.html`, `src/covers.css` | Preparation screen (front desk) and the personalised welcome. |
| `src/runtime.js` | Footer, page numbers and Part marks, slide activation (`.in-view`, crossfades, device continuity, steps marker), per-slide hooks (`data-hook`), count-ups (`data-count`, `data-count-delay`, `data-count-dur`), drawn Part numbers, the geese, the B blank screen, covers, fullscreen, PDF export. |
| `assets/` | Shared by all five decks (the build points each page at `../assets/`). |
| `deck-stage.js` | The shared slide engine (unchanged). |

`python3 tools/build.py --deck tour --only 05,29 --out build/x.html` builds a
review page with just those slides. Add `?dev` to the address to skip the cover
screens while reviewing (no name is ever read from the address). After a
change, run `python3 ../tools/stamp_updated.py` so the launcher's
"Updated" tags move.

**The geese** (welcome screen and mission slide) are real footage: a Higgsfield
Seedance clip of Canada geese, slowed to 0.75× with motion interpolation, the
grey sky keyed to white and the birds inked forest (`assets/ink/geese.webm`,
`.mp4`). `mix-blend-mode: multiply` leaves only the birds on the paper. They fly
when the screen comes up, then again every ~18 s while it stays; hidden for
reduced motion and in print.

Privacy: names typed on the preparation screen stay in the page; nothing is
stored or sent. Third parties: Google Fonts, and the live sample dashboard
loads three.js from cdnjs (it carries no patient data).
