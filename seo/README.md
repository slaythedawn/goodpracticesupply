# The daily loop

Six files that each do one thing, wired into one scheduled workflow so the site
gets a little better at ranking every day without anybody sitting down to do it.

    refresh.py        today's numbers from Ahrefs, by API key or by connector
    performance.py    what Search Console says happened, and what that changes
    competitors.py    which rival terms are worth taking, and which are theirs
    triage.py         which terms this business is allowed to target at all
    opportunities.py  the one decision, with the reason attached
    internal_links.py the links that stop a new page being an orphan
    backlinks.py      whether anything out there links here yet

`.github/workflows/daily-seo.yml` runs them in that order at 19:12 UTC, which is
just after five in the morning in Sydney.

## Two routes into Ahrefs, and why

Ahrefs is reachable two ways and only one of them works unattended from CI.

**With `AHREFS_API_KEY` on the repository** the nightly workflow calls the API
itself and the whole loop runs in one place.

**Through the Ahrefs MCP connector** the pull happens in a Claude Code session
instead. A connector is authorised against a claude.ai account, so a GitHub runner
cannot reach it at all, and no amount of configuration will change that. The
session saves whatever the connector returned and runs:

    python seo/refresh.py --apply pulled.json

which merges it, reports what moved, and sorts the file. The merging stays in
Python on purpose. Hand-editing a 120 row keyword file in a chat window is how a
keyword file quietly acquires a term with a difficulty somebody remembered.

The workflow does not require the key. Without it the refresh step is skipped, the
age of the committed data is reported, and anything older than a fortnight prints a
warning rather than stopping the run: a two week old volume figure is still better
than publishing nothing.

### Scheduling the connector route

A connector needs a session, and a session on a schedule is a scheduled task. One
exists: **GP Supply: publish and optimise (this session)**, which fires on Tuesday
and Friday afternoons, Sydney time, into the long running working session that
already holds the Ahrefs and Search Console connectors, the repository and push
access.

It is bound to that session on purpose. The first version started a fresh session
each time, and a task created from a session cannot be given connectors on this
account: the tool refuses the list. Its one run came up with no connectors,
published nothing, and left no report anywhere it could be read. That version is
still there, disabled. If the working session is ever archived the schedule stops
with it, and the replacement has to be created from the scheduled tasks page on
claude.ai with both connectors attached by hand.

What a run does is in `seo/evergreen-plan.md`: refresh the data, then either
publish the next guide in the backlog or improve pages that already exist, then
push and start this workflow. The plan holds the backlog and a log, so each fresh
session can see what the last one did. `seo/routine-prompt.md` is the older,
longer description of the data pulls, and the plan refers to it for those steps.

Note, 15 December 2026: TypeSafe was retired at the owner's request. The workflow no longer judges terms, suggests links or runs a language gate, and the parts of this file that describe those steps are history. Copy is reviewed in the session as `seo/copy-review.md` describes. What follows is how it worked until then.

The workflow still does the TypeSafe judging, the deciding and the language gate.
That split is not arbitrary: `api.typesafe.ai` is not reachable from the session
sandbox, and a connector is not reachable from CI, so each half runs where it can
actually get to what it needs.

## Why two tools and not one

**Ahrefs** knows what Australians search for, how hard each term is, and who is
currently holding the top of the page. It does not know that this business sells
consumables and must never imply it supplies a medicine.

**TypeSafe** makes that judgement, per term, as a yes or no with a probability
attached. It knows nothing about search volume.

**Search Console** is the only one of the three that knows anything about this
site. Volume and difficulty are facts about the market; position and impressions
are facts about us, and they are the only feedback in the system that can tell
the difference between a good plan and a plan that did not work.

The arithmetic that ranks anything stays in ordinary Python where it can be read
and argued with. Nothing is scored by a model that a spreadsheet could score.

## The order matters

    measure   ->  research  ->  judge  ->  decide  ->  write  ->  gate

Measuring comes first because today's ranking uses yesterday's evidence. The
intent weights in `weights.json` are multiplied into every opportunity score, and
they move a little each run on what Google actually showed the site for. That is
the whole of the self-improving part, and it is deliberately slow: one step of
0.05 per run, bounded to between 0.5 and 2.0, with the reason written into the
log. An unbounded feedback loop finds one lucky day and spends a month on it.

`weights.json` also records which pull it last learned from, and a run over the
same pull moves nothing and says so. Without that, the path where nobody would
notice is the one that breaks: with no Search Console credentials the loop falls
back to the committed snapshot every night, and the weights would walk to their
bounds over a fortnight on one morning's evidence.

Judging comes before deciding because `opportunities.py` refuses to queue a term
that has never been judged. A new term arrives from the Ahrefs refresh unjudged,
which holds it out of the publishing queue until the safety questions have been
answered. A loop that can publish faster than it can check is the failure mode
worth designing against on a site like this one.

Gating comes last and it is not advisory. `checks/compliance.py` is the TGA
language check and a finding fails the workflow before anything is committed.

## What the loop will not do

**Write a second page for something we already rank for.** A page sitting at
position 83 for fifteen different questions about reading a syringe barrel does
not need a rival page, it needs those fifteen questions answered.
`opportunities.py` clusters by the page that should serve a term, so a cluster
produces one brief that says expand, not five that say write.

**Brief the same page twice in a fortnight.** Without a cooldown the loop is
broken in a way that looks like it is working: the highest scoring cluster stays
the highest scoring cluster until the page actually improves, and a page does not
improve the morning after it is rewritten, because Search Console takes weeks to
move. `ledger.json` records what was briefed and `COOLDOWN` in
`opportunities.py` rests it for fourteen days, so the queue gets worked instead of
the top of it being rewritten every day.

**Chase somebody else's shop.** Around 4,000 searches a month in the keyword file
are a person trying to find a syringe at Chemist Warehouse, and on volume alone
those terms sit near the top. `triage.py` asks whether a term belongs to a named
brand and `opportunities.py` scores it to a quarter. Not blocked: a page can
honestly say what a chain stocks and what we stock instead. Scored down, because
the person asked for a different shop.

**Chase an authority.** `competitors.json` records a lane per rival. Against a
state health department on sharps disposal advice, the correct move is to link to
them and take the product term sitting next to it. Contesting it is a month spent
losing.

**Publish a list of council drop-off points.** The sharps guide keeps getting
shown for state and city variants and the obvious expansion is a directory of
addresses. It does not have one on purpose: those lists go stale, and sending
somebody holding used needles to a door that closed last year is a real harm
rather than a ranking problem. The constraint travels with the brief, in
`CONSTRAINTS` in `opportunities.py`.

## What the first real run found

Worth keeping, because it is the argument for the whole thing.

- `insulin needles`, 8,600 searches a month at difficulty 3, held at position one
  by a single Medshop collection page. It was not in the keyword file at all.
- The same term reads differently depending on which Ahrefs report you ask.
  `bacteriostatic water` is 5,700 searches a month in Keywords Explorer and 7,100
  in Site Explorer, because the two use a different volume basis. An earlier draft
  of this file read that pair as a rise over six days, which it was not. Compare a
  figure only against the same endpoint that produced it, which is why `refresh.py`
  pulls every tracked term from one report rather than gathering them from
  wherever they turn up.
- Search Console showed `/learn/reading-a-syringe` surfacing for sixteen distinct
  queries about where a given millilitre mark sits on a 1mL barrel, every one
  between position 73 and 89. Google had already decided the page was on the
  subject. It simply does not answer the question.
- `needle gauge chart` looked like a vacancy: a US lab supplier at position two,
  a UK reseller at domain rating 11, and a Pinterest pin about knitting needles
  at position ten. Then the volume came back at twenty searches a month in
  Australia. The page is empty because nobody local is knocking. It stays in
  `competitors.json` as the worked example of a SERP that is weak and worthless
  at once.
- `allmedicalwaste.com.au` ranks seventh for `sharps container` at domain rating
  three, and this said that proved a page could reach the first page with no
  domain strength at all. It has **752 referring domains**. The peptide retailer
  sitting second for `bacteriostatic water` at domain rating zero has **270**.
  This site has **none**, all time. A low domain rating does not stop either of
  them, which was the right half of the reading. Neither has an empty link
  profile, which is the half that was wrong, and it was load bearing: the gap is
  not that they are better regarded, it is that they exist in a few hundred
  places and this site exists in zero. `seo/backlinks.json` has the targets and
  `seo/backlinks.py` counts whether it is moving.

## Running any of it by hand

Everything has a free offline mode, so the shape of a run can be checked without
spending anything.

    python seo/refresh.py --plan                        # the calls it would make
    python seo/performance.py --from-file seo/gsc-snapshot.json --dry-run
    python seo/competitors.py --dry-run
    python seo/triage.py --dry-run
    python seo/opportunities.py                         # ranks, writes nothing
    python seo/opportunities.py --write                 # queue and today's brief
    python seo/internal_links.py --dry-run
    python seo/indexnow.py --dry-run

## Telling search engines a page changed

Two mechanisms, and only one of them reaches Google.

The sitemap carries a real `lastmod` per page, taken from a content hash rather
than from the clock, which is the only version of that field Google will trust.
Resubmitting the sitemap is a manual step and rarely worth repeating, because
Google refetches it on its own schedule.

`seo/indexnow.py` pushes changed URLs to IndexNow, which is Bing and Yandex.
Google has said it does not participate, so this does nothing for the ranking
that matters most. It is in the loop for a narrower reason: Bing's index is what
ChatGPT search reads, and on a domain with no authority a citation in an
assistant answer is more reachable than a position in Google. It runs before the
daily commit so that the state file it writes is committed with everything else,
and it is `continue-on-error` so that a problem with it cannot stop the day's
content from being published.

The key is not a secret. IndexNow works by making you publish it at the site
root, at `docs/ff96f1785ed213b9701cc8c01e681cb1.txt`, so that anyone submitting
URLs for this host has demonstrably written to it. It is in the repository on
purpose and `.gitignore` says so. Moving it into a secret breaks the submission.

`seo/indexnow-state.json` records the content hash last submitted per URL, so a
page is sent once per actual change. IndexNow asks for changed URLs only, and a
daily ping of 91 unchanged pages is the documented way to have your submissions
discounted.

What neither of these does is make Google crawl faster. As of 2 November 2026
`/shop/syringes-needles` had not been refetched since 22 September, so Google
still held the `noindex` verdict that came off the page in between, and
`/learn/needle-gauge-chart` read "Discovered, currently not indexed", never
fetched at all. The cause is zero referring domains, so the fix is in
`seo/backlinks.json` rather than in anything here. There is no API for "Request
indexing"; it is a button in the Search Console interface.

## Keys

Repository secrets, on the `slaythedawn/goodpracticesupply` repository under
Settings, Secrets and variables, Actions.

| secret | needed for | without it |
| --- | --- | --- |
| `TYPESAFE_API_KEY` | every safety judgement and the language gate | the loop fails, by design. Nothing publishes unjudged |
| `AHREFS_API_KEY` | refreshing the market data inside CI | the refresh is skipped and the committed data is used, which is correct when the pull comes through the MCP connector instead |
| `GSC_SERVICE_ACCOUNT_JSON` | reading Search Console | falls back to the committed snapshot, so the loop runs and stops learning |
| `ANTHROPIC_API_KEY` | writing the page without a person | the brief is opened as an issue instead |

For Search Console: create a service account in Google Cloud, enable the Search
Console API, download the JSON key, paste the whole file into the secret, then add
the service account's email address as a user on the property in Search Console
under Settings, Users and permissions. Read-only access is enough.

### The three places a key can live, and which one you want

A key in the wrong one of these looks exactly like a key that does not work.

**A repository secret** is what CI reads. Everything in the table above belongs
here, and nothing else does. GitHub, this repository, Settings, Secrets and
variables, Actions.

**A cloud environment variable** is what a Claude Code cloud session reads. Put a
key here only if a session needs to call the API directly, for instance to run
`checks/compliance.py` by hand against live judgements. The cloud environment
menu in the session title bar, then Edit, then Network secrets, or an environment
variable where that section is not offered. A new session picks it up; the one
already running does not.

**`.env.local`** is what a script on your own machine reads. It is gitignored,
`main.py` and `checks/compliance.py` both load it, and it is the only place the
Higgsfield key is ever needed.

| variable | lives in | read by |
| --- | --- | --- |
| `TYPESAFE_API_KEY` | repository secret, and `.env.local` for local runs | the workflows, and `checks/compliance.py` |
| `HF_KEY`, as `key-id:key-secret` | `.env.local` only | `main.py`. Nothing in CI reads it |

`HF_API_KEY` plus `HF_API_SECRET` works as an alternative pair to `HF_KEY`, and
`main.py` accepts either.

### Rotating

Rotate rather than re-enter if a key has ever been pasted into a chat window, a
terminal that scrolls to a log, a commit, or an issue. Revoke the old one at the
provider first, so a leaked key stops working whether or not the new one is
installed correctly. Replacing the value in the three places above without
revoking leaves the leaked key live.

Nothing in this repository reads, prints or logs a key value. The workflows check
only that the variable is non-empty, and `main.py` says the same about `HF_KEY`.
Keep it that way.

## The files this writes

| file | committed | what it is |
| --- | --- | --- |
| `keywords-au.json` | yes | every tracked term, refreshed daily |
| `competitors.json` | yes | who holds what, and which lane they are in |
| `competitor-gaps.json` | yes | the contested terms, scored and judged |
| `triage-result.json` | yes | the safety judgement per term. Committed on purpose: it is the record of what was cleared, and re-asking 120 questions every morning costs money to learn nothing |
| `gsc-snapshot.json` | yes | the last Search Console pull, so the analysis can be re-run offline |
| `performance.json` | yes | ninety days of snapshots, for trends |
| `weights.json` | yes | the learned weights and the log of every change |
| `queue.json` | yes | today's ranked clusters and which one was chosen |
| `ledger.json` | yes | what was briefed and when, which is what stops the loop briefing the same page every morning |
| `briefs/` | yes | one brief per published day |
| `backlinks.json` | yes | where the rivals' links come from, which are reachable, and the count this site is on |
| `indexnow-state.json` | yes | the content hash last submitted per URL, so a page is sent to Bing and Yandex once per real change rather than every morning |

## Daily discovery and the weekly reader review

Run `python3 seo/opportunities.py` for the read only preview. The scheduled
job uses `--write`. The measurement step hands a validated Google result to
the decision step privately for the current job. With no credentials, both
steps use the dated saved data. A failed live handoff stops the decision.
Competitor evidence over 28 days old receives no bonus. Refreshing rankings
alone does not renew the assessment.

The discovery list groups untracked query rows by existing public page.
Positions 4 to 20, at least five impressions and no clicks are prompts for
investigation. They never clear a term for writing. Check the actual query
privately, ignore medicine names, verify the current catalogue and record
a safety judgement before considering it. If the observed page conflicts
with the reviewed destination, inspect both before changing either.
A held topic never authorises a new page. Do not publish to fill a quota.

Once a week run `python3 seo/search_review.py` privately. It accepts the
same optional Search Console environment as performance.py. With read only
GA4 access through GA4_PROPERTY_ID and GA4_SERVICE_ACCOUNT_JSON it also
shows organic landing pages in order of product interest, signups, catalogue
clicks and sessions. These are event counts, not unique buyers. Never put
credentials, event exports or free text queries in source control or job logs.
If the feeds are unavailable, review Search Console and Analytics directly
and flag any missing measures. Do not infer zero interest.

Compare the first complete 28 days after a confirmed recrawl with the 28 days
before release, at similar positions. Separate untracked queries from known
demand. Use confirmed product interest and signups as outcomes, with
catalogue clicks as context. For council pages check successful routes to
official sources separately. A lookup cannot confirm a disposal. Keep the
original baseline if there is no new window. If the page is too new or the
evidence is unclear, wait. When there is a useful improvement, follow the
independent review in seo/copy-review.md and verify the build twice.

The committed queue is a workflow control file. Only dates, eligible task
keys, inspection steps and a brief reference belong there. Private search
metrics, observed queries and the full ranking stay out of the daily output.
Run the read only preview locally to see the detailed shortlist.
