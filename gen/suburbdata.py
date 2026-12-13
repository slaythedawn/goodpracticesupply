"""Build gen/data/suburbs.json: which council each suburb and postcode is in.

Not part of the build. Run by hand when the Bureau of Statistics publishes new
boundaries:

    python3 -I gen/suburbdata.py <asgs2021correspondences.zip> <australian_postcodes.csv>

Two sources, and why there are two.

The council comes from the Australian Bureau of Statistics correspondence files
(ASGS Edition 3, "ASGS Geographic Correspondences (2021) Edition 3" on
data.gov.au, Creative Commons Attribution 4.0): CG_LOCALITY_2025_LGA_2025 for
suburbs and CG_POSTCODE_2024_LGA_2024 for postcodes. They give the share of
each suburb that falls in each council, so a suburb that straddles a boundary is
shown under both.

The postcode beside each suburb comes from the community postcode list at
github.com/matthewproctor/australianpostcodes, and only that column is used.
That list also carries a council for every suburb, and it is wrong for about a
third of them, because it gives every suburb in a postcode the same council:
Maroubra, Kingsford and Malabar under Bayside, Chatswood under Ryde, Glenelg
under West Torrens. It was tested on 8 December 2026 and its council column is
never read here.

A share under 3 per cent is dropped. It is a sliver of parkland or a road
reserve, and telling somebody in Epping that they might be in Hornsby because
0.1 per cent of the suburb is would be worse than not saying it.
"""

import csv
import glob
import io
import json
import os
import re
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
STATE_OF = {'1': 'NSW', '2': 'VIC', '3': 'QLD', '4': 'SA', '5': 'WA', '6': 'TAS', '7': 'NT', '8': 'ACT'}
FILES = {'sharps-sydney.json': 'sharps-disposal-sydney',
         'sharps-melbourne.json': 'sharps-disposal-melbourne',
         'sharps-south-east-queensland.json': 'sharps-disposal-brisbane',
         'sharps-perth.json': 'sharps-disposal-perth',
         'sharps-adelaide.json': 'sharps-disposal-adelaide',
         'sharps-hobart.json': 'sharps-disposal-hobart',
         'sharps-newcastle.json': 'sharps-disposal-newcastle',
         'sharps-geelong.json': 'sharps-disposal-geelong',
         'sharps-darwin.json': 'sharps-disposal-darwin'}
MIN_SHARE = 0.03


def norm(name):
    name = re.sub(r'\(.*?\)', '', name.lower())
    name = re.sub(r'\b(city|council|of|the|shire|town|municipality|regional|rural|district)\b', '', name)
    return re.sub(r'[^a-z]', '', name)


def main(zip_path, postcode_csv):
    ours = {}                                     # (state, normalised name) -> index
    councils = []
    for fname, region in sorted(FILES.items()):
        d = json.load(io.open(os.path.join(HERE, 'data', fname), encoding='utf-8'))
        for c in d['councils']:
            ours[(d['state'], norm(c['council']))] = len(councils)
            councils.append([d['state'], c['council'], region, c['slug']])

    z = zipfile.ZipFile(zip_path)

    def table(name):
        return list(csv.DictReader(io.StringIO(z.read(name).decode('utf-8-sig'))))

    def council_of(code, name):
        state = STATE_OF.get(code[:1], '')
        return state, ours.get((state, norm(name)))

    # Suburbs. One row in the file per suburb and council it touches.
    by_loc = {}
    for r in table('CG_LOCALITY_2025_LGA_2025.csv'):
        try:
            share = float(r['RATIO_FROM_TO'])
        except ValueError:
            continue
        if share < MIN_SHARE or not r['LGA_CODE_2025'].strip():
            continue
        state, idx = council_of(r['LGA_CODE_2025'], r['LGA_NAME_2025'])
        by_loc.setdefault((r['LOCALITY_PID'], r['LOCALITY_NAME'], state), []).append(
            (share, idx, re.sub(r'\s*\(.*?\)', '', r['LGA_NAME_2025'])))

    pcs = {}
    for r in csv.DictReader(io.open(postcode_csv, encoding='utf-8-sig')):
        if r['type'] not in ('Delivery Area', ''):
            continue
        pcs.setdefault((r['state'], r['locality'].strip().upper()), set()).add(r['postcode'])

    # Two suburbs in one state can share a name (Newtown in Ipswich and Newtown
    # in Toowoomba), and the postcode list knows them only by name. So a postcode
    # is kept for a suburb only if the Bureau's own table puts part of that
    # postcode in one of the suburb's councils.
    pc_councils = {}
    for r in table('CG_POSTCODE_2024_LGA_2024.csv'):
        if r['LGA_CODE_2024'].strip():
            pc_councils.setdefault(r['POSTCODE'], set()).add(
                (STATE_OF.get(r['LGA_CODE_2024'][:1], ''), norm(r['LGA_NAME_2024'])))

    seen = set(i for i in range(len(councils)))
    matched = set()
    localities = []
    for (pid, name, state), parts in by_loc.items():
        if not any(idx is not None for _, idx, _ in parts):
            continue
        parts.sort(key=lambda p: -p[0])
        where = []
        for share, idx, lga in parts:
            if idx is not None:
                matched.add(idx)
            where.append([idx if idx is not None else lga, int(round(share * 100))])
        mine = set((state, norm(lga)) for _, _, lga in parts)
        codes = sorted(pcs.get((state, name.upper()), []))
        fits = [pc for pc in codes if pc_councils.get(pc, set()) & mine]
        localities.append([name, state, fits or codes, where])
    localities.sort(key=lambda r: (r[0], r[1]))

    postcodes = {}
    for r in table('CG_POSTCODE_2024_LGA_2024.csv'):
        try:
            share = float(r['RATIO_FROM_TO'])
        except ValueError:
            continue
        if share < MIN_SHARE or not r['LGA_CODE_2024'].strip():
            continue
        state, idx = council_of(r['LGA_CODE_2024'], r['LGA_NAME_2024'])
        postcodes.setdefault(r['POSTCODE'], []).append(
            (share, idx if idx is not None else re.sub(r'\s*\(.*?\)', '', r['LGA_NAME_2024'])))
    postcodes = {pc: [[w, int(round(s * 100))] for s, w in sorted(v, key=lambda p: -p[0])]
                 for pc, v in sorted(postcodes.items())
                 if any(isinstance(w, int) for _, w in v)}

    missing = [councils[i][:2] for i in sorted(seen - matched)]
    out = {
        'source': 'Australian Bureau of Statistics, ASGS Edition 3 correspondences '
                  '(localities 2025 to local government areas 2025, postcodes 2024 to local '
                  'government areas 2024), Creative Commons Attribution 4.0. Postcodes beside '
                  'suburb names from the community list at github.com/matthewproctor/australianpostcodes.',
        'min_share': MIN_SHARE,
        'councils': councils,
        'localities': localities,
        'postcodes': postcodes,
    }
    io.open(os.path.join(HERE, 'data', 'suburbs.json'), 'w', encoding='utf-8').write(
        json.dumps(out, ensure_ascii=False, separators=(',', ':')) + '\n')
    print('%d councils, %d suburbs, %d postcodes' % (len(councils), len(localities), len(postcodes)))
    print('councils with no suburb matched:', missing)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
