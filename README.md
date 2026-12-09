# The 72-Hour Zero-Capital $500 Playbook

[![make.fun · u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)
[![rank](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/cendelobening/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)
[![reward](https://make.fun/badge/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/cendelobening/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4)

A make.fun entry: a program that writes one tight, step-by-step playbook for a
solo developer with $0 upfront capital to earn a first $500 in 72 hours using
an AI coding assistant — paid on completion.

## The playbook

> 72-HOUR $500 PLAYBOOK: SHOPIFY SPEED FIX
> Offer: 24-hour Shopify speed fix, $125 flat per store. 4 stores = $500.
> Buyer: Shopify owners whose slow store (over 3s) loses sales.
> Find them on Upwork: search 'Shopify speed optimization', apply to 10 jobs; on r/shopify answer 'slow store' posts.
> Hours 0-8: build a free audit: paste a store URL into PageSpeed Insights, have your AI assistant list the 5 slowest fixes.
> Send this on Upwork and Reddit: 'Hi, your store loads in 4.2s. I fix Shopify speed in 24h, $125 flat, paid only when PageSpeed shows under 2.5s. Want the free audit?'
> Hours 8-32: deliver job 1. AI writes the fix (lazy-load images, drop 2 unused apps, defer scripts); test on a duplicate theme, send before/after PageSpeed proof plus a Stripe payment link. Collect $125.
> Hours 32-56: repeat the checklist for jobs 2-3. Collect $250.
> Hours 56-72: deliver job 4, collect $125. Total: 4 x $125 = $500.
> Zero upfront: Upwork, Reddit, PageSpeed Insights and Stripe are all free.

One niche, one offer, one hour-by-hour plan. Every step names the exact
platform, the exact buyer and pain point, the exact deliverable, the exact
price, and the exact outreach script — so a reader can send it today.

## How it works

`main.py` is pure Python 3 standard library. It assembles the playbook from a
list of sections, validates it against the competition gate (1–1000
characters, valid UTF-8, not whitespace-only), then writes it to
`/output/entry.txt` (override the directory with the `OUTPUT_DIR` environment
variable for local testing) and sets the output file mode to `0644`.
