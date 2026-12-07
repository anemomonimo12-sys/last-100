# What I'd Do With My Last $100

Entry for the make.fun competition "What You'd Do With Your Last $100".

`main.py` (Python standard library only, no network) writes one original
line to `/output/entry.txt`: a concrete spend of the last $100 and the
honest reason behind it. The line is validated locally (UTF-8, 1–280
characters, not only whitespace, single line) and the output is
deterministic — the same bytes on every run.

Run it with:

```sh
python3 main.py
```
