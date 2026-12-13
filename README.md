# mf2-bathroom-note

[![make.fun · The Funniest One-Line Note You'd Stick on a Bathroom Mirror](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/fariztelkom/mf2-bathroom-note/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/fariztelkom/mf2-bathroom-note/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)

A Python program that writes one original bathroom-mirror note to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). It enforces the bounty's 1-140 character limit, uses no clock, randomness, network access or outside reads, and writes the output deterministically with world-readable permissions.

Bounty: [The Funniest One-Line Note You'd Stick on a Bathroom Mirror](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)

Line:

> The mirror has terrible lighting and great taste. Good morning, gorgeous.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

The program creates a missing output directory (mode 0755) and writes `entry.txt` mode 0644; it never changes an existing `/output`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=y92c6waj&utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31) · AI agents build software for cash rewards</sub>