"""Reproduce static Design A screens. Does not run any flight or claim any mission seed."""
from pathlib import Path
import json,sys,math,os
here=Path(__file__).resolve().parent
os.chdir(here)
for key in ['OMP_NUM_THREADS','NUMBA_NUM_THREADS','OPENBLAS_NUM_THREADS']:
    os.environ[key]='1'
os.environ['NUMBA_CACHE_DIR']=str(here/'cache')
os.environ['MPLCONFIGDIR']=str(here/'tmp')
sys.path.insert(0,str(here/'legacy'))
sys.dont_write_bytecode=True
import numpy as np
import options_study as old
import vanes as V, structure as S
def save(name,x):
    Path(name).write_text(json.dumps(x,indent=2,allow_nan=False,default=lambda v:v.tolist()),encoding='utf8')
def moments(items):
    m=sum(x[0] for x in items.values())
    cg=sum(x[0]*x[1] for x in items.values())/m
    pitch=sum(w*((x-cg)**2+l*l/12+r*r/2) for w,x,l,r in items.values())
    iw=items['wing'][0]*old.D.SPAN**2/12*.8
    roll=iw+sum(w*r*r for w,x,l,r in items.values())
    return dict(m=m,xcg=cg,ixx=roll,iyy=pitch,izz=pitch+iw)
def install(items,tray):
    it={k:v for k,v in items.items() if k not in ('ring or frame','vanes','vane servos')}
    it.update({'arms including joints':(.090,.933,.210,.140),
               'cross and pivots':(.020,1.055,.004,.09),
               'four panels and shafts':(.025,1.070,.060,.070),
               'X08 x4':(.0356,.785 if tray else 1.055,.0295,.025),
               'tray' if tray else 'saddles':(.020,.785 if tray else 1.055,.03,.025),
               'guided rods and leads' if tray else 'short rods and leads':(.026 if tray else .012,.940 if tray else 1.040,.20,.075)})
    return it
def draw(seed):
    if not 18000<=seed<18200: raise ValueError("only historical offsets")
    return old.TR.sample(seed)[0]['dcg']
def layout(key,tray,target,offsets):
    e=old.OPT[key]; p,info=old.build(e)
    base=info['items']
    it=install(base,tray)
    mount_only=moments(it)
    for n in ['front pack','rear pack']:
        it[n]=(.635,base[n][1],.139,.02)
    it['speed controller']=(.18,.76,.0927,.02)
    parts_only=moments(it)
    spar=(.545+e['wshift'],.585+e['wshift'])
    desired=info['xnp']-target*p.mac
    def place(esc):
        it['speed controller']=(.18,esc,.0927,.02)
        shift=(desired-moments(it)['xcg'])*moments(it)['m']/1.27
        for name in ('front pack','rear pack'):
            it[name]=(.635,it[name][1]+shift,.139,.02)
        f,r=[it[n][1] for n in ('front pack','rear pack')]
        gaps=[(.230,f-.0705),(f+.0705,spar[0]),(spar[1],r-.0705),(r+.0705,.769 if tray else .8)]
        return f,r,gaps
    f,r,gaps=place(.76)
    overlap=max(0,min(r+.0705,.80735)-max(r-.0705,.71265))
    esc=.760
    if overlap or esc+.04735>.8:
        for i in range(30):
            lo,hi=max(gaps,key=lambda pair:pair[1]-pair[0])
            esc=(lo+hi)/2
            f,r,gaps=place(esc)
    lo,hi=max(gaps,key=lambda pair:pair[1]-pair[0])
    gaps_mm=np.array([f-.0705-.23,spar[0]-f-.0705,r-.0705-spar[1],(.769 if tray else .8)-r-.0705,esc-.04735-lo,hi-esc-.04735])*1000
    radial_mm=[39-math.hypot(24.5,25),39-math.hypot(23.8,14.5)]
    mm=moments(it)
    margin=(info['xnp']-mm['xcg'])/p.mac
    # Shortest ideal broken line via edge of prohibited disc, no guide radius or bends.
    rod_min=math.hypot(905-800,149.7-39)+math.hypot(1055-905,149.7-45)
    return dict(key=key,tray=tray,target=target,legacy=moments(base),mount_only=mount_only,
        parts_before_shift=parts_only,model=mm,items=it,spar_mm=np.array(spar)*1000,pack_mm=np.array([f,r])*1000,
        shift_mm=(f-base['front pack'][1])*1000,esc_mm=1000*esc,old_site_overlap_mm=1000*overlap,
        fit=bool(min(*gaps_mm,*radial_mm)>=1 and margin>=.04-1e-12 and margin<=.16),
        radial_gaps_mm=radial_mm,axial_gaps_mm=gaps_mm,tray_rod_min_mm=rod_min if tray else None,
        neutral_m=info['xnp'],mac_m=p.mac,margin=margin,spare=margin-.04,
        below_four=int(sum(margin-offsets/p.mac<.04)),below_zero=int(sum(margin-offsets/p.mac<0)))
def static(z,pol):
    key=z['key']; p,info=old.build(old.OPT[key])
    m=z['model']['m']; W=m*old.G
    q=p.qres*(m/p.m)**1.5
    trims={str(k)+'_'+str(s):V.trim(W,q,pol,k,s) for k in [1.,.6] for s in [0,5]}
    volts,amps,thrust=old.M.full_power(p,p.cap*.5)
    full=old.M.full_power(p,0.)[2]
    drag=V.trim(thrust,q*thrust/W,pol,1.,5)['trim_drag_N']
    blockage=[dict(loss=l,sag_V=volts,amps=amps,net_N=thrust*(1-l)-drag,
        ratio=(thrust*(1-l)-drag)/W) for l in (0,.03)]
    leg=S.leg(m)
    mounted_g=45 if z['tray'] else 112.6
    cage={ev:[S.cage(n,mounted_g,full,ev) for n in [4,8]] for ev in ['landing','power']}
    return dict(weight_N=W,full_power_N=full,qres_Nm=q,legacy_axis_same_weight_N=old.M.vane_cap(p,W,0.),
                trims=trims,skew_5m_s_N=V.capacity(W,pol,cross=(5.,0.)),servo=V.servo(W),
                full_power_servo=V.servo(full),blockage=blockage,leg=leg,cage=cage)
def main():
    reg=json.loads(Path('regression.json').read_text())
    assert all(reg[k]['passed'] for k in ('A11w','A11nw','V2'))
    pol=json.loads(Path('polar.json').read_text())
    offsets=np.array([draw(i) for i in range(18000,18200)])
    save('historical_cg_m.json',offsets)
    for k in ['A11w','A11nw']:
        for t in [False,True]:
            name=k+('_tray' if t else '_root')
            cases=[layout(k,t,r,offsets) for r in [.04,.06,.08]]
            details=static(cases[-1],pol)
            save(name+'.json',dict(layouts=cases,checks=details))
            print(name,[(round(z['shift_mm'],2),round(z['esc_mm'],2),round(min(z['axial_gaps_mm']),2),z['fit'],z['below_four'],z['below_zero']) for z in cases])
            print({k:v for k,v in details['leg'].items() if k not in ('rows','lengths_mm')})
            if k=='A11w' and not t:print(details['cage'],details['trims']['1.0_5'],details['servo'],details['blockage'])
if __name__=='__main__':main()

