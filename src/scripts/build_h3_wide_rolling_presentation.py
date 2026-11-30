"""Generate a minimalist, chart-first 17-slide 16:9 PDF presentation for H=3 Wide Rolling.

Follows the exact 17-slide structure, section flow, color palette, typography, and visual
form of H3_PROPENSITY_PRESENTATION_REVISED.pdf, populated with the latest results from
H3_WIDE_ROLLING_REPORT.md (parallel Locked Test run 45b6100b68dd2614e370, locked config
328fd0e3603d311356a6, plus historical technical audits from 9200c98 clearly labeled).
"""
from __future__ import annotations

import base64
import csv
from html import escape
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = REPO_ROOT / "outputs" / "h3_wide_rolling" / "figures_deck"
SHAP_CHART = REPO_ROOT / "outputs" / "h3_propensity" / "figures" / "pres_03_m4_shap_beeswarm.png"
RESULT_DIR = REPO_ROOT / "outputs" / "h3_wide_rolling" / "parallel_test"
OUT_HTML = REPO_ROOT / "outputs" / "h3_wide_rolling" / "H3_WIDE_ROLLING_PRESENTATION.html"
OUT_PDF = REPO_ROOT / "presentations" / "H3_WIDE_ROLLING_PRESENTATION.pdf"

EDGE_CANDIDATES = [
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
]

NAVY = "#0E192D"
TEAL = "#0D9488"
TEAL_LIGHT = "#14B8A6"
ORANGE = "#EA580C"
SLATE = "#64748B"
SLATE_LIGHT = "#94A3B8"
BORDER = "#CBD5E1"
BG_SOFT = "#F8FAFC"


def _setup_mpl() -> None:
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "text.color": NAVY,
        "axes.labelcolor": NAVY,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": BORDER,
        "axes.grid": True,
        "grid.alpha": 0.25,
        "grid.color": BORDER,
        "figure.facecolor": "#FFFFFF",
        "axes.facecolor": "#FFFFFF",
    })


def _b64(path: Path) -> str:
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def _fmt(val: float, digits: int = 5, signed: bool = False) -> str:
    s = f"{val:+.{digits}f}" if signed else f"{val:.{digits}f}"
    return s.replace(".", ",").replace("-", "−")


def _load_test_rows() -> dict[str, dict[str, dict[str, str]]]:
    data: dict[str, dict[str, dict[str, str]]] = {}
    for m in ("2022-10", "2022-11"):
        with (RESULT_DIR / m / "test_by_seed.csv").open(encoding="utf-8", newline="") as f:
            data[m] = {r["model"]: r for r in csv.DictReader(f)}
    return data


def _load_bootstrap_rows() -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for m in ("2022-10", "2022-11"):
        with (RESULT_DIR / m / "paired_bootstrap.csv").open(encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                rows.append(r)
    return rows


def _render_charts(
    test_rows: dict[str, dict[str, dict[str, str]]],
    boot_rows: list[dict[str, str]],
) -> dict[str, Path]:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    _setup_mpl()
    out: dict[str, Path] = {}

    # 1. Slide 12: Validation Comparison (Left: Val 05-07 400 trees; Right: Val 07 7-group delta PR-AUC)
    fig, axes = plt.subplots(1, 2, figsize=(11.8, 4.15))

    # Left panel: Val 05-07 (400 trees, seed 42)
    m_lbls = ["Rule\n(190v)", "XGBoost\n(190v)", "Thô Rộng\n(190v)", "Chốt K=100\n(100v)", "Mô hình chốt\nFull (277v)"]
    m_prs = [0.06846, 0.07313, 0.07770, 0.07834, 0.07935]
    m_lifts = [4.533, 3.962, 4.676, 4.622, 4.816]
    m_cols = [SLATE_LIGHT, SLATE, NAVY, TEAL_LIGHT, TEAL]
    x = np.arange(len(m_lbls))
    bars = axes[0].bar(x, m_prs, color=m_cols, width=0.56, zorder=3)
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(m_lbls, fontsize=8.8, color="#1E293B")
    axes[0].set_ylim(0.062, 0.0835)
    axes[0].set_ylabel("Val 05–07 PR-AUC", fontsize=9.5, fontweight="bold")
    axes[0].set_title("Xác nhận Val 05–07/2022 (400 cây, Seed 42)", fontsize=10.8, fontweight="bold", pad=10)
    axes[0].grid(axis="x", visible=False)
    for bar, pr, lf in zip(bars, m_prs, m_lifts):
        axes[0].text(
            bar.get_x() + bar.get_width() / 2, pr + 0.0005,
            f"{_fmt(pr, 5)}\n({lf:.2f}×)".replace(".", ","),
            ha="center", va="bottom", fontsize=8.2, fontweight="bold", color=NAVY,
        )

    # Right panel: Val 07 screening (200 trees, delta PR-AUC vs 0.07968)
    g_lbls = [
        "Tương tác (220v)",
        "TRX nâng cao (291v)",
        "DIALOG PCA (236v)",
        "GEO nâng cao (233v)",
        "DIALOG recency (217v)",
        "DIALOG emb (310v)",
        "Purchase (224v)",
    ]
    g_prs = [0.08051, 0.07988, 0.07946, 0.07929, 0.07888, 0.07883, 0.07822]
    g_deltas = [v - 0.07968 for v in g_prs]
    g_cols = [TEAL, TEAL, SLATE_LIGHT, SLATE_LIGHT, SLATE_LIGHT, SLATE_LIGHT, ORANGE]
    y = np.arange(len(g_lbls))
    axes[1].barh(y, g_deltas, color=g_cols, height=0.56, zorder=3)
    axes[1].axvline(0, color=NAVY, linewidth=1.1, zorder=4)
    axes[1].set_yticks(y)
    axes[1].set_yticklabels(g_lbls, fontsize=8.8, color="#1E293B")
    axes[1].invert_yaxis()
    axes[1].set_xlim(-0.0020, 0.00145)
    axes[1].set_xlabel("Δ PR-AUC so với Đối chứng Thô Rộng (0,07968)", fontsize=9.2, fontweight="bold")
    axes[1].set_title("Sàng lọc 7 Nhóm Biến trên Val 07 (200 cây)", fontsize=10.8, fontweight="bold", pad=10)
    axes[1].grid(axis="y", visible=False)
    for yi, dv in zip(y, g_deltas):
        off = 0.00005 if dv >= 0 else -0.00005
        axes[1].text(
            dv + off, yi, _fmt(dv, 5, signed=True),
            va="center", ha="left" if dv >= 0 else "right",
            fontsize=8.3, fontweight="bold",
            color=TEAL if dv > 0 else (ORANGE if dv < -0.001 else SLATE),
        )

    fig.tight_layout(pad=1.6)
    p = FIG_DIR / "deck_val_comparison.png"
    fig.savefig(p, dpi=180, bbox_inches="tight")
    plt.close(fig)
    out["val_comp"] = p

    # 2. Slide 13: Parallel Locked Test (PR-AUC & Lift@1% horizontal grouped bars — matching Revised Slide 13!)
    fig, axes = plt.subplots(1, 2, figsize=(11.6, 3.25))
    months = ["2022-10", "2022-11"]
    m_names = ["10/2022", "11/2022"]
    series_spec = [
        ("Mô hình chốt", "Mô hình chốt", TEAL),
        ("CatBoost thô rộng", "Thô rộng", NAVY),
        ("Mô hình chốt (bỏ DIALOG)", "Chốt (bỏ DIALOG)", ORANGE),
        ("CatBoost thô rộng (bỏ DIALOG)", "Thô rộng (bỏ DIALOG)", SLATE_LIGHT),
    ]
    for ax, metric, title, end, digits in [
        (axes[0], "PR_AUC", "PR-AUC trên hai kỳ Locked Test", 0.104, 5),
        (axes[1], "lift_1", "Lift@1% (K = 1.003 khách hàng)", 10.3, 2),
    ]:
        for i, m in enumerate(months):
            base_y = (1 - i) * 2.5
            for j, (key, _, col) in enumerate(series_spec):
                val = float(test_rows[m][key][metric])
                yi = base_y + (3 - j) * 0.48
                ax.barh(yi, val, height=0.38, color=col, zorder=3)
                txt = _fmt(val, digits) + ("×" if metric == "lift_1" else "")
                ax.text(val + end * 0.012, yi, txt, va="center", fontsize=8.3, fontweight="bold", color=col if col != SLATE_LIGHT else SLATE)
        ax.set_xlim(0, end)
        ax.set_ylim(-0.35, 4.35)
        ax.set_yticks([3.22, 0.72])
        ax.set_yticklabels(m_names, fontsize=9.8, fontweight="bold", color=NAVY)
        ax.set_title(title, fontsize=10.8, fontweight="bold", pad=10)
        ax.grid(axis="y", visible=False)
        ax.tick_params(axis="y", length=0)
    # Legend on top
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for _, _, c in series_spec]
    labels = [lbl for _, lbl, _ in series_spec]
    fig.legend(handles, labels, loc="upper center", ncol=4, frameon=False, fontsize=8.8, bbox_to_anchor=(0.5, 1.06))
    fig.tight_layout(rect=[0, 0, 1, 0.94], pad=1.3)
    p = FIG_DIR / "deck_locked_test.png"
    fig.savefig(p, dpi=180, bbox_inches="tight")
    plt.close(fig)
    out["locked_test"] = p

    # 3. Slide 14: Paired Bootstrap Forest Plot (PR-AUC & ROC-AUC 95% CI)
    fig, axes = plt.subplots(1, 2, figsize=(11.6, 3.7))
    pr_rows = [r for r in boot_rows if r["metric"] == "PR_AUC"]
    roc_rows = [r for r in boot_rows if r["metric"] == "ROC_AUC"]

    short_map = {
        ("CatBoost thô rộng", "Mô hình chốt"): "Thô rộng → Chốt",
        ("CatBoost thô rộng", "CatBoost thô rộng (bỏ DIALOG)"): "Thô rộng → Bỏ DIALOG",
        ("Mô hình chốt", "Mô hình chốt (bỏ DIALOG)"): "Chốt → Bỏ DIALOG",
    }

    for ax, rows_m, title, xlim, xticks in [
        (axes[0], pr_rows, "Δ PR-AUC & Khoảng tin cậy 95% (1.000 mẫu)", (-0.0115, 0.0075), [-0.010, -0.005, 0.0, 0.005]),
        (axes[1], roc_rows, "Δ ROC-AUC & Khoảng tin cậy 95% (1.000 mẫu)", (-0.0145, 0.0062), [-0.012, -0.006, 0.0, 0.004]),
    ]:
        y_pos = np.arange(len(rows_m))
        ax.axvline(0, color=NAVY, linestyle="--", linewidth=1.2, zorder=2)
        y_labels = []
        for idx, r in enumerate(rows_m):
            lo, hi, d = float(r["low"]), float(r["high"]), float(r["delta"])
            if lo > 0:
                col = TEAL
            elif hi < 0:
                col = ORANGE
            else:
                col = SLATE
            ax.plot([lo, hi], [idx, idx], color=col, linewidth=2.6, zorder=3)
            ax.scatter([d], [idx], color=col, s=52, zorder=4)
            ax.plot([lo, lo], [idx - 0.13, idx + 0.13], color=col, linewidth=1.8, zorder=3)
            ax.plot([hi, hi], [idx - 0.13, idx + 0.13], color=col, linewidth=1.8, zorder=3)
            ax.text(
                d, idx - 0.24,
                _fmt(d, 5, signed=True), va="bottom", ha="center",
                fontsize=8.1, fontweight="bold", color=col,
            )
            lbl = f"{r['month'][5:]}/22 · {short_map[(r['baseline'], r['model'])]}"
            y_labels.append(lbl)
        ax.set_yticks(y_pos)
        ax.set_yticklabels(y_labels if ax is axes[0] else [""] * len(y_labels), fontsize=8.6, color="#1E293B")
        ax.set_ylim(len(rows_m) - 0.35, -0.75)
        ax.set_xlim(*xlim)
        ax.set_xticks(xticks)
        ax.set_xticklabels([_fmt(t, 3, signed=(t != 0)) if t != 0 else "0" for t in xticks], fontsize=8.4)
        ax.set_title(title, fontsize=10.5, fontweight="bold", pad=10)
        ax.grid(axis="y", visible=False)
        ax.axhline(2.5, color="#E2E8F0", linewidth=1.0)

    fig.tight_layout(pad=1.4)
    p = FIG_DIR / "deck_bootstrap_ci.png"
    fig.savefig(p, dpi=180, bbox_inches="tight")
    plt.close(fig)
    out["bootstrap"] = p

    # 4. Slide 15: Protocol Progression Comparison (lag=1 vs lag=0 frozen vs lag=0 parallel refit)
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 4.0))
    proto_lbls = [
        "Wide lag=1\n(02–06)",
        "Wide lag=0\n(02–07)",
        "Song song mới\n(fit riêng)",
    ]
    p10 = [0.07764, 0.08041, 0.08313]
    p11 = [0.07572, 0.08367, 0.08796]
    l10 = [6.59, 6.68, 6.83]
    l11 = [7.13, 8.29, 8.65]
    x = np.arange(3)
    w = 0.34

    b1 = axes[0].bar(x - w / 2, p10, width=w, color=SLATE, label="Test 10/2022", zorder=3)
    b2 = axes[0].bar(x + w / 2, p11, width=w, color=TEAL, label="Test 11/2022", zorder=3)
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(proto_lbls, fontsize=8.0, color="#1E293B")
    axes[0].set_ylim(0.068, 0.093)
    axes[0].set_title("PR-AUC qua 3 Giao Thức", fontsize=10.2, fontweight="bold", pad=8)
    axes[0].grid(axis="x", visible=False)
    for bar in list(b1) + list(b2):
        v = bar.get_height()
        axes[0].text(bar.get_x() + bar.get_width() / 2, v + 0.0005, _fmt(v, 4), ha="center", va="bottom", fontsize=7.6, fontweight="bold")

    b3 = axes[1].bar(x - w / 2, l10, width=w, color=SLATE, label="Test 10/2022", zorder=3)
    b4 = axes[1].bar(x + w / 2, l11, width=w, color=ORANGE, label="Test 11/2022", zorder=3)
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(proto_lbls, fontsize=8.0, color="#1E293B")
    axes[1].set_ylim(5.5, 9.6)
    axes[1].set_title("Lift@1% qua 3 Giao Thức", fontsize=10.2, fontweight="bold", pad=8)
    axes[1].grid(axis="x", visible=False)
    for bar in list(b3) + list(b4):
        v = bar.get_height()
        axes[1].text(bar.get_x() + bar.get_width() / 2, v + 0.08, _fmt(v, 2) + "×", ha="center", va="bottom", fontsize=7.8, fontweight="bold")

    axes[0].legend(fontsize=8.0, frameon=False, loc="upper left")
    axes[1].legend(fontsize=8.0, frameon=False, loc="upper left")
    fig.tight_layout(pad=1.2)
    p = FIG_DIR / "deck_protocol_evolution.png"
    fig.savefig(p, dpi=180, bbox_inches="tight")
    plt.close(fig)
    out["protocol"] = p

    return out


STYLE = """
  @page { size: 13.333in 7.5in; margin: 0; }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: "Segoe UI", -apple-system, BlinkMacSystemFont, Arial, sans-serif;
    color: #0F172A; background: #FFFFFF;
    -webkit-print-color-adjust: exact; print-color-adjust: exact;
  }
  .slide {
    width: 13.333in; height: 7.5in; background: #FFFFFF;
    padding: 46px 66px 42px 66px; position: relative; overflow: hidden;
    page-break-after: always; break-after: page;
    display: flex; flex-direction: column;
  }
  .slide:last-child { page-break-after: auto; break-after: auto; }
  .slide-dark { background: #0E192D; color: #FFFFFF; justify-content: center; padding: 72px 84px; }
  .slide-dark-center {
    background: #0E192D; color: #FFFFFF; justify-content: center; align-items: center;
    text-align: center; padding: 68px 104px;
  }
  .kicker { font-size: 12.5px; font-weight: 700; letter-spacing: 1.4px; text-transform: uppercase; margin-bottom: 9px; }
  .k-orange { color: #EA580C; } .k-teal { color: #0D9488; } .k-mint { color: #2DD4BF; }
  .cover-title { font-size: 45px; font-weight: 800; line-height: 1.15; color: #FFFFFF; max-width: 10.8in; margin-bottom: 18px; }
  .cover-sub { font-size: 18.5px; color: #94A3B8; line-height: 1.5; max-width: 9.2in; margin-bottom: 28px; }
  .bar-teal { width: 64px; height: 4px; background: #0D9488; border-radius: 2px; }
  .bar-orange { width: 56px; height: 4px; background: #EA580C; border-radius: 2px; margin: 22px auto; }
  .title { font-size: 29px; font-weight: 800; color: #0F172A; line-height: 1.18; margin-bottom: 6px; }
  .subtitle { font-size: 14.5px; color: #64748B; line-height: 1.4; margin-bottom: 18px; }
  .content { flex: 1; display: flex; flex-direction: column; justify-content: center; gap: 15px; }
  .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
  .grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
  .grid-2-side { display: grid; grid-template-columns: 1.28fr 0.72fr; gap: 22px; align-items: stretch; }
  .grid-2-bal { display: grid; grid-template-columns: 1.12fr 0.88fr; gap: 22px; align-items: center; }
  .stack { display: flex; flex-direction: column; gap: 16px; justify-content: center; }
  .card { background: #F8FAFC; border-radius: 16px; padding: 20px 22px; }
  .card-white { background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 16px; padding: 20px 22px; box-shadow: 0 4px 14px rgba(15, 23, 42, 0.04); }
  .card-mint { background: #F0FDFA; border-radius: 16px; padding: 20px 22px; }
  .card-peach { background: #FFF7ED; border-radius: 16px; padding: 20px 22px; }
  .hero-num { font-size: 38px; font-weight: 800; line-height: 1.1; margin-bottom: 6px; letter-spacing: -0.5px; }
  .c-teal { color: #0D9488; } .c-orange { color: #EA580C; } .c-dark { color: #0F172A; }
  .hero-lbl { font-size: 14.5px; font-weight: 700; color: #1E293B; line-height: 1.35; }
  .hero-sub { font-size: 13px; color: #475569; line-height: 1.45; margin-top: 6px; }
  .card-kicker { font-size: 11.5px; font-weight: 800; letter-spacing: 0.9px; text-transform: uppercase; margin-bottom: 6px; }
  .banner-note {
    background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 14px;
    padding: 14px 20px; font-size: 13.8px; color: #334155; line-height: 1.45;
    box-shadow: 0 2px 10px rgba(15,23,42,0.03); display: flex; align-items: center; gap: 12px;
  }
  .badge-dot {
    width: 24px; height: 24px; border-radius: 50%; flex-shrink: 0;
    display: inline-flex; align-items: center; justify-content: center;
    font-weight: 800; font-size: 13px; color: #FFFFFF;
  }
  table {
    width: 100%; border-collapse: separate; border-spacing: 0; font-size: 13px;
    border-radius: 14px; overflow: hidden; box-shadow: 0 2px 12px rgba(15, 23, 42, 0.05);
  }
  th { background: #0E192D; color: #FFFFFF; font-weight: 600; text-align: left; padding: 10px 13px; font-size: 12.4px; }
  th.num, td.num { text-align: center; }
  td { padding: 9px 13px; background: #FFFFFF; border-bottom: 1px solid #F1F5F9; color: #1E293B; vertical-align: middle; line-height: 1.35; }
  tr:last-child td { border-bottom: none; }
  tr.row-mint td { background: #F0FDFA; font-weight: 700; color: #0F172A; }
  tr.row-peach td { background: #FFF7ED; font-weight: 700; color: #0F172A; }
  .txt-teal { color: #0D9488; font-weight: 700; } .txt-orange { color: #EA580C; font-weight: 700; }
  code { font-family: Consolas, monospace; font-size: 11.8px; background: #EEF2F6; padding: 1px 5px; border-radius: 4px; color: #0F172A; }
  .title code { font-size: 0.72em; padding: 2px 7px; vertical-align: 1px; }
  th code { background: rgba(255,255,255,0.14); color: #FFFFFF; }
  .slide-dark code, .slide-dark-center code { background: rgba(255,255,255,0.12); color: #E2E8F0; font-size: 0.9em; padding: 2px 6px; }
  .table-compact td, .table-compact th { padding: 6.5px 11px; font-size: 11.8px; }
  .pill-ok { display: inline-block; background: #CCFBF1; color: #0F766E; font-size: 11px; font-weight: 800; padding: 3px 9px; border-radius: 10px; }
  .pill-warn { display: inline-block; background: #FFEDD5; color: #C2410C; font-size: 11px; font-weight: 800; padding: 3px 9px; border-radius: 10px; }
  .pill-muted { display: inline-block; background: #E2E8F0; color: #475569; font-size: 11px; font-weight: 700; padding: 3px 9px; border-radius: 10px; }

  /* Horizontal bar rows (Slides 4, 5, 10) */
  .hbar-wrap { background: #F8FAFC; border-radius: 16px; padding: 20px 24px; display: flex; flex-direction: column; gap: 13px; }
  .hbar-title { font-size: 14px; font-weight: 700; color: #0F172A; margin-bottom: 4px; }
  .hbar-row { display: grid; grid-template-columns: 195px 1fr 112px; align-items: center; gap: 12px; }
  .hbar-lbl { font-size: 13px; font-weight: 600; color: #1E293B; }
  .hbar-track { height: 22px; background: #E2E8F0; border-radius: 6px; overflow: hidden; }
  .hbar-fill { height: 100%; border-radius: 6px; }
  .hbar-val { font-size: 13px; font-weight: 700; text-align: right; color: #0F172A; }

  /* Stacked ratio bar (Slide 3) */
  .seg-bar { display: flex; gap: 6px; height: 34px; width: 100%; margin-top: 10px; }
  .seg-item { border-radius: 8px; display: flex; align-items: center; justify-content: center; color: #FFFFFF; font-size: 12.2px; font-weight: 700; }

  /* Vertical bar mini-cards (Slides 6, 7, 8) */
  .vbar-area { display: flex; align-items: flex-end; justify-content: space-around; height: 185px; padding-top: 22px; gap: 14px; position: relative; }
  .vbar-col { display: flex; flex-direction: column; align-items: center; gap: 6px; flex: 1; }
  .vbar-top { font-size: 12.2px; font-weight: 800; color: #0F172A; }
  .vbar-box {
    width: 72%; max-width: 92px; border-radius: 10px 10px 4px 4px;
    display: flex; align-items: center; justify-content: center;
    color: #FFFFFF; font-size: 12.2px; font-weight: 700;
  }
  .vbar-lbl { font-size: 11.8px; font-weight: 700; color: #334155; text-align: center; line-height: 1.25; }
  .ref-line { position: absolute; left: 8px; right: 8px; border-top: 2px dashed #EA580C; pointer-events: none; }
  .ref-tag { position: absolute; right: 10px; font-size: 11px; font-weight: 700; color: #EA580C; }

  /* 4-step workflow (Slide 10) */
  .step-flow { display: flex; align-items: center; justify-content: space-between; gap: 10px; }
  .step-card { flex: 1; background: #F8FAFC; border-radius: 16px; padding: 16px 14px; text-align: center; }
  .step-card.peach { background: #FFF7ED; }
  .step-circle {
    width: 38px; height: 38px; border-radius: 50%; color: #FFFFFF; font-size: 14px; font-weight: 800;
    display: inline-flex; align-items: center; justify-content: center; margin-bottom: 8px;
  }
  .step-title { font-size: 13.8px; font-weight: 700; color: #0F172A; margin-bottom: 4px; }
  .step-desc { font-size: 12px; color: #475569; line-height: 1.38; }
  .step-arrow { font-size: 18px; font-weight: 700; color: #0D9488; }

  /* 12-month timeline (Slide 2) */
  .tl-grid { display: grid; grid-template-columns: repeat(12, 1fr); gap: 6px; }
  .tl-box { border-radius: 10px; padding: 11px 3px; text-align: center; font-size: 11.2px; font-weight: 700; line-height: 1.3; }
  .tl-tr { background: #E2E8F0; color: #0F172A; }
  .tl-va { background: #CCFBF1; color: #115E59; }
  .tl-em { background: #FFEDD5; color: #9A3412; border: 1.5px solid #EA580C; }
  .tl-oo { background: #0D9488; color: #FFFFFF; }
  .tl-oo2 { background: #F0FDFA; color: #0D9488; border: 1.5px dashed #0D9488; }

  /* Dark Architecture Banner (Slide 11) */
  .arch-wrap { background: #0E192D; border-radius: 16px; padding: 20px 24px; color: #FFFFFF; }
  .arch-kicker { font-size: 11.5px; font-weight: 800; letter-spacing: 1.1px; color: #2DD4BF; margin-bottom: 12px; text-transform: uppercase; }
  .arch-flow { display: flex; align-items: center; gap: 14px; }
  .arch-box { flex: 1; background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.14); border-radius: 12px; padding: 14px 16px; text-align: center; }
  .arch-box.orange { background: rgba(234,88,12,0.16); border-color: #EA580C; flex: 1.45; }
  .arch-box.teal { background: rgba(13,148,136,0.16); border-color: #0D9488; }
  .arch-t { font-size: 13.5px; font-weight: 800; color: #FFFFFF; margin-bottom: 4px; }
  .arch-s { font-size: 11.8px; color: #CBD5E1; line-height: 1.35; }

  .img-clean { display: flex; align-items: center; justify-content: center; background: #FFFFFF; border-radius: 14px; overflow: hidden; }
  .img-clean img { max-width: 100%; max-height: 100%; object-fit: contain; display: block; }
"""


def _build_locked_test_table(test_rows: dict[str, dict[str, dict[str, str]]]) -> str:
    order = [
        ("Mô hình chốt", "row-mint"),
        ("CatBoost thô rộng", ""),
        ("Mô hình chốt (bỏ DIALOG)", "row-peach"),
        ("CatBoost thô rộng (bỏ DIALOG)", ""),
    ]
    trs = []
    for m in ("2022-10", "2022-11"):
        for name, cls in order:
            r = test_rows[m][name]
            attr = f' class="{cls}"' if cls else ""
            trs.append(
                f"<tr{attr}>"
                f"<td>{m}</td>"
                f"<td>{escape(name)}</td>"
                f"<td class='num'>{_fmt(float(r['PR_AUC']), 5)}</td>"
                f"<td class='num'>{_fmt(float(r['precision_1']) * 100, 2)}%</td>"
                f"<td class='num'>{_fmt(float(r['lift_1']), 3)}×</td>"
                f"<td class='num'>{_fmt(float(r['ROC_AUC']), 5)}</td>"
                f"<td class='num'>{_fmt(float(r['LogLoss']), 5)}</td>"
                f"</tr>"
            )
    return (
        "<table class='table-compact'><thead><tr>"
        "<th>Kỳ</th><th>Mô hình</th><th class='num'>PR-AUC</th>"
        "<th class='num'>Precision@1%</th><th class='num'>Lift@1%</th>"
        "<th class='num'>ROC-AUC</th><th class='num'>LogLoss</th>"
        "</tr></thead><tbody>" + "".join(trs) + "</tbody></table>"
    )


def _build_html(
    charts: dict[str, Path],
    test_rows: dict[str, dict[str, dict[str, str]]],
) -> str:
    return f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"/>
<title>Mô Hình Dự Đoán Xu Hướng Mua Hàng · H=3 Wide Rolling</title>
<style>{STYLE}</style></head><body>

<!-- ==================== SLIDE 1: DARK COVER ==================== -->
<section class="slide slide-dark">
  <div class="kicker k-orange">Báo Cáo Thực Nghiệm Dữ Liệu &bull; Propensity H=3 Wide Rolling &bull; 29/11/2026</div>
  <div class="cover-title">Mô Hình Dự Đoán Xu Hướng Mua Hàng<br/>Horizon = 3 Tháng &bull; Kho Biến Rộng</div>
  <div class="cover-sub">Từ thiết kế chống rò rỉ 2 kỳ Locked Test song song (<code>lag = 0</code>), đối chứng Baselines, 11 kiểm chứng kỹ thuật, sàng lọc nhóm biến TRX + Tương tác đến kiểm định Bootstrap &amp; Ablation DIALOG</div>
  <div class="bar-teal"></div>
</section>

<!-- ==================== SLIDE 2: DESIGN & ANTI-LEAK ==================== -->
<section class="slide">
  <div class="kicker k-teal">Thiết Kế Bài Toán &bull; Chống Rò Rỉ Thời Gian</div>
  <div class="title">Cửa Sổ Trượt H=3 (<code>lag = 0</code>) &amp; Hai Kỳ Locked Test Chạy Song Song</div>
  <div class="subtitle">Chia 5-Fold Out-of-Client (100.224 khách hàng) &nbsp;|&nbsp; Lọc cứng toàn bộ lịch sử &lt; 00:00 Moscow (UTC+3) &nbsp;|&nbsp; Fit riêng theo từng cutoff Test</div>
  <div class="content">
    <div class="card" style="padding:16px 18px;">
      <div class="tl-grid">
        <div class="tl-box tl-tr">2022-02<br/>Train</div>
        <div class="tl-box tl-tr">2022-03<br/>Train</div>
        <div class="tl-box tl-tr">2022-04<br/>Train</div>
        <div class="tl-box tl-va">2022-05<br/>Val #1</div>
        <div class="tl-box tl-va">2022-06<br/>Val #2</div>
        <div class="tl-box tl-va">2022-07<br/>Val #3</div>
        <div class="tl-box tl-em">2022-08<br/>Đóng Val / Tr11</div>
        <div class="tl-box tl-em">2022-09<br/>Đóng Val</div>
        <div class="tl-box tl-oo">2022-10<br/>TEST #1</div>
        <div class="tl-box tl-oo">2022-11<br/>TEST #2</div>
        <div class="tl-box tl-oo2">2022-12<br/>(H3 m+1)</div>
        <div class="tl-box tl-oo2">2023-01<br/>(H3 m+2)</div>
      </div>
    </div>
    <table>
      <thead>
        <tr>
          <th style="width:19%;">Giai đoạn</th>
          <th style="width:16%;">Tháng đánh giá</th>
          <th style="width:18%;">Snapshot Train</th>
          <th class="num" style="width:12%;">Tỷ lệ nền H=3</th>
          <th>Rào chắn chống rò rỉ (<code>LABELS_READY_NEXT_MONTH = True</code>)</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><b>Validation (3 bước trượt)</b></td>
          <td>2022-05 &rarr; 2022-07</td>
          <td><code>[02]</code> &rarr; <code>[02..04]</code></td>
          <td class="num">2,92%–3,06%</td>
          <td>100% nhãn train đóng xong trước <code>eval_month</code>; toàn bộ cửa sổ nhãn Val kết thúc tại 09/2022.</td>
        </tr>
        <tr class="row-peach">
          <td>Locked Test #1 (Song song)</td>
          <td>2022-10 (phủ 10..12)</td>
          <td><code>02–07/2022</code> (6 snap)</td>
          <td class="num">2,364%</td>
          <td>Fit riêng cho cutoff 01/10/2022; khóa cấu hình <code>328fd0e3</code> trước khi mở Test.</td>
        </tr>
        <tr class="row-mint">
          <td>Locked Test #2 (Song song)</td>
          <td>2022-11 (phủ 11..01)</td>
          <td><code>02–08/2022</code> (7 snap)</td>
          <td class="num">2,168%</td>
          <td>Fit riêng cho cutoff 01/11/2022; toàn bộ 7 tháng nhãn H=3 đã đóng tại 2022-10-31.</td>
        </tr>
      </tbody>
    </table>
  </div>
</section>

<!-- ==================== SLIDE 3: WIDE RAW FEATURES ==================== -->
<section class="slide">
  <div class="kicker k-teal">Mục 1 &bull; Kho Biến Thô Rộng (Wide Raw Features)</div>
  <div class="title">190–233 Biến Thô Rộng (<code>raw_*</code>) Xoay Quanh Gì &amp; Cách Tính Chống Rò Rỉ</div>
  <div class="subtitle">Quét đủ 7 cửa sổ thời gian (<code>7, 14, 30, 60, 90, 180 ngày &amp; toàn lịch sử</code>) trước 00:00 Moscow (UTC+3) &nbsp;|&nbsp; Lọc sạch trong từng fold train</div>
  <div class="content">
    <div class="card" style="padding:16px 22px;">
      <div style="font-size:13.5px;font-weight:700;color:#0F172A;">Cấu trúc Kho Biến Thô Rộng trên 4 nguồn dữ liệu (190v TB trên Val &rarr; 212v Val 07 &rarr; 233v Test)</div>
      <div class="seg-bar">
        <div class="seg-item" style="flex:4.2;background:#0E192D;">TRX: Giao dịch (7 cửa sổ + 11 trường mã)</div>
        <div class="seg-item" style="flex:2.5;background:#0D9488;">Prior: Lịch sử mua (p1..p4)</div>
        <div class="seg-item" style="flex:1.7;background:#EA580C;">DIALOG: Hội thoại</div>
        <div class="seg-item" style="flex:1.6;background:#64748B;">GEO: Vị trí</div>
      </div>
    </div>
    <table>
      <thead>
        <tr>
          <th style="width:18%;">Nhóm biến</th>
          <th style="width:26%;">Xoay quanh tín hiệu gì?</th>
          <th>Cách tính cốt lõi (<code>&lt; YYYY-MM-01 00:00 MSK</code>, lọc trong từng fold train)</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><b>1. <code>raw_trx_*</code></b></td>
          <td>Tần suất, độ tươi, đa dạng mã &amp; giá trị tiền tệ</td>
          <td><code>count</code>, <code>active_days</code>, <code>recency</code>, <code>tenure</code> trên 7 cửa sổ; <code>nunique</code> 11 trường <code>src/dst/event/currency</code>; tổng/TB/max/std riêng cho <code>currency = 11</code>.</td>
        </tr>
        <tr class="row-mint">
          <td>2. <code>raw_prior_*</code></td>
          <td>Thói quen mua lặp &amp; từng sản phẩm p1..p4</td>
          <td><b>Chỉ lấy nhãn 1-tháng đã đóng <code>t &le; s-1</code>:</b> cờ từng mua, lag 1/2/3/6m, số tháng mua trong 1/2/3/6/all, recency đầu/cuối cho từng SP &amp; <code>months_observed</code> (giữ <code>NaN</code> khi chưa quan sát).</td>
        </tr>
        <tr class="row-peach">
          <td>3. <code>raw_dialog_*</code></td>
          <td>Mức độ &amp; độ gần tương tác tư vấn/CSKH</td>
          <td>Số sự kiện, số ngày hoạt động, <code>recency</code> (ngày từ lần cuối) &amp; <code>tenure</code> (ngày từ lần đầu) trên đủ 7 cửa sổ trước cutoff.</td>
        </tr>
        <tr>
          <td><b>4. <code>raw_geo_*</code></b></td>
          <td>Độ phủ địa lý &amp; tần suất mở ứng dụng</td>
          <td><code>event_count</code>, <code>active_days</code>, <code>recency</code>, <code>tenure</code> và độ đa dạng <code>geohash_4 / 5 / 6</code> duy nhất trên đủ 7 cửa sổ (bắt đầu từ 12/2021).</td>
        </tr>
      </tbody>
    </table>
  </div>
</section>

<!-- ==================== SLIDE 4: BASELINES ON VAL 05-07 ==================== -->
<section class="slide">
  <div class="kicker k-teal">Mục 2 &bull; Hệ Thống Baselines Trên Kho Biến Thô Rộng</div>
  <div class="title">Thang Đo Baselines Val 05–07: CatBoost Dẫn Đầu Tuyệt Đối (<code>0,07770</code> PR-AUC)</div>
  <div class="subtitle">Đối chứng trực tiếp trên Val 05–07/2022 (190 biến thô, Seed 42, 400 cây) &nbsp;|&nbsp; Kèm mốc LogReg &amp; LightGBM từ lượt lịch sử <code>9200c98</code></div>
  <div class="content">
    <div class="grid-2-bal">
      <div class="hbar-wrap">
        <div class="hbar-title">Val 05–07/2022 PR-AUC (190 biến thô, Seed 42)</div>
        <div class="hbar-row">
          <div class="hbar-lbl">Rule RFM (Lượt mới)</div>
          <div class="hbar-track"><div class="hbar-fill" style="width:70%;background:#94A3B8;"></div></div>
          <div class="hbar-val">0,06846 (4,53×)</div>
        </div>
        <div class="hbar-row">
          <div class="hbar-lbl">XGBoost 400 (Lượt mới)</div>
          <div class="hbar-track"><div class="hbar-fill" style="width:80%;background:#64748B;"></div></div>
          <div class="hbar-val">0,07313 (3,96×)</div>
        </div>
        <div class="hbar-row">
          <div class="hbar-lbl">LogReg L2 (<code>9200c98</code>)</div>
          <div class="hbar-track"><div class="hbar-fill" style="width:82%;background:#475569;"></div></div>
          <div class="hbar-val">0,07386 (4,51×)</div>
        </div>
        <div class="hbar-row">
          <div class="hbar-lbl">LightGBM (<code>9200c98</code>)</div>
          <div class="hbar-track"><div class="hbar-fill" style="width:87%;background:#14B8A6;"></div></div>
          <div class="hbar-val">0,07516 (4,18×)</div>
        </div>
        <div class="hbar-row">
          <div class="hbar-lbl" style="color:#0D9488;font-weight:800;">CatBoost Thô Rộng (Mới)</div>
          <div class="hbar-track"><div class="hbar-fill" style="width:96%;background:#0D9488;"></div></div>
          <div class="hbar-val" style="color:#0D9488;">0,07770 (4,68×)</div>
        </div>
      </div>
      <table>
        <thead>
          <tr><th>Mô hình (Val 05–07)</th><th class="num">PR-AUC</th><th class="num">Lift@1%</th><th class="num">ROC-AUC</th></tr>
        </thead>
        <tbody>
          <tr><td>Rule RFM (Mới)</td><td class="num">0,06846</td><td class="num">4,533×</td><td class="num">0,6461</td></tr>
          <tr><td>XGBoost (Mới)</td><td class="num">0,07313</td><td class="num">3,962×</td><td class="num">0,7189</td></tr>
          <tr><td>LogReg (<code>9200c98</code>)</td><td class="num">0,07386</td><td class="num">4,511×</td><td class="num">0,7048</td></tr>
          <tr><td>LightGBM (<code>9200c98</code>)</td><td class="num">0,07516</td><td class="num">4,181×</td><td class="num">0,7217</td></tr>
          <tr class="row-mint"><td>CatBoost Thô Rộng</td><td class="num">0,07770</td><td class="num">4,676×</td><td class="num">0,7231</td></tr>
        </tbody>
      </table>
    </div>
    <div class="grid-2">
      <div class="card-mint" style="padding:15px 20px;">
        <div class="hero-lbl"><span class="txt-teal">+13,5% PR-AUC</span> (CatBoost vs Rule) &nbsp;&bull;&nbsp; <span class="txt-teal">+6,3% PR-AUC &amp; +0,71× Lift</span> (vs XGBoost)</div>
      </div>
      <div class="card-peach" style="padding:15px 20px;">
        <div class="hero-lbl"><b>CatBoost Thô Rộng</b> dẫn đầu cả 3 chỉ số xếp hạng (<code>LogLoss = 0,12769</code>) &rarr; chọn làm xương sống duy nhất.</div>
      </div>
    </div>
  </div>
</section>

<!-- ==================== SLIDE 5: AUDIT 1 - DIALOG LAG ==================== -->
<section class="slide">
  <div class="kicker k-orange">Kiểm Chứng 1 / 6 (Lượt 9200c98) &bull; Cảnh Báo Rò Rỉ DIALOG</div>
  <div class="title">Độ Nhạy Khi Lùi Hoặc Bỏ DIALOG (Lag 0 / 7 / 14 Ngày &amp; Bỏ Hẳn)</div>
  <div class="subtitle">Đối chứng trên Val 07/2022 (<code>fit 02–04</code>, 212 biến tham chiếu): kiểm tra tín hiệu DIALOG sát cutoff có suy giảm tự nhiên hay không</div>
  <div class="content">
    <div class="grid-2-side">
      <div class="hbar-wrap" style="justify-content:center;gap:18px;">
        <div class="hbar-title">PR-AUC &amp; Lift@1% trên Val 07/2022 theo Độ trễ cắt DIALOG</div>
        <div class="hbar-row" style="grid-template-columns:150px 1fr 126px;">
          <div class="hbar-lbl">Full (Lag 0 ngày)</div>
          <div class="hbar-track"><div class="hbar-fill" style="width:94%;background:#0E192D;"></div></div>
          <div class="hbar-val">0,07955 (5,37×)</div>
        </div>
        <div class="hbar-row" style="grid-template-columns:150px 1fr 126px;">
          <div class="hbar-lbl" style="color:#0D9488;">Cắt lùi 7 ngày</div>
          <div class="hbar-track"><div class="hbar-fill" style="width:82%;background:#0D9488;"></div></div>
          <div class="hbar-val" style="color:#0D9488;">0,07726 (5,02×)</div>
        </div>
        <div class="hbar-row" style="grid-template-columns:150px 1fr 126px;">
          <div class="hbar-lbl" style="color:#0D9488;">Cắt lùi 14 ngày</div>
          <div class="hbar-track"><div class="hbar-fill" style="width:71%;background:#14B8A6;"></div></div>
          <div class="hbar-val" style="color:#0D9488;">0,07476 (4,61×)</div>
        </div>
        <div class="hbar-row" style="grid-template-columns:150px 1fr 126px;">
          <div class="hbar-lbl" style="color:#EA580C;">Bỏ hẳn DIALOG</div>
          <div class="hbar-track"><div class="hbar-fill" style="width:76%;background:#EA580C;"></div></div>
          <div class="hbar-val" style="color:#EA580C;">0,07599 (−4,5%)</div>
        </div>
        <div style="font-size:11.8px;color:#64748B;margin-top:2px;">ROC-AUC giảm đơn điệu: <b>0,7347</b> (0d) &rarr; <b>0,7302</b> (7d) &rarr; <b>0,7279</b> (14d) &rarr; <b>0,7272</b> (bỏ DIALOG).</div>
      </div>
      <div class="stack">
        <div class="card-mint">
          <div class="card-kicker c-teal">TÍN HIỆU NHẠY CẬN CUTOFF</div>
          <div class="hero-num c-teal">−0,00356</div>
          <div class="hero-lbl">Tụt PR-AUC khi bỏ hẳn DIALOG trên Val 07</div>
          <div class="hero-sub">Lift@1% giảm từ <b>5,37× &rarr; 4,82×</b> và ROC-AUC mất <b>−0,00754</b>.</div>
        </div>
        <div class="card-white">
          <div class="card-kicker c-orange">KIỂM ĐỊNH ĐỘC LẬP TRÊN TEST</div>
          <div class="hero-lbl">Chạy song song nhánh Có &amp; Bỏ DIALOG</div>
          <div class="hero-sub">Do tín hiệu sát cutoff có thể phản ánh cả tư vấn lẫn quy trình chốt đơn, lượt chạy mới đo trực tiếp ablation DIALOG trên cả Test 10 &amp; Test 11.</div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ==================== SLIDE 6: AUDIT 2 - PRIOR DELAY & STEP3 ==================== -->
<section class="slide">
  <div class="kicker k-orange">Kiểm Chứng 2 / 6 (Lượt 9200c98) &bull; Độ Trễ Nhãn prior_* &amp; Lịch Ngắn step3</div>
  <div class="title">Độ Trễ Nhãn <code>prior_*</code> Tác Động Mạnh Nhất (−4,8% PR-AUC &amp; −0,85× Lift)</div>
  <div class="subtitle">Đối chứng trực tiếp trên Val 07/2022 khi trễ nhãn 1 tháng (<code>lag = 1</code>), bỏ hẳn <code>prior_*</code> và cắt còn 1 snapshot không gối (<code>step3</code>)</div>
  <div class="content">
    <div class="grid-2-side">
      <div class="card" style="display:flex;flex-direction:column;justify-content:space-between;">
        <div class="hbar-title">So sánh PR-AUC &amp; Lift@1% trên Val 07/2022</div>
        <div class="vbar-area" style="height:225px;">
          <div class="vbar-col">
            <div class="vbar-top c-teal">0,07955</div>
            <div class="vbar-box" style="height:155px;background:#0D9488;">5,37×</div>
            <div class="vbar-lbl">Đối chứng<br/>lag=0 (212v)</div>
          </div>
          <div class="vbar-col">
            <div class="vbar-top c-orange">0,07575</div>
            <div class="vbar-box" style="height:118px;background:#EA580C;">4,51×</div>
            <div class="vbar-lbl">Trễ nhãn 1m<br/>(197v)</div>
          </div>
          <div class="vbar-col">
            <div class="vbar-top c-dark">0,07216</div>
            <div class="vbar-box" style="height:88px;background:#0E192D;">4,00×</div>
            <div class="vbar-lbl">Bỏ toàn bộ<br/>prior_* (189v)</div>
          </div>
          <div class="vbar-col">
            <div class="vbar-top" style="color:#475569;">0,07667</div>
            <div class="vbar-box" style="height:126px;background:#64748B;">4,48×</div>
            <div class="vbar-lbl">1 snap step3<br/>(213v)</div>
          </div>
        </div>
      </div>
      <div class="stack">
        <div class="card-peach">
          <div class="card-kicker c-orange">TỔN THẤT KHI SLA NHÃN TRỄ 1 THÁNG</div>
          <div class="hero-num c-orange">−4,8% / −9,3%</div>
          <div class="hero-lbl">Mất −0,85× Lift (lag=1) và −1,37× (bỏ prior)</div>
          <div class="hero-sub">Chứng minh <b>SLA nhãn đúng hạn <code>lag = 0</code></b> là đòn bẩy quan trọng nhất của toàn hệ thống.</div>
        </div>
        <div class="card-white">
          <div class="card-kicker c-teal">KIỂM CHỨNG CỬA SỔ TRƯỢT (STEP3)</div>
          <div class="hero-lbl">Không gối nhãn vẫn giữ ROC-AUC 0,7353</div>
          <div class="hero-sub">Giảm Lift xuống 4,48× chỉ do mất 2/3 dữ liệu train &rarr; xác nhận cửa sổ trượt <code>step = 1</code> an toàn, không tạo lift ảo.</div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ==================== SLIDE 7: AUDITS 3, 4, 5 - UTC, TENURE, GEO ==================== -->
<section class="slide">
  <div class="kicker k-orange">Kiểm Chứng 3, 4 &amp; 5 / 6 (Lượt 9200c98) &bull; Múi Giờ, Tenure Censor &amp; GEO Drift</div>
  <div class="title">Mỗi Cảnh Báo Một Biểu Đồ: An Toàn Múi Giờ &amp; Nhích Nhẹ Với <code>cap365</code></div>
  <div class="subtitle">Đối chiếu trực tiếp PR-AUC &amp; Lift@1% trên Val 07/2022 (212 biến tham chiếu) cho từng yếu tố nhiễu dữ liệu</div>
  <div class="content">
    <div class="grid-3">
      <div class="card">
        <div class="pill-ok" style="margin-bottom:8px;">CẢNH BÁO 3 &bull; MÚI GIỜ</div>
        <div class="hero-lbl" style="margin-bottom:6px;">MSK (UTC+3) vs UTC (0h)</div>
        <div class="vbar-area">
          <div class="vbar-col">
            <div class="vbar-top c-teal">0,07955</div>
            <div class="vbar-box" style="height:122px;background:#0D9488;">5,37×</div>
            <div class="vbar-lbl">MSK (+3h)</div>
          </div>
          <div class="vbar-col">
            <div class="vbar-top" style="color:#475569;">0,07942</div>
            <div class="vbar-box" style="height:118px;background:#94A3B8;">5,09×</div>
            <div class="vbar-lbl">UTC (0h)</div>
          </div>
        </div>
        <div class="hero-sub">Lệch PR cực nhỏ (<b>−0,00013</b>); MSK giữ Lift@1% tốt hơn (+0,27×), không rò rỉ biên giờ.</div>
      </div>

      <div class="card-mint">
        <div class="pill-ok" style="margin-bottom:8px;">CẢNH BÁO 4 &bull; TENURE CENSOR</div>
        <div class="hero-lbl" style="margin-bottom:6px;">Gốc vs Chặn trần <code>cap365</code></div>
        <div class="vbar-area">
          <div class="vbar-col">
            <div class="vbar-top c-dark">0,07955</div>
            <div class="vbar-box" style="height:118px;background:#64748B;">5,37×</div>
            <div class="vbar-lbl">Gốc (212v)</div>
          </div>
          <div class="vbar-col">
            <div class="vbar-top c-teal">0,07985</div>
            <div class="vbar-box" style="height:128px;background:#0D9488;">5,33×</div>
            <div class="vbar-lbl">cap365 (212v)</div>
          </div>
        </div>
        <div class="hero-sub">Chặn trần 365d nhích nhẹ <b>+0,00030</b> PR-AUC; khắc phục left-censoring TRX (01/2021).</div>
      </div>

      <div class="card">
        <div class="pill-warn" style="margin-bottom:8px;">CẢNH BÁO 5 &bull; GEO DRIFT</div>
        <div class="hero-lbl" style="margin-bottom:6px;">Có GEO (212v) vs Bỏ GEO (170v)</div>
        <div class="vbar-area">
          <div class="vbar-col">
            <div class="vbar-top c-dark">0,07955</div>
            <div class="vbar-box" style="height:122px;background:#64748B;">5,37×</div>
            <div class="vbar-lbl">Có GEO</div>
          </div>
          <div class="vbar-col">
            <div class="vbar-top c-orange">0,07941</div>
            <div class="vbar-box" style="height:117px;background:#EA580C;">5,19×</div>
            <div class="vbar-lbl">Bỏ GEO</div>
          </div>
        </div>
        <div class="hero-sub">Missing <code>geo_90</code> giảm <b>40,1% &rarr; 36,6%</b> (02&rarr;07/22); bỏ GEO giảm −0,17× Lift@1%.</div>
      </div>
    </div>
  </div>
</section>

<!-- ==================== SLIDE 8: AUDIT 6 - SHUFFLED SANITY ==================== -->
<section class="slide">
  <div class="kicker k-teal">Kiểm Định Chống Rò Rỉ Tuyệt Đối (Lượt 9200c98) &bull; Shuffled-Label Sanity</div>
  <div class="title">Xáo Trộn Nhãn (Shuffled Sanity): Điểm Rơi Về Gần Mức Ngẫu Nhiên</div>
  <div class="subtitle">Khi xáo ngẫu nhiên nhãn trên Val 07/2022, mô hình không thể học được gì: ROC-AUC rơi về 0,507 và PR-AUC khớp tỷ lệ nền 0,0292</div>
  <div class="content">
    <div class="grid-2">
      <div class="card">
        <div class="hbar-title">ROC-AUC: Mô hình Thật vs Xáo Nhãn (Đường chuẩn = 0,50)</div>
        <div class="vbar-area" style="height:225px;">
          <div class="ref-line" style="bottom:112px;"></div>
          <div class="ref-tag" style="top:6px;">--- Ngẫu nhiên 0,50</div>
          <div class="vbar-col">
            <div class="vbar-top c-teal">0,7347</div>
            <div class="vbar-box" style="height:158px;background:#0D9488;">Thật</div>
            <div class="vbar-lbl">MSK Tham chiếu</div>
          </div>
          <div class="vbar-col">
            <div class="vbar-top" style="color:#475569;">0,5181</div>
            <div class="vbar-box" style="height:98px;background:#94A3B8;"></div>
            <div class="vbar-lbl">Xáo nhãn Train</div>
          </div>
          <div class="vbar-col">
            <div class="vbar-top" style="color:#475569;">0,5072</div>
            <div class="vbar-box" style="height:93px;background:#64748B;"></div>
            <div class="vbar-lbl">Xáo nhãn Eval</div>
          </div>
        </div>
      </div>

      <div class="card-mint">
        <div class="hbar-title">PR-AUC: Mô hình Thật vs Xáo Nhãn (Tỷ lệ nền = 0,0292)</div>
        <div class="vbar-area" style="height:225px;">
          <div class="ref-line" style="bottom:78px;"></div>
          <div class="ref-tag" style="top:6px;">--- Tỷ lệ nền 0,0292</div>
          <div class="vbar-col">
            <div class="vbar-top c-teal">0,07955</div>
            <div class="vbar-box" style="height:158px;background:#0D9488;">5,37×</div>
            <div class="vbar-lbl">MSK Tham chiếu</div>
          </div>
          <div class="vbar-col">
            <div class="vbar-top" style="color:#475569;">0,03372</div>
            <div class="vbar-box" style="height:64px;background:#94A3B8;">1,33×</div>
            <div class="vbar-lbl">Xáo nhãn Train</div>
          </div>
          <div class="vbar-col">
            <div class="vbar-top c-orange">0,02971</div>
            <div class="vbar-box" style="height:54px;background:#EA580C;">1,23×</div>
            <div class="vbar-lbl">Xáo nhãn Eval</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ==================== SLIDE 9: FEATURE GROUP SCREENING (LATEST RUN) ==================== -->
<section class="slide">
  <div class="kicker k-teal">Mục 3 &bull; Sàng Lọc 7 Nhóm Biến Nâng Cao (Lượt Song Song Mới)</div>
  <div class="title">Chỉ TRX Nâng Cao &amp; Tương Tác Đa Nguồn Qua Cổng Val 07/2022</div>
  <div class="subtitle">Sàng lọc độc lập từng nhóm bổ sung vào bộ Thô Rộng (CatBoost 200 cây, đối chứng 212 biến đạt PR-AUC 0,07968 &amp; Lift@1% 5,297×)</div>
  <div class="content">
    <table>
      <thead>
        <tr>
          <th style="width:24%;">Nhóm biến nâng cao</th>
          <th class="num" style="width:10%;">Tổng biến</th>
          <th class="num" style="width:13%;">Val 07 PR-AUC</th>
          <th class="num" style="width:12%;">Δ PR-AUC</th>
          <th class="num" style="width:12%;">Lift@1%</th>
          <th class="num" style="width:12%;">ROC-AUC</th>
          <th class="num" style="width:17%;">Quyết định cổng Val</th>
        </tr>
      </thead>
      <tbody>
        <tr class="row-mint">
          <td>1. Tương tác (<code>interactions</code>)</td>
          <td class="num">220</td>
          <td class="num">0,08051</td>
          <td class="num txt-teal">+0,00083</td>
          <td class="num">5,468×</td>
          <td class="num">0,73304</td>
          <td class="num"><span class="pill-ok">GIỮ &bull; QUA CỔNG</span></td>
        </tr>
        <tr class="row-mint">
          <td>2. TRX nâng cao (<code>trx</code>)</td>
          <td class="num">291</td>
          <td class="num">0,07988</td>
          <td class="num txt-teal">+0,00020</td>
          <td class="num">5,160×</td>
          <td class="num">0,73486</td>
          <td class="num"><span class="pill-ok">GIỮ &bull; QUA CỔNG</span></td>
        </tr>
        <tr>
          <td>3. DIALOG PCA (<code>dialog_pca</code>)</td>
          <td class="num">236</td>
          <td class="num">0,07946</td>
          <td class="num">−0,00022</td>
          <td class="num">5,024×</td>
          <td class="num">0,73041</td>
          <td class="num"><span class="pill-muted">LOẠI</span></td>
        </tr>
        <tr>
          <td>4. GEO nâng cao (<code>geo</code>)</td>
          <td class="num">233</td>
          <td class="num">0,07929</td>
          <td class="num">−0,00038</td>
          <td class="num">4,921×</td>
          <td class="num">0,73288</td>
          <td class="num"><span class="pill-muted">LOẠI</span></td>
        </tr>
        <tr>
          <td>5. DIALOG recency (<code>dialog</code>)</td>
          <td class="num">217</td>
          <td class="num">0,07888</td>
          <td class="num">−0,00079</td>
          <td class="num">5,160×</td>
          <td class="num">0,73249</td>
          <td class="num"><span class="pill-muted">LOẠI</span></td>
        </tr>
        <tr>
          <td>6. DIALOG embedding (<code>embedding</code>)</td>
          <td class="num">310</td>
          <td class="num">0,07883</td>
          <td class="num">−0,00085</td>
          <td class="num">5,160×</td>
          <td class="num">0,73162</td>
          <td class="num"><span class="pill-muted">LOẠI</span></td>
        </tr>
        <tr>
          <td>7. Purchase nâng cao (<code>purchase</code>)</td>
          <td class="num">224</td>
          <td class="num">0,07822</td>
          <td class="num txt-orange">−0,00145</td>
          <td class="num">5,160×</td>
          <td class="num">0,73195</td>
          <td class="num"><span class="pill-warn">LOẠI</span></td>
        </tr>
      </tbody>
    </table>
  </div>
</section>

<!-- ==================== SLIDE 10: K SELECTION WORKFLOW ==================== -->
<section class="slide">
  <div class="kicker k-teal">Mục 4 &bull; Chọn Lọc Số Biến K (Val-Only Selection)</div>
  <div class="title">Quy Trình 4 Bước Thuần Validation: K=100 &amp; Full Qua Vòng Sàng Lọc</div>
  <div class="subtitle">Tuyệt đối không nhìn hai kỳ Locked Test 10/2022 &amp; 11/2022 &nbsp;|&nbsp; Quét K trên tổ hợp <code>raw_* + TRX nâng cao + Tương tác</code></div>
  <div class="content">
    <div class="step-flow">
      <div class="step-card">
        <div class="step-circle" style="background:#0E192D;">01</div>
        <div class="step-title">Sàng lọc 7 nhóm</div>
        <div class="step-desc">Chỉ <b>TRX nâng cao</b> &amp; <b>Tương tác</b> vượt đối chứng Val 07.</div>
      </div>
      <div class="step-arrow">&rarr;</div>
      <div class="step-card">
        <div class="step-circle" style="background:#0D9488;">02</div>
        <div class="step-title">Quét K trên Val 07</div>
        <div class="step-desc">Thử <code>K = 100, 150, 250, Full</code> (200 cây); K=150 &amp; 250 tụt Lift.</div>
      </div>
      <div class="step-arrow">&rarr;</div>
      <div class="step-card">
        <div class="step-circle" style="background:#0D9488;">03</div>
        <div class="step-title">Xác nhận Val 05–07</div>
        <div class="step-desc">Chạy 400 cây trên đủ 3 tháng Val cho <code>K=100</code> và <code>Full</code>.</div>
      </div>
      <div class="step-arrow">&rarr;</div>
      <div class="step-card peach">
        <div class="step-circle" style="background:#EA580C;">04</div>
        <div class="step-title">Khóa Full (<code>k=None</code>)</div>
        <div class="step-desc">Full thắng cả PR-AUC lẫn Lift@1% &rarr; khóa cấu hình <code>328fd0e3</code>.</div>
      </div>
    </div>

    <div class="hbar-wrap">
      <div class="hbar-title">Kết quả Quét K trên Val 07/2022 (200 cây, đối chứng 0,07968 / 5,297×)</div>
      <div class="hbar-row" style="grid-template-columns:190px 1fr 165px;">
        <div class="hbar-lbl" style="color:#0D9488;font-weight:800;">Full sau lọc (299v)</div>
        <div class="hbar-track"><div class="hbar-fill" style="width:95%;background:#0D9488;"></div></div>
        <div class="hbar-val" style="color:#0D9488;">0,08154 (5,19×) &bull; Qua</div>
      </div>
      <div class="hbar-row" style="grid-template-columns:190px 1fr 165px;">
        <div class="hbar-lbl">K = 250 biến</div>
        <div class="hbar-track"><div class="hbar-fill" style="width:88%;background:#94A3B8;"></div></div>
        <div class="hbar-val" style="color:#64748B;">0,08124 (5,02×) &bull; Loại</div>
      </div>
      <div class="hbar-row" style="grid-template-columns:190px 1fr 165px;">
        <div class="hbar-lbl">K = 150 biến</div>
        <div class="hbar-track"><div class="hbar-fill" style="width:76%;background:#94A3B8;"></div></div>
        <div class="hbar-val" style="color:#64748B;">0,08045 (5,02×) &bull; Loại</div>
      </div>
      <div class="hbar-row" style="grid-template-columns:190px 1fr 165px;">
        <div class="hbar-lbl" style="color:#EA580C;font-weight:800;">K = 100 biến</div>
        <div class="hbar-track"><div class="hbar-fill" style="width:74%;background:#EA580C;"></div></div>
        <div class="hbar-val" style="color:#EA580C;">0,08039 (5,33×) &bull; Qua</div>
      </div>
    </div>
  </div>
</section>

<!-- ==================== SLIDE 11: CONFIRMATION & FINAL ARCHITECTURE ==================== -->
<section class="slide">
  <div class="kicker k-teal">Mục 5 &bull; Xác Nhận Trên Val 05–07 &amp; Kiến Trúc Final Model</div>
  <div class="title">Xác Nhận 400 Cây Trên Val 05–07 &amp; Chốt Toàn Bộ Biến Sau Lọc (<code>k = None</code>)</div>
  <div class="subtitle">Đối chiếu trực tiếp Full (277v), K=100 và Thô Rộng (190v) trên đủ 3 tháng Validation trước khi mở hai kỳ Locked Test song song</div>
  <div class="content">
    <div class="grid-3">
      <div class="card-white">
        <div class="card-kicker c-teal">VAL 05–07 PR-AUC (FULL)</div>
        <div class="hero-num c-teal">0,07935</div>
        <div class="hero-lbl">Tăng +0,00165 so với Thô Rộng (0,07770)</div>
        <div class="hero-sub">Vượt ứng viên rút gọn <code>K=100</code> (0,07834) một cách rõ ràng.</div>
      </div>
      <div class="card-peach">
        <div class="card-kicker c-orange">VAL 05–07 LIFT@1% (FULL)</div>
        <div class="hero-num c-orange">4,816×</div>
        <div class="hero-lbl">Tăng +0,140× so với Thô Rộng (4,676×)</div>
        <div class="hero-sub">Cao hơn hẳn <code>K=100</code> (4,622×); giữ trọn tín hiệu xếp hạng đỉnh.</div>
      </div>
      <div class="card-white">
        <div class="card-kicker c-dark">GIAO THỨC FIT SONG SONG</div>
        <div class="hero-num c-dark">2 Nhánh</div>
        <div class="hero-lbl">Fit riêng Test 10 (02–07) &amp; Test 11 (02–08)</div>
        <div class="hero-sub">Hai nhánh Có/Bỏ DIALOG dùng cùng lịch train, khách hàng, 5 fold và seed 42.</div>
      </div>
    </div>

    <div class="arch-wrap">
      <div class="arch-kicker">KIẾN TRÚC MÔ HÌNH CHỐT &bull; CẤU HÌNH KHÓA 328fd0e3603d311356a6 (RUN 45b6100b)</div>
      <div class="arch-flow">
        <div class="arch-box">
          <div class="arch-t" style="color:#2DD4BF;">Full Biến Sau Lọc (k=None)</div>
          <div class="arch-s">raw_* + TRX nâng cao + Tương tác</div>
        </div>
        <div style="font-size:20px;color:#2DD4BF;font-weight:800;">&rarr;</div>
        <div class="arch-box orange">
          <div class="arch-t" style="color:#FDBA74;">CatBoost Oblivious Trees (Seed 42)</div>
          <div class="arch-s">trees=400 &bull; depth=6 &bull; 5-Fold Out-of-Client &bull; lag=0</div>
        </div>
        <div style="font-size:20px;color:#2DD4BF;font-weight:800;">&rarr;</div>
        <div class="arch-box teal">
          <div class="arch-t" style="color:#99F6E4;">2 Locked Test Song Song</div>
          <div class="arch-s">Test 10: 6,83× &bull; Test 11: 8,65×</div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ==================== SLIDE 12: VALIDATION DUAL CHART ==================== -->
<section class="slide">
  <div class="kicker k-teal">Đối Chứng Toàn Diện Trên Validation (Val 05–07 &amp; Sàng Lọc Val 07)</div>
  <div class="title">TRX Nâng Cao &amp; Tương Tác Cải Thiện Rõ Rệt Cả PR-AUC Lẫn Lift@1%</div>
  <div class="subtitle">Trái: Đối chiếu 5 cấu hình 400 cây trên đủ 3 tháng Val 05–07 &nbsp;|&nbsp; Phải: Đóng góp Δ PR-AUC của từng nhóm trên Val 07</div>
  <div class="content">
    <div class="img-clean" style="height:4.35in;"><img src="{_b64(charts['val_comp'])}" alt="Validation comparison"/></div>
    <div class="banner-note">
      <span class="badge-dot" style="background:#0D9488;">&#10003;</span>
      <div><b>Kết quả xác nhận thuần Validation:</b> Tổ hợp <code>TRX nâng cao + Tương tác</code> dùng toàn bộ biến hợp lệ sau lọc (<code>k=None</code>) dẫn đầu cả <b>PR-AUC (0,07935)</b> lẫn <b>Lift@1% (4,816×)</b>, sẵn sàng mở hai kỳ Locked Test.</div>
    </div>
  </div>
</section>

<!-- ==================== SLIDE 13: LOCKED TEST SONG SONG ==================== -->
<section class="slide">
  <div class="kicker k-teal">Mục 6 &bull; Locked Test Song Song (Run 45b6100b &bull; Seed 42)</div>
  <div class="title">Hiệu Năng Mô Hình Chốt &amp; Đối Chứng Có Và Bỏ DIALOG Trên Hai Kỳ Test</div>
  <div class="subtitle">Test 10 fit snapshot 02–07/2022 &nbsp;|&nbsp; Test 11 fit riêng snapshot 02–08/2022 &nbsp;|&nbsp; CatBoost 400 cây, depth 6, 5-fold tách khách</div>
  <div class="content" style="gap:10px;">
    <div class="img-clean" style="height:2.45in;"><img src="{_b64(charts['locked_test'])}" alt="Locked Test Performance"/></div>
    {_build_locked_test_table(test_rows)}
  </div>
</section>

<!-- ==================== SLIDE 14: PAIRED BOOTSTRAP CI ==================== -->
<section class="slide">
  <div class="kicker k-teal">Kiểm Định Thống Kê &bull; Paired Client-Cluster Bootstrap (1.000 Mẫu)</div>
  <div class="title">Chốt Thắng Thô Rộng Ở Tháng 10; Bỏ DIALOG Giảm Điểm Ở Cả Hai Kỳ</div>
  <div class="subtitle">Chênh lệch tính theo mô hình thứ hai trừ mô hình thứ nhất &nbsp;|&nbsp; Màu xanh: KTC 95% &gt; 0 &nbsp;|&nbsp; Màu cam: KTC 95% &lt; 0 &nbsp;|&nbsp; Màu xám: KTC chứa 0</div>
  <div class="content">
    <div class="img-clean" style="height:3.75in;"><img src="{_b64(charts['bootstrap'])}" alt="Paired Bootstrap 95% CI"/></div>
    <div class="banner-note">
      <span class="badge-dot" style="background:#EA580C;">!</span>
      <div><b>Diễn giải thống kê trung thực:</b> <b>Mô hình chốt</b> tăng PR-AUC <b>+0,00354</b> ở tháng 10 (KTC 95% <code>[+0,00140, +0,00609]</code> &gt; 0) và <b>+0,00120</b> ở tháng 11 (chứa 0); ROC-AUC tăng có ý nghĩa ở cả 2 kỳ. <b>Bỏ DIALOG</b> trong Mô hình chốt làm giảm PR-AUC <b>−0,00573</b> &amp; <b>−0,00451</b> (cả 2 KTC &lt; 0). Các KTC của Δ Lift@1% đều chứa 0 (1 seed).</div>
    </div>
  </div>
</section>

<!-- ==================== SLIDE 15: PROTOCOL EVOLUTION & DIALOG SCOPE ==================== -->
<section class="slide">
  <div class="kicker k-teal">Đối Chiếu Ba Giao Thức &amp; Phạm Vi Giải Thích DIALOG</div>
  <div class="title">SLA Nhãn <code>lag = 0</code> &amp; Fit Riêng Theo Cutoff Đẩy Lift@1% Lên 8,65×</div>
  <div class="subtitle">So sánh Wide Rolling <code>lag=1</code> (<code>df773d1</code>), <code>lag=0</code> đóng băng (<code>9200c98</code>) và lượt Locked Test song song mới (<code>45b6100b</code>)</div>
  <div class="content">
    <div class="grid-2-side">
      <div class="img-clean" style="height:4.3in;"><img src="{_b64(charts['protocol'])}" alt="Protocol Evolution"/></div>
      <div class="stack">
        <div class="card-mint">
          <div class="card-kicker c-teal">ĐÒN BẨY VẬN HÀNH LỚN NHẤT</div>
          <div class="hero-num c-teal">+16,2% PR</div>
          <div class="hero-lbl">Từ 0,07572 (lag=1) lên 0,08796 (Song song)</div>
          <div class="hero-sub">Đảm bảo nhãn <code>lag = 0</code> + retrain thêm snapshot 08/2022 kéo <b>Lift@1%</b> từ <b>7,13× &rarr; 8,29× &rarr; 8,65×</b> và LogLoss xuống <b>0,09423</b>.</div>
        </div>
        <div class="card-peach">
          <div class="card-kicker c-orange">PHẠM VI ĐÁNH GIÁ DIALOG</div>
          <div class="hero-lbl">Cải thiện rõ trên giao dịch ghi nhận</div>
          <div class="hero-sub">Bỏ DIALOG làm giảm mạnh PR-AUC ở cả 2 kỳ test. Tuy nhiên, <b>giá trị cho khách chưa chốt tại cutoff</b> vẫn cần xác minh riêng bằng trạng thái CRM hoặc A/B test.</div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ==================== SLIDE 16: SHAP BEESWARM ==================== -->
<section class="slide">
  <div class="kicker k-teal">Giải Thích Mô Hình &bull; TreeSHAP Trên Locked OOT (2022-11)</div>
  <div class="title">SHAP: Yếu Tố Nào Liên Quan Mạnh Nhất Tới Khả Năng Mua?</div>
  <div class="subtitle">M4 lịch sử &middot; Bản tái lập trên 129 biến bảng &middot; Fold 0 &middot; Beeswarm trên mẫu 3.500 khách</div>
  <div class="content">
    <div class="grid-2-side" style="grid-template-columns:1.42fr 0.58fr;align-items:center;">
      <div class="img-clean" style="height:4.45in;"><img src="{_b64(SHAP_CHART)}" alt="SHAP Beeswarm"/></div>
      <div class="stack">
        <div class="card-mint">
          <div class="card-kicker c-teal">CÁCH ĐỌC BIỂU ĐỒ</div>
          <div class="hero-sub" style="margin-top:4px;color:#0F172A;font-size:13.4px;line-height:1.55;">
            Vị trí ngang là đóng góp SHAP.<br/>
            Bên phải 0 làm tăng log-odds mua.<br/>
            Màu thể hiện giá trị của biến.<br/>
            Điểm xám biểu thị giá trị thiếu.
          </div>
        </div>
        <div class="card-peach">
          <div class="card-kicker c-orange">PHẠM VI GIẢI THÍCH</div>
          <div class="hero-sub" style="margin-top:4px;color:#0F172A;font-size:13.4px;line-height:1.55;">
            10 biến được xếp theo trung bình |SHAP| trên fold OOT.<br/>
            Biểu đồ này giải thích M4 lịch sử; bản TreeSHAP riêng cho Wide Rolling sẽ cập nhật sau khi chạy lại trên fold 0 của cấu hình khóa mới.
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ==================== SLIDE 17: BUSINESS IMPACT & TOP 1% ==================== -->
<section class="slide">
  <div class="kicker k-teal">Tác Động Kinh Doanh &amp; Khuyến Nghị Triển Khai</div>
  <div class="title">Hiệu Quả Trên Nhóm 1% Điểm Cao Nhất (1.003 Khách Hàng / Đợt)</div>
  <div class="subtitle">Mô hình chốt Wide Rolling (TRX nâng cao + Tương tác &bull; Full sau lọc &bull; CatBoost 400 cây, depth 6, seed 42)</div>
  <div class="content" style="gap:20px;">
    <div class="grid-3">
      <div class="card-mint">
        <div class="card-kicker c-teal">TEST 10/2022 &bull; TOP 1% (1.003 KHÁCH)</div>
        <div class="hero-num c-teal">6,83×</div>
        <div class="hero-lbl">~162 người mua (16,15% chốt)</div>
        <div class="hero-sub">Gấp 6,83 lần ngẫu nhiên (2,36%); vượt Thô rộng +6 khách mua (Δ PR-AUC +0,00354, KTC &gt; 0).</div>
      </div>
      <div class="card-white">
        <div class="card-kicker c-orange">TEST 11/2022 &bull; TOP 1% (1.003 KHÁCH)</div>
        <div class="hero-num c-orange">8,65×</div>
        <div class="hero-lbl">~188 người mua (18,74% chốt)</div>
        <div class="hero-sub">Gấp 8,65 lần ngẫu nhiên (2,17%); vượt Thô rộng +9 khách mua (LogLoss 0,09423).</div>
      </div>
      <div class="card-white">
        <div class="card-kicker c-dark">TÁC ĐỘNG KHI BỎ DIALOG</div>
        <div class="hero-num c-dark">−17 khách</div>
        <div class="hero-lbl">Tháng 11 tụt từ 8,65× xuống 7,86×</div>
        <div class="hero-sub">PR-AUC giảm −0,00573 (T10) &amp; −0,00451 (T11); cả 2 KTC 95% nằm hoàn toàn dưới 0.</div>
      </div>
    </div>

    <div class="banner-note" style="padding:18px 22px;">
      <span class="badge-dot" style="background:#EA580C;">!</span>
      <div><b>Phương án triển khai linh hoạt:</b> (1) Nếu SLA nhãn đạt <code>lag = 0</code> và retrain hàng tháng: ưu tiên <b>Mô hình chốt (TRX + Tương tác, Full)</b> hoặc <b>CatBoost Thô Rộng</b> nếu cần tối giản pipeline không tính bảng tương tác; (2) Nếu hệ thống thực tế chốt nhãn trễ 1 tháng (<code>lag = 1</code>): dùng <code>CatBoost K=150 (raw + trx + interactions)</code> để bù thiếu hụt <code>prior_*</code>.</div>
    </div>
  </div>
</section>

<!-- ==================== SLIDE 17: DARK CLOSING ==================== -->
<section class="slide slide-dark-center">
  <div class="kicker k-mint">Sẵn Sàng Triển Khai &amp; Kiểm Định Nghiệp Vụ &bull; Propensity H=3 Wide Rolling</div>
  <div class="cover-title" style="font-size:34px;margin-bottom:8px;">Chốt CatBoost Wide Rolling (TRX + Tương Tác &bull; Full)<br/>Test 11: PR-AUC 0,08796 &bull; Lift@1% 8,65× &bull; ROC-AUC 0,7714</div>
  <div class="bar-orange"></div>
  <div style="font-size:16.5px;color:#CBD5E1;max-width:8.8in;line-height:1.55;">3 điều kiện Go-Live: Đảm bảo SLA nhãn <code>lag = 0</code> trước ngày 01 &bull; Retrain định kỳ theo từng cutoff tháng &bull; Đo uplift thực tế của DIALOG trên nhóm khách xác minh chưa chốt tại cutoff (CRM / A/B Test)</div>
</section>

</body></html>"""


def _find_browser() -> Path:
    for cand in EDGE_CANDIDATES:
        if cand.exists():
            return cand
    raise FileNotFoundError("Không tìm thấy Microsoft Edge hoặc Google Chrome.")


def main() -> None:
    test_rows = _load_test_rows()
    boot_rows = _load_bootstrap_rows()
    charts = _render_charts(test_rows, boot_rows)

    OUT_HTML.parent.mkdir(parents=True, exist_ok=True)
    OUT_HTML.write_text(_build_html(charts, test_rows), encoding="utf-8")

    browser = _find_browser()
    with TemporaryDirectory() as tmpdir:
        subprocess.run(
            [
                str(browser),
                "--headless=new",
                "--disable-gpu",
                "--no-sandbox",
                "--no-pdf-header-footer",
                f"--user-data-dir={tmpdir}",
                f"--print-to-pdf={OUT_PDF}",
                OUT_HTML.resolve().as_uri(),
            ],
            check=True,
        )
    print(f"Generated {OUT_HTML} and {OUT_PDF} (18 slides)")


if __name__ == "__main__":
    main()
