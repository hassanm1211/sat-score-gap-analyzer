"""
California vs Texas price comparison chart generator.
Outputs PNG charts to the assets/ directory.
"""

import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

ASSETS = "assets"
os.makedirs(ASSETS, exist_ok=True)

CA_COLOR = "#003366"
TX_COLOR = "#bf0a30"
CA_LIGHT = "#6699cc"
TX_LIGHT = "#e87070"
BG       = "#f8f9fb"

plt.rcParams.update({
    "figure.facecolor": BG,
    "axes.facecolor":   BG,
    "font.family":      "DejaVu Sans",
    "axes.spines.top":  False,
    "axes.spines.right": False,
    "axes.grid":        True,
    "grid.color":       "#e0e0e0",
    "grid.linewidth":   0.7,
})


# ── 1. Median Home Prices by City ─────────────────────────────────────────────
def chart_home_prices():
    ca_cities  = ["San Francisco", "San Jose", "Los Angeles", "San Diego", "Sacramento", "Fresno"]
    ca_prices  = [1_200_000, 1_050_000, 850_000, 800_000, 520_000, 310_000]
    tx_cities  = ["Austin", "Dallas", "Fort Worth", "Houston", "San Antonio", "El Paso"]
    tx_prices  = [490_000,  320_000,  305_000,     295_000,  258_000,       180_000]

    fig, axes = plt.subplots(1, 2, figsize=(14, 6), sharey=False)
    fig.suptitle("Median Home Sale Price — California vs Texas (2024)", fontsize=14, fontweight="bold", y=1.01)

    for ax, cities, prices, color, title in [
        (axes[0], ca_cities, ca_prices, CA_COLOR, "California"),
        (axes[1], tx_cities, tx_prices, TX_COLOR, "Texas"),
    ]:
        bars = ax.barh(cities, prices, color=color, height=0.55, zorder=2)
        ax.invert_yaxis()
        ax.set_title(title, color=color, fontweight="bold", fontsize=12)
        ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x/1e6:.1f}M" if x >= 1e6 else f"${int(x/1000)}K"))
        ax.set_xlabel("Median Price")
        ax.grid(axis="y", visible=False)
        for bar, price in zip(bars, prices):
            label = f"${price/1e6:.2f}M" if price >= 1e6 else f"${int(price/1000)}K"
            ax.text(bar.get_width() + 8000, bar.get_y() + bar.get_height() / 2,
                    label, va="center", fontsize=8.5, color=color, fontweight="bold")

    plt.tight_layout()
    path = os.path.join(ASSETS, "ca_tx_home_prices.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"Saved: {path}")


# ── 2. Monthly Rent Comparison ────────────────────────────────────────────────
def chart_rent():
    data = {
        "Los Angeles (CA)":   2_400,
        "San Francisco (CA)": 3_200,
        "San Diego (CA)":     2_200,
        "Sacramento (CA)":    1_600,
        "Austin (TX)":        1_800,
        "Dallas (TX)":        1_600,
        "Houston (TX)":       1_400,
        "San Antonio (TX)":   1_200,
    }
    colors = [CA_COLOR if "(CA)" in c else TX_COLOR for c in data]

    fig, ax = plt.subplots(figsize=(10, 6))
    fig.suptitle("Average Monthly Rent — 1-Bedroom (2024)", fontsize=14, fontweight="bold")

    bars = ax.barh(list(data.keys()), list(data.values()), color=colors, height=0.55, zorder=2)
    ax.invert_yaxis()
    ax.set_xlabel("Monthly Rent (USD)")
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${int(x):,}"))
    ax.grid(axis="y", visible=False)

    for bar, val in zip(bars, data.values()):
        ax.text(bar.get_width() + 20, bar.get_y() + bar.get_height() / 2,
                f"${val:,}", va="center", fontsize=9)

    ca_patch = mpatches.Patch(color=CA_COLOR, label="California")
    tx_patch = mpatches.Patch(color=TX_COLOR, label="Texas")
    ax.legend(handles=[ca_patch, tx_patch], loc="lower right")

    plt.tight_layout()
    path = os.path.join(ASSETS, "ca_tx_rent.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"Saved: {path}")


# ── 3. Cost-of-Living Index ───────────────────────────────────────────────────
def chart_col_index():
    categories = ["Overall", "Housing", "Food", "Transportation", "Healthcare", "Utilities"]
    ca_index   = [142, 207, 113, 120, 115, 102]
    tx_index   = [ 93,  83,  95, 100, 105,  97]

    x = np.arange(len(categories))
    w = 0.35

    fig, ax = plt.subplots(figsize=(11, 6))
    fig.suptitle("Cost of Living Index — California vs Texas (U.S. Avg = 100)", fontsize=14, fontweight="bold")

    ax.bar(x - w / 2, ca_index, w, label="California", color=CA_COLOR, zorder=2, alpha=0.9)
    ax.bar(x + w / 2, tx_index, w, label="Texas",      color=TX_COLOR, zorder=2, alpha=0.9)
    ax.axhline(100, color="#444", linewidth=1.2, linestyle="--", label="U.S. Average (100)", zorder=3)

    ax.set_xticks(x)
    ax.set_xticklabels(categories)
    ax.set_ylabel("Index (100 = national avg)")
    ax.legend()
    ax.set_ylim(0, 240)

    plt.tight_layout()
    path = os.path.join(ASSETS, "ca_tx_col_index.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"Saved: {path}")


# ── 4. Monthly Expense Breakdown ──────────────────────────────────────────────
def chart_expenses():
    categories = ["Housing", "Food", "Transport", "Healthcare", "Utilities", "Childcare"]
    ca_costs   = [2_900, 900, 700, 550, 280, 1_800]
    tx_costs   = [1_600, 760, 580, 500, 260, 1_400]

    x = np.arange(len(categories))
    w = 0.35

    fig, ax = plt.subplots(figsize=(11, 6))
    fig.suptitle("Avg Monthly Household Expenses — California vs Texas (2024)", fontsize=14, fontweight="bold")

    ax.bar(x - w / 2, ca_costs, w, label="California", color=CA_COLOR, zorder=2, alpha=0.9)
    ax.bar(x + w / 2, tx_costs, w, label="Texas",      color=TX_COLOR, zorder=2, alpha=0.9)

    ax.set_xticks(x)
    ax.set_xticklabels(categories)
    ax.set_ylabel("Monthly Cost (USD)")
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${int(x):,}"))
    ax.legend()

    plt.tight_layout()
    path = os.path.join(ASSETS, "ca_tx_expenses.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"Saved: {path}")


# ── 5. Tax Comparison ─────────────────────────────────────────────────────────
def chart_taxes():
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))
    fig.suptitle("Tax Comparison — California vs Texas (2024)", fontsize=14, fontweight="bold")

    # State income tax
    axes[0].bar(["California", "Texas"], [13.3, 0], color=[CA_COLOR, TX_COLOR], width=0.4, zorder=2)
    axes[0].set_title("Top Marginal State Income Tax Rate", fontsize=11)
    axes[0].set_ylabel("Rate (%)")
    axes[0].set_ylim(0, 16)
    for i, (label, val) in enumerate(zip(["California", "Texas"], [13.3, 0])):
        axes[0].text(i, val + 0.3, f"{val}%", ha="center", fontweight="bold",
                     color=[CA_COLOR, TX_COLOR][i])

    # Property tax
    axes[1].bar(["California", "Texas"], [0.71, 1.80], color=[CA_COLOR, TX_COLOR], width=0.4, zorder=2)
    axes[1].set_title("Effective Property Tax Rate", fontsize=11)
    axes[1].set_ylabel("Rate (%)")
    axes[1].set_ylim(0, 2.5)
    for i, (label, val) in enumerate(zip(["California", "Texas"], [0.71, 1.80])):
        axes[1].text(i, val + 0.04, f"{val}%", ha="center", fontweight="bold",
                     color=[CA_COLOR, TX_COLOR][i])

    plt.tight_layout()
    path = os.path.join(ASSETS, "ca_tx_taxes.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"Saved: {path}")


# ── Summary stats ─────────────────────────────────────────────────────────────
def print_summary():
    print("\n" + "=" * 55)
    print("  California vs Texas — Price Summary (2024)")
    print("=" * 55)
    rows = [
        ("Median Home Price",     "$793,000",  "$310,000",  "+156%"),
        ("Avg Monthly Rent (1BR)","$2,400",    "$1,450",    "+66%"),
        ("Cost of Living Index",  "142",       "93",        "+53%"),
        ("Median Household Inc.", "$91,000",   "$72,000",   "+26%"),
        ("State Income Tax (top)","13.3%",     "0%",        "CA higher"),
        ("Property Tax Rate",     "0.71%",     "1.80%",     "TX higher"),
        ("Monthly Expenses (est)","$7,130",    "$5,100",    "+40%"),
    ]
    print(f"{'Category':<28} {'California':>12} {'Texas':>10} {'Diff':>10}")
    print("-" * 63)
    for row in rows:
        print(f"{row[0]:<28} {row[1]:>12} {row[2]:>10} {row[3]:>10}")
    print("=" * 55)
    print("Open portfolio.html in a browser for interactive charts.\n")


if __name__ == "__main__":
    print("Generating California vs Texas price comparison charts...")
    chart_home_prices()
    chart_rent()
    chart_col_index()
    chart_expenses()
    chart_taxes()
    print_summary()
