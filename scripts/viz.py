"""
Shared visual toolkit for the 90-Day Executive Development Plan.

Produces consistent, branded, rendered PNG infographics (flow diagrams,
matrices, charts, tables, pyramids, timelines) used throughout all 12
weekly lesson files. Import this module from any per-week image-generation
script to guarantee a single consistent visual language across the whole
programme.

Usage pattern (from a week's own generate_images.py):

    import sys, pathlib
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "scripts"))
    from viz import flow_diagram, matrix_2x2, bar_chart, ...
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Wedge
from matplotlib.lines import Line2D
import numpy as np
import textwrap

# ---------------------------------------------------------------------------
# Brand palette — consistent across the whole programme
# ---------------------------------------------------------------------------
NAVY = "#0B2545"
TEAL = "#13A89E"
GOLD = "#E8A33D"
CORAL = "#E8604C"
SLATE = "#5C7080"
LIGHT_BG = "#F4F7FA"
WHITE = "#FFFFFF"
INK = "#1B2430"
GREEN = "#2E8B57"
RED = "#C0392B"
AMBER = "#D98E04"
PALETTE = [NAVY, TEAL, GOLD, CORAL, SLATE, GREEN]

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 12,
    "axes.edgecolor": SLATE,
    "figure.facecolor": WHITE,
    "savefig.facecolor": WHITE,
})


def _wrap(text, width=22):
    return "\n".join(textwrap.wrap(text, width=width)) if text else ""


def _save(fig, filename, dpi=200):
    fig.tight_layout(pad=1.2)
    fig.savefig(filename, dpi=dpi, bbox_inches="tight", facecolor=WHITE)
    plt.close(fig)
    print(f"wrote {filename}")


def _title(ax, title, y=1.03):
    if title:
        ax.set_title(title, fontsize=15, fontweight="bold", color=NAVY, pad=14, y=y)


# ---------------------------------------------------------------------------
# 1. Flow diagrams (replaces Mermaid flowchart code blocks with real images)
# ---------------------------------------------------------------------------

def flow_diagram(steps, filename, title=None, direction="LR", colors=None,
                  box_w=2.6, box_h=1.1, gap=0.9, figsize=None, fontsize=11.5,
                  subtitle=None):
    """Linear sequence of rounded boxes connected by arrows.

    steps: list of strings (or (label, note) tuples) rendered left-to-right
    or top-to-bottom.
    """
    n = len(steps)
    colors = colors or [TEAL if i < n - 1 else GOLD for i in range(n)]
    labels = [s[0] if isinstance(s, tuple) else s for s in steps]
    notes = [s[1] if isinstance(s, tuple) else None for s in steps]

    if direction == "LR":
        figsize = figsize or (max(10, n * 2.9), 3.6)
        fig, ax = plt.subplots(figsize=figsize)
        xs = [i * (box_w + gap) for i in range(n)]
        ys = [0] * n
    else:
        figsize = figsize or (6.5, max(3.2, n * 1.7))
        fig, ax = plt.subplots(figsize=figsize)
        xs = [0] * n
        ys = [-i * (box_h + gap * 0.8) for i in range(n)]

    for i, (x, y, label, note, c) in enumerate(zip(xs, ys, labels, notes, colors)):
        box = FancyBboxPatch((x - box_w / 2, y - box_h / 2), box_w, box_h,
                              boxstyle="round,pad=0.08,rounding_size=0.12",
                              linewidth=0, facecolor=c, alpha=0.95, zorder=3)
        ax.add_patch(box)
        ax.text(x, y + (0.1 if note else 0), _wrap(label, 20), ha="center", va="center",
                color=WHITE, fontsize=fontsize, fontweight="bold", zorder=4)
        if note:
            ax.text(x, y - box_h / 2 - 0.22, _wrap(note, 24), ha="center", va="top",
                    color=SLATE, fontsize=9.5, zorder=4)
        if i < n - 1:
            if direction == "LR":
                arrow = FancyArrowPatch((x + box_w / 2, y), (xs[i + 1] - box_w / 2, y),
                                        arrowstyle="-|>", mutation_scale=22,
                                        linewidth=2.2, color=SLATE, zorder=2)
            else:
                arrow = FancyArrowPatch((x, y - box_h / 2), (x, ys[i + 1] + box_h / 2),
                                        arrowstyle="-|>", mutation_scale=22,
                                        linewidth=2.2, color=SLATE, zorder=2)
            ax.add_patch(arrow)

    pad_x = box_w
    pad_y = box_h * (1.6 if any(notes) else 1.0)
    ax.set_xlim(min(xs) - pad_x, max(xs) + pad_x)
    ax.set_ylim(min(ys) - pad_y, max(ys) + pad_y)
    ax.axis("off")
    ax.set_aspect("equal")
    _title(ax, title)
    if subtitle:
        ax.text(sum(xs) / len(xs), max(ys) + pad_y * 0.75, subtitle, ha="center",
                fontsize=10, color=SLATE, style="italic")
    _save(fig, filename)


def branch_diagram(root, branches, filename, title=None, root_color=NAVY,
                    branch_colors=None, figsize=(11, 5.2)):
    """One root box branching into N child boxes below it (decision trees,
    one-to-many flows)."""
    n = len(branches)
    branch_colors = branch_colors or PALETTE[:n]
    fig, ax = plt.subplots(figsize=figsize)
    root_w, root_h = 3.4, 1.0
    ax.add_patch(FancyBboxPatch((-root_w / 2, 1.3), root_w, root_h,
                                 boxstyle="round,pad=0.08,rounding_size=0.12",
                                 facecolor=root_color, linewidth=0, zorder=3))
    ax.text(0, 1.3 + root_h / 2, _wrap(root, 26), ha="center", va="center",
            color=WHITE, fontsize=12.5, fontweight="bold", zorder=4)

    span = max(10, n * 2.9)
    xs = np.linspace(-span / 2, span / 2, n)
    bw, bh = 2.5, 1.5
    for x, label, c in zip(xs, branches, branch_colors):
        lbl = label[0] if isinstance(label, tuple) else label
        note = label[1] if isinstance(label, tuple) else None
        ax.add_patch(FancyArrowPatch((0, 1.3), (x, 0.0 + bh),
                                      arrowstyle="-|>", mutation_scale=18,
                                      linewidth=1.8, color=SLATE, zorder=2,
                                      connectionstyle="arc3,rad=0.0"))
        ax.add_patch(FancyBboxPatch((x - bw / 2, -0.2), bw, bh,
                                     boxstyle="round,pad=0.08,rounding_size=0.12",
                                     facecolor=c, linewidth=0, alpha=0.95, zorder=3))
        ax.text(x, -0.2 + bh / 2 + 0.12, _wrap(lbl, 20), ha="center", va="center",
                color=WHITE, fontsize=10.8, fontweight="bold", zorder=4)
        if note:
            ax.text(x, -0.2 - 0.15, _wrap(note, 22), ha="center", va="top",
                    fontsize=9, color=SLATE, zorder=4)

    ax.set_xlim(-span / 2 - 2, span / 2 + 2)
    ax.set_ylim(-1.6, 2.7)
    ax.axis("off")
    _title(ax, title)
    _save(fig, filename)


# ---------------------------------------------------------------------------
# 2. 2x2 Matrices (power/interest, risk, prioritization quadrants)
# ---------------------------------------------------------------------------

def matrix_2x2(filename, title, x_label, y_label, quadrants, points=None,
               figsize=(8.5, 8.0)):
    """quadrants: dict with keys 'tl','tr','bl','br' -> (title, subtitle, color)
    points: optional list of (x in [0,1], y in [0,1], label) plotted as dots."""
    fig, ax = plt.subplots(figsize=figsize)
    specs = {
        "tl": (0, 0.5, quadrants.get("tl")),
        "tr": (0.5, 0.5, quadrants.get("tr")),
        "bl": (0, 0, quadrants.get("bl")),
        "br": (0.5, 0, quadrants.get("br")),
    }
    for key, (x0, y0, spec) in specs.items():
        if not spec:
            continue
        qtitle, qsub, color = spec
        ax.add_patch(mpatches.Rectangle((x0, y0), 0.5, 0.5, facecolor=color,
                                         alpha=0.18, edgecolor=color, linewidth=2))
        ax.text(x0 + 0.25, y0 + 0.33, _wrap(qtitle, 24), ha="center", va="center",
                fontsize=12, fontweight="bold", color=color)
        if qsub:
            ax.text(x0 + 0.25, y0 + 0.17, _wrap(qsub, 30), ha="center", va="center",
                    fontsize=9.3, color=INK)

    ax.axhline(0.5, color=NAVY, linewidth=2)
    ax.axvline(0.5, color=NAVY, linewidth=2)

    if points:
        for px, py, plabel in points:
            ax.plot(px, py, "o", color=CORAL, markersize=11, zorder=5,
                    markeredgecolor=WHITE, markeredgewidth=1.4)
            ax.annotate(plabel, (px, py), textcoords="offset points", xytext=(9, 6),
                        fontsize=9.3, fontweight="bold", color=NAVY, zorder=6)

    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel(x_label, fontsize=12, fontweight="bold", color=NAVY, labelpad=10)
    ax.set_ylabel(y_label, fontsize=12, fontweight="bold", color=NAVY, labelpad=10)
    for spine in ax.spines.values():
        spine.set_color(SLATE)
    _title(ax, title)
    _save(fig, filename)


# ---------------------------------------------------------------------------
# 3. Financial / data charts
# ---------------------------------------------------------------------------

def waterfall_chart(filename, title, labels, values, currency="\u20ac",
                     figsize=(11, 6)):
    """values: list of signed deltas; a running total column chart (classic
    income-statement waterfall: Revenue -> -COGS -> =Gross Profit -> ...)."""
    fig, ax = plt.subplots(figsize=figsize)
    running = 0
    tops, bottoms, colors = [], [], []
    cumulative = [0]
    for i, v in enumerate(values):
        is_total = labels[i].startswith("=")
        if is_total:
            bottoms.append(0)
            tops.append(v)
            running = v
            colors.append(NAVY)
        else:
            bottoms.append(running if v >= 0 else running + v)
            tops.append(abs(v))
            colors.append(GREEN if v >= 0 else RED)
            running += v
        cumulative.append(running)

    xs = np.arange(len(values))
    ax.bar(xs, tops, bottom=bottoms, color=colors, width=0.62, zorder=3,
           edgecolor=WHITE, linewidth=1.2)

    for i, v in enumerate(values):
        label_y = bottoms[i] + tops[i] + max(values, key=abs) * 0.03
        sign = "" if labels[i].startswith("=") else ("+" if v >= 0 else "\u2212")
        ax.text(xs[i], label_y, f"{sign}{currency}{abs(v):,.0f}", ha="center",
                fontsize=10, fontweight="bold", color=INK, zorder=4)

    clean_labels = [l.replace("=", "") for l in labels]
    ax.set_xticks(xs)
    ax.set_xticklabels([_wrap(l, 14) for l in clean_labels], fontsize=10)
    ax.yaxis.grid(True, color=LIGHT_BG, linewidth=1.4, zorder=0)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_ylabel(f"{currency}", fontsize=11, color=SLATE)
    _title(ax, title)
    _save(fig, filename)


def bar_chart(filename, title, categories, series, ylabel="", currency="",
              figsize=(10, 5.6), horizontal=False, value_fmt="{:.0f}"):
    """series: dict of {series_name: [values]} for grouped bars, or a single
    {"": [values]} for a simple bar chart."""
    fig, ax = plt.subplots(figsize=figsize)
    n_groups = len(categories)
    series_names = list(series.keys())
    n_series = len(series_names)
    width = 0.8 / n_series
    x = np.arange(n_groups)

    for i, name in enumerate(series_names):
        vals = series[name]
        offset = (i - (n_series - 1) / 2) * width
        color = PALETTE[i % len(PALETTE)]
        if horizontal:
            bars = ax.barh(x + offset, vals, height=width, label=name if name else None,
                            color=color, zorder=3)
        else:
            bars = ax.bar(x + offset, vals, width=width, label=name if name else None,
                           color=color, zorder=3)
        for b, v in zip(bars, vals):
            txt = f"{currency}{value_fmt.format(v)}"
            if horizontal:
                ax.text(b.get_width() + max(max(s) for s in series.values()) * 0.015,
                        b.get_y() + b.get_height() / 2, txt, va="center", fontsize=9.3,
                        color=INK, fontweight="bold")
            else:
                ax.text(b.get_x() + b.get_width() / 2, b.get_height(), txt, ha="center",
                        va="bottom", fontsize=9.3, color=INK, fontweight="bold")

    if horizontal:
        ax.set_yticks(x)
        ax.set_yticklabels(categories, fontsize=10.5)
        ax.set_xlabel(ylabel, fontsize=11, color=SLATE)
        ax.xaxis.grid(True, color=LIGHT_BG, linewidth=1.4, zorder=0)
    else:
        ax.set_xticks(x)
        ax.set_xticklabels([_wrap(c, 14) for c in categories], fontsize=10.2)
        ax.set_ylabel(ylabel, fontsize=11, color=SLATE)
        ax.yaxis.grid(True, color=LIGHT_BG, linewidth=1.4, zorder=0)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    if n_series > 1 and series_names[0] != "":
        ax.legend(frameon=False, fontsize=10, loc="best")
    _title(ax, title)
    _save(fig, filename)


def line_chart(filename, title, x_values, series, ylabel="", xlabel="",
               figsize=(10, 5.4), annotate_last=True, currency=""):
    fig, ax = plt.subplots(figsize=figsize)
    for i, (name, vals) in enumerate(series.items()):
        color = PALETTE[i % len(PALETTE)]
        ax.plot(x_values, vals, marker="o", linewidth=2.6, markersize=6,
                color=color, label=name, zorder=3)
        if annotate_last:
            ax.annotate(f"{currency}{vals[-1]:,.0f}", (x_values[-1], vals[-1]),
                        textcoords="offset points", xytext=(8, 4), fontsize=9.5,
                        fontweight="bold", color=color)
    ax.set_xlabel(xlabel, fontsize=11, color=SLATE)
    ax.set_ylabel(ylabel, fontsize=11, color=SLATE)
    ax.yaxis.grid(True, color=LIGHT_BG, linewidth=1.4, zorder=0)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    if len(series) > 1:
        ax.legend(frameon=False, fontsize=10)
    _title(ax, title)
    _save(fig, filename)


def donut_chart(filename, title, labels, values, colors=None, center_text=None,
                 figsize=(7, 7)):
    colors = colors or PALETTE[:len(values)]
    fig, ax = plt.subplots(figsize=figsize)
    wedges, _ = ax.pie(values, colors=colors, startangle=90, counterclock=False,
                        wedgeprops=dict(width=0.38, edgecolor=WHITE, linewidth=3))
    total = sum(values)
    for w, v, l in zip(wedges, values, labels):
        ang = (w.theta2 + w.theta1) / 2
        x = np.cos(np.radians(ang)) * 0.82
        y = np.sin(np.radians(ang)) * 0.82
        ax.text(x, y, f"{l}\n{v/total*100:.0f}%", ha="center", va="center",
                fontsize=10, fontweight="bold", color=WHITE)
    if center_text:
        ax.text(0, 0, center_text, ha="center", va="center", fontsize=15,
                fontweight="bold", color=NAVY)
    ax.set_aspect("equal")
    _title(ax, title)
    _save(fig, filename)


def ratio_bar(filename, title, label_a, value_a, label_b, value_b, unit="",
              figsize=(9, 3.2), benchmark_note=None):
    """Visualizes a ratio like LTV:CAC as two proportional bars."""
    fig, ax = plt.subplots(figsize=figsize)
    maxval = max(value_a, value_b)
    ax.barh([1], [value_a], color=TEAL, height=0.5, zorder=3)
    ax.barh([0], [value_b], color=CORAL, height=0.5, zorder=3)
    ax.text(value_a + maxval * 0.02, 1, f"{label_a}: {unit}{value_a:,.0f}",
            va="center", fontsize=11.5, fontweight="bold", color=NAVY)
    ax.text(value_b + maxval * 0.02, 0, f"{label_b}: {unit}{value_b:,.0f}",
            va="center", fontsize=11.5, fontweight="bold", color=NAVY)
    ratio = value_a / value_b if value_b else 0
    ax.text(maxval * 0.5, 1.9, f"Ratio = {ratio:.1f} : 1", ha="center",
            fontsize=14, fontweight="bold", color=GOLD)
    if benchmark_note:
        ax.text(maxval * 0.5, -0.9, benchmark_note, ha="center", fontsize=9.5,
                color=SLATE, style="italic")
    ax.set_xlim(0, maxval * 1.35)
    ax.set_ylim(-1.3, 2.4)
    ax.axis("off")
    _title(ax, title, y=1.05)
    _save(fig, filename)


# ---------------------------------------------------------------------------
# 4. Tables rendered as styled images (for dense comparison tables)
# ---------------------------------------------------------------------------

def table_image(filename, title, headers, rows, col_widths=None,
                 highlight_rows=None, figsize=None, header_color=NAVY,
                 font_size=10.5):
    n_cols = len(headers)
    n_rows = len(rows)
    col_widths = col_widths or [1 / n_cols] * n_cols
    figsize = figsize or (sum(col_widths) * 9, 0.62 * (n_rows + 1) + 0.6)
    fig, ax = plt.subplots(figsize=figsize)
    ax.axis("off")
    tbl = ax.table(cellText=rows, colLabels=headers, cellLoc="left",
                    colWidths=col_widths, loc="center")
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(font_size)
    tbl.scale(1, 1.9)

    highlight_rows = highlight_rows or []
    for (r, c), cell in tbl.get_celld().items():
        cell.set_edgecolor(LIGHT_BG)
        cell.set_linewidth(1.2)
        cell.PAD = 0.03
        if r == 0:
            cell.set_facecolor(header_color)
            cell.set_text_props(color=WHITE, fontweight="bold")
        else:
            if (r - 1) in highlight_rows:
                cell.set_facecolor("#FBF1DD")
            else:
                cell.set_facecolor(WHITE if r % 2 else LIGHT_BG)
    _title(ax, title, y=1.0)
    _save(fig, filename)


# ---------------------------------------------------------------------------
# 5. Pyramids (Pyramid Principle, hierarchy diagrams)
# ---------------------------------------------------------------------------

def pyramid_diagram(filename, title, levels, figsize=(9, 7)):
    """levels: list from top to bottom of (label, color) or label strings."""
    n = len(levels)
    fig, ax = plt.subplots(figsize=figsize)
    max_w = 8
    for i, lvl in enumerate(levels):
        label = lvl[0] if isinstance(lvl, tuple) else lvl
        color = lvl[1] if isinstance(lvl, tuple) else PALETTE[i % len(PALETTE)]
        top_w = max_w * (i / n)
        bot_w = max_w * ((i + 1) / n)
        y0 = n - i - 1
        verts = [(-top_w / 2, y0 + 1), (top_w / 2, y0 + 1),
                  (bot_w / 2, y0), (-bot_w / 2, y0)]
        ax.add_patch(mpatches.Polygon(verts, closed=True, facecolor=color,
                                       edgecolor=WHITE, linewidth=2, zorder=3))
        ax.text(0, y0 + 0.5, _wrap(label, 34), ha="center", va="center",
                color=WHITE, fontsize=11.5, fontweight="bold", zorder=4)
    ax.set_xlim(-max_w / 2 - 0.5, max_w / 2 + 0.5)
    ax.set_ylim(-0.3, n + 0.3)
    ax.axis("off")
    _title(ax, title)
    _save(fig, filename)


# ---------------------------------------------------------------------------
# 6. Timelines / Gantt-style roadmaps
# ---------------------------------------------------------------------------

def timeline_chart(filename, title, phases, figsize=(11, 4.6)):
    """phases: list of (label, start_week, duration_weeks, color?)"""
    fig, ax = plt.subplots(figsize=figsize)
    for i, ph in enumerate(phases):
        label, start, dur = ph[0], ph[1], ph[2]
        color = ph[3] if len(ph) > 3 else PALETTE[i % len(PALETTE)]
        ax.barh(i, dur, left=start, height=0.55, color=color, zorder=3,
                edgecolor=WHITE, linewidth=1.2)
        ax.text(start + dur / 2, i, _wrap(label, 28), ha="center", va="center",
                color=WHITE, fontsize=10, fontweight="bold", zorder=4)
    ax.set_yticks(range(len(phases)))
    ax.set_yticklabels([])
    ax.invert_yaxis()
    ax.set_xlabel("Week", fontsize=11, color=SLATE)
    max_week = max(p[1] + p[2] for p in phases)
    ax.set_xticks(range(0, max_week + 1, max(1, max_week // 12)))
    ax.xaxis.grid(True, color=LIGHT_BG, linewidth=1.4, zorder=0)
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    _title(ax, title)
    _save(fig, filename)


# ---------------------------------------------------------------------------
# 7. Org chart / hierarchy tree
# ---------------------------------------------------------------------------

def org_chart(filename, title, root, levels, figsize=(12, 6.5)):
    """levels: list of lists, each inner list = nodes at that depth:
    [("CTO", "root_label")], [("Eng Lead A", parent_idx0), ("Eng Lead B", parent_idx0), ...]
    Simpler variant: root is a string; levels[0] is list of (label, color);
    levels[1] is list of (label, parent_index_in_levels0, color); etc.
    For simplicity here we support a 3-tier: root -> managers -> ICs grouped evenly.
    """
    fig, ax = plt.subplots(figsize=figsize)
    box_h = 0.7
    ax.add_patch(FancyBboxPatch((-1.6, 5), 3.2, box_h, boxstyle="round,pad=0.06,rounding_size=0.1",
                                 facecolor=NAVY, linewidth=0, zorder=3))
    ax.text(0, 5 + box_h / 2, root, ha="center", va="center", color=WHITE,
            fontsize=12, fontweight="bold", zorder=4)

    n_mid = len(levels[0])
    mid_span = max(10, n_mid * 3.4)
    mid_xs = np.linspace(-mid_span / 2, mid_span / 2, n_mid)
    for mx, (mlabel, children) in zip(mid_xs, levels[0]):
        ax.add_patch(FancyArrowPatch((0, 5), (mx, 3.6 + box_h), arrowstyle="-",
                                      linewidth=1.6, color=SLATE, zorder=2))
        ax.add_patch(FancyBboxPatch((mx - 1.5, 3.6), 3.0, box_h,
                                     boxstyle="round,pad=0.06,rounding_size=0.1",
                                     facecolor=TEAL, linewidth=0, zorder=3))
        ax.text(mx, 3.6 + box_h / 2, _wrap(mlabel, 22), ha="center", va="center",
                color=WHITE, fontsize=10.5, fontweight="bold", zorder=4)

        n_c = len(children)
        if n_c:
            c_span = max(2.6, n_c * 1.55)
            c_xs = np.linspace(mx - c_span / 2, mx + c_span / 2, n_c)
            for cx, clabel in zip(c_xs, children):
                ax.add_patch(FancyArrowPatch((mx, 3.6), (cx, 2.2 + box_h), arrowstyle="-",
                                              linewidth=1.2, color=SLATE, zorder=2))
                ax.add_patch(FancyBboxPatch((cx - 0.75, 2.2), 1.5, box_h,
                                             boxstyle="round,pad=0.05,rounding_size=0.08",
                                             facecolor=GOLD, linewidth=0, zorder=3))
                ax.text(cx, 2.2 + box_h / 2, _wrap(clabel, 14), ha="center", va="center",
                        color=WHITE, fontsize=8.8, fontweight="bold", zorder=4)

    ax.set_xlim(-mid_span / 2 - 2, mid_span / 2 + 2)
    ax.set_ylim(1.8, 6.1)
    ax.axis("off")
    _title(ax, title)
    _save(fig, filename)


if __name__ == "__main__":
    print("viz.py loaded OK — import functions from your week's generate_images.py")
