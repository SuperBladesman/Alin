"""Check that tools/recommend.py gives the values the page's ion panel shows.

    python tools/check_parity.py      (needs Playwright and Chrome)
"""
import asyncio, json, sys
from pathlib import Path
from playwright.async_api import async_playwright
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import recommend as R

D = json.loads((ROOT / 'data' / 'alin-data.json').read_text(encoding='utf-8'))
AR = {a['s']: (R.O_SUM if a['s'] == 'O' else a['r']) for a in D['anions']}
ANS = [a['s'] for a in D['anions']]


def fmt_bl(v, status):
    return 'No single value' if status == 'no single value' else 'none' if v is None else f'{v:.3f} Å'


def fmt_r(v, status):
    return 'No single radius' if status == 'no single value' else 'none' if v is None else f'{v:.3f} Å'


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1280, 'height': 900})
        await pg.goto((ROOT / 'index.html').as_uri()); await pg.wait_for_timeout(900)
        got = await pg.evaluate("""(async(ANS)=>{const out={};const wait=()=>new Promise(r=>setTimeout(r,0));
          for(const a of ANS){document.querySelector('#anion input[value="'+a+'"]').click();await wait();
            const syms=[...document.querySelectorAll('#pt button')].filter(b=>!b.classList.contains('none')).map(b=>b.dataset.s);
            for(const s of syms){const q=()=>document.querySelector('#pt button[data-s="'+s+'"]');
              if(!q()||q().classList.contains('none'))continue;
              const h=document.getElementById('ionh').textContent;
              if(!(h.startsWith(s)&&!/[a-z]/.test(h[s.length]||''))){q().click();await wait()}
              const vs=[...document.querySelectorAll('#chips button')].map(c=>c.dataset.v);
              for(const v of vs){document.querySelector('#chips button[data-v="'+v+'"]').click();await wait();
                const cs=[...document.querySelectorAll('#rec .bvc button')].map(c=>c.dataset.bc);
                const one=document.querySelector('#rec .rech .small');
                const views=cs.length?cs:(one?[one.textContent.replace('at CN ','')]:[]);
                for(const c of views){const k=document.querySelector('#rec .bvc button[data-bc="'+c+'"]');if(k){k.click();await wait()}
                  const bs=[...document.querySelectorAll('#rec .recg b')].map(x=>x.textContent);
                  out[document.getElementById('ionh').textContent.split(' bonded')[0]+'|'+a+'|'+c]=bs}}
              q().click();await wait()}}
          return out})""", ANS)
        await b.close()
    bad = []
    for key, (bl, rr) in got.items():
        nm, an, c = key.split('|')
        ik = next(k for k, x in D['ions'].items() if R.ion(x) == nm)
        d = D['ions'][ik]; c = int(c)
        pv, ps, _ = R.bond_length(d, an, c, AR[an]); rv, rs, _ = R.radius(d, c)
        if (fmt_bl(pv, ps), fmt_r(rv, rs)) != (bl, rr):
            bad.append((key, (bl, rr), (fmt_bl(pv, ps), fmt_r(rv, rs))))
    exp = sum(len(R.cns(d, an)) for d in D['ions'].values() for an in ANS)
    print(f'{len(got)} views compared (Python lists {exp}); {len(bad)} differ')
    for x in bad[:15]: print(x)
    return 1 if bad or len(got) != exp else 0

sys.exit(asyncio.run(main()))
