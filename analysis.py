"""Net sales vs target by month, region and channel from Synthetic_Inputs.xlsx.

Sales and targets are summed separately by shared dimensions (never joined row to row). Targets are not allocated to
salespeople, so there is no salesperson attainment.
"""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["svg.fonttype"] = "none"
matplotlib.rcParams["svg.hashsalt"] = "fixed"
import matplotlib.pyplot as plt

ROOT = Path(__file__).parent
SRC = ROOT / "Synthetic_Inputs.xlsx"
IMG = ROOT / "images"
IMG.mkdir(exist_ok=True)
BLUE, ORANGE, GREY = "#1f4e79", "#e08a1e", "#9aa5b1"


def clean(ax, title, ylabel=""):
    ax.set_title(title, loc="left", fontsize=11, fontweight="bold")
    ax.set_ylabel(ylabel)
    ax.spines[["top", "right"]].set_visible(False)


def save(fig, name):
    fig.tight_layout()
    fig.savefig(IMG / name, format="svg")
    plt.close(fig)

s = pd.read_excel(SRC, sheet_name="FactSales")
t = pd.read_excel(SRC, sheet_name="FactTarget")
s["Net"] = s.Gross_EGP - s.Discount_EGP
assert len(s) == 37 and len(t) == 13
assert abs(s.Net.sum() - 639860) < 0.01 and t.Target_EGP.sum() == 624000


def cmp(cols):
    x = s.groupby(cols).Net.sum().to_frame("Net_Sales").join(t.groupby(cols).Target_EGP.sum(), how="outer").fillna(0)
    x["Gap_EGP"] = x.Net_Sales - x.Target_EGP
    x["Attainment_Pct"] = (x.Net_Sales / x.Target_EGP.where(x.Target_EGP != 0) * 100)  # blank where target is zero
    return x.round(2)


print(f"Net {s.Net.sum():,.0f} | target {t.Target_EGP.sum():,.0f} | attainment {s.Net.sum()/t.Target_EGP.sum():.4%}")
for name, cols in [("month", ["Month"]), ("region", ["Region"]), ("channel", ["Channel"]), ("region_channel", ["Region", "Channel"])]:
    x = cmp(cols); print("\n", x.to_string()); x.to_csv(ROOT / f"attainment_by_{name}.csv")
rep = s.groupby("Salesperson").Net.sum().sort_values(ascending=False)
print("\nNet sales by salesperson (no target)\n", rep.to_string())
zero = cmp(["Region", "Channel"]); zero = zero[zero.Target_EGP == 0]
print("\nRegion/channel with sales but zero target (attainment left blank):", zero.index.tolist())

rc = cmp(["Region", "Channel"]).dropna(subset=["Attainment_Pct"])
fig, ax = plt.subplots(figsize=(8, 4.4))
lab = [f"{r} / {c}" for r, c in rc.index]
ax.barh(lab, rc.Attainment_Pct, color=[BLUE if v >= 100 else ORANGE for v in rc.Attainment_Pct])
ax.axvline(100, color="black", lw=0.8); ax.set_xlim(95, 106); ax.set_xlabel("Attainment (% of target), axis starts at 95%")
clean(ax, "Attainment by region and channel (blue = at or above target)")
save(fig, "attainment_region_channel.svg")

m = cmp(["Month"])
fig, ax = plt.subplots(figsize=(7, 4))
x = range(len(m))
ax.bar([i - 0.2 for i in x], m.Target_EGP, 0.4, color=GREY, label="Target")
ax.bar([i + 0.2 for i in x], m.Net_Sales, 0.4, color=BLUE, label="Net sales")
for i, (v, a) in enumerate(zip(m.Net_Sales, m.Attainment_Pct)): ax.text(i + 0.2, v, f"{a:.1f}%", ha="center", va="bottom", fontsize=9)
ax.set_xticks(list(x), m.index); ax.legend(frameon=False); clean(ax, "Net sales vs target by month (EGP, attainment %)")
save(fig, "sales_vs_target_month.svg")
print("\nAll checks passed.")
