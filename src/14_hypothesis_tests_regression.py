"""Adım 14 — Hipotez testleri + sayım regresyonu (Poisson / Negatif Binom).
Hipotezler (önceden):
  H1  Geçiş hacmi (yakalama) ile ölümler arasında ilişki yoktur (H0)  → Spearman (normal olmayan veri)
  H2  Ölümlerin yerleşime / sınıra mesafesi dönemler arasında farksızdır (H0) → Kruskal-Wallis + Mann-Whitney
  H3  İskelet kalıntısı / federal alan payı dönemden bağımsızdır (H0) → Ki-kare
  H4  Sabit geçiş hacminde 'geçiş başına ölüm riski' zamanla değişmemiştir (H0) → NB regresyon, zaman katsayısı
α = 0,05. Not: gözlemsel veri → anlamlılık nedensellik DEĞİLDİR (Bradford Hill tablosu ayrıca)."""
import pandas as pd, numpy as np
from pathlib import Path
from scipy import stats
import statsmodels.api as sm
import statsmodels.formula.api as smf

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "data/processed"
m = pd.read_csv(P / "monthly_features.csv", parse_dates=["date"])
d = pd.read_csv(P / "deaths_features.csv", parse_dates=["date"])
out = []
def rec(h, test, stat, p, res): out.append({"hipotez": h, "test": test, "istatistik": stat, "p": p, "karar": res})
dec = lambda p: "H0 REDDEDİLDİ" if p < .05 else "H0 reddedilemedi"

# ---- H1 ----
y = m.groupby("fiscal_year").agg(enc=("tucson_encounters", "sum"), deaths=("deaths", "sum"), recent=("deaths_recent", "sum"))
for lvl, df, a, b in [("yıllık", y, "enc", "recent"), ("yıllık", y, "enc", "deaths"),
                      ("aylık", m, "tucson_encounters", "deaths_recent"), ("aylık", m, "tucson_encounters", "deaths")]:
    r, p = stats.spearmanr(df[a], df[b])
    rec("H1", f"Spearman {lvl}: yakalama ~ {'taze' if 'recent' in b else 'tüm'} ölüm", f"ρ={r:.2f}", p, dec(p))

# ---- H2 ----
ok = ~d.location_unreliable
for col, ad in [("dist_town_km", "yerleşime mesafe"), ("dist_border_km", "sınıra mesafe")]:
    groups = [g[col].dropna() for _, g in d[ok].groupby("period")]
    H, p = stats.kruskal(*groups); rec("H2", f"Kruskal-Wallis: {ad} × 3 dönem", f"H={H:.1f}", p, dec(p))
    U, p = stats.mannwhitneyu(groups[0], groups[1]); rec("H2", f"Mann-Whitney: {ad} P1 vs P2", f"medyan {groups[0].median():.1f} → {groups[1].median():.1f} km", p, dec(p))
sk = d.dropna(subset=["skeletal"])
U, p = stats.mannwhitneyu(sk.loc[sk.skeletal == 1, "dist_town_km"].dropna(), sk.loc[sk.skeletal == 0, "dist_town_km"].dropna())
rec("H2", "Mann-Whitney: yerleşime mesafe, iskelet vs taze/yeni", f"medyan {sk.loc[sk.skeletal==1,'dist_town_km'].median():.1f} vs {sk.loc[sk.skeletal==0,'dist_town_km'].median():.1f} km", p, dec(p))

# ---- H3 ----
for col, ad in [("skeletal", "iskelet kalıntısı"), ("land_Federal koruma alanı", "federal koruma alanı")]:
    ct = pd.crosstab(d["period"], d[col])
    chi2, p, dof, exp = stats.chi2_contingency(ct)
    cramer = np.sqrt(chi2 / (ct.values.sum() * (min(ct.shape) - 1)))
    shares = (ct.iloc[:, 1] / ct.sum(axis=1) * 100).round(1).tolist()
    rec("H3", f"Ki-kare: {ad} × dönem (paylar % {shares})", f"χ²={chi2:.1f}, sd={dof}, Cramér V={cramer:.2f}", p, dec(p))

tests = pd.DataFrame(out); tests["p"] = tests.p.map(lambda v: f"{v:.2e}" if v < .001 else f"{v:.3f}")
pd.set_option("display.width", 250, "display.max_colwidth", 80)
print(tests.to_string(index=False)); tests.to_csv(P / "hypothesis_tests.csv", index=False)

# ---- H4: sayım regresyonu ----
m["log_enc"] = np.log(m.tucson_encounters)
m["title42"] = m.title42_period.astype(int)
f = "{y} ~ log_enc + t + season_sin + season_cos + title42"
res = {}
for yv in ["deaths_recent", "deaths"]:
    pois = smf.glm(f.format(y=yv), data=m, family=sm.families.Poisson()).fit()
    disp = pois.pearson_chi2 / pois.df_resid
    # NB'nin alfa (aşırı yayılım) parametresi ML ile tahmin edilir
    nb = smf.negativebinomial(f.format(y=yv), data=m).fit(disp=0)
    res[yv] = nb
    print(f"\n=== {yv}: Poisson aşırı yayılım (Pearson χ²/sd) = {disp:.2f} → {'NB gerekli' if disp > 1.5 else 'Poisson yeterli'} | "
          f"AIC Poisson {pois.aic:.0f} vs NB {nb.aic:.0f}")
    tab = pd.DataFrame({"katsayı": nb.params, "p": nb.pvalues, "IRR": np.exp(nb.params),
                        "IRR %95 alt": np.exp(nb.conf_int()[0]), "IRR %95 üst": np.exp(nb.conf_int()[1])}).drop(index="alpha")
    print(tab.round(3).to_string())
    b_enc, b_t = nb.params["log_enc"], nb.params["t"]
    print(f"Yorum: yakalama %10 artarsa beklenen ölüm ×{1.1**b_enc:.3f} (esneklik {b_enc:.2f}); "
          f"sabit yakalamada her yıl ×{np.exp(b_t):.3f} (yıllık %{(np.exp(b_t)-1)*100:+.1f})")
    tab.round(4).to_csv(P / f"nb_regression_{yv}.csv")

# Esneklik testi: β(log_enc) = 1 mi? (ölümler geçişle orantılı mı artıyor?)
nb = res["deaths_recent"]
z = (nb.params["log_enc"] - 1) / nb.bse["log_enc"]
print(f"\nTaze ölüm esnekliği β={nb.params['log_enc']:.2f} (SE {nb.bse['log_enc']:.2f}); H0: β=1 → z={z:.2f}, p={2*stats.norm.sf(abs(z)):.3f}")

# Orantılı olsaydı: 2000–04'ün yakalama başına oranı sürseydi 2015–19'da kaç taze ölüm beklenirdi?
A, B = y.loc[2000:2004].sum(), y.loc[2015:2019].sum(); bek = A.recent / A.enc * B.enc
pd.DataFrame([dict(donem="2000–04", yakalama=A.enc, tum_olum=A.deaths, taze_olum=A.recent), dict(donem="2015–19", yakalama=B.enc, tum_olum=B.deaths, taze_olum=B.recent, orantili_beklenen=bek)]).round(1).to_csv(P / "proportional_counterfactual.csv", index=False)
print(f"\n2015–19: orantılı olsaydı {bek:.0f} taze ölüm beklenirdi, gerçekleşen {B.recent:.0f}. Tüm ölümler {A.deaths:.0f} → {B.deaths:.0f}, taze ölümler {A.recent:.0f} → {B.recent:.0f}")
