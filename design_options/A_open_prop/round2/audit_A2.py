"""Read-only tree scan followed by an exclusive, all-block reservation on --lock."""
import sys,os,json,re,csv,hashlib,math,functools
from pathlib import Path
from collections import Counter
import numpy as np
H=Path(__file__).resolve().parent
A=H.parent
R=A.parent
sys.path.insert(0,str(A/'legacy'))
import trials
def digest(x):return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
@functools.lru_cache(None)
def sample(i):
    o,w,d,g,t,_=trials.sample(i)
    v=[o,w,d,g.tolist(),t]
    return digest([i]+v),digest(v),o['dcg']
def spans(s):
    out=[]
    for i in sorted(s):
        if out and out[-1][1]+1==i:out[-1][1]=i
        else:out.append([i,i])
    return out
def main():
    old=[Path(x.split("'")[1]) for x in json.loads((A/'audit.json').read_text())['errors']]
    errors=[]; temp={}
    for p in old:
        try:temp[str(p.relative_to(R))]=f'opened ({len(list(p.iterdir()))} entries)'
        except OSError as e:temp[str(p.relative_to(R))]='UNRESOLVED '+str(e.winerror)
    used=set(); seen=set(); count=Counter(); evidence={}; mismatches=[]; hashes=set(); mentions=[]
    field=re.compile(r'''["']?\b(?:seed|cg_index|cg_seed|sampler_index|seed_start|seed_end|first_seed|last_seed|start_seed|end_seed|seed_first|seed_last)["']?\s*[:=]\s*["']?(\d{1,8})\b''',re.I)
    ranges=re.compile(r'(?i)(?:(?:seeds?|indices|block|reserv\w*|sampl\w*|draws?|confirmation|final|screen\w*|tun\w*|cg)\b[^\n\d]{0,42}|\b)(\d{1,6})\s*(?:[–—-]|\.\.|\bto\b)\s*(\d{1,6})\b')
    arrays=re.compile(r'"(?:seeds|seed_range|cg_indices|sampler_indices|bounds)"\s*:\s*\[([\d,\s]+)\]',re.I)
    draws=re.compile(r'"(?:draw|draw_hash|draw_sha256)"\s*:\s*"([a-f0-9]{64})"',re.I)
    def err(e):
        if Path(e.filename) not in old:errors.append(str(e))
    def add(lo,hi):
        if 0<=lo<=hi<=100000:local.update(range(lo,hi+1))
    for root,dirs,files in os.walk(R,onerror=err):
        dirs[:]=[d for d in dirs if d not in {'.git','node_modules','site-packages','__pycache__','numba_cache'} and Path(root)/d!=H]
        for name in files:
            p=Path(root)/name; rel=p.relative_to(R).as_posix(); ext=p.suffix.lower()
            if ext not in '.json .jsonl .ndjson .log .md .txt .lock .py .csv .ps1 .js .sh .out .yaml .yml .npz .html'.split():continue
            local=set()
            try:
                count[ext]+=1
                if ext=='.npz':
                    with np.load(p,allow_pickle=False) as z:
                        for k in z.files:
                            if k.lower() in ('seed','seeds','cg_index','sampler_index'):local.update(map(int,z[k].flat))
                else:
                    raw=p.read_bytes()
                    s=raw.decode('utf16' if raw[:2] in (b'\xff\xfe',b'\xfe\xff') else 'utf-8-sig',errors='replace')
                    if ext=='.csv':
                        for row in csv.DictReader(s.splitlines()):
                            for k,v in row.items():
                                if k and k.lower() in ('seed','cg_index','sampler_index') and v and v.isdecimal():local.add(int(v))
                    if re.search('seed|draw|sampl|indices|cg_index|reserv|bounds',s.lower()):
                        ids={int(i) for i in field.findall(s)}
                        local.update(ids);seen.update(ids)
                        for a in arrays.findall(s):
                            ns=list(map(int,re.findall(r'\d+',a)))
                            if len(ns)==2:add(*ns)
                            else:local.update(ns)
                        hashes.update(draws.findall(s))
                        if ext in ('.jsonl','.ndjson'):
                            for line in s.splitlines():
                                if draws.search(line):
                                    r=json.loads(line);i=int(r['seed']);count['verified_rows']+=1
                                    if sample(i)[0]!=draws.search(line)[1]:mismatches.append([rel,i])
                        for line in s.splitlines():
                            if rel in ('A_program/gpt_prompt3.txt','A_program/gpt_run3.log'):continue # current instructions and console, named records still checked
                            if rel=='A_program/gpt_run2.log' and 'Proposed inclusive seeds' in line:continue
                            if 'list(range(900, 940))' in line:add(900,939)
                            if len(line)>3000 or not re.search(r'(?i)seed|reserv|sampl|cg.index|indices|draw|confirmation|block|final|screen|tun(?:e|ing)',line):continue
                            if 'draw 77 to 83 A' in line:continue # motor current, catalog.md
                            for a,b in ranges.findall(line):
                                if int(b)>int(a) and (len(b)>=4 and int(a)>=1000 or re.search(r'(?i)(?:seeds?|indices|draws?|tuning|screening|range)\D{0,15}'+a+r'\b',line)):add(int(a),int(b))
                            for a,b in re.findall(r'\brange\((\d+),\s*(\d+)\)',line):add(int(a),int(b)-1)
                            for a in re.findall(r'\b(?:sample|range)\((\d+)\)',line):
                                if 'range('+a+')' in line:
                                    if re.search(r'(?i)seeds?\s*=\s*range|random_trial|total\(',line) and int(a)<=1000:add(0,int(a)-1)
                                elif 'sample('+a+')' in line:local.add(int(a))
                            if re.search(r'\b(?:9\d\d|41[01]\d\d|42[0-3]\d\d)\b',line) and len(line)<600:
                                mentions.append((rel,line[:155]))
                if local:evidence[rel]=spans(local)
                used.update(local)
            except Exception as e:errors.append([rel,str(e)])
    used.update(range(18000,18200))
    used.update(range(0,24));used.update(range(100,940)) # legacy/tune, options_study, train_ai including validation
    used.update(range(1000,1200));used.update(range(11000,18200))
    assert np.allclose([sample(i)[2] for i in range(18000,18200)],json.loads((A/'historical_cg_m.json').read_text()),rtol=0,atol=1e-15)
    blocks={}; busy=used.copy()
    for k,n in [('screen',64),('tune',24)]:
        for i in range(1001-n):
            band=range(i,i+n)
            if busy.isdisjoint(band):
                blocks[k]=[i,i+n-1];busy.update(band);break
    blocks.update(confirm=[41000,41199],final_1=[42000,42199],final_143=[42200,42399])
    new=[i for a,b in blocks.values() for i in range(a,b+1)]
    prior=[sample(i) for i in used if 0<=i<=100000]
    collisions=[sorted(set(new)&used)]
    for j in range(3):
        values=[sample(i)[j] for i in new]
        oldvalues={row[j] for row in prior}
        if j==0:oldvalues.update(hashes)
        collisions.append([i for i,x in zip(new,values) if x in oldvalues or values.count(x)>1])
    ok=len(new)==688 and len(set(new))==688 and not any(collisions) and not errors and not mismatches and len(temp)==49
    report=dict(files=count,old_temp=temp,other_errors=errors,known=spans(used),named=spans(seen),sources=evidence,
                reviewed_mentions=sorted(set(mentions))[:50],hash_count=len(hashes),bad_hash_count=len(mismatches),examples=mismatches[:3],
                proposed_rejected=[len(used.intersection(range(700,764))),len(used.intersection(range(800,824)))],
                proposed=blocks,collisions=collisions,clear=ok,draw_checks=['index','paired_b hash','draw without seed','CG offset, sample position 7'],
                scope='RingResearch except dependencies, VCS, compiled caches and current round output. Unlogged activity cannot be excluded. See RESULTS_A2 for unresolved path scope.')
    destination=H/('audit_recheck.json' if (H/'seeds_A2.lock').exists() else 'audit_A2.json')
    destination.write_text(json.dumps(report,indent=1))
    print(count,errors[:2],report['known'][:30],blocks,'clear',ok,'bad hashes',len(mismatches),'collisions',list(map(len,collisions)))
    if '--lock' in sys.argv:
        assert ok
        with (H/'seeds_A2.lock').open('x') as f:
            json.dump(dict(blocks=blocks,paired=['A','B'],loss=[0,.03],audit=digest(report),ordered_draws=digest([sample(i) for i in new]),status='reserved only'),f,indent=2)
if __name__=='__main__':main()
