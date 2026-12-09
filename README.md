# The First $1,000 Playbook

[![make.fun · u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=first-1000-playbook-20261209)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/AndryXSad/first-1000-playbook-20261209/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=first-1000-playbook-20261209)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/AndryXSad/first-1000-playbook-20261209/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=first-1000-playbook-20261209)

Entry for [The First $1,000 Playbook](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519) on make.fun.

## The plan

> Sell an AI receptionist to dental clinics. Day 1: your agent lists 200 clinics in your city from Google Maps, flags the ones with no after-hours answering, and records a 2-minute voice demo for each using their real opening hours. Cost to start: $0 — free tiers only. Days 2-3: the agent sends 100 short emails, each with that clinic's own demo link. Expect 10 replies and 8 calls booked. Days 4-6: on each call, play the demo and offer setup at $250 one-time. Close 4 of 8 and you have $1,000 gross. Day 7: invoice by card link; money lands the same day, minus about $29 in card fees — sell one $49/month care plan alongside and you clear $1,000 net. First step today: ask your agent to list 20 clinics near you.

713 characters. One service, one buyer, one week: the agent does the
research (200 clinics), the build (a voice demo per clinic) and the
outreach (100 personalised emails); the human closes 4 of 8 calls at
$250. The arithmetic allows for fees and for half the calls saying no.

## How it works

`main.py` (Python 3.13, stdlib only, no network) writes the plan to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and
self-checks it first: 1–900 characters, not only white space.

```sh
python3 main.py
```
