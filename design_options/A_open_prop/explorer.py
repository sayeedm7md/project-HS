"""Generate an offline, self-contained view of the saved stage 0 checks."""
from study import *
data={f.stem:json.loads(f.read_text()) for f in sorted(here.glob("A11*.json"))}
assert len(data)==4
for d in data.values():
    assert len(d['layouts'])==3 and d['checks']['leg']['failed_loads']==6
    d['checks']['leg']['meshes_N']=[S.buckling(n) for n in (8,16)]
save('leg_mesh.json',dict(elements=[8,16],critical_N=[S.buckling(n) for n in (8,16)]))
page="""<!DOCTYPE html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>Design A | Landing and fit checks</title><style>
body{background:#f4f5f1;color:#172e3b;font:16px/1.55 system-ui;margin:auto;padding:4vw;max-width:960px}
header{border-top:6px solid #1b5767}h1{font-size:clamp(26px,4vw,42px);line-height:1.14;margin:12px 0}
h2{font-size:20px}section{margin:18px 0;padding:1em 1.35em;background:white;border:1px solid #dbe1df;border-radius:10px}
label{display:inline-block;font-weight:600;margin:4px 14px 4px 0}select{padding:8px;font:inherit;border:1px solid #79949b;background:white;border-radius:5px}
b,.fail{color:#a23419}.ok{color:#006451}small{color:#576670}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:8px}svg{width:100%;display:block}
table{width:100%;font-variant-numeric:tabular-nums;border-collapse:collapse}td,th{padding:5px;text-align:right;border-bottom:1px solid #dde3e3}td:first-child,th:first-child{text-align:left}
</style><header><p>UNIVERSITY RELAY AIRCRAFT &nbsp; / &nbsp; SIMULATION ONLY</p>
<h1>Why Design A stopped before flight</h1>
<p><b>All four layouts failed the landing check.</b> A cable can pull the foot toward its anchor. In six load cases the model needs one cable to push. Moving the servos cannot change that geometry.</p></header>
<label>Layout <select id="pick"><option value=A11w_root>Fins · root servos</option><option value=A11nw_root>No fins · root servos</option><option value=A11w_tray>Fins · tray</option><option value=A11nw_tray>No fins · tray</option></select></label>
<label>Balance target <select id="goal"><option value=0>4%</option><option value=1>6%</option><option value=2 selected>8%</option></select></label>
<section><h2>1 &nbsp; Can both cables stay in tension?</h2>
<label>Side load as a share of vertical load <select id="side"><option>0</option><option>0.25</option><option selected>0.5</option></select></label>
<p id="status"></p><svg id="chart" viewBox="0 0 740 215" role="img" aria-label="Smaller of two signed cable forces by load direction"></svg>
<small>Each bar shows the lower cable force in newtons. Negative forces are marked below zero. Hover over a bar for both forces.</small><p id="tube"></p></section>
<section><h2>2 &nbsp; Do the packs and controller fit?</h2><div id="fit"></div>
<svg id="bay" viewBox="0 0 740 116" role="img" aria-label="Supported component positions in millimetres from the nose"></svg>
<small>Side view along the 230–800 mm bay. The drawing separates rows to make overlap visible. All components are centred in the same bore.</small><p id="balance"></p></section>
<div class=grid><section><h2>3 &nbsp; Can the vanes hold heading?</h2><div id="control"></div></section>
<section><h2>4 &nbsp; What stayed untested?</h2><p>Flight gates F1–F9, tuning, stress flights and paired missions were blocked. The independent beam check leaves the sockets, blade flex and assembled clearance unresolved.</p><p>No winner. These are estimates without hardware measurements.</p></section></div>
<script>
const all=DATA, el=id=>document.getElementById(id), fmt=(x,n=1)=>x.toFixed(n);
function update(){
const d=all[el('pick').value],a=d.layouts[+el('goal').value],c=d.checks,l=c.leg,h=+el('side').value;
let rows=l.rows.filter(r=>r.h===h),v=rows.map(r=>Math.min(...r.cables_N)),bad=v.filter(x=>x<0).length;
el('status').innerHTML='<strong class="'+(bad?'fail':'ok')+'">'+bad+' of 24 directions need a push at this side load.</strong> Lowest force '+fmt(Math.min(...v),2)+' N.';
const y=x=>159-x*.68;
el('chart').innerHTML=[0,50,100,150,200].map(t=>'<path stroke="#b8c7ca" d="M40 '+y(t)+'H735"/><text font-size="14" y="'+(y(t)+4)+'" x="2">'+t+'</text>').join('')+
rows.map((r,i)=>'<rect fill="'+(v[i]<0?'#b23e20':'#147276')+'" x="'+(46+i*28.5)+'" y="'+Math.min(159,y(v[i]))+'" width="21" height="'+Math.abs(v[i]*.68)+'"><title>'+r.az_deg+'° | '+r.cables_N.map(z=>fmt(z,2)).join(' and ')+' N</title></rect>'+(i%3?'':'<text font-size="14" x="'+(42+i*28.5)+'" y="195">'+r.az_deg+'°</text>')).join('');
el('tube').textContent='Across all 72 cases the peak tube load is '+fmt(l.compression_N)+' N. Estimated buckling capacity is '+fmt(l.euler_N)+' N. A stronger tube alone cannot supply the missing cable force.';
el('fit').innerHTML='<strong class="'+(a.fit?'ok':'fail')+'">'+(a.fit?'Pack and controller envelopes fit.':'Installation fails the spacing check.')+'</strong> Smallest axial gap '+fmt(Math.min(...a.axial_gaps_mm),2)+' mm. Required gap 1 mm.'+(a.tray?' The tray linkage also needs at least '+fmt(a.tray_rod_min_mm,0)+' mm.':'');
let parts=[[a.pack_mm[0],141,15,'Front'],[a.pack_mm[1],141,15,'Rear'],[a.esc_mm,94.7,49,'ESC'],[a.spar_mm[0]+20,40,15,'Spar']];
if(a.tray)parts.push([785,32,49,'Tray']);
el('bay').innerHTML='<path fill="#ecf0ef" d="M15 7H699V85H15Z"/>'+parts.map(([x,w,y,name],i)=>'<rect fill="'+['#177377','#177377','#3e5777','#655e52','#983f20'][i]+'" x="'+(15+(x-w/2-230)*1.2)+'" y="'+y+'" width="'+w*1.2+'" height="29"/><text text-anchor="middle" fill="white" font-size="14" x="'+(15+(x-230)*1.2)+'" y="'+(y+20)+'">'+name+'</text>').join('')+[230,350,500,650,800].map(x=>'<text font-size="14" x="'+(4+(x-230)*1.2)+'" y="105">'+x+'</text>').join('');
el('balance').textContent=fmt(a.model.m,3)+' kg at a target centre of gravity of '+fmt(a.model.xcg*1000)+' mm. Of 200 historical offsets, '+a.below_four+' fall below 4% and '+a.below_zero+' below zero. These are position samples, not flights.';
el('control').innerHTML='<p>At hover the assumed reaction torque is '+fmt(c.qres_Nm,3)+' N m. Estimated maximum vane torque is '+fmt(c.trims['1.0_5'].roll_Nm,3)+' N m.</p><table><tr><th>Vane force</th><th>Trim demand</th></tr>'+[1,.6].map(k=>'<tr><td>'+fmt(k*100,0)+'%</td><td>'+fmt(100*c.trims[k.toFixed(1)+'_5'].request_use)+'%</td></tr>').join('')+'</table><p>Above 100% the model cannot trim. Wake and stall assumptions need measurement.</p>';
}
document.querySelectorAll('select').forEach(s=>s.onchange=update);update();
</script></html>"""
Path('A_checks.html').write_text(page.replace('=DATA,','='+json.dumps(data)+','),encoding='utf8')


