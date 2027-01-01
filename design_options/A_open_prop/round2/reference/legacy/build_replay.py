"""Packs flight logs and replay/template.html into one offline file, docs-ready: replay/flight_replay.html.
runs.json lists what to show. The JavaScript bundle (three.js 0.170, MIT) is built once: see replay/README.md."""
import base64, json, sys
from pathlib import Path
import numpy as np
import trials as TR
HERE = Path(__file__).resolve().parent; R = HERE / "replay"
COLS = "t n e d qw qx qy qz speed airspeed thrust uy uz ur phase leg pitch watts wh windN windE".split()

def pack(L, wind, dt=0.1):
    """10 samples a second. Quaternion signs are made continuous so the page can blend them."""
    step = max(int(round(dt / (L[1, 0] - L[0, 0]))), 1); L = np.vstack([L[::step], L[-1]]).astype(float); q = L[:, 4:8].copy()
    for i in range(1, len(q)):
        if q[i] @ q[i - 1] < 0: q[i] *= -1
    pitch = np.degrees(np.arcsin(np.clip(2 * (q[:, 0] * q[:, 2] - q[:, 1] * q[:, 3]), -1, 1)))
    X = np.column_stack([L[:, 0:4], q, np.linalg.norm(L[:, 8:11], axis=1), L[:, 15], L[:, 11], L[:, 12:15], L[:, 16], L[:, 24], pitch, L[:, 23], L[:, 20], np.full(len(L), wind[0]), np.full(len(L), wind[1])])
    return base64.b64encode(X.astype("<f4").tobytes()).decode()

def craft(key):
    p, i, *_ = TR.nominal(key); f = i["fan"]; it = i["items"]; big = f["D"] > 0.2
    return dict(xcg=p.xcg, xin=f["xin"], xfan=f["xfan"], D=f["D"], OD=f["OD"], hub=f["hub"], blades=2 if big else 11, ducts=[0.0] if p.nfan < 2 else [-0.075, 0.075], vc=0.070 if big else 0.032, vs=0.160 if big else 0.048,
                span=p.span, cr=p.cr, taper=p.taper, xqc=p.xwac + 0.001, body=TR.D.BODY, sec=i["batt"]["sec"], batL=it["battery"][2], xbat=it["battery"][1], xesc=it["speed controller"][1], xpay=it["relay payload"][1])

def build(runs, table, out):
    """runs: list of (name, entry, note, log, (wind north, wind east))."""
    data = dict(cols=COLS, craft={e: craft(e) for e in {r[1] for r in runs}}, table=table, runs=[dict(name=n, entry=e, note=t, dt=0.1, b64=pack(L, w)) for n, e, t, L, w in runs])
    s = (R / "template.html").read_text(); b = (R / "bundle.js").read_text().replace("</script", "<\\/script")
    s = s.replace("/*DATA*/", json.dumps(data).replace("</", "<\\/")).replace("/*BUNDLE*/", b); Path(out).write_text(s); print(out, len(s) // 1024, "KB")
