"""Adım 10 — Outlier sınıflandırma + etki testi + Şekil 9.
Etki testi kuralı (önceden): Ana sonuçlar outlier'lar çıkarılınca YÖN değiştirmiyor ve büyüklük
%20'den az değişiyorsa bulgu 'outlier'a dayanıklı' sayılır."""
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
P, FIG = ROOT / "data/processed", ROOT / "figures"
p = pd.read_csv(P / "monthly_panel_outliers.csv", parse_dates=["date"])
d = pd.read_csv(P / "deaths_outliers.csv", parse_dates=["date"])

# ---------- Olay kümelerini ikiye ayır: taze = gerçek toplu ölüm, eski = bulunma (arama) kümesi ----------
ev = d.dropna(subset=["event_id"]).groupby("event_id")["recent_death_01"].mean()
d["event_type"] = d["event_id"].map(lambda e: np.nan if pd.isna(e) else ("toplu_olum" if ev[e] > .5 else "bulunma_kumesi"))

# ---------- Etki testi ----------
def annual(df_deaths):
    y = df_deaths.groupby("fiscal_year").agg(all=("record_id", "size"), recent=("recent_death_01", "sum"))
    return y.join(p.groupby("fiscal_year")["tucson_encounters"].sum())
def metrics(y):
    rate_a, rate_r = y["all"] / y.tucson_encounters, y["recent"] / y.tucson_encounters
    fold = lambda r: r.loc[2015:2019].mean() / r.loc[2000:2004].mean()
    return {"ρ(yakalama, taze ölüm)": stats.spearmanr(y.tucson_encounters, y.recent).statistic,
            "ρ(yakalama, tüm ölüm)": stats.spearmanr(y.tucson_encounters, y["all"]).statistic,
            "oran artışı – tümü (x)": fold(rate_a), "oran artışı – taze (x)": fold(rate_r)}
scen = {"Tüm veri": d,
        "Gerçek toplu ölümler hariç": d[d.event_type != "toplu_olum"],
        "Tüm olay kümeleri hariç": d[d.event_type.isna()],
        "Global IQR-outlier aylar hariç": d[~d.ym.isin(p.loc[p.deaths_IQR, "date"].dt.strftime("%Y-%m-%d"))]}
imp = pd.DataFrame({k: metrics(annual(v)) for k, v in scen.items()}).T
base = imp.loc["Tüm veri"]
imp["max_değişim_%"] = ((imp - base).abs() / base.abs() * 100).max(axis=1)
imp["yön_aynı"] = (np.sign(imp[base.index]) == np.sign(base)).all(axis=1)
print("ETKİ TESTİ\n", imp.round(2).to_string())
print("Sonuç:", "Outlier'a DAYANIKLI ✓" if ((imp["max_değişim_%"] < 20) & imp["yön_aynı"]).all() else "Bazı senaryolarda %20+ değişim → raporla")

# Ortalama vs medyan duyarlılığı (aylık ölüm)
wo = p.loc[~p.deaths_IQR, "deaths"]
print(f"\nAylık ölüm: ortalama {p.deaths.mean():.2f} → outlier'sız {wo.mean():.2f} (%{(wo.mean()/p.deaths.mean()-1)*100:.1f}) | "
      f"medyan {p.deaths.median():.1f} → {wo.median():.1f} (%{(wo.median()/p.deaths.median()-1)*100:.1f})")

# ---------- Sınıflandırma özeti ----------
cls = pd.DataFrame([
    ["Hatalı / imkânsız değer", "Yaş 99 (iskelet, 'bilinmiyor' kodu)", 1, "NaN yapıldı (K-009)"],
    ["Hatalı / imkânsız değer", "Arizona dışı koordinat, aralık dışı tarih", 0, "Yok — kontrol edildi"],
    ["Gerçek, mevsimsel uç", "Temmuz 2005: 69 ölüm (3 global yöntem de işaretledi)", 1, "Korundu: Temmuz bağlamında robust z = 3,2 < 3,5"],
    ["Gerçek, bağlamsal (mevsim dışı)", "Kış ayları: Oca 2007, Oca 2010, Mar 2006 — soğuk maruziyeti", int(p.deaths_recent_contextual.sum()), "Korundu + bayrak: hava olayı"],
    ["Gerçek, tek olay", "Toplu ölüm (taze, aynı gün ≤10 km): çoğu trafik/şiddet", int((d.event_type == "toplu_olum").sum()), "Korundu + duyarlılık analizi"],
    ["Ölçüm/arama artefaktı", "Bulunma kümesi: aynı gün bulunan eski kalıntılar", int((d.event_type == "bulunma_kumesi").sum()), "Korundu; ölüm zamanı değil ARAMA zamanını gösterir"],
    ["Gerçek, temsil edici olmayan", "Yaş 60–70 (IQR üst sınırı 59)", int((d.Age > 59).sum()), "Korundu: gerçek kişiler, sayıca az"],
], columns=["sınıf", "örnek", "kayıt/ay", "karar"])
print("\n", cls.to_string(index=False))
cls.to_csv(P / "outlier_classification.csv", index=False)
imp.round(3).to_csv(P / "outlier_impact.csv")
d.to_csv(P / "deaths_outliers.csv", index=False)

# ---------- Şekil 9: global vs bağlamsal outlier ----------
SURF, INK, INK2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3df"
BLUE, ORANGE = "#2a78d6", "#eb6834"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "axes.edgecolor": GRID,
    "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "text.color": INK,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": .6, "axes.spines.top": False,
    "axes.spines.right": False, "font.size": 10, "axes.titlesize": 11, "axes.titleweight": "bold"})
months = ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"]
fig, axs = plt.subplots(1, 2, figsize=(13, 4.6), gridspec_kw={"width_ratios": [1, 1]})
for ax, col, ttl in [(axs[0], "deaths", "Tüm ölümler"), (axs[1], "deaths_recent", "Taze ölümler")]:
    data = [p.loc[p.month == m, col] for m in range(1, 13)]
    ax.boxplot(data, tick_labels=months, widths=.55, patch_artist=True, showfliers=False,
               boxprops=dict(facecolor="#cde2fb", edgecolor=BLUE), medianprops=dict(color=INK, lw=2),
               whiskerprops=dict(color=BLUE), capprops=dict(color=BLUE))
    jitter = np.random.default_rng(1).uniform(-.18, .18, len(p))
    ctxf = p[f"{col}_contextual"]
    ax.scatter(p.month[~ctxf] + jitter[~ctxf], p.loc[~ctxf, col], s=7, color=INK2, alpha=.35, edgecolors="none")
    ax.scatter(p.month[ctxf] + jitter[ctxf], p.loc[ctxf, col], s=46, color=ORANGE, edgecolors=SURF, linewidths=1.5, zorder=3)
    seen = {}
    for _, r in p[ctxf].sort_values(col, ascending=False).iterrows():
        k = seen.get(r.month, 0); seen[r.month] = k + 1
        ax.annotate(f"{months[r.month-1]} {r.date.year}", (r.month, r[col]), xytext=(8, 4 - 12 * k),
                    textcoords="offset points", fontsize=8.5)
    jul = p[p.date == "2005-07-01"].iloc[0]
    ax.scatter([7], [jul[col]], s=46, facecolors="none", edgecolors=INK2, linewidths=1.5, zorder=3)
    ax.annotate("Tem 2005 (global outlier, bağlamda değil)", (7, jul[col]), xytext=(8, -3), textcoords="offset points", fontsize=8.5, color=INK2)
    ax.set_title(ttl, loc="left"); ax.set_ylabel("ölüm / ay"); ax.grid(axis="x", visible=False)
fig.suptitle("Şekil 9 · Outlier bağlama göre değişir: Temmuz 2005 (69 ölüm) yazın içinde olağan uç; Ocak ayında 7–8 taze ölüm ise gerçek anomali (turuncu)\n"
             "Turuncu = aynı takvim ayının diğer yıllarına göre robust z > 3,5 · kışın öne çıkan aylarda neden: soğuk maruziyeti (hipotermi)",
             x=.06, ha="left", y=1.0, fontsize=11.5, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, .96))
fig.savefig(FIG / "F9_baglamsal_outlier.png", dpi=160, bbox_inches="tight"); plt.close(fig)
