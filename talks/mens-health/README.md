# Optimal Men's Health (group talk)

A 19-slide talk (the signs, the Baseline's two visits, who you'll see, why Optimal, the prices, the close, questions)
and a 7-page appendix for the questions that come up (safety, side effects, children, an unexpected result).
Opens on a 66-second film with music. Speaker notes open in a presenter window (N). PDF: [`mens-health-talk.pdf`](mens-health-talk.pdf).

**Draft.** The answers taken from the clinic's TRT protocol (pages 4, 5 and 22–26) and the "on hold" route on
page 21 still need the nurse practitioners' sign-off. The page is `noindex`, but anyone with the link can open it.

## Don't edit this folder

Everything here except this README is **generated**. The source is the private repo `optimal-film-lander`
(`talk/tools/build_deck.py`, words from the Men's Health landing page). Its publish script mirrors the built talk
into this folder and deletes anything else, so an edit made here is lost on the next publish.

To change the talk, in `optimal-film-lander`:

```bash
python3 talk/tools/build_deck.py      # rebuild the talk
npm run check                         # the copy rules
bash talk/tools/publish_talk.sh       # copy it here, with its PDF and the thumbnail
```

Then commit and push this repo.
