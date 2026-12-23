"""17–19. adımların ortak grafik stili. Her grafik iki kopya kaydedilir:
figures/F..png (beyaz zemin, rapor) ve figures/slides/G..png (beyaz zemin, sunum)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
P, FIG = ROOT / "data/processed", ROOT / "figures"
(FIG / "slides").mkdir(parents=True, exist_ok=True)
INK, BODY, MUTED, GRID = "#111111", "#2B2B2B", "#555555", "#CFCFCF"
TERRA, TERRA_L, BLUE, GREY, GREY_L = "#C62F14", "#F2A33A", "#0B5CAD", "#707070", "#A6A6A6"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 19, "text.color": INK, "axes.labelcolor": BODY,
    "xtick.color": BODY, "ytick.color": BODY, "axes.edgecolor": GRID, "axes.grid": True, "grid.color": GRID, "grid.linewidth": .9, "font.weight": "medium", "axes.labelweight": "medium", "axes.linewidth": 1.4,
    "axes.axisbelow": True, "axes.spines.top": False, "axes.spines.right": False, "axes.facecolor": "none", "legend.frameon": False,
    "axes.titlesize": 20, "axes.titleweight": "bold", "axes.titlelocation": "left"})
def tr(v, k=2): return f"{v:.{k}f}".replace(".", ",").replace("-", "−")
def commafmt(k=1): return FuncFormatter(lambda v, _: tr(v, k))
def save(fig, f_name, g_name):
    fig.savefig(FIG / f_name, dpi=110, bbox_inches="tight", pad_inches=.2, facecolor="white")
    fig.savefig(FIG / "slides" / g_name, dpi=120, bbox_inches="tight", pad_inches=.15, facecolor="white")
    plt.close(fig); print("✓", f_name, "/", g_name)
