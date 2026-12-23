"""Adım 18 — Sınıflandırma: bir taze ölüm sıcaktan mı, başka nedenden mi?
Lojistik regresyon, Naive Bayes, KNN, SVM. Eğitim FY2000–2019, test FY2020–2024 (model bu yılları görmez).
Ayar seçimi yalnızca eğitimde, 5 katlı çapraz doğrulama ile; aynı toplu olayın kurbanları aynı katta tutulur (sızıntı önlemi)."""
import numpy as np, pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, balanced_accuracy_score, confusion_matrix, f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import GridSearchCV, StratifiedGroupKFold
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.svm import SVC
from _plot_style import *
d = pd.read_csv(P / "deaths_features.csv", parse_dates=["date"])
# Yalnızca taze ölüm: eski kalıntıda bulunma ayı ölüm ayı değildir. Nedeni belirsiz olanın doğru etiketi yok → dışarıda.
f = d[(d.recent_death_01 == 1) & ~d.location_unreliable & ~d.cause_group.isin(["Belirlenemedi", "Maruziyet – belirtilmemiş"])].copy()
f["y"] = (f.cause_group == "Maruziyet – sıcak").astype(int)
mo = f.date.dt.month; f["ay_sin"], f["ay_cos"] = np.sin(2 * np.pi * mo / 12), np.cos(2 * np.pi * mo / 12)
f["grup"] = np.where(f.event_id.notna(), "e" + f.event_id.astype(str), "r" + f.record_id.astype(str))
num = {"ay_sin": "Ay (sin)", "ay_cos": "Ay (cos)", "fiscal_year": "Mali yıl", "Latitude": "Enlem", "Longitude": "Boylam",
       "dist_border_km": "Sınıra uzaklık", "dist_town_km": "Yerleşime uzaklık"}
cat = ["land_type"]; X = f[list(num) + cat]
tr_, te_ = f.fiscal_year <= 2019, f.fiscal_year >= 2020
print(f"n = {len(f)} | eğitim {tr_.sum()} (sıcak %{f.y[tr_].mean()*100:.1f}) | test {te_.sum()} (sıcak %{f.y[te_].mean()*100:.1f})")
pre = ColumnTransformer([("n", StandardScaler(), list(num)), ("c", OneHotEncoder(handle_unknown="ignore", drop=None, sparse_output=False), cat)])
MODELS = {
    "Lojistik regresyon": (LogisticRegression(max_iter=5000, class_weight="balanced"), {"m__C": [.01, .1, 1, 10]}),
    "Naive Bayes": (GaussianNB(), {"m__var_smoothing": [1e-9, 1e-3, 1e-2, 1e-1]}),
    "KNN": (KNeighborsClassifier(), {"m__n_neighbors": [5, 11, 21, 31, 51], "m__weights": ["uniform", "distance"]}),
    "SVM (RBF)": (SVC(class_weight="balanced"), {"m__C": [.1, 1, 10], "m__gamma": ["scale", .03, .1]}),
}
cv = StratifiedGroupKFold(5, shuffle=True, random_state=42)
rows, cms, fitted = [], {}, {}
def score(name, yt, yp, s, cvs=np.nan, par=""):
    rows.append(dict(model=name, cv_dengeli=cvs, dogruluk=accuracy_score(yt, yp), dengeli_dogruluk=balanced_accuracy_score(yt, yp),
        kesinlik=precision_score(yt, yp, zero_division=0), duyarlilik=recall_score(yt, yp), F1=f1_score(yt, yp), AUC=roc_auc_score(yt, s), ayar=par))
    cms[name] = confusion_matrix(yt, yp)
yt = f.y[te_]
dm = DummyClassifier(strategy="most_frequent").fit(X[tr_], f.y[tr_]); score("Çoğunluk sınıfı", yt, dm.predict(X[te_]), np.zeros(te_.sum()))
pay = f[tr_].groupby(mo[tr_]).y.mean(); aylar = pay.index[pay > .5].tolist(); print("Kural ayları (eğitimden):", aylar); assert aylar == [5, 6, 7, 8, 9]
rule = mo.isin(aylar).astype(int); score("Basit kural: Mayıs–Eylül", yt, rule[te_], rule[te_])
for name, (est, grid) in MODELS.items():
    g = GridSearchCV(Pipeline([("pre", pre), ("m", est)]), grid, scoring="balanced_accuracy", cv=cv, n_jobs=2).fit(X[tr_], f.y[tr_], groups=f.grup[tr_])
    b = g.best_estimator_; fitted[name] = b
    s = b.decision_function(X[te_]) if hasattr(b, "decision_function") else b.predict_proba(X[te_])[:, 1]
    score(name, yt, b.predict(X[te_]), s, g.best_score_, str({k[3:]: v for k, v in g.best_params_.items()}))
r = pd.DataFrame(rows); r.to_csv(P / "classification_results.csv", index=False); print(r.round(3).to_string(index=False))
for k, v in cms.items(): print(k, v.tolist())
# Test örneklemi belirsizliği: modeller ile basit kural arasındaki fark (bootstrap %95 GA, dengeli doğruluk)
rng = np.random.default_rng(42); ya = yt.values; R = rule[te_].values; bo = []
for name, b in fitted.items():
    pr = b.predict(X[te_]); df = []
    for _ in range(2000):
        i = rng.integers(0, len(ya), len(ya)); df.append(balanced_accuracy_score(ya[i], pr[i]) - balanced_accuracy_score(ya[i], R[i]))
    lo, hi = np.percentile(df, [2.5, 97.5]); bo.append(dict(model=name, fark=balanced_accuracy_score(ya, pr) - balanced_accuracy_score(ya, R), alt=lo, ust=hi))
bo = pd.DataFrame(bo); bo.to_csv(P / "classification_vs_rule.csv", index=False); print("\nKurala göre fark:\n", bo.round(3).to_string(index=False))
lr = fitted["Lojistik regresyon"]; names = list(num.values()) + [c.replace("land_type_", "") for c in lr["pre"].named_transformers_["c"].get_feature_names_out()]
co = pd.Series(lr["m"].coef_[0], index=names).sort_values(); co.to_csv(P / "logistic_coefficients.csv", header=["katsayi"]); print(co.round(2).to_string())

fig, axs = plt.subplots(1, 2, figsize=(16, 6.4), gridspec_kw={"width_ratios": [1.25, 1], "wspace": .42})
q = r.sort_values("dengeli_dogruluk"); col = [GREY if v in ("Çoğunluk sınıfı", "Basit kural: Mayıs–Eylül") else TERRA for v in q.model]
axs[0].barh(q.model, q.dengeli_dogruluk * 100, color=col, height=.62); axs[0].axvline(50, color=INK, lw=1.8, ls=":")
for i, v in enumerate(q.dengeli_dogruluk): axs[0].text(v * 100 + 1, i, f"%{tr(v*100, 1)}", va="center")
axs[0].set_xlim(0, 100); axs[0].set_xticks([]); axs[0].grid(False); axs[0].spines["bottom"].set_visible(False); axs[0].set_title("Dengeli doğruluk (test FY2020–24)")
c2 = co[co.abs().sort_values().index[-8:]].sort_values()
axs[1].barh(c2.index, c2.values, color=[TERRA if v > 0 else BLUE for v in c2.values], height=.62); axs[1].axvline(0, color=INK, lw=1.5)
axs[1].grid(axis="y", visible=False); axs[1].xaxis.set_major_formatter(commafmt()); axs[1].set_title("Lojistik katsayılar"); axs[1].set_xlabel("← başka neden      sıcak →")
save(fig, "F19_siniflandirma.png", "G13_siniflandirma.png")
