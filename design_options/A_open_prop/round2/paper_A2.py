from pathlib import Path
import json, os, sys, math
import numpy as np
H=Path(__file__).resolve().parent
A=H.parent
sys.path[:0]=[str(A/'legacy'),str(A)]
import options_study as old
import structure as S
from scipy.optimize import lsq_linear
def read(p):return json.loads(p.read_text(encoding='utf8'))
def save(name,v):
    (H/name).write_text(json.dumps(v,allow_nan=False,separators=(',',':'),default=lambda v:v.tolist()))
B=read(A.parent/'B_program/search/final_shape/light_run/confirm/frozen.json')['cases']['revised']
p,info=old.build(old.OPT['A11w'])
G=9.80665
def moments(it):
    mass=sum(v[0] for v in it.values())
    x=sum(m*s for m,s,_,_ in it.values())/mass
    iw=it['wing'][0]*old.D.SPAN**2*.8/12
    iy=sum(m*((s-x)**2+l*l/12+r*r/2) for m,s,l,r in it.values())
    return dict(m=mass,xcg=x,ixx=iw+sum(m*r*r for m,_,_,r in it.values()),iyy=iy,izz=iy+iw)

# Each corner has two clevis planes at ±10 mm axially. Pins sit on lines
# through the ground contact, 40 mm up the line, so the pad needs no couple.
anc=S.anchors.copy();anc[:,0]+=[0,.010,-.010]
dirs=anc-S.foot
unit=dirs/np.linalg.norm(dirs,axis=1)[:,None]
pins=S.foot+.040*unit
length=np.linalg.norm(anc-pins,axis=1)
od=np.array([.010,.008,.008])
area,J=S.section(od,od-.002)
def mass():
    raw=info['items']; b=B['info']['items'].copy()
    original=read(A/'A11w_root.json')['layouts'][0]['parts_before_shift']
    it={k:v for k,v in raw.items() if k not in ('legs','ring or frame','vanes','vane servos')}
    for n in ['front pack','rear pack']:it[n]=(.635,raw[n][1],.139,.02)
    it['speed controller']=(.180,.760,.0927,.020)
    common={'nose':(.020,.045,.09,.03),'hub':(.010,.905,.018,.02),
        'horns and bearings':(.0093,1.0293,.02,.065),'ring or equivalent supports':(.025,.930,.17,.15),
        'wing mount':(.020,.60,.04,.04)}
    for k in [*old.MISSING,'wiring']:assert abs(b[k][0]-it[k][0])<1e-10
    b.pop('unweighed vane fittings provision')
    b.update(common)
    it.update(common)
    gear={}
    for j,key in enumerate(['mains','brace plus','brace minus']):
        pts=np.array([pins[j],anc[j]])
        r2=(np.sum(pts[:,1:]**2)+pts[0,1:]@pts[1,1:])/3
        gear[key]=(4*1600*area[j]*length[j],pts[:,0].mean(),abs(np.diff(pts[:,0])[0]),math.sqrt(r2))
    gear.update({'pads and foot spiders':(.064,1.120,.04,.42),'sleeves':(.024,.99,.25,.30),
        '24 inserts':(.048,.987,.15,.29),'24 clevises with pins':(.072,.987,.15,.29),
        'bulkhead brackets':(.048,.845,.02,.10),'anchor rails':(4*.145*56e-6*2700,.9175,.145,.1555),'radial beams':(4*.1145*56e-6*2700,.845,.010,.104)})
    cage={'extended arms and joints':(.095,.945,.230,.14),'front cross and pivots':(.020,1.010,.004,.09),
          'rear cross and pivots':(.020,1.075,.004,.09),'rotated row adapters':(.024,1.075,.01,.148)}
    for i,x in enumerate([1.010,1.075]):
        for k,g,dx,l,r in [('panels with shafts',30,.015,.060,.066),('X08',35.6,0,.0295,.122),
                              ('saddles',20,0,.030,.122),('links',6,0,.025,.110),('leads',8,-.12,.24,.14)]:
            cage[f'{k} row {i+1}']=(g*.001,x+dx,l,r)
    it.update(gear);it.update(cage)
    compare={}
    for key,drop,add in [('common',[],common),('power',['front pack','rear pack','speed controller'],{k:it[k] for k in ('front pack','rear pack','speed controller')}),
        ('landing',['legs'],gear),('cage',['ring or frame','vane servos','vanes'],cage)]:
        compare[key]=moments({**{k:v for k,v in raw.items() if k not in drop},**add})['m']-p.m
    mm=moments(it)
    assert abs(mm['m']-p.m-sum(compare.values()))<1e-10
    sn=np.sqrt(1-unit[:,0]**2)
    cdleg=4*1.1*sum(od*length*sn**3*[.35,1,1])
    cdcage=1.1*(8*.1555*.004+8*.008*.025+4*.010*.1145)+.012*8*.069*.06
    side=2*1.2*.024*length[0]+2*1.1*.012*length[0]*abs(unit[0,0])**3+4*1.1*.008*sum(length[1:])*.6
    return dict(items=it,legacy=moments(raw),A4=original,delta_kg=compare,A8=mm,
        common_g={k:it[k][0]*1000 for k in [*old.MISSING,'wiring',*common]},B_frozen=B['model']['m'],
        B_common=moments(b),B_common_items=b,drag=dict(legacy=p.cda,leg=cdleg,cage=cdcage,legside=side,
        cda=p.cda-.0009-info['leg']['cda']+cdleg+cdcage))

def balance(data):
    cg=np.array(read(A/'historical_cg_m.json'))
    assert len(cg)==200
    it=data['items'].copy();base=it.copy()
    radial=[39-math.hypot(24.5,25),39-math.hypot(23.8,14.5)]
    layouts=[]
    for n in (4,6,8,10,12):
        target=info['xnp']-p.mac*n/100
        def place(e):
            it['speed controller']=(.18,e,.0927,.02)
            m=moments(it)
            shift=(target-m['xcg'])*m['m']/1.27
            for k in ['front pack','rear pack']:it[k]=(.635,it[k][1]+shift,.139,.02)
            f,r=[it[k][1] for k in ['front pack','rear pack']]
            gaps=np.array([[.230,f-.0705],[f+.0705,.565],[.605,r-.0705],[r+.0705,.800]])
            return f,r,gaps
        f,r,gaps=place(.760)
        overlap=max(0,min(r+.0705,.80735)-max(r-.0705,.71265))
        # Solve centring in each free bay analytically, accept only the widest bay at the resulting CG.
        candidates=[]
        for j in range(4):
            e=.760
            for _ in range(24):
                f,r,gaps=place(e);e=gaps[j].mean()
            f,r,gaps=place(e)
            if np.argmax(np.diff(gaps,axis=1))!=j:continue
            gaps_mm=1000*np.r_[np.delete(np.diff(gaps,axis=1).ravel(),j),e-.04735-gaps[j,0],gaps[j,1]-e-.04735]
            m=moments(it)
            candidates.append(dict(positions_mm=np.array([f,r,e])*1000,gaps_mm=gaps_mm,model=m,
              shift_mm=(f-base['front pack'][1])*1e3,margin=(info['xnp']-m['xcg'])/p.mac,fit=bool(min(*gaps_mm,*radial)>=1)))
        layouts.append(dict(target=n,spare=n-4,below4=sum(n/100-cg/p.mac<.04),below0=sum(n/100-cg/p.mac<0),
            overlap760_mm=1000*overlap,radial_mm=radial,solutions=candidates))
    return layouts

def landing(m):
    F=m*(G+1.5**2/.060)
    buck=np.pi**2*90e9*J/length**2
    rows=[];nodes=[];segments=[]
    # Main bracket reacts to bulkhead in radial and circumferential directions,
    # lower bracket via axial rail and hoop shear. Include both adjacent braces there.
    for i in range(4):
        def rot(a):
            c,s=np.cos(a),np.sin(a)
            return np.array([[1,0,0],[0,c,-s],[0,s,c]])
        R=rot(i*np.pi/2)
        for j in (1,2):segments.append((R@pins[j],R@anc[j]))
        for name,mat in [('foot',unit),('main',np.array([unit[0],[0,1,0],[0,0,1]])),
            ('lower',np.array([rot(-np.pi/2)@unit[1],rot(np.pi/2)@unit[2],[1,0,0],[0,0,1]]))]:
            nodes.append([i,name,np.linalg.matrix_rank(mat@R.T),np.linalg.cond(mat@R.T)])
    def gap(a,b,c,d):
        M=np.array([a-b,d-c]).T
        return np.linalg.norm(M@lsq_linear(M,d-b,bounds=(0,1)).x+b-d)-.008
    crossing=min(gap(*a,*b) for i,a in enumerate(segments) for b in segments[:i])
    for h in (0,.25,.5):
        for deg in range(0,360,15):
            t=np.deg2rad(deg)
            external=F*np.array([-1,h*np.cos(t),h*np.sin(t)])
            forces=np.linalg.solve(unit.T,-external)
            f=forces[:,None]*unit
            offset=anc-S.anchors
            M=np.cross(offset,-f)
            footM=np.cross(pins-S.foot,f).sum(axis=0)
            # Each support frame transfers the resultant to its own rim connection.
            roots=np.array([[.845,.041,0],[.845,0,.041],[.845,0,-.041]])
            bending=np.cross(anc-roots,-f)
            rows.append(dict(h=h,az=deg,N=forces,pin_Nm=np.linalg.norm(M,axis=1),
                root_Nm=bending,res_N=np.linalg.norm(sum(f)+external),res_Nm=np.linalg.norm(footM)))
    loads=np.array([r['N'] for r in rows])
    C=np.maximum(-loads.min(axis=0),0);T=np.maximum(loads.max(axis=0),0)
    peak=np.maximum(C,T)
    # Include a 1 mm insert eccentricity plus axial stress at each tube wall.
    tube=peak/area+peak*.001*od/2/J
    pin=peak/(2*np.pi*.003**2/4)
    bearing=peak/(2*.002*.003)
    lug=np.max([r['pin_Nm'] for r in rows],axis=0)+peak*.003
    # Two 2 x 12 mm cheeks. Rail 10 mm radial x 20 mm circumferential, 1 mm wall.
    lugstress=lug/(2*.002*.012**2/6)
    root=np.array([r['root_Nm'] for r in rows])
    root_peak=np.linalg.norm(root,axis=2).max(axis=0)
    # Radial beam y on main and +/-z at neighbouring mounts.
    Mu=np.column_stack([abs(root[:,0,2]),abs(root[:,1,1]),abs(root[:,2,1])])
    Mv=abs(root[:,:,0])
    Zstrong=(.010*.020**3-.008*.018**3)/(.020*6)
    Z=(.020*.010**3-.018*.008**3)/(.010*6)
    def ratio(a,b):return [float(x/y) if y>0 else None for x,y in zip(np.broadcast_to(a,b.shape),b)]
    return dict(m=m,vertical=F,nodes=nodes,pins=pins,anchors=anc,length=length,cross_gap=crossing,
       clevis_centres_mm=min(np.linalg.norm(a-b)*1000 for i,a in enumerate(pins) for b in pins[:i]),
       Fmax=peak,compression=C,tension=T,euler=buck,SF_euler=ratio(buck,C),SF_comp=ratio(150e6*area,C),
       SF_tension=ratio(150e6*area,T),SF_combined=150e6/tube,SF_pin=100e6/pin,SF_bearing=100e6/bearing,
       SF_lug=120e6/lugstress,root_peak=root_peak,SF_root=120e6/np.max(Mu/Z+Mv/Zstrong,axis=0),offset_peak=np.max([r['pin_Nm'] for r in rows],axis=0),
       static_gap_mm=[S.disc_clear(a,b,c) for a,b,c in zip(pins,anc,(.012,.004,.004))],
       mu_required=max(r['h'] for r in rows),mu_assumed=.50,rows=rows)
if __name__=='__main__':
    data=mass();data['layouts']=balance(data);save('installed.json',data)
    print(data['A8'],data['B_common'],data['drag'],data['delta_kg'])
    for z in data['layouts']:print(z['target'],z['below4'],z['below0'],[(r['positions_mm'].round(2),r['gaps_mm'].round(2)) for r in z['solutions']])
    d=landing(data['A8']['m']);save('landing.json',d)
    print({k:v for k,v in d.items() if k not in ['rows','pins','anchors']})
    print('max equilibrium residuals',max(r['res_N'] for r in d['rows']),max(r['res_Nm'] for r in d['rows']))
