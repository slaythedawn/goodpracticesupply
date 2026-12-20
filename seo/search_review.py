"""Daily discovery and a separate, read-only organic landing page review.

Only counts for already public paths leave the daily job. Untracked searches
are a reason to inspect a page, never an invitation to publish those words.
"""
from collections import Counter, defaultdict
from datetime import date
import os

import performance


def audience(path):
    if path.startswith('/directory'):
        return 'People looking for a local service', 'Verify the source link and the route to the council.'
    if path.startswith('/shop/'):
        return 'People comparing supplies', 'Compare specifications, sourcing status and the interest form.'
    if path.startswith('/learn/') or path.startswith('/tools/') or path == '/gauge-finder':
        return 'People checking a label or comparing equipment', 'Check the short answer and the route to a relevant product or tool.'
    return 'People assembling a supply list', 'Check the route from the list to proposed products.'


def discovery(snapshot, keywords, stamps, inspections, today, recrawl_hold):
    known = {r['keyword'].casefold() for r in keywords['keywords']}
    seen, extra, demand = set(), set(), defaultdict(Counter)
    for row in performance.tidy(snapshot):
        query, path = row['query'].casefold(), row['path']
        seen.add(query)
        if query in known:
            continue
        extra.add(query)
        # No free-form URLs, parameters or searches in the review.
        if path not in stamps or not (path.startswith(('/shop/', '/learn/', '/directory/', '/tools/', '/for/'))
                                      or path in ('/directory', '/gauge-finder', '/shop')):
            continue
        if 4 <= row['position'] <= 20 and row['clicks'] == 0 and row['impressions'] >= 5:
            demand[path]['queries'] += 1
            demand[path]['impressions'] += row['impressions']
    pages = []
    for path, counts in demand.items():
        hold = recrawl_hold(path, stamps, inspections, today)
        if not hold and snapshot['start'] <= inspections['pages'][path]:
            hold = 'wait for a full reporting window after the confirmed crawl'
        if not hold and (date.fromisoformat(today) - date.fromisoformat(snapshot['end'])).days > 7:
            hold = 'refresh Search Console first'
        pages.append(dict(counts, page=path, hold=hold, next_step='Review queries privately and run safety triage.'))
    pages.sort(key=lambda p: (bool(p['hold']), -p['impressions'], p['page']))
    return {'distinct_queries': len(seen), 'outside_tracked_list': len(extra),
            'review_rows': sum(p['queries'] for p in pages), 'pages': pages}


def print_review(report, limit=10):
    print('\nDiscovery review only. %d of %d distinct searches outside the tracked list.'
          % (report['outside_tracked_list'], report['distinct_queries']))
    print('%d page and query combinations at positions 4 to 20 with at least five impressions and no clicks.'
          % report['review_rows'])
    for row in report['pages'][:limit]:
        print('  %4d impressions  %s  %s' %
              (row['impressions'], row['page'], row['hold'] or row['next_step']))


def private_review():
    """Look at session outcomes privately. No new tracking, no public reports."""
    if os.getenv('CI') or os.getenv('GITHUB_ACTIONS'):
        raise SystemExit('Run this review privately outside CI.')
    import opportunities as jobs
    from organic_metrics import read_outcomes
    if os.getenv('GSC_SERVICE_ACCOUNT_JSON'):
        try:
            data = performance.fetch_live()
            data['pulled'] = date.today().isoformat()
            performance._validate(data, live=True)
        except Exception:
            raise SystemExit('Live Search Console data unavailable.') from None
        source = 'live'
    else:
        data, source = performance.decision_snapshot(), 'saved'
    stamps = jobs.read(jobs.LASTMOD)
    inspections = jobs.read(jobs.INSPECTIONS)
    today = date.today().isoformat()
    review = discovery(data, jobs.read(jobs.KEYWORDS), stamps, inspections, today, jobs.recrawl_hold)
    print('Search Console (%s) %s to %s.' % (source, data['start'], data['end']))
    print_review(review)
    paths = {p for p in stamps if p.startswith(('/shop/', '/for/', '/learn/', '/directory/', '/tools/'))
             or p in ('/', '/shop', '/learn', '/directory', '/gauge-finder')}
    status, events = read_outcomes(data['start'], data['end'], paths)
    if status != 'available':
        print('Organic landing page outcomes unavailable. No conversion priority inferred.')
        return
    print('\nGA4 Organic Search. Counts are events in sessions starting on each page.')
    print('Sessions | Interest | Signups | Catalogue clicks | Landing page')
    def priority(p):
        row = events[p]
        return (-row['product_interest'], -row['sign_up'], -row['catalogue_click'], -row['sessions'], p)
    for path in sorted(events, key=priority)[:10]:
        row = events[path]
        print('%8d | %8d | %7d | %16d | %s' % (row['sessions'], row['product_interest'],
              row['sign_up'], row['catalogue_click'], path))
        hold = jobs.recrawl_hold(path, stamps, inspections, today)
        if not hold and data['start'] <= inspections['pages'][path]:
            hold = 'wait for the first complete window after the crawl'
        print('  ' + (hold or audience(path)[1]))


if __name__ == '__main__':
    private_review()
