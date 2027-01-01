from pathlib import Path
import json,sys,subprocess,csv,hashlib
root=Path(__file__).resolve().parent
base=root/'legacy'
sys.path.insert(0,str(base))
import options_study as o
results=base/'results'
ref=json.loads((results/'OPT_facts.json').read_text())
calm=json.loads((results/'OPT_fly_10000_185210.json').read_text())
out={}
for k in ['A11w','A11nw']:
    facts=o.facts(k)
    m=o.job((k,-1,o.gains(k),1.))
    got=dict(calm_done=m["completed"],calm_full=m["full"],calm_reserve=round(100*float(m["reserve"]),1),calm_min_tw=round(m["min_thrust_ratio"],3),calm_vane_over_s=round(m["vane_over_limit_s"],2),calm_height_dev=round(m["height_dev_m"],1),max_A=round(m["max_current_A"],1))
    diffs={n:[x,y[n]] for data,y in [(facts,ref[k]),(got,calm[k])] for n,x in data.items() if x!=y[n]}
    out[k]=dict(facts=facts,calm=m,comparison=got,differences=diffs,passed=not diffs,gains=o.gains(k).tolist())
    print(k,diffs,got)
subprocess.run([sys.executable,str(base/'verification/trim_regression.py')],stdout=subprocess.DEVNULL,check=True)
rows=list(csv.DictReader((base/'verification/trim_regression.csv').open()))
out['V2']=dict(count=len(rows),passed=bool(rows) and all(r['passed']=='True' for r in rows))
print(out['V2'])
out['sha256']={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [*base.glob('*.py'),*base.glob('gains/*.json'),*results.glob('OPT*.json'),*root.glob('lr1/*.py'),root/'lr1a1/out/trim_points.json']}
(root/'regression.json').write_text(json.dumps(out,indent=2,default=float))
assert all(out[k]['passed'] for k in ['A11w','A11nw','V2'])
