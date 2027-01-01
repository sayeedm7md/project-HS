"""Read-only preflight inventory. No flights, locks, or allocations."""
import os,re,json
from pathlib import Path
here=Path(__file__).resolve().parent
root=here.parent
bands={'confirmation':(31000,31199),'final':(12000,12399),'spare':(33000,33399)}
skip={'.git','__pycache__','node_modules','site-packages','numba_cache','cache'}
audit=dict(scope=str(root),files=0,skipped_names=sorted(skip),errors=[],matches=[])
def onerror(exc):
    audit['errors'].append(str(exc))
pattern=re.compile(rb'["\x27]?(?:seed|first_seed|seed_start|seed_end|last_seed|start_seed|end_seed|seed_first|seed_last)["\x27]?\s*[:=]\s*["\x27]?(\d+)\b',re.I)
def band(n): return next((k for k,(lo,hi) in bands.items() if lo<=n<=hi),None)
for folder,dirs,files in os.walk(root,onerror=onerror):
    dirs[:]=[d for d in dirs if d not in skip]
    for name in files:
        p=Path(folder)/name
        if p.suffix.lower() not in ('.json','.jsonl','.csv','.ndjson') or p==here/'audit.json':continue
        hits=set()
        try:
            with p.open('rb') as f:
                head=f.readline()
                if p.suffix.lower()=='.csv':
                    cols=[j for j,k in enumerate(head.split(b',')) if k.strip(b' "\r\n').lower()==b'seed']
                    if cols:
                        import csv,io
                        for row in csv.reader(io.TextIOWrapper(f,encoding="utf-8-sig",errors='replace')):
                            for j in cols:
                                if len(row)>j and row[j].isdecimal() and band(int(row[j])): hits.add(int(row[j]))
                else:
                    f.seek(0)
                    tail=b''
                    while data:=f.read(1024*1024):
                        for match in pattern.finditer(tail+data):
                            n=int(match[1])
                            if band(n):hits.add(n)
                        tail=data[-100:]
            audit['files']+=1
            if hits:audit['matches'].append([str(p.relative_to(root)),sorted(hits)])
        except OSError as e:onerror(e)
audit['ranges']=bands
audit['note']='Named seed fields only. Unreadable locations, unlabelled arrays and unlogged runs cannot be cleared. Rerun and verify before allocation.'
(here/'audit.json').write_text(json.dumps(audit,indent=2))
print(audit['files'],len(audit['errors']),len(audit['matches']),str(audit['matches'])[:250])

