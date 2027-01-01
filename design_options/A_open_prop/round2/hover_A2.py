"""Isolated installed hover. No sensor draws or mission calls."""
from paper_A2 import *
import neuralfoil as nf
import aerosandbox as asb
from scipy.interpolate import interp1d
from scipy.optimize import linprog
from types import SimpleNamespace
rho=1.11
alpha=np.arange(0,20.01,.25)
Re=np.arange(30000.,320001.,5000.)
def grid():
    ar,rr=np.meshgrid(alpha,Re)
    pol=nf.get_aero_from_airfoil(airfoil=asb.Airfoil('naca0012'),alpha=ar.ravel(),Re=rr.ravel(),model_size='large')
    data=np.array([pol[k].reshape(ar.shape) for k in ('CL','CD')])
    cl=data[0,20]
    slope=np.polyfit(np.deg2rad(alpha[:17]),cl[:17],1)[0]
    i=np.where(np.diff(cl)<=0)[0][0]
    test=[cl[i],cl[i]/(1+slope/(math.pi*.8*(.05/.06)))]
    assert np.allclose(test,[1.042,.239],atol=.0005)
    print('reference',test)
    return interp1d(Re,data,axis=1)
def geometry(name):
    b=name=='B'; new=name=='A8'
    n=8 if b or new else 4
    r0,r1=(.028,.11997) if b else ((.028,.097) if new else (.045,.095))
    dr=(r1-r0)/96
    r=r0+(np.arange(96)+.5)*dr
    c=np.interp(r,[.028,.048],[.045987750139824486,.099445281900923]) if b else np.full_like(r,.060)
    phi=np.arange(n)*2*np.pi/n
    rad=np.column_stack([np.cos(phi),np.sin(phi)])
    tangent=np.column_stack([-rad[:,1],rad[:,0]])
    x=np.where(np.arange(n)%2,1.075,1.010) if new else np.full(n,1.015 if b else 1.055)
    area=math.pi*((.127 if b else .1397)**2-.0225**2)
    return SimpleNamespace(**locals())
def panel(g,T,scale,swirl,cross):
    speed=math.sqrt(2*T/(rho*g.area))
    q=T/g.area
    re=rho*speed*g.c/1.93e-5
    cl,cd=lookup(re)
    slope=np.polyfit(np.deg2rad(alpha[:17]),cl[:,:17].T,1)[0]
    ar=(g.r1-g.r0)**2/(g.dr*g.c.sum())
    k=1/(1+slope/(np.pi*.8*ar))
    # Reference zero at zero incidence to suppress tiny NN camber offsets.
    cl=cl*k[:,None]*scale
    peak=np.array([next(iter(np.where(np.diff(v)<=0)[0]),np.argmax(v)) for v in cl])
    cl[:,0]=0
    top=int(peak.min())
    limit=min(top,int(((15 if g.b else 30)-swirl)*4))
    center=(g.x-.905)[:,None]*np.array(cross)/speed
    dist=np.linalg.norm(g.rad[:,None,:]*g.r[None,:,None]-center[:,None,:],axis=2)
    wet=.90*(dist<=math.sqrt(.5*g.area/np.pi))
    wet[g.x>1.070]*=.80 # assumed aft-row interference
    weights=q*g.dr*g.c*wet
    L=weights@cl
    Q=(weights*g.r)@cl
    D=weights@(cd+cl**2/(math.pi*.8*ar))
    cap=L[:,top]
    maxQ=Q[:,limit].sum()
    R=np.divide(Q[:,limit],L[:,limit],out=np.zeros(g.n),where=L[:,limit]>0)
    return SimpleNamespace(**locals())
def residual(g,a,Q):
    # Actual lift bounds on both sides including asymmetric travel.
    other=min(a.top,int(((15 if g.b else 30)+a.swirl)*4))
    upper=a.L[:,a.limit];lower=-a.L[:,other]
    res=[]
    for j in (0,1):
        for sign in (1,-1):
            sol=linprog(-sign*g.tangent[:,j],A_eq=np.array([a.R,g.tangent[:,1-j]]),b_eq=[Q,0],
                 bounds=list(zip(lower,upper)),method='highs',options={'threads':1})
            res.append(-sol.fun if sol.success else None)
    return res
def check(name,m,scale,swirl,loss):
    g=geometry(name)
    model=p if not g.b else p._replace(**{k:v for k,v in B['model'].items() if k in p._fields})
    W=m*G
    q0=model.qres*(m/model.m)**1.5
    full=old.M.full_power(model,.5*model.cap)
    # Unit drag coefficient on projected supports, full disc exposure as a conservative charge.
    support=g.n*.004*.1555
    servo=g.n*.008*.025
    fixed=1.1*(support+servo)
    T=W
    for _ in range(40):
        a=panel(g,T,scale,swirl,(0,0))
        Q=q0*T/W
        ratio=Q/a.maxQ
        idx=np.interp(Q,a.Q[:,:a.limit+1].sum(axis=0),np.arange(a.limit+1))
        def at(mat):return np.array([np.interp(idx,np.arange(len(row)),row) for row in mat])
        lift=at(a.L)
        use=lift/a.cap
        # Pure roll term in model.total, cap = half sum of panel lift limits
        trimloss=model.vloss*.5*sum(a.cap)*.5*max(use)**2
        drag=at(a.D).sum()
        hardware=fixed*a.q
        required=(W+trimloss+drag+hardware)/(1-loss)
        if abs(required-T)<1e-8:break
        T=required
    assert abs(required-T)<1e-7
    pw,amps,volts=old.M.elec(model,T,0.,.5*model.cap)
    net=lift@g.tangent
    trim=bool(ratio<=1 and np.linalg.norm(net)<1e-8 and abs(sum(at(a.Q))-Q)<1e-8)
    side=residual(g,a,Q) if trim else [None]*4
    deg=idx*.25+swirl
    skew=panel(g,T,scale,swirl,(5,0))
    # Symmetric force command at equal effective incidence at first local peak.
    legacy=old.M.vane_cap(model,T,0.)/4
    # Evaluate inherited per-panel mixer (15 deg unit) at the same effective
    # incidence. Restrict the local static adapter to the pre-stall interval.
    curve=a.L[:,:a.limit+1]
    inherited=legacy*alpha[:a.limit+1]/15
    bounded=np.minimum(inherited,curve)
    assert np.all(bounded<=curve) and np.allclose(g.tangent.T@g.tangent,np.eye(2)*g.n/2)
    assert np.allclose(g.tangent.sum(axis=0),0,atol=1e-12)
    assert np.allclose(np.cross(np.c_[np.zeros(g.n),g.rad],np.c_[np.zeros(g.n),g.tangent])[:,0],1)
    stall=2.2*.0980665
    hinge=a.q*.069*.060*2*math.sin(math.radians(30+swirl))*.015
    passed=trim and ratio<=.70 and max(use)<=.70 and deg<=(15 if g.b else 30) and T<=full[2]
    return dict(name=name,m=m,scale=scale,swirl=swirl,loss=loss,T=T,W=W,available_T=full[2],V=volts,A=amps,
        profile_induced=drag,hardware=hardware,model_loss=trimloss,Q=Q,available_Q=a.maxQ,ratio=ratio,
        peak=a.cap,per_panel_use=use,achieved_lift=lift,trim=trim,mechanical_deg=-deg,
        peak_deg=a.top*.25,net=net,side=side,skew_caps=skew.cap,skew_max_zero_side_Q=max_skew(g,skew),
        Re=[a.re.min(),a.re.max()],legacy_peak=legacy,legacy_at_trim_N=legacy*idx*.25/15,
        legacy_excess_N=np.max(inherited-curve),bounded_excess_N=np.max(bounded-curve),
        torque_ok=trim and ratio<=.7,panel_ok=trim and max(use)<=.7,thrust_ok=T<=full[2],
        hinge=hinge if g.new else None,servo_fraction=hinge/stall if g.new else None,
        loaded_rate=400*(1-hinge/stall) if g.new else None,passed=passed)
def max_skew(g,a):
    z=linprog(-a.R,A_eq=g.tangent.T,b_eq=[0,0],bounds=list(zip(-a.cap,a.L[:,a.limit])),method='highs',options={'threads':1})
    assert z.success
    return -z.fun
if __name__=='__main__':
    import warnings
    from scipy.optimize import OptimizeWarning
    warnings.filterwarnings('ignore',category=OptimizeWarning,message='Unrecognized options.*threads.*')
    lookup=grid()
    d=read(H/'installed.json')
    result=[]
    for name,m in [('A4',d['A4']['m']),('A4',d['A8']['m']),('A8',d['A8']['m']),('B',d['B_frozen']),('B',d['B_common']['m'])]:
        for scale in [1.,.6]:
            for swirl in [0,5]:
                for loss in [0,.03]:
                    r=check(name,m,scale,swirl,loss)
                    result.append(r)
                    if swirl==5 and loss==.03:print(name,round(m,3),scale,*(round(r[k],4) for k in ['T','available_T','Q','available_Q','ratio','mechanical_deg']),r['per_panel_use'].round(3),r['side'][0],r['passed'])
    save('torque.json',result)
