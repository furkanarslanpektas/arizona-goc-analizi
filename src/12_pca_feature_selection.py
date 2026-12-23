"""Adım 12 — Boyut indirgeme: (1) korelasyon + VIF ile gereksiz özellik tespiti, (2) PCA.
Ölçekleme: Robust (K-015). PCA, ölçeklenmemiş veride büyük birimli değişkene (yakalama, binler) teslim olur."""
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.preprocessing import RobustScaler
from sklearn.decomposition import PCA
from statsmodels.stats.outliers_influence import variance_inflation_factor

ROOT = Path(__file__).resolve().parents[1]
P, FIG = ROOT / "data/processed", ROOT / "figures"
m = pd.read_csv(P / "monthly_features.csv", parse_dates=["date"])
feats = {"tucson_encounters": "Yakalama", "deaths_recent": "Taze ölüm", "share_skeletal": "İskelet payı",
         "share_undetermined": "Nedeni belirsiz payı", "share_federal": "Federal alan payı",
         "share_heat": "Sıcak maruziyeti payı", "med_dist": "Sınıra mesafe (medyan)", "med_town": "Yerleşime mesafe (medyan)"}
X = m[list(feats)].dropna()
print(f"PCA veri: {len(X)} ay (ölüm olmayan {len(m) - len(X)} ay pay değişkeni tanımsız olduğu için dışarıda)")

corr = X.corr(method="spearman").round(2)
print("\nSpearman korelasyon:\n", corr.rename(index=feats, columns=feats).to_string())
Xs = pd.DataFrame(RobustScaler().fit_transform(X), columns=X.columns)
vif = pd.Series([variance_inflation_factor(np.column_stack([np.ones(len(Xs)), Xs.values]), i + 1) for i in range(Xs.shape[1])],
                index=[feats[c] for c in X.columns]).round(2)
print("\nVIF (>5 = çoklu doğrusallık riski):\n", vif.to_string())

pca = PCA().fit(Xs)
ev = pd.Series(pca.explained_variance_ratio_, index=[f"PC{i+1}" for i in range(len(feats))])
print("\nAçıklanan varyans:", (ev * 100).round(1).to_dict(), "| kümülatif PC1–3:", round(ev[:3].sum() * 100, 1))
load = pd.DataFrame(pca.components_[:3].T, index=[feats[c] for c in X.columns], columns=["PC1", "PC2", "PC3"]).round(2)
print("\nYükler (loadings):\n", load.to_string())
# Kaiser: özdeğer > 1 (ölçeklenmiş veride varyans kıyası) → kaç bileşen?
eig = pca.explained_variance_ / pca.explained_variance_.mean()
print("Ortalama varyansın üstündeki bileşen sayısı:", int((eig > 1).sum()))

scores = pd.DataFrame(pca.transform(Xs)[:, :2], columns=["PC1", "PC2"], index=X.index)
scores["fiscal_year"] = m.loc[X.index, "fiscal_year"].values; scores["period"] = m.loc[X.index, "period"].values
scores.to_csv(P / "pca_scores.csv", index=False); load.to_csv(P / "pca_loadings.csv"); vif.to_csv(P / "vif.csv")
ev.to_csv(P / "pca_explained_variance.csv")

# Şekil 10 — scree + yükler + skorlar
SURF, INK, INK2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3df"
BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "axes.edgecolor": GRID,
    "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "text.color": INK,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": .6, "axes.spines.top": False,
    "axes.spines.right": False, "font.size": 10, "axes.titlesize": 11, "axes.titleweight": "bold"})
fig, axs = plt.subplots(1, 3, figsize=(15, 4.6), gridspec_kw={"width_ratios": [.8, 1.1, 1.1]})
axs[0].bar(ev.index, ev * 100, color=BLUE, width=.65); axs[0].plot(ev.index, ev.cumsum() * 100, color=ORANGE, lw=2, marker="o", markersize=4)
axs[0].set_title("Açıklanan varyans (%)\nçubuk = bileşen, çizgi = kümülatif", loc="left"); axs[0].grid(axis="x", visible=False)
axs[0].tick_params(axis="x", labelsize=8)
l2 = load[["PC1", "PC2"]].sort_values("PC1")
yy = np.arange(len(l2))
axs[1].barh(yy - .2, l2.PC1, height=.38, color=BLUE, label=f"PC1 (%{ev.iloc[0]*100:.0f})")
axs[1].barh(yy + .2, l2.PC2, height=.38, color=ORANGE, label=f"PC2 (%{ev.iloc[1]*100:.0f})")
axs[1].set_yticks(yy, l2.index, fontsize=9); axs[1].axvline(0, color=INK2, lw=1); axs[1].legend(frameon=False, fontsize=9, loc="lower right")
axs[1].set_title("Yükler: hangi değişken hangi bileşene katkı veriyor", loc="left"); axs[1].grid(axis="y", visible=False)
for per, col in zip(sorted(scores.period.unique()), [BLUE, ORANGE, AQUA]):
    s = scores[scores.period == per]
    axs[2].scatter(s.PC1, s.PC2, s=12, color=col, alpha=.7, edgecolors="none", label=per)
axs[2].legend(frameon=False, fontsize=8.5); axs[2].set_xlabel("PC1"); axs[2].set_ylabel("PC2")
axs[2].set_title("Aylar bileşen uzayında — P1 sağda, P2 solda (kısmi ayrışma)", loc="left")
fig.suptitle("Şekil 10 · PCA: 8 özelliğin %78'i 3 bileşende — PC1 = taze/sıcak ölüm ↔ iskelet/ıssız alan ekseni, PC2 = sınıra mesafe", x=.06, ha="left", fontsize=12.5, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, .95))
fig.savefig(FIG / "F10_pca.png", dpi=160, bbox_inches="tight"); plt.close(fig)
