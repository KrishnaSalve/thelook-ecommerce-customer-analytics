import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap


COHORT_CSV = "data/Cohort Retention.csv"
LTV_CSV = "data/LTV per Customer.csv"
OUT_DIR = "charts"
os.makedirs(OUT_DIR, exist_ok=True)


INK, MUTED, GRID = "#1f2933", "#7b8794", "#e4e7eb"
ACCENT = "#2a7de1"

plt.rcParams.update({
    "figure.dpi": 130,
    "savefig.dpi": 160,
    "font.size": 11,
    "font.family": "DejaVu Sans",
    "axes.edgecolor": GRID,
    "axes.linewidth": 0.8,
    "axes.titlesize": 13,
    "axes.titleweight": "bold",
    "axes.titlecolor": INK,
    "axes.labelcolor": MUTED,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "text.color": INK,
})

BLUES = LinearSegmentedColormap.from_list("brandblue", ["#f0f6fd", "#2a7de1", "#0a3977"])


def cohort_heatmap():
    df = pd.read_csv(COHORT_CSV)

    sizes = df[df.month_offset == 0].set_index("cohort_month")["active_users"]

    piv = (df[df.month_offset.between(0,12)]
           .pivot(index="cohort_month", columns="month_offset", values="active_users")
           .sort_index())
    retention = piv.div(sizes, axis=0) * 100

    retention = retention[sizes.reindex(retention.index) >= 30]

    fig, ax = plt.subplots(figsize=(11,9))
    data = retention.values
    im = ax.imshow(data, cmap=BLUES, aspect="auto", vmin=0, vmax=max(8, np.nanpercentile(data[:, 1:], 98)))

    ax.set_xticks(range(retention.shape[1]))
    ax.set_xticklabels(retention.columns)
    ax.set_yticks(range(retention.shape[0]))
    ax.set_yticklabels([c[:7] for c in retention.index])
    ax.set_xlabel("Month since first order")
    ax.set_ylabel("Cohort (month of first order)")
    ax.set_title("Monthly repeat-purchase retention y cohort\n"
                 "Month 0 = 100% by definition; the story is how fast it falls",
                 loc="left")

    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            v = data[i, j]
            if np.isnan(v):
                continue
            txt = "100%" if j == 0 else (f"{v:.0f}%" if v >= 0.5 else ".")
            ax.text(j, i, txt, ha="center", va="center", fontsize=7,
                    color="white" if v > np.nanpercentile(data[:, 1:], 80) else MUTED)

    cb = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.02)
    cb.set_label("% of cohort active", color=MUTED)
    cb.outline.set_edgecolor(GRID)
    fig.tight_layout()
    fig.savefig(f"{OUT_DIR}/cohort_retention_heatmap.png", bbox_inches="tight")
    plt.close(fig)

    m1 = retention[1].mean()
    m3 = retention[3].mean() if 3 in retention else np.nan
    print(f"[cohort] cohorts shown: {retention.shape[0]} | avg month-1 retention: {m1:.1f}% | avg month-3: {m3:.1f}%")

    return retention


def ltv_distribution(ltv):
    v = ltv["LTV_Revenue"].clip(lower=0)
    p50, p90, p99 = v.quantile([.5, .9, .99])
    cap = v.quantile(.99)

    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.hist(v[v <= cap], bins=60, color=ACCENT, alpha=0.85, edgecolor="white", linewidth=0.3)
    for x, lbl in [(p50, f"median ${p50:,.0f}"), (p90, f"P90 ${p90:,.0f}"), (p99, f"P99 ${p99:,.0f}")]:
        ax.axvline(x, color=INK, linewidth=1, linestyle="--")
        ax.text(x, ax.get_ylim()[1]*0.92, lbl, rotation=90, va="top", ha="right", fontsize=8, color=INK)

    ax.set_xlabel("Lifetime revenue per customer (USD, trimmed at P99)")
    ax.set_ylabel("Customers")
    ax.set_title("Customer lifetime value is right-skewed\n"
                 "A median customer is worth ~${:,.0f}; the top decile carries the revenue".format(p50),
                 loc="left")

    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="y", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(f"{OUT_DIR}/ltv_distribution.png", bbox_inches="tight")
    plt.close(fig)

    top10_share = v[v >= p90].sum() / v.sum() * 100
    print(f"[ltv] median ${p50:,.0f} P90 ${p90:,.0f} P99 ${p99:,.0f} | top 10% of customers = {top10_share:,.0f}% of revenue")

    return p50, p90, p99, top10_share


def orders_per_customer(ltv):
    oc = ltv["orders"].clip(upper=6)
    counts = oc.value_counts().sort_index()
    labels = [str(int(i)) if i < 6 else "6+" for i in counts.index]
    share = counts / counts.sum() * 100

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(labels, counts.values, color=ACCENT, width=0.72)
    bars[0].set_color(MUTED)

    for b, s in zip(bars, share):
        ax.text(b.get_x() + b.get_width()/2, b.get_height(), f"{s:,.0f}%", ha="center", va="bottom", fontsize=9, color=INK)

    ax.set_xlabel("Lifetime orders per customer")
    ax.set_ylabel("Customers")
    ax.set_title("Most customers buy once\n"
                 f"{share.iloc[0]:,.0f}% of customers place a single lifetime order - the retention problem in one bar",
                 loc="left")

    for s in ("top", "right"):
        ax.spines[s].set_visible(False)

    ax.grid(axis="y", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(f"{OUT_DIR}/orders_per_customer.png", bbox_inches="tight")
    plt.close(fig)
    print(f"[orders] one-and-done share: {share.iloc[0]:,.0f}% | repeat (2+): {100-share.iloc[0]:,.0f}%")

    return share.iloc[0]


def funnel():
    stages = ["Viewed product", "Added to cart", "Purchased"]
    vals = [681466, 431969, 181466]
    pct_top = [v / vals[0] * 100 for v in vals]
    step_drop = [None] + [(1 - vals[i]/vals[i-1]) * 100 for i in range(1, len(vals))]

    fig, ax = plt.subplots(figsize=(10, 4.8))
    y = range(len(stages))[::-1]
    bars = ax.barh(list(y), vals, color=[ACCENT, ACCENT, "#0a3977"], height=0.62)

    for yi, v, pt, sd in zip(y, vals, pct_top, step_drop):
        ax.text(v + vals[0] * 0.01, yi, f"{v:,} ({pt:,.0f}%)", va="center", fontsize=10, color=INK)

        if sd is not None:
            ax.text(v/2, yi+0.32, f"↓ {sd:,.0f}% drop", va="center", ha="center", fontsize=8, color="#b02a37", fontweight="bold")

    ax.set_yticks(list(y))
    ax.set_yticklabels(stages)
    ax.set_xlabel("Distinct sessions")
    ax.set_title("Where sessions leak: 37% add to cart, and most of those abandon\n"
                 "Cart abandonment is the single biggest leak in the funnel",
                 loc="left")

    for s in ("top", "right"):
        ax.spines[s].set_visible(False)

    ax.grid(axis="x", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    ax.set_xlim(0, vals[0] * 1.18)
    fig.tight_layout()
    fig.savefig(f"{OUT_DIR}/funnel.png", bbox_inches="tight")
    plt.close(fig)
    cart_abandon = (1 - vals[2] / vals[1]) * 100
    print(f"[funnel] view -> cart {step_drop[1]:,.0f}% drop | cart -> purchase abandonment {cart_abandon:,.0f}% | overall conversion {pct_top[2]:,.0f}%")


if __name__ == "__main__":
    ltv = pd.read_csv(LTV_CSV)
    print(f"Loaded {len(ltv):,} customers")
    cohort_heatmap()
    ltv_distribution(ltv)
    orders_per_customer(ltv)
    funnel()
    print("Done -> ./charts/")
