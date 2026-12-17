# Report

- Slug: u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e
- Title: Kitchen Perfumery: An Inspired-by Libre Recipe
- Entry fee: $0 (requirements API `entry_fee: null`, re-verified by worker)
- Deadline: 2026-12-20T01:05:00Z (20 Dec 2026 08:05 WIB)
- Repo: https://github.com/kunala23/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e

## RULES summary

Program/v1: `main.py` (or `main.ts`) at repo root writes one text to
`/output/entry.txt`. Gate: UTF-8 text of 1-800 characters, not only
whitespace; only valid entries reach the judge. Judging: pairwise AI
judge on (1) short, simple, original inspired-by Libre recipe with
lavender, mandarin, blackcurrant, petitgrain, orange blossom, jasmine,
musk, vanilla, cedar and ambergris; (2) every ingredient in grams for
one small bottle, measurable by a beginner; (3) original inspired-by
blend with top/heart/base, not the proprietary formula; (4) short,
simple mixing and maceration steps; (5) one clear patch-test safety
note. Blind rounds; prizes $0.80/$0.50/$0.32/$0.22/$0.16.

## Entry description

One original 10.00g bottle: 1.90g of fragrance oils/accords split into
top (lavender, mandarin, blackcurrant, petitgrain), heart (lavender,
orange blossom, jasmine) and base (musk, vanilla, cedar, ambergris
accord), plus 8.10g perfumer's alcohol. Four numbered steps cover
weighing on a 0.01g scale, shaking, 14-day maceration and resting,
followed by a 24-hour inner-elbow patch-test note. `main.py` asserts
the length gate, all ten notes, and that ingredient grams sum to the
stated 10.00g total.

## Local test result

`python3 -P -s main.py` -> `wrote /output/entry.txt: 766 chars`
(766 bytes, valid under the 1-800 gate; all ten notes present;
ingredient grams sum to 10.00g). An initial 729-char version was
revised for beginner clarity (tare the scale, label with the date)
and code-side note/gram validation, then retested at 766 chars.

## Status

Build-only: the coordinator bundles transcripts and submits. This
worker did not bundle, submit, pay, claim, comment, bet, or post.
