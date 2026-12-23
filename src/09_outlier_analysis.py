"""Adım 9 — Outlier analizi. Aykırı değerlere bakılmadan analize geçilmez.
Kurallar (önceden):
  IQR       : x < Q1 − 1.5·IQR veya x > Q3 + 1.5·IQR (Tukey; dağılımdan bağımsız)
  Z-score   : |z| > 3  (normal dağılım varsayar — verimiz normal değil, yanılması beklenir)
  Robust Z  : |0.6745·(x − medyan)/MAD| > 3.5 (Iglewicz & Hoaglin; medyan/MAD uç değerden etkilenmez)
  Bağlamsal : aynı takvim ayının diğer yıllarına göre robust z > 3.5 ('Kasımda 30°C' mantığı)
  Toplu olay: aynı gün + 10 km içinde ≥ 3 ölüm
  İmkânsız  : koordinat Arizona sınırları dışında / tarih aralık dışı"""
import pandas as pd, numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "data/processed"
panel = pd.read_csv(P / "monthly_panel.csv", parse_dates=["date"])
d = pd.read_csv(P / "deaths_encoded.csv", parse_dates=["date"])

def flags(s):
    q1, q3 = s.quantile([.25, .75]); iqr = q3 - q1
    z = (s - s.mean()) / s.std()
    mad = (s - s.median()).abs().median()
    rz = 0.6745 * (s - s.median()) / mad if mad else pd.Series(0, index=s.index)
    return pd.DataFrame({"IQR": (s < q1 - 1.5 * iqr) | (s > q3 + 1.5 * iqr), "Z": z.abs() > 3, "RobustZ": rz.abs() > 3.5})

# ---------- 1) Üç yöntemin karşılaştırması ----------
rows = []
for col in ["tucson_encounters", "deaths", "deaths_recent", "deaths_per_10k"]:
    f = flags(panel[col]); panel[[f"{col}_{k}" for k in f]] = f.values
    rows.append({"değişken": col, **f.sum().to_dict(), "üçü birden": int(f.all(axis=1).sum()),
                 "yalnız IQR/Robust (Z kaçırdı)": int(((f.IQR | f.RobustZ) & ~f.Z).sum())})
fa = flags(d["Age"].dropna())
rows.append({"değişken": "Age (kişi)", **fa.sum().to_dict(), "üçü birden": int(fa.all(axis=1).sum()),
             "yalnız IQR/Robust (Z kaçırdı)": int(((fa.IQR | fa.RobustZ) & ~fa.Z).sum())})
cmp = pd.DataFrame(rows); print("YÖNTEM KARŞILAŞTIRMASI (işaretlenen sayısı)\n", cmp.to_string(index=False))
age = d["Age"].dropna(); q1, q3 = age.quantile([.25, .75])
print(f"Yaş IQR sınırları: [{q1 - 1.5*(q3-q1):.1f}, {q3 + 1.5*(q3-q1):.1f}] → üst uçtaki yaşlar:",
      sorted(age[age > q3 + 1.5 * (q3 - q1)].astype(int).unique()))

# ---------- 2) Bağlamsal outlier: aynı takvim ayına göre ----------
def seasonal_rz(col):
    g = panel.groupby("month")[col]
    med = g.transform("median"); mad = g.transform(lambda s: (s - s.median()).abs().median())
    return 0.6745 * (panel[col] - med) / mad.replace(0, np.nan)
for col in ["deaths", "deaths_recent"]:
    panel[f"{col}_seasonal_rz"] = seasonal_rz(col)
    panel[f"{col}_contextual"] = panel[f"{col}_seasonal_rz"].abs() > 3.5
ctx = panel[panel.deaths_contextual | panel.deaths_recent_contextual]
print("\nBAĞLAMSAL OUTLIER AYLAR (aynı ayın diğer yıllarına göre):\n",
      ctx[["date", "deaths", "deaths_recent", "deaths_seasonal_rz", "deaths_recent_seasonal_rz", "deaths_IQR"]].round(1).to_string(index=False))

# ---------- 3) Toplu ölüm olayları: aynı gün + 10 km ----------
def km(lat1, lon1, lat2, lon2):
    r = np.radians; a = np.sin(r(lat2-lat1)/2)**2 + np.cos(r(lat1))*np.cos(r(lat2))*np.sin(r(lon2-lon1)/2)**2
    return 6371 * 2 * np.arcsin(np.sqrt(a))
d["event_id"] = np.nan; eid = 0
for day, g in d.dropna(subset=["Latitude"]).groupby("date"):
    if len(g) < 3: continue
    idx = g.index.tolist(); used = set()
    for i in idx:
        if i in used: continue
        near = [j for j in idx if j not in used and km(g.at[i, "Latitude"], g.at[i, "Longitude"], g.at[j, "Latitude"], g.at[j, "Longitude"]) <= 10]
        if len(near) >= 3:
            eid += 1; d.loc[near, "event_id"] = eid; used.update(near)
ev = d.dropna(subset=["event_id"]).groupby("event_id").agg(tarih=("date", "first"), ölüm=("record_id", "size"),
        arazi=("land_type", "first"), koridor=("corridor_g", "first"), neden=("cause_group", lambda s: s.mode()[0]))
print(f"\nTOPLU ÖLÜM OLAYLARI (aynı gün, 10 km, ≥3): {len(ev)} olay, {int(ev.ölüm.sum())} ölüm "
      f"(tüm ölümlerin %{ev.ölüm.sum()/len(d)*100:.1f}'i)\n", ev.sort_values("ölüm", ascending=False).head(10).to_string())

# ---------- 4) İmkânsız değerler ----------
az = d.Latitude.between(31.3, 37.0) & d.Longitude.between(-114.9, -109.0)
bad_coord = d[d.Latitude.notna() & ~az]
print(f"\nİMKÂNSIZ/ŞÜPHELİ: Arizona kutusu dışında koordinat = {len(bad_coord)}, koordinatı boş = {int(d.Latitude.isna().sum())}, "
      f"tarih aralık dışı = {int((~d.fiscal_year.between(2000, 2024)).sum())}")
if len(bad_coord): print(bad_coord[["record_id", "date", "Latitude", "Longitude", "land_type"]].to_string(index=False))

panel.to_csv(P / "monthly_panel_outliers.csv", index=False)
d.to_csv(P / "deaths_outliers.csv", index=False)
cmp.to_csv(P / "outlier_method_comparison.csv", index=False)
ev.to_csv(P / "mass_casualty_events.csv")
