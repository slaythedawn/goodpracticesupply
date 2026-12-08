# Expand /shop/diluents-swabs/bacteriostatic-water

Generated 2026-12-08 by seo/opportunities.py. Every number here came from seo/keywords-au.json, seo/competitor-gaps.json or seo/gsc-snapshot.json. Nothing in it is a guess.

## The job

- **Action**: expand
- **Target term**: bacteriostatic water
- **Page**: `/shop/diluents-swabs/bacteriostatic-water`
- **Why**: /shop/diluents-swabs/bacteriostatic-water is already about this, and Google shows it for 10 other queries already
- **Cluster score**: 7205.1, from 11050 monthly searches across 6 terms
- **Held by**: livingstone.com.au

## What Google already shows this page for, and it does not answer

These came out of Search Console, not out of a keyword tool. Every one is a real search where this page was offered and was not good enough. Answer them in the page, in plain words, and do not pad.

| the actual search | position | impressions |
| --- | --- | --- |
| bacteriostatic sodium chloride | 38 | 1 |
| 30ml bacteriostatic water for injection | 49 | 1 |
| bacteriostatic saline | 50 | 2 |
| bacteriostatic water 30ml | 60 | 1 |
| bacteriostatic water for injection | 61 | 5 |
| bac water perth | 62 | 1 |
| bacteriostatic | 72 | 1 |
| bacteriostatic water purchase | 78 | 1 |
| bacterialistic water | 82 | 1 |
| backwater for injections | 84 | 1 |

## The market terms this cluster covers

| term | volume | difficulty | our position |
| --- | --- | --- | --- |
| bacteriostatic water | 9500 | 19 | not ranking |
| bacteriostatic water for injection | 300 | 3 | 61 |
| bacteriostatic water australia | 500 | 0 | not ranking |
| what is bacteriostatic water | 350 | 6 | not ranking |
| buy bacteriostatic water | 250 | 0 | not ranking |
| bacteriostatic water 10ml | 150 | 0 | not ranking |

## The constraint on this subject

Sterile diluent, sold as a consumable. Never describe what it is mixed with, never name a peptide, hormone or medicine, and never imply we supply one.

## What the page must carry

- **A photograph**, eager loaded, served through the Vercel optimiser. Add the key to `PHOTO` in `gen/guides.py` for a new guide.
- **One featured product or tool**, not a grid. Add an entry to `FEATURED` in `gen/feature.py` or the build fails.
- **An email sign-up**, from `gen/capture.py`, with the interest tag set so the contact can be segmented later.
- **Inbound links from at least two pages that already rank.** Run `python seo/internal_links.py` after writing and apply what it suggests.
- **Australian spelling, no em dashes, no emoji.**

## The house rules that apply to every page

- Consumables only. Never imply this business supplies a peptide, a hormone or any prescription medicine.
- Technique described through the equipment: gauge, length, angle. Never a dose, never a site for a named drug, never a frequency.
- The directions that came with the medicine and the prescriber come first, and are said to come first.
- No therapeutic outcome claims.

## Before it goes live

```
python gen/build.py && python gen/guides.py    # or the full build order
python checks/compliance.py --only /shop/diluents-swabs/bacteriostatic-water          # the TGA language gate
node checks/seocheck.mjs && node checks/depth.mjs && node checks/linkcheck.mjs
```

A compliance finding blocks publication. It is not advisory.
