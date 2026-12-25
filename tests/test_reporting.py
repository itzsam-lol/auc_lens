"""Offline checks. The threshold example is deliberately synthetic."""
import csv
import json
import sys
import tempfile
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'src'),str(ROOT/'scripts')]
from auctionlens.verify import read,verify,fail,report,loss
from demo import payload


class Reporting(unittest.TestCase):
    def test_synthetic_boundary(self):
        self.assertEqual([fail({'p':p,'y':10}) for p in [14.9999,15,15.0001]],[0,0,1])
        rows=[dict(y=10,p=15,q0=.4,q1=.2),dict(y=20,p=14,q0=.6,q1=.8)]
        self.assertAlmostEqual(sum(loss(r,'q0')-loss(r,'q1') for r in rows)/2,.12)

    def test_duplicate(self):
        d=read()
        d['rows'][1]=d['rows'][0]
        with self.assertRaisesRegex(ValueError,'keys'):verify(d)

    def test_late_feature(self):
        d=read()
        d['rows'][0]['last_error']=d['rows'][0]['auction']
        with self.assertRaisesRegex(ValueError,'clock'):verify(d)

    def test_discrepancy(self):
        d=read()
        d['rows'][0]['approved']=not d['rows'][0]['approved']
        with self.assertRaisesRegex(ValueError,'screen'):verify(d)

    def test_probabilities(self):
        d=read()
        d['rows'][0]['q1']=1.01
        with self.assertRaisesRegex(ValueError,'risk'):verify(d)

    def test_projection(self):
        d=read()
        self.assertEqual(d['records'],1153)
        a=verify(d)
        self.assertEqual((a['issued'],a['primary']['n'],a['primary']['events'],a['excluded']),(288,193,63,95))
        self.assertEqual(a['two_year'],[16,48])
        s=a['post_test']['alert']
        self.assertEqual((s['issued'],s['approved'],s['excluded'],s['hits'],s['provisional']),(66,34,32,16,27))
        self.assertEqual(a['post_test']['other']['excluded_pct'],28.4)
        self.assertEqual(s['excluded_pct'],48.5)
        self.assertEqual(a['worst'],'2022-11-21')
        self.assertAlmostEqual(a['primary']['gain'],-.001292308013,12)
        self.assertEqual([round(a['primary'][k],6) for k in ['low3','high3','low6','high6']],[-.003975,.001011,-.003961,-.000062])
        self.assertEqual([round(a['primary'][k],6) for k in ['shrink','q0','q1','pool']],[.213525,.217385,.218677,.221810])
        self.assertEqual([round(a['mae'][k],3) for k in ('median','p','base','outside')],[3.474,4.223,3.528,4.14])

    def test_calibration_and_policy(self):
        d=read()
        rows=[r for r in d['rows'] if r['approved']]
        for a in d['calibration']:
            k=a['model']
            s=[r for r in rows if int(r[k]*5)==round(float(a['lower'])*5)]
            self.assertEqual(len(s),int(a['n']))
            if s:
                self.assertAlmostEqual(sum(map(fail,s))/len(s),float(a['observed']),11)
                self.assertAlmostEqual(sum(x[k] for x in s)/len(s),float(a['pred']),11)
        for a in d['deferral']:
            if a['rule'].startswith('frozen'):
                k=a['model']
                kept=[r for r in rows if r[k]<=d['cutoffs'][k]]
                self.assertAlmostEqual(sum(abs(r['p']-r['y']) for r in kept)/len(kept),float(a['mae']),10)
                self.assertAlmostEqual(sum(map(fail,kept))/len(kept),float(a['failure_rate']),10)

    def test_review_diagnostics(self):
        rows=read()['rows']
        exc=[r for r in rows if not r['approved']]
        self.assertEqual(sum(r['gap']<0 for r in exc),81)
        self.assertEqual(max(exc,key=lambda r:abs(r['gap']))['gap'],-149593400)
        self.assertEqual([sum(r['approved'] and r['term']==2 and r['auction'].startswith(str(y)) for r in rows) for y in range(2022,2026)],[5,2,2,7])

    def test_demo(self):
        self.assertEqual(payload(),(ROOT/'demo/records.js').read_bytes())
        data=json.loads(payload().decode().removeprefix('const research = ').rstrip(';\n'))
        self.assertTrue(all({'gap','release','y','approved'}.isdisjoint(r) for r in data['now']))
        self.assertEqual(len(data['now']),len(data['later']))

    def test_report_generation(self):
        self.assertEqual(report(read()),(ROOT/'results/verified.json').read_text(encoding='utf8'))
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)
            for key in ('src','results','scripts'):shutil.copytree(ROOT/key,out/key)
            subprocess.run([sys.executable,'-B','scripts/tables.py'],cwd=tmp,check=True)
            tables=list((ROOT/'paper/tables').glob('*.tex'))
            self.assertEqual(len(tables),8)
            for p in tables:self.assertEqual(p.read_bytes(),(out/'paper/tables'/p.name).read_bytes())

    def test_panels(self):
        with (ROOT/'figures/sources.csv').open(encoding='utf8') as f:
            panels=list(csv.DictReader(f))
        self.assertEqual(len(panels),12)
        for panel in panels:
            for ext in ('.pdf','.png','.svg'):
                self.assertTrue((ROOT/'figures'/(panel['figure']+ext)).is_file())

if __name__=='__main__':unittest.main()
