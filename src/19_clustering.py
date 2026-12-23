"""Adım 19 — Kümeleme ve doğrulaması: K-Means ve DBSCAN (ölüm konumları, km), koridorlarla karşılaştırma; koridor benzerliği (kosinüs)."""
import numpy as np, pandas as pd
from sklearn.cluster import DBSCAN, KMeans
from sklearn.metrics import adjusted_rand_score, calinski_harabasz_score, davies_bouldin_score, silhouette_score
from _plot_style import *
d = pd.read_csv(P / "deaths_features.csv", parse_dates=["date"]); g = d[~d.location_unreliable].copy()
kx, ky = 111.32 * np.cos(np.radians(32.0)), 110.57                 # derece → km (Öklid mesafesi anlamlı olsun)
X = np.c_[(g.Longitude + 112) * kx, (g.Latitude - 32) * ky]; rng = np.random.default_rng(42)
print("n =", len(X))
rows = []
for k in range(2, 13):
    km = KMeans(k, n_init=20, random_state=42).fit(X)
    ar = []                                                          # kararlılık: %80 alt örneklemle yeniden kümele
    for b in range(20):
        i = rng.choice(len(X), int(.8 * len(X)), replace=False)
        ar.append(adjusted_rand_score(km.labels_[i], KMeans(k, n_init=5, random_state=b).fit_predict(X[i])))
    rows.append(dict(k=k, inertia=km.inertia_, silhouette=silhouette_score(X, km.labels_), davies_bouldin=davies_bouldin_score(X, km.labels_),
                     calinski=calinski_harabasz_score(X, km.labels_), kararlilik_ARI=np.mean(ar), koridor_ARI=adjusted_rand_score(g.corridor_g, km.labels_)))
v = pd.DataFrame(rows); v.to_csv(P / "kmeans_validation.csv", index=False); print(v.round(3).to_string(index=False))
# Karşılaştırma tabanı: aynı alana rastgele (düzgün) dağılmış noktalarda silhouette
base = []
for k in v.k:
    U = np.c_[rng.uniform(*np.percentile(X[:, 0], [1, 99]), len(X)), rng.uniform(*np.percentile(X[:, 1], [1, 99]), len(X))]
    base.append(silhouette_score(U, KMeans(k, n_init=5, random_state=0).fit_predict(U)))
v["rastgele_silhouette"] = base; v.to_csv(P / "kmeans_validation.csv", index=False); print("rastgele taban:", np.round(base, 3))
K = int(v.loc[v.silhouette.idxmax(), "k"]); km = KMeans(K, n_init=20, random_state=42).fit(X); g["kume"] = km.labels_ + 1
print("seçilen k =", K); prof = g.groupby("kume").agg(n=("y" if "y" in g else "record_id", "size"), koridor=("corridor_g", lambda s: s.mode()[0]),
    koridor_payi=("corridor_g", lambda s: s.value_counts(normalize=True).iloc[0]), iskelet=("skeletal", "mean"), sicak=("cause_Maruziyet – sıcak", "mean"),
    sinir_km=("dist_border_km", "median"), taze=("recent_death_01", "mean")); prof.to_csv(P / "kmeans_profiles.csv"); print(prof.round(2).to_string())
db = []
for eps in (2, 3, 4, 5, 6, 8):
    for ms in (20, 40):
        l = DBSCAN(eps=eps, min_samples=ms).fit_predict(X); nn = l >= 0; nc = l.max() + 1
        db.append(dict(eps_km=eps, min_samples=ms, kume=nc, gurultu=1 - nn.mean(), en_buyuk=(np.bincount(l[nn]).max() / len(X)) if nn.any() else 0,
                       silhouette=silhouette_score(X[nn], l[nn]) if nc > 1 else np.nan))
db = pd.DataFrame(db); db.to_csv(P / "dbscan_grid.csv", index=False); print(db.round(3).to_string(index=False))
# ---------- Benzerlik: koridorların 12 aylık taze ölüm profili ----------
f = g[g.recent_death_01 == 1]; big = f.corridor_g.value_counts(); big = [c for c in big.index if big[c] >= 30 and c not in ("Diğer", "North of Corridor Divisions")]
T = pd.crosstab(f.corridor_g, f.date.dt.month, normalize="index").loc[big]
N = T.values / np.linalg.norm(T.values, axis=1, keepdims=True); S = pd.DataFrame(N @ N.T, index=big, columns=big)
S.to_csv(P / "corridor_similarity.csv"); print("\nKosinüs:\n", S.round(2).to_string(), "\n", f.corridor_g.value_counts().loc[big].to_dict())
# ---------- Şekiller ----------
PAL = [TERRA, BLUE, "#C9962F", "#5B7A4A", "#7A5480", "#2E7D32", "#D98A73", "#6FA3BF", "#A3A04A", "#9B6B43", "#444444", "#B9A0C0"]
BORDER = np.array([[32.7180, -114.7194], [32.4945, -114.8131], [31.3322, -111.0748], [31.3322, -109.0500]])
fig, axs = plt.subplots(1, 2, figsize=(16, 6.4), gridspec_kw={"width_ratios": [1.75, 1], "wspace": .16})
ax = axs[0]
for i in range(1, K + 1): s = g[g.kume == i]; ax.scatter(s.Longitude, s.Latitude, s=14, color=PAL[i - 1], alpha=.95, edgecolors="none")
ax.plot(BORDER[:, 1], BORDER[:, 0], color=INK, lw=2.2)
for i in range(1, K + 1):
    s = g[g.kume == i]; ax.text(s.Longitude.mean(), s.Latitude.mean(), str(i), fontsize=20, fontweight="bold", ha="center", va="center",
                                bbox=dict(boxstyle="circle,pad=.25", fc="#FFFFFF", ec=INK, lw=1.5))
ax.set_xlim(-114.2, -109.0); ax.set_ylim(31.2, 33.5); ax.set_aspect(1 / np.cos(np.radians(32))); ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
[s.set_visible(False) for s in ax.spines.values()]; ax.set_title(f"K-Means, k = {K}")
ax = axs[1]; ax.plot(v.k, v.silhouette, color=TERRA, lw=3, marker="o", ms=9); ax.plot(v.k, v.rastgele_silhouette, color=GREY, lw=2.5, ls="--")
ax.text(12, v.silhouette.iloc[-1] + .015, "veri", color=TERRA, ha="right"); ax.text(12, .30, "rastgele noktalar", color=BODY, ha="right")
ax.set_ylim(0, .7); ax.yaxis.set_major_formatter(commafmt()); ax.set_xticks(range(2, 13, 2)); ax.set_xlabel("küme sayısı k"); ax.set_title("Silhouette")
save(fig, "F20_kumeleme.png", "G14_kumeleme.png")
fig, ax = plt.subplots(figsize=(11, 8.2)); im = ax.imshow(S, cmap=matplotlib.colors.LinearSegmentedColormap.from_list("a", ["#FFF3E0", TERRA]), vmin=.5, vmax=1)
for i in range(len(big)):
    for j in range(len(big)): ax.text(j, i, tr(S.iloc[i, j]), ha="center", va="center", fontsize=17, color="white" if S.iloc[i, j] > .85 else INK)
ax.set_xticks(range(len(big)), big, rotation=35, ha="right"); ax.set_yticks(range(len(big)), big); ax.grid(False); [s.set_visible(False) for s in ax.spines.values()]
save(fig, "F21_koridor_benzerlik.png", "G15_benzerlik.png")
