# Expand /directory/sharps-disposal-sydney/campbelltown

Generated 2026-12-18 by seo/opportunities.py. Every number here came from seo/keywords-au.json, seo/competitor-gaps.json or seo/gsc-snapshot.json. Nothing in it is a guess.

## The job

- **Action**: expand
- **Target term**: sharps bin
- **Page**: `/directory/sharps-disposal-sydney/campbelltown`
- **Why**: /directory/sharps-disposal-sydney/campbelltown is already about this, and Google shows it for 3 other queries already
- **Cluster score**: 727.8, from 850 monthly searches across 2 terms

## What Google already shows this page for, and it does not answer

These came out of Search Console, not out of a keyword tool. Every one is a real search where this page was offered and was not good enough. Answer them in the page, in plain words, and do not pad.

| the actual search | position | impressions |
| --- | --- | --- |
| sharps container disposal near me | 5 | 1 |
| sharps disposal program near me | 7 | 1 |
| sharps disposal pharmacy near me | 8 | 1 |
| how much does it typically cost for a commercial sharps waste collection service for a dental practice in sydney | 9 | 1 |
| needle exchange campbelltown | 11 | 10 |
| sharps disposal near me | 11 | 3 |
| where can individuals locate public sharps disposal facilities or community collection programs in major australian cities | 12 | 1 |
| sharps disposal services nsw | 80 | 2 |

## The market terms this cluster covers

| term | volume | difficulty | our position |
| --- | --- | --- | --- |
| sharps bin | 700 | 0 | not ranking |
| sharps disposal bin | 150 | 3 | not ranking |

## The constraint on this subject

Describe how to find a drop-off point and who to ask. Never publish specific addresses, opening hours or council contact details. They go stale and a stale address sends somebody with used needles to a locked door.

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
python checks/compliance.py --only /directory/sharps-disposal-sydney/campbelltown          # the TGA language gate
node checks/seocheck.mjs && node checks/depth.mjs && node checks/linkcheck.mjs
```

A compliance finding blocks publication. It is not advisory.
