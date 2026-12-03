"""The page's "Which value should I use?" rules, in Python, for the plain tables.

Mirrors the ion panel's JavaScript (template.html, "which value should I use?"):
the same order of sources and the same thresholds, for all nine anions.
tools/check_parity.py compares the two for every ion, anion and coordination
number the page offers.
"""
import math

SUP = {1: '⁺', 2: '²⁺', 3: '³⁺', 4: '⁴⁺', 5: '⁵⁺', 6: '⁶⁺', 7: '⁷⁺', 8: '⁸⁺'}
ANAME = {'O': 'O²⁻', 'N': 'N³⁻', 'F': 'F⁻', 'Cl': 'Cl⁻', 'Br': 'Br⁻', 'I': 'I⁻',
         'S': 'S²⁻', 'Se': 'Se²⁻', 'Te': 'Te²⁻'}
ASCII_AN = {'O': 'O2-', 'N': 'N3-', 'F': 'F-', 'Cl': 'Cl-', 'Br': 'Br-', 'I': 'I-',
            'S': 'S2-', 'Se': 'Se2-', 'Te': 'Te2-'}
MEASURED = ('O', 'N')   # the anions Gagné's surveys cover
SRC = {'Gagne2015': 'Gagné and Hawthorne (2015)', 'Gagne2021': 'Gagné (2021)',
       'Brown_2020': "Brown's bvparm2020", 'ChenAdams2017_softNC1': 'Chen and Adams (2017)',
       'GilsonBurns2021': 'Gilson and Burns (2021)', 'Brown_2009_Table2_ref54': 'Brown (2009)'}
FLAG = {'*': 'starred, most reliable', 'R': 'from r³–volume plots', 'C': 'calculated',
        'E': 'estimated', 'A': 'Ahrens (1952)', 'P': 'Pauling (1960)', 'M': 'from metallic oxides'}
MEASURED_MIN = 10   # polyhedra; the page's threshold for using Gagné's mean
TIGHT = 0.2         # Å; a lone-pair cation whose bonds span no more than this is treated as any other
O_SUM = 1.366       # Å; Hawthorne and Gagné (2024), the oxygen radius used in Shannon sums


def ion(d):
    return d['el'] + SUP[d['v']]


def ascii_ion(d):
    return f"{d['el']}{d['v'] if d['v'] > 1 else ''}+"


def poly(n):
    return f'{n} polyhedron' if n == 1 else f'{n} polyhedra'


def meas(d, an):
    return d['m'] if an == 'O' else (d.get('mN') or []) if an == 'N' else []


def m_at(d, an, c):
    return next((x for x in meas(d, an) if x[0] == c), None)


def bv_of(d, an):
    return (d.get('bvA') or {}).get(an)


def bv_len(p, v, c):
    return p[0] - p[1] * math.log(v / c)


def sh_at(d, c):
    return [x for x in d['sh'] if x[0] == c]


def sh_pick(d, c):
    s = sh_at(d, c)
    if not s:
        return None
    plain = [x for x in s if 'SQ' not in x[1] and 'PY' not in x[1]] or s
    for x in plain:
        if '*' in (x[4] or ''):
            return x
    for x in plain:
        if 'HS' in (x[3] or ''):
            return x
    return plain[0]


def cns(d, an):
    return sorted({x[0] for x in meas(d, an)} | {x[0] for x in d['sh']})


def flag_words(f):
    if not f:
        return 'no flag'
    w = [FLAG['*']] if '*' in f else []
    w += [FLAG[c] for c in f.replace('*', '') if c in FLAG]
    return ', '.join(w) or f


def sh_label(x):
    geo = x[1].replace('SQ', ' square planar').replace('PY', ' pyramidal')
    spin = {'HS': ', high spin', 'LS': ', low spin'}.get(x[3] or '', '')
    return geo + spin


def spread(m):
    return (m[5] - m[4]) if m and len(m) > 5 and m[4] is not None and m[5] is not None else None


def bond_length(d, an, c, anion_r):
    """(value in Å or None, status, basis): the ion panel's bond-length rule.

    status is 'value', 'no single value' or 'none'.
    """
    m = m_at(d, an, c)
    sh = sh_pick(d, c)
    p = bv_of(d, an)
    lb = bv_len(p, d['v'], c) if p else None
    sp = spread(m)
    tight = sp is not None and sp <= TIGHT
    if an in MEASURED:
        seen = f'measured {m[1]:.3f} Å over only {poly(m[3])}' if m else 'not measured at this CN'
    else:
        seen = 'predicted (no survey Alin uses covers this anion)'
    lp_ok = f'; a lone-pair cation, but every bond measured here is short ({m[4]:.2f} to {m[5]:.2f} Å)' if d['lp'] and tight else ''
    hb = d['el'] == 'H' and c >= 2
    if (d['lp'] or hb) and not tight:
        who = 'hydrogen, with a short bond and longer hydrogen bonds' if hb else 'lone-pair cation'
        if m and sp is not None:
            why = f'{who}: single bonds from {m[4]:.2f} to {m[5]:.2f} Å (measured mean {m[1]:.3f} Å over {poly(m[3])})'
        elif m:
            why = f'{who} (measured mean {m[1]:.3f} Å over {poly(m[3])}; the survey gives no bond range to show the bonds are all short)'
        else:
            why = f'{who}; ' + ('not measured at this CN' if an in MEASURED else 'no survey Alin uses covers this anion')
        return None, 'no single value', why + '. A bond valence sum suits it better.'
    if m and m[3] >= MEASURED_MIN:
        return m[1], 'value', f'measured mean over {poly(m[3])} (Gagné)' + lp_ok
    if lb is not None:
        return lb, 'value', f'bond valence for equal bonds, {SRC.get(p[2], p[2])} parameters; {seen}' + lp_ok
    if sh:
        return sh[2] + anion_r, 'value', 'Shannon radius + ' + (f'{anion_r:.3f}' if an == 'O' else f'{anion_r:.2f}') + f' Å for {ANAME[an]} (Eir holds no bond valence parameters for this pair); {seen}'
    if m:
        return m[1], 'value', f'measured mean over only {poly(m[3])}, the only value there is; use with care'
    return None, 'none', 'no Shannon radius at this CN and no bond valence parameters in Eir'


def radius(d, c):
    """(value in Å or None, status, basis): the ion panel's radius rule."""
    sh = sh_pick(d, c)
    others = [x for x in sh_at(d, c) if x is not sh]
    shaped = any('SQ' in x[1] or 'PY' in x[1] for x in others)
    also = ('; Shannon also lists ' + ', '.join(
        f"{x[2]:.3f} Å ({sh_label(x)}{', starred' if '*' in (x[4] or '') else ''})" for x in others)
        + ('; use whichever matches the site\'s shape' if shaped
           else '; the starred value is given here, or high spin where he starred neither: use the one that matches your compound')) if others else ''
    if d['lp']:
        if sh:
            return None, 'no single value', f'lone-pair cation: any single radius is rough (Shannon lists {sh[2]:.3f} Å, CN {sh_label(sh)}){also}'
        return None, 'no single value', 'lone-pair cation, and Shannon lists no radius at this CN'
    if not sh:
        return None, 'none', 'Shannon lists no radius at this CN; do not borrow a neighbouring one'
    return sh[2], 'value', f"Shannon (1976) effective ionic radius, CN {sh_label(sh)}; " + (f'flag {sh[4]}: {flag_words(sh[4])}' if sh[4] else 'no flag') + also


def nothing(d, an):
    """The panel's text for an ion and anion with no CN at all (no Shannon radius, nothing measured)."""
    p = bv_of(d, an)
    why = (f'nothing to recommend: Shannon lists no radius for this ion and Gagné measured none with this anion, '
           f'so there is no coordination number to work at')
    if p:
        why += f'; Eir does hold bond valence parameters for the pair (R₀ {p[0]} Å, b {p[1]} Å), so sum your own bond lengths with them'
    return why
