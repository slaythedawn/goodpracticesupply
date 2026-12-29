# The evergreen publishing plan

This is the standing brief for the scheduled publishing session. It runs twice a
week, unattended, and each run does one thing well: it publishes one guide, or it
improves pages that already exist. It never does both, and a run that finds
nothing worth doing says so and commits nothing.

The owner has approved unattended publishing on these terms. The terms are the
rules below. A run that cannot keep to them stops and reports.

## Why this exists

Build useful equipment-focused buying guides and improve existing search
destinations. Keep the search evidence and analytics in the private review.

## Rules that do not bend

1. Consumables only. Never imply the business supplies a peptide, a hormone or
   any prescription medicine.
2. Never target a medicine by name. No page, title, heading, description or
   search synonym is written to rank for a drug, a peptide or a brand of
   medicine. Search Console already shows the site for a medicine name it never
   mentions. That is a watch item, never an opportunity. If a query in the data
   names a medicine, leave it alone.
3. Describe the product, never the treatment. What it is made of, how it holds,
   what it absorbs, what sizes it comes in. Which one a wound, a joint or a
   patient needs is said to be a clinician's decision, every time.
4. No dose, no site for a named drug, no frequency, no therapeutic outcome
   claim. No ARTG or TGA claim about goods without a real per-product value.
5. Nothing untrue about the business. Ordering is not open.
6. Australian spelling, no em dashes, no emoji. "Always Stocked" and "Gauge
   Finder" capitalised.
7. Read `.claude/skills/gps-guide/SKILL.md`, `.claude/skills/gps-compliance/SKILL.md`
   and `.claude/skills/gps-preflight/SKILL.md` before writing. They win over this
   file on anything they cover.
8. Push only to `claude/live-link-publishing-7zujix`. No pull request. No email,
   no outreach, no spend: do not generate images or call any paid generation
   tool. Reuse a photograph already in `I` in `gen/catalogue.py`.
9. The repository is public. Nothing about suppliers, prices paid, margins or
   legal drafts goes into it.

## Which kind of run this is

Look at the log at the bottom of this file.

- If the last three entries are all `publish`, this run is an `optimise` run.
- Otherwise it is a `publish` run.

## A publish run

1. Refresh the data first, as steps 1 and 3 of `seo/routine-prompt.md` describe:
   Ahrefs figures through `seo/refresh.py --apply`, the Search Console snapshot
   through `seo/performance.py --from-file`. If a connector is missing, carry on
   with the committed data and say so in the report.
2. Take the first backlog item not marked done. Check it against Search Console:
   if an existing page already earns impressions for the term, expand that page
   instead of writing a new one.
3. Write it in `gen/guidecontent.py`. Give it a card in `SECTIONS` in
   `gen/learnindex.py`, a photograph in `PHOTO` in `gen/guides.py`, a featured
   product in `FEATURED` in `gen/feature.py`, and a line in `GUIDE_SYNONYMS` in
   `gen/searchindex.py`. The build fails if the first three are missing.
4. Link to it from one page that already ranks or already has a reason to
   mention it: a category intro in `gen/catalogue.py`, or a related guide. Link
   out from it to the product pages it describes.
5. The page title plus " | Good Practice Supply" has to fit in 75 characters.
6. Rebuild in the order in `gen/README.md`, run every check, confirm a second
   rebuild changes nothing. Then have the built page reviewed as
   `seo/copy-review.md` describes, by a separate reviewer that did not write
   it. If the review reports a finding, fix the copy, rebuild and have it
   reviewed again. Commit and push only when every question passes. A page is
   not done until the review has passed, and a run that cannot start a separate
   reviewer publishes nothing and says so.
7. Mark the item done below, add a log line, and commit that with the page.

## An optimise run

1. Refresh the data as above.
2. For each guide published by this plan, inspect its URL in Search Console.
   Record whether it is indexed. A page Google has not fetched cannot be fixed by
   writing, so do not rewrite it: list it in the report as waiting on indexing.
3. From the Search Console rows, find pages with impressions at an average
   position between 5 and 20. For each, read the queries it is shown for. If the
   page does not answer one plainly, add the answer: a paragraph, a table row or
   a real FAQ entry. If the title or description does not contain the words
   people use, change it. Three pages at most in one run.
4. Find queries with impressions that no page answers. Add each to the backlog
   below with its volume, unless rule 2 excludes it.
5. Rebuild, check, have every changed page reviewed as `seo/copy-review.md`
   describes, then commit, push and add a log line.

## The report

End every run with a short message to the owner: what was published or changed,
with the live URL, what the checks returned, anything waiting on him (the
indexing requests below are the usual one), and anything that looked wrong.
Plain language, under 150 words.

Search Console access through the connector is read only. It cannot submit a
sitemap or request indexing. When a new page is published, the report asks the
owner to paste its URL into the inspection bar in Search Console and press
Request indexing.

## Backlog

Topic and completion status only. Query data, volume, competition, range
research and supporting analytics are kept in the private research review.

| Done | Topic | Slug |
| --- | --- | --- |
| done | Wound dressing types | `wound-dressing-types` |
| done | Alcohol swabs and wipes | `alcohol-swabs-and-wipes` |
| done | Medical tape types | `medical-tape-types` |
| done | Bandage types | `bandage-types` |
| done | Sharps disposal near you, state by state. Expand the existing guide, do not write a second one | `sharps-disposal-australia` |
| done | How to look a product up on the ARTG. Expand the existing guide with the steps for the public search | `artg-explained` |
| done | Surgical mask levels 1, 2 and 3 under the Australian standard | `surgical-mask-levels` |
| done | Gauze swabs: sterile and non-sterile, woven and non-woven, ply and size | `gauze-swabs-explained` |
|  | Luer lock and luer slip: the difference | `luer-lock-and-luer-slip` |
|  | Nitrile, latex and vinyl gloves compared | `glove-types` |
|  | What a hydrocolloid dressing is. Only if `wound-dressing-types` is indexed and is not already earning this term | `hydrocolloid-dressings` |
|  | What kinesiology tape is. Same condition against `medical-tape-types`. The tape, never what it is claimed to do | `kinesiology-tape-explained` |
|  | What goes in a workplace first aid kit, from the model code of practice | `first-aid-kit-contents` |
|  | Cotton wool: balls, rolls and what each is for | `cotton-wool-explained` |
|  | Tongue depressors: sizes, sterile and non-sterile | `tongue-depressors-explained` |

## Log

One line per run: date, kind, public outcome. Detailed figures and queries are
not included in the public log.

- 2026-12-01 publish: alcohol-swabs-and-wipes, bandage-types, medical-tape-types, wound-dressing-types. Prior details retained in the private review history.
- 2026-12-01 optimise. Prior details retained in the private review history.
- 2026-12-04 publish: sharps-disposal-australia. Prior details retained in the private review history.
- 2026-12-07 working session. Prior details retained in the private review history.
- 2026-12-07 working session. Prior details retained in the private review history.

## The directory

`/directory` is built by `gen/directory.py` from the files in `gen/data/`. Thirteen
lists as of 7 December 2026: sharps disposal by council for Greater Sydney,
Greater Melbourne, Brisbane with South East Queensland, Greater Perth and
Greater Adelaide (the last two added on 7 December in a working session, at
the owner's request, after the Sydney list drew 139 impressions in five days);
needle and syringe programs, nationally and by state;
support
organisations; flying with needles; private wound care services; clinical
waste collectors; where to donate unused supplies; schemes that help pay for
consumables; and the official rules for premises that use sharps, state by
state. The rules are at the top of `gen/directory.py` and they are not
negotiable: every fact from the listed organisation's own page, nothing rated,
changing lists counted and linked but never copied, a gap published as a gap.

Things on these lists that go out of date on a known day, so check them first:

- The schemes page quotes dollar amounts. The CAPS rate changes each 1 July.
  The epidermolysis bullosa dressing contribution changes each 1 January, so
  the figure on the page is wrong from 1 January 2027 until it is re-read.
- Share the Dignity on the donation page is marked as between drives. Its
  boxes reopen in March 2027.
- The needle and syringe programs list (`gen/data/needle-syringe-programs.json`,
  one national page and a page for each state and territory, added 7 December
  2026 at the owner's request) has three rules of its own, written at the top
  of that section of `gen/directory.py`: titles and headings name services and
  never a drug, nothing about how to inject, and the business supplies no
  medicine. Pages we could not read on 7 December and should be read first at
  any recheck: the NSW Health outlet finder, the Uniting injecting centre page,
  the Cairns service page, Your Community Health in Victoria. A service that
  asks to be removed is removed the same day.
- Eighteen of the 31 Perth councils are gaps, and three Perth entries record a
  council contradicting itself or the state (Armadale, Bayswater, Stirling).
  The Recycle Right A to Z page, where seven Perth councils send residents,
  could not be read on 7 December. Reading it is the first job of any recheck.
- The Adelaide list prints container prices for three councils. They date.
- Six of the twelve Queensland councils and two Melbourne councils are gaps.
  A gap is re-read like any other entry and filled only from the council's
  own page.
- The rules page says the official pages disagree on the sharps container
  standard. Do not resolve that from memory. It changes only when an official
  page read in the run says which standard is current.
- The guide at `/learn/sharps-disposal-australia` quotes counts from the five
  council lists as checked on 2 and 7 December 2026 (councils read, pages found,
  pharmacies named, free services, the household bin). When a council list is
  rechecked and a count moves, change the guide in the same run.

An optimise run may spend its three-page allowance on the directory instead:

- Re-check up to ten entries on one list against their source pages, oldest
  first, using the Apify web fetch connector (the owner has approved it for
  this; at most twelve requests a run). Change a value only to what the page
  now says, and move that list's `checked` date only when every entry on it
  has been re-read.
- Airline quotes on the flying page are verbatim. Replace one only with text
  copied from the page, never a paraphrase.
- Apply any correction or removal a listed organisation has asked for by
  email. The daily reply check flags these.
- Do not add a new region or a new list in a scheduled run. Those need a
  person to look at the data first.
- 2026-12-08 working session. Prior details retained in the private review history.
- 2026-12-08 publish: alcohol-swabs-and-wipes, artg-explained, wound-dressing-types. Prior details retained in the private review history.
- 2026-12-15 working session. Prior details retained in the private review history.
- 2026-12-15 working session: surgical-mask-levels. Prior details retained in the private review history.
- 2026-12-15 working session. Prior details retained in the private review history.
- 2026-12-18 optimise: alcohol-swabs-and-wipes, artg-explained, bandage-types, medical-tape-types, sharps-disposal-australia, surgical-mask-levels, wound-dressing-types. Prior details retained in the private review history.

## 20 December 2026

Working session and search review. Public guide updated: gauze swabs.
Prior research details are retained privately.

## 25 December 2026, publish attempted by the schedule, nothing published

The scheduled publish did not pass the copy review. No content was published.
Subsequent research and analytics notes remain private.

## 27 December 2026, existing-page and shared copy corrections

Updated existing equipment guides, buyer paths, proposed pack information and
the syringe scale illustration rather than adding another indexed destination.
Preserved URLs, catalogue options, the legal policy text, and the closed
ordering state. The sources for the scale illustration and ARTG label
explanation are BD's equipment catalogue (page 17) and the TGA's AUST numbers
on medicine labels guidance (8 October 2026), linked on the relevant pages.
Proposed pack details are from the existing catalogue; directory sources and
check dates are retained, with clinical outcome quotations omitted.

Independent marketing copy review: pass, 279 public pages (180 directory, 61
shop, 38 other). The pre-existing legal policy body is unmodified and was
not edited as marketing copy. No raw search queries or analytics included.

Preflight: reproducible full build, configuration and source link checks pass;
279 pages and no broken links or orphans. Metadata check passed on all 279
pages, with unique titles and descriptions. Every page is within three
clicks. The four-width browser sweep passed 308 combinations; the expanded
mobile/desktop check passed 558 combinations. Offline tests and the scale
calculator example-to-product-interest journey passed. No indexing was requested.

## 29 December 2026, publish attempted by the schedule, nothing published

The scheduled publish did not pass the copy review. No content was published
and no page was changed. Research and review notes remain private.
