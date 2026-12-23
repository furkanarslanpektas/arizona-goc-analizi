"""Adım 13 — Sebep–sonuç bağlamında keşif grafikleri (F11–F14)."""
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
P, FIG = ROOT / "data/processed", ROOT / "figures"
m = pd.read_csv(P / "monthly_features.csv", parse_dates=["date"])
d = pd.read_csv(P / "deaths_features.csv", parse_dates=["date"])
SURF, INK, INK2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3df"
BLUE, ORANGE, AQUA, BLUE_L, ORANGE_L = "#2a78d6", "#eb6834", "#1baf7a", "#86b6ef", "#f4a283"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "axes.edgecolor": GRID,
    "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "text.color": INK,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": .6, "axes.spines.top": False,
    "axes.spines.right": False, "font.size": 10, "axes.titlesize": 11, "axes.titleweight": "bold"})
fmt = matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}")
y = m.groupby("fiscal_year").agg(enc=("tucson_encounters", "sum"), deaths=("deaths", "sum"), recent=("deaths_recent", "sum"))
y["older"] = y.deaths - y.recent
y["rate_all"], y["rate_recent"] = y.deaths / y.enc * 1e4, y.recent / y.enc * 1e4
PCOL = {"P1": BLUE, "P2": ORANGE, "P3": AQUA}
per_of = lambda fy: "P1" if fy <= 2010 else ("P2" if fy <= 2020 else "P3")

# ---------- F11: üç katlı zaman çizelgesi (tek eksen kuralı: her ölçü kendi panelinde) ----------
fig, axs = plt.subplots(3, 1, figsize=(12, 9), sharex=True, gridspec_kw={"hspace": .35})
for ax in axs:
    ax.axvspan(2019.5, 2023.6, color="#f0efec", zorder=0)
axs[0].bar(y.index, y.enc, color=BLUE, width=.7); axs[0].yaxis.set_major_formatter(fmt)
axs[0].set_title("Tucson Sektörü yıllık yakalama", loc="left"); axs[0].text(2021.5, y.enc.max() * .93, "Title 42\ndönemi", ha="center", fontsize=8.5, color=INK2)
axs[1].bar(y.index, y.recent, color=ORANGE, width=.7, label="Taze (ölümden ≤1 hafta sonra bulunan)")
axs[1].bar(y.index, y.older, bottom=y.recent, color=ORANGE_L, width=.7, edgecolor=SURF, linewidth=1, label="Daha eski kalıntı")
axs[1].legend(frameon=False, loc="upper left", fontsize=9); axs[1].set_title("Yıllık ölüm — bulunma süresine göre", loc="left")
axs[2].plot(y.index, y.rate_all, color=INK2, lw=2, marker="o", markersize=4)
axs[2].plot(y.index, y.rate_recent, color=ORANGE, lw=2, marker="o", markersize=4)
axs[2].annotate("tüm ölümler", (2024, y.rate_all.iloc[-1]), xytext=(8, 0), textcoords="offset points", va="center", fontsize=9)
axs[2].annotate("taze ölümler", (2024, y.rate_recent.iloc[-1]), xytext=(8, 0), textcoords="offset points", va="center", fontsize=9)
axs[2].set_title("10.000 yakalama başına ölüm", loc="left"); axs[2].set_xlim(1999.3, 2026.2); axs[2].set_xlabel("mali yıl")
fig.suptitle("Şekil 11 · Geçişler düştüğünde taze ölümler de düştü; ama eski kalıntılar birikti ve 'yakalama başına ölüm' 2017'de zirve yaptı",
             x=.06, ha="left", y=.95, fontsize=12, fontweight="bold")
fig.savefig(FIG / "F11_zaman_cizelgesi.png", dpi=160, bbox_inches="tight"); plt.close(fig)

# ---------- F12: saçılım — yakalama ↔ ölüm (taze vs tümü) ----------
fig, axs = plt.subplots(1, 2, figsize=(12.5, 4.8), sharex=True)
for ax, col, ttl in [(axs[0], "recent", "Taze ölümler"), (axs[1], "deaths", "Tüm ölümler")]:
    rho, pv = stats.spearmanr(y.enc, y[col])
    for fy, r in y.iterrows():
        ax.scatter(r.enc, r[col], s=46, color=PCOL[per_of(fy)], edgecolors=SURF, linewidths=1.5, zorder=3)
        if fy in (2000, 2005, 2010, 2012, 2017, 2020, 2023, 2024):
            ax.annotate(str(fy), (r.enc, r[col]), xytext=(5, 4), textcoords="offset points", fontsize=8.5, color=INK2)
    ptxt = "p < 0,001" if pv < .001 else f"p = {pv:.3f}".replace(".", ",")
    ax.set_title(f"{ttl}: Spearman ρ = {rho:.2f} ({ptxt})".replace("0.", "0,"), loc="left"); ax.xaxis.set_major_formatter(fmt)
    ax.set_xlabel("yıllık yakalama"); ax.set_ylabel("yıllık ölüm")
for k, lab in [("P1", "P1 FY2000–10"), ("P2", "P2 FY2011–20"), ("P3", "P3 FY2021–24")]:
    axs[0].scatter([], [], s=46, color=PCOL[k], label=lab)
axs[0].legend(frameon=False, fontsize=9, loc="upper left")
fig.suptitle("Şekil 12 · Ölüm zamanı güvenilir olan taze ölümler geçiş hacmiyle güçlü ilişkili; tüm ölümler değil (bulunma gecikmesi ilişkiyi siliyor)",
             x=.06, ha="left", y=1.02, fontsize=12, fontweight="bold")
fig.tight_layout()
fig.savefig(FIG / "F12_sacilim.png", dpi=160, bbox_inches="tight"); plt.close(fig)

# ---------- F13: harita — dönemlere göre ölüm yoğunluğu ----------
BORDER = np.array([[32.7180, -114.7194], [32.4945, -114.8131], [31.3322, -111.0748], [31.3322, -109.0500]])
TOWNS = {"Tucson": (32.2226, -110.9747), "Nogales": (31.3404, -110.9343), "Ajo": (32.3717, -112.8607),
         "Sells": (31.9120, -111.8812), "Gila Bend": (32.9478, -112.7168), "Lukeville": (31.8800, -112.8160), "Sasabe": (31.4887, -111.5431)}
ok = ~d.location_unreliable
fig, axs = plt.subplots(1, 3, figsize=(16, 5.6), sharex=True, sharey=True, layout="constrained")
for ax, (per, g) in zip(axs, d[ok].groupby("period")):
    hb = ax.hexbin(g.Longitude, g.Latitude, gridsize=38, extent=(-113.9, -110.0, 31.25, 33.1), mincnt=1, cmap="Blues",
                   vmin=1, vmax=25, linewidths=.2, edgecolors=SURF)
    ax.plot(BORDER[:, 1], BORDER[:, 0], color=INK, lw=1.5)
    for t, (la, lo) in TOWNS.items():
        ax.plot(lo, la, marker="s", color=ORANGE, markersize=4); ax.annotate(t, (lo, la), xytext=(3, 3), textcoords="offset points", fontsize=8)
    ax.set_title(f"{per}\n{len(g):,} ölüm · medyan: sınıra {g.dist_border_km.median():.0f} km, yerleşime {g.dist_town_km.median():.0f} km", loc="left", fontsize=10)
    ax.set_xlim(-113.9, -110.0); ax.set_ylim(31.2, 33.15)
    ax.set_aspect(1 / np.cos(np.radians(32))); ax.grid(False)
cb = fig.colorbar(hb, ax=axs, shrink=.8, pad=.01); cb.set_label("hücredeki ölüm sayısı")
fig.suptitle("Şekil 13 · Ölüm yoğunluğu — siyah çizgi ABD–Meksika sınırı. P1'de Sells çevresi (Tohono O'odham), P2'de batı çölü (Ajo) belirginleşiyor",
             x=.02, ha="left", fontsize=12, fontweight="bold")
fig.savefig(FIG / "F13_harita.png", dpi=160, bbox_inches="tight"); plt.close(fig)

# ---------- F14: mesafe özellikleri dönemlere göre ----------
fig, axs = plt.subplots(1, 2, figsize=(12, 4.4))
pers = sorted(d.period.unique())
for ax, col, ttl in [(axs[0], "dist_border_km", "Sınıra mesafe (km)"), (axs[1], "dist_town_km", "En yakın yerleşime mesafe (km)")]:
    data = [d.loc[(d.period == p_) & ok, col].dropna() for p_ in pers]
    bp = ax.boxplot(data, tick_labels=[p_.split(" (")[0] for p_ in pers], widths=.5, patch_artist=True, showfliers=False,
                    medianprops=dict(color=INK, lw=2))
    for patch, c in zip(bp["boxes"], [BLUE, ORANGE, AQUA]): patch.set(facecolor=c, alpha=.35, edgecolor=c)
    for i, s in enumerate(data): ax.text(i + 1.28, s.median(), f"{s.median():.0f}", va="center", fontsize=9)
    ax.set_title(ttl, loc="left"); ax.grid(axis="x", visible=False)
fig.suptitle("Şekil 14 · Ölümler sınıra YAKLAŞTI (42 → 28 km) ama düşük geçiş döneminde yerleşimlerden UZAKLAŞTI (19 → 25 km)",
             x=.06, ha="left", y=1.02, fontsize=12, fontweight="bold")
fig.tight_layout(); fig.savefig(FIG / "F14_mesafe_donem.png", dpi=160, bbox_inches="tight"); plt.close(fig)
print("F11–F14 tamam")
