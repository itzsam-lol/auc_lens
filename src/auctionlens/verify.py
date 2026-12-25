"""Reconstruct published arithmetic from immutable, identifier-free forecast pairs."""
import hashlib
import json
from datetime import date, timedelta
from pathlib import Path
from statistics import mean

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
PIN = '678843d80be39ef03ec3b37d54e19c33cbbd4c8f8c6a6eb197b9498ccee50aa8'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def read():
    raw = (ROOT / 'results/frozen.json').read_bytes()
    check(hashlib.sha256(raw).hexdigest() == PIN, 'Changed research evidence')
    return json.loads(raw)


def fail(r):
    return int(abs(r['p'] - r['y']) > 5)


def loss(r, name):
    return (r[name] - fail(r))**2


def gain(r):
    return loss(r, 'q0') - loss(r, 'q1')


def interval(rows, width):
    """Resample calendar totals and counts in pairs. Reinitialize each width."""
    bins = np.zeros((48, 2))
    for r in rows:
        dt = date.fromisoformat(r['auction'])
        bins[(dt.year-2022)*12+dt.month-1] += gain(r), 1
    blocks = np.array([bins[j:j+width].sum(axis=0) for j in range(49-width)])
    rng = np.random.default_rng(41207)
    draws = []
    while len(draws) < 10000:
        indices = rng.integers(len(blocks), size=(10000-len(draws), 48//width))
        sums, counts = blocks[indices].sum(axis=1).T
        good = counts > 0
        draws.extend(sums[good]/counts[good])
    return np.percentile(draws, [2.5, 97.5]).tolist()


def summarize(rows):
    stats = {'n':len(rows), 'events':sum(map(fail, rows)), 'gain':mean(map(gain, rows))}
    for m in ('q0','q1','shrink','pool'):
        stats[m] = mean(loss(r,m) for r in rows)
    for width in (3,6):
        stats['low'+str(width)], stats['high'+str(width)] = interval(rows,width)
    return stats


def selection(rows, cut):
    out = {}
    for yes, label in ((True,'alert'), (False,'other')):
        subset = [r for r in rows if (r['q1'] > cut) == yes]
        ok = [r for r in subset if r['approved']]
        exc = [r for r in subset if not r['approved']]
        out[label] = dict(issued=len(subset), approved=len(ok), excluded=len(exc),
                          hits=sum(map(fail,ok)), provisional=sum(map(fail,exc)),
                          excluded_pct=round(100*len(exc)/len(subset),1))
    return out


def verify(d):
    rows = d['rows']
    check(len(rows)==len({(r['auction'],r['term'],r['issue']) for r in rows})==288,'keys')
    for r in rows:
        check(2022<=int(r['auction'][:4])<=2025 and r['term'] in (2,3,5,7,10,30),'scope')
        check(r['max_label']<r['auction'] and r['last_error']<r['auction'],'clock')
        check(str(date.fromisoformat(r['issue'])+timedelta(days=60))==r['release'],'delay')
        check(r['approved'] is (abs(r['gap'])<=500000) and 0<=r['y']<=100,'screen')
        check(0<=r['x']/100/r['cp']<=r['n']<=1 and 0<r['cp']<=1,'shares')
        check(all(0<=r[k]<=1 for k in ('q0','q1','pool','shrink')),'risk')
    ok = [r for r in rows if r['approved']]
    early = [r for r in ok if r['release']<'2026-01-01']
    main, short = summarize(ok), summarize(early)
    for calc, original in zip((main, short), d['headline'], strict=True):
        for k,v in calc.items():
            check(abs(v-float(original[k]))<1e-12,k)
    mae = {}
    for point in d['point']:
        name = point['method']
        errors = [(r[name] if name!='clipped' else min(100,max(0,r['p'])))-r['y'] for r in ok]
        mae[name] = mean(map(abs, errors))
        check(abs(mae[name]-float(point['mae']))<1e-11,name)
        check(abs(mean(errors)-float(point['bias']))<1e-11,'bias')
        for threshold,k in [(3,'gt3'),(5,'gt5'),(7.5,'gt7_5')]:
            check(sum(abs(x)>threshold for x in errors)==int(point[k]),k)
    for rec in d['funnel']:
        axis,group=rec['axis'],rec['group']
        def match(r):
            dt=date.fromisoformat(r['auction'])
            return axis=='total' or str(dict(month=(dt.year-2022)*12+dt.month-1,
                year=dt.year,term=r['term'],reopen=r['reopening'])[axis])==group
        subset=list(filter(match,rows))
        good=list(filter(match,ok))
        check([len(subset),len(good),sum(map(fail,good))]==[int(rec[k]) for k in ('issued','scored','failures')],'funnel')
        if good:
            check(abs(mean(map(gain,good))-float(rec['gain']))<1e-11,'group loss')
    for rec in d['risks']:
        k=rec['model']
        if k in d['cutoffs']:
            flagged=[r for r in rows if r[k]>d['cutoffs'][k]]
            scored=[r for r in flagged if r['approved']]
            check([len(flagged),len(scored),sum(map(fail,scored))]==
                  [int(rec[field]) for field in ('all_issued_alerts','evaluated_alerts','true_alerts')],k)
    two=[r for r in rows if r['term']==2]
    return dict(records=d['records'],issued=len(rows),excluded=len(rows)-len(ok),primary=main,
                early=short,mae=mae,post_test=selection(rows,d['cutoffs']['q1']),
                two_year=[sum(r['approved'] for r in two),len(two)],
                worst=max(ok,key=lambda r:loss(r,'q1'))['auction'])


def report(d):
    return json.dumps(verify(d),sort_keys=True,indent=2,allow_nan=False)+'\n'


if __name__=='__main__':
    print(report(read()),end='')
