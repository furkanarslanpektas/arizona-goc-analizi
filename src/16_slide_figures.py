"""Adım 16 — Sunum için büyük yazılı grafikler (beyaz arka plan, sunum paleti).
Çıktı: figures/slides/G01…G10.png  (1920 px genişlik)"""
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, NullFormatter
from pathlib import Path
import statsmodels.formula.api as smf

ROOT = Path(__file__).resolve().parents[1]
P, OUT = ROOT / "data/processed", ROOT / "figures/slides"
OUT.mkdir(parents=True, exist_ok=True)
d = pd.read_csv(P / "deaths_features.csv", parse_dates=["date"])
m = pd.read_csv(P / "monthly_features.csv", parse_dates=["date"])

INK, BODY, MUTED, GRID = "#111111", "#2B2B2B", "#555555", "#CFCFCF"
TERRA, TERRA_L, BLUE, GREY, GREY_L = "#C62F14", "#F2A33A", "#0B5CAD", "#707070", "#A6A6A6"
plt.rcParams.update({"font.family": "Inter", "font.size": 20, "text.color": INK, "axes.labelcolor": BODY,
    "xtick.color": BODY, "ytick.color": BODY, "axes.edgecolor": GRID, "axes.grid": True, "grid.color": GRID,
    "grid.linewidth": .9, "font.weight": "medium", "axes.labelweight": "medium", "axes.linewidth": 1.4, "axes.spines.top": False, "axes.spines.right": False, "savefig.facecolor": "white",
    "axes.facecolor": "none", "figure.facecolor": "white", "legend.frameon": False, "xtick.labelsize": 19, "ytick.labelsize": 19})
comma = FuncFormatter(lambda v, _: f"{v:.1f}".replace(".", ",").replace("-", "−"))
thou = FuncFormatter(lambda v, _: f"{v:,.0f}".replace(",", "."))
def save(fig, name):
    fig.savefig(OUT / name, dpi=120, bbox_inches="tight", pad_inches=.15); plt.close(fig); print("✓", name)

BORDER = np.array([[32.7180, -114.7194], [32.4945, -114.8131], [31.3322, -111.0748], [31.3322, -109.0500]])
TOWNS = {"Tucson": (32.2226, -110.9747), "Nogales": (31.3404, -110.9343), "Ajo": (32.3717, -112.8607),
         "Sells": (31.9120, -111.8812), "Gila Bend": (32.9478, -112.7168), "Sasabe": (31.4887, -111.5431),
         "Lukeville": (31.8800, -112.8160), "Douglas": (31.3445, -109.5453), "Phoenix": (33.4484, -112.0740)}
ASPECT = 1 / np.cos(np.radians(32))

# G01 — 4.167 ölüm nerede bulundu? (her nokta bir kişi, renk = ölüm nedeni)
ok = ~d.location_unreliable
grp = np.select([d.cause_group == "Maruziyet – sıcak", d.cause_group == "Belirlenemedi",
                 d.cause_group == "Travma / şiddet / kaza"], ["Sıcak maruziyeti", "Nedeni belirlenemedi", "Travma / kaza"], "Diğer")
cols = {"Nedeni belirlenemedi": "#9E9E9E", "Sıcak maruziyeti": TERRA, "Travma / kaza": BLUE, "Diğer": "#2E7D32"}
fig, ax = plt.subplots(figsize=(16, 7.6))
for g in ["Nedeni belirlenemedi", "Diğer", "Travma / kaza", "Sıcak maruziyeti"]:
    s = d[ok & (grp == g)]
    ax.scatter(s.Longitude, s.Latitude, s=15, color=cols[g], alpha=.9, edgecolors="none",
               label=f"{g} ({len(s):,})".replace(",", "."))
ax.plot(BORDER[:, 1], BORDER[:, 0], color=INK, lw=2.2)
ax.text(-114.6, 32.33, "ABD – MEKSİKA SINIRI", fontsize=16, color=INK, rotation=-20, rotation_mode="anchor", va="top", fontweight="bold")
ax.text(-113.9, 31.55, "MEKSİKA", fontsize=22, color=GREY, fontweight="bold")
for t, (la, lo) in TOWNS.items():
    ax.plot(lo, la, marker="s", color=INK, markersize=7)
    ax.annotate(t, (lo, la), xytext=(7, 5), textcoords="offset points", fontsize=17, fontweight="bold", color=INK)
BOX = dict(boxstyle="round,pad=.25", facecolor="#FFFFFF", edgecolor="none", alpha=.88)
for lab, (la, lo) in {"Tohono O'odham\nkabile arazisi": (32.42, -112.0), "Cabeza Prieta\nkoruma alanı": (32.62, -113.72)}.items():
    ax.text(lo, la, lab, fontsize=16, color=BODY, style="italic", ha="center", bbox=BOX)
ax.annotate("Organ Pipe\nkoruma alanı", (-112.85, 32.0), xytext=(-112.35, 31.5), fontsize=16, color=BODY, style="italic",
            ha="center", arrowprops=dict(arrowstyle="-", color=BODY, lw=1.2))
ax.set_xlim(-114.3, -109.6); ax.set_ylim(31.25, 33.55); ax.set_aspect(ASPECT); ax.grid(False)
ax.set_xticks([]); ax.set_yticks([]); [s.set_visible(False) for s in ax.spines.values()]
leg = ax.legend(loc="upper right", fontsize=17, markerscale=3.2, handletextpad=.4, borderaxespad=.2)
save(fig, "G01_harita_tum_olumler.png")

# G02 — Mevsim: taze ölümler takvim ayına göre (neden kırılımı)
f = d[d.recent_death_01 == 1].copy(); f["mon"] = f.date.dt.month
f["g"] = np.select([f.cause_group == "Maruziyet – sıcak", f.cause_group == "Maruziyet – soğuk"], ["sıcak", "soğuk"], "diğer")
ct = pd.crosstab(f.mon, f.g).reindex(range(1, 13), fill_value=0)[["sıcak", "soğuk", "diğer"]]
ay = ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"]
fig, ax = plt.subplots(figsize=(16, 6.2))
bot = np.zeros(12)
for c, col, lab in [("sıcak", TERRA, "Sıcak maruziyeti"), ("soğuk", BLUE, "Soğuk (hipotermi)"), ("diğer", GREY_L, "Diğer nedenler")]:
    ax.bar(ay, ct[c], bottom=bot, color=col, width=.72, label=lab, edgecolor="none"); bot += ct[c].values
for i, v in enumerate(bot): ax.text(i, v + 6, f"{int(v)}", ha="center", fontsize=18, color=INK)
ax.set_ylabel("taze ölüm (FY2000–24 toplamı)"); ax.grid(axis="x", visible=False); ax.legend(loc="upper left", fontsize=18)
ax.set_ylim(0, bot.max() * 1.15)
save(fig, "G02_mevsim.png")
print("yaz payı taze:", round(ct.loc[[6, 7, 8]].values.sum() / ct.values.sum() * 100, 1), "| soğuk toplam:", ct["soğuk"].sum())

# G03 — Kim? Yaş (kimliği belirlenenler) ve cinsiyet
fig, axs = plt.subplots(1, 2, figsize=(16, 6), gridspec_kw={"width_ratios": [2.1, 1]})
age = d.Age.dropna()
axs[0].hist(age, bins=range(0, 75, 5), color=TERRA, edgecolor="#FFFFFF", linewidth=2)
axs[0].axvline(age.median(), color=INK, lw=2.5, ls="--")
axs[0].set_ylim(0, 580); axs[0].text(age.median() + 1, 540, f"medyan {age.median():.0f} yaş", fontsize=19)
axs[0].set_xlabel(f"yaş (yalnızca yaşı bilinen {len(age):,} kişi)".replace(",", ".")); axs[0].set_ylabel("kişi sayısı"); axs[0].grid(axis="x", visible=False)
sx = d.sex.value_counts(normalize=True).reindex(["male", "female", "undetermined"]) * 100
axs[1].barh(["Erkek", "Kadın", "Belirlenemedi"], sx.values, color=[BLUE, TERRA, GREY], height=.6)
for i, v in enumerate(sx.values): axs[1].text(v + 1.5, i, f"%{v:.0f}", va="center", fontsize=20)
axs[1].invert_yaxis(); axs[1].set_xlim(0, 105); axs[1].set_xticks([]); axs[1].grid(False)
axs[1].spines["bottom"].set_visible(False); axs[1].set_title("cinsiyet (tüm kayıtlar)", fontsize=19, loc="left", color=BODY)
fig.tight_layout(); save(fig, "G03_profil.png")

# G04 — Zaman çizelgesi: iki panel, tek eksen kuralı
y = m.groupby("fiscal_year").agg(enc=("tucson_encounters", "sum"), deaths=("deaths", "sum"), recent=("deaths_recent", "sum"))
y["older"] = y.deaths - y.recent
fig, axs = plt.subplots(2, 1, figsize=(16, 8.6), sharex=True, gridspec_kw={"hspace": .32})
for ax in axs: ax.axvspan(2019.5, 2023.6, color="#E3E3E3", zorder=0, lw=0)
axs[0].bar(y.index, y.enc, color=BLUE, width=.72); axs[0].yaxis.set_major_formatter(thou)
axs[0].set_title("Tucson Sektörü yıllık yakalama", loc="left", fontsize=21, fontweight="bold")
axs[0].text(2021.5, y.enc.max() * .88, "Title 42", ha="center", fontsize=17, color=MUTED); axs[0].grid(axis="x", visible=False)
axs[1].bar(y.index, y.recent, color=TERRA, width=.72, label="Taze (≤ 1 hafta içinde bulunan)")
axs[1].bar(y.index, y.older, bottom=y.recent, color=TERRA_L, width=.72, label="Eski kalıntı")
axs[1].set_title("Yıllık ölüm — bulunma süresine göre", loc="left", fontsize=21, fontweight="bold")
axs[1].legend(loc="upper left", fontsize=18, ncol=2); axs[1].grid(axis="x", visible=False); axs[1].set_ylim(0, y.deaths.max() * 1.22)
axs[1].set_xticks(range(2000, 2025, 4))
save(fig, "G04_zaman.png")

# G05 — Esneklik: log-log, gözlenen eğim vs orantılı (eğim 1)
fig, ax = plt.subplots(figsize=(16, 7))
per_col = lambda fy: BLUE if fy <= 2010 else (TERRA if fy <= 2020 else "#2E7D32")
for fy, r in y.iterrows():
    ax.scatter(r.enc, r.recent, s=150, color=per_col(fy), edgecolors="#FFFFFF", linewidths=2, zorder=3)
    if fy in (2000, 2017, 2021, 2024):
        ax.annotate(str(fy), (r.enc, r.recent), xytext=(10, 6), textcoords="offset points", fontsize=17, color=BODY)
gx, gy = np.exp(np.log(y.enc).mean()), np.exp(np.log(y.recent).mean())
xs = np.geomspace(y.enc.min() * .8, y.enc.max() * 1.2, 50)
ax.plot(xs, gy * (xs / gx) ** 0.51, color=INK, lw=3, label="Modelimiz: eğim 0,51")
ax.plot(xs, gy * (xs / gx) ** 1.0, color=INK, lw=2, ls=":", label="Orantılı olsaydı: eğim 1")
ax.set_xscale("log"); ax.set_yscale("log")
ax.xaxis.set_major_formatter(thou); ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.0f}"))
ax.set_xticks([50000, 100000, 200000, 400000]); ax.set_yticks([20, 50, 100, 150])
ax.xaxis.set_minor_formatter(NullFormatter()); ax.yaxis.set_minor_formatter(NullFormatter())
ax.set_xlabel("yıllık yakalama (log eksen)"); ax.set_ylabel("yıllık taze ölüm (log eksen)")
for c, lab in [(BLUE, "P1 FY2000–10"), (TERRA, "P2 FY2011–20"), ("#2E7D32", "P3 FY2021–24")]:
    ax.scatter([], [], s=150, color=c, label=lab)
ax.legend(loc="upper left", fontsize=18, ncol=2)
save(fig, "G05_esneklik.png")

# G06 — Koridor yoğunlaşması (taze ölüm, FY2015–24)
fc = d[(d.fiscal_year >= 2015) & (d.recent_death_01 == 1) & ~d.location_unreliable]  # n = 475, rapordaki taban
cs = (fc.corridor_g.value_counts(normalize=True) * 100)
top = cs.head(6); other = cs.iloc[6:].sum()
lab = list(top.index) + ["Diğer koridorlar"]; val = list(top.values) + [other]
summer = [((fc.corridor_g == c) & fc.season.eq("Yaz")).sum() / (fc.corridor_g == c).sum() * 100 for c in top.index] + [None]
fig, ax = plt.subplots(figsize=(16, 6.4))
bars = ax.barh(lab, val, color=[TERRA] * 3 + [GREY] * 4, height=.62)
for i, (v, s) in enumerate(zip(val, summer)):
    ax.text(v + .6, i, f"%{v:.1f}".replace(".", ",") + (f"   (yaz payı %{s:.0f})" if s is not None else ""), va="center", fontsize=19)
ax.invert_yaxis(); ax.set_xlim(0, max(val) * 1.55); ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
save(fig, "G06_koridor.png")

# G07 — Bağlamsal outlier: taze ölüm, takvim ayına göre
fig, ax = plt.subplots(figsize=(16, 6.4))
data = [m.loc[m.month == k, "deaths_recent"] for k in range(1, 13)]
ax.boxplot(data, tick_labels=ay, widths=.55, patch_artist=True, showfliers=False,
           boxprops=dict(facecolor="#F6C667", edgecolor=GREY, lw=1.5), medianprops=dict(color=INK, lw=2.5),
           whiskerprops=dict(color=GREY, lw=1.5), capprops=dict(color=GREY, lw=1.5))
g = m.groupby("month")["deaths_recent"]; med = g.transform("median"); mad = g.transform(lambda s: (s - s.median()).abs().median())
rz = 0.6745 * (m.deaths_recent - med) / mad.replace(0, np.nan)
jit = np.random.default_rng(3).uniform(-.16, .16, len(m)); flag = rz.abs() > 3.5
ax.scatter(m.month[~flag] + jit[~flag], m.deaths_recent[~flag], s=14, color=MUTED, alpha=.45, edgecolors="none")
ax.scatter(m.month[flag] + jit[flag], m.deaths_recent[flag], s=110, color=TERRA, edgecolors="#FFFFFF", linewidths=2, zorder=3)
OFF = {"Oca 2010": (14, 14), "Oca 2007": (14, -22)}
for _, r in m[flag].iterrows():
    t = f"{ay[r.month-1]} {r.date.year}"
    ax.annotate(t, (r.month, r.deaths_recent), xytext=OFF.get(t, (10, 2)), textcoords="offset points", fontsize=17, color=TERRA)
print("bağlamsal outlier aylar:", [f"{ay[r.month-1]} {r.date.year} ({r.deaths_recent})" for _, r in m[flag].iterrows()])
j = m[m.date == "2005-07-01"].iloc[0]
ax.scatter([7], [j.deaths_recent], s=110, facecolors="none", edgecolors=INK, linewidths=2, zorder=3)
ax.annotate(f"Tem 2005: {int(j.deaths_recent)} — temmuzda uç değil", (7, j.deaths_recent), xytext=(16, -6), textcoords="offset points", fontsize=17)
ax.set_ylim(-1.5, 46)
ax.set_ylabel("aylık taze ölüm"); ax.grid(axis="x", visible=False)
save(fig, "G07_outlier_baglam.png")

# G08 — Tahmin: eğitim FY2000–19, test FY2020–24
m["log_enc"] = np.log(m.tucson_encounters)
tr, te = m[m.fiscal_year <= 2019], m[m.fiscal_year >= 2020].copy()
nb = smf.negativebinomial("deaths_recent ~ log_enc + season_sin + season_cos", data=tr).fit(disp=0)
te["nb"] = nb.predict(te); te["naive"] = te.month.map(tr.groupby("month")["deaths_recent"].mean())
show = m[m.date >= "2015-10-01"]
fig, ax = plt.subplots(figsize=(16, 6.2))
ax.axvspan(pd.Timestamp("2019-10-01"), show.date.max() + pd.Timedelta(days=20), color="#E3E3E3", lw=0, zorder=0)
ax.plot(show.date, show.deaths_recent, color=INK, lw=2.2, label="Gerçek")
ax.plot(te.date, te.nb, color=TERRA, lw=3.5, label=f"Modelimiz (MAE {np.abs(te.deaths_recent - te.nb).mean():.2f})".replace(".", ","))
ax.plot(te.date, te.naive, color=BLUE, lw=2.5, ls="--", label=f"Mevsim ortalaması (MAE {np.abs(te.deaths_recent - te.naive).mean():.2f})".replace(".", ","))
ax.text(pd.Timestamp("2017-10-01"), show.deaths_recent.max() * .93, "eğitim verisi", ha="center", fontsize=18, color=MUTED)
ax.text(pd.Timestamp("2022-06-15"), show.deaths_recent.max() * .93, "test yılları", ha="center", fontsize=18, color=BODY)
ax.set_ylabel("aylık taze ölüm"); ax.legend(loc="upper left", fontsize=18, bbox_to_anchor=(0, .86))
save(fig, "G08_tahmin.png")

# G09 — Ölçekleme örneği: ham ve robust
yy = y[["enc", "recent"]]
rob = (yy - yy.median()) / (yy.quantile(.75) - yy.quantile(.25))
fig, axs = plt.subplots(1, 2, figsize=(16, 6))
axs[0].plot(yy.index, yy.enc, color=BLUE, lw=3); axs[0].plot(yy.index, yy.recent, color=TERRA, lw=3)
axs[0].yaxis.set_major_formatter(thou); axs[0].set_title("Ham değerler", loc="left", fontsize=21, fontweight="bold")
axs[0].text(2008.5, 440000, "yakalama", fontsize=18, color=BLUE)
axs[0].text(2000.3, 40000, "taze ölüm: sıfırda düz çizgi", fontsize=18, color=TERRA)
axs[1].plot(rob.index, rob.enc, color=BLUE, lw=3, label="Yakalama"); axs[1].plot(rob.index, rob.recent, color=TERRA, lw=3, label="Taze ölüm")
axs[1].axhline(0, color=MUTED, lw=1.2); axs[1].set_title("Robust ölçek (medyan / IQR)", loc="left", fontsize=21, fontweight="bold")
axs[1].legend(loc="upper right", fontsize=18); axs[1].yaxis.set_major_formatter(comma)
for a in axs: a.set_xticks(range(2000, 2025, 6))
fig.tight_layout(); save(fig, "G09_olcekleme.png")

# G10 — PCA yükleri
load = pd.read_csv(P / "pca_loadings.csv", index_col=0)
ev = pd.read_csv(P / "pca_explained_variance.csv", index_col=0).iloc[:, 0]
l2 = load[["PC1", "PC2"]].sort_values("PC1")
fig, ax = plt.subplots(figsize=(16, 6.6))
yy2 = np.arange(len(l2))
ax.barh(yy2 + .2, l2.PC1, height=.38, color=TERRA, label=f"PC1 — varyansın %{ev.iloc[0]*100:.0f}'i")
ax.barh(yy2 - .2, l2.PC2, height=.38, color=BLUE, label=f"PC2 — varyansın %{ev.iloc[1]*100:.0f}'i")
ax.set_yticks(yy2, l2.index, fontsize=19); ax.axvline(0, color=INK, lw=1.5); ax.grid(axis="y", visible=False)
ax.set_xlabel("yük (değişkenin bileşene katkısı)"); ax.xaxis.set_major_formatter(comma); ax.legend(loc="lower right", fontsize=18)
save(fig, "G10_pca.png")
