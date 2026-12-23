"""Adım 3 — Duyarlılık testi (Karar 3: "önce test, sonra onay").
Soru: 'Bulunma tarihi' yerine yalnızca tarihi kesine yakın ölümleri (PMI ≤ 1 hafta) kullanınca
      ana bulgular değişiyor mu?
Başarı ölçütleri — SONUÇLARA BAKMADAN ÖNCE belirlendi:
  Ö1  Yön/büyüklük : Ölüm/10bin yakalama oranı FY2000–04 → FY2015–19 her iki seride de ≥ 3 kat artmalı
  Ö2  Seyir uyumu  : Yıllık oran serileri arasında Spearman ρ ≥ 0.70
  Ö3  Ham ilişki   : Yıllık ölüm ~ yakalama korelasyonu iki seride aynı işarette ya da ikisi de zayıf (|r| < 0.30)
  Ö4  Geçerlilik   : Taze ölümlerde yaz yoğunlaşması (Haz–Ağu payı) tüm ölümlerdekinden yüksek olmalı
                     (bulunma tarihi ≈ ölüm tarihi ise mevsim etkisi keskinleşir — beklenen davranış)"""
import pandas as pd
from pathlib import Path
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
p = pd.read_csv(ROOT / "data/processed/monthly_panel.csv", parse_dates=["date"])

y = p.groupby("fiscal_year")[["deaths", "deaths_recent", "tucson_encounters"]].sum()
y["rate_all"] = y.deaths / y.tucson_encounters * 1e4
y["rate_recent"] = y.deaths_recent / y.tucson_encounters * 1e4

def fold(col):
    return y.loc[2015:2019, col].mean() / y.loc[2000:2004, col].mean()

res = {}
f_all, f_rec = fold("rate_all"), fold("rate_recent")
res["Ö1"] = (f_all >= 3 and f_rec >= 3, f"artış: tüm={f_all:.1f}x, taze={f_rec:.1f}x")
rho = stats.spearmanr(y.rate_all, y.rate_recent).statistic
res["Ö2"] = (rho >= 0.70, f"Spearman ρ={rho:.2f}")
r_all = stats.pearsonr(y.deaths, y.tucson_encounters).statistic
r_rec = stats.pearsonr(y.deaths_recent, y.tucson_encounters).statistic
res["Ö3"] = ((r_all * r_rec > 0) or (abs(r_all) < .3 and abs(r_rec) < .3), f"r tüm={r_all:.2f}, r taze={r_rec:.2f}")
summer = p.month.isin([6, 7, 8])
s_all = p.loc[summer, "deaths"].sum() / p.deaths.sum()
s_rec = p.loc[summer, "deaths_recent"].sum() / p.deaths_recent.sum()
res["Ö4"] = (s_rec > s_all, f"yaz payı: tüm={s_all:.1%}, taze={s_rec:.1%} (rastgele beklenti 25%)")

print(y.round(1).to_string(), "\n")
for k, (ok, msg) in res.items():
    print(f"{k}: {'GEÇTİ ✓' if ok else 'KALDI ✗'}  — {msg}")
print("\nSONUÇ:", "Bulgular tutarlı → bulunma tarihi ana analizde kullanılabilir"
      if all(v[0] for v in res.values()) else "Tutarsızlık var → yöntemi gözden geçir")
y.round(3).to_csv(ROOT / "data/processed/annual_sensitivity.csv")
