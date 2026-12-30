import sys; from gates import *
k=sys.argv[1]; g=gains(k); m=calm(k,g)[0]; h=hover_test(k,g); st=step_test(k,g)[0]; r=[random_trial(k,s,g) for s in range(200,260)]
print(k,"calm",{q:round(float(m[q]),3) for q in ("completed","reserve","height_dev_m","hover_radius_m","vane_over_limit_s","min_thrust_ratio","max_current_A","touch_down_m_s")})
print("   hover",[(x["radius_m"],x["height_m"]) for x in h]); print("   step",st)
print("   60 new development seeds: completed",sum(x["completed"] for x in r),"safe",sum(x["safe"] for x in r),"full",sum(x["full"] for x in r))
b=[x for x in r if x["completed"] and not x["full"]]; print("   why not full: reserve",sum(x["reserve"]<.2 for x in b),"height",sum(x["height_dev_m"]>30 for x in b),"radius",sum(x["hover_radius_m"]>3 for x in b),"hover height",sum(x["hover_height_m"]>1 for x in b))
