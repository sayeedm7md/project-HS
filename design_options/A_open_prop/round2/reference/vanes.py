"""Isolated vane model for the stage 0 static checks. Body axes x forward, y right, z down."""
import numpy as np
import math, csv
from pathlib import Path
import neuralfoil as nf
import aerosandbox as asb
rho=1.11
A=math.pi*(.1397**2-.0225**2)
area=.05*.06
radius=.070
station=1.055
angles=np.arange(0.,30.01,.25)
def polar():
    data=nf.get_aero_from_airfoil(airfoil=asb.Airfoil("naca0012"),alpha=angles,Re=130000.,model_size="large")
    cl=data['CL']
    slope=np.polyfit(np.deg2rad(angles[:17]),cl[:17],1)[0]
    k=1/(1+slope/(math.pi*.8*(.05/.06)))
    peaks=np.where((np.diff(cl)<=0)&(angles[1:]<=20))[0]
    i=int(peaks[0]) if len(peaks) else int(np.argmax(cl[angles<=20]))
    with open("polar.csv","w",newline="") as f:
        w=csv.writer(f)
        w.writerow(["alpha_deg","CL_2D","CD_2D","CM_2D","confidence","CL_scaled"])
        w.writerows(zip(angles,cl,data['CD'],data['CM'],data['analysis_confidence'],k*cl))
    return dict(peak_deg=angles[i],peak_2D=cl[i],slope=slope,factor=k,clmax=cl[i]*k,
                confidence=data['analysis_confidence'][i],first_peak=bool(len(peaks)),version=nf.__version__ if hasattr(nf,'__version__') else 'unknown')

# rows correspond to +y, -y, +z, -z; unit tangents for positive roll
radial=np.array([[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],float)
tangent=np.cross([1,0,0],radial)
def mix(side,down,roll):
    return tangent@np.array([0.,side,down])+roll
def wrench(loads,cg):
    force=tangent*np.asarray(loads)[:,None]
    arm=radius*radial+np.array([cg-station,0,0])
    return np.r_[force.sum(axis=0),np.cross(arm,force).sum(axis=0)]

def capacity(T,pol,scale=1.,cross=(0.,0.)):
    # Integrate the part of each span within the displaced ideal jet.
    speed=math.sqrt(2*T/(rho*A))
    centre=np.array(cross)*.150/speed
    span=np.linspace(.04525,.09475,100)
    distance=np.linalg.norm(radial[:,None,1:]*span[None,:,None]-centre,axis=2)
    fraction=(distance<=math.sqrt(.5*A/math.pi)).mean(axis=1)*.90
    return .5*rho*speed**2*area*pol['clmax']*scale*fraction

def trim(T,qres,pol,scale,swirl):
    cap=capacity(T,pol,scale)
    # qres is a residual moment. Swirl shifts the neutral incidence, no second torque.
    anti=-qres/(4*radius*cap[0])
    effective=anti*pol['peak_deg']
    mechanical=effective-swirl
    return dict(cap_per_vane_N=cap[0],axis_N=2*cap[0],roll_Nm=4*radius*cap[0],
                effective_use=abs(anti),mechanical_deg=mechanical,
                travel_use=abs(mechanical)/30,request_use=max(abs(anti),abs(mechanical)/30),
                trim_drag_N=.5*(2*cap[0])*.5*min(anti**2,1.),saturated=abs(anti)>1 or abs(mechanical)>30)

def servo(T):
    # 30 degrees physical travel + adverse 5 deg swirl, 1:1 horns
    q=T/A
    stall=2.2*.0980665
    rows=[]
    for angle in [30,35]:
        force=q*area*2*math.sin(math.radians(angle))
        torque=force*.015
        rows.append(dict(angle=angle,normal_N=force,hinge_Nm=torque,fraction=torque/stall,
                         estimated_deg_s=400*max(0,1-torque/stall),pass_load=torque<=.3*stall))
    return dict(stall_Nm=stall,limit_Nm=.30*stall,travel_deg=30,wake_m_s=math.sqrt(2*q/rho),cases=rows)

if __name__=='__main__':
    import json
    p=polar()
    print(p)
    Path('polar.json').write_text(json.dumps(p,indent=2,default=float))

