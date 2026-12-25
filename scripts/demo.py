"""Keep results available offline, without a web server."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from auctionlens.verify import ROOT, read, verify

def payload():
    d=read()
    obj={k:d[k] for k in ('cutoffs','calibration','deferral','risks')}
    later={'approved','y','gap','release'}
    obj['now']=[{k:v for k,v in r.items() if k not in later} for r in d['rows']]
    obj['later']=[{k:v for k,v in r.items() if k in later} for r in d['rows']]
    obj['audit']=verify(d)
    return ('const research = '+json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False)+';\n').encode()

if __name__=='__main__':
    (ROOT/'demo/records.js').write_bytes(payload())
