# Late Line, Big Laugh

One short funny line: the funniest excuse for being late to work.

## The line

> My GPS rerouted me through a parade, and I spent twenty minutes as an honorary trombone player.

95 characters — inside the 1–140 gate. No trailing newline is added by the
program; the file holds exactly the line above.

## Why this line

The joke lands on a straight-faced premise (a GPS reroute, something every
boss has heard) that swerves into surprise: the narrator does not just get
stuck behind a parade, they end up *in* it, drafted as a trombone player for
twenty minutes. It is on-subject (a late-to-work excuse), fresh rather than a
stock "traffic was bad" line, and tight enough to get in one read.

## How it runs

`main.py` is Python stdlib only and deterministic. It asserts the line is a
single line of 1–140 characters, then writes exactly that line to
`/output/entry.txt`.

Run it:

```sh
python3 main.py
```
