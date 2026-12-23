"""Adım 22 — Eksik değer ve ölçekleme deneyleri (F22, G22).
A) Yaşı 'sil' mi, 'doldur' mu? Bilinen yaşların bir bölümünü gizleyip dört doldurma yöntemini gerçek yaşla karşılaştırırız.
B) Sekiz ölçekleme yöntemi: altı yönteme ondalık ölçekleme ve vektör normu eklendi.
C) Yapay veri: farklı dağılım ve ölçekte üretilen dizilerde momentler ve uç değere dayanıklılık.
D) Mantık kuralları: birbiriyle çelişen kayıt var mı?"""
import numpy as np, pandas as pd
from scipy import stats
from sklearn.neighbors import KNeighborsRegressor
from _plot_style import *
d = pd.read_csv(P / "deaths_features.csv", parse_dates=["date"]); m = pd.read_csv(P / "monthly_panel.csv")
rng = np.random.default_rng(22)

# A) sil / doldur
b = d[d.Age.notna()].reset_index(drop=True); X = pd.get_dummies(b[["sex", "land_type", "corridor_g"]]).astype(float); X["yil"] = (b.fiscal_year - 2012) / 7
rows = []
for t in range(30):
    g = np.zeros(len(b), bool); g[rng.choice(len(b), int(len(b) * .36), replace=False)] = True      # gerçek eksik oranı %36
    egit, y = b[~g], b.Age[g]
    grup = egit.groupby("corridor_g").Age.median()
    dol = {"Ortalama": np.full(g.sum(), egit.Age.mean()), "Medyan": np.full(g.sum(), egit.Age.median()),
           "Koridor medyanı": b.corridor_g[g].map(grup).fillna(egit.Age.median()).values,
           "KNN (15 komşu)": KNeighborsRegressor(15).fit(X[~g], egit.Age).predict(X[g])}
    rows.append(dict(yontem="Sil (yalnız bilinenler)", MAE=np.nan, ss=egit.Age.std(), ort=egit.Age.mean()))
    for k, v in dol.items():
        tum = np.r_[egit.Age.values, v]; rows.append(dict(yontem=k, MAE=np.abs(v - y).mean(), ss=tum.std(ddof=1), ort=tum.mean()))
r = pd.DataFrame(rows).groupby("yontem", sort=False).mean(); r["yayilim_kaybi_%"] = (1 - r.ss / b.Age.std()) * 100
r.round(3).to_csv(P / "missing_value_experiment.csv"); print("Gerçek yaş: ort", round(b.Age.mean(), 2), "ss", round(b.Age.std(), 2), "| eksik pay %", round(d.Age.isna().mean() * 100, 1)); print(r.round(2).to_string())
eks = d.assign(e=d.Age.isna()); eks["taze"] = eks.recent_death_01 == 1
print("\nSilersek kaybolan: kayıt", int(eks.e.sum()), "| iskelet/eski payı eksiklerde %", round((~eks.taze[eks.e]).mean() * 100, 1), "| yaşı bilinenlerde %", round((~eks.taze[~eks.e]).mean() * 100, 1))

# B) sekiz ölçekleme
def yontemler():
    return {"Min-Max": lambda x, r: (x - r.min()) / (r.max() - r.min()), "Z-score": lambda x, r: (x - r.mean()) / r.std(), "MaxAbs": lambda x, r: x / r.abs().max(),
            "Ondalık (10^k)": lambda x, r: x / 10 ** np.ceil(np.log10(r.abs().max())), "Vektör normu (L2)": lambda x, r: x / np.sqrt((r ** 2).sum()),
            "Robust": lambda x, r: (x - r.median()) / (r.quantile(.75) - r.quantile(.25)), "Log(1+x)": lambda x, r: np.log1p(x)}
def olc(s, ad):
    s = pd.Series(s, dtype=float).reset_index(drop=True); w = s.drop(s.idxmax()); o = []
    for k, f in yontemler().items():
        t = f(s, s); o.append(dict(veri=ad, yontem=k, kayma=(f(w, s) - f(w, w)).abs().mean() / t.std(), carpiklik_ham=stats.skew(s), carpiklik_yeni=stats.skew(t), merkez_medyan=t.median(), orta_yari_genisligi=t.quantile(.75) - t.quantile(.25)))
    return o
T = pd.DataFrame(olc(m.tucson_encounters, "Yakalama") + olc(m.deaths, "Ölüm")); T.round(4).to_csv(P / "scaling_experiment_8.csv", index=False); print("\n", T.round(3).to_string(index=False))

# C) yapay veri
Y = {"Normal (onlar)": rng.normal(50, 10, 1000), "Düzgün (onlar)": rng.uniform(0, 100, 1000), "Sağa çarpık (binler)": rng.lognormal(9, .8, 1000), "Çift tepeli (binler)": np.r_[rng.normal(3000, 400, 500), rng.normal(9000, 700, 500)]}
o = []
for k, v in Y.items():
    s = pd.Series(v); z = {q["yontem"]: q["kayma"] for q in olc(np.r_[v, v.max() * 3], k)}
    o.append(dict(veri=k, ortalama=s.mean(), medyan=s.median(), ss=s.std(), carpiklik=stats.skew(s), basiklik=stats.kurtosis(s), shapiro_p=stats.shapiro(s).pvalue, minmax_kayma=z["Min-Max"], z_kayma=z["Z-score"], robust_kayma=z["Robust"]))
S = pd.DataFrame(o); S.round(4).to_csv(P / "synthetic_experiment.csv", index=False); print("\n", S.round(3).to_string(index=False))

# D) mantık kuralları
ay = d.date.dt.month; K = [("Yaş 0–100 dışında", int((~d.Age.dropna().between(0, 100)).sum())), ("Koordinat Arizona dışında", int((~(d.Latitude.between(31.2, 37.1) & d.Longitude.between(-114.9, -109.0))).sum())),
     ("Tarih 2000–2024 mali yılları dışında", int((~d.fiscal_year.between(2000, 2024)).sum())), ("Aynı kayıt numarası iki kez", int(d.record_id.duplicated().sum())),
     ("Taze ölüm: aralık–şubatta sıcaktan", int(((d.recent_death_01 == 1) & ay.isin([12, 1, 2]) & (d.cause_group == "Maruziyet – sıcak")).sum())), ("Taze ölüm: haziran–ağustosta soğuktan", int(((d.recent_death_01 == 1) & ay.isin([6, 7, 8]) & (d.cause_group == "Maruziyet – soğuk")).sum()))]
pd.DataFrame(K, columns=["kural", "kayıt"]).to_csv(P / "logic_rules.csv", index=False); print("\n", pd.DataFrame(K, columns=["kural", "kayıt"]).to_string(index=False))

fig, ax = plt.subplots(1, 2, figsize=(16, 5.8), gridspec_kw={"wspace": .5}); q = r.iloc[::-1]
ax[0].barh(q.index, q["yayilim_kaybi_%"].clip(lower=0), color=[TERRA if k != "Sil (yalnız bilinenler)" else BLUE for k in q.index], height=.62); ax[0].set_title("Yaş çeşitliliğinde kayıp")
for i, v in enumerate(q["yayilim_kaybi_%"]): ax[0].text(max(v, 0) + .5, i, f"%{tr(abs(round(v)), 0)}", va="center", fontweight="bold")
q = r.dropna(subset=["MAE"]).iloc[::-1]; ax[1].barh(q.index, q.MAE, color=TERRA, height=.62); ax[1].set_title("Doldurulan yaşta ortalama hata (yıl)")
for i, v in enumerate(q.MAE): ax[1].text(v + .15, i, tr(v, 1), va="center", fontweight="bold")
for a, lim in zip(ax, (30, 11)): a.set_xticks([]); a.grid(False); a.spines["bottom"].set_visible(False); a.set_xlim(0, lim)
save(fig, "F22_eksik_deger_deneyi.png", "G22_eksik_deger.png")
