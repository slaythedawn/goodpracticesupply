# Expand /learn/bandage-types

Generated 2026-12-15 by seo/opportunities.py. Every number here came from seo/keywords-au.json, seo/competitor-gaps.json or seo/gsc-snapshot.json. Nothing in it is a guess.

## The job

- **Action**: expand
- **Target term**: crepe bandage
- **Page**: `/learn/bandage-types`
- **Why**: /learn/bandage-types is already about this, and Google shows it for 17 other queries already
- **Cluster score**: 2969.1, from 4950 monthly searches across 6 terms

## What Google already shows this page for, and it does not answer

These came out of Search Console, not out of a keyword tool. Every one is a real search where this page was offered and was not good enough. Answer them in the page, in plain words, and do not pad.

| the actual search | position | impressions |
| --- | --- | --- |
| is conforming bandage the same as gauze | 5 | 1 |
| bandage wrap name | 8 | 1 |
| conforming bandage vs gauze | 10 | 1 |
| roller bandage vs crepe bandage | 11 | 1 |
| conforming bandage vs compression bandage | 16 | 1 |
| is a conforming bandage the same as a crepe bandage | 39 | 1 |
| bandage types | 50 | 2 |
| types of cravat | 51 | 1 |
| bandage and bandaging | 57 | 1 |
| kinds of bandages | 59 | 1 |
| types of bandaids | 68 | 2 |
| different types of bandages | 72 | 2 |
| type of bandages | 73 | 1 |
| types of bandages | 74 | 2 |
| what is a conforming bandage | 90 | 1 |
| conforming bandages | 94 | 1 |

## The market terms this cluster covers

| term | volume | difficulty | our position |
| --- | --- | --- | --- |
| crepe bandage | 2200 | 0 | not ranking |
| gauze bandage | 800 | 0 | not ranking |
| cohesive bandage | 800 | 0 | not ranking |
| conforming bandage | 500 | 0 | not ranking |
| triangular bandage | 500 | 0 | not ranking |
| types of bandages | 150 | 1 | 74 |

## What the page must carry

- **A photograph**, eager loaded, served through the Vercel optimiser. Add the key to `PHOTO` in `gen/guides.py` for a new guide.
- **One featured product or tool**, not a grid. Already set: `product:crepe-bandages`.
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
python checks/compliance.py --only /learn/bandage-types          # the TGA language gate
node checks/seocheck.mjs && node checks/depth.mjs && node checks/linkcheck.mjs
```

A compliance finding blocks publication. It is not advisory.
