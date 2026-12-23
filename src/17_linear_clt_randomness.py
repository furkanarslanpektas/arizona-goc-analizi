"""Adım 17 — (a) Merkezi limit teoremi, (b) rastgelelik testleri, (c) doğrusal regresyon ile negatif binom karşılaştırması,
(d) sağlamlık: ana bulgu (esneklik) 17 farklı kurulumda yeniden tahmin edilir."""
import numpy as np, pandas as pd, statsmodels.formula.api as smf
from scipy import stats
from statsmodels.sandbox.stats.runs import runstest_1samp
from statsmodels.stats.diagnostic import acorr_ljungbox, het_breuschpagan
from _plot_style import *
m = pd.read_csv(P / "monthly_features.csv", parse_dates=["date"]).sort_values("date").reset_index(drop=True)
y = m.deaths_recent.astype(float)
rng = np.random.default_rng(42)

# ---------- (a) Merkezi limit teoremi ----------
print(f"Evren: 300 ay taze ölüm, ortalama {y.mean():.2f}, ss {y.std(ddof=0):.2f}, çarpıklık {stats.skew(y):.2f}")
rows, samples = [], {}
for n in (1, 5, 30, 100):
    s = rng.choice(y.values, size=(10000, n), replace=True).mean(axis=1); samples[n] = s
    rows.append(dict(n=n, ort=s.mean(), standart_hata=s.std(), kuramsal_sh=y.std(ddof=0) / np.sqrt(n), carpiklik=stats.skew(s)))
clt = pd.DataFrame(rows); clt.to_csv(P / "clt.csv", index=False); print(clt.round(3).to_string(index=False))
fig, axs = plt.subplots(1, 3, figsize=(16, 5.6))
for ax, n in zip(axs, (1, 5, 30)):
    s = samples[n]; step = {1: 1, 5: .6, 30: .3}[n]   # 1/n’in katı: tarak görüntüsü oluşmasın
    ax.hist(s, bins=np.arange(-.5 * step, s.max() + step, step), density=True, color=TERRA if n > 1 else GREY)
    if n > 1:
        xs = np.linspace(s.min(), s.max(), 200); ax.plot(xs, stats.norm.pdf(xs, y.mean(), y.std(ddof=0) / np.sqrt(n)), color=INK, lw=2.5)
    ax.set_title("Ham aylar (n = 1)" if n == 1 else f"{n} ayın ortalaması"); ax.set_yticks([]); ax.grid(False); ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(4, integer=True)); ax.spines["left"].set_visible(False)
    ax.set_xlabel(f"taze ölüm · çarpıklık {tr(stats.skew(s))}")
fig.tight_layout(); save(fig, "F17_merkezi_limit.png", "G11_mlt.png")

# ---------- (b) Rastgelelik ----------
res = y - m.groupby("month")["deaths_recent"].transform("median")
nb = smf.negativebinomial("deaths_recent ~ np.log(tucson_encounters) + season_sin + season_cos", data=m).fit(disp=0)
mu = nb.predict(m); pear = (y - mu) / np.sqrt(mu + nb.params["alpha"] * mu**2)
out = []
for name, s in {"Aylık taze ölüm": y, "Mevsim medyanı çıkarılmış": res, "NB modelinin kalıntısı": pear}.items():
    z, p = runstest_1samp(s, cutoff="median", correction=False)
    lb = acorr_ljungbox(s, lags=[12])["lb_pvalue"].iloc[0]
    out.append(dict(seri=name, runs_z=z, runs_p=p, ljungbox12_p=lb, lag1=s.autocorr(1)))
rnd = pd.DataFrame(out); rnd.to_csv(P / "randomness_tests.csv", index=False); print("\nRASTGELELİK:\n", rnd.to_string(index=False))

# Kalıntıda gecikmeli ilişki varsa klasik standart hata iyimser olabilir → Newey-West (HAC, 12 ay) ile yeniden sına
m["yil"], m["title42"] = np.arange(len(m)) / 12, m.title42_period.astype(int)
hac = []
for dep in ("deaths_recent", "deaths"):
    form = f"{dep} ~ np.log(tucson_encounters) + yil + season_sin + season_cos + title42"
    a = smf.negativebinomial(form, data=m).fit(disp=0); b = smf.negativebinomial(form, data=m).fit(disp=0, cov_type="HAC", cov_kwds={"maxlags": 12})
    for k, t in (("np.log(tucson_encounters)", "esneklik"), ("yil", "yıllık zaman trendi"), ("title42", "Title 42")):
        hac.append(dict(seri=dep, terim=t, katsayi=a.params[k], IRR=np.exp(a.params[k]), p_klasik=a.pvalues[k], p_HAC=b.pvalues[k],
                        alt_HAC=b.conf_int().loc[k, 0], ust_HAC=b.conf_int().loc[k, 1], z_beta1_HAC=(b.params[k] - 1) / b.bse[k] if t == "esneklik" else np.nan))
hac = pd.DataFrame(hac); hac.to_csv(P / "nb_hac_check.csv", index=False); print("\nHAC KONTROLÜ:\n", hac.round(4).to_string(index=False))

# ---------- (c) Doğrusal regresyon ----------
m["log_enc"] = np.log(m.tucson_encounters); f = "deaths_recent ~ log_enc + season_sin + season_cos"
trn, tst = m[m.fiscal_year <= 2019], m[m.fiscal_year >= 2020]
ols, nbt = smf.ols(f, data=trn).fit(), smf.negativebinomial(f, data=trn).fit(disp=0)
mae = lambda mod, d: (d.deaths_recent - mod.predict(d)).abs().mean()
bp = het_breuschpagan(ols.resid, ols.model.exog)[1]; sh = stats.shapiro(ols.resid).pvalue
r = pd.DataFrame([
    dict(model="Doğrusal (OLS)", egitim_MAE=mae(ols, trn), test_MAE=mae(ols, tst), negatif_tahmin=int((ols.predict(m) < 0).sum()), AIC=ols.aic),
    dict(model="Negatif binom", egitim_MAE=mae(nbt, trn), test_MAE=mae(nbt, tst), negatif_tahmin=int((nbt.predict(m) < 0).sum()), AIC=nbt.aic)])
r.to_csv(P / "linear_vs_nb.csv", index=False); print("\n", r.round(2).to_string(index=False))
print(ols.params.round(2).to_dict(), f"R²={ols.rsquared:.3f} Breusch-Pagan p={bp:.1e} Shapiro p={sh:.1e} en düşük tahmin={ols.predict(m).min():.2f}")
pd.Series(dict(R2=ols.rsquared, bp_p=bp, shapiro_p=sh, min_pred=ols.predict(m).min(), **{"b_" + k: v for k, v in ols.params.items()})).to_csv(P / "ols_diagnostics.csv")
fig, axs = plt.subplots(1, 2, figsize=(16, 6.2), sharey=True)
for ax, mod, c, t in [(axs[0], ols, BLUE, "Doğrusal regresyon"), (axs[1], nbt, TERRA, "Negatif binom")]:
    pr = mod.predict(m); ax.axvspan(-6, 0, color="#E3E3E3", lw=0); neg = pr < 0
    ax.scatter(pr, y, s=45, color=c, alpha=.85, edgecolors="none"); ax.plot([0, 30], [0, 30], color=INK, lw=2, ls=":")
    ax.set_title(f"{t} · test MAE {tr(mae(mod, tst))}"); ax.set_xlabel("modelin tahmini (aylık taze ölüm)"); ax.set_xlim(-5, 31)
    if neg.any(): ax.text(-4.7, 37, f"{int(neg.sum())} ay eksi ölüm\ntahmini", fontsize=17)
axs[0].set_ylabel("gerçekleşen"); fig.tight_layout(); save(fig, "F18_dogrusal_vs_nb.png", "G12_dogrusal.png")


# ---------- (d) Sağlamlık senaryoları: esneklik 1'e ulaşıyor mu? ----------
import statsmodels.api as sm
d = pd.read_csv(P / "deaths_features.csv", parse_dates=["date"]).merge(pd.read_csv(P / "deaths_clean.csv")[["record_id", "County"]], on="record_id")
m["ym"], d["ym"] = m.date.dt.to_period("M"), d.date.dt.to_period("M"); taze = d.recent_death_01 == 1; heat = d.cause_group == "Maruziyet – sıcak"
say = lambda k: m.ym.map(d[k].groupby("ym").size()).fillna(0).astype(int)          # koşulu sağlayan ölümlerin aylık sayısı
m["y_olaysiz"], m["y_1gun"], m["y_3hafta"], m["y_5hafta"] = say(taze & d.event_type.isna()), say(d.pmi_rank == 0), say(d.pmi_rank <= 2), say(d.pmi_rank <= 3)
m["y_sicak"], m["y_diger"], m["y_pima"] = say(taze & heat), say(taze & ~heat), say(taze & (d.County == "Pima"))
m["enc_onceki"] = np.log(m.tucson_encounters.shift(1)); m["enc_ort"] = np.log((m.tucson_encounters + m.tucson_encounters.shift(1)) / 2)
uc = m[["tucson_encounters_IQR", "deaths_IQR", "deaths_recent_IQR"]].any(axis=1); TAM = "yil + season_sin + season_cos + title42"
def tahmin(veri, y="deaths_recent", x="log_enc", sag=TAM, poisson=False):
    f_ = f"{y} ~ {x} + {sag}"; k = dict(cov_type="HAC", cov_kwds={"maxlags": 12})
    r_ = smf.glm(f_, data=veri, family=sm.families.Poisson()).fit(**k) if poisson else smf.negativebinomial(f_, data=veri).fit(disp=0, **k)
    return dict(beta=r_.params[x], alt=r_.conf_int().loc[x, 0], ust=r_.conf_int().loc[x, 1], n_ay=int(r_.nobs))
T42YOK = "yil + season_sin + season_cos"
S = [("Ana model", "Ana model", tahmin(m)),
     ("Model", "Negatif binom yerine Poisson", tahmin(m, poisson=True)), ("Model", "Mevsim için 12 ay kuklası", tahmin(m, sag="yil + C(month) + title42")),
     ("Model", "Yıl ve Title 42 olmadan", tahmin(m, sag="season_sin + season_cos")), ("Model", "Önceki ayın geçişi", tahmin(m.iloc[1:], x="enc_onceki")),
     ("Model", "İki ayın ortalama geçişi", tahmin(m.iloc[1:], x="enc_ort")),
     ("Veri", "Toplu ölümler çıkarıldı", tahmin(m, y="y_olaysiz")), ("Veri", "Uç aylar çıkarıldı", tahmin(m[~uc])),
     ("Veri", "Title 42 dönemi çıkarıldı", tahmin(m[m.title42 == 0], sag=T42YOK)), ("Veri", "İlk iki yıl çıkarıldı", tahmin(m[m.fiscal_year >= 2002])),
     ("Veri", "Yalnızca 2000–2010", tahmin(m[m.fiscal_year <= 2010], sag=T42YOK)), ("Veri", "Yalnızca 2011–2024", tahmin(m[m.fiscal_year >= 2011])),
     ("Veri", "Yalnızca Pima ilçesi", tahmin(m, y="y_pima")),
     ("Tanım", "Taze ölüm: 1 günden az", tahmin(m, y="y_1gun")), ("Tanım", "Taze ölüm: 3 haftadan az", tahmin(m, y="y_3hafta")),
     ("Tanım", "Taze ölüm: 5 haftadan az", tahmin(m, y="y_5hafta")), ("Tanım", "Yalnızca sıcaktan ölümler", tahmin(m, y="y_sicak")),
     ("Tanım", "Sıcak dışındaki ölümler", tahmin(m, y="y_diger"))]
sag = pd.DataFrame([dict(grup=g, senaryo=a, **v) for g, a, v in S]); sag.to_csv(P / "robustness_scenarios.csv", index=False)
print("\nSAĞLAMLIK SENARYOLARI:\n", sag.round(3).to_string(index=False))
print(f"1'in altında kalan: {(sag.ust < 1).sum()}/{len(sag)} | sıfırdan büyük: {(sag.alt > 0).sum()}/{len(sag)}")
fig, ax = plt.subplots(figsize=(13, 9.5)); yy = np.arange(len(sag))[::-1]; renk = [TERRA] + [BLUE] * (len(sag) - 1)
ax.axvline(1, color=INK, lw=2, ls=":"); ax.axvline(0, color=GRID, lw=2); ax.hlines(yy, sag.alt, sag.ust, color=renk, lw=3.5); ax.scatter(sag.beta, yy, s=130, color=renk, zorder=3)
ax.set_yticks(yy, sag.senaryo); ax.set_xlim(-.12, 1.12); ax.grid(axis="y", visible=False); ax.xaxis.set_major_formatter(commafmt()); ax.set_xlabel("esneklik (1 = ölüm geçişle orantılı) · çizgi: %95 güven aralığı")
ax.set_title("Ana bulgu 17 farklı kurulumda da 1'in altında"); save(fig, "F23_saglamlik.png", "G23_saglamlik.png")
