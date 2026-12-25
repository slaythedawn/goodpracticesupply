# The evergreen publishing plan

This is the standing brief for the scheduled publishing session. It runs twice a
week, unattended, and each run does one thing well: it publishes one guide, or it
improves pages that already exist. It never does both, and a run that finds
nothing worth doing says so and commits nothing.

The owner has approved unattended publishing on these terms. The terms are the
rules below. A run that cannot keep to them stops and reports.

## Why this exists

In the three months to the end of November 2026 the site earned 9 clicks from
search. Eleven guides, all about injecting, no backlinks. The searches with real
volume and almost no competition are plainer: what a product is, what the types
are, how two similar things differ. Every topic in the backlog has an Australian
difficulty score of 5 or less unless noted.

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

Volumes are Australian monthly searches from Ahrefs, pulled 1 December 2026.

| Done | Topic | Slug | Terms and volume |
| --- | --- | --- | --- |
| done | Wound dressing types | `wound-dressing-types` | wound dressing types 200, hydrocolloid dressing 3,000, island dressing 800, foam dressing 700, non adherent dressing 700 |
| done | Alcohol swabs and wipes | `alcohol-swabs-and-wipes` | alcohol wipes 5,300, alcohol swabs 1,300 |
| done | Medical tape types | `medical-tape-types` | kinesiology tape 3,400, micropore tape 2,700, zinc oxide tape 450 |
| done | Bandage types | `bandage-types` | crepe bandage 2,200, cohesive bandage 800, gauze bandage 800, conforming bandage 500, triangular bandage 500 |
| done | Sharps disposal near you, state by state. Expand the existing guide, do not write a second one | `sharps-disposal-australia` | sharps disposal near me 450 (potential 1,400), sharps container disposal 450, sharps bin disposal 200 |
| done | How to look a product up on the ARTG. Expand the existing guide with the steps for the public search | `artg-explained` | artg search 300 (potential 1,800, difficulty 25) |
| done | Surgical mask levels 1, 2 and 3 under the Australian standard | `surgical-mask-levels` | surgical mask 900 |
| done | Gauze swabs: sterile and non-sterile, woven and non-woven, ply and size | `gauze-swabs-explained` | gauze swabs 800, sterile gauze 450 |
| | Luer lock and luer slip: the difference | `luer-lock-and-luer-slip` | luer lock 300 |
| | Nitrile, latex and vinyl gloves compared | `glove-types` | nitrile disposable gloves 250, plus the glove terms in `seo/keywords-au.json` |
| | What a hydrocolloid dressing is. Only if `wound-dressing-types` is indexed and is not already earning this term | `hydrocolloid-dressings` | hydrocolloid dressing 3,000 |
| | What kinesiology tape is. Same condition against `medical-tape-types`. The tape, never what it is claimed to do | `kinesiology-tape-explained` | kinesiology tape 3,400 |
| | What goes in a workplace first aid kit, from the model code of practice | `first-aid-kit-contents` | first aid kit checklist 200 |
| | Cotton wool: balls, rolls and what each is for | `cotton-wool-explained` | cotton balls 1,800 |
| | Tongue depressors: sizes, sterile and non-sterile | `tongue-depressors-explained` | tongue depressor 600 |

Order follows the range being sourced. On 8 December 2026 the glove comparison
moved below gauze swabs and luer fittings, because gloves were dropped from the
first order on margin and the other two are lines with samples on the way.

When the backlog is empty, an optimise run adds to it from step 4. Do not invent
topics the data does not support.

## Log

One line per run: date, kind, what happened.

- 2026-12-01 publish: wound-dressing-types, alcohol-swabs-and-wipes, medical-tape-types, bandage-types. Written in a working session, not by the schedule.
- 2026-12-01 optimise: home page title now says what the business is, /for/trt-injections title, description and one FAQ answer the "TRT supplies" and "TRT kit" searches it is shown for, /for/wound-care-at-home links to the two new guides. Also a working session.
- 2026-12-04 publish: sharps-disposal-australia expanded, not a new page. Retitled "Sharps disposal near you, state by state" and rewritten against the council and state pages read for the directory on 2 December: where to look first, the four routes with counts, the container, the household bin, businesses. It no longer says a sealed container is banned from the household bin in every state, which Queensland Health's own page contradicts. The same claim was corrected on /shop/clinic-disposal and the sharps container product page. Ahrefs was not called: the keyword file was three days old and refresh.py --age passed it. Search Console was refreshed to 1 December.
- 2026-12-07 working session, not the schedule, so it does not count towards the run type: needle gauge chart corrected against ISO 6009 (five hub colours were wrong) and extended for the colour and millimetre searches. Learn index cards written as plain HTML and product pages given four inbound links each, after Search Console showed 45 pages discovered and never fetched. Perth and Adelaide council lists added. Sharps guide updated for five lists.
- 2026-12-07, later the same day, also a working session: every directory page laid out again as a list to look things up in, with search, filters, action buttons and a search across all lists on the hub. A page for each of the 126 councils. Links out open in a new tab and each list ends with related guides and lists. The email sign-up was found to do nothing on any page since it was written and was fixed. Vercel Web Analytics switched on, a short privacy notice published at /privacy, and the Gauge Finder panel reworded to say visits are counted.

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
- 2026-12-08 working session, not the schedule: the lawyer's privacy policy published at /privacy in place of the short notice, and the privacy promises taken off the Gauge Finder and the lines that repeated them. A suburb and postcode lookup added to the sharps lists, from Bureau of Statistics data. The email sign-up was found to save contacts outside this business's own list and was fixed.
- 2026-12-08 publish: artg-explained expanded, not a new page. Retitled "ARTG search: look a product up and read the entry", with three new sections (how to search, how to read an entry, what an entry does and does not tell you) and two new questions. The entry fields were taken from a TGA entry page read that morning. The TGA site refused this session's own requests during the run, so the search page itself was not re-read and the steps say only what the entry page and its address show. Linked from wound-dressing-types, and the existing link in alcohol-swabs-and-wipes reworded. Ahrefs was not called: the keyword file was seven days old and refresh.py --age passed it, and the owner has asked for Ahrefs credits to be spared. Search Console refreshed to 5 December: 296 rows, 3 clicks, 541 impressions. Watch item, untouched: /clinic-portal is shown near the top for searches naming a medicine it never mentions.
- 2026-12-15 working session, not the schedule: the paid language gate (TypeSafe) was retired at the owner's request after it had blocked every scheduled run since 8 December for want of credits. The daily workflow no longer calls it and no longer writes pages. New and changed copy is reviewed in the session by a separate reviewer against `seo/copy-review.md`.
- 2026-12-15 publish, working session: surgical-mask-levels published, the first page through the copy review in `seo/copy-review.md`. Sources were Queensland Health's Appendix 5 on protective equipment (October 2020, marked under review) and the TGA's guidance on face mask and respirator standards. It took five reviews by separate reviewers, each reading three built pages (the guide, the mask product page and the Gloves & PPE category page). The first four failed and the fifth passed all eleven questions after one table row was removed. What the failures taught: say only what the source passage says, attribute each use to the body that gave it, do not define a test the source only names, and do not state a specification for a product that is still being sourced. The mask is now named by its construction, not its level. The same pass cut the unsourced glove copy on the category page, took the alcohol hand rub page offline with a temporary redirect until its status as a medicine or otherwise is settled, and removed medicine brand names from two site search synonyms.
- 2026-12-15 working session: the catalogue photographs were reshot as one pale flat lay set and each product now shows only pictures of itself. See `brand/PHOTOGRAPHY.md`.
- 2026-12-18 optimise, by the schedule: no page was changed. Search Console refreshed to 15 December: 1,018 query rows across 89 pages, 2,068 impressions. Every guide published by this plan was inspected, with the gauge chart. Google's copy of each one dates from 1 December or earlier: needle-gauge-chart, alcohol-swabs-and-wipes, bandage-types and wound-dressing-types were last fetched on 1 December, sharps-disposal-australia on 13 November and artg-explained on 22 September. So the rewrites of 4, 7, 8 and 14 December have not been read, and the positions in the snapshot belong to the older copy. medical-tape-types is still discovered and never fetched, and surgical-mask-levels is unknown to Google, which last downloaded the sitemap on 13 December, two days before that page went live. A page Google has not fetched cannot be fixed by writing, so nothing was rewritten, and the six are at the front of `seo/indexing-queue.md`. The directory pages within reach already carry the words people search with in their titles, and changing their entries needs the source pages read, which this run may not do. /for/trt-injections sits at 11 to 13 for the kit searches and was left alone: its kit list is waiting on the owner's decision about the first range. No query with impressions lacked a page, apart from searches that name a medicine, which stay untouched; /clinic-portal is still shown near the top for one. Ahrefs was not called. The keyword file is 17 days old, past the 14 day mark, but nothing in this run turned on a volume and the owner has asked for credits to be spared, so it is due at the next publish run. No copy review was run because no page changed. The Search Console connector refused a sitemap resubmission: it is read only.

## 20 December 2026

Independent copy review passed for 228 changed pages, covering 156 directory pages, 61 catalogue pages and 11 other pages including guides and checklists. Each page was checked against all 11 questions after corrections. The underlying range is proposed, as recorded in gen/catalogue.py and gen/catalogue_extra.py. Local contacts, restrictions, publication dates and original sources are recorded in gen/data/sharps-*.json. References for the chart and guides appear beside the content, including ISO 6009:2016 for colour coding and the linked Birmingham gauge table for dimensions. The standing signup commitment is recorded in gen/capture.py. Existing legal and commercial terms remain for the owner’s lawyer. The copy check is separate from that review.

After deployment, record the release and last crawl dates. Compare 28 days of Australian Search Console clicks at similar positions, source and phone actions per directory view, guide to product clicks and confirmed product alerts per product view. Include raw totals. Keep unmatched councils separate from confirmed exclusions and do not treat a lookup as a completed disposal.

## 20 December 2026, gauze guide and search review

Published in a working session. Independent review passed all eleven checks for
four rendered pages, including the guide, Learn index, wound care category and
sterile gauze product. The examples use Multigate 11-666 and 47-601P and EDANA's
definition of non-wovens, linked on the guide. Proposed dimensions, ply, packaging
and counts come from gen/catalogue.py. Area is side length squared. The worked
examples multiply the two counts on the label. Search demand uses the saved
Australian keyword file from 1 December and Google query data through 15 December.
Neither exact gauze query appeared in those rows. The entries remain subject
to the same review and crawl checks as the rest of the range.

## 25 December 2026, publish attempted by the schedule, nothing published

The run drafted `luer-lock-and-luer-slip` and discarded it. The backlog item
stays open. Every build check was green and a second rebuild changed nothing,
but the copy review failed twice with separate reviewers, each reading two
built pages (the guide and the Learn index). The first returned findings on 8
of 22 lines and the second on 6 of 22.

Findings in the draft's own copy were all on the facts question and are
fixable: do not call the lock a collar when the source lists a thread, a
threaded sleeve or a rotating collar; keep the source's "primarily" when
saying friction holds a slip fitting; do not say the cone fit holds a lock
connection; do not say the two tips sit on the same kind of barrel; do not say
a fixed needle syringe has no Luer fitting; do not name a medicine in a
question heading. Sources read were Wikipedia's Luer taper article (revision
of 8 September 2026) and BD United Kingdom's Plastipak syringe page. The ISO
catalogue pages refused the request and were not used.

The findings that stop the page are not in the draft. Both reviewers, working
apart, marked wording that is the same on every page: the header menu "Shop by
protocol" with its three protocol links (supplying a medicine, unsure), the
sign-up block's "Restock notices" and "what has come in" (capability, unsure),
and the Learn index heading "Still not sure what to buy?" (capability, unsure).
The rules exempt only the footer and the author may not argue with a finding,
so no new or changed page can pass until the owner either rewords those blocks
or adds them to the exemption in `seo/copy-review.md`. Publishing runs will
keep failing on the same lines until then.

Also seen and not changed: the top bar on every page carries the undisplayed
attribute values "Free delivery over $99" and "Dispatched from Sydney" in the
page source.

Keyword data was refreshed through Ahrefs, four calls and 6,384 units: 152
terms, total monthly volume 102,260, luer lock 300 at difficulty 0. Search
Console showed no existing page earning the term. The committed Search Console
snapshot was not replaced, because raw queries are to stay out of this
repository.

For subsequent runs, use the private outcome review in seo/README.md before
selecting a page. Keep raw queries and analytics exports out of this repository.
