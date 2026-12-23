"""Adım 6 — Normalizasyon deneyi (yöntemi deneyerek seçmek için).
Değişkenler: aylık yakalama (binler) ve aylık ölüm (onlar) — ölçekleri ~1500 kat farklı.
Yöntemler: Min-Max, Z-score, MaxAbs, Robust (medyan/IQR), Log1p, Log1p→Z (sık yapılan hatalı kombinasyon).
Ölçütler:
  (1) Şekli koruyor mu?            → dönüşüm sonrası çarpıklık, ham çarpıklıkla aynı mı
  (2) Uç değere dayanıklı mı?      → en uç ay çıkarılınca DİĞER ayların ölçeklenmiş değeri ortalama ne kadar kayıyor
  (3) Gövdeyi eziyor mu?           → orta %50'nin (IQR) ölçeklenmiş eksende kapladığı genişlik / toplam genişlik
Seçim kuralı (önceden): normallik yoksa Z-score elenir; log dağılımı bozduğu için normalizasyon
olarak kullanılmaz; kalanlardan uç değere en dayanıklı olan seçilir."""
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
P, FIG = ROOT / "data/processed", ROOT / "figures"
panel = pd.read_csv(P / "monthly_panel.csv", parse_dates=["date"])

METHODS = {
    "Min-Max":   lambda x, r: (x - r.min()) / (r.max() - r.min()),
    "Z-score":   lambda x, r: (x - r.mean()) / r.std(),
    "MaxAbs":    lambda x, r: x / r.abs().max(),
    "Robust":    lambda x, r: (x - r.median()) / (r.quantile(.75) - r.quantile(.25)),
    "Log1p":     lambda x, r: np.log1p(x),
    "Log1p→Z":   lambda x, r: (np.log1p(x) - np.log1p(r).mean()) / np.log1p(r).std(),
}

rows = []
for col in ["tucson_encounters", "deaths"]:
    s = panel[col].astype(float)
    s_wo = s.drop(s.idxmax())                     # en uç ay çıkarılmış referans
    for name, f in METHODS.items():
        t = f(s, s)
        shift = (f(s_wo, s) - f(s_wo, s_wo)).abs().mean() / t.std()   # std birimiyle kayma
        body = (t.quantile(.75) - t.quantile(.25)) / (t.max() - t.min())
        rows.append({"değişken": col, "yöntem": name, "min": t.min(), "max": t.max(),
                     "ham_çarpıklık": stats.skew(s), "yeni_çarpıklık": stats.skew(t),
                     "şekil_korundu": abs(stats.skew(t) - stats.skew(s)) < 0.01,
                     "uç_değer_kayması": shift, "gövde_payı": body})
r = pd.DataFrame(rows)
r.to_csv(P / "normalization_experiment.csv", index=False)
pd.set_option("display.width", 220)
print(r.round(3).to_string(index=False))

# ---- Şekil 5: yakalama değişkeni, altı yöntem sonrası dağılım ----
SURF, INK, INK2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3df"
BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "axes.edgecolor": GRID,
    "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "text.color": INK,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": .6, "axes.spines.top": False,
    "axes.spines.right": False, "font.size": 10, "axes.titlesize": 10.5, "axes.titleweight": "bold"})
s = panel.tucson_encounters.astype(float)
fig, axs = plt.subplots(2, 3, figsize=(13, 6.2))
for ax, (name, f) in zip(axs.flat, METHODS.items()):
    t = f(s, s)
    row = r[(r.değişken == "tucson_encounters") & (r.yöntem == name)].iloc[0]
    ax.hist(t, bins=30, color=ORANGE if name.startswith("Log") else BLUE, alpha=.7, edgecolor=SURF)
    ax.axvline(t.median(), color=INK, lw=1.5, ls="--")
    ax.set_title(f"{name}\naralık [{t.min():.2f}, {t.max():.2f}] · çarpıklık {row.yeni_çarpıklık:.2f}", loc="left")
    ax.set_yticks([])
fig.suptitle("Şekil 5 · Aynı veri, altı ölçekleme — doğrusal yöntemler (mavi) şekli korur; log (turuncu) dağılımı değiştirir",
             x=.06, ha="left", fontsize=12.5, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, .975))
fig.savefig(FIG / "F5_normalizasyon_karsilastirma.png", dpi=160, bbox_inches="tight"); plt.close(fig)

# ---- Şekil 6: Robust ölçekleme ile 'elma ve armut' aynı eksende (yıllık) ----
y = panel.groupby("fiscal_year")[["tucson_encounters", "deaths", "deaths_recent"]].sum()
rob = (y - y.median()) / (y.quantile(.75) - y.quantile(.25))
fig, ax = plt.subplots(figsize=(11, 4.6))
for col, lab, c in [("tucson_encounters", "Yakalama", BLUE), ("deaths", "Ölüm — tümü", ORANGE),
                    ("deaths_recent", "Ölüm — taze", AQUA)]:
    ax.plot(rob.index, rob[col], color=c, lw=2, marker="o", markersize=4, label=lab)
    ax.annotate(lab, (rob.index[-1], rob[col].iloc[-1]), xytext=(8, 0), textcoords="offset points",
                color=INK, fontsize=9.5, va="center")
ax.axhline(0, color=INK2, lw=1)
ax.set_xlim(1999.5, 2026.3); ax.set_xlabel("mali yıl"); ax.set_ylabel("Robust ölçek (0 = medyan, 1 = bir IQR)")
ax.legend(frameon=False, ncol=3, loc="upper center")
ax.set_title("Şekil 6 · Robust ölçeklemeden sonra binlerce yakalama ile onlarca ölüm aynı eksende karşılaştırılabilir\n"
             "Taze ölümler yakalamalarla birlikte iniyor; tüm ölümler 2011–2019'da yüksek kalıyor (iskelet kalıntıları)", loc="left")
fig.savefig(FIG / "F6_robust_ayni_eksen.png", dpi=160, bbox_inches="tight"); plt.close(fig)
