"""External Gmsh + CalculiX component study. N, mm, MPa. No flight or assembly sign-off."""
from pathlib import Path
import json,math,os,re,subprocess
import numpy as np
H=Path(__file__).resolve().parent
leg=json.loads((H/'landing.json').read_text())
air=json.loads((H/'torque.json').read_text())
out=H/'fea_output'
def chunk(ids):
    return '\n'.join(','.join(map(str,ids[i:i+12])) for i in range(0,len(ids),12))
def make(kind,level,folder):
    import gmsh
    gmsh.initialize()
    gmsh.option.setNumber('General.Terminal',0)
    gmsh.option.setNumber('General.NumThreads',1)
    gmsh.model.add(kind)
    occ=gmsh.model.occ
    def tube(start,delta,r,t):
        def cyl(radius):return [(3,occ.addCylinder(*start,*delta,radius))]
        return occ.cut(cyl(r),cyl(r-t))[0]
    isleg=kind in ['main','plus','minus']
    if isleg:
        i=['main','plus','minus'].index(kind)
        L=1000*leg['length'][i]
        tube((0,0,0),(L,0,0),5 if i==0 else 4,1)
        h=2.4/level
    elif kind=='lug':
        # Single 2 mm cheek. Load is half of double shear. Bore model omits contact.
        plate=occ.addBox(0,-6,-1,19,12,2)
        pin=occ.addCylinder(13,0,-2,0,0,4,1.5)
        occ.cut([(3,plate)],[(3,pin)])
        h=1/level
    elif kind=='frame':
        # Radial beam supporting main pin, rectangular hollow extrusion.
        occ.cut([(3,occ.addBox(0,-5,-10,114.5,10,20))],[(3,occ.addBox(-1,-4,-9,117,8,18))])
        h=2.4/level
    else:
        # One fixed-root sector, two radial crosses unfolded into its plane.
        # Overlap at elbows models a bonded, rigid transfer, not pin compliance.
        a=tube((0,41,0),(0,114.5,0),5,1)
        b=tube((0,155.5,0),(235,0,0),5,1)
        items=[b]+[tube((x,155.5,0),(0,-127.5,0),2,.5) for x in (165,230)]
        for part in items:a=occ.fuse(a,part)[0]
        h=2.2/level
    occ.synchronize()
    assert len(gmsh.model.getEntities(3))==1
    gmsh.option.setNumber('Mesh.MeshSizeMax',h)
    gmsh.option.setNumber('Mesh.MeshSizeMin',h*.45)
    gmsh.option.setNumber('Mesh.MeshSizeFromCurvature',12*level)
    gmsh.model.mesh.generate(3)
    gmsh.model.mesh.setOrder(2)
    ids,xyz,_=gmsh.model.mesh.getNodes()
    xyz=xyz.reshape(-1,3)
    gmsh.write(str(folder/'mesh.inp'))
    gmsh.finalize()
    mesh=[]; keep=False;elements=[]
    for line in (folder/'mesh.inp').read_text().splitlines():
        if line.startswith('*'):
            keep=line.upper().startswith('*ELEMENT') and 'C3D10' in line.upper()
            continue
        if keep and line.strip():
            row=list(map(int,line.rstrip(', ').split(',')))
            assert len(row)==11
            elements.append(row)
    assert elements
    used={n for row in elements for n in row[1:]}
    nodes={int(n):pt for n,pt in zip(ids,xyz) if int(n) in used}
    def group(test):
        s=[n for n,(x,y,z) in nodes.items() if test(x,y,z)]
        assert s
        return s
    E=70000 if kind in ('lug','frame') else 90000
    deck=['*HEADING',kind,'*NODE']+[f'{n},{x:.10g},{y:.10g},{z:.10g}' for n,(x,y,z) in nodes.items()]
    if isleg:
        r=max(nodes)+1
        deck.extend([f'{r},0,0,0',f'{r+1},{L},0,0',f'{r+2},0,0,0',f'{r+3},{L},0,0'])
    deck+=['*ELEMENT,TYPE=C3D10,ELSET=PART']+[','.join(map(str,v)) for v in elements]
    deck+=['*MATERIAL,NAME=MAT','*ELASTIC',f'{E},0.3','*SOLID SECTION,ELSET=PART,MATERIAL=MAT']
    loads=[]
    def put(s,v):
        for n in s:
            for dof,val in enumerate(v,1):
                if val:loads.append(f'{n},{dof},{val/len(s):.12g}')
    if isleg:
        for j,x0 in enumerate([0,L]):
            deck += [f'*NSET,NSET=END{j}',chunk(group(lambda x,y,z:abs(x-x0)<1e-5)),
                     f'*RIGID BODY,NSET=END{j},REF NODE={r+j},ROT NODE={r+2+j}']
        deck+=['*BOUNDARY',f'{r},1,3',f'{r+1},2,3',f'{r+2},1,1']
        put([r+1],[-leg['compression'][i],0,0])
    else:
        deck+=['*NSET,NSET=ROOT',chunk(group(lambda x,y,z:abs((y-41) if kind.startswith('cage') else x)<1e-6)),
               '*BOUNDARY','ROOT,1,3']
        if kind=='lug':
            bore=group(lambda x,y,z:abs(math.hypot(x-13,y)-1.5)<1e-5 and x>13)
            put(bore,[max(leg['Fmax'])/2,0,0])
        elif kind=='frame':
            end=group(lambda x,y,z:abs(x-114.5)<1e-5)
            f=np.array(leg['anchors'][0])-np.array(leg['pins'][0])
            f*=leg['compression'][0]/np.linalg.norm(f)
            put(end,[f[1],f[0],0])
        else:
            for x0 in [165,230]:
                ring=group(lambda x,y,z:abs(x-x0)<2.01 and abs(y-62.5)<2.0)
                if kind=='cage_land':
                    # Quarter of the cage divided over the two mounts, landing acceleration.
                    m=sum(v[0] for k,v in json.loads((H/'installed.json').read_text())['items'].items()
                          if 'row ' in k or 'cross' in k or k.startswith('extended arms'))/8
                    put(ring,[47.30665*m,-23.653325*m,0])
                else:
                    thrust=next(a['available_T'] for a in air if a['name']=='A8')
                    normal=thrust/(math.pi*(.1397**2-.0225**2))*.069*.060*2*math.sin(math.radians(35))
                    put(ring,[.5*normal,0,normal])
    deck+=['*STEP','*STATIC','*CLOAD',*loads,'*NODE FILE','U','*EL FILE','S,E','*END STEP']
    if isleg:
        # Independent linear perturbation about the unloaded structure.
        deck+=['*STEP','*BUCKLE','2','*CLOAD,OP=NEW',*loads,'*END STEP']
    (folder/'case.inp').write_text('\n'.join(deck)+'\n')
    return len(elements)
def parse(folder,buckle):
    fields={};active=None
    for line in (folder/'case.frd').read_text(errors='replace').splitlines():
        if line.startswith(' -4'):
            k=line.split()[1]
            active=k if k in ('DISP','STRESS','TOSTRAIN','MESTRAIN') and k not in fields else None
            if active:fields[active]=0.
        elif active and line.startswith(' -1'):
            nums=[float(line[q:q+12]) for q in range(13,len(line.rstrip()),12) if line[q:q+12].strip()]
            assert nums and np.isfinite(nums).all()
            value=np.linalg.norm(nums) if active=='DISP' else max(map(abs,nums))
            fields[active]=max(fields[active],float(value))
    assert 'DISP' in fields and 'STRESS' in fields and any('STRAIN' in k for k in fields)
    if buckle:
        dat=(folder/'case.dat').read_text()
        table=re.split('B U C K L I N G',dat,flags=re.I)
        assert len(table)>1
        fields['first_factor']=float(re.search(r'^\s*1\s+([-+.\dEe]+)',table[-1],re.M)[1])
    return fields
def main():
    report={}
    for name in ['main','plus','minus','lug','frame','cage_land','cage_power']:
        runs=[]
        for level in [1,2]:
            folder=out/f'{name}_{level}'
            folder.mkdir(exist_ok=True,parents=True)
            ne=make(name,level,folder)
            proc=subprocess.run(['ccx','-i','case'],cwd=folder,capture_output=True,text=True,timeout=1200)
            log=proc.stdout+proc.stderr
            (folder/'solver.log').write_text(log)
            if proc.returncode or 'Job finished' not in log or '*ERROR' in log:raise RuntimeError(str(folder))
            runs.append(dict(elements=ne,**parse(folder,name in ('main','plus','minus'))))
        report[name]=dict(runs=runs,relative_change={k:abs(v-runs[0][k])/abs(v) for k,v in runs[1].items() if v and k!='elements'})
        (out/'components.json').write_text(json.dumps(report,indent=2,allow_nan=False))
        print(name,'complete')
if __name__=='__main__':main()
