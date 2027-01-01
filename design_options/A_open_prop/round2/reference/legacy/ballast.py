import wing_study as W, designs as D
mac = D.planform(D.C4_)[4]; print("MAC mm", 1e3 * mac)
for k in W.VAR:
    if k.split(":")[1] in ("C", "C50", "C100", "T50", "T100"):
        i = W.O.build(W.O.OPT[k])[1]; dx = i["xcg"] - (i["xnp"] - 0.08 * mac); mb = max(dx, 0) * i["mass"] / (i["xnp"] - 0.08 * mac - 0.08); print(k, "neutral point mm", round(1e3 * i["xnp"], 1), "margin", round(100 * i["margin"], 1), "nose ballast at 80 mm for 8 percent, g:", round(1e3 * mb))
