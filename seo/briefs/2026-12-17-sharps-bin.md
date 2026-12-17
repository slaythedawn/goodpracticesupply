# Expand /learn/sharps-disposal-australia

Generated 2026-12-17 by seo/opportunities.py. Every number here came from seo/keywords-au.json, seo/competitor-gaps.json or seo/gsc-snapshot.json. Nothing in it is a guess.

## The job

- **Action**: expand
- **Target term**: sharps bin
- **Page**: `/learn/sharps-disposal-australia`
- **Why**: /learn/sharps-disposal-australia is already about this, and Google shows it for 3 other queries already
- **Cluster score**: 2353.8, from 1360 monthly searches across 7 terms

## What Google already shows this page for, and it does not answer

These came out of Search Console, not out of a keyword tool. Every one is a real search where this page was offered and was not good enough. Answer them in the page, in plain words, and do not pad.

| the actual search | position | impressions |
| --- | --- | --- |
| sharps bin service cost | 40 | 1 |
| where can i find information about initial medical's sharps bins | 66 | 1 |
| council sharps disposal housing | 70 | 11 |
| sharps sweeping | 76 | 1 |

## The market terms this cluster covers

| term | volume | difficulty | our position |
| --- | --- | --- | --- |
| sharps bin | 700 | 0 | not ranking |
| sharps box disposal | 40 | 1 | not ranking |
| sharps bin disposal | 200 | 1 | not ranking |
| sharps bin collection | 70 | 3 | not ranking |
| sharps disposal bin | 150 | 3 | not ranking |
| sharps container disposal near me | 50 | 2 | not ranking |
| sharps disposal container | 150 | 0 | not ranking |

## The constraint on this subject

Describe how to find a drop-off point and who to ask. Never publish specific addresses, opening hours or council contact details. They go stale and a stale address sends somebody with used needles to a locked door.

## What the page must carry

- **A photograph**, eager loaded, served through the Vercel optimiser. Add the key to `PHOTO` in `gen/guides.py` for a new guide.
- **One featured product or tool**, not a grid. Already set: `product:sharps-container-bench`.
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
python checks/compliance.py --only /learn/sharps-disposal-australia          # the TGA language gate
node checks/seocheck.mjs && node checks/depth.mjs && node checks/linkcheck.mjs
```

A compliance finding blocks publication. It is not advisory.
