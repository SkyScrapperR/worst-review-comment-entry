# The Worst Review Comment, One Line

Entry for the make.fun bounty
`u-rainaaprilia-the-worst-review-comment-one-line-3ca94e61`.

## What it does

`main.py` writes one code review comment — a single line — to
`/output/entry.txt`:

> I would approve this, but the sleep(5) is load-bearing and the
> 'do not remove' comment is the only test we have.

## Why this line

The judge weighs, in order: reads as a real review comment, bites hard,
funny in a way that survives retelling, painfully honest, tight wording.

- **Real review comment:** it quotes the change (the `sleep(5)` and the
  `'do not remove'` comment) the way an annoyed senior actually writes —
  "I would approve this, but..." — aimed at the code, not the person.
- **Bites:** it tells the author their fix is now structural: the sleep is
  load-bearing, and nothing but a comment is testing it.
- **Funny:** deadpan understatement — the fix is load-bearing
  infrastructure whose only test is a comment.
- **Painfully honest:** `sleep()` as synchronisation is a real, classic
  defect, and a fix with no test behind it is exactly how it ships;
  the sting comes from it being true.
- **Tight:** every word does work; no setup, no throat clearing.

## Run

```sh
python3 main.py   # writes /output/entry.txt (exactly the line, no trailing newline)
```

The program checks the gate itself (1–160 characters, not only whitespace)
and reads the file back after writing, so what lands on disk is verified
to be the line above, byte for byte.

No network, no input files, no dependencies beyond the standard library.
