# StudyOps

## What is it?

StudyOps is a command-line flashcard app for studying. You keep your questions
and answers in a CSV file, and the app asks you the cards that are due today.
It uses the Leitner system: a correct answer moves a card to a higher box, so
you see it less often, and a wrong answer sends it back to box 1. Your progress
is saved in a JSON file, and a report shows how many cards are in each box.

## Sample output of `study-ops report`

```
box 1: 32
box 2: 0
box 3: 0
box 4: 0
box 5: 0
next 7 days: 12 20 0 0 0 0 0
```

## Install and run

```
uv sync
uv run study-ops sync
uv run study-ops --deck decks/my-deck.csv review
```

Other commands: `sync`, `report`, `add FRONT BACK [--kind number]`.

## Deck format

CSV with the header `front,back,kind`. `kind` is `text` (default) or `number`.
Separate several correct answers with `|`.

```
front,back,kind
با کدام دستور چیزی را روی صفحه چاپ می‌کنیم؟,print,text
نوع مقدار 'hello' چیست؟,str|string,text
```

## Design

An arrow means "depends on".

```mermaid
graph TD
  cli --> files & importer & progress & storage & session & stats & reports
  files --> errors & importer & models & textnorm
  importer --> errors & models & textnorm
  models --> errors
  storage --> errors
  session --> leitner & judge
  progress --> leitner & textnorm
  judge --> textnorm
  feedback --> textnorm
```

## Quality

Test coverage: 94.07%. Fixed bugs are listed in [BUGLOG.md](./BUGLOG.md).