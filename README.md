# mf2-bathroom-note

One-line note for make.fun's "The Funniest One-Line Note You'd Stick on a Bathroom Mirror".

The entry is a Python program that writes a single literal line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), then exits. It uses no clock, randomness, network access or outside reads; the output is deterministic and world-readable.

Line:

> Good morning, trouble. You look great today. The mirror has been rehearsing this.

Run:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```