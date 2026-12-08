# Expand /learn/alcohol-swabs-and-wipes

Generated 2026-12-08 by seo/opportunities.py. Every number here came from seo/keywords-au.json, seo/competitor-gaps.json or seo/gsc-snapshot.json. Nothing in it is a guess.

## The job

- **Action**: expand
- **Target term**: alcohol wipes
- **Page**: `/learn/alcohol-swabs-and-wipes`
- **Why**: /learn/alcohol-swabs-and-wipes is already about this, and Google shows it for 7 other queries already
- **Cluster score**: 4620.0, from 6900 monthly searches across 3 terms

## What Google already shows this page for, and it does not answer

These came out of Search Console, not out of a keyword tool. Every one is a real search where this page was offered and was not good enough. Answer them in the page, in plain words, and do not pad.

| the actual search | position | impressions |
| --- | --- | --- |
| do alcohol swabs expire | 9 | 1 |
| alcohol swab meaning | 11 | 1 |
| alcohol swabs | 12 | 3 |
| alcohol prep wipe | 12 | 1 |
| are alcohol prep pads the same as antiseptic wipes | 16 | 1 |
| alcohol swab | 16 | 2 |
| are antiseptic wipes the same as alcohol wipes | 81 | 1 |

## The market terms this cluster covers

| term | volume | difficulty | our position |
| --- | --- | --- | --- |
| alcohol wipes | 5300 | 0 | not ranking |
| alcohol swabs | 1300 | 0 | 12 |
| alcohol swab | 300 | 0 | 16 |

## What the page must carry

- **A photograph**, eager loaded, served through the Vercel optimiser. Add the key to `PHOTO` in `gen/guides.py` for a new guide.
- **One featured product or tool**, not a grid. Already set: `product:alcohol-swabs`.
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
python checks/compliance.py --only /learn/alcohol-swabs-and-wipes          # the TGA language gate
node checks/seocheck.mjs && node checks/depth.mjs && node checks/linkcheck.mjs
```

A compliance finding blocks publication. It is not advisory.
