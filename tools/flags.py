"""Build Alin's cost, supply, hazard and radioactivity flags from data/sources/.

    python tools/flags.py          (build.py also calls build())

Writes data/alin-flags.json:
  el[symbol]  price (USD per kg of the element, with basis), supply concentration (HHI),
              UK and EU critical lists, crustal abundance, radioactivity
  ion[key]    hazard flags for that ion: CLP Annex VI (carcinogen, mutagen, reprotoxic,
              fatal acute toxicity), IARC Groups 1 and 2A, RoHS
Sources and the choices behind them are in tools/flag_sources.py.
"""
import csv
import json
import math
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'data' / 'sources'
import sys
sys.path.insert(0, str(ROOT / 'tools'))
from flag_sources import PRICE, PRODUCTION, UK_2024, EU_2024, IARC, ROHS, HHI_PROXY, HHI_NONE  # noqa: E402

LB = 2.20462262
UNIT = {'cents per pound': LB / 100, 'dollars per pound': LB, 'dollars per kilogram': 1.0,
        'dollars per metric ton': 1e-3, 'dollars per ton': 1e-3, 'dollars per short ton': 1 / 907.18474,
        'dollars per troy ounce': 32.1507466, 'dollars per gram': 1e3, 'dollars per 50 grams': 20.0, 'dollars per 10-grams': 100.0}
WEAK = 0.1   # Bq/g: natural specific activity above which an element with stable isotopes is flagged


def num(v):
    v = (v or '').replace(',', '').strip()
    try:
        return float(v)
    except ValueError:
        return None


def rows(name):
    with open(SRC / name, encoding='utf-8') as f:
        return list(csv.DictReader(f))


def elements():
    return {r['symbol']: r for r in rows('elements_nubase_crc.csv')}


def mass_fraction(formula, el, E):
    parts = re.findall(r'([A-Z][a-z]?)(\d*)', formula)
    tot = sum(float(E[s]['atomic_weight']) * (int(n) if n else 1) for s, n in parts)
    mine = sum(float(E[s]['atomic_weight']) * (int(n) if n else 1) for s, n in parts if s == el)
    return mine / tot


def prices(E):
    by = defaultdict(list)
    for r in rows('usgs_mcs2026_prices.csv'):
        by[r['element']].append(r)
    out = {}
    for el, p in PRICE.items():
        rs = {r['Year']: r for r in by[el]}
        year = '2025' if num(rs.get('2025', {}).get('Value')) is not None else '2024'
        r = rs[year]
        v = num(r['Value'])
        unit = r['Unit'].strip()
        if p.get('per_mtu'):
            per_kg, as_traded = v / 10, f'{v:g} USD per tonne unit (10 kg) of contained Mn'
        elif p.get('per_mtu_wo3'):
            per_kg, as_traded = v / 7.93, f'{v:g} USD per dry tonne unit of WO3, which holds 7.93 kg of W'
        else:
            per_kg = v * UNIT[unit]
            words = unit.replace('dollars', 'USD').replace('cents', 'US cents').replace('metric ton', 'tonne').replace('10-grams', '10 g').replace('50 grams', '50 g')
            as_traded = '' if unit == 'dollars per kilogram' else f'{v:,.0f} {words}' if v >= 1000 else f'{v:g} {words}'
        el_kg = per_kg
        if p.get('formula'):
            el_kg = per_kg / mass_fraction(p['formula'], el, E)
        out[el] = dict(usd_kg=round(el_kg, 4 if el_kg < 1 else 2), basis=p['basis'], year=int(year),
                       as_traded=as_traded, gross=bool(p.get('gross')), lab=bool(p.get('lab')),
                       series=r['Statistics_detail'], chapter=r['MCS chapter'].title())
    return out


def hhi():
    """USGS marks zero as an em dash, withheld figures as W and unavailable ones as NA. Zeros count
    as zero; W and NA are left out of the total and named."""
    by = defaultdict(list)
    for r in rows('usgs_mcs2026_production.csv'):
        if r['Year'] == '2025':
            by[r['series']].append(r)
    out = {}
    for key, p in PRODUCTION.items():
        vals, withheld, na = [], [], []
        for r in by[key]:
            c, raw = r['Country'].strip(), (r['Value'] or '').strip()
            v = num(raw)
            if v is None and raw in ('\u2014', '-', '\u2013', '0'):
                v = 0.0
            if v is None:
                (withheld if raw == 'W' else na).append(c)
                continue
            vals.append((c, v))
        total = sum(v for _, v in vals)
        named = [(c, v) for c, v in vals if c != 'Other countries' and v > 0]
        if not total or len(named) < 2:
            continue
        sh = sorted(((c, 100 * v / total) for c, v in named), key=lambda x: -x[1])
        h = sum(x * x for _, x in sh)
        for el in p['elements']:
            out[el] = dict(hhi=round(h), top=sh[0][0], top_share=round(sh[0][1]), year=2025, series=key,
                           n_countries=len(named), withheld=sorted(withheld), na=sorted(na),
                           other_share=round(100 * sum(v for c, v in vals if c == 'Other countries') / total),
                           **({'proxy': HHI_PROXY[el]} if el in HHI_PROXY else {}))
    return out


UNIT_Y = {'Gyear': 1e9, 'Tyear': 1e12, 'Pyear': 1e15, 'Eyear': 1e18, 'Zyear': 1e21, 'Yyear': 1e24, 'Myear': 1e6, 'kyear': 1e3, 'year': 1}


def radio(E):
    """0: nothing to note; 1: stable isotopes plus natural radioisotopes giving at least WEAK Bq/g;
    2: no stable isotope (Bi, whose only isotope has a half-life of 2e19 years, counts as stable).
    iso: [symbol, mass number, % of the element, half-life in years, share of the activity]."""
    out = {}
    for s, r in E.items():
        act = num(r['specific_activity_bq_per_g']) or 0.0
        longest = num(r['longest_natural_half_life_years']) or 0.0
        stable = r['has_stable_isotope'] == 'True' or longest > 1e18
        iso = []
        for part in filter(None, r['natural_radioisotopes'].split('; ')):
            m = re.match(r'(\w+)-(\d+) ([\d.]+)%, ([\d.]+) (\w+)', part)
            sym, a, ab, t, u = m.groups()
            iso.append([sym, int(a), float(ab), float(t) * UNIT_Y[u]])
        aw = float(r['atomic_weight'])
        for x in iso:
            x.append(round(math.log(2) / (x[3] * 31556926.0) * 6.02214076e23 * x[2] / 100 / aw / act, 3) if act else 0)
        if not stable:
            primordial = longest > 1e8
            top = max(iso, key=lambda x: x[3]) if iso else None
            out[s] = dict(level=2, natural=primordial, iso=[top[:4]] if primordial else [])
        elif act >= WEAK:
            out[s] = dict(level=1, act=round(act, 3 if act < 1 else 1), iso=[x for x in iso if x[4] >= 0.1])
        elif iso:
            out[s] = dict(level=0, act=act, iso=iso)
    return out


CLASS = {'carc': r'Carc\. (1[AB])', 'muta': r'Muta\. (1[AB])', 'repr': r'Repr\. (1[AB])'}
ROUTE = {'H300': 'swallowed', 'H310': 'in contact with skin', 'H330': 'inhaled'}


SCOPE_RANK = {'group': 0, 'oxide': 1, 'compound': 2}


def clp():
    out = defaultdict(lambda: defaultdict(lambda: dict(cat=None, entries=[], scope='compound')))
    for r in rows('clp_annex_vi_atp23.csv'):
        if not r['ions']:
            continue
        used = r['classes_used'].split()
        for ion in r['ions'].split():
            for c in used:
                if c == 'acute':
                    routes = [ROUTE[h] for h in r['hazard_statements'].split() if h in ROUTE]
                    if not routes:
                        continue
                    f = out[ion]['acute']
                    f['routes'] = sorted(set(f.get('routes', []) + routes), key=list(ROUTE.values()).index)
                else:
                    m = re.findall(CLASS[c], r['hazard_classes'])
                    if not m:
                        continue
                    f = out[ion][c]
                    cat = min(m)   # 1A ranks above 1B
                    f['cat'] = cat if f['cat'] is None else min(f['cat'], cat)
                if SCOPE_RANK[r['scope']] < SCOPE_RANK[f['scope']]:
                    f['scope'] = r['scope']
                f['entries'].append([r['index_no'], r['chemical_name'], r['applies_from'], r['scope']])
    for v in out.values():
        for f in v.values():   # group entries first, then oxides, then single compounds
            f['entries'].sort(key=lambda t: SCOPE_RANK[t[3]])
    return {k: dict(v) for k, v in out.items()}


def build():
    E = elements()
    P, H, R = prices(E), hhi(), radio(E)
    el = {}
    for s, r in E.items():
        rec = {}
        if s in P:
            rec['price'] = P[s]
        if s in H:
            rec['hhi'] = H[s]
        elif s in HHI_NONE:
            rec['hhi_none'] = HHI_NONE[s]
        if s in UK_2024:
            rec['uk'] = UK_2024[s]
        if s in EU_2024:
            rec['eu'] = EU_2024[s]
        if r['abundance_crust_mg_per_kg']:
            rec['abund'] = num(r['abundance_crust_mg_per_kg'])
        if r['atomic_weight']:   # standard atomic weight; for elements with no stable isotope, the mass of the longest-lived one
            rec['aw'] = round(float(r['atomic_weight']), 5)
        if s in R:
            rec['radio'] = R[s]
        if rec:
            el[s] = rec
    ion = defaultdict(dict)
    for k, f in clp().items():
        ion[k]['clp'] = f
    for keys, grp, agent, ref, *scope in IARC:
        for k in keys:
            ion[k]['iarc'] = dict(group=grp, agent=agent, ref=ref, scope=scope[0] if scope else 'group')
    for k, what in ROHS.items():
        ion[k]['rohs'] = what
    out = dict(el=el, ion=dict(ion), meta=dict(weak_bq_per_g=WEAK))
    (ROOT / 'data' / 'alin-flags.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    return out


if __name__ == '__main__':
    o = build()
    print(len(o['el']), 'elements;', len(o['ion']), 'ions with hazard flags')
