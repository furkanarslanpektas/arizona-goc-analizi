"""Adım 4 — Principal moments + normallik testleri (betimleyici analizin ilk adımı).
Her değişken için: n, mean, median, mode, variance, std, min, max, range, Q1, Q3, IQR,
skewness, kurtosis (excess, normal=0), Shapiro-Wilk ve D'Agostino K² p-değerleri.
Ayrıca kovaryans ve korelasyon matrisi (kovaryansın İŞARETİ ilişkinin yönünü verir)."""
import pandas as pd, numpy as np
from pathlib import Path
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "data/processed"
panel = pd.read_csv(P / "monthly_panel.csv", parse_dates=["date"])
deaths = pd.read_csv(P / "deaths_clean.csv")

def moments(s: pd.Series, name: str, mode_bin=None) -> dict:
    s = s.dropna()
    # Sürekli değişkende her değer tekildir → mod, histogram kutusuyla (bin) hesaplanır
    if mode_bin:
        b = (s // mode_bin) * mode_bin
        mode = f"{b.mode().iloc[0]:,.0f}–{b.mode().iloc[0] + mode_bin:,.0f}"
    else:
        mode = s.mode().iloc[0]
    q1, q3 = s.quantile([.25, .75])
    return {"değişken": name, "n": len(s), "mean": s.mean(), "median": s.median(), "mode": mode,
            "variance": s.var(), "std": s.std(), "min": s.min(), "max": s.max(), "range": s.max() - s.min(),
            "Q1": q1, "Q3": q3, "IQR": q3 - q1, "skewness": stats.skew(s), "kurtosis": stats.kurtosis(s),
            "shapiro_p": stats.shapiro(s).pvalue, "dagostino_p": stats.normaltest(s).pvalue,
            "mean/median": s.mean() / s.median() if s.median() else np.nan}

rows = [
    moments(panel.tucson_encounters, "Aylık yakalama (Tucson)", mode_bin=5000),
    moments(panel.deaths, "Aylık ölüm (tümü)"),
    moments(panel.deaths_recent, "Aylık ölüm (taze, PMI≤1 hafta)"),
    moments(panel.deaths_per_10k, "Ölüm / 10bin yakalama", mode_bin=5),
    moments(deaths.Age, "Yaş (kişi düzeyi)"),
    moments(deaths.pmi_rank, "PMI sırası (0=<1 gün … 6=>6-8 ay)"),
]
m = pd.DataFrame(rows).set_index("değişken")
m["normal mi? (α=0.05)"] = np.where((m.shapiro_p > .05) & (m.dagostino_p > .05), "EVET", "HAYIR")
m.to_csv(P / "principal_moments.csv")
pd.set_option("display.width", 250, "display.max_columns", 30)
print(m.drop(columns=["Q1", "Q3"]).round(3).T.to_string())

cols = ["tucson_encounters", "deaths", "deaths_recent", "deaths_per_10k"]
print("\nKOVARYANS:\n", panel[cols].cov().round(1).to_string())
print("\nPEARSON r:\n", panel[cols].corr().round(2).to_string())
print("\nSPEARMAN ρ:\n", panel[cols].corr(method="spearman").round(2).to_string())

# 'Ortalama berbat bir göstergedir' — dönemlere göre aylık yakalama
per = pd.cut(panel.fiscal_year, [1999, 2010, 2020, 2024], labels=["FY2000–10", "FY2011–20", "FY2021–24"])
print("\nDönemlere göre aylık yakalama:\n", panel.groupby(per, observed=True).tucson_encounters
      .agg(["mean", "median", "min", "max"]).round(0).to_string())
print("Genel ortalama:", round(panel.tucson_encounters.mean()),
      "| bu değere ±%10 yakın ay sayısı:",
      int(panel.tucson_encounters.between(panel.tucson_encounters.mean()*.9, panel.tucson_encounters.mean()*1.1).sum()), "/ 300")
