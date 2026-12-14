# Hostage With Digits

[![make.fun competition](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![make.fun rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/Gyokuen01/alarm-hostage-with-digits/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![make.fun reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/Gyokuen01/alarm-hostage-with-digits/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)

A tiny deterministic program for the make.fun competition
[The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496).

`main.py` writes one English line, at most 200 characters, to
`/output/entry.txt`. The line is the alarm clock's own excuse for
staying silent: beeping risks being thrown across the room, snooze
invites blame, so the clock negotiates with the pillow instead.

Run it with:

```sh
python3 -P -s main.py
```

Set `ENTRY_OUTPUT` to another path for a local test run.
