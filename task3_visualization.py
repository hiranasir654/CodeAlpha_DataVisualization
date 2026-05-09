"""
============================================================
  CodeAlpha Internship — Task 3: Data Visualization
  Author  : Hira Nasir
  Dataset : Global Tech Salaries 2020-2024 (synthetic)
  Tools   : Python, Pandas, Matplotlib, Seaborn, NumPy
============================================================
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import matplotlib.patches as mpatches
import matplotlib.patheffects as pe
import seaborn as sns
import warnings

warnings.filterwarnings("ignore")

# ── Styling ──────────────────────────────────────────────
BG       = "#050510"
PANEL    = "#0e0e1f"
PANEL2   = "#12122a"
ACCENT   = ["#6c63ff","#ff6584","#43e97b","#f9c74f","#4cc9f0","#ff9f1c","#e63946","#a8dadc"]
GRID_C   = "#1e1e3a"
TEXT_C   = "#dcdcf5"

plt.rcParams.update({
    "figure.facecolor": BG,
    "axes.facecolor":   PANEL,
    "axes.edgecolor":   GRID_C,
    "axes.labelcolor":  TEXT_C,
    "xtick.color":      TEXT_C,
    "ytick.color":      TEXT_C,
    "text.color":       TEXT_C,
    "grid.color":       GRID_C,
    "grid.linewidth":   0.5,
    "font.family":      "DejaVu Sans",
    "legend.facecolor": PANEL2,
    "legend.edgecolor": GRID_C,
})

np.random.seed(2024)

# ─────────────────────────────────────────────────────────
# 1. GENERATE RICH SYNTHETIC DATASET
# ─────────────────────────────────────────────────────────
print("=" * 60)
print("  CodeAlpha Internship — Task 3: Data Visualization")
print("=" * 60)

roles = ["Data Scientist","ML Engineer","Data Analyst",
         "Data Engineer","BI Developer","AI Researcher"]
levels = ["Junior","Mid","Senior","Lead","Director"]
locations = ["USA","UK","Canada","Germany","India","Australia","Netherlands"]
years = list(range(2020, 2025))

base_sal = {
    "Data Scientist": 105000, "ML Engineer": 115000,
    "Data Analyst": 75000,    "Data Engineer": 110000,
    "BI Developer": 80000,    "AI Researcher": 130000,
}
level_mult = {"Junior":0.65,"Mid":0.9,"Senior":1.2,"Lead":1.45,"Director":1.8}
loc_mult = {"USA":1.0,"UK":0.82,"Canada":0.88,"Germany":0.79,
            "India":0.25,"Australia":0.85,"Netherlands":0.83}
year_growth = {2020:1.0, 2021:1.04, 2022:1.12, 2023:1.17, 2024:1.21}

records = []
for _ in range(1500):
    r = np.random.choice(roles)
    l = np.random.choice(levels, p=[0.15,0.30,0.30,0.15,0.10])
    loc = np.random.choice(locations, p=[0.40,0.12,0.10,0.10,0.15,0.07,0.06])
    y = np.random.choice(years)
    exp = {"Junior":1,"Mid":3,"Senior":6,"Lead":9,"Director":14}[l] + np.random.randint(-1,3)
    sal = (base_sal[r] * level_mult[l] * loc_mult[loc] * year_growth[y]
           * np.random.normal(1, 0.10))
    records.append({"role":r,"level":l,"location":loc,"year":y,
                    "experience":max(0,exp),"salary":round(sal,0)})

df = pd.DataFrame(records)
print(f"\n📦 Dataset: {df.shape[0]} salary records across {len(roles)} roles & {len(locations)} countries")
print(f"   Salary range: ${df['salary'].min():,.0f} — ${df['salary'].max():,.0f}")

# ─────────────────────────────────────────────────────────
# 2. VISUALIZATION DASHBOARD — PAGE 1
# ─────────────────────────────────────────────────────────
fig = plt.figure(figsize=(22, 16), facecolor=BG)

# Title bar
fig.text(0.5, 0.97, "🌍  Global Tech Salary Intelligence Dashboard  2020–2024",
         ha="center", va="top", fontsize=22, fontweight="bold", color="white",
         path_effects=[pe.withStroke(linewidth=3, foreground=PANEL)])
fig.text(0.5, 0.945, "CodeAlpha Internship  •  Task 3: Data Visualization  •  1,500 records across 7 countries & 6 roles",
         ha="center", va="top", fontsize=11, color="#8888aa")

gs = gridspec.GridSpec(2, 3, figure=fig,
                       hspace=0.52, wspace=0.38,
                       left=0.06, right=0.97, top=0.91, bottom=0.08)

# 2a — Avg Salary by Role (horizontal bar)
ax1 = fig.add_subplot(gs[0, 0])
role_sal = df.groupby("role")["salary"].mean().sort_values()
colors_bar = [ACCENT[i % len(ACCENT)] for i in range(len(role_sal))]
bars = ax1.barh(role_sal.index, role_sal.values/1000,
                color=colors_bar, edgecolor="none", height=0.6)
for b, v in zip(bars, role_sal.values):
    ax1.text(v/1000 + 1, b.get_y() + b.get_height()/2,
             f"${v/1000:.0f}K", va="center", fontsize=8.5, fontweight="bold")
ax1.set_title("Average Salary by Job Role", fontweight="bold", pad=10)
ax1.set_xlabel("Average Salary (USD thousands)")
ax1.set_xlim(0, role_sal.max()/1000 * 1.22)

# 2b — Salary by Experience (scatter)
ax2 = fig.add_subplot(gs[0, 1])
for i, role in enumerate(roles):
    sub = df[df["role"]==role]
    ax2.scatter(sub["experience"], sub["salary"]/1000,
                alpha=0.45, s=18, color=ACCENT[i], label=role, edgecolors="none")
# Trend line
z = np.polyfit(df["experience"], df["salary"]/1000, 1)
p = np.poly1d(z)
xline = np.linspace(0, df["experience"].max(), 100)
ax2.plot(xline, p(xline), "--", color="white", linewidth=1.5, alpha=0.8, label="Trend")
ax2.set_title("Salary vs Years of Experience", fontweight="bold", pad=10)
ax2.set_xlabel("Years of Experience")
ax2.set_ylabel("Salary (USD thousands)")
ax2.legend(fontsize=6.5, ncol=2, loc="upper left", framealpha=0.5)

# 2c — Salary trend over years
ax3 = fig.add_subplot(gs[0, 2])
year_role = df.groupby(["year","role"])["salary"].mean().reset_index()
for i, role in enumerate(roles):
    sub = year_role[year_role["role"]==role]
    ax3.plot(sub["year"], sub["salary"]/1000, "o-",
             color=ACCENT[i], linewidth=2, markersize=5, label=role)
ax3.set_title("Salary Growth by Role (2020–2024)", fontweight="bold", pad=10)
ax3.set_xlabel("Year")
ax3.set_ylabel("Avg Salary (USD thousands)")
ax3.legend(fontsize=7, loc="upper left", framealpha=0.5)
ax3.set_xticks(years)

# 2d — Box plot by level
ax4 = fig.add_subplot(gs[1, 0])
level_order = ["Junior","Mid","Senior","Lead","Director"]
data_by_level = [df[df["level"]==l]["salary"].values/1000 for l in level_order]
bp = ax4.boxplot(data_by_level, labels=level_order, patch_artist=True,
                 medianprops=dict(color="white", linewidth=2),
                 whiskerprops=dict(color="#8888aa"),
                 capprops=dict(color="#8888aa"),
                 flierprops=dict(marker="o", markerfacecolor="#ff6584",
                                 markersize=3, alpha=0.5))
for patch, color in zip(bp["boxes"], ACCENT):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)
ax4.set_title("Salary Distribution by Career Level", fontweight="bold", pad=10)
ax4.set_ylabel("Salary (USD thousands)")
ax4.set_xlabel("Career Level")

# 2e — Heatmap: Role × Location
ax5 = fig.add_subplot(gs[1, 1])
hmap = df.pivot_table(values="salary", index="role", columns="location", aggfunc="mean") / 1000
sns.heatmap(hmap, ax=ax5, cmap="YlOrRd", annot=True, fmt=".0f",
            linewidths=0.4, linecolor=BG,
            cbar_kws={"label":"Avg Salary (K USD)", "shrink":0.85})
ax5.set_title("Avg Salary by Role & Country ($K)", fontweight="bold", pad=10)
ax5.set_xlabel("")
ax5.tick_params(axis="x", rotation=35, labelsize=8)
ax5.tick_params(axis="y", rotation=0, labelsize=8)

# 2f — Donut: Location distribution
ax6 = fig.add_subplot(gs[1, 2])
loc_counts = df["location"].value_counts()
wedges, texts, autotexts = ax6.pie(
    loc_counts.values, labels=loc_counts.index,
    colors=ACCENT[:len(loc_counts)],
    autopct="%1.1f%%", startangle=140,
    wedgeprops=dict(width=0.5, edgecolor=BG, linewidth=2),
    pctdistance=0.75, textprops={"fontsize":8.5})
for at in autotexts:
    at.set_color("white")
    at.set_fontweight("bold")
ax6.set_title("Dataset Distribution by Country", fontweight="bold", pad=10)

plt.savefig("/mnt/user-data/outputs/task3_visualization_dashboard.png",
            dpi=150, bbox_inches="tight", facecolor=BG)
plt.close()
print("\n✅ Saved: task3_visualization_dashboard.png")

# ─────────────────────────────────────────────────────────
# 3. ADVANCED CHART — Violin + Stats
# ─────────────────────────────────────────────────────────
fig2, axes = plt.subplots(1, 2, figsize=(18, 8), facecolor=BG)
fig2.suptitle("Tech Salary Deep Dive — Violin & Country Comparison",
              fontsize=16, fontweight="bold", color="white", y=1.01)

# Violin by role
ax = axes[0]
parts = ax.violinplot(
    [df[df["role"]==r]["salary"].values/1000 for r in roles],
    positions=range(len(roles)), showmedians=True,
    showextrema=True)
for pc, c in zip(parts["bodies"], ACCENT):
    pc.set_facecolor(c)
    pc.set_alpha(0.7)
parts["cmedians"].set_color("white")
parts["cmedians"].set_linewidth(2)
parts["cmaxes"].set_color("#8888aa")
parts["cmins"].set_color("#8888aa")
parts["cbars"].set_color("#8888aa")
ax.set_xticks(range(len(roles)))
ax.set_xticklabels([r.replace(" ","\n") for r in roles], fontsize=8.5)
ax.set_title("Salary Distribution Violin by Role", fontweight="bold")
ax.set_ylabel("Salary (USD thousands)")

# Country bar with error bars
ax2 = axes[1]
loc_stats = df.groupby("location")["salary"].agg(["mean","std"]).reset_index()
loc_stats = loc_stats.sort_values("mean", ascending=True)
bars = ax2.barh(loc_stats["location"], loc_stats["mean"]/1000,
                xerr=loc_stats["std"]/1000,
                color=ACCENT[:len(loc_stats)], edgecolor="none",
                error_kw=dict(ecolor="white", linewidth=1.5, capsize=4))
for b, (_, row) in zip(bars, loc_stats.iterrows()):
    ax2.text(row["mean"]/1000 + row["std"]/1000 + 1,
             b.get_y() + b.get_height()/2,
             f"${row['mean']/1000:.0f}K", va="center", fontsize=9, fontweight="bold")
ax2.set_title("Average Salary by Country (±1 std dev)", fontweight="bold")
ax2.set_xlabel("Avg Salary (USD thousands)")
ax2.set_xlim(0, (loc_stats["mean"]+loc_stats["std"]).max()/1000 * 1.28)

plt.tight_layout()
plt.savefig("/mnt/user-data/outputs/task3_visualization_advanced.png",
            dpi=150, bbox_inches="tight", facecolor=BG)
plt.close()
print("✅ Saved: task3_visualization_advanced.png")

# ─────────────────────────────────────────────────────────
# 4. SUMMARY STATS
# ─────────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("  VISUALIZATION INSIGHTS")
print("=" * 60)
print(f"\n  Top paying role    : {df.groupby('role')['salary'].mean().idxmax()}")
print(f"  Top paying country : {df.groupby('location')['salary'].mean().idxmax()}")
print(f"  Avg salary growth  : {((year_growth[2024]/year_growth[2020])-1)*100:.1f}% from 2020→2024")
print(f"  Director vs Junior : {df[df['level']=='Director']['salary'].mean() / df[df['level']=='Junior']['salary'].mean():.1f}x difference")
print("\n✅ Task 3 (Data Visualization) complete!\n")
