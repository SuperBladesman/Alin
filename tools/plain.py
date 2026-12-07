"""Write the parts of Alin that need no JavaScript, from data/alin-data.json.

    values.html              the rules, cautions and links to the tables below
    values-O.html ... -Te    recommended bond lengths, one page per anion
    values-radii.html        recommended radii
    data/recommended.csv     all of it, one row per ion, anion and CN
    llms.txt                 a plain-text guide for language models and other readers

build.py calls write() and fill(); the values come from tools/recommend.py,
which tools/check_parity.py checks against the ion panels on the main page.
"""
import ast
import csv
import html
import io
import json
import re

import recommend as R

BASE = 'https://superbladesman.github.io/Alin/'
SHEET = 'values.html'


def f3(x):
    return '' if x is None else f'{x:.3f}'


def a3(x):
    """Å to three places, with a true minus sign, for the HTML pages."""
    return f'{x:.3f}'.replace('-', '−')


def method(x):
    b = x['bb'] if x['bs'] == 'value' else ''
    return ('measured_few' if b.startswith('measured mean over only') else 'measured_mean' if b.startswith('measured mean')
            else 'bond_valence' if b.startswith('bond valence') else 'shannon_sum' if b.startswith('Shannon radius') else '')


def anion_r(D):
    return {a['s']: (R.O_SUM if a['s'] == 'O' else a['r']) for a in D['anions']}


def ordered(D):
    z = {e['s']: e['z'] for e in D['elements']}
    return sorted(D['ions'].items(), key=lambda kv: (z[kv[1]['el']], kv[1]['v']))


def rows(D):
    """One dict per ion, anion and coordination number the page offers."""
    ar = anion_r(D)
    out = []
    for an in (a['s'] for a in D['anions']):
        for key, d in ordered(D):
            if not R.cns(d, an):
                out.append(dict(key=key, d=d, anion=an, cn=None, bl=None, bs='none', bb=R.nothing(d, an),
                                r=None, rs='none', rb='Shannon lists no radius for this ion', sh=None, m=None,
                                p=R.bv_of(d, an)))
            for c in R.cns(d, an):
                bl, bs, bb = R.bond_length(d, an, c, ar[an])
                rr, rs, rb = R.radius(d, c)
                sh = R.sh_pick(d, c)
                out.append(dict(key=key, d=d, anion=an, cn=c, bl=bl, bs=bs, bb=bb, r=rr, rs=rs, rb=rb, sh=sh,
                                m=R.m_at(d, an, c), p=R.bv_of(d, an)))
    return out


def csv_text(rs):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator='\n')
    w.writerow(['ion', 'element', 'oxidation_state', 'lone_pair', 'anion', 'cn',
                'bond_length_status', 'bond_length_method', 'recommended_bond_length_A', 'bond_length_basis',
                'measured_mean_A', 'measured_polyhedra', 'bv_r0_A', 'bv_b_A', 'bv_source',
                'radius_status', 'recommended_radius_A', 'shannon_label', 'shannon_spin', 'shannon_flag', 'radius_basis'])
    for x in rs:
        d, m, p, sh = x['d'], x['m'], x['p'], x['sh']
        show = x['rs'] == 'value'
        w.writerow([R.ascii_ion(d), d['el'], d['v'], 'yes' if d['lp'] else 'no', R.ASCII_AN[x['anion']],
                    '' if x['cn'] is None else x['cn'],
                    x['bs'], method(x), f3(x['bl']), x['bb'],
                    f3(m[1]) if m else '', m[3] if m else '',
                    p[0] if p else '', p[1] if p else '', R.SRC.get(p[2], p[2]) if p else '',
                    x['rs'], f3(x['r']),
                    sh[1] if sh and show else '', sh[3] if sh and show else '', (sh[4] or 'none') if sh and show else '',
                    x['rb']])
    return '﻿' + buf.getvalue()


def refs(template):
    body = re.search(r"const REFS=\[(.*?)\];\n", template, re.S).group(1)
    return ast.literal_eval('[' + body + ']')


def plain_refs(template):
    """The page's sources that bear on the recommended values, without the page's own furniture."""
    r = refs(template)
    keep = [x for x in r[:6]]
    keep.append('Eir 2.0.51, Data folder: the bond valence parameters Eir uses, each with its source '
                '(github.com/SuperBladesman/Eir, doi:10.5281/zenodo.24755882).')
    return keep


def head_styles(template):
    """The page's fonts, colours and table styles, so the plain pages look like Alin."""
    css = '\n'.join(re.findall(r'<style>(.*?)</style>', template, re.S))
    keep = [l for l in css.splitlines()
            if l.startswith(('@font-face', ':root', '*{', 'html', 'body{', 'a{', 'a:', '.wrap{', 'h1', 'h2', 'h3',
                             '.band', '.kick', '.lede', 'table{', 'th{', 'td{', 'td.n', 'td b', 'footer', 'code'))]
    return '\n'.join(keep)


EXTRA_CSS = """
main.wrap{padding:8px 24px 40px}
.band .wrap,footer .wrap{padding-left:24px;padding-right:24px}
.rules{max-width:80ch}
.rules li{margin:.4em 0}
.jump{display:flex;flex-wrap:wrap;gap:4px 12px;margin:14px 0 22px;font-size:15px}
.scroll{overflow-x:auto}
table.plain{font-size:14px}
table.plain td.why{color:var(--lab);font-size:13px;min-width:18em}
table.plain td.nil{color:var(--quiet)}
table.plain tr.first td{border-top:1px solid var(--rule)}
"""

FOOT = """<footer><div class="wrap">Alin is open source: <a href="https://github.com/SuperBladesman/Alin">github.com/SuperBladesman/Alin</a>, MIT licence for the code; the data come from the sources above, under their own terms. No cookies: visits are counted by <a href="https://www.goatcounter.com">GoatCounter</a>, which keeps no personal data. A companion to <a href="https://github.com/SuperBladesman/Eir">Eir</a>. Nik Reeves-McLaren, University of Sheffield.</div></footer>
<script data-goatcounter="https://superbladesman.goatcounter.com/count" async src="js/count.js"></script>
</body>
</html>
"""


def shell(template, title, desc, canon, h1, lede, body):
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{BASE}{canon}">
<link rel="alternate" type="text/csv" href="data/recommended.csv" title="All recommended values as CSV">
<style>
{head_styles(template)}
{EXTRA_CSS}
</style>
</head>
<body>
<header class="band"><div class="wrap">
<p class="kick"><a href="./">Alin</a> · <a href="{SHEET}">plain tables</a></p>
<h1>{h1}</h1>
<p class="lede">{lede}</p>
</div></header>
<main class="wrap">
{body}
</main>
{FOOT}"""


def rules_html(D):
    rN = anion_r(D)['N']
    return f"""<h2>How each value is chosen</h2>
<p>These are the rules the ion panels on the <a href="./">main page</a> follow; the tables give what those panels show, one row per ion and coordination number (CN). A CN appears where Shannon lists a radius for the ion or Gagné measured its bonds to that anion; an ion with neither has one row saying so.</p>
<ul class="rules">
<li><b>Bond length.</b> Where Gagné measured at least {R.MEASURED_MIN} polyhedra, his mean. Otherwise the bond valence length for a polyhedron of equal bonds, from the parameters Eir uses. Failing that, Shannon's cation radius plus an anion radius: {R.O_SUM} Å for O²⁻, the value Hawthorne and Gagné (2024) derived from measured bond lengths, and Shannon's own value for the other anions ({rN} Å for N³⁻). A mean over fewer than {R.MEASURED_MIN} polyhedra is used only when there is nothing else.</li>
<li><b>Which anions were measured.</b> Gagné's surveys cover bonds to O²⁻ (Gagné and Hawthorne) and N³⁻ (Gagné, 2021) only. For F⁻, Cl⁻, Br⁻, I⁻, S²⁻, Se²⁻ and Te²⁻ every value is a prediction: none of the surveys Alin uses covers these anions, although the bond valence parameters for them were fitted to measured structures elsewhere.</li>
<li><b>Lone-pair cations</b> (Tl⁺, Sn²⁺, Pb²⁺, Sb³⁺, Bi³⁺, Te⁴⁺ and others) have short bonds on one side and long contacts on the other, so they get no single radius. They get a bond length only where Gagné measured them and every bond lay within {R.TIGHT} Å of the others; the nitride survey records no bond range, so lone-pair nitrides get none. A bond valence sum, which weights each contact by its length, suits them better. H⁺ bonded to more than one anion is treated the same way: its short bond and its longer hydrogen bonds are different things.</li>
<li><b>Radius.</b> Shannon's (1976) effective ionic radius at that CN, not his crystal radius (which is 0.14 Å larger for cations). Where he lists more than one, the ordinary shape comes before square-planar or pyramidal entries, then his starred entry, then high spin; the others are listed in the reason. These are defaults: where your site is low spin, square planar or pyramidal, use his entry for that. Read it with his flag: * most reliable, R from r³–volume plots, C calculated, E estimated, M from metallic oxides, A from Ahrens (1952), P from Pauling (1960). Never borrow a radius from a neighbouring CN.</li>
<li><b>Tolerance factors.</b> Use Shannon's radii throughout, with O²⁻ at 1.40 Å and F⁻, Cl⁻, Br⁻ and I⁻ at Shannon's own values: the published ranges were drawn that way. Do not use the {R.O_SUM} Å bond-length sum here.</li>
</ul>
<h2>Cautions</h2>
<ul class="rules">
<li>Gagné and Hawthorne fitted the oxide bond valence parameters, and Gagné the nitride ones, to the same surveys that supply the measured means, and the {R.O_SUM} Å oxygen radius was set from them too, so every comparison with measurement is flattered.</li>
<li>Ten polyhedra is a judgement, not a measured threshold: it is the number Eir uses before a nitride fit of Gagné's replaces an older parameter.</li>
<li>For halides and chalcogenides nothing in Alin's sources tests the order of the rules at all.</li>
<li>The evidence for the order, with figures, is under <a href="./#guide">Which value should I use?</a> on the main page.</li>
</ul>"""


def anion_page(D, rs, template, an):
    sub = [x for x in rs if x['anion'] == an]
    A = R.ANAME[an]
    ions = []
    trs = []
    for x in sub:
        d = x['d']
        first = not ions or ions[-1] != x['key']
        if first:
            ions.append(x['key'])
        name = html.escape(R.ion(d))
        lab = f"{d['el']}–{an}"
        if x['bs'] == 'value':
            val = f'<td class="n"><b>{lab} {a3(x["bl"])} Å</b></td>'
        else:
            val = f'<td class="n nil">{lab}: {x["bs"]}</td>'
        tag = f'<tr id="{x['key']}" class="first">' if first else '<tr>'
        trs.append(f'{tag}<td>{name} ({R.ascii_ion(d)})</td><td class="n">{"CN " + str(x["cn"]) if x["cn"] is not None else "no CN"}</td>{val}'
                   f'<td class="why">{html.escape(x["bb"])}</td></tr>')
    jump = ' '.join(f'<a href="#{k}">{html.escape(R.ion(D["ions"][k]))}</a>' for k in ions)
    n_val = sum(1 for x in sub if x['bs'] == 'value')
    measured = an in R.MEASURED
    lede = (f'The cation–{A} bond length Alin recommends for each cation and coordination number, with the reason. '
            + ('Measured means come from Gagné and Hawthorne\'s survey. ' if an == 'O' else
               'Measured means come from Gagné\'s (2021) survey. ' if an == 'N' else
               'These are predictions: none of the surveys Alin uses covers this anion (Gagné\'s cover O²⁻ and N³⁻ only). ')
            + f'{n_val} of {len(sub)} rows have a value. How each is chosen, and the cautions, are on the <a href="{SHEET}">plain tables</a> page; radii are on <a href="values-radii.html">their own page</a>.')
    body = f"""<nav class="jump" aria-label="Ions">{jump}</nav>
<div class="scroll"><table class="plain">
<thead><tr><th>Ion</th><th class="n">CN</th><th class="n">Bond length to {A}</th><th>Why</th></tr></thead>
<tbody>
{chr(10).join(trs)}
</tbody>
</table></div>"""
    return shell(template, f'Alin: recommended cation–{A} bond lengths',
                 f'Recommended cation–{A} bond lengths for every cation and coordination number, with the reason for each.'
                 + ('' if measured else ' Predictions: none of the surveys Alin uses covers this anion.'),
                 f'values-{an}.html', f'Recommended bond lengths to {A}', lede, body)


def radii_page(D, rs, template):
    anions = [a['s'] for a in D['anions']]
    trs, ions = [], []
    for key, d in ordered(D):
        cs = sorted(set().union(*(R.cns(d, a) for a in anions)))
        for n, c in enumerate(cs):
            rr, st, rb = R.radius(d, c)
            if n == 0:
                ions.append(key)
            val = (f'<td class="n"><b>radius {a3(rr)} Å</b></td>' if st == 'value' else f'<td class="n nil">radius: {st}</td>')
            tag = f'<tr id="{key}" class="first">' if n == 0 else '<tr>'
            trs.append(f'{tag}<td>{html.escape(R.ion(d))} ({R.ascii_ion(d)})</td><td class="n">CN {c}</td>{val}'
                       f'<td class="why">{html.escape(rb)}</td></tr>')
    jump = ' '.join(f'<a href="#{k}">{html.escape(R.ion(D["ions"][k]))}</a>' for k in ions)
    lede = ("The radius Alin recommends for each cation and coordination number: Shannon's (1976) effective ionic radius, with his flag and the reason. "
            f'How each is chosen, and the cautions, are on the <a href="{SHEET}">plain tables</a> page.')
    body = f"""<nav class="jump" aria-label="Ions">{jump}</nav>
<div class="scroll"><table class="plain">
<thead><tr><th>Ion</th><th class="n">CN</th><th class="n">Radius</th><th>Why</th></tr></thead>
<tbody>
{chr(10).join(trs)}
</tbody>
</table></div>"""
    return shell(template, 'Alin: recommended ionic radii (Shannon, 1976)',
                 "Shannon's 1976 effective ionic radius for every cation and coordination number, with his flag and the reason it is or is not recommended.",
                 'values-radii.html', 'Recommended ionic radii', lede, body)


def index_page(D, rs, template):
    links = ''.join(
        f'<li><a href="values-{a["s"]}.html">Bond lengths to {R.ANAME[a["s"]]}</a>'
        + (' (measured where Gagné measured)' if a['s'] in R.MEASURED else ' (predictions)') + '</li>'
        for a in D['anions'])
    n_ion = len(D['ions'])
    body = f"""<h2>The tables</h2>
<ul class="rules">
{links}
<li><a href="values-radii.html">Ionic radii</a> (Shannon, 1976)</li>
<li><a href="data/recommended.csv">recommended.csv</a>: everything above, one row per ion, anion and CN. Columns ending _A are in ångström; empty means no value.</li>
<li><a href="data/alin-data.json">alin-data.json</a>: everything the main page draws on.</li>
</ul>
{rules_html(D)}
<h2>Sources</h2>
<ol class="rules">
{chr(10).join(f'<li>{html.escape(r)}</li>' for r in plain_refs(template))}
</ol>"""
    lede = (f'The bond lengths and radii the ion panels on <a href="./">Alin</a> recommend, for {n_ion} cations and nine anions, '
            'as plain tables that need no JavaScript. Each value comes with the reason it was chosen.')
    return shell(template, 'Alin: recommended bond lengths and ionic radii, plain tables',
                 f'Recommended cation–anion bond lengths and Shannon ionic radii for {n_ion} cations and nine anions, '
                 'with the reason for each value, as plain HTML tables and CSV.',
                 SHEET, 'Recommended bond lengths and radii, as plain tables', lede, body)


def llms(D, rs, template):
    H = D['headline']
    n_ion = len(D['ions'])
    an_lines = '\n'.join(
        f'- [Bond lengths to {R.ANAME[a["s"]]}]({BASE}values-{a["s"]}.html): '
        + ('measured means where Gagné measured at least 10 polyhedra, otherwise predictions.' if a['s'] in R.MEASURED
           else 'predictions; none of the surveys Alin uses covers this anion.')
        for a in D['anions'])
    rules = re.sub(r'<[^>]+>', '', rules_html(D)).replace('How each value is chosen\n', '').replace('Cautions\n', '\nCautions:\n')
    rules = '\n'.join(l.strip() for l in rules.splitlines() if l.strip())
    rules = re.sub(r'^(Bond length\.|Which anions|Lone-pair|Radius\.|Tolerance)', r'- \1', rules, flags=re.M)
    rules = re.sub(r'^(Gagné and Hawthorne fitted|Ten polyhedra|For halides|The evidence for)', r'- \1', rules, flags=re.M)
    refs_txt = '\n'.join(f'- {r}' for r in plain_refs(template))
    return f"""# Alin

> Shannon's 1976 ionic radii checked against the bond lengths Gagné and Hawthorne measured in oxides and Gagné measured in nitrides, with a recommended bond length and radius for {n_ion} cations, nine anions (O²⁻, N³⁻, F⁻, Cl⁻, Br⁻, I⁻, S²⁻, Se²⁻, Te²⁻) and each coordination number (CN), each with its reason. A companion to Eir, the bond valence screening tool.

The main page ({BASE}) is interactive and needs JavaScript. Everything its ion panels recommend is also in the plain HTML tables and CSV file below.

Headline findings, from the main page: in oxides, Shannon's most reliable radii plus 1.366 Å for oxygen typically sit about 0.3% from Gagné's measured mean bond lengths (the 1.366 Å was itself set from those measurements); with oxygen at the usual 1.40 Å, a Shannon sum typically runs {R_fmt(H['med140'])}% long; the measurements imply an oxygen radius of {H['ro_med']:.3f} Å.

## Recommended values

{an_lines}
- [Ionic radii]({BASE}values-radii.html): Shannon's effective ionic radius (not his crystal radius) for each cation and CN, with his flag and the reason.
- [CSV, all of the above]({BASE}data/recommended.csv): one row per ion, anion and CN. Columns: ion (e.g. Ti4+), element, oxidation_state, lone_pair (yes/no), anion (e.g. O2-), cn (empty where the ion has no CN to work at with that anion), bond_length_status (value, no single value, none), bond_length_method (measured_mean, bond_valence, shannon_sum, measured_few; empty without a value), recommended_bond_length_A, bond_length_basis, measured_mean_A, measured_polyhedra, bv_r0_A, bv_b_A, bv_source, radius_status, recommended_radius_A (Shannon's effective ionic radius), shannon_label (Shannon's CN and shape, e.g. VI or IVSQ), shannon_spin (HS, LS or empty), shannon_flag (none where he gave no flag), radius_basis. Columns ending _A are in ångström; an empty cell means no value. UTF-8 with a byte-order mark.
- [Hazard, cost and supply flags, CSV]({BASE}data/flags.csv): one row per ion. Hazards are per ion: CLP Annex VI (ATP23) carcinogen, mutagen and reprotoxic categories 1A/1B and fatal acute toxicity (categories 1-2), with index numbers; IARC Groups 1 and 2A; RoHS limits. Per element: radioactivity (none, weakly radioactive, no stable isotope), USGS 2025 price (2024 for mercury) in USD per kg of the element (with its basis; 'price_is_lower_bound' marks gross-weight prices), supply concentration (Herfindahl-Hirschman index of country shares of 2025 world production, 0-10,000), UK 2024 and EU 2024 critical lists, crustal abundance (mg/kg, CRC Handbook). How each is chosen: {BASE}#flagsrc and tools/flag_sources.py in the repository.
- [Rules, cautions and sources]({BASE}{SHEET})
- [Full data, JSON]({BASE}data/alin-data.json): everything the main page draws on: Shannon's table, Gagné's measured means, Brown's bvparm2020 compilation (rows at each anion's usual charge only) and the parameters Eir uses.

Each ion has an anchor on each table page, e.g. {BASE}values-O.html#Ti4 for Ti⁴⁺. The table pages are long (about 70,000 characters each); for a single lookup, the CSV is easier to filter.

## How the values are chosen

{rules}

## Sources

{refs_txt}

## Code

- [Alin on GitHub](https://github.com/SuperBladesman/Alin): MIT licence for the code; the data are under their sources' terms (NOTICE.md).
- [Eir](https://github.com/SuperBladesman/Eir): automated bond valence sum analysis of crystal structures.
- Author: Nik Reeves-McLaren, University of Sheffield.
"""


def R_fmt(x):
    return f'{x:.1f}'


def flags_csv(D, F):
    """One row per ion: its hazard flags, and its element's radioactivity, cost, supply, lists and abundance."""
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator='\n')
    w.writerow(['ion', 'element', 'oxidation_state', 'clp_carcinogen', 'clp_mutagen', 'clp_reprotoxic', 'clp_fatal_if',
                'clp_index_numbers', 'iarc_group', 'iarc_agent', 'rohs_limit', 'radioactivity', 'price_usd_per_kg',
                'price_is_lower_bound', 'price_basis', 'price_year', 'supply_hhi', 'top_producer', 'top_producer_share_pct',
                'production_series', 'uk_critical_2024', 'eu_critical_2024', 'crustal_abundance_mg_per_kg'])
    RAD = {0: 'none', 1: 'weakly radioactive', 2: 'no stable isotope'}
    for key, d in ordered(D):
        f = F['ion'].get(key, {})
        c = f.get('clp', {})
        e = F['el'].get(d['el'], {})
        p, h, r = e.get('price'), e.get('hhi'), e.get('radio')
        idx = sorted({t[0] for v in c.values() for t in v['entries']})
        w.writerow([R.ascii_ion(d), d['el'], d['v'],
                    c.get('carc', {}).get('cat', ''), c.get('muta', {}).get('cat', ''), c.get('repr', {}).get('cat', ''),
                    '; '.join(c.get('acute', {}).get('routes', [])), ' '.join(idx),
                    f.get('iarc', {}).get('group', ''), f.get('iarc', {}).get('agent', ''), f.get('rohs', ''),
                    RAD[r['level']] if r else 'none',
                    p['usd_kg'] if p else '', ('yes' if p['gross'] else 'no') if p else '', p['basis'] if p else '', p['year'] if p else '',
                    h['hhi'] if h else '', h['top'] if h else '', h['top_share'] if h else '', h['series'] if h else '',
                    e.get('uk', ''), e.get('eu', ''), '' if e.get('abund') is None else f"{e['abund']:g}"])
    return '\ufeff' + buf.getvalue()


def write(root, template, data_text):
    D = json.loads(data_text)
    rs = rows(D)
    (root / SHEET).write_text(index_page(D, rs, template), encoding='utf-8')
    for a in D['anions']:
        (root / f"values-{a['s']}.html").write_text(anion_page(D, rs, template, a['s']), encoding='utf-8')
    (root / 'values-radii.html').write_text(radii_page(D, rs, template), encoding='utf-8')
    (root / 'data' / 'recommended.csv').write_text(csv_text(rs), encoding='utf-8')
    (root / 'llms.txt').write_text(llms(D, rs, template), encoding='utf-8')
    F = json.loads((root / 'data' / 'alin-flags.json').read_text(encoding='utf-8'))
    (root / 'data' / 'flags.csv').write_text(flags_csv(D, F), encoding='utf-8')
    return len(rs)


# ---------- text the main page used to fill in with JavaScript ----------

def _fmt(x, d):
    a = f'{abs(x):.{d}f}'
    return ('' if float(a) == 0 else '+' if x > 0 else '−') + a


def _median(v):
    s = sorted(v)
    n = len(s)
    return float('nan') if not n else s[(n - 1) // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def figures(D):
    """The headline figures under the page title."""
    H = D['headline']
    items = [('0.30%', "typical gap between Shannon's most reliable radii and measured bond lengths", ''),
             (_fmt(H['med140'], 1) + '%', 'typical error of a Shannon sum with oxygen at the usual 1.40 Å', 'hot'),
             (f"{H['ro_med']:.3f} Å", 'the oxygen radius the measurements imply', ''),
             ('6 of 14', "disputed bond lengths in Eir, corrected from the original papers' data", 'hot'),
             ('32', 'nitride bond valence parameters now taken from Gagné (2021)', '')]
    return ''.join(f'<div class="fig1"><b class="{c}">{html.escape(b)}</b><span>{html.escape(s)}</span></div>'
                   for b, s, c in items)


def guide(D):
    """The evidence numbers in 'Which value should I use?'."""
    a, b, c, na, nb = [], [], [], [], []
    rN = next(x['r'] for x in D['anions'] if x['s'] == 'N')
    for d in D['ions'].values():
        if d['lp']:
            continue
        if d.get('bv'):
            for m in d['m']:
                if m[3] >= 10 or (d['el'] == 'H' and m[0] >= 2):
                    continue
                sh = R.sh_pick(d, m[0])
                if not sh:
                    continue
                a.append(abs(R.bv_len(d['bv'], d['v'], m[0]) - m[1]) / m[1] * 100)
                b.append(abs(sh[2] + 1.366 - m[1]) / m[1] * 100)
                c.append(abs(sh[2] + 1.40 - m[1]) / m[1] * 100)
        pn = R.bv_of(d, 'N')
        if pn:
            for m in d.get('mN') or []:
                sh = R.sh_pick(d, m[0])
                if not sh:
                    continue
                na.append(abs(R.bv_len(pn, d['v'], m[0]) - m[1]) / m[1] * 100)
                nb.append(abs(sh[2] + rN - m[1]) / m[1] * 100)
    n_o = sum(1 for d in D['ions'].values() for m in d['m'] if m[3] < 10)
    n_t = sum(len(d.get('mN') or []) for d in D['ions'].values())
    F = {x[0]: x for x in D.get('flags') or []}
    f = lambda k: f'{F[k][2]:.2f}%' if k in F else '–'
    return {'g_n': str(len(a)), 'g_bv': f'{_median(a):.2f}', 'g_s1': f'{_median(b):.2f}',
            'g_s0': f'{_median(c):.2f}', 'g_nbv': f'{_median(na):.2f}', 'g_ns': f'{_median(nb):.2f}',
            'g_nn': str(len(na)), 'g_no': str(n_o), 'g_nt': str(n_t),
            'g_fl': ('In oxides, once 1.366 Å is added for oxygen, his starred radii sit a median ' + f('R*')
                     + ' from measured bond lengths and those from his plots of cell volume ' + f('R')
                     + '; unflagged, estimated and calculated radii ' + f('-') + ', ' + f('E') + ' and ' + f('C')
                     + '. Of the 21 radii he took from Ahrens, only two have enough measurements to test, both for '
                     'lone-pair cations, and they miss by ' + f('A') + '. The panel quotes the figure for the flag in front of you.')}


def fill(template, D):
    """Put the figures and guide numbers into the page's HTML."""
    out = template.replace('<div class="figs" id="figs"></div>', f'<div class="figs" id="figs">{figures(D)}</div>')
    for k, v in guide(D).items():
        tag = f'<span id="{k}"></span>'
        assert out.count(tag) == 1, k
        out = out.replace(tag, f'<span id="{k}">{html.escape(v)}</span>')
    return out
