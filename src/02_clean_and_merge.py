"""Adım 2 — Temizleme ve birleştirme.
Girdi : data/raw/ogis_migrant_deaths.csv, data/processed/tucson_monthly_fy2000_fy2020.csv,
        data/raw/cbp_resp_tidytuesday.csv
Çıktı : data/processed/deaths_clean.csv   (kişi düzeyi, isimsiz)
        data/processed/monthly_panel.csv  (ay düzeyi: ölüm + yakalama)
Her adımın gerekçesi karar_gunlugu.md'de (K-006 … K-012)."""
import pandas as pd, numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW, PROC = ROOT / "data/raw", ROOT / "data/processed"
FY_START, FY_END = 2000, 2024                      # K-006

# ---------- 1) Ölüm kayıtları ----------
OGIS = RAW / "ogis_migrant_deaths.csv"
if not OGIS.exists():
    raise SystemExit("Eksik dosya: data/raw/ogis_migrant_deaths.csv\nKişi düzeyinde veri olduğu için depoda yok. Nasıl indirileceği: data/raw/README.md")
d = pd.read_csv(OGIS)
n0 = len(d)

# K-007 Etik: isim ve adli tıp dosya no. çıkarılır; yalnızca kimlik DURUMU tutulur
d["identified"] = d["Name"].str.strip().ne("Unidentified")
d = d.drop(columns=["Name", "ML Number"])
d.insert(0, "record_id", range(1, len(d) + 1))

# K-008 Tutarsızlık: büyük/küçük harf farkları birleştirilir
d["County"] = d["County"].str.strip().str.title()
d["Cause of Death"] = d["Cause of Death"].str.strip().str.title()

# K-009 Outlier – yaş: 99 iskelet kalıntısında "bilinmiyor" kodu → NaN.
#        0 yaş (cenin/ölü doğum) gerçek ama nadir → korunur, bayrakla işaretlenir
d.loc[d["Age"] == 99, "Age"] = np.nan
d["age_is_infant_or_fetus"] = d["Age"].eq(0)

# K-010 Tarih: Reporting Date = bulunma/bildirim tarihi. Mali yıl Ekim'de başlar
d["date"] = pd.to_datetime(d["Reporting Date"])
d["fiscal_year"] = d["date"].dt.year + (d["date"].dt.month >= 10).astype(int)
d["ym"] = d["date"].dt.to_period("M").dt.to_timestamp()

# PMI → sıralı kategori + "tarihi güvenilir" bayrağı (≤ 1 hafta)
pmi_order = ["< 1 day", "< 1 week", "< 3 weeks", "< 5 weeks", "< 3 months", "< 6-8 months", "> 6-8 months"]
d["pmi"] = pd.Categorical(d["Post Mortem Interval"].str.strip(), categories=pmi_order, ordered=True)
d["pmi_rank"] = d["pmi"].cat.codes.replace(-1, np.nan)
d["recent_death"] = d["pmi_rank"] <= 1            # < 1 gün veya < 1 hafta

d = d[d["fiscal_year"].between(FY_START, FY_END)].copy()
print(f"Ölüm kayıtları: {n0} → {len(d)} (FY{FY_START}–FY{FY_END})")
d.drop(columns=["Reporting Date", "Post Mortem Interval"]).to_csv(PROC / "deaths_clean.csv", index=False)

# ---------- 2) Tucson yakalamaları (aylık) ----------
pdf = pd.read_csv(PROC / "tucson_monthly_fy2000_fy2020.csv", parse_dates=["date"])
aor = pd.read_csv(RAW / "cbp_resp_tidytuesday.csv")
aor = aor[aor["area_of_responsibility"] == "Tucson Sector"]
mon = {m: i for i, m in enumerate(["OCT","NOV","DEC","JAN","FEB","MAR","APR","MAY","JUN","JUL","AUG","SEP"])}
a = aor.groupby(["fiscal_year", "month_abbv"])["encounter_count"].sum().reset_index()
a["date"] = [pd.Timestamp(fy - 1 if mon[m] < 3 else fy, (mon[m] + 9) % 12 + 1, 1)
             for fy, m in zip(a["fiscal_year"], a["month_abbv"])]
a = a.rename(columns={"encounter_count": "tucson_encounters"})

# K-011 Kaynak geçişi doğrulaması: FY2020 iki kaynakta ay ay aynı olmalı
chk = pdf[pdf.fiscal_year == 2020].merge(a[a.fiscal_year == 2020], on="date", suffixes=("_pdf", "_aor"))
assert (chk["tucson_encounters_pdf"] == chk["tucson_encounters_aor"]).all(), "FY2020 kaynaklar uyuşmuyor!"
print("FY2020: PDF ve AOR 12/12 ay birebir aynı ✓")

enc = pd.concat([pdf[pdf.fiscal_year <= 2020][["date", "fiscal_year", "tucson_encounters"]],
                 a[a.fiscal_year.between(2021, FY_END)][["date", "fiscal_year", "tucson_encounters"]]])
enc["title42_period"] = (enc["date"] >= "2020-03-01") & (enc["date"] <= "2023-05-01")   # K-012

# ---------- 3) Aylık panel ----------
# K-012 Ölüm olmayan aylar EKSİK değil, gerçek SIFIR'dır → fill 0
dm = d.groupby("ym").agg(deaths=("record_id", "size"), deaths_recent=("recent_death", "sum")).reset_index()
panel = enc.merge(dm, left_on="date", right_on="ym", how="left").drop(columns="ym")
panel[["deaths", "deaths_recent"]] = panel[["deaths", "deaths_recent"]].fillna(0).astype(int)
panel["deaths_per_10k"] = panel["deaths"] / panel["tucson_encounters"] * 1e4
panel["month"] = panel["date"].dt.month
panel = panel.sort_values("date").reset_index(drop=True)
assert len(panel) == (FY_END - FY_START + 1) * 12
panel.to_csv(PROC / "monthly_panel.csv", index=False)
print(f"Aylık panel: {len(panel)} ay | ölüm toplamı {panel.deaths.sum()} = kişi kaydı {len(d)}:",
      panel.deaths.sum() == len(d))
