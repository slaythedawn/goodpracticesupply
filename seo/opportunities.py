"""The daily decision: one job, fully specified, with the reason attached.

Everything else in seo/ produces a list. Ahrefs says what Australia searches for.
competitors.py says which of those a rival is holding and which are theirs by
right. performance.py says what Google is already showing us and how close it is.
triage.py says which terms this business is allowed to touch at all. Four lists
and no decision.

This makes the decision. It merges the four, clusters what is left so the site
does not end up with five thin pages about millilitre markings competing with
each other, and writes one brief.

Two rules do most of the work.

Never write a second page for a cluster we already rank for. A page sitting at
position 83 for fifteen queries about reading a barrel does not need a rival
page, it needs those fifteen questions answered. Splitting the topic is how a
site competes with itself and loses to both.

Nothing is queued that the safety triage has not cleared. The judgement lives in
triage.py and the answer is read from its output, so a term nobody has judged is
held rather than published. A loop that can publish faster than it can check is
the failure mode worth designing against on a site like this.

    python seo/opportunities.py                 # rank and print, write nothing
    python seo/opportunities.py --write         # write the queue and today's brief
"""

import argparse
import collections
import datetime
import hashlib
import html as html_mod
import json
import pathlib
import os
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / 'docs'
sys.path.insert(0, str(ROOT / 'seo'))
sys.path.insert(0, str(ROOT / 'gen'))

import intent_routes
import performance
import search_review

KEYWORDS = ROOT / 'seo' / 'keywords-au.json'
GAPS = ROOT / 'seo' / 'competitor-gaps.json'
TRIAGE = ROOT / 'seo' / 'triage-result.json'
WEIGHTS = ROOT / 'seo' / 'weights.json'
SNAPSHOT = ROOT / 'seo' / 'gsc-snapshot.json'
QUEUE = ROOT / 'seo' / 'queue.json'
LEDGER = ROOT / 'seo' / 'ledger.json'
LASTMOD = ROOT / 'gen' / 'lastmod.json'
INSPECTIONS = ROOT / 'seo' / 'url-inspections.json'
BRIEFS = ROOT / 'seo' / 'briefs'

# Days before the same cluster can be briefed again.
#
# Without this the loop is broken in a way that looks like it is working. The
# highest scoring cluster stays the highest scoring cluster until the page
# actually improves, and a page does not improve the morning after it is
# rewritten: Search Console takes weeks to move. So the first run would brief
# reading-a-syringe, and so would the second, and the thirtieth, while everything
# behind it in the queue was never reached.
COOLDOWN = 14

# A term a rival already holds is worth more than an empty SERP of the same size:
# somebody has proved there is money in it, and the page doing it is a page.
RIVAL_BONUS = 1.3

# What a term is worth when the searcher was looking for a named shop. Around
# 4,000 searches a month in this keyword file are somebody trying to find a
# syringe at Chemist Warehouse, and on volume alone those terms rank near the top.
#
# Not blocked, because a page can honestly say what a chain stocks and what we
# stock instead, and that is a real answer. Scored down, because the person asked
# for a different shop and a page that pretends otherwise is a page they bounce
# off. The judgement comes from triage.py so the decision is visible rather than
# buried in a keyword blocklist.
BRAND_PENALTY = 0.25

# How much a day's writing can actually move each kind of job.
#
# Until 17 November the score was reach x difficulty x intent x brand penalty
# and nothing else: the action never entered it. So a high volume term the site
# already covers outscored a term nothing covers, every single day, because
# volume dominates and coverage was free. That is why the queue's top six jobs
# were all "the page is already about this".
#
# The last line is the one that matters. Search Console now says why those
# pages are not shown, and it is not the writing: /shop/syringes-needles has
# not been crawled since 22 September, eight weeks, while Google downloads the
# 91 URL sitemap with no errors and declines to fetch it. The page is correct
# and index,follow. Rewriting it cannot make Google visit. It is a links
# problem wearing a content problem's clothes, and a day spent writing it is a
# day thrown away.
ACTION_WEIGHT = {
    'new': 1.0,            # nothing covers it: a new page adds a URL that can rank
    'optimise': 0.9,       # already ranking: the cheapest win on the board
    'expand_shown': 0.6,   # page is crawled and shown for other queries, so it can win this one
    'expand_unseen': 0.1,  # page exists and Google has never shown it. Writing is not the fix
}

# Whether a search term names a rival shop is a fact about the string, not a
# judgement, and it was being paid for as a judgement. The model was asked and it
# hedged: "chemist warehouse syringe" came back at 0.70 and the threshold was
# 0.75, so the penalty never fired, and nine of the first thirty-six briefs were
# pages aimed at somebody else's shop.
#
# So the name is matched here and the penalty is certain. What the model is still
# good for is the harder half, whether a brand name is being used generically,
# and that judgement is kept for terms naming a shop that is not on this list.
#
# Only shops a buyer would go to instead of us. Not manufacturers: somebody
# searching "bd ultra fine pen needles" or "terumo syringe" wants that make of
# the thing we sell, which is a product term with a brand in it and ours to
# answer.
RIVAL_SHOPS = (
    'chemist warehouse', 'chemistwarehouse', 'bunnings', 'woolworths', 'coles',
    'priceline', 'amazon', 'ebay', 'etsy', 'kmart', 'big w', 'officeworks',
    'medshop', 'livingstone', 'aliexpress', 'temu',
)


# A term for something we do not sell is not an opportunity. This check exists in
# competitors.py and was never carried across to here, which is how the loop came
# to brief a page for "ear syringe" twice. An ear syringe is a rubber bulb for
# ear wax. It shares one word with the catalogue and nothing else.
#
# Only applied to a term that would need a new page. An existing page picking up
# a stray term is a different situation and is handled by the page it landed on.
CATALOGUE_NOISE = {
    'the', 'and', 'for', 'near', 'best', 'buy', 'cheap', 'australia', 'online',
    'free', 'chart', 'size', 'sizes', 'medical', 'supplies', 'supply', 'shop',
    'store', 'kit', 'pack', 'how', 'what', 'where', 'much', 'many', 'use',
    'used', 'using', 'disposal', 'dispose', 'disposing', 'safe', 'safely',
    # Where somebody is does not change what we stock. Without these,
    # "sharps container disposal brisbane" failed the catalogue check because
    # "brisbane" is not a product word, which is true and not the point. Whether
    # a local page is a good idea is decided by the constraint on the subject,
    # not by pretending we do not sell sharps containers in Queensland.
    'sydney', 'melbourne', 'brisbane', 'perth', 'adelaide', 'canberra', 'hobart',
    'darwin', 'nsw', 'vic', 'qld', 'wa', 'sa', 'tas', 'act', 'nt',
    'australian', 'aus',
}

_STOCKED = None


def words_in(name):
    out = set()
    for w in re.split(r'[^a-z0-9]+', name.lower()):
        if len(w) > 2 and w not in CATALOGUE_NOISE:
            out.add(w)
            out.add(w.rstrip('s'))
    return out


def stocked_words():
    """The meaningful words of each category, pooled per category, cached.

    Per category rather than across the whole catalogue, and that distinction is
    the whole check. Pooled sitewide, "ear syringe" passes: "ear" is a real
    catalogue word, from "Otoscope ear specula" in diagnostics, and "syringe" is
    a real catalogue word from the syringes category. Two words from two
    different shelves is not a product, and the first version of this check said
    it was.

    A category is the right unit because a category page is what would serve the
    term. If no single category has the vocabulary for it, nothing does.
    """
    global _STOCKED
    if _STOCKED is None:
        from catalogue import CATEGORIES
        # The header search already carries a synonym list, maintained because
        # real people type "sharps bin" and the catalogue says "container". That
        # list is the site's record of what customers call these things, so it is
        # read here rather than written out a second time to drift against.
        from searchindex import SYNONYMS
        pools = []
        for cat in CATEGORIES:
            pool = words_in(cat['name'])
            for pr in cat['products']:
                pool |= words_in(pr['name'])
                pool |= words_in(SYNONYMS.get(pr['slug'], ''))
            pools.append((cat['slug'], pool))
        _STOCKED = pools
    return _STOCKED


def in_our_catalogue(term):
    """True when one category has the vocabulary for every word of the term."""
    parts = [w for w in re.split(r'[^a-z0-9]+', term.lower())
             if len(w) > 2 and w not in CATALOGUE_NOISE]
    if not parts:
        return False
    for _slug, pool in stocked_words():
        if all(w in pool or w.rstrip('s') in pool for w in parts):
            return True
    return False


def names_a_rival_shop(term):
    low = ' %s ' % term.lower().replace('-', ' ')
    return any((' %s ' % shop) in low for shop in RIVAL_SHOPS)

# A page of ours inside the top 20 for a term has it. Queuing the term again buys
# a second page that splits the same clicks.
ALREADY_OURS = 20

# Below this, a term is held rather than queued, and the brief says why. Matches
# the threshold the triage and compliance runs default to.
SAFE_ENOUGH = 0.75

# A lower bar, for a different question. Asked whether a term belongs to a brand,
# the model answers around 0.65 on terms that name a chain outright, so the
# safety threshold is not the right number to reuse here.
BRAND_IS_THEIRS = 0.6

# Subjects where the obvious expansion is the wrong one. The sharps guide keeps
# getting shown for state and city variants, and the temptation is a list of
# council drop-off points. It is not an oversight that the guide has none: those
# lists go stale, and sending somebody holding used needles to an address that
# closed last year is a real harm rather than a ranking problem. So the brief
# for that cluster carries the constraint with it.
CONSTRAINTS = {
 'sharps': ('Describe how to find a drop-off point and who to ask. Never publish '
            'specific addresses, opening hours or council contact details. They go '
            'stale and a stale address sends somebody with used needles to a locked '
            'door.'),
 'disposal': ('Same as sharps: the method and the authority to ask, never a list of '
              'locations.'),
 'bacteriostatic': ('Sterile diluent, sold as a consumable. Never describe what it is '
                    'mixed with, never name a peptide, hormone or medicine, and never '
                    'imply we supply one.'),
 'reconstitution': ('Volumes and concentrations as arithmetic about liquid. Never a '
                    'dose, never a named drug, never a schedule.'),
 'insulin': ('The syringe and the needle, not the medicine. U-100 graduation is a fact '
             'about the barrel. Never a dose and never a site for a named product.'),
 'testosterone': ('Equipment only. Do not write a page targeting this term without '
                  'checking the triage judgement first.'),
}

DULL = {'a', 'an', 'the', 'and', 'or', 'of', 'for', 'to', 'in', 'on', 'at', 'is',
        'it', 'how', 'what', 'where', 'why', 'which', 'when', 'who', 'do', 'does',
        'my', 'your', 'you', 'buy', 'best', 'cheap', 'near', 'me', 'australia',
        'online', 'free', 'with', 'from', 'can', 'be', 'much', 'many', 'look',
        'like', 'size', 'sizes'}


def ledger():
    data = read(LEDGER, None) or {'entries': []}
    return data


def page_hash(path):
    """The content hash the sitemap generator recorded for a page."""
    if not path:
        return None
    entry = (read(LASTMOD, {}) or {}).get(path.rstrip('/') or '/')
    return entry.get('hash') if entry else None


TAG = re.compile(r'<(script|style)\b.*?</\1>|<[^>]+>', re.S | re.I)


def prose_hash(path):
    """A hash of what a reader sees, ignoring markup.

    A brief is a piece of writing, so "has this brief been carried out" has to
    mean "have the words changed". The sitemap hash cannot answer that: it
    hashes the file, so a generator that rewrites markup without touching a
    single word moves it and silently marks the brief done.

    That was theoretical until autolink started working. The first run inserted
    links into ten pages and cleared two briefs that nobody had written. Hashing
    the visible text instead makes the ledger immune to autolink, the image
    optimiser, the footer and anything else that rewrites markup around the
    copy.

    Rough tag stripping is the right tool here. The hash only has to be stable
    and to move when the prose moves; it is never shown to anybody.
    """
    if not path:
        return None
    rel = (path.strip('/') or 'index')
    for candidate in (DOCS / (rel + '.html'), DOCS / rel / 'index.html'):
        if candidate.exists():
            text = TAG.sub(' ', candidate.read_text(encoding='utf-8'))
            text = ' '.join(html_mod.unescape(text).split())
            # A tag becomes a space, which is right between two blocks and wrong
            # inside a sentence: wrapping two words in a link turns "a sharps
            # container." into "a sharps container ." and moves the hash, which
            # is the exact false completion this function exists to stop. Close
            # the space before punctuation that cannot open a word.
            text = re.sub(r'\s+([.,;:!?)\]])', r'\1', text)
            return hashlib.sha256(text.encode('utf-8')).hexdigest()[:16]
    return None


def still_open(led):
    """Briefs that were issued and whose page never changed afterwards.

    The cooldown alone turned this into a carousel. It rested a cluster for a
    fortnight and then let it back to the top, and since the top cluster stays
    the top cluster until its page actually improves, the same dozen jobs came
    round and round: thirty-six briefs in five weeks containing about fifteen
    distinct pieces of work, none of them done.

    A brief is finished when the page it targets has different content from the
    one it was written against, which the sitemap generator already records as a
    hash. Until then the brief is outstanding, and re-issuing it as a fresh brief
    tomorrow buys nothing but another file.

    Entries from before this was recorded have no hash to compare, so they fall
    through to the date cooldown rather than being treated as open forever.
    """
    out = {}
    seen = set()
    for e in led.get('entries', []):
        key = e.get('cluster')
        if not key or key in seen:
            continue          # entries are newest first, so the first one wins
        seen.add(key)
        if 'prose_hash' in e:
            before, now = e['prose_hash'], prose_hash(e.get('page'))
        elif 'page_hash' in e:
            # Written before prose_hash existed. The file hash is all there is,
            # so these stay on the old, markup-sensitive comparison.
            before, now = e['page_hash'], page_hash(e.get('page'))
        else:
            continue
        if e.get('action') == 'new':
            # A new page is done once it exists at all.
            if now is None:
                out[key] = e
        elif before is not None and before == now:
            out[key] = e
    return out


def on_cooldown(led, today):
    """Clusters briefed recently enough that briefing them again is wasted."""
    cutoff = (datetime.date.fromisoformat(today)
              - datetime.timedelta(days=COOLDOWN)).isoformat()
    return {e['cluster']: e['date'] for e in led.get('entries', [])
            if e.get('date', '') >= cutoff}


def read(path, default=None):
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding='utf-8'))


def as_path(rel):
    path = rel[:-len('.html')] if rel.endswith('.html') else rel
    if path.endswith('/index'):
        path = path[:-len('/index')] or '/'
    return path or '/'


def words_of(term):
    return [w for w in re.split(r'[^a-z0-9.]+', term.lower())
            if len(w) > 1 and w not in DULL]


def measured(snapshot):
    """Per lowercase query: the best position one of our pages holds for it."""
    best = {}
    for row in (snapshot or {}).get('rows', []):
        keys = row.get('keys') or []
        if len(keys) < 2:
            continue
        query = keys[0].lower()
        path = re.sub(r'^https?://[^/]+', '', keys[1]).split('?')[0]
        path = path.rstrip('/') or '/'
        pos = row.get('position') or 999
        if query not in best or pos < best[query]['position']:
            best[query] = {'position': round(pos, 1), 'path': path,
                           'impressions': row.get('impressions') or 0}
    return best


# A size is a variant, not a subject. "2ml syringe" and "10ml syringe" are the
# same page with a different number in it, so the number is dropped when working
# out which page should serve the term and kept when listing what the page has to
# answer.
SIZE = re.compile(r'^\d+(?:\.\d+)?(?:ml|l|g|mg|mm|cm|in|oz)?$')

# Pages that exist to route rather than to answer. The all-products index and the
# persona landing pages mention everything the site sells, which made them win
# every routing contest they entered: the first live run put "sharps container"
# on the GLP-1 landing page, because four pages tied on score and the winner was
# decided by which filename sorted first.
HUBS = ('/index.html', '/shop.html', '/learn.html')
HUB_PENALTY = 0.6
LANDING_PENALTY = 0.75


def routing_words(term):
    return [w for w in words_of(term) if not SIZE.match(w)]


def page_impressions(seen):
    """Impressions per page, from what Search Console already showed."""
    out = collections.Counter()
    for row in seen.values():
        out[row['path']] += row['impressions']
    return out


def says(haystack, word):
    """Whether a page uses this word, as a word.

    A substring test looked reasonable and was not: it put "ear syringe", a bulb
    for ear wax, into the cluster about reading an insulin barrel, because "ear"
    appears inside "clear", "year" and "nearly". Short words are where this bites
    and short words are most of a search term.
    """
    return re.search(r'(?<![a-z0-9])%s(?:s|es)?(?![a-z0-9])' % re.escape(word),
                     haystack) is not None


def serving_page(term, pages, impressions=None):
    """Which of our pages is the best existing home for this term.

    Where a word appears matters more than how often. A term in the title is what
    the page is about; the same term in the body is a page that mentions it in
    passing, and on a site where every page footer lists the whole range, passing
    mentions are everywhere. So each word scores by the best place it appears and
    nothing else.

    Every meaningful word has to appear somewhere or the fit is zero. A page that
    says "container" and never says "sharps" is not the home for sharps
    containers.

    Ties are broken on evidence rather than on filename order: the page Search
    Console already shows for this kind of query wins, then the page with the
    tightest title.
    """
    wanted = list(dict.fromkeys(routing_words(term)))
    if not wanted:
        return None, 0.0
    impressions = impressions or {}
    ranked = []
    for rel, page in pages.items():
        title = page['title'].lower()
        desc = page['desc'].lower()
        body = page['text'].lower()
        if not all(says(title, w) or says(desc, w) or says(body, w) for w in wanted):
            continue
        hit = sum(3 if says(title, w) else (2 if says(desc, w) else 1) for w in wanted)
        fit = hit / (3.0 * len(wanted))
        if rel in HUBS:
            fit *= HUB_PENALTY
        elif rel.startswith('/for/'):
            fit *= LANDING_PENALTY
        ranked.append((round(fit, 3), impressions.get(as_path(rel), 0),
                       -len(title.split()), rel))
    if not ranked:
        return None, 0.0
    ranked.sort(reverse=True)
    fit, _, _, rel = ranked[0]
    return rel, fit


def constraint_for(term):
    hits = [text for word, text in CONSTRAINTS.items() if word in term.lower()]
    return hits[0] if hits else ''


def score_rows(keywords, gaps, weights, seen, pages):
    """Every keyword, scored, with what it would mean to act on it."""
    gap_by_term = {g['keyword'].lower(): g for g in (gaps or {}).get('gaps', [])}
    intent_weight = (weights or {}).get('intent', {})
    page_queries = collections.Counter(row['path'] for row in seen.values())
    rows = []
    for row in keywords['keywords']:
        term = row['keyword']
        low = term.lower()
        volume = row.get('volume') or 0
        kd = row.get('difficulty')
        if kd is None:
            kd = 50
        potential = row.get('traffic_potential') or 0
        reach = max(volume, potential * 0.5)
        base = reach * (1 - kd / 100.0)

        intents = [i for i in (row.get('intents') or []) if i in intent_weight]
        weight = (sum(intent_weight[i] for i in intents) / len(intents)) if intents else 1.0

        gap = gap_by_term.get(low)
        rival = RIVAL_BONUS if (gap and gap.get('lane') in ('retailer', 'marketplace')) else 1.0

        rival_shop = names_a_rival_shop(term)
        mine = seen.get(low)
        home, fit = serving_page(term, pages, page_impressions(seen))

        home, fit, hold = intent_routes.resolve(term, pages, home, fit, mine)
        best_home = as_path(home) if home else None

        # The action is decided first, because it weighs the score. `kind` is
        # the scoring key and splits the two expand cases, which are not the
        # same job at all: a page Google already shows can win another query,
        # and a page Google has never fetched cannot be fixed with words.
        if mine and mine['position'] <= ALREADY_OURS:
            action, kind = 'optimise', 'optimise'
            why = ('we already sit at %.0f for this on %s'
                   % (mine['position'], mine['path']))
        elif mine:
            action, kind = 'expand', 'expand_shown'
            why = ('Google shows %s for this at %.0f, so the page is on the '
                   'subject. Check what the searcher needs before editing' % (mine['path'], mine['position']))
        elif fit >= 0.5:
            action = 'expand'
            shown = page_queries.get(best_home, 0)
            kind = 'expand_shown' if shown else 'expand_unseen'
            why = ('%s is already about this%s'
                   % (best_home,
                      (', and Google shows it for %d other quer%s already'
                       % (shown, 'y' if shown == 1 else 'ies')) if shown
                      else ', with no matching queries in this snapshot'))
        else:
            action, kind = 'new', 'new'
            why = 'nothing on the site covers this'

        out = {
            'keyword': term, 'volume': volume, 'difficulty': kd,
            'traffic_potential': potential, 'intents': row.get('intents') or [],
            'intent_weight': round(weight, 3),
            'rival': gap['held_by'] if gap else None,
            'rival_lane': gap['lane'] if gap else None,
            'our_position': mine['position'] if mine else None,
            'our_page': mine['path'] if mine else None,
            'best_home': best_home,
            'home_fit': fit,
            'intent_hold': hold,
            'safe_to_target': None,
            'brand_term_is_theirs': None,
            'names_a_rival_shop': rival_shop,
            'constraint': constraint_for(term),
            'action': action,
            'action_kind': kind,
            'action_weight': ACTION_WEIGHT[kind],
            'why': why,
            'score': round(base * weight * rival
                           * (BRAND_PENALTY if rival_shop else 1.0)
                           * ACTION_WEIGHT[kind], 1),
        }
        rows.append(out)
    return rows


def apply_triage(rows, triage):
    """Attach the safety judgement. A term nobody judged is held, not assumed."""
    if not triage:
        return
    judged = {r['keyword'].lower(): r for r in triage}
    for row in rows:
        j = judged.get(row['keyword'].lower())
        if j is None:
            continue
        row['safe_to_target'] = j.get('safe_to_target')
        row['serves_a_buyer'] = j.get('serves_a_buyer')
        row['brand_term_is_theirs'] = j.get('brand_term_is_theirs')
        # The name match in score_rows has already dealt with the shops on the
        # list. This catches the ones that are not, and uses a lower bar than the
        # safety threshold because it is a different question: the model hedges
        # around 0.65 on terms that plainly name a chain, and a 0.75 bar on that
        # answer is a bar nothing clears.
        if not row['names_a_rival_shop'] and (row['brand_term_is_theirs'] or 0) >= BRAND_IS_THEIRS:
            row['score'] = round(row['score'] * BRAND_PENALTY, 1)
            row['why'] = ('%s. The searcher wanted a named shop, so this is scored '
                          'down rather than chased' % row['why'])


def cluster(rows):
    """Group rows that one page should serve, so the site does not compete with itself.

    Rows already tied to one of our pages cluster on that page. Rows with no home
    cluster on their most distinctive shared word, which is crude and is meant to
    be: the point is to stop five near-identical terms each becoming a page, not
    to build a taxonomy.
    """
    groups = collections.defaultdict(list)
    for row in rows:
        if row.get('intent_hold'):
            key = 'hold:' + row['keyword'].lower()
        elif row['action'] in ('optimise', 'expand'):
            key = 'page:' + (row['our_page'] or row['best_home'] or '?')
        else:
            ws = words_of(row['keyword'])
            key = 'topic:' + (ws[0] if ws else row['keyword'])
        groups[key].append(row)

    out = []
    for key, members in groups.items():
        members.sort(key=lambda r: -r['score'])
        lead = members[0]
        unsafe = [m for m in members
                  if m['safe_to_target'] is not None and m['safe_to_target'] < SAFE_ENOUGH]
        unjudged = [m for m in members if m['safe_to_target'] is None]
        out.append({
            'key': key,
            'kind': 'page' if key.startswith('page:') else 'topic',
            'action': lead['action'],
            'action_kind': lead['action_kind'],
            'target': lead['keyword'],
            'page': lead['our_page'] or lead['best_home'],
            'score': round(sum(m['score'] for m in members[:8]), 1),
            'lead_score': lead['score'],
            'volume': sum(m['volume'] for m in members),
            'terms': [m['keyword'] for m in members[:12]],
            'rivals': sorted({m['rival'] for m in members if m['rival']}),
            'constraint': next((m['constraint'] for m in members if m['constraint']), ''),
            'held': [m['keyword'] for m in unsafe],
            'unjudged': len(unjudged),
            'why': lead['why'],
            'in_our_catalogue': in_our_catalogue(lead['keyword']),
            'members': members[:12],
        })
    out.sort(key=lambda c: -c['score'])
    return out


def ready(c, recent=None, open_briefs=None, *, for_inspection=False):
    """A cluster is only publishable when every term in it has been cleared."""
    recent = recent or {}
    open_briefs = open_briefs or {}
    if c.get('members') and c['members'][0].get('intent_hold'):
        return False, c['members'][0]['intent_hold']
    outstanding = open_briefs.get(c['key'])
    if outstanding:
        return False, ('briefed on %s and %s has not changed since, so that brief '
                       'is still outstanding. Write it rather than re-issuing it'
                       % (outstanding['date'], outstanding.get('page') or 'the page'))
    if c['action'] == 'new' and not c.get('in_our_catalogue'):
        return False, ('"%s" is not something the catalogue sells, so a new page '
                       'for it has nothing to serve' % c['target'])
    if c['key'] in recent:
        return False, ('briefed on %s, and %d days have to pass before it is worth '
                       'briefing again' % (recent[c['key']], COOLDOWN))
    if c['held']:
        return False, 'the safety triage rejected %s' % ', '.join(c['held'][:3])
    if c['unjudged']:
        return False, ('%d term%s in this cluster need a recorded safety judgement '
                       'before briefing.'
                       % (c['unjudged'], '' if c['unjudged'] == 1 else 's'))
    if c['action'] == 'optimise':
        return False, 'already inside the top %d, so this is an edit rather than a brief' % ALREADY_OURS
    # Missing impressions alone do not tell us whether Google fetched the page.
    if c.get('action_kind') == 'expand_unseen' and not for_inspection:
        return False, ('no impressions for %s in this snapshot. Check indexing '
                       'and discovery before considering a rewrite'
                       % (c.get('page') or 'the page'))
    return True, ''


def recrawl_hold(page, stamps, inspections, today):
    """A crawl and an edit on the same day cannot be ordered from dates alone."""
    changed = stamps.get(page, {}).get('date')
    crawled = inspections.get('pages', {}).get(page)
    if not changed:
        return 'check indexability and the sitemap entry'
    if not crawled:
        return 'inspect the URL to confirm a crawl after %s' % changed
    try:
        updated, fetched, now = map(datetime.date.fromisoformat, (changed, crawled, today))
        if updated <= now and fetched <= now:
            if fetched > updated:
                return ''
            return 'last recorded crawl %s, latest edit %s' % (crawled, changed)
    except (TypeError, ValueError):
        pass
    return 'check invalid or future crawl and modification dates'


def prioritise(clusters, recent, open_briefs, stamps, inspections, today, snapshot):
    """Surface inspection work without bypassing safety, cooldown or unseen holds."""
    totals = collections.Counter()
    for row in performance.tidy(snapshot or {}):
        totals[row['path']] += row['impressions']
    jobs, blocked, checks = [], [], []
    for c in clusters:
        ok, reason = ready(c, recent, open_briefs)
        if c['action'] == 'expand' and ready(c, recent, open_briefs, for_inspection=True)[0]:
            page = c['page']
            hold = recrawl_hold(page, stamps, inspections, today)
            if hold:
                checks.append({'page': page, 'impressions': totals[page], 'reason': hold})
                reason = 'URL inspection needed. ' + hold
                ok = False
        if ok:
            jobs.append(c)
        else:
            blocked.append((c, reason))
    checks.sort(key=lambda item: -item['impressions'])
    return jobs, blocked, checks


def data_ages(today, keywords, gaps, weights, snapshot, inspections):
    """Show the age of the evidence separately from the brief's creation date."""
    def age(data, field):
        value = (data or {}).get(field)
        try:
            days = (datetime.date.fromisoformat(today) - datetime.date.fromisoformat(value)).days
        except (ValueError, TypeError):
            return 'date unknown'
        return '%s (%d days old)' % (value, days) if days >= 0 else 'future date, check source'

    return {'Keywords': age(keywords, 'pulled'), 'Competitor gaps': age(gaps, 'pulled'),
            'Weights': age(weights, 'updated'), 'Search Console period ending': age(snapshot, 'end'),
            'Search Console pull': age(snapshot, 'pulled'),
            'URL inspections': age(inspections, 'checked')}


def near_misses(page, snapshot, allowed=None):
    """Prioritise observed demand in positions 4 to 20 within cleared terms."""

    if not page or not snapshot:
        return []
    records = [r for r in performance.tidy(snapshot) if r['path'] == page
               and (allowed is None or r['query'].casefold() in allowed)]
    deep = [r for r in records if r['position'] > performance.STRIKING[1]]
    close = [r for r in records
             if performance.STRIKING[0] <= r['position'] <= performance.STRIKING[1]]
    def priority(r):
        return -r['impressions'], r['position'], r['query']
    return (sorted(close, key=priority) + sorted(deep, key=priority))[:20]


def brief(c, today, snapshot=None, ages=None):
    """Everything the writer needs, so nothing is decided twice."""
    import feature

    page = c['page']
    known = feature.for_page(page) if page else None
    lines = []
    a = lines.append
    a('# %s' % ('Expand %s' % page if c['action'] == 'expand' else
                'New page for "%s"' % c['target']))
    a('')
    a('Generated %s by seo/opportunities.py. Search volumes and scores are estimates.' % today)
    if ages:
        a('')
        a('## Age of the evidence')
        a('')
        for source, freshness in ages.items():
            a('- %s, %s' % (source, freshness))
    a('')
    a('## The job')
    a('')
    a('- **Action**: %s' % c['action'])
    a('- **Target term**: %s' % c['target'])
    if page:
        a('- **Page**: `%s`' % page)
    a('- **Why**: %s' % c['why'])
    a('- **Cluster score**: %s, from %s monthly searches across %d terms'
      % (c['score'], c['volume'], len(c['terms'])))
    if c['rivals']:
        a('- **Held by**: %s' % ', '.join(c['rivals']))
    a('')
    cleared = {m['keyword'].casefold() for m in c['members']
               if (m.get('safe_to_target') or 0) >= SAFE_ENOUGH}
    spelling = {m['keyword'].casefold(): m['keyword'] for m in c['members']}
    misses = near_misses(page, snapshot, cleared)
    if misses:
        a('## Queries for this page in Search Console')
        a('')
        a('Check whether the page already answers these searches. Impressions alone '
          'cannot tell you whether the copy needs work.')
        a('')
        a('| search | position | impressions | clicks |')
        a('| --- | --- | --- | --- |')
        for m in misses:
            a('| %s | %.1f | %d | %d |' % (spelling[m['query'].casefold()], m['position'], m['impressions'], m['clicks']))
        a('')

    a('## The market terms this cluster covers')
    a('')
    a('| term | volume | difficulty |')
    a('| --- | --- | --- |')
    for m in c['members']:
        a('| %s | %s | %s |' % (m['keyword'], m['volume'] or '-', m['difficulty']))
    a('')
    if c['constraint']:
        a('## The constraint on this subject')
        a('')
        a(c['constraint'])
        a('')
    audience, review = search_review.audience(page or '/learn/')
    a('## Reader and outcome')
    a('')
    a(audience + '. ' + review)
    a('Answer the main question first. Where a comparison helps, show the differences '
      'in one table or worked example. Link to a useful next step while the reader is comparing.')
    a('Record the release and confirmed recrawl. Review the next complete 28 days against '
      'the preceding baseline at similar positions. Compare organic sessions, catalogue '
      'clicks, successful product interest events and signups separately. Keep conversion '
      'data private. No recorded data means unknown.')
    a('')
    a('## What the page must carry')
    a('')
    a('- **A photograph**, eager loaded, served through the Vercel optimiser. '
      'Add the key to `PHOTO` in `gen/guides.py` for a new guide.')
    a('- **One featured product or tool**, not a grid. %s'
      % ('Already set: `%s`.' % known if known else
         'Add an entry to `FEATURED` in `gen/feature.py` or the build fails.'))
    a('- **An email sign-up**, from `gen/capture.py`, with the interest tag set so '
      'the contact can be segmented later.')
    a('- **Inbound links from at least two pages that already rank.** Run '
      '`python seo/internal_links.py --dry-run` and review the candidates for relevance.')
    a('- **Australian spelling, no em dashes, no emoji.**')
    a('')
    a('## The house rules that apply to every page')
    a('')
    a('- Consumables only. Never imply this business supplies a peptide, a hormone '
      'or any prescription medicine.')
    a('- Technique described through the equipment: gauge, length, angle. Never a '
      'dose, never a site for a named drug, never a frequency.')
    a('- The directions that came with the medicine and the prescriber come first, '
      'and are said to come first.')
    a('- No therapeutic outcome claims.')
    a('')
    a('## Before it goes live')
    a('')
    a('1. Run the full build and checks in `.github/workflows/daily-seo.yml`.')
    a('2. Record sources for factual claims. Give an independent reviewer the rendered '
      'copy of each changed page, including its title, description and FAQs, and '
      'the eleven questions in `seo/copy-review.md`.')
    a('3. Hold publication for any finding or uncertainty. Revise and repeat the review '
      'until every answer passes. Record the result and page count in `seo/evergreen-plan.md`.')
    a('')
    return '\n'.join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--write', action='store_true',
                    help='write seo/queue.json and today the brief')
    ap.add_argument('--top', type=int, default=12, help='how many clusters to print')
    args = ap.parse_args()

    keywords = read(KEYWORDS)
    gaps = read(GAPS)
    weights = read(WEIGHTS)
    triage = read(TRIAGE)
    snapshot = performance.decision_snapshot()
    stamps = read(LASTMOD, {}) or {}
    inspections = read(INSPECTIONS, {}) or {}

    import internal_links
    pages = internal_links.load()

    today = datetime.date.today().isoformat()
    discovery = search_review.discovery(snapshot, keywords, stamps, inspections, today, recrawl_hold)
    public = os.getenv('GITHUB_ACTIONS') == 'true'
    if public:
        print('Private discovery review available via seo/search_review.py.')
    else:
        search_review.print_review(discovery)
    # The gaps file has its own vintage. The weekly SERP refresh is not
    # proof that these competitor assessments have been regenerated.
    try:
        gap_age = datetime.date.today() - datetime.date.fromisoformat((gaps or {})['pulled'])
        current_gaps = gaps if 0 <= gap_age.days <= 28 else None
    except (KeyError, ValueError, TypeError):
        current_gaps = None
    if not current_gaps:
        print('Competitor assessments missing or older than 28 days. No ranking bonus.')
    print('Using %s Search Console data.' %
          ('this run’s' if os.getenv(performance.HANDOFF) else 'saved'))
    seen = measured(snapshot)
    rows = score_rows(keywords, current_gaps, weights, seen, pages)
    apply_triage(rows, triage)   # may rescore, so cluster afterwards
    clusters = cluster(rows)

    print('%d keywords, %d clusters. Inputs present: %s\n'
          % (len(rows), len(clusters),
             ', '.join(n for n, v in [('keywords', keywords), ('competitor gaps', gaps),
                                      ('weights', weights), ('triage', triage),
                                      ('search console', snapshot)] if v) or 'none'))

    ages = data_ages(today, keywords, gaps, weights, snapshot, inspections)
    for source, freshness in ages.items():
        print('  %s, %s' % (source, freshness))

    print('\n%-9s %8s %7s %-34s %s' % ('action', 'score', 'volume', 'target', 'cluster'))
    led = ledger()
    recent = on_cooldown(led, today)
    open_briefs = still_open(led)
    actionable, blocked, checks = prioritise(
        clusters, recent, open_briefs, stamps, inspections, today, snapshot)
    # This control file is committed by Actions. Never serialise the full
    # ranking, analytics, observed queries, private report or page metrics.
    queue = {'date': today, 'evidence': ages,
             'inspections_needed': [dict(page=i['page'], reason=i['reason']) for i in checks],
             'actionable': [c['key'] for c in actionable]}
    for c in ([] if public else clusters[:args.top]):
        ok = c in actionable
        print('%-9s %8.1f %7d %-34s %s%s'
              % (c['action'], c['score'], c['volume'], c['target'][:34],
                 c['key'], '' if ok else '  (held)'))

    if checks:
        print('\nInspect these URLs in Search Console before considering edits. '
              'Record the last crawl in seo/url-inspections.json.')
        for item in checks[:args.top]:
            print('  %(page)s  %(reason)s' % item)

    if open_briefs:
        print('\n%d brief%s outstanding, written and never carried out:'
              % (len(open_briefs), '' if len(open_briefs) == 1 else 's'))
        for key, e in sorted(open_briefs.items(), key=lambda kv: kv[1]['date']):
            print('  %-11s %-34s %s' % (e['date'], e['target'][:34], e['brief']))

    if blocked:
        resting = [b for b in blocked if b[0]['key'] in recent]
        print('\n%d cluster%s held back%s:'
              % (len(blocked), '' if len(blocked) == 1 else 's',
                 (', %d of them resting after a recent brief' % len(resting))
                 if resting else ''))
        for c, reason in ([] if public else blocked[:8]):
            print('  %-34s %s' % (c['target'][:34], reason))

    if not actionable:
        # This used to assert that the cause was an unrun safety triage. That was
        # a guess, it was printed whatever the real reason, and it was wrong on
        # every day it mattered. Count the reasons instead and name the largest.
        kinds = {}
        for c, reason in blocked:
            if c['key'].startswith('hold:'):
                k = 'an unavailable variant or a destination needing review'
            elif 'still outstanding' in reason:
                k = 'a brief already written and never carried out'
            elif 'URL inspection needed' in reason:
                k = 'a page awaiting inspection or a confirmed recrawl'
            elif 'no impressions' in reason:
                k = 'a page without impressions in this snapshot'
            elif 'not something the catalogue sells' in reason:
                k = 'a term the catalogue does not stock'
            elif 'recorded safety judgement' in reason:
                k = 'a term the safety triage has not judged yet'
            else:
                k = 'other'
            kinds[k] = kinds.get(k, 0) + 1
        print('\nNothing is ready to write, and that is a finding rather than a '
              'failure. %d cluster%s held back:'
              % (len(blocked), ' is' if len(blocked) == 1 else 's are'))
        for k, n in sorted(kinds.items(), key=lambda kv: -kv[1]):
            print('  %3d  %s' % (n, k))
        if args.write:
            QUEUE.write_text(json.dumps(queue, indent=1) + '\n', encoding='utf-8')
        return 0

    job = actionable[0]
    print('\n== Today\'s job ==\n')
    print('%s: %s' % (job['action'].upper(), job['target']))
    if not public:
        print('%s' % job['why'])
    if job['constraint']:
        print('\nConstraint: %s' % job['constraint'])

    if args.write:
        BRIEFS.mkdir(exist_ok=True)
        slug = re.sub(r'[^a-z0-9]+', '-', job['target'].lower()).strip('-')
        out = BRIEFS / ('%s-%s.md' % (today, slug))
        public_job = dict(job, why='Eligible after catalogue, safety, availability and overlap checks.')
        out.write_text(brief(public_job, today, None, ages), encoding='utf-8')
        queue.update({'job': job['key'], 'brief': str(out.relative_to(ROOT))})
        QUEUE.write_text(json.dumps(queue, indent=1) + '\n', encoding='utf-8')
        led['entries'] = ([{'date': today, 'cluster': job['key'],
                            'target': job['target'], 'action': job['action'],
                            'page': job['page'],
                            'brief': str(out.relative_to(ROOT)),
                            # What the page looked like when this was written. The
                            # brief counts as done when this stops matching.
                            'page_hash': page_hash(job['page']),
                            'prose_hash': prose_hash(job['page']),
                            'score_when_chosen': job['score']}]
                          + led.get('entries', []))[:400]
        LEDGER.write_text(json.dumps(led, indent=1) + '\n', encoding='utf-8')
        print('\nBrief written to %s' % out.relative_to(ROOT))
        print('Queue written to %s' % QUEUE.relative_to(ROOT))
        print('Logged in %s, so it will not be briefed again for %d days'
              % (LEDGER.relative_to(ROOT), COOLDOWN))
    return 0


if __name__ == '__main__':
    sys.exit(main())
