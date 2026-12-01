# New page for "glove size chart"

Generated 2026-12-01 by seo/opportunities.py. Every number here came from seo/keywords-au.json, seo/competitor-gaps.json or seo/gsc-snapshot.json. Nothing in it is a guess.

## The job

- **Action**: new
- **Target term**: glove size chart
- **Page**: `/`
- **Why**: nothing on the site covers this
- **Cluster score**: 147.0, from 150 monthly searches across 1 terms

## What Google already shows this page for, and it does not answer

These came out of Search Console, not out of a keyword tool. Every one is a real search where this page was offered and was not good enough. Answer them in the page, in plain words, and do not pad.

| the actual search | position | impressions |
| --- | --- | --- |
| gp products | 5 | 1 |
| gp medical supplies | 7 | 1 |
| cheap medical consumables | 11 | 1 |
| hospital pharmacy supplies australia | 12 | 1 |
| gp supplies | 20 | 14 |
| goodpractice | 31 | 1 |
| good practice | 46 | 3 |
| hospital supplies australia | 53 | 3 |
| precision medical supply | 62 | 1 |
| precision medical supplies | 70 | 1 |
| gp surgical | 80 | 2 |
| australian medical supplies online | 87 | 3 |
| medical supplies online australia | 88 | 5 |
| buy medical supplies online | 90 | 2 |
| bulk medical supplies australia | 93 | 2 |

## The market terms this cluster covers

| term | volume | difficulty | our position |
| --- | --- | --- | --- |
| glove size chart | 150 | 2 | not ranking |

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
python checks/compliance.py --only /          # the TGA language gate
node checks/seocheck.mjs && node checks/depth.mjs && node checks/linkcheck.mjs
```

A compliance finding blocks publication. It is not advisory.
