"""Adım 11 — Feature engineering.
Kişi düzeyi : dist_border_km (sınıra en kısa mesafe), season, period (3 rejim), title42
Aylık panel : iskelet / federal alan / belirlenemedi payları, medyan sınır mesafesi (tüm + taze), mevsim sin/cos
Sınır hattı (Arizona–Sonora, yaklaşık): Yuma'da Colorado Nehri → San Luis → düz çizgi → 31°20′K 111°04′B → doğuya
31°20′K paraleli boyunca New Mexico sınırına (Gadsden Antlaşması hattı)."""
import pandas as pd, numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "data/processed"
d = pd.read_csv(P / "deaths_outliers.csv", parse_dates=["date"])
panel = pd.read_csv(P / "monthly_panel_outliers.csv", parse_dates=["date"])

BORDER = np.array([[32.7180, -114.7194], [32.4945, -114.8131], [31.3322, -111.0748], [31.3322, -109.0500]])
def dist_to_border_km(lat, lon):
    # yerel eşdikdörtgen izdüşüm (Arizona ölçeğinde hata < %1)
    kx, ky = 111.32 * np.cos(np.radians(32.0)), 110.57
    px, py = lon * kx, lat * ky
    best = np.full(len(lat), np.inf)
    for (a_lat, a_lon), (b_lat, b_lon) in zip(BORDER[:-1], BORDER[1:]):
        ax_, ay_, bx, by = a_lon * kx, a_lat * ky, b_lon * kx, b_lat * ky
        t = np.clip(((px - ax_) * (bx - ax_) + (py - ay_) * (by - ay_)) / ((bx - ax_)**2 + (by - ay_)**2), 0, 1)
        best = np.minimum(best, np.hypot(px - (ax_ + t * (bx - ax_)), py - (ay_ + t * (by - ay_))))
    return best

# Konumu güvenilmez (taşınmış/tarif yok) kayıtlarda mesafe hesaplanmaz (K-020)
d["dist_border_km"] = np.where(d["location_unreliable"], np.nan, dist_to_border_km(d.Latitude.values, d.Longitude.values))
# Geçerlilik kontrolü: sınırın güneyine düşen (Meksika tarafı) nokta var mı?
south = d.Latitude < 31.3322 - 0.01
print(f"Sınır hattının güneyinde kalan nokta: {int((south & (d.Longitude > -111.07)).sum())} (31°20′ paralelinin doğusunda)")

# Issızlık vekili: en yakın yerleşime mesafe (20 yerleşim, yaklaşık koordinatlar; yol verisi erişilemedi)
TOWNS = {"Tucson": (32.2226, -110.9747), "Nogales": (31.3404, -110.9343), "Yuma": (32.6927, -114.6277),
         "Ajo": (32.3717, -112.8607), "Sells": (31.9120, -111.8812), "Why": (32.2657, -112.7393),
         "Gila Bend": (32.9478, -112.7168), "Arivaca": (31.5776, -111.3318), "Sasabe": (31.4887, -111.5431),
         "Lukeville": (31.8800, -112.8160), "Douglas": (31.3445, -109.5453), "Sierra Vista": (31.5455, -110.2773),
         "Bisbee": (31.4482, -109.9284), "Casa Grande": (32.8795, -111.7574), "Green Valley": (31.8543, -110.9937),
         "Three Points": (32.0587, -111.2851), "Wellton": (32.6728, -114.1466), "Phoenix": (33.4484, -112.0740),
         "San Luis": (32.4870, -114.7822), "Patagonia": (31.5398, -110.7562)}
kx, ky = 111.32 * np.cos(np.radians(32.0)), 110.57
tw = np.array(list(TOWNS.values()))
dist_town = np.min(np.hypot((d.Longitude.values[:, None] - tw[:, 1]) * kx, (d.Latitude.values[:, None] - tw[:, 0]) * ky), axis=1)
d["dist_town_km"] = np.where(d["location_unreliable"], np.nan, dist_town)

season_map = {12: "Kış", 1: "Kış", 2: "Kış", 3: "İlkbahar", 4: "İlkbahar", 5: "İlkbahar",
              6: "Yaz", 7: "Yaz", 8: "Yaz", 9: "Sonbahar", 10: "Sonbahar", 11: "Sonbahar"}
d["season"] = d.date.dt.month.map(season_map)
period = lambda fy: np.select([fy <= 2010, fy <= 2020], ["P1 FY2000–10 (yüksek geçiş)", "P2 FY2011–20 (düşük geçiş)"], "P3 FY2021–24 (yeniden artış)")
d["period"] = period(d.fiscal_year)
d["skeletal"] = (d.pmi_rank >= 5).astype(float).where(d.pmi_rank.notna())
d.to_csv(P / "deaths_features.csv", index=False)

print("\nSınıra mesafe (km) — dönemlere göre:")
print(d.groupby("period")["dist_border_km"].describe()[["count", "mean", "50%", "75%"]].round(1).to_string())
print("\nEn yakın yerleşime mesafe (km) — dönemlere göre:")
print(d.groupby("period")["dist_town_km"].describe()[["mean", "50%", "75%"]].round(1).to_string())
print("\nTaze ölümlerde (sınır mesafesi medyanı):")
print(d[d.recent_death_01 == 1].groupby("period")["dist_border_km"].median().round(1).to_string())

# ---- aylık özellikler ----
m = d.groupby("ym").agg(share_skeletal=("skeletal", "mean"), share_federal=("land_Federal koruma alanı", "mean"),
                        share_undetermined=("cause_Belirlenemedi", "mean"), med_dist=("dist_border_km", "median"), med_town=("dist_town_km", "median"),
                        share_heat=("cause_Maruziyet – sıcak", "mean")).reset_index()
m_f = d[d.recent_death_01 == 1].groupby("ym")["dist_border_km"].median().rename("med_dist_recent").reset_index()
m["ym"] = pd.to_datetime(m["ym"]); m_f["ym"] = pd.to_datetime(m_f["ym"])
panel = panel.merge(m, left_on="date", right_on="ym", how="left").drop(columns="ym")
panel = panel.merge(m_f, left_on="date", right_on="ym", how="left").drop(columns="ym")
panel["season_sin"] = np.sin(2 * np.pi * panel.month / 12)      # döngüsel kodlama: Aralık ile Ocak yan yana
panel["season_cos"] = np.cos(2 * np.pi * panel.month / 12)
panel["period"] = period(panel.fiscal_year)
panel["t"] = np.arange(len(panel)) / 12                           # yıl cinsinden zaman trendi
panel.to_csv(P / "monthly_features.csv", index=False)
print("\nAylık özellik tablosu:", panel.shape, "| ölüm olmayan aylarda pay değişkenleri NaN:",
      int(panel.share_skeletal.isna().sum()), "ay")
