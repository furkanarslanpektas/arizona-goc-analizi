"""Adım 15 — Çözüm yöntemleri: (a) PRESCRIPTIVE: taze ölüm sıcak noktaları (KDE), (b) PREDICTIVE: NB tahmin modeli
(eğitim FY2000–2019 → test FY2020–2024, naif mevsim ortalamasına karşı) ve senaryo analizi."""
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
from scipy.stats import gaussian_kde
import statsmodels.formula.api as smf

ROOT = Path(__file__).resolve().parents[1]
P, FIG = ROOT / "data/processed", ROOT / "figures"
d = pd.read_csv(P / "deaths_features.csv", parse_dates=["date"])
m = pd.read_csv(P / "monthly_features.csv", parse_dates=["date"])
SURF, INK, INK2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3df"
BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "axes.edgecolor": GRID,
    "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "text.color": INK,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": .6, "axes.spines.top": False,
    "axes.spines.right": False, "font.size": 10, "axes.titlesize": 11, "axes.titleweight": "bold"})

# ---------- (a) Sıcak noktalar: son 10 yıl, taze ölümler (ölüm yeri ≈ bulunma yeri) ----------
f = d[(d.fiscal_year >= 2015) & (d.recent_death_01 == 1) & ~d.location_unreliable].copy()
kde = gaussian_kde(np.vstack([f.Longitude, f.Latitude]), bw_method=.12)
gx, gy = np.meshgrid(np.linspace(-113.9, -109.0, 300), np.linspace(31.25, 33.1, 130))
z = kde(np.vstack([gx.ravel(), gy.ravel()])).reshape(gx.shape)
# ~10 km hücrelerde sayım → en yoğun 5 hücre
f["cx"], f["cy"] = (f.Longitude / .1).round() * .1, (f.Latitude / .09).round() * .09
cells = f.groupby(["cx", "cy"]).agg(ölüm=("record_id", "size"), sıcak_payı=("cause_Maruziyet – sıcak", "mean"),
        yaz_payı=("season", lambda s: (s == "Yaz").mean()), arazi=("land_type", lambda s: s.mode()[0]),
        koridor=("corridor_g", lambda s: s.mode()[0]), yerleşime_km=("dist_town_km", "median")).reset_index()
top = cells.sort_values("ölüm", ascending=False).head(5).reset_index(drop=True)
top.index += 1
print(f"Taze ölüm (FY2015–24): {len(f)} | en yoğun 5 hücre ölümlerin %{top.ölüm.sum()/len(f)*100:.0f}'ini içeriyor\n",
      top.round(2).to_string())
top.to_csv(P / "hotspots_top5.csv")
cor = f.groupby("corridor_g").agg(taze_ölüm=("record_id", "size"), sıcak_payı=("cause_Maruziyet – sıcak", "mean"),
        yaz_payı=("season", lambda s: (s == "Yaz").mean())).sort_values("taze_ölüm", ascending=False)
cor["pay_%"] = cor.taze_ölüm / cor.taze_ölüm.sum() * 100
cor["kümülatif_%"] = cor["pay_%"].cumsum()
print("\nKoridor düzeyinde yoğunlaşma (taze ölüm, FY2015–24):\n", cor.round(2).to_string())
cor.round(3).to_csv(P / "hotspots_corridors.csv")

# Koridor × ay takvimi: kaynak nereye, hangi ayda?
takvim = pd.crosstab(f.corridor_g, f.date.dt.month).reindex(columns=range(1, 13), fill_value=0)
takvim = takvim.loc[takvim.sum(axis=1).sort_values(ascending=False).index]; takvim.to_csv(P / "corridor_month.csv")
uc3, yaz3 = list(takvim.index[:3]), [6, 7, 8]; tum25 = d[(d.recent_death_01 == 1) & ~d.location_unreliable]
# Seçimde kullanılmayan yıllarda da aynı mı? (2000–14, bağımsız sınama)
kutu = tum25.corridor_g.isin(uc3) & tum25.date.dt.month.isin(yaz3)
sinama = pd.DataFrame([dict(donem=t, uc_koridor_uc_ay=int(kutu[k].sum()), taze_olum=int(k.sum()), pay=round(kutu[k].mean() * 100, 1))
                       for t, k in [("2015–24 (seçim)", tum25.fiscal_year >= 2015), ("2000–14 (sınama)", tum25.fiscal_year < 2015), ("2000–24", tum25.fiscal_year > 0)]])
sinama.to_csv(P / "hotspot_check.csv", index=False); print(f"\nÜç koridor × üç ay ({', '.join(uc3)}):\n", sinama.to_string(index=False))

BORDER = np.array([[32.7180, -114.7194], [32.4945, -114.8131], [31.3322, -111.0748], [31.3322, -109.0500]])
TOWNS = {"Tucson": (32.2226, -110.9747), "Nogales": (31.3404, -110.9343), "Ajo": (32.3717, -112.8607), "Douglas": (31.3445, -109.5453),
         "Sells": (31.9120, -111.8812), "Gila Bend": (32.9478, -112.7168), "Lukeville": (31.8800, -112.8160), "Sasabe": (31.4887, -111.5431)}
fig, ax = plt.subplots(figsize=(11, 6.2))
ax.contourf(gx, gy, z, levels=12, cmap="Oranges", alpha=.85)
ax.scatter(f.Longitude, f.Latitude, s=5, color=INK, alpha=.35, edgecolors="none")
ax.plot(BORDER[:, 1], BORDER[:, 0], color=INK, lw=1.8)
for t, (la, lo) in TOWNS.items():
    ax.plot(lo, la, marker="s", color=BLUE, markersize=5); ax.annotate(t, (lo, la), xytext=(4, 4), textcoords="offset points", fontsize=9)
for i, r in top.iterrows():
    ax.scatter(r.cx, r.cy, s=260, facecolors="none", edgecolors=BLUE, linewidths=2.2)
    off = {1: (12, -14), 2: (14, -12), 3: (12, -14), 4: (-34, 2), 5: (-30, 10)}[i]
    ax.annotate(f"#{i}", (r.cx, r.cy), xytext=off, textcoords="offset points", fontsize=10, fontweight="bold", color=BLUE)
ax.set_xlim(-113.9, -109.0); ax.set_ylim(31.25, 33.1); ax.set_aspect(1 / np.cos(np.radians(32))); ax.grid(False)
ax.set_title(f"Şekil 15 · Taze ölüm yoğunluğu (FY2015–2024, n = {len(f)}) — ölümler dağınık: en yoğun 5 hücre (~10 km, mavi) yalnızca %9\n"
             "Ama 3 koridor (San Miguel, Nogales, Sasabe) taze ölümlerin %63'ü → kaynak planlaması nokta değil KORİDOR ölçeğinde", loc="left")
fig.savefig(FIG / "F15_sicak_noktalar.png", dpi=160, bbox_inches="tight"); plt.close(fig)

# ---------- (b) Tahmin modeli: eğitim / test ----------
m["log_enc"] = np.log(m.tucson_encounters); m["title42"] = m.title42_period.astype(int)
train, test = m[m.fiscal_year <= 2019].copy(), m[m.fiscal_year >= 2020].copy()
form = "deaths_recent ~ log_enc + season_sin + season_cos"
nb = smf.negativebinomial(form, data=train).fit(disp=0)
test["pred_nb"] = nb.predict(test)
season_mean = train.groupby("month")["deaths_recent"].mean()
test["pred_naive"] = test.month.map(season_mean)                           # naif: eğitimdeki aynı ay ortalaması
test["pred_naive_last5"] = test.month.map(train[train.fiscal_year >= 2015].groupby("month")["deaths_recent"].mean())
mae = {k: (test.deaths_recent - test[k]).abs().mean() for k in ["pred_nb", "pred_naive", "pred_naive_last5"]}
yearly = test.groupby("fiscal_year")[["deaths_recent", "pred_nb", "pred_naive_last5"]].sum().round(0)
print("\nTEST (FY2020–24) — aylık MAE:", {k: round(v, 2) for k, v in mae.items()})
print("Yıllık toplamlar:\n", yearly.to_string())
print(f"Test dönemi toplam: gerçek {test.deaths_recent.sum():.0f} | NB {test.pred_nb.sum():.0f} | naif-son5 {test.pred_naive_last5.sum():.0f}")
pd.DataFrame({"model": list(mae), "MAE": list(mae.values())}).to_csv(P / "forecast_mae.csv", index=False)

# Senaryo: geçiş hacmi %88 düşerse (FY2024→FY2025'te Tucson'da gözlenen düzey) — esneklikle beklenen değişim
b = nb.params["log_enc"]
print(f"\nEsneklik (eğitim) β = {b:.2f} → geçiş ×0,12 olursa taze ölüm ×{0.12**b:.2f}, geçiş başına risk ×{0.12**(b-1):.2f}")

fig, ax = plt.subplots(figsize=(11, 4.2))
ax.plot(m.date, m.deaths_recent, color=INK2, lw=1.2, label="Gerçek (aylık taze ölüm)")
ax.plot(test.date, test.pred_nb, color=ORANGE, lw=2.2, label=f"NB modeli (MAE {mae['pred_nb']:.2f})")
ax.plot(test.date, test.pred_naive_last5, color=BLUE, lw=2, ls="--", label=f"Naif: son 5 yılın aynı ay ortalaması (MAE {mae['pred_naive_last5']:.2f})")
ax.axvline(pd.Timestamp("2019-10-01"), color=INK, lw=1); ax.text(pd.Timestamp("2019-12-01"), ax.get_ylim()[1] * .92, "test →", fontsize=9)
ax.text(pd.Timestamp("2019-08-01"), ax.get_ylim()[1] * .92, "← eğitim (FY2000–19)", ha="right", fontsize=9)
ax.legend(frameon=False, loc="upper left", fontsize=9); ax.set_ylabel("ölüm / ay")
ax.set_title("Şekil 16 · Tahmin modeli: yalnızca geçiş hacmi + mevsimle eğitilen NB modeli, hiç görmediği 2020–24'ü naif yöntemden daha iyi tahmin ediyor", loc="left")
fig.savefig(FIG / "F16_tahmin.png", dpi=160, bbox_inches="tight"); plt.close(fig)
