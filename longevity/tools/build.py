#!/usr/bin/env python3
"""Builds the five Longevity decks from one source.

  longevity/intro-intake/index.html   Introductory Meeting & Possible Intake
  longevity/intro/index.html          Introductory Meeting (intake booked later)
  longevity/tour/index.html           Walk-in Visit
  longevity/intake/index.html         Medical Intake
  longevity/renewal/index.html        Annual Review & Renewal (returning members)

The decks are written in pieces so they can be worked on a slide at a time:

  src/shell.html     the page, with {{CSS}} {{COVERS}} {{SLIDES}} {{RUNTIME}}
  src/kit.css        the shared look: tokens, type, paper, glass, engravings, motion
  src/covers.css     the cover screens and the floating controls
  src/covers.html    the preparation and welcome screens
  src/runtime.js     slide activation, live slides, covers, export, fullscreen
  src/slides/*.html  the shared slides, one per file. A file may start with
                     <style> blocks; they are lifted into the page head.
  src/variants/<v>/  slides only one deck has, or a deck's own copy of a
                     shared slide (same file name wins). A deck may also keep
                     here: deck.css (placed after the shared styles and BEFORE
                     the slides' own, so a slide's rule of equal weight wins),
                     deck.js (appended to the runtime), prep-extra.html (a
                     control for the preparation screen, placed above its
                     buttons) and whats-new.json (dated cards; see the renewal
                     deck).

Each deck below lists its slides in order and the wording it changes. Every
edit must match exactly once, so a reworded source slide fails the build
instead of silently keeping the wrong words in one deck.

  python3 tools/build.py                          -> all five decks
  python3 tools/build.py --deck tour              -> one deck
  python3 tools/build.py --deck tour --only 05,29  -> a review page with just those slides
  python3 tools/build.py --deck renewal --date 2027-06-01
                                                  -> the renewal deck as it would build that day
                                                     (which "what's new" cards are live)

--only and --date are previews. They never touch a live deck: without --out
they write to preview/index.html (git-ignored; open it at /longevity/preview/).
Nothing is written at all unless every deck in the run builds cleanly.
"""
import argparse
import html
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PREVIEW = ROOT / "preview" / "index.html"    # same depth as a deck, so its asset paths resolve
SRC = ROOT / "src"

SHARED = ["01-title", "02-mission", "03-this-is-optimal", "05-agenda", "07-part1", "08-highlights",
          "09-team", "12-sys-testing", "13-sys-assessment", "14-sys-plan", "15-sys-scans",
          "16-sys-portal", "17-wait-time", "18-supplement", "21-value", "22-plans",
          "23-cancellation", "24-missed-payment", "25-rights", "26-part2", "28-part3", "30-next-steps"]
SYSTEM = ["12-sys-testing", "13-sys-assessment", "14-sys-plan", "15-sys-scans", "16-sys-portal"]

BRANCH = ('<span class="who branch"><svg viewBox="0 0 30 30" fill="none" stroke="currentColor" stroke-width="2.2" '
          'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 28v-9"/><path d="M15 19c0-5-8-6-8-12"/>'
          '<path d="M15 19c0-5 8-6 8-12"/><circle cx="7" cy="5" r="2.4" fill="currentColor" stroke="none"/>'
          '<circle cx="23" cy="5" r="2.4" fill="currentColor" stroke="none"/></svg>Branch point</span>')


def agenda_rows(rows):
    """rows: (title, who) — who=None marks a branch point."""
    out = []
    for i, (h3, who) in enumerate(rows):
        cls = "step is-branch rv" if who is None else "step rv"
        tail = BRANCH if who is None else f'<span class="who">{who}</span>'
        out.append(f'      <li class="{cls}" style="--d:{.45 + i * .13:.2f}s">\n'
                   f'        <span class="dot-num">{i + 1:02d}</span>\n'
                   f'        <h3>{h3}</h3>\n'
                   f'        {tail}\n'
                   f'      </li>')
    return "<ol>\n" + "\n".join(out) + "\n      </ol>"


def step_rows(rows):
    return "\n".join(f'        <li class="rv" style="--d:{.4 + i * .1:.1f}s"><span class="n">{i + 1:02d}</span><b>{b}</b><span>{s}</span></li>'
                     for i, (b, s) in enumerate(rows))


STEPS_OL = (r'(<ol class="steps">\n).*?(\n      </ol>)', True)
AGENDA_OL = (r'<ol>\n.*?\n      </ol>', True)

# The renewal deck's two prices (see its entry in DECKS).
LIST_PRICE = "$1,495"
FAMILY_PRICE = "$1,345.50"                       # 10% off, per adult, billed yearly
FAMILY_DOLLARS, _, _cents = FAMILY_PRICE.partition(".")
FAMILY_CENTS = "." + _cents if _cents else ""

DECKS = {
    # ── the full first visit: the redesign's own words ──
    "intro-intake": dict(
        title="Introductory Meeting &amp; Possible Intake — Optimal Clinic",
        deck_name="Introductory Meeting & Possible Intake — Optimal Clinic, Barrie",
        doc="Optimal — Introductory Meeting — ",
        slides=SHARED,
        covers=[], edits={},
    ),

    # ── first visit, intake booked for a later date ──
    "intro": dict(
        title="Introductory Meeting — Optimal Clinic",
        deck_name="Introductory Meeting — Optimal Clinic, Barrie",
        doc="Optimal — Introductory Meeting — ",
        slides=SHARED,
        covers=[],
        edits={
            "01-title": [
                ("Frame the visit: about 60 minutes, led by the admin team and an NP, ending with a membership and intake decision.",
                 "Frame the visit: 15–25 minutes, led by the admin team and an NP, ending with a membership decision. Intake is booked for a later date."),
                ("Introductory meeting &amp; possible <em>intake</em>.", "Introductory meeting &amp; possible <em>membership</em>."),
                ("<dd>Up to ~60 minutes</dd>", "<dd>15–25 minutes</dd>"),
                ("<dd>Membership &amp; intake decision</dd>", "<dd>Membership decision</dd>"),
            ],
            "05-agenda": [
                ("Walk the four parts. Flag the two branch points — goal alignment, and intake now or later. Payment happens at the front desk.",
                 "Walk the four parts. One branch point: goal alignment. If approved, payment and intake booking happen at the front desk."),
                ("~60 minutes · 4 parts", "15–25 minutes · 4 parts"),
                (AGENDA_OL, agenda_rows([("Overview of Optimal Membership", "Admin team"),
                                         ("Discuss goals of care with your Nurse Practitioner (NP)", "Nurse Practitioner"),
                                         ("NP confirms goal alignment", None),
                                         ("If approved: pay &amp; book your intake", "Admin team")])),
            ],
            "28-part3": [
                ("Then the second branch point: complete the full medical intake now, or book it for this / next week.",
                 "Then the patient's branch point: if the NP has confirmed fit, pay at the front desk and book the intake for a later date."),
                ("Confirmed? Book your <em>intake</em> now or later.", "Approved? Join today &amp; book your <em>intake</em>."),
            ],
            "30-next-steps": [
                ("Close: five onboarding steps, then invite questions.",
                 "Close: five onboarding steps — pay and book today, intake on a later date. Invite questions."),
                (STEPS_OL, r"\g<1>" + step_rows([("Pay", "At the front desk"), ("Schedule intake", "For a later date"),
                                                 ("Clinic forms", "Read and review"), ("Questions?", "Discuss at intake"),
                                                 ("Complete intake", "In-person")]) + r"\g<2>"),
            ],
        },
    ),

    # ── walk-in: the care coordinator, a tour, no commitment ──
    "tour": dict(
        title="Walk-in Visit — Optimal Clinic",
        deck_name="Walk-in Visit — Optimal Clinic, Barrie",
        doc="Optimal — Walk-in Visit — ",
        who="Visitor",
        slides=["01-title", "02-mission", "03-this-is-optimal", "05-agenda", "07-part1", "08-highlights", "09-team",
                *SYSTEM, "17-wait-time", "18-supplement", "21-value", "22-plans",
                "26-part2", "28-part3", "29-what-next", "30-next-steps"],
        covers=[
            ("Introductory Meeting · Preparation", "Walk-in Visit · Preparation"),
            ("Let's set up <em>this meeting</em>.", "Let's set up <em>this visit</em>."),
            ('<span class="field-label">Patient name</span>', '<span class="field-label">Visitor name</span>'),
            ("Enter the patient's name to personalise their welcome screen. The name and date are also stamped onto the PDF you can export for the chart.",
             "Enter the visitor's name to personalise their welcome screen, or leave it blank. The name and date are also stamped onto the PDF you can export for your records."),
        ],
        edits={
            "01-title": [
                ('data-speaker-notes="Welcome the patient. Frame the visit: about 60 minutes, led by the admin team and an NP, ending with a membership and intake decision."',
                 'data-speaker-notes="Welcome the visitor. Frame the visit: about 15 minutes with the care coordinator — a short overview, a tour of the clinic, then questions. No commitment today."'),
                ("Patient orientation · Spring 2026 · Barrie, ON", "Walk-in visit · Spring 2026 · Barrie, ON"),
                ('style="--d:.15s">Introductory meeting</div>', 'style="--d:.15s">Welcome to Optimal</div>'),
                ("Introductory meeting &amp; possible <em>intake</em>.", "Welcome to Optimal. Let's show you <em>around</em>."),
                ("<dd>Admin team &amp; Nurse Practitioner</dd>", "<dd>Care coordinator</dd>"),
                ("<div><dt>Today's meeting</dt><dd>Up to ~60 minutes</dd></div>", "<div><dt>Today's visit</dt><dd>~15 minutes</dd></div>"),
                ("<div><dt>Outcome</dt><dd>Membership &amp; intake decision</dd></div>", "<div><dt>Commitment</dt><dd>None today</dd></div>"),
            ],
            "05-agenda": [
                ('data-speaker-notes="Walk the four parts. Flag the two branch points — goal alignment, and intake now or later. Payment happens at the front desk."',
                 'data-speaker-notes="Three parts, all with the care coordinator: overview, tour, questions. No branch points today — anyone who wants to go further books an introductory meeting with an NP."'),
                ("If you decide to join — payment is handled at the front desk.",
                 "No appointment needed today. If you'd like to go further, we'll book you an introductory meeting with a nurse practitioner."),
                ("~60 minutes · 4 parts", "~15 minutes · 3 parts"),
                ("Agenda for the introductory <em>meeting</em>.", "Agenda for your <em>visit</em>."),
                (AGENDA_OL, agenda_rows([("Overview of Optimal Membership", "Care coordinator"),
                                         ("A tour of the clinic", "Care coordinator"),
                                         ("Questions &amp; next steps", "Care coordinator")])),
            ],
            "07-part1": [("<span>Part 1 of 4</span>", "<span>Part 1 of 3</span>")],
            "30-next-steps": [
                ('data-speaker-notes="Close: five onboarding steps, then invite questions. Contact details on screen."',
                 'data-speaker-notes="Close: the road from today to membership, then invite questions. Offer to book the introductory meeting before they leave. Contact details on screen."'),
                ('style="--d:.1s">Patient onboarding</div>', 'style="--d:.1s">Your path forward</div>'),
                (STEPS_OL, r"\g<1>" + step_rows([("Book an introductory meeting", "With an NP"), ("Discuss goals of care", "At the meeting"),
                                                 ("Join", "If we're the right fit"), ("Book your intake", "For a later date"),
                                                 ("Complete intake", "In-person")]) + r"\g<2>"),
            ],
        },
    ),

    # ── the member's second visit: the full medical intake ──
    "intake": dict(
        title="Medical Intake — Optimal Clinic",
        deck_name="Medical Intake — Optimal Clinic, Barrie",
        doc="Optimal — Medical Intake — ",
        slides=["01-title", "03-this-is-optimal", "05-agenda", "06-where", "07-part1", "08-highlights", "09-team",
                *SYSTEM, "17-wait-time", "21-value", "22-plans", "25-rights", "26-part2", "28-part3", "30-next-steps"],
        covers=[
            ("Introductory Meeting · Preparation", "Medical Intake · Preparation"),
            ("Let's set up <em>this meeting</em>.", "Let's set up <em>this visit</em>."),
            ('<span class="field-label">Date of meeting</span>', '<span class="field-label">Date of visit</span>'),
        ],
        edits={
            "01-title": [
                ('data-speaker-notes="Welcome the patient. Frame the visit: about 60 minutes, led by the admin team and an NP, ending with a membership and intake decision."',
                 'data-speaker-notes="Welcome the patient back. They had their introductory meeting, were cleared by the NP, and joined. Today is the full medical intake, which completes onboarding."'),
                ("Patient orientation · Spring 2026 · Barrie, ON", "Member onboarding · 2026 · Barrie, ON"),
                ('style="--d:.15s">Introductory meeting</div>', 'style="--d:.15s">Medical intake</div>'),
                ("Introductory meeting &amp; possible <em>intake</em>.", "Welcome back. Let's get you <em>started</em>."),
                ("<div><dt>Today's meeting</dt><dd>Up to ~60 minutes</dd></div>", "<div><dt>Today's visit</dt><dd>Full medical intake</dd></div>"),
                ("<dd>Membership &amp; intake decision</dd>", "<dd>Onboarding complete</dd>"),
            ],
            "05-agenda": [
                ('data-speaker-notes="Walk the four parts. Flag the two branch points — goal alignment, and intake now or later. Payment happens at the front desk."',
                 'data-speaker-notes="Walk the three parts. Part 1 is a short recap they have heard before; the NP leads the intake."'),
                ("If you decide to join — payment is handled at the front desk.",
                 "Questions are welcome at any point — that's what today is for."),
                ("~60 minutes · 4 parts", "In person · 3 parts"),
                ("Agenda for the introductory <em>meeting</em>.", "Agenda for your <em>intake</em>."),
                (AGENDA_OL, agenda_rows([("A quick recap of your membership", "Admin team"),
                                         ("Your full medical intake", "Nurse Practitioner"),
                                         ("How care works from here", "Care team")])),
            ],
            "07-part1": [
                ('data-speaker-notes="Part 1: what the membership includes."',
                 'data-speaker-notes="Part 1: a short recap of what the membership includes. They heard this at the intro, so keep it brisk and skip anything they are clear on."'),
                ("Overview of Optimal <em>Membership</em>.", "A quick recap of your <em>membership</em>."),
                ("<span>Part 1 of 4</span>", "<span>Part 1 of 3</span>"),
            ],
            "26-part2": [
                ('data-speaker-notes="Hand off from the admin team to the NP. The NP takes over here for a one-on-one conversation."',
                 'data-speaker-notes="Hand off from the admin team to the NP for the full medical intake. The NP takes over, one-on-one. Invite questions throughout."'),
                ("Meet with your nurse <em>practitioner</em>.", "Your full medical <em>intake</em>."),
                ("You and your nurse practitioner will now discuss your goals of care.",
                 "You and your nurse practitioner will now complete your full medical intake."),
                ("<span>Part 2 of 4</span>", "<span>Part 2 of 3</span>"),
            ],
            "30-next-steps": [
                ('data-label="Next steps" data-speaker-notes="Close: five onboarding steps, then invite questions. Contact details on screen."',
                 'data-label="Care from here" data-speaker-notes="Close: how to use the membership from today, drawn from the wait-time promise, the portal and rights &amp; responsibilities. Invite questions. Contact details on screen."'),
                ('style="--d:.1s">Patient onboarding</div>', 'style="--d:.1s">Your membership</div>'),
                ("Next steps —<br>let's get you <em>started</em>.", "How care works<br>from <em>here</em>."),
                (STEPS_OL, r"\g<1>" + step_rows([("Book appointments", "Online, or call / text"), ("Urgent concern", "Same or next-day"),
                                                 ("Test results", "We'll notify you if needed"), ("Follow-ups", "Book when your NP asks"),
                                                 ("Anything else", "Send a secure message")]) + r"\g<2>"),
                ("We're happy to talk anything through — today or after you've thought it over.",
                 "We're happy to talk anything through — today, or any time as a member."),
            ],
        },
    ),

    # ── returning members, at the annual review: the system again, what's new, the renewal ──
    "renewal": dict(
        # The two prices the renewal deck states, kept in ONE place: the price slide's edits and the
        # preparation screen's switch both read them. LIST_PRICE must match the shared price slide
        # (the edits below match on it, so a new list price stops the build); then check FAMILY_PRICE
        # against Stripe ("Longevity Membership Core - Family Discount") before changing it here.
        fill={"{{LIST_PRICE}}": LIST_PRICE, "{{FAMILY_PRICE}}": FAMILY_PRICE},
        title="Annual Review &amp; Renewal — Optimal Clinic",
        deck_name="Annual Review & Renewal — Optimal Clinic, Barrie",
        doc="Optimal — Annual Review — ",
        who="Member",
        slides=["01-title", "05-agenda", "07-part1", *SYSTEM,
                "26-part2", "r4-whats-new", "28-part3", "21-value", "22-plans", "23-cancellation", "30-next-steps"],
        news="r4-whats-new",
        covers=[
            ("Introductory Meeting · Preparation", "Annual Review &amp; Renewal · Preparation"),
            ("Let's set up <em>this meeting</em>.", "Let's set up <em>this review</em>."),
            ('<span class="field-label">Patient name</span>', '<span class="field-label">Member name</span>'),
            ('<span class="field-label">Date of meeting</span>', '<span class="field-label">Date of visit</span>'),
            ("Enter the patient's name to personalise their welcome screen.", "Enter the member's name to personalise their welcome screen."),
            ("<span>Welcome</span>", "<span>Welcome back</span>"),
        ],
        edits={
            "05-agenda": [
                ('data-speaker-notes="Walk the four parts. Flag the two branch points — goal alignment, and intake now or later. Payment happens at the front desk."',
                 'data-speaker-notes="Three parts, about 15 minutes, all with the care coordinator: a refresher on the Optimal Health system, what\'s new at the clinic, and the renewal. No decision is needed today: the membership renews on its own."'),
                ("If you decide to join — payment is handled at the front desk.",
                 "Your membership renews on its own. There's nothing to sign today."),
                ("~60 minutes · 4 parts", "~15 minutes · 3 parts"),
                ("Agenda for the introductory <em>meeting</em>.", "Agenda for your annual <em>review</em>."),
                (AGENDA_OL, agenda_rows([("The Optimal Health system", "Care coordinator"),
                                         ("What's new at Optimal", "Care coordinator"),
                                         ("Your renewal", "Care coordinator")])),
            ],
            "22-plans": [
                ('data-speaker-notes="Annual $1,495. Families of 2+ adults: 10% off annual. Fees are HSA-eligible."',
                 f'data-speaker-notes="The renewal: {LIST_PRICE} for the year, charged automatically on the renewal date. Families of 2+ adults: 10% off annual, {FAMILY_PRICE} per adult. This slide shows the family price only if Family discount was switched on at the preparation screen before the deck began; to change it now, reload the page and set the deck up again. Fees are HSA-eligible. There is no separate renewal price."'),
                ('style="--d:.1s">Pricing</div>', 'style="--d:.1s">Your renewal</div>'),
                ("Membership <em>plans</em>.", "Your next <em>year</em>."),
                # the family price, shown when the preparation screen's switch is on. These match on the
                # list price, so a new one stops the build until both figures above are checked.
                ('<div class="over">Annual billing</div>', '<div class="over">Annual billing<span class="if-fam"> · family plan</span></div>'),
                (f'<div class="amt num"><b data-count>{LIST_PRICE}</b><span>/year</span></div>',
                 f'<div class="amt num std-amt"><b data-count>{LIST_PRICE}</b><span>/year</span></div>\n'
                 f'    <div class="amt num fam-amt"><b data-count>{FAMILY_DOLLARS}</b><span class="tail"><span class="cents">{FAMILY_CENTS}</span><span class="per">/year</span></span></div>'),
                ('<p class="renew">Renews once a year.</p>', '<p class="renew"><span class="if-fam">Per adult. </span>Renews once a year.</p>'),
                ('<div class="over">Family plan</div>', '<div class="over">Family plan<span class="if-fam"> · applied</span></div>'),
                ("<p>For families of 2 or more adults, fees are discounted 10% on the annual plan.</p>",
                 '<p class="if-std">For families of 2 or more adults, fees are discounted 10% on the annual plan.</p>\n'
                 f'    <p class="if-fam">Applied to your renewal: {LIST_PRICE} becomes {FAMILY_PRICE} a year for each adult.</p>'),
            ],
            "23-cancellation": [
                ("During the notice period, focus is continuity for existing concerns.\"",
                 "During the notice period, focus is continuity for existing concerns. The 60 days are counted back from the renewal date, which is why this review is best held about 90 days before it.\""),
            ],
            "30-next-steps": [
                ('data-speaker-notes="Close: five onboarding steps, then invite questions. Contact details on screen."',
                 'data-speaker-notes="Close: what happens between today and the next annual review, then invite questions. Contact details on screen."'),
                ('style="--d:.1s">Patient onboarding</div>', 'style="--d:.1s">After today</div>'),
                ("Next steps —<br>let's get you <em>started</em>.", "Next steps —<br>until your next <em>review</em>."),
                (STEPS_OL, r"\g<1>" + step_rows([("Results visit", "With your NP"), ("Plan refresh", "Your next 12 months"),
                                                 ("Body scans", "Every quarter"), ("Your renewal", "On your anniversary"),
                                                 ("Questions?", "Message us any time")]) + r"\g<2>"),
                ("We're happy to talk anything through — today or after you've thought it over.",
                 "We're happy to talk anything through — today, or any time as a member."),
            ],
        },
    ),
}


def news(deck, when):
    """The "what's new" cards: items live on `when`, newest first, four at most."""
    items = json.loads((SRC / "variants" / deck / "whats-new.json").read_text())["items"]
    day = when.isoformat()
    need = ("id", "start", "retire", "title", "what", "included", "cost", "detail", "image", "alt")
    for x in items:                                  # a typo here must stop the build, not hide a card
        name = x.get("id", "?")
        missing = [k for k in need if k not in x]
        if missing:
            raise SystemExit(f"whats-new.json: item {name!r} has no {', '.join(missing)}")
        for k in ("start", "retire"):
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(x[k])):
                raise SystemExit(f"whats-new.json: item {name!r}: {k} must be a date like 2026-09-08, not {x[k]!r}")
            try:
                date.fromisoformat(x[k])
            except ValueError:
                raise SystemExit(f"whats-new.json: item {name!r}: {k} {x[k]!r} is not a real date")
        if not x["start"] < x["retire"]:
            raise SystemExit(f"whats-new.json: item {name!r}: retire ({x['retire']}) must be after start ({x['start']})")
        if not isinstance(x["included"], bool):
            raise SystemExit(f"whats-new.json: item {name!r}: included must be true or false")
        if not (ROOT / x["image"]).is_file():
            raise SystemExit(f"whats-new.json: item {name!r}: picture {x['image']} is not in longevity/")
    current = sorted((x for x in items if x["start"] <= day < x["retire"]), key=lambda x: x["start"], reverse=True)
    live, dropped = current[:4], current[4:]
    if dropped:
        print(f"  note: {len(current)} \"what's new\" items are live on {day}; the slide holds four. "
              f"Left off (oldest): {', '.join(x['id'] for x in dropped)}")
    if not live:
        raise SystemExit(f"{deck}: no \"what's new\" item is live on {day}. Add one to whats-new.json, "
                         f"or take the Part 2 slides out of the deck.")
    e = lambda t: html.escape(t, quote=True)
    cards = []
    for i, x in enumerate(live):
        since = date.fromisoformat(x["start"]).strftime("%B %Y")
        cards.append(
            f'    <article class="card paper rv rv-glass{" incl" if x["included"] else ""}" style="--d:{.45 + i * .14:.2f}s">\n'
            f'      <div class="pic"><img class="kb" style="--kb-s:1.06;--kb-t:30s;--op:{x.get("focus", "50% 50%")}" src="{x["image"]}" alt="{e(x["alt"])}"></div>\n'
            f'      <div class="txt">\n'
            f'        <div class="when">New in {since}</div>\n'
            f'        <h3>{e(x["title"])}</h3>\n'
            f'        <p class="what">{e(x["what"])}</p>\n'
            f'        <div class="facts"><b>{e(x["cost"])}</b><span>{e(x["detail"])}</span></div>\n'
            f'      </div>\n'
            f'    </article>')
    incl = [x["title"] for x in live if x["included"]]
    extra = [x["title"] for x in live if not x["included"]]
    notes = "What the clinic has added, newest first. " \
        + (f"Included with membership: {', '.join(incl)}. " if incl else "") \
        + (f"Paid for separately: {', '.join(extra)}. " if extra else "") \
        + f"Every card can be booked today. Cards built {when.strftime('%B %-d, %Y')} from whats-new.json; a card leaves the slide the next time the deck is rebuilt after its retire date."
    return {"{{NEWS_CARDS}}": "\n".join(cards), "{{NEWS_N}}": str(len(live)),
            "{{NEWS_ASOF}}": f"As of {when.strftime('%B %Y')}", "{{NEWS_NOTES}}": e(notes)}


def apply(text, edits, where):
    for old, new in edits:
        if isinstance(old, tuple):          # (pattern, True): a regex over a block
            n = len(re.findall(old[0], text, re.S))
            if n != 1:
                raise SystemExit(f"{where}: block /{old[0][:40]}/ matched {n} times")
            text = re.sub(old[0], new, text, count=1, flags=re.S)
        else:
            n = text.count(old)
            if n != 1:
                raise SystemExit(f"{where}: {old[:60]!r} matched {n} times")
            text = text.replace(old, new)
    return text


def slide_file(deck, key):
    own = SRC / "variants" / deck / f"{key}.html"
    return own if own.exists() else SRC / "slides" / f"{key}.html"


def relocate(page):
    """The decks live one folder down from the shared assets."""
    page = re.sub(r'(["\'(])assets/', r"\1../assets/", page)
    page = page.replace('href="colors_and_type.css"', 'href="../colors_and_type.css"')
    page = page.replace('src="deck-stage.js"', 'src="../deck-stage.js"')
    page = page.replace('href="../"', 'href="../../"')     # "All presentations" -> the launcher
    return page


def build(deck, only=None, out=None, when=None):
    cfg = DECKS[deck]
    own = SRC / "variants" / deck
    keys = cfg["slides"]
    if only:
        want = [k.strip() for k in only.split(",") if k.strip()]
        keys = [k for k in keys if any(k.startswith(w) for w in want)]
    if not keys:
        raise SystemExit("no slides matched")

    css = [(SRC / "kit.css").read_text(), (SRC / "covers.css").read_text()]
    if (own / "deck.css").exists():
        css.append((own / "deck.css").read_text())
    slides = []
    for key in keys:
        f = slide_file(deck, key)
        text = apply(f.read_text(), cfg["edits"].get(key, []), f"{deck}/{key}")
        if key == cfg.get("news"):
            for mark, value in news(deck, when or date.today()).items():
                if text.count(mark) != 1:
                    raise SystemExit(f"{f.name}: expected {mark} exactly once")
                text = text.replace(mark, value)
        for style in re.findall(r"<style>(.*?)</style>", text, re.S):
            css.append(f"/* ── {f.name} ── */\n{style.strip()}\n")
        body = re.sub(r"<style>.*?</style>\s*", "", text, flags=re.S).strip()
        if body.count("<section") != 1:
            raise SystemExit(f"{f.name}: expected exactly one <section>")
        slides.append(f"<!-- {f.relative_to(SRC)} -->\n{body}")
    unused = set(cfg["edits"]) - set(cfg["slides"])
    if unused:
        raise SystemExit(f"{deck}: edits for slides it does not show: {sorted(unused)}")

    cover_edits = list(cfg["covers"])
    if (own / "prep-extra.html").exists():     # a deck's own control, above the preparation screen's buttons
        extra = (own / "prep-extra.html").read_text()
        for mark, value in cfg.get("fill", {}).items():
            if mark not in extra:
                raise SystemExit(f"{deck}/prep-extra.html: expected {mark}")
            extra = extra.replace(mark, value)
        if "{{" in extra:
            raise SystemExit(f"{deck}/prep-extra.html: an unfilled {{{{…}}}} mark is left")
        cover_edits.append(('          <div class="prep-actions">\n', extra + '          <div class="prep-actions">\n'))
    covers = apply((SRC / "covers.html").read_text(), cover_edits, f"{deck}/covers")
    runtime = apply((SRC / "runtime.js").read_text(), [
        ("Runtime for the Introductory Meeting & Possible Intake deck.", f"Runtime for the {cfg['deck_name'].split(' — ')[0]} deck."),
        ("const DECK_NAME = 'Introductory Meeting & Possible Intake — Optimal Clinic, Barrie';", f"const DECK_NAME = '{cfg['deck_name']}';"),
        ("document.title = 'Optimal — Introductory Meeting — ' + (getName() || 'Patient')",
         f"document.title = '{cfg['doc']}' + (getName() || '{cfg.get('who', 'Patient')}')"),
    ], f"{deck}/runtime")
    if (own / "deck.js").exists():
        runtime += "\n" + (own / "deck.js").read_text()
    shell = apply((SRC / "shell.html").read_text(), [
        ("<title>Introductory Meeting &amp; Possible Intake — Optimal Clinic</title>", f"<title>{cfg['title']}</title>"),
    ], f"{deck}/shell")

    page = (shell.replace("{{CSS}}", "\n".join(css))
                 .replace("{{COVERS}}", covers)
                 .replace("{{SLIDES}}", "\n\n".join(slides))
                 .replace("{{RUNTIME}}", runtime))
    page = relocate(page)
    dest = Path(out) if out else ROOT / deck / "index.html"
    return dest, page, len(slides)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--deck", choices=list(DECKS), help="build one deck (default: all)")
    ap.add_argument("--only", help="a preview: comma-separated slide-name prefixes, e.g. 05,29 (needs --deck)")
    ap.add_argument("--out", help="write here instead of <deck>/index.html (needs --deck)")
    ap.add_argument("--date", help="a preview: YYYY-MM-DD, build dated cards as of this day (needs --deck)")
    a = ap.parse_args()
    if (a.out or a.only or a.date) and not a.deck:
        raise SystemExit("--out, --only and --date need --deck")
    when = None
    if a.date:
        try:
            when = date.fromisoformat(a.date)
        except ValueError:
            raise SystemExit(f"--date must be a date like 2027-06-01, not {a.date!r}")
        if a.date and "news" not in DECKS[a.deck]:
            raise SystemExit(f"--date only changes a deck with dated cards; {a.deck} has none")
    # A partial deck or another day's cards is a preview: it must never land on a live deck.
    preview = bool(a.only or a.date)
    out = a.out or (PREVIEW if preview else None)
    if preview and Path(out).resolve() in {(ROOT / d / "index.html").resolve() for d in DECKS}:
        raise SystemExit("--only and --date are previews: --out cannot be a live deck's index.html")
    # Build everything first, write only when every deck built: one failing deck leaves the rest untouched.
    built = [(deck, *build(deck, a.only, out, when)) for deck in ([a.deck] if a.deck else DECKS)]
    for deck, dest, page, n in built:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page)
        where = dest.relative_to(ROOT) if dest.is_relative_to(ROOT) else dest
        print(f"{deck}: {n} slides -> {where}" + ("   (a preview; the live deck was not touched)" if preview else ""))


if __name__ == "__main__":
    main()
