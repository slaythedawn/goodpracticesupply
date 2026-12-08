# Expand /shop/syringes-needles

Generated 2026-12-08 by seo/opportunities.py. Every number here came from seo/keywords-au.json, seo/competitor-gaps.json or seo/gsc-snapshot.json. Nothing in it is a guess.

## The job

- **Action**: expand
- **Target term**: insulin needles
- **Page**: `/shop/syringes-needles`
- **Why**: /shop/syringes-needles is already about this, and Google shows it for 6 other queries already
- **Cluster score**: 15474.0, from 21600 monthly searches across 10 terms
- **Held by**: medshop.com.au

## What Google already shows this page for, and it does not answer

These came out of Search Console, not out of a keyword tool. Every one is a real search where this page was offered and was not good enough. Answer them in the page, in plain words, and do not pad.

| the actual search | position | impressions |
| --- | --- | --- |
| wide bore syringe | 7 | 1 |
| reconstitution needle | 27 | 1 |
| needles for reconstitution | 28 | 1 |
| drawing needle | 47 | 1 |
| injectable needle | 56 | 4 |
| syringe needle sizes | 89 | 1 |

## The market terms this cluster covers

| term | volume | difficulty | our position |
| --- | --- | --- | --- |
| insulin needles | 9800 | 0 | not ranking |
| syringe | 7800 | 0 | not ranking |
| syringe needle | 1000 | 0 | not ranking |
| needle syringe | 300 | 0 | not ranking |
| 1ml syringe | 1300 | 0 | not ranking |
| 3ml syringe | 450 | 0 | not ranking |
| 10ml syringe | 350 | 0 | not ranking |
| 5ml syringe | 250 | 0 | not ranking |
| 2ml syringe | 200 | 0 | not ranking |
| 20ml syringe | 150 | 0 | not ranking |

## The constraint on this subject

The syringe and the needle, not the medicine. U-100 graduation is a fact about the barrel. Never a dose and never a site for a named product.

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
python checks/compliance.py --only /shop/syringes-needles          # the TGA language gate
node checks/seocheck.mjs && node checks/depth.mjs && node checks/linkcheck.mjs
```

A compliance finding blocks publication. It is not advisory.
