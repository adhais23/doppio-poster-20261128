# Doppio poster — make.fun entry

Original poster for Doppio, an AI note taker for meetings, classes and
calls. Made with PIL in this session (`render_poster.py` renders
`poster.png`, 1080x1080). The official Doppio logo is drawn unaltered
from the SVG in the bounty rules (Outfit 700 wordmark). Only the facts
from the rules are shown: 60+ languages even mid-sentence (Bangla +
English), no bot joins, audio never kept, summary + action items right
after the meeting, speaker labels, Ask Doppio with timestamped answers.
Free: 2 hours a month, no card.

## The X post (posted by alesha)

Caption — own words first, then the sponsor text exactly as written,
plus play code `makefun-cattail-basil-festival`:

> My meetings finally take their own notes.
>
> AI note taker in 60+ languages. No bot joins. Try free:
> heydoppio.com/?ref=makefun @heydoppio
> makefun-cattail-basil-festival

Attach `poster.png` to the post, from a public X account, before the
deadline (29 Nov 2026 17:00 UTC / 30 Nov 00:00 WIB). Keep the post up
and the account public until results are out (13 Dec 2026).

## Entry program

`main.ts` (the kit starter, Node 22) copies `POST.json` from the repo
root to `/output/POST.json`. That is all it does — the post itself is
the entry, scored on likes + reposts + quotes at the deadline.

`POST.json` holds the post's address once it is posted:

```json
{"url": "https://x.com/<handle>/status/<id>"}
```

## Run locally

```sh
python3 render_poster.py   # renders poster.png
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```
