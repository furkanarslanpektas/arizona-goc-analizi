"""Adım 20 — Sunumdaki üç rapor şeklinin büyük yazılı sürümleri (G16 saçılım, G17 dönem haritaları, G18 sıcak noktalar)."""
import numpy as np, pandas as pd
from scipy.stats import gaussian_kde
from _plot_style import *
d = pd.read_csv(P / "deaths_features.csv", parse_dates=["date"]); m = pd.read_csv(P / "monthly_features.csv")
BORDER = np.array([[32.7180, -114.7194], [32.4945, -114.8131], [31.3322, -111.0748], [31.3322, -109.0500]])
TOWNS = {"Tucson": (32.2226, -110.9747), "Nogales": (31.3404, -110.9343), "Ajo": (32.3717, -112.8607), "Sells": (31.9120, -111.8812), "Douglas": (31.3445, -109.5453)}
CM = matplotlib.colors.LinearSegmentedColormap.from_list("a", ["#FFF3E0", "#F2A33A", TERRA, "#4A0A00"])
def kaydet(fig, ad): fig.savefig(FIG / "slides" / ad, dpi=120, bbox_inches="tight", pad_inches=.15, facecolor="white"); plt.close(fig); print("✓", ad)
def harita(ax, adlar=TOWNS):
    ax.plot(BORDER[:, 1], BORDER[:, 0], color=INK, lw=2.2); ax.set_xlim(-114.2, -109.1); ax.set_ylim(31.2, 33.3); ax.set_aspect(1 / np.cos(np.radians(32)))
    ax.set_xticks([]); ax.set_yticks([]); ax.grid(False); [s.set_visible(False) for s in ax.spines.values()]
    for t in adlar:
        la, lo = TOWNS[t]; ax.plot(lo, la, "s", color=INK, ms=6); ax.annotate(t, (lo, la), xytext=(6, 6), textcoords="offset points", fontsize=16, fontweight="bold")
y = m.groupby("fiscal_year").agg(enc=("tucson_encounters", "sum"), tum=("deaths", "sum"), taze=("deaths_recent", "sum"))
fig, axs = plt.subplots(1, 2, figsize=(16, 6.2), gridspec_kw={"wspace": .18})
for ax, c, t in [(axs[0], "taze", f"Taze ölümler: ρ = {tr(y.enc.corr(y.taze, 'spearman'))}"), (axs[1], "tum", f"Tüm ölümler: ρ = {tr(y.enc.corr(y.tum, 'spearman'))}")]:
    for a, b, col, lab in [(2000, 2010, BLUE, "FY2000–10"), (2011, 2020, TERRA, "FY2011–20"), (2021, 2024, "#2E7D32", "FY2021–24")]:
        s = y.loc[a:b]; ax.scatter(s.enc / 1000, s[c], s=150, color=col, label=lab, edgecolors="#FFFFFF", linewidths=1.5, zorder=3)
    for yy in (2000, 2017, 2024): ax.annotate(yy, (y.enc[yy] / 1000, y[c][yy]), xytext=(9, 7), textcoords="offset points", fontsize=17)
    ax.set_title(t); ax.set_xlabel("yıllık yakalama (bin)"); ax.set_ylim(0); ax.set_xlim(0, 670)
axs[0].set_ylabel("yıllık ölüm"); axs[0].legend(loc="lower right", fontsize=17); kaydet(fig, "G16_iliski.png")
g = d[~d.location_unreliable]; fig, axs = plt.subplots(1, 3, figsize=(16, 4.3), gridspec_kw={"wspace": .04})
for ax, (a, b, t) in zip(axs, [(2000, 2010, "FY2000–10"), (2011, 2020, "FY2011–20"), (2021, 2024, "FY2021–24")]):
    s = g[g.fiscal_year.between(a, b)]
    ax.hexbin(s.Longitude, s.Latitude, gridsize=(34, 16), extent=(-114.2, -109.1, 31.2, 33.3), C=np.full(len(s), 100 / len(s)), reduce_C_function=np.sum, cmap=CM, vmin=0, vmax=3, linewidths=.2)
    harita(ax, ["Ajo", "Sells", "Tucson", "Nogales"]); ax.set_title(f"{t} · {len(s):,} ölüm".replace(",", "."))
kaydet(fig, "G17_donem_haritalari.png")
f = g[(g.fiscal_year >= 2015) & (g.recent_death_01 == 1)]; print("n =", len(f)); k = gaussian_kde(np.vstack([f.Longitude, f.Latitude]), bw_method=.15)
gx, gy = np.meshgrid(np.linspace(-114.2, -109.1, 300), np.linspace(31.2, 33.3, 160)); z = k(np.vstack([gx.ravel(), gy.ravel()])).reshape(gx.shape)
fig, ax = plt.subplots(figsize=(15, 6.6)); ax.contourf(gx, gy, z, levels=np.linspace(z.max() * .06, z.max(), 9), cmap=CM); ax.scatter(f.Longitude, f.Latitude, s=9, color=INK, alpha=.5); harita(ax)
kaydet(fig, "G18_sicak_nokta.png")
