"""Extract the cost, supply, hazard and radioactivity sources Alin uses into data/sources/.

    python tools/extract_sources.py USGS_CSV ANNEX_VI_XLSX

USGS_CSV       MCS2026_Commodities_Data.csv from the USGS Mineral Commodity Summaries 2026
               data release, doi:10.5066/P1WKQ63T (public domain, CC0)
ANNEX_VI_XLSX  ECHA's unofficial table of Annex VI to CLP, ATP23, used to find the entries; the
               binding text is Table 3 of Annex VI to Regulation (EC) 1272/2008 as amended, and
               only the entries with the classes Alin flags are written out

Also reads isotope and crustal-abundance data from the mendeleev package (pip install
mendeleev), which takes them from NUBASE2020 (Kondev et al., Chin. Phys. C 45, 030001, 2021)
and the CRC Handbook of Chemistry and Physics, 95th edition (Haynes, 2014).

Writes:
  data/sources/usgs_mcs2026_prices.csv       the price rows used
  data/sources/usgs_mcs2026_production.csv   the world production rows used
  data/sources/clp_annex_vi_atp23.csv        every Annex VI entry with a category 1 CMR or
                                             category 1-2 acute toxicity class for an element
                                             Alin lists (index number, name and classes, which are
                                             the text of Annex VI), with the ions it is applied to,
                                             if any, how far it reaches, and why
  data/sources/elements_nubase_crc.csv       per element: natural radioisotopes, specific
                                             activity, whether any isotope is stable, crustal
                                             abundance
"""
import csv
import math
import re
import sys
from pathlib import Path

import openpyxl
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data' / 'sources'
sys.path.insert(0, str(ROOT / 'tools'))
from flag_sources import PRICE, PRODUCTION, CLP_USE, CLP_SKIP, CLP_DEFAULT_SKIP  # noqa: E402


def usgs(path):
    d = pd.read_csv(path, encoding='cp1252', low_memory=False, dtype=str)
    d['Year'] = d['Year'].str.strip()
    keep = []
    for el, p in PRICE.items():
        r = d[(d['MCS chapter'] == p['chapter']) & (d['Statistics'] == 'Price')
              & d['Statistics_detail'].str.contains(p['detail'], regex=False, na=False)]
        dets = r['Statistics_detail'].unique()
        assert len(dets) == 1, (el, p['detail'], dets)
        r = r.assign(element=el)
        keep.append(r)
    pr = pd.concat(keep)
    pr.to_csv(OUT / 'usgs_mcs2026_prices.csv', index=False, encoding='utf-8')
    keep = []
    for key, p in PRODUCTION.items():
        r = d[(d['MCS chapter'] == p['chapter']) & (d['Statistics'] == 'Production')
              & d['Section'].str.startswith('World', na=False)
              & (d['Statistics_detail'] == p['detail'])]
        assert len(r), (key, p)
        keep.append(r.assign(series=key))
    cols = ['MCS chapter', 'Section', 'Statistics_detail', 'Country', 'Unit', 'Year', 'Value', 'series']
    pd.concat(keep)[cols].to_csv(OUT / 'usgs_mcs2026_production.csv', index=False, encoding='utf-8')
    return len(pr)


HZ = re.compile(r'(Carc\. 1[AB]|Muta\. 1[AB]|Repr\. 1[AB]|Acute Tox\. [12])\b')


def clp(path, symbols):
    wb = openpyxl.load_workbook(path, read_only=True)
    rows = list(wb['ATP23'].iter_rows(values_only=True))
    hdr = list(rows[2])
    out = []
    for r in rows[3:]:
        if not r[0]:
            continue
        e = dict(zip(hdr, r))
        idx = str(e['Index No'])
        z = int(idx[:3])
        if z not in symbols:
            continue
        cls = e['Hazard Class and Category Code(s)'] or ''
        hcodes = (e['Classification Hazard Statement Code(s)'] or '').split()
        hz = sorted(set(HZ.findall(cls)))
        if not hz:
            continue
        use = CLP_USE.get(idx)
        skip = CLP_SKIP.get(idx) or (None if use else CLP_DEFAULT_SKIP.get(idx[:3]))
        assert bool(use) != bool(skip), ('every flagged entry must be used or skipped, with a reason', idx, e['Chemical Name'])
        name = re.sub(r'\s*;?\s*\[\d+\]\s*', '; ', ' '.join(str(e['Chemical Name']).split())).strip('; ').replace('; ;', ';')
        applies = str(e['In application'])[:10]
        out.append(dict(index_no=idx, element=symbols[z], chemical_name=name,
                        hazard_classes='; '.join(' '.join(x.split()) for x in cls.split('\n') if x.strip()),
                        hazard_statements=' '.join(hcodes), applies_from=applies, atp=e['ATP'],
                        ions=' '.join(use['ions']) if use else '',
                        classes_used=' '.join(use.get('classes', [])) if use else '',
                        scope=use['scope'] if use else '',
                        reason=use['why'] if use else skip))
    missing = set(CLP_USE) - {o['index_no'] for o in out}
    assert not missing, ('curated entries not found in the table', missing)
    with open(OUT / 'clp_annex_vi_atp23.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    return len(out), sum(1 for o in out if o['ions'])


UNIT_S = {'Gyear': 1e9, 'Tyear': 1e12, 'Pyear': 1e15, 'Eyear': 1e18, 'Zyear': 1e21, 'Yyear': 1e24,
          'Myear': 1e6, 'kyear': 1e3, 'year': 1}
YEAR = 31556926.0   # s, as in NUBASE2020
NA = 6.02214076e23


def elements():
    from mendeleev import element
    rows = []
    for z in range(1, 104):
        e = element(z)
        nat = [i for i in e.isotopes if i.abundance]
        stable = [i for i in nat if i.half_life is None]
        radio = [i for i in nat if i.half_life is not None]
        act = 0.0
        parts = []
        longest = 0.0
        for i in radio:
            longest = max(longest, i.half_life * UNIT_S[i.half_life_unit])
            t = i.half_life * UNIT_S[i.half_life_unit] * YEAR
            a = math.log(2) / t * NA * (i.abundance / 100) / e.atomic_weight
            act += a
            parts.append(f'{e.symbol}-{i.mass_number} {i.abundance:g}%, {i.half_life:g} {i.half_life_unit}')
        rows.append(dict(z=z, symbol=e.symbol, has_stable_isotope=bool(stable), natural_radioisotopes='; '.join(parts),
                         specific_activity_bq_per_g=f'{act:.3g}' if radio else '',
                         longest_natural_half_life_years=f'{longest:.3g}' if radio else '',
                         abundance_crust_mg_per_kg='' if e.abundance_crust is None else f'{e.abundance_crust:g}',
                         atomic_weight=f'{e.atomic_weight:.5f}'))
    with open(OUT / 'elements_nubase_crc.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    return {r['z']: r['symbol'] for r in rows}


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    sym = elements()
    print('prices', usgs(sys.argv[1]))
    print('CLP entries, used', clp(sys.argv[2], sym))
