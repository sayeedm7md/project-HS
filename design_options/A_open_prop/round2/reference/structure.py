"""Independent SI stiffness model. Does not run or impersonate Gmsh/CalculiX."""
import math
import numpy as np
from scipy.optimize import nnls, minimize_scalar
from scipy.linalg import eigh
from vanes import servo
E=90e9
foot=np.array([1.140,.450,0.])
anchors=np.array([[.845,.1555,0],[.980,0,.1555],[.980,0,-.1555]])
lengths=np.linalg.norm(anchors-foot,axis=1)
U=((anchors-foot)/lengths[:,None]).T
def section(d,i):
    return np.pi*(d*d-i*i)/4,np.pi*(d**4-i**4)/64
a,I=section(.010,.008)
def disc_clear(p,q,outer):
    def dist(t):
        x,y,z=p+(q-p)*t
        return math.hypot(x-.905,max(0,math.hypot(y,z)-.1397))-outer
    return min(dist(0),dist(1),minimize_scalar(dist,bounds=(0,1),method='bounded').fun)*1000

def buckling(n):
    # pinned end translations, free end rotations. Unit compressive geometric stiffness.
    L=lengths[0]/n
    K=np.zeros((2*n+2,2*n+2)); B=np.zeros_like(K)
    for i in range(n):
        s=slice(i*2,i*2+4)
        K[s,s]+=E*I/L**3*np.array([[12,6*L,-12,6*L],[6*L,4*L*L,-6*L,2*L*L],[-12,-6*L,12,-6*L],[6*L,2*L*L,-6*L,4*L*L]])
        B[s,s]+=np.array([[36,3*L,-36,3*L],[3*L,4*L*L,-3*L,-L*L],[-36,-3*L,36,-3*L],[3*L,-L*L,-3*L,4*L*L]])/(30*L)
    cut=np.delete(np.arange(len(K)),[0,2*n])
    ix=np.ix_(cut,cut)
    return eigh(K[ix],B[ix],eigvals_only=True)[0]

def leg(m):
    F=m*(9.80665+1.5**2/.06)
    rows=[]
    for i in range(24):
        for h in (0,.25,.5):
            target=F*np.array([1,-h*math.cos(i*math.pi/12),-h*math.sin(i*math.pi/12)])
            t=np.linalg.solve(U,target)
            fit,err=nnls(U*[-1,1,1],target)
            assert np.linalg.norm(U@t-target)<1e-9
            rows.append(dict(az_deg=i*15,h=h,load_N=(-target).tolist(),compression_N=-t[0],
                             cables_N=t[1:].tolist(),best_residual_N=err,feasible=err<1e-7))
    C=max(r['compression_N'] for r in rows)
    peak=max(max(r['cables_N']) for r in rows)
    worst=min(rows,key=lambda r:min(r['cables_N']))
    fail=sum(not r['feasible'] for r in rows)
    euler=np.pi**2*E*I/lengths[0]**2
    return dict(lengths_mm=lengths*1000,vertical_N=F,compression_N=C,stress_MPa=C/a/1e6,
                strength_factor=150e6*a/C,euler_N=euler,buckling_factor=euler/C,
                cable_factor=650/peak,maximum_pull_N=peak,minimum_N=min(worst['cables_N']),
                tube_socket_required_N=1.5*C,cable_socket_required_N=1.5*peak,
                failed_loads=fail,worst=worst,passed=not fail and min(euler/C,150e6*a/C,650/peak)>=1.5,
                tube_static_gap_mm=disc_clear(anchors[0],foot,.012),cable_static_gap_mm=disc_clear(anchors[1],foot,.0005),rows=rows)

def cage(n,mounted_g,thrust,event):
    # One quadrant. Conservative free centre at inner end of cross, common root fixed.
    # Planar frame elements with rigid corners. Coordinates axial and radial.
    nodes=[np.array([.845,.041])]
    elems=[]
    for j,target in enumerate([[.845,.1555],[.905,.1555],[1.055,.1555],[1.055,.070],[1.055,.025]]):
        start=nodes[-1]
        for i in range(1,n+1):
            nodes.append(start+(np.array(target)-start)*i/n)
            elems.append((.010,.008) if j<3 else (.004,.003))
    K=np.zeros((len(nodes)*3,)*2); f=np.zeros(len(K)); pieces=[]
    for j,(d,inner) in enumerate(elems):
        A,J=section(d,inner)
        v=nodes[j+1]-nodes[j]; L=np.linalg.norm(v); c,s=v/L
        T=np.kron(np.eye(2),[[c,s,0],[-s,c,0],[0,0,1]])
        u=E*A/L; b=12*E*J/L**3; g=b*L/2; w=4*E*J/L
        k=np.array([[u,0,0,-u,0,0],[0,b,g,0,-b,g],[0,g,w,0,-g,w/2],
                    [-u,0,0,u,0,0],[0,-b,-g,0,b,-g],[0,g,w/2,0,-g,w]])
        ix=slice(j*3,j*3+6)
        K[ix,ix]+=T.T@k@T
        pieces.append((ix,k@T,A,J,d))
        if event=='landing':
            # arm mass spread including fittings. Cross payload lumped at root saddle.
            if j<3*n:
                for end in [j,j+1]:
                    f[end*3:end*3+2]+=.09/4*L/.3245/2*np.array([47.30665,-23.653325])
    if event=='landing':
        f[-3:-1]+=mounted_g*.001/4*np.array([47.30665,-23.653325])
    else:
        # motor force reacts at fixed bulkhead. Bound transverse bending by applying
        # the full vane normal load in-plane at its force centre, plus axial drag.
        F=servo(thrust)['cases'][-1]['normal_N']
        f[12*n:12*n+2]=[.5*F,-F]
    u=np.zeros_like(f); u[3:]=np.linalg.solve(K[3:,3:],f[3:])
    stress=0
    for ix,k,A,J,d in pieces:
        p=k@u[ix]; stress=max(stress,abs(p[0])/A+max(abs(p[2]),abs(p[5]))*d/2/J)
    moved=np.column_stack([np.array(nodes)+u.reshape(-1,3)[:,:2],np.zeros(len(nodes))])
    gap=min(disc_clear(p,q,dim[0]/2) for p,q,dim in zip(moved,moved[1:],elems))
    return dict(elements=5*n,peak_disp_mm=1000*np.max(np.linalg.norm(u.reshape(-1,3)[:,:2],axis=1)),
                gap_mm=gap,peak_MPa=stress/1e6,reaction=(K@u-f)[:3],residual_N=np.max(abs((K@u-f)[3:])))

