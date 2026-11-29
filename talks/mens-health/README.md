# Optimal Men's Health (group talk)

25 slides on testosterone, the Baseline (two visits), how treatment is kept safe, prices and why Optimal.
Opens on a 66-second film, then the slides. PDF: [`mens-health-talk.pdf`](mens-health-talk.pdf).

**Draft.** The answers taken from the clinic's TRT protocol (slides 5, 6 and 15–19) and the "on hold" route on
slide 14 still need the nurse practitioners' sign-off. The page is `noindex`, but anyone with the link can open it.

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
