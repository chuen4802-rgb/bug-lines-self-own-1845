# bug-lines-self-own-1845

[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/chuen4802-rgb/bug-lines-self-own-1845/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/chuen4802-rgb/bug-lines-self-own-1845/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

## The entry

> Security camera keeps alerting "unknown man in kitchen at 3 a.m." — it's always me eating shredded cheese from the bag

## Why it works

The first half reads exactly like a genuine bug report: a home security
camera keeps raising an alert, and the alert text is quoted the way a
frustrated user would paste it into a title. Nothing about it needs any
technical knowledge — anyone who has seen a phone notification gets it
instantly.

The turn comes in the last few words. The "unknown man" is not an intruder
and the camera is not broken; the reporter is confessing, apparently
without noticing, that he is the one standing in his own kitchen at 3 a.m.
The detail that sells it is the shredded cheese eaten straight from the
bag: it is specific, visual, slightly shameful, and completely ordinary.
A grander midnight snack would feel written; a handful of bagged cheese
feels true.

That is also why the report is funny rather than just a mishap. The
reporter filed the complaint himself, which means he looked at footage of
his own 3 a.m. cheese habit, decided the camera was at fault, and wrote it
up. The bug is working perfectly. The user is the incident.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library and writes the one-line
entry to `/output/entry.txt`.
