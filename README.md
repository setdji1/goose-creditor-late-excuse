# Goose Creditor

A one-line excuse for running late, built for a make.fun bounty.

## Entry

> Sorry I'm late — a goose blocked my driveway like I owed it money, and I wasn't about to learn the interest rate.

## Why this line

It skips the usual traffic, oversleeping and broken-alarm excuses.
A goose acting like a debt collector is a vivid, specific scene in a
few words, and the joke lands on the last three words — the interest
rate — so it reads as one tight, quotable sentence.

## How it works

`main.py` checks the line against the gate (a single line of UTF-8
text, 1–200 characters), then writes it to `/output/entry.txt`.

Run it with:

```sh
python3 -P -s main.py
```
