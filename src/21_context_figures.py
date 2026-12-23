"""Adım 21 — Kavram ve bağlam grafikleri (sunum + GitHub raporu).
G06 koridor payları · G07 uç değerler · G16 ilişki · G19 bulunma süresi → ölüm nedeni · G20 dış etkenler zaman çizelgesi · G21 Tucson Sektörü konumu"""
import numpy as np, pandas as pd
from _plot_style import *
d = pd.read_csv(P / "deaths_features.csv", parse_dates=["date"]); m = pd.read_csv(P / "monthly_features.csv", parse_dates=["date"])
y = m.groupby("fiscal_year").agg(enc=("tucson_encounters", "sum"), tum=("deaths", "sum"), taze=("deaths_recent", "sum")); y["oran"] = y.taze / y.enc * 1e4
AY = ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"]; KUTU = dict(boxstyle="round,pad=.25", fc="#FFFFFF", ec="none")
def kaydet(fig, ad): fig.savefig(FIG / "slides" / ad, dpi=120, bbox_inches="tight", pad_inches=.15, facecolor="white"); plt.close(fig); print("✓", ad)
def yalin(ax): ax.set_xticks([]); ax.set_yticks([]); ax.grid(False); [s.set_visible(False) for s in ax.spines.values()]

f = d[(d.fiscal_year >= 2015) & (d.recent_death_01 == 1) & ~d.location_unreliable]; c = f.corridor_g.value_counts(normalize=True) * 100; t = c.head(6)
L, V = list(t.index) + ["Diğer"], list(t.values) + [c.iloc[6:].sum()]
fig, ax = plt.subplots(figsize=(12, 7)); ax.barh(L, V, color=[TERRA] * 3 + [GREY] * 4, height=.66)
for i, v in enumerate(V): ax.text(v + .6, i, "%" + tr(v, 1), va="center", fontsize=26)
ax.invert_yaxis(); ax.set_xticks([]); ax.set_xlim(0, 38); ax.grid(False); ax.spines["bottom"].set_visible(False); ax.tick_params(axis="y", labelsize=26); kaydet(fig, "G06_koridor.png")

# G07: her ayın kutusu + yalnızca konuşulacak aylar; etiketler kutuların üstüne binmez
fig, ax = plt.subplots(figsize=(16, 6.2)); g = m.groupby("month").deaths_recent; med = g.transform("median"); mad = g.transform(lambda s: (s - s.median()).abs().median())
rz = .6745 * (m.deaths_recent - med) / mad.replace(0, np.nan); uc = m[rz > 3.5]
ax.boxplot([m.loc[m.month == k, "deaths_recent"] for k in range(1, 13)], tick_labels=AY, widths=.5, patch_artist=True, showfliers=False, whis=(0, 95),
           boxprops=dict(facecolor="#F6C667", edgecolor=GREY, lw=1.8), medianprops=dict(color=INK, lw=3), whiskerprops=dict(color=GREY, lw=1.5), capprops=dict(color=GREY, lw=1.5))
YER = {"Mar 2006": (3.0, 20), "Ağu 2002": (8.75, 27)}
for _, r in uc.iterrows():
    ad = f"{AY[r.month-1]} {r.date.year}"; ax.plot(r.month, r.deaths_recent, "o", ms=13, color=TERRA, mec="#FFFFFF", mew=1.5, zorder=4)
    ad in YER and ax.annotate(f"{ad}: {r.deaths_recent}", (r.month, r.deaths_recent), xytext=YER[ad], fontsize=19, color=TERRA, ha="center", bbox=KUTU, zorder=5, arrowprops=dict(arrowstyle="-", color=TERRA, lw=1.3, shrinkB=5))
ax.annotate("Oca 2010: 8\nOca 2007: 7", (1, 8), xytext=(1.32, 14), fontsize=19, color=TERRA, ha="center", bbox=KUTU, zorder=5, arrowprops=dict(arrowstyle="-", color=TERRA, lw=1.3, shrinkB=5))
tem = m[m.date == "2005-07-01"].iloc[0]; ax.plot(7, tem.deaths_recent, "o", ms=13, color=BLUE, mec="#FFFFFF", mew=1.5, zorder=4)
ax.annotate(f"Tem 2005: {tem.deaths_recent} (temmuz için uç değil)", (7, tem.deaths_recent), xytext=(7.35, tem.deaths_recent), fontsize=19, color=BLUE, va="center")
ax.set_ylim(-1.5, 46); ax.set_ylabel("aylık taze ölüm"); ax.grid(axis="x", visible=False); kaydet(fig, "G07_outlier_baglam.png")

# G16
fig, axs = plt.subplots(1, 2, figsize=(16, 6.3), gridspec_kw={"wspace": .2})
for ax, k, tt, ust in [(axs[0], "taze", "Taze ölümler", 130), (axs[1], "tum", "Tüm ölümler", 270)]:
    for a, b, col, lab in [(2000, 2010, BLUE, "2000–10"), (2011, 2020, TERRA, "2011–20"), (2021, 2024, "#2E7D32", "2021–24")]:
        s = y.loc[a:b]; ax.scatter(s.enc / 1000, s[k], s=170, color=col, label=lab, edgecolors="#FFFFFF", linewidths=1.5, zorder=3)
    for yy, dx, dy in [(2000, 0, -28), (2017, 0, -28 if k == "taze" else -62), (2024, 36, -6)]:
        ax.annotate(str(yy), (y.enc[yy] / 1000, y[k][yy]), xytext=(dx, dy), textcoords="offset points", fontsize=17, ha="center", bbox=KUTU, zorder=2)
    ax.set_title(f"{tt} (ρ = {tr(y.enc.corr(y[k], 'spearman'))})"); ax.set_xlabel("yıllık yakalama (bin)"); ax.set_ylim(0 if k == "tum" else -4, ust); ax.set_xlim(-10, 690)
axs[0].set_ylabel("yıllık ölüm"); fig.legend(*axs[0].get_legend_handles_labels(), loc="upper center", ncol=3, bbox_to_anchor=(.5, 1.04), fontsize=18); kaydet(fig, "G16_iliski.png")

# G19: ceset ne kadar geç bulunursa neden o kadar belirsiz
b = d[d.pmi_rank.notna()].groupby("pmi_rank").cause_group.agg(n="size", pay=lambda s: (s == "Belirlenemedi").mean() * 100); b.to_csv(P / "undetermined_by_pmi.csv"); print(b.round(1).to_string())
for v, ad in [(1, "taze"), (0, "diğer")]: s = d[d.recent_death_01 == v]; print(ad, len(s), "belirlenemedi:", (s.cause_group == "Belirlenemedi").sum(), round((s.cause_group == "Belirlenemedi").mean() * 100, 1))
fig, ax = plt.subplots(figsize=(16, 6.2)); X = ["< 1 gün", "< 1 hafta", "< 3 hafta", "< 5 hafta", "< 3 ay", "< 6–8 ay", "> 6–8 ay"]
ax.bar(X, b.pay, color=[TERRA] * 2 + [GREY] * 5, width=.7)
for i, v in enumerate(b.pay): ax.text(i, v + 2, f"%{v:.0f}", ha="center", fontsize=23, fontweight="bold")
ax.axvline(1.5, color=INK, lw=1.8, ls=":"); ax.text(.5, 60, "taze ölüm", ha="center", fontsize=22, color=TERRA, fontweight="bold")
ax.set_ylim(0, 112); ax.set_yticks([]); ax.grid(False); ax.spines["left"].set_visible(False); ax.tick_params(axis="x", labelsize=21); ax.set_xlabel("ölümle bulunma arasında geçen süre"); kaydet(fig, "G19_pmi_neden.png")

# G20: dış etkenler
fig, axs = plt.subplots(2, 1, figsize=(16, 7.6), sharex=True, gridspec_kw={"height_ratios": [1.5, 1], "hspace": .3}); ax = axs[0]
renk = [TERRA if 2014 <= i <= 2019 else BLUE for i in y.index]; ax.bar(y.index, y.enc / 1000, color=renk, width=.72); ax.set_ylim(0, 720); ax.set_title("Yıllık yakalama (bin)"); ax.grid(axis="x", visible=False)
for x0, x1, yy, s in [(2009, 2009, 505, "Ekonomik kriz,\niş azalıyor"), (2013, 2013.6, 330, "Rota Teksas’a\nkayıyor"), (2017, 2017, 230, "2017:\nen düşük"), (2021, 2021, 420, "Title 42"), (2023.4, 2023.4, 610, "Sığınma arayan\naileler")]:
    ax.text(x1, yy, s, ha="center", va="center", fontsize=17, bbox=KUTU)
    ax.plot([x0 if x0 == x1 else x1] * 2, [y.enc[round(x1)] / 1000 + 12, yy - (58 if "\n" in s else 34)], color=MUTED, lw=1.2)
ax = axs[1]; ax.plot(y.index, y.oran, color=INK, lw=3, marker="o", ms=8); ax.set_title("10.000 yakalama başına taze ölüm"); ax.set_ylim(0, 9.8); ax.grid(axis="x", visible=False); ax.set_xticks(range(2000, 2025, 4))
for k in (2000, 2016, 2020, 2024): ax.annotate(tr(y.oran[k], 1), (k, y.oran[k]), xytext=(0, 12), textcoords="offset points", ha="center", fontsize=18, fontweight="bold")
kaydet(fig, "G20_dis_etkenler.png")

# G21: Arizona ana hatları (yaklaşık) ve Tucson Sektörü'nün sınır kesimi
AZ = np.array([[-114.05, 37], [-109.05, 37], [-109.05, 31.33], [-111.07, 31.33], [-114.81, 32.49], [-114.72, 32.72], [-114.5, 33.4], [-114.14, 34.27], [-114.6, 34.95], [-114.75, 36.1], [-114.05, 36.2], [-114.05, 37]])
fig, ax = plt.subplots(figsize=(9, 9)); ax.fill(AZ[:, 0], AZ[:, 1], color="#F6C667"); ax.plot(AZ[:, 0], AZ[:, 1], color=GREY, lw=2)
xs = -113.33; ys = np.interp(xs, [-114.81, -111.07], [32.49, 31.33]); ax.plot([xs, -111.07, -109.05], [ys, 31.33, 31.33], color=TERRA, lw=11, solid_capstyle="round")
for ad, la, lo in [("Phoenix", 33.45, -112.07), ("Tucson", 32.22, -110.97), ("Nogales", 31.34, -110.93)]:
    ax.plot(lo, la, "s", color=INK, ms=9); ax.annotate(ad, (lo, la), xytext=(10, 9), textcoords="offset points", fontsize=22, fontweight="bold")
ax.text(-111.6, 35.2, "ARİZONA", fontsize=30, color=BODY, ha="center", fontweight="bold"); ax.text(-112.6, 31.0, "MEKSİKA", fontsize=26, color=GREY, ha="center", fontweight="bold")
ax.set_aspect(1 / np.cos(np.radians(34))); ax.set_ylim(30.7, 37.2); yalin(ax); kaydet(fig, "G21_tucson_sektoru.png")
