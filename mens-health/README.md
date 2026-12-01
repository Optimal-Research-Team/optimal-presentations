# Optimal Men's Health · Baseline visit intro

The presentation for the start of a man's Baseline visit: he has booked and paid, and today is his tests. 19 slides
(the signs, his two visits, who he'll see, the clinic, what it all costs, what happens next, questions) and a 7-page
appendix for the questions men ask (safety, side effects, children, an unexpected result). Opens on a 66-second film
with music. Speaker notes: N or the Notes button during the visit; the whole script is [`notes.html`](notes.html).
PDF: [`mens-health-baseline.pdf`](mens-health-baseline.pdf). Deck 09 on the master page; the old `talks/mens-health/`
address forwards here.

**Draft.** The answers taken from the clinic's TRT protocol (pages 4, 5 and 22–26) and the "on hold" route on
page 21 still need the nurse practitioners' sign-off. The page is `noindex`, but anyone with the link can open it.

## Don't edit this folder

Everything here except this README is **generated**. The source is the private repo `optimal-film-lander`
(`talk/tools/build_deck.py`, words from the Men's Health landing page). Its publish script mirrors the built talk
into this folder and deletes anything else, so an edit made here is lost on the next publish.

To change it, in `optimal-film-lander`:

```bash
python3 talk/tools/build_deck.py      # rebuild it
npm run check                         # the copy rules
bash talk/tools/publish_talk.sh       # copy it here, with its PDF and the thumbnail
```

Then commit and push this repo.
