"""Adım 5 — Dağılım grafikleri: histogram + KDE + boxplot, Q-Q, PMI çift tepesi, 'ortalama yanıltır'."""
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
P, FIG = ROOT / "data/processed", ROOT / "figures"
FIG.mkdir(exist_ok=True)
panel = pd.read_csv(P / "monthly_panel.csv", parse_dates=["date"])
deaths = pd.read_csv(P / "deaths_clean.csv")

# Palet (dataviz referans paleti, açık tema)
SURF, INK, INK2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3df"
BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "axes.edgecolor": GRID,
    "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "text.color": INK,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": .6, "axes.spines.top": False,
    "axes.spines.right": False, "font.size": 10, "axes.titlesize": 11, "axes.titleweight": "bold"})

def dist_panel(ax_h, ax_b, s, title, unit):
    s = s.dropna()
    ax_h.hist(s, bins=30, color=BLUE, alpha=.55, edgecolor=SURF, linewidth=1, density=True)
    xs = np.linspace(s.min(), s.max(), 300)
    ax_h.plot(xs, stats.gaussian_kde(s)(xs), color=BLUE, lw=2)
    ax_h.axvline(s.mean(), color=ORANGE, lw=2, label=f"Ortalama {s.mean():,.1f}")
    ax_h.axvline(s.median(), color=INK, lw=2, ls="--", label=f"Medyan {s.median():,.1f}")
    ax_h.set_title(f"{title}\nçarpıklık={stats.skew(s):.2f} · basıklık={stats.kurtosis(s):.2f}", loc="left")
    ax_h.legend(frameon=False, fontsize=8.5); ax_h.set_yticks([]); ax_h.set_ylabel("yoğunluk")
    ax_b.boxplot(s, orientation="horizontal", widths=.6, patch_artist=True, showfliers=True,
                 boxprops=dict(facecolor="#cde2fb", edgecolor=BLUE), medianprops=dict(color=INK, lw=2),
                 whiskerprops=dict(color=BLUE), capprops=dict(color=BLUE),
                 flierprops=dict(marker="o", markersize=4, markerfacecolor=ORANGE, markeredgecolor=SURF))
    ax_b.set_yticks([]); ax_b.set_xlabel(unit); ax_b.grid(axis="y", visible=False)
    ax_b.sharex(ax_h)
    ax_h.tick_params(labelbottom=False)
    ax_b.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))

# F1 — panel değişkenlerinin dağılımı
vars_ = [("tucson_encounters", "Aylık yakalama (Tucson Sektörü)", "kişi / ay"),
         ("deaths", "Aylık ölüm — tümü", "ölüm / ay"),
         ("deaths_recent", "Aylık ölüm — taze (PMI ≤ 1 hafta)", "ölüm / ay"),
         ("deaths_per_10k", "Ölüm / 10.000 yakalama", "oran")]
fig = plt.figure(figsize=(12, 9))
outer = fig.add_gridspec(2, 2, hspace=.42, wspace=.15)
for i, (c, t, u) in enumerate(vars_):
    inner = outer[i // 2, i % 2].subgridspec(2, 1, height_ratios=[3, 1], hspace=.08)
    dist_panel(fig.add_subplot(inner[0]), fig.add_subplot(inner[1]), panel[c], t, u)
fig.suptitle("Şekil 1 · Dört temel değişkenin dağılımı (FY2000–2024, n = 300 ay) — hiçbiri normal değil, hepsi sağa çarpık",
             x=.06, ha="left", fontsize=12.5, fontweight="bold")
fig.savefig(FIG / "F1_dagilimlar.png", dpi=160, bbox_inches="tight"); plt.close(fig)

# F2 — Q-Q grafikleri (normal dağılıma uyum)
fig, axs = plt.subplots(1, 5, figsize=(15, 3.4))
for ax, (s, t) in zip(axs, [(panel.tucson_encounters, "Yakalama"), (panel.deaths, "Ölüm (tümü)"),
                            (panel.deaths_recent, "Ölüm (taze)"), (panel.deaths_per_10k, "Ölüm/10bin"),
                            (deaths.Age.dropna(), "Yaş (kişi)")]):
    (osm, osr), (sl, ic, _) = stats.probplot(s, dist="norm")
    ax.scatter(osm, osr, s=8, color=BLUE, alpha=.6, edgecolors="none")
    ax.plot(osm, sl * osm + ic, color=ORANGE, lw=2)
    ax.set_title(t, loc="left"); ax.set_xlabel("teorik normal")
axs[0].set_ylabel("gözlenen")
fig.suptitle("Şekil 2 · Q-Q grafikleri — noktalar turuncu çizgiden saparsa dağılım normal değildir (yalnızca Yaş yakın)",
             x=.06, ha="left", y=1.04, fontsize=12.5, fontweight="bold")
fig.savefig(FIG / "F2_qq.png", dpi=160, bbox_inches="tight"); plt.close(fig)

# F3 — PMI çift tepesi (bimodal): mod yanıltıcı
cats = ["< 1 day", "< 1 week", "< 3 weeks", "< 5 weeks", "< 3 months", "< 6-8 months", "> 6-8 months"]
tr = ["<1 gün", "<1 hafta", "<3 hafta", "<5 hafta", "<3 ay", "<6-8 ay", ">6-8 ay"]
cnt = deaths.pmi.value_counts().reindex(cats)
fig, ax = plt.subplots(figsize=(9, 4))
bars = ax.bar(tr, cnt.values, color=[BLUE if i <= 1 else "#86b6ef" for i in range(7)], width=.7)
for b, v in zip(bars, cnt.values):
    ax.text(b.get_x() + b.get_width()/2, v + 15, f"{v:,}", ha="center", fontsize=9, color=INK2)
ax.set_ylabel("kayıt sayısı"); ax.grid(axis="x", visible=False)
ax.set_title("Şekil 3 · Ölüm ile bulunma arası süre (PMI) çift tepeli — 'mod = <1 gün' tek başına yanıltır\n"
             "Koyu mavi = 'taze' (tarihi güvenilir) · basıklık = −1,60 (yassı/iki tepeli)", loc="left")
fig.savefig(FIG / "F3_pmi_cift_tepe.png", dpi=160, bbox_inches="tight"); plt.close(fig)

# F4 — "Ortalama berbat bir göstergedir": üç rejim
per = pd.cut(panel.fiscal_year, [1999, 2010, 2020, 2024], labels=["FY2000–10", "FY2011–20", "FY2021–24"])
fig, ax = plt.subplots(figsize=(11, 3.8))
for lab, col in zip(per.cat.categories, [BLUE, ORANGE, AQUA]):
    sub = panel[per == lab]
    ax.bar(sub.date, sub.tucson_encounters, width=25, color=col, label=f"{lab} · medyan {sub.tucson_encounters.median():,.0f}")
mu = panel.tucson_encounters.mean()
ax.axhline(mu, color=INK, lw=2, ls="--")
ax.text(pd.Timestamp("2015-10-01"), mu * 1.12, f"Genel ortalama {mu:,.0f}\n300 ayın yalnızca 27'si bu değerin ±%10'unda",
        ha="center", va="bottom", fontsize=9, color=INK)
ax.set_ylim(0, 98000)
ax.set_ylabel("yakalama / ay"); ax.legend(frameon=False, loc="upper center", ncol=3)
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
ax.set_title("Şekil 4 · Tucson aylık yakalamaları — üç farklı rejimin ortalaması hiçbir dönemi temsil etmiyor", loc="left")
fig.savefig(FIG / "F4_ortalama_yaniltir.png", dpi=160, bbox_inches="tight"); plt.close(fig)
print("Şekiller:", sorted(p.name for p in FIG.glob("*.png")))
