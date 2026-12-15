# Expand /learn/wound-dressing-types

Generated 2026-12-15 by seo/opportunities.py. Every number here came from seo/keywords-au.json, seo/competitor-gaps.json or seo/gsc-snapshot.json. Nothing in it is a guess.

## The job

- **Action**: expand
- **Target term**: wound dressing types
- **Page**: `/learn/wound-dressing-types`
- **Why**: Google shows /learn/wound-dressing-types for this at 93, so the page is on the subject and not answering it
- **Cluster score**: 216.9, from 300 monthly searches across 2 terms

## What Google already shows this page for, and it does not answer

These came out of Search Console, not out of a keyword tool. Every one is a real search where this page was offered and was not good enough. Answer them in the page, in plain words, and do not pad.

| the actual search | position | impressions |
| --- | --- | --- |
| medical dressing names | 25 | 1 |
| wound dressing items | 37 | 1 |
| hydrocolloid dressing examples | 55 | 1 |
| dressing types | 72 | 2 |
| best dressing for open wound | 76 | 1 |
| wound dressing selection chart | 83 | 1 |
| wound dressing guide | 90 | 1 |
| wound dressing types | 93 | 2 |
| wound care dressing types | 100 | 1 |

## The market terms this cluster covers

| term | volume | difficulty | our position |
| --- | --- | --- | --- |
| wound dressing types | 200 | 5 | 93 |
| types of dressings | 100 | 2 | not ranking |

## What the page must carry

- **A photograph**, eager loaded, served through the Vercel optimiser. Add the key to `PHOTO` in `gen/guides.py` for a new guide.
- **One featured product or tool**, not a grid. Already set: `product:non-adherent-dressings`.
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
python checks/compliance.py --only /learn/wound-dressing-types          # the TGA language gate
node checks/seocheck.mjs && node checks/depth.mjs && node checks/linkcheck.mjs
```

A compliance finding blocks publication. It is not advisory.
