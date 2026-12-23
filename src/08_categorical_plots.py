"""Adım 8 — Kategorik bulguların grafikleri (F7: ölüm nedeni bileşimi, F8: ıssızlık ve iskelet payı)."""
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P, FIG = ROOT / "data/processed", ROOT / "figures"
d = pd.read_csv(P / "deaths_encoded.csv")
SURF, INK, INK2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3df"
BLUE, ORANGE, AQUA, YELLOW = "#2a78d6", "#eb6834", "#1baf7a", "#eda100"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "axes.edgecolor": GRID,
    "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "text.color": INK,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": .6, "axes.spines.top": False,
    "axes.spines.right": False, "font.size": 10, "axes.titlesize": 11, "axes.titleweight": "bold"})

# F7 — ölüm nedeni bileşimi, 5 yıllık dönemler (%100 yığılmış)
per = pd.cut(d.fiscal_year, [1999, 2004, 2009, 2014, 2019, 2024], labels=["FY2000–04", "FY2005–09", "FY2010–14", "FY2015–19", "FY2020–24"])
grp = d.cause_group.where(d.cause_group.isin(["Belirlenemedi", "Maruziyet – sıcak", "Travma / şiddet / kaza"]), "Diğer (soğuk, boğulma, hastalık…)")
order = ["Maruziyet – sıcak", "Travma / şiddet / kaza", "Diğer (soğuk, boğulma, hastalık…)", "Belirlenemedi"]
ct = (pd.crosstab(per, grp, normalize="index")[order] * 100)
fig, ax = plt.subplots(figsize=(11, 4.2))
left = np.zeros(len(ct))
for cat, col in zip(order, [ORANGE, BLUE, AQUA, YELLOW]):
    ax.barh(ct.index.astype(str), ct[cat], left=left, color=col, edgecolor=SURF, linewidth=2, height=.68, label=cat)
    for y, (l, v) in enumerate(zip(left, ct[cat])):
        if v >= 6: ax.text(l + v / 2, y, f"%{v:.0f}", ha="center", va="center", fontsize=9, color=INK)
    left += ct[cat].values
ax.invert_yaxis(); ax.set_xlim(0, 100); ax.set_xlabel("dönem içindeki pay (%)"); ax.grid(axis="y", visible=False)
ax.legend(frameon=False, ncol=4, loc="upper center", bbox_to_anchor=(.5, -.18), fontsize=9)
ax.set_title("Şekil 7 · Ölüm nedeni giderek 'belirlenemiyor': %23 → %76 (FY2015–19)\n"
             "Kalıntılar eskidikçe adli tıp nedeni tespit edemiyor — iskelet bulgusunun kategorik yansıması", loc="left")
fig.savefig(FIG / "F7_olum_nedeni_bilesimi.png", dpi=160, bbox_inches="tight"); plt.close(fig)

# F8 — yıllık: federal koruma alanlarındaki ölüm payı ve iskelet (PMI > 6-8 ay ve <6-8 ay) payı
y = d.groupby("fiscal_year").agg(n=("record_id", "size"),
        federal=("land_Federal koruma alanı", "mean"),
        skeletal=("pmi_rank", lambda s: (s >= 5).sum() / s.notna().sum()))
fig, ax = plt.subplots(figsize=(11, 4.2))
ax.plot(y.index, y.federal * 100, color=BLUE, lw=2, marker="o", markersize=4)
ax.plot(y.index, y.skeletal * 100, color=ORANGE, lw=2, marker="o", markersize=4)
ax.annotate("Federal koruma alanlarında\nbulunan ölümlerin payı", (y.index[-1], y.federal.iloc[-1] * 100), xytext=(8, 0),
            textcoords="offset points", va="center", fontsize=9)
ax.annotate("İskelet kalıntısı payı\n(ölümden 6 aydan fazla sonra)", (y.index[-1], y.skeletal.iloc[-1] * 100), xytext=(8, 0),
            textcoords="offset points", va="center", fontsize=9)
ax.set_xlim(1999.5, 2028.5); ax.set_ylim(0, 60); ax.set_ylabel("%"); ax.set_xlabel("mali yıl")
r = np.corrcoef(y.federal, y.skeletal)[0, 1]
ax.set_title(f"Şekil 8 · Ölümler ıssız koruma alanlarına kaydıkça iskelet kalıntısı payı da arttı (yıllık r = {r:.2f})\n"
             "Huni etkisiyle tutarlı bir işaret — kanıt değil: arama çabası da değişmiş olabilir", loc="left")
fig.savefig(FIG / "F8_issizlik_ve_iskelet.png", dpi=160, bbox_inches="tight"); plt.close(fig)
print(y.round(3).to_string()); print("r(federal, iskelet) =", round(r, 3))
