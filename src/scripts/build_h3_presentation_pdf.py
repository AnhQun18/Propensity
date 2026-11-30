"""Generate a minimalist, chart-first 17-slide 16:9 PDF presentation for H=3 Wide Rolling Propensity.

Preserves the exact 17-slide structure, section flow, and visual design of commit d0b48b1,
updated with the 29/11/2026 parallel Locked Test and validation results.
Zero runtime/timing slides, zero bottom footers.
"""
from __future__ import annotations

import base64
import csv
from html import escape
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = REPO_ROOT / "outputs" / "h3_wide_rolling" / "figures"
OUT_HTML = REPO_ROOT / "outputs" / "h3_propensity" / "H3_PROPENSITY_SLIDES.html"
RESULT_DIR = FIG_DIR.parent / "parallel_test"
OUT_PDF = REPO_ROOT / "H3_PROPENSITY_PRESENTATION.pdf"

EDGE_CANDIDATES = [
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
]


def _setup_mpl() -> None:
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#CBD5E1",
        "axes.grid": True,
        "grid.alpha": 0.28,
        "grid.color": "#CBD5E1",
        "figure.facecolor": "#FFFFFF",
        "axes.facecolor": "#FFFFFF",
    })


def _b64(path: Path) -> str:
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def _render_charts() -> dict[str, Path]:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    _setup_mpl()
    out: dict[str, Path] = {}

    # 1. Slide 5: DIALOG lag audit (lag=0 run, Val 07/2022)
    fig, axes = plt.subplots(1, 2, figsize=(11.4, 3.65))
    lbl = ["Đối chứng\nMSK (212v)", "Trễ DIALOG\n7 ngày (208v)", "Trễ DIALOG\n14 ngày (204v)", "Bỏ toàn bộ\nDIALOG (184v)"]
    prs = [0.07955, 0.07726, 0.07476, 0.07599]
    rocs = [0.73474, 0.73024, 0.72789, 0.72720]
    cols = ["#0D9488", "#64748B", "#64748B", "#EA580C"]
    x = np.arange(4)

    b1 = axes[0].bar(x, prs, color=cols, width=0.54)
    axes[0].set_xticks(x); axes[0].set_xticklabels(lbl, fontsize=9, color="#1E293B")
    axes[0].set_ylim(0.071, 0.0825)
    axes[0].set_title("Val 07/2022: PR-AUC theo độ trễ DIALOG", fontsize=10.8, fontweight="bold", color="#0F172A", pad=8)
    for bar, v in zip(b1, prs):
        axes[0].text(bar.get_x() + bar.get_width() / 2, v + 0.0003, f"{v:.5f}", ha="center", va="bottom", fontsize=8.8, fontweight="bold", color="#0F172A")

    b2 = axes[1].bar(x, rocs, color=cols, width=0.54)
    axes[1].set_xticks(x); axes[1].set_xticklabels(lbl, fontsize=9, color="#1E293B")
    axes[1].set_ylim(0.722, 0.7385)
    axes[1].set_title("Val 07/2022: ROC-AUC giảm đều khi lùi/bỏ DIALOG", fontsize=10.8, fontweight="bold", color="#0F172A", pad=8)
    for bar, v in zip(b2, rocs):
        axes[1].text(bar.get_x() + bar.get_width() / 2, v + 0.0004, f"{v:.5f}", ha="center", va="bottom", fontsize=8.8, fontweight="bold", color="#0F172A")

    fig.tight_layout(pad=1.5)
    p = FIG_DIR / "p17_01_dialog_audit.png"
    fig.savefig(p, dpi=180, bbox_inches="tight"); plt.close(fig)
    out["dialog"] = p

    # 2. Slide 6: Prior delay & No prior & Step3 audit (Val 07/2022)
    fig, axes = plt.subplots(1, 2, figsize=(11.4, 3.65))
    lbl = ["Đối chứng\nlag=0 (212v)", "Trễ nhãn\n1 tháng (197v)", "Bỏ toàn bộ\nprior_* (189v)", "Lịch ngắn\nstep3 (213v)"]
    prs = [0.07955, 0.07575, 0.07216, 0.07667]
    l1s = [5.36529, 4.51094, 3.99834, 4.47677]
    cols = ["#0D9488", "#EA580C", "#0E192D", "#64748B"]
    x = np.arange(4)

    b1 = axes[0].bar(x, prs, color=cols, width=0.54)
    axes[0].set_xticks(x); axes[0].set_xticklabels(lbl, fontsize=9, color="#1E293B")
    axes[0].set_ylim(0.068, 0.083)
    axes[0].set_title("Val 07/2022: PR-AUC khi trễ/bỏ prior_* & step3", fontsize=10.8, fontweight="bold", color="#0F172A", pad=8)
    for bar, v in zip(b1, prs):
        axes[0].text(bar.get_x() + bar.get_width() / 2, v + 0.00035, f"{v:.5f}", ha="center", va="bottom", fontsize=8.8, fontweight="bold", color="#0F172A")

    b2 = axes[1].bar(x, l1s, color=cols, width=0.54)
    axes[1].set_xticks(x); axes[1].set_xticklabels(lbl, fontsize=9, color="#1E293B")
    axes[1].set_ylim(3.4, 5.9)
    axes[1].set_title("Val 07/2022: Lift@1% tụt mạnh khi trễ/bỏ prior_*", fontsize=10.8, fontweight="bold", color="#0F172A", pad=8)
    for bar, v in zip(b2, l1s):
        axes[1].text(bar.get_x() + bar.get_width() / 2, v + 0.08, f"{v:.2f}×", ha="center", va="bottom", fontsize=9, fontweight="bold", color="#0F172A")

    fig.tight_layout(pad=1.5)
    p = FIG_DIR / "p17_02_prior_step3_audit.png"
    fig.savefig(p, dpi=180, bbox_inches="tight"); plt.close(fig)
    out["prior_step3"] = p

    # 3. Slide 7: Timezone MSK vs UTC, Tenure cap365, GEO (Val 07/2022)
    fig, axes = plt.subplots(1, 3, figsize=(11.6, 3.45))
    panels = [
        ("Múi giờ: MSK vs UTC", ["MSK\n(UTC+3)", "UTC\n(0h)"], [0.07955, 0.07942], ["#0D9488", "#94A3B8"], (0.076, 0.0815)),
        ("Tenure: Gốc vs cap365", ["Gốc\n(212v)", "Chặn 365d\n(212v)"], [0.07955, 0.07985], ["#0E192D", "#0D9488"], (0.076, 0.0815)),
        ("Nguồn GEO: Có vs Bỏ", ["Có GEO\n(212v)", "Bỏ GEO\n(170v)"], [0.07955, 0.07941], ["#0D9488", "#EA580C"], (0.076, 0.0815)),
    ]
    for ax, (title, xl, vals, cl, ylim) in zip(axes, panels):
        xi = np.arange(len(xl))
        bars = ax.bar(xi, vals, color=cl, width=0.5)
        ax.set_xticks(xi); ax.set_xticklabels(xl, fontsize=9, color="#1E293B")
        ax.set_ylim(*ylim)
        ax.set_title(title, fontsize=10.5, fontweight="bold", color="#0F172A", pad=8)
        for bar, v in zip(bars, vals):
            ax.text(bar.get_x() + bar.get_width() / 2, v + 0.00018, f"{v:.5f}", ha="center", va="bottom", fontsize=9, fontweight="bold", color="#0F172A")
    axes[0].set_ylabel("Val 07/2022 PR-AUC", fontsize=9.5, color="#334155")
    fig.tight_layout(pad=1.5)
    p = FIG_DIR / "p17_03_utc_tenure_geo.png"
    fig.savefig(p, dpi=180, bbox_inches="tight"); plt.close(fig)
    out["utc_geo"] = p

    # 4. Slide 8: Shuffled-label sanity check (Val 07/2022)
    fig, axes = plt.subplots(1, 2, figsize=(11.4, 3.55))
    s_lbl = ["Thật\n(MSK Ref)", "Xáo nhãn\nTrain", "Xáo nhãn\nĐánh giá"]
    s_roc = [0.73474, 0.51808, 0.50719]
    s_pr = [0.07955, 0.03372, 0.02971]
    s_col = ["#0D9488", "#94A3B8", "#EA580C"]
    x = np.arange(3)

    b1 = axes[0].bar(x, s_roc, color=s_col, width=0.5)
    axes[0].axhline(0.50, color="#EA580C", linestyle="--", linewidth=1.4, label="Ngẫu nhiên (0,50)")
    axes[0].set_xticks(x); axes[0].set_xticklabels(s_lbl, fontsize=9.5, color="#1E293B")
    axes[0].set_ylim(0.0, 0.86)
    axes[0].set_title("ROC-AUC: Thật vs Xáo Nhãn", fontsize=11, fontweight="bold", color="#0F172A", pad=8)
    axes[0].legend(fontsize=8.5, frameon=True, facecolor="#F8FAFC")
    for bar, v in zip(b1, s_roc):
        axes[0].text(bar.get_x() + bar.get_width() / 2, v + 0.02, f"{v:.4f}", ha="center", va="bottom", fontsize=9.5, fontweight="bold", color="#0F172A")

    b2 = axes[1].bar(x, s_pr, color=s_col, width=0.5)
    axes[1].axhline(0.02917, color="#EA580C", linestyle="--", linewidth=1.4, label="Tỷ lệ dương nền (0,0292)")
    axes[1].set_xticks(x); axes[1].set_xticklabels(s_lbl, fontsize=9.5, color="#1E293B")
    axes[1].set_ylim(0.0, 0.095)
    axes[1].set_title("PR-AUC: Thật vs Xáo Nhãn", fontsize=11, fontweight="bold", color="#0F172A", pad=8)
    axes[1].legend(fontsize=8.5, frameon=True, facecolor="#F8FAFC")
    for bar, v in zip(b2, s_pr):
        axes[1].text(bar.get_x() + bar.get_width() / 2, v + 0.0022, f"{v:.5f}", ha="center", va="bottom", fontsize=9.2, fontweight="bold", color="#0F172A")

    fig.tight_layout(pad=1.5)
    p = FIG_DIR / "p17_04_shuffle_sanity.png"
    fig.savefig(p, dpi=180, bbox_inches="tight"); plt.close(fig)
    out["shuffle"] = p

    # 5. Slide 12: Validation Rolling Curve across 05, 06, 07/2022
    fig, axes = plt.subplots(1, 2, figsize=(11.6, 4.0))
    ms = ["2022-05", "2022-06", "2022-07"]
    series = [
        ("Rule RFM", [4.887, 4.952, 3.759], [0.06957, 0.07154, 0.06426], ":", "#94A3B8", 1.8),
        ("LogReg (190v)", [3.690, 4.887, 4.955], [0.06352, 0.08178, 0.07628], "--", "#64748B", 1.8),
        ("LightGBM (190v)", [4.089, 3.942, 4.511], [0.07012, 0.07860, 0.07675], "--", "#14B8A6", 2.0),
        ("XGBoost (190v)", [4.155, 3.844, 4.033], [0.07069, 0.07566, 0.07238], ":", "#0F766E", 2.0),
        ("CatBoost Thô Rộng (190v)", [4.222, 5.017, 5.365], [0.07068, 0.08227, 0.07955], "-.", "#0E192D", 2.4),
        ("CatBoost Chốt K=250 (geo+trx)", [4.255, 4.692, 5.263], [0.07152, 0.08183, 0.08040], "-", "#EA580C", 2.8),
    ]
    for lbl, l1s, prs, ls, col, lw in series:
        axes[0].plot(ms, l1s, marker="o", linestyle=ls, color=col, linewidth=lw, label=lbl)
        axes[1].plot(ms, prs, marker="o", linestyle=ls, color=col, linewidth=lw, label=lbl)
    axes[0].set_title("Validation Rolling H=3: Lift@1% (K=1.003)", fontsize=11, fontweight="bold", color="#0F172A", pad=8)
    axes[0].set_ylabel("Lift@1%", fontsize=9.5, color="#334155")
    axes[1].set_title("Validation Rolling H=3: PR-AUC", fontsize=11, fontweight="bold", color="#0F172A", pad=8)
    axes[1].set_ylabel("PR-AUC", fontsize=9.5, color="#334155")
    axes[1].legend(fontsize=8.2, frameon=True, facecolor="#F8FAFC", edgecolor="#E2E8F0", loc="lower right")
    fig.tight_layout(pad=1.5)
    p = FIG_DIR / "p17_05_val_rolling.png"
    fig.savefig(p, dpi=180, bbox_inches="tight"); plt.close(fig)
    out["val_roll"] = p

    # 8. Slide 15: Permutation Importance by group (Val 07/2022, lag=0)
    fig, axes = plt.subplots(1, 2, figsize=(11.6, 3.65))
    g_lbl = ["Purchase nâng cao\n(223v · Loại)", "Tương tác nguồn\n(220v · Loại)", "TRX nâng cao\n(285v · GIỮ)", "DIALOG emb\n(310v · Loại)", "GEO nâng cao\n(229v · GIỮ)"]
    g_perm = [0.003351, 0.001585, 0.000748, 0.000621, 0.000287]
    g_dpr = [0.07828 - 0.07955, 0.07962 - 0.07955, 0.07967 - 0.07955, 0.07939 - 0.07955, 0.08030 - 0.07955]
    y = np.arange(5)

    axes[0].barh(y, g_perm, color=["#0E192D", "#64748B", "#0D9488", "#94A3B8", "#EA580C"], height=0.56)
    axes[0].set_yticks(y); axes[0].set_yticklabels(g_lbl, fontsize=8.8, color="#1E293B")
    axes[0].invert_yaxis(); axes[0].set_xlim(0, 0.0042)
    axes[0].set_title("Permutation Importance theo nhóm (Δ PR-AUC)", fontsize=10.5, fontweight="bold", color="#0F172A", pad=8)
    for yi, v in zip(y, g_perm):
        axes[0].text(v + 0.00008, yi, f"+{v:.6f}", va="center", ha="left", fontsize=8.6, fontweight="bold", color="#0F172A")

    axes[1].barh(y, g_dpr, color=["#94A3B8", "#94A3B8", "#0D9488", "#94A3B8", "#EA580C"], height=0.56)
    axes[1].axvline(0, color="#0F172A", linewidth=1.0)
    axes[1].set_yticks(y); axes[1].set_yticklabels([""] * 5)
    axes[1].invert_yaxis(); axes[1].set_xlim(-0.00165, 0.00125)
    axes[1].set_title("Độ tăng thực tế Δ PR-AUC so với Tập Thô (212v)", fontsize=10.5, fontweight="bold", color="#0F172A", pad=8)
    for yi, v in zip(y, g_dpr):
        off = 0.00005 if v >= 0 else -0.00005
        axes[1].text(v + off, yi, f"{v:+.5f}", va="center", ha="left" if v >= 0 else "right", fontsize=8.6, fontweight="bold", color="#0F172A")

    fig.tight_layout(pad=1.5)
    p = FIG_DIR / "p17_08_group_perm_lag0.png"
    fig.savefig(p, dpi=180, bbox_inches="tight"); plt.close(fig)
    out["perm"] = p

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
    padding: 50px 70px 44px 70px; position: relative; overflow: hidden;
    page-break-after: always; break-after: page;
    display: flex; flex-direction: column;
  }
  .slide:last-child { page-break-after: auto; break-after: auto; }
  .slide-dark { background: #0E192D; color: #FFFFFF; justify-content: center; padding: 72px 84px; }
  .slide-dark-center {
    background: #0E192D; color: #FFFFFF; justify-content: center; align-items: center;
    text-align: center; padding: 68px 104px;
  }
  .kicker { font-size: 13px; font-weight: 700; letter-spacing: 1.4px; text-transform: uppercase; margin-bottom: 10px; }
  .k-orange { color: #EA580C; } .k-teal { color: #0D9488; } .k-mint { color: #2DD4BF; }
  .cover-title { font-size: 46px; font-weight: 800; line-height: 1.16; color: #FFFFFF; max-width: 10.6in; margin-bottom: 20px; }
  .cover-sub { font-size: 19px; color: #94A3B8; line-height: 1.5; max-width: 9.0in; margin-bottom: 30px; }
  .bar-teal { width: 64px; height: 4px; background: #0D9488; border-radius: 2px; }
  .bar-orange { width: 56px; height: 4px; background: #EA580C; border-radius: 2px; margin: 22px auto; }
  .title { font-size: 29.5px; font-weight: 800; color: #0F172A; line-height: 1.2; margin-bottom: 7px; }
  .subtitle { font-size: 15px; color: #64748B; line-height: 1.4; margin-bottom: 20px; }
  .content { flex: 1; display: flex; flex-direction: column; justify-content: center; gap: 16px; }
  .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
  .grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
  .grid-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; }
  .grid-5 { display: grid; grid-template-columns: repeat(5, 1fr); gap: 14px; }
  .grid-2-bal { display: grid; grid-template-columns: 1.16fr 0.84fr; gap: 24px; align-items: center; }
  .card { background: #F8FAFC; border-radius: 16px; padding: 20px 22px; }
  .card-white { background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 16px; padding: 20px 22px; box-shadow: 0 4px 16px rgba(15, 23, 42, 0.04); }
  .card-mint { background: #F0FDFA; border-radius: 16px; padding: 22px 24px; }
  .card-peach { background: #FFF7ED; border-radius: 16px; padding: 22px 24px; }
  .card-dark { background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.12); border-radius: 14px; padding: 20px 22px; text-align: left; }
  .hero-num { font-size: 40px; font-weight: 800; line-height: 1.1; margin-bottom: 6px; letter-spacing: -0.5px; }
  .c-teal { color: #0D9488; } .c-orange { color: #EA580C; } .c-dark { color: #0F172A; }
  .hero-lbl { font-size: 14.8px; font-weight: 700; color: #1E293B; line-height: 1.35; }
  .hero-sub { font-size: 13.2px; color: #475569; line-height: 1.45; margin-top: 6px; }
  .banner-note {
    background: #FFFFFF; border: 1px solid #E2E8F0; border-radius: 14px;
    padding: 15px 20px; font-size: 14.2px; color: #334155; line-height: 1.45;
    box-shadow: 0 2px 10px rgba(15,23,42,0.03);
  }
  table {
    width: 100%; border-collapse: separate; border-spacing: 0; font-size: 13.4px;
    border-radius: 14px; overflow: hidden; box-shadow: 0 2px 12px rgba(15, 23, 42, 0.05);
  }
  th { background: #0E192D; color: #FFFFFF; font-weight: 600; text-align: left; padding: 10px 13px; font-size: 12.8px; }
  th.num, td.num { text-align: center; }
  td { padding: 9.5px 13px; background: #FFFFFF; border-bottom: 1px solid #F1F5F9; color: #1E293B; vertical-align: middle; }
  tr:last-child td { border-bottom: none; }
  tr.row-mint td { background: #F0FDFA; font-weight: 700; color: #0F172A; }
  tr.row-peach td { background: #FFF7ED; font-weight: 700; color: #0F172A; }
  .txt-teal { color: #0D9488; font-weight: 700; } .txt-orange { color: #EA580C; font-weight: 700; }
  code { font-family: Consolas, monospace; font-size: 12px; background: #EEF2F6; padding: 1px 5px; border-radius: 4px; color: #0F172A; }
  .hbar-wrap { background: #F8FAFC; border-radius: 16px; padding: 20px 24px; display: flex; flex-direction: column; gap: 12px; }
  .hbar-row { display: grid; grid-template-columns: 185px 1fr 76px; align-items: center; gap: 12px; }
  .hbar-lbl { font-size: 13.5px; font-weight: 600; color: #1E293B; }
  .hbar-track { height: 22px; background: #E2E8F0; border-radius: 6px; overflow: hidden; }
  .hbar-fill { height: 100%; border-radius: 6px; }
  .hbar-val { font-size: 14px; font-weight: 700; text-align: right; }
  .step-flow { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
  .step-card { flex: 1; background: #F8FAFC; border-radius: 16px; padding: 18px 14px; text-align: center; }
  .step-card.mint { background: #F0FDFA; } .step-card.peach { background: #FFF7ED; }
  .step-circle {
    width: 40px; height: 40px; border-radius: 50%; color: #FFFFFF; font-size: 15px; font-weight: 800;
    display: inline-flex; align-items: center; justify-content: center; margin-bottom: 9px;
  }
  .step-title { font-size: 14.2px; font-weight: 700; color: #0F172A; margin-bottom: 4px; }
  .step-desc { font-size: 12.4px; color: #475569; line-height: 1.4; }
  .step-arrow { font-size: 20px; font-weight: 700; color: #0D9488; }
  .tl-grid { display: grid; grid-template-columns: repeat(12, 1fr); gap: 6px; }
  .tl-box { border-radius: 10px; padding: 11px 3px; text-align: center; font-size: 11.4px; font-weight: 700; line-height: 1.3; }
  .tl-tr { background: #E2E8F0; color: #0F172A; }
  .tl-va { background: #CCFBF1; color: #115E59; }
  .tl-em { background: #FFEDD5; color: #9A3412; border: 1.5px solid #EA580C; }
  .tl-oo { background: #0D9488; color: #FFFFFF; }
  .tl-oo2 { background: #F0FDFA; color: #0D9488; border: 1.5px dashed #0D9488; }
  .img-clean { display: flex; align-items: center; justify-content: center; background: #FFFFFF; border-radius: 14px; overflow: hidden; }
  .img-clean img { max-width: 100%; max-height: 100%; object-fit: contain; display: block; }
  .pill-ok { display: inline-block; background: #CCFBF1; color: #0F766E; font-size: 11px; font-weight: 800; padding: 3px 9px; border-radius: 10px; margin-bottom: 6px; }
  .pill-warn { display: inline-block; background: #FFEDD5; color: #C2410C; font-size: 11px; font-weight: 800; padding: 3px 9px; border-radius: 10px; margin-bottom: 6px; }
  .arch-bar {
    background: #0E192D; color: #FFFFFF; border-radius: 14px; padding: 15px 22px;
    display: flex; align-items: center; justify-content: space-between; gap: 16px;
  }
"""


def _test_table(filename: str, columns: tuple[str, ...], *, bootstrap: bool = False) -> str:
    rows = []
    for month in ("2022-10", "2022-11"):
        with (RESULT_DIR / month / filename).open(encoding="utf-8", newline="") as source:
            for row in csv.DictReader(source):
                if bootstrap and row["metric"] != "PR_AUC":
                    continue
                def number(field, digits=5):
                    return f"{float(row[field]):.{digits}f}".replace(".", ",").replace("-", "−")
                if bootstrap:
                    values = [month, row["baseline"] + " → " + row["model"], number("delta"),
                              f"[{number('low')}, {number('high')}]"]
                else:
                    values = [month, row["model"], number("PR_AUC"), number("lift_1", 3) + "×",
                              number("ROC_AUC"), number("LogLoss")]
                rows.append("<tr>" + "".join(f"<td>{escape(value)}</td>" for value in values) + "</tr>")
    head = "".join(f"<th>{escape(column)}</th>" for column in columns)
    return f"<table><thead><tr>{head}</tr></thead><tbody>{''.join(rows)}</tbody></table>"


def _build_html(c: dict[str, Path]) -> str:
    return f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"/>
<title>Mô Hình Dự Đoán Xu Hướng Mua Hàng · H=3 Wide Rolling</title>
<style>{STYLE}</style></head><body>

<!-- ==================== SLIDE 1: DARK COVER ==================== -->
<section class="slide slide-dark">
  <div class="kicker k-mint">Báo Cáo Thực Nghiệm &bull; MBD-mini &bull; 29/11/2026</div>
  <div class="cover-title">Mô Hình Dự Đoán Xu Hướng Mua Hàng<br/>Horizon = 3 Tháng &bull; Rolling Snapshot = 1</div>
  <div class="cover-sub">100.224 khách hàng &bull; Kho biến rộng &amp; 5-fold tách khách &bull; SLA nhãn sẵn sàng trước ngày 01 (<code>lag = 0</code>) &bull; Khóa cấu hình trên Val 05–07/2022 và chấm hai kỳ Locked Test 10/2022 &amp; 11/2022 từ một lượt fit.</div>
  <div class="bar-teal"></div>
</section>

<!-- ==================== SLIDE 2: H=3 ZERO-LEAK DESIGN ==================== -->
<section class="slide">
  <div class="kicker k-teal">Thiết Kế Bài Toán &amp; Chống Rò Rỉ</div>
  <div class="title">Cửa Sổ Trượt H=3 (Snapshot = 1) &amp; Giữ Hai Kỳ Test Ngoài Bước Chọn Mô Hình</div>
  <div class="subtitle">Toàn bộ nhãn Validation kết thúc tại 09/2022; hai kỳ Locked Test 10/2022 và 11/2022 hoàn toàn cách ly khỏi giai đoạn chọn biến &amp; tuning.</div>
  <div class="content">
    <div class="card">
      <div class="tl-grid">
        <div class="tl-box tl-tr">02/2022<br/>Train Val</div>
        <div class="tl-box tl-tr">03/2022<br/>Train Val</div>
        <div class="tl-box tl-tr">04/2022<br/>Train Val</div>
        <div class="tl-box tl-va">05/2022<br/>Val 1 / TrT</div>
        <div class="tl-box tl-va">06/2022<br/>Val 2 / TrT</div>
        <div class="tl-box tl-va">07/2022<br/>Val 3 / TrT</div>
        <div class="tl-box tl-em">08/2022<br/>Đóng Val</div>
        <div class="tl-box tl-em">09/2022<br/>Đóng Val</div>
        <div class="tl-box tl-oo">10/2022<br/>Test 1</div>
        <div class="tl-box tl-oo">11/2022<br/>Test 2</div>
        <div class="tl-box tl-oo2">12/2022<br/>Nhãn H=3</div>
        <div class="tl-box tl-oo2">01/2023<br/>Nhãn H=3</div>
      </div>
    </div>
    <div class="grid-3">
      <div class="card-white">
        <div class="hero-lbl">Cutoff Moscow &amp; Mục tiêu H=3</div>
        <div class="hero-sub">Sự kiện lọc cứng <code>&lt; YYYY-MM-01 00:00 MSK</code> (UTC+3). Nhãn dương khi mua &ge;1 trong 4 sản phẩm trong 3 tháng tới.</div>
      </div>
      <div class="card-white">
        <div class="hero-lbl">Val 3 Tháng (<code>05, 06, 07</code>)</div>
        <div class="hero-sub"><code>05 &larr; [02]</code>, <code>06 &larr; [02..03]</code>, <code>07 &larr; [02..04]</code> (tỷ lệ nền 2,92%–3,06%). Đủ lịch sử <code>prior_*</code> để kiểm chứng trọn bộ.</div>
      </div>
      <div class="card-white">
        <div class="hero-lbl">5 Fold Theo Khách &amp; Fit Theo Tháng</div>
        <div class="hero-sub">Train <code>fold != k</code>, chấm <code>fold == k</code> (0% trùng <code>client_id</code>). Test 10 fit <code>02–07</code> và Test 11 fit riêng <code>02–08</code>.</div>
      </div>
    </div>
  </div>
</section>

<!-- ==================== SLIDE 3: WIDE RAW FEATURES ==================== -->
<section class="slide">
  <div class="kicker k-teal">Mục 1 &bull; Kho Biến Thô Nền Ban Đầu</div>
  <div class="title">190–233 Biến Thô Rộng (<code>raw_*</code>) Xoay Quanh Gì &amp; Cách Tính Chống Rò Rỉ</div>
  <div class="subtitle">Quét toàn bộ 7 cửa sổ thời gian (<code>7, 14, 30, 60, 90, 180 ngày &amp; toàn lịch sử</code>) trước cutoff Moscow trên 4 nguồn dữ liệu.</div>
  <div class="content">
    <div class="grid-4">
      <div class="card-mint">
        <span class="pill-ok">LỊCH SỬ MUA</span>
        <div class="hero-lbl"><code>raw_prior_*</code></div>
        <div class="hero-sub">Cờ từng mua, lag 1/2/3/6 tháng, số tháng mua trong 1/2/3/6/all, recency đầu/cuối cho từng sản phẩm 1–4 + số tháng đã quan sát (giữ <code>NaN</code> khi chưa quan sát).</div>
      </div>
      <div class="card-peach">
        <span class="pill-warn">HỘI THOẠI</span>
        <div class="hero-lbl"><code>raw_dialog_*</code></div>
        <div class="hero-sub">Số sự kiện, số ngày hoạt động, recency (ngày từ lần cuối) và tenure (ngày từ lần đầu) trên đủ 7 cửa sổ thời gian trước cutoff.</div>
      </div>
      <div class="card">
        <span class="pill-ok">GIAO DỊCH</span>
        <div class="hero-lbl"><code>raw_trx_*</code></div>
        <div class="hero-sub">Count, days, recency, tenure; số mã duy nhất trên 11 trường <code>src/dst/event/currency</code>; tổng/TB/max/std riêng cho <code>currency = 11</code>.</div>
      </div>
      <div class="card">
        <span class="pill-ok">VỊ TRÍ</span>
        <div class="hero-lbl"><code>raw_geo_*</code></div>
        <div class="hero-sub">Count, days, recency, tenure và độ đa dạng không gian <code>geohash_4 / 5 / 6</code> duy nhất trên đủ 7 cửa sổ (bắt đầu ghi nhận từ 12/2021).</div>
      </div>
    </div>
    <div class="banner-note">
      <b>Lọc sạch trong từng fold train:</b> Chỉ giữ các biến không hằng số, không trùng bit-hash chính xác và có độ phủ &ge;0,05% trong train &rarr; <b>190 biến</b> trung bình trên Val (<code>05–07</code>) và <b>233 biến</b> trên Test (<code>02–07</code> khi có đủ lag <code>raw_prior_*</code>).
    </div>
  </div>
</section>

<!-- ==================== SLIDE 4: BASELINES ==================== -->
<section class="slide">
  <div class="kicker k-teal">Mục 2 &bull; Đối chứng Val 05–07/2022</div>
  <div class="title">CatBoost dẫn điểm trên PR-AUC và Lift@1%</div>
  <div class="subtitle">Kết quả đối chứng của lượt Wide Rolling mới, seed 42.</div>
  <div class="content">
    <table><thead><tr><th>Mô hình</th><th>PR-AUC</th><th>Lift@1%</th></tr></thead>
    <tbody><tr><td>Rule</td><td>0,06846</td><td>4,533×</td></tr>
    <tr><td>XGBoost</td><td>0,07313</td><td>3,962×</td></tr>
    <tr class="row-mint"><td>CatBoost Thô Rộng</td><td>0,07770</td><td>4,676×</td></tr></tbody></table>
  </div>
</section>

<!-- ==================== SLIDE 5: WARNING 1 - DIALOG LEAK ==================== -->
<section class="slide">
  <div class="kicker k-orange">Lượt lịch sử 9200c98 &bull; Kiểm Chứng Cảnh Báo 1 &bull; Nguồn DIALOG</div>
  <div class="title">Độ Nhạy Khi Lùi hoặc Bỏ DIALOG (Lag 0 / 7 / 14 / Bỏ DIALOG)</div>
  <div class="subtitle">Đánh giá trên Val 07/2022 (<code>fit 02–04</code>, đối chứng 212 biến): điểm ROC-AUC giảm khi lùi hoặc bỏ DIALOG.</div>
  <div class="content">
    <div class="img-clean" style="height:3.65in;"><img src="{_b64(c['dialog'])}" alt="DIALOG audit"/></div>
    <div class="grid-2">
      <div class="card-mint">
        <div class="hero-lbl">Giá trị DIALOG nhạy với thời điểm</div>
        <div class="hero-sub"><code>ROC-AUC</code> giảm đơn điệu: <b>0,7347</b> (lag 0) &rarr; <b>0,7302</b> (7d) &rarr; <b>0,7279</b> (14d) &rarr; <b>0,7272</b> (bỏ DIALOG, mất −0,0075).</div>
      </div>
      <div class="card">
        <div class="hero-lbl">Kết quả lượt lịch sử</div>
        <div class="hero-sub">Trong lượt lịch sử, bỏ DIALOG làm giảm <b>−0,00356 PR-AUC</b> và <b>−0,55&times; Lift@1%</b>.</div>
      </div>
    </div>
  </div>
</section>

<!-- ==================== SLIDE 6: WARNING 2 - PRIOR DELAY & STEP3 ==================== -->
<section class="slide">
  <div class="kicker k-orange">Lượt lịch sử 9200c98 &bull; Kiểm Chứng Cảnh Báo 2 &bull; Độ Trễ Nhãn &amp; Overlap H=3</div>
  <div class="title">Độ Trễ Nhãn <code>prior_*</code> Tác Động Mạnh Nhất (−4,8% PR-AUC &amp; −0,85&times; Lift)</div>
  <div class="subtitle">Đối chiếu trực tiếp trên Val 07/2022 khi lùi nhãn <code>prior_*</code> 1 tháng, bỏ hẳn <code>prior_*</code> và cắt lịch train còn 1 snapshot (<code>step3</code>).</div>
  <div class="content">
    <div class="img-clean" style="height:3.65in;"><img src="{_b64(c['prior_step3'])}" alt="Prior delay and step3 audit"/></div>
    <div class="grid-2">
      <div class="card-peach">
        <div class="hero-lbl">Tổn thất lớn nếu SLA nhãn bị trễ 1 tháng</div>
        <div class="hero-sub"><code>audit_prior_delay</code> giảm từ <b>0,07955 / 5,37&times;</b> xuống <b>0,07575 / 4,51&times;</b>; bỏ hẳn <code>prior_*</code> tụt mạnh xuống <b>0,07216 / 4,00&times;</b> (−9,3% PR-AUC).</div>
      </div>
      <div class="card">
        <div class="hero-lbl">Kiểm chứng lịch ngắn <code>step3</code></div>
        <div class="hero-sub">Khi chỉ giữ 1 snapshot không gối (<code>04/2022</code>), <code>ROC-AUC</code> vẫn giữ nguyên <b>0,7353</b> nhưng <code>Lift@1%</code> giảm còn <b>4,48&times;</b> do thiếu 2/3 dữ liệu train.</div>
      </div>
    </div>
  </div>
</section>

<!-- ==================== SLIDE 7: WARNINGS 3-5 - UTC, TENURE, GEO ==================== -->
<section class="slide">
  <div class="kicker k-orange">Lượt lịch sử 9200c98 &bull; Kiểm Chứng Cảnh Báo 3–5 &bull; Múi Giờ, Tenure &amp; GEO Drift</div>
  <div class="title">Mỗi Cảnh Báo Một Biểu Đồ: An Toàn Múi Giờ &amp; Nhích Nhẹ Với <code>cap365</code></div>
  <div class="subtitle">So sánh độc lập MSK vs UTC, chặn trần tenure 365 ngày và bỏ toàn bộ GEO trên Val 07/2022 (212 biến tham chiếu).</div>
  <div class="content">
    <div class="img-clean" style="height:3.45in;"><img src="{_b64(c['utc_geo'])}" alt="UTC Tenure GEO audits"/></div>
    <div class="grid-3">
      <div class="card">
        <div class="hero-lbl">Múi giờ MSK vs UTC</div>
        <div class="hero-sub">Chênh lệch PR-AUC cực nhỏ (<b>−0,00013</b>); MSK giữ Lift@1% tốt hơn (<b>5,37&times;</b> vs 5,09&times;), không có rò rỉ biên múi giờ.</div>
      </div>
      <div class="card-mint">
        <div class="hero-lbl">Chặn trần <code>cap365</code></div>
        <div class="hero-sub">Khắc phục left-censoring TRX (01/2021) giúp tăng nhẹ PR-AUC lên <b>0,07985</b> (+0,00030) và giữ Lift@1% <b>5,33&times;</b>.</div>
      </div>
      <div class="card">
        <div class="hero-lbl">Nguồn GEO &amp; GEO Drift</div>
        <div class="hero-sub">Bỏ GEO làm giảm <b>−0,17&times;</b> Lift@1%. Độ thiếu <code>raw_geo_90_recency</code> giảm dần <b>40,1% &rarr; 36,6%</b> từ 02/2022 đến 07/2022.</div>
      </div>
    </div>
  </div>
</section>

<!-- ==================== SLIDE 8: SHUFFLED SANITY CHECK ==================== -->
<section class="slide">
  <div class="kicker k-orange">Lượt lịch sử 9200c98 &bull; Kiểm Chứng Cảnh Báo 6 &bull; Đối Chứng Âm</div>
  <div class="title">Xáo Nhãn Đưa Điểm Về Gần Mức Ngẫu Nhiên</div>
  <div class="subtitle">Xáo nhãn train và nhãn đánh giá riêng trên Val 07/2022 — cả ROC-AUC lẫn PR-AUC quay về sát mức ngẫu nhiên lý thuyết.</div>
  <div class="content">
    <div class="img-clean" style="height:3.55in;"><img src="{_b64(c['shuffle'])}" alt="Shuffled sanity check"/></div>
    <div class="banner-note">
      <b>Kết quả đối chứng:</b> Khi xáo nhãn đánh giá (<code>audit_shuffle_eval</code>), <code>ROC-AUC = 0,5072</code>, <code>PR-AUC = 0,02971</code> (trùng tỷ lệ nền <b>0,02917</b>) và <code>Lift@1% = 1,23&times;</code>. Khi xáo nhãn train, <code>ROC-AUC = 0,5181</code>, <code>PR-AUC = 0,03372</code>.
    </div>
  </div>
</section>

<section class="slide">
  <div class="kicker k-teal">Lượt hiện tại · Validation</div>
  <div class="title">TRX nâng cao và tương tác qua cổng Val 07</div>
  <div class="subtitle">Sàng lọc với 200 cây. Đối chứng đạt PR-AUC 0,07968 và Lift@1% 5,297×.</div>
  <div class="content"><table><thead><tr><th>Cấu hình</th><th>PR-AUC</th><th>Lift@1%</th><th>Quyết định</th></tr></thead><tbody><tr><td>Purchase</td><td>0,07822</td><td>5,160×</td><td>Loại</td></tr><tr><td>TRX nâng cao</td><td>0,07988</td><td>5,160×</td><td>Giữ</td></tr><tr><td>GEO nâng cao</td><td>0,07929</td><td>4,921×</td><td>Loại</td></tr><tr><td>DIALOG recency</td><td>0,07888</td><td>5,160×</td><td>Loại</td></tr><tr><td>DIALOG embedding</td><td>0,07883</td><td>5,160×</td><td>Loại</td></tr><tr><td>DIALOG PCA</td><td>0,07946</td><td>5,024×</td><td>Loại</td></tr><tr><td>Tương tác</td><td>0,08051</td><td>5,468×</td><td>Giữ</td></tr></tbody></table></div>
</section>

<section class="slide">
  <div class="kicker k-teal">Lượt hiện tại · Validation</div>
  <div class="title">K=100 và Full qua vòng sàng lọc</div>
  <div class="subtitle">Val 07 dùng CatBoost 200 cây. Ứng viên qua cổng được xác nhận với 400 cây.</div>
  <div class="content"><table><thead><tr><th>Cấu hình</th><th>PR-AUC</th><th>Lift@1%</th><th>Quyết định</th></tr></thead><tbody><tr><td>K=100</td><td>0,08039</td><td>5,331×</td><td>Qua cổng</td></tr><tr><td>K=150</td><td>0,08045</td><td>5,024×</td><td>Loại</td></tr><tr><td>K=250</td><td>0,08124</td><td>5,024×</td><td>Loại</td></tr><tr><td>Full sau lọc</td><td>0,08154</td><td>5,194×</td><td>Qua cổng</td></tr></tbody></table></div>
</section>

<section class="slide">
  <div class="kicker k-teal">Lượt hiện tại · Validation</div>
  <div class="title">Val 05–07 chọn toàn bộ biến sau lọc</div>
  <div class="subtitle">Khóa CatBoost 400 cây, depth 6, seed 42, với TRX nâng cao và tương tác.</div>
  <div class="content"><table><thead><tr><th>Cấu hình</th><th>PR-AUC</th><th>Lift@1%</th><th>Quyết định</th></tr></thead><tbody><tr><td>Thô rộng</td><td>0,07770</td><td>4,676×</td><td>Đối chứng</td></tr><tr><td>K=100</td><td>0,07834</td><td>4,622×</td><td>Ứng viên</td></tr><tr><td>Full sau lọc</td><td>0,07935</td><td>4,816×</td><td>Chốt</td></tr></tbody></table></div>
</section>

<!-- ==================== SLIDE 12: VALIDATION COMPARISON ==================== -->
<section class="slide">
  <div class="kicker k-teal">Đối chứng trên Validation 05–07/2022</div>
  <div class="title">Thêm TRX nâng cao và tương tác cải thiện điểm Val</div>
  <div class="subtitle">Cùng CatBoost 400 cây, depth 6 và seed 42.</div>
  <div class="content">
    <div class="grid-2">
      <div class="card-mint"><div class="hero-num c-teal">+0,00165</div><div class="hero-lbl">PR-AUC</div><div class="hero-sub">0,07770 → 0,07935</div></div>
      <div class="card-peach"><div class="hero-num c-orange">+0,140×</div><div class="hero-lbl">Lift@1%</div><div class="hero-sub">4,676× → 4,816×</div></div>
    </div>
    <div class="banner-note">Đối chiếu CatBoost Thô Rộng với mô hình chốt dùng toàn bộ biến hợp lệ sau lọc.</div>
  </div>
</section>

<!-- ==================== SLIDE 13: LOCKED TEST RESULTS ==================== -->
<section class="slide">
  <div class="kicker k-orange">Locked Test song song · seed 42</div>
  <div class="title">Mô hình chốt đạt PR-AUC 0,08796 ở Test 11</div>
  <div class="subtitle">CatBoost 400 cây, depth 6. Mô hình chốt thêm TRX nâng cao và tương tác, dùng toàn bộ biến sau lọc.</div>
  <div class="content">
    {_test_table("test_by_seed.csv", ("Kỳ","Mô hình","PR-AUC","Lift@1%","ROC-AUC","LogLoss"))}
    <div class="banner-note">Test 10 fit snapshot 02–07/2022. Test 11 fit riêng snapshot 02–08/2022. Hai nhánh dùng cùng khách hàng, fold và seed.</div>
  </div>
</section>

<!-- ==================== SLIDE 14: PAIRED BOOTSTRAP ==================== -->
<section class="slide">
  <div class="kicker k-orange">Locked Test · Bootstrap ghép cặp</div>
  <div class="title">Bỏ DIALOG làm giảm PR-AUC của mô hình chốt ở cả hai kỳ</div>
  <div class="subtitle">Chênh lệch là điểm mô hình thứ hai trừ mô hình thứ nhất. KTC 95% từ 1.000 lượt lấy mẫu theo khách.</div>
  <div class="content">
    {_test_table("paired_bootstrap.csv", ("Kỳ","So sánh","Δ PR-AUC","KTC 95%"), bootstrap=True)}
    <div class="banner-note">Khoảng tin cậy của chênh lệch Lift@1% đều chạm hoặc chứa 0. Kết quả dùng một seed.</div>
  </div>
</section>

<!-- ==================== SLIDE 15: MODEL EXPLANATION ==================== -->
<section class="slide">
  <div class="kicker k-teal">Giải thích mô hình &bull; Locked Test 11/2022</div>
  <div class="title">Đóng góp của DIALOG và phạm vi giải thích</div>
  <div class="subtitle">Mô hình chốt Wide Rolling, TRX nâng cao và tương tác, toàn bộ biến sau lọc.</div>
  <div class="content">
    <div class="grid-2">
      <div class="card-mint"><div class="hero-lbl">Đo theo nhóm biến</div><div class="hero-sub">Khi bỏ DIALOG và fit lại, PR-AUC giảm từ <b>0,08796</b> xuống <b>0,08345</b> trên Test 11.</div></div>
      <div class="card-peach"><div class="hero-lbl">Đo theo từng khách hàng</div><div class="hero-sub">Beeswarm TreeSHAP của Wide Rolling đang chờ tính lại trên fold 0 bằng cấu hình đã khóa và danh sách biến của lượt mới.</div></div>
    </div>
  </div>
</section>

<!-- ==================== SLIDE 16: TOP 1% ==================== -->
<section class="slide">
  <div class="kicker k-teal">Locked Test · Nhóm 1% điểm cao nhất</div>
  <div class="title">Mô hình chốt đạt Lift@1% 8,65× ở tháng 11</div>
  <div class="subtitle">Tỷ lệ mua ghi nhận trong nhóm xếp hạng cao nhất.</div>
  <div class="content">
    <div class="img-clean" style="height:2.8in;"><img src="{_b64(FIG_DIR / 'colab_cell18_fig1.png')}" alt="Xu hướng tỷ lệ mua y_any"/></div>
    <div class="grid-2">
      <div class="card-mint">
        <div class="hero-num c-teal">16,15%</div>
        <div class="hero-lbl">Test 10/2022 · Precision@1%</div>
        <div class="hero-sub">Lift 6,83× so với tỷ lệ nền 2,36%.</div>
      </div>
      <div class="card-peach">
        <div class="hero-num c-orange">18,74%</div>
        <div class="hero-lbl">Test 11/2022 · Precision@1%</div>
        <div class="hero-sub">Lift 8,65× so với tỷ lệ nền 2,17%.</div>
      </div>
    </div>
  </div>
</section>

<!-- ==================== SLIDE 17: DARK CLOSING ==================== -->
<section class="slide slide-dark-center">
  <div class="kicker k-mint">Kết luận Locked Test</div>
  <div class="cover-title" style="font-size:38px;margin-bottom:8px;">DIALOG cải thiện dự báo giao dịch ghi nhận</div>
  <div style="font-size:17px;color:#CBD5E1;max-width:8.6in;">Khi bỏ DIALOG, PR-AUC của mô hình chốt giảm 0,00573 ở tháng 10 và 0,00451 ở tháng 11. Cả hai khoảng tin cậy 95% nằm dưới 0.</div>
  <div class="bar-orange"></div>
  <div style="font-size:17px;color:#CBD5E1;max-width:8.6in;">Giá trị cho đội bán hàng cần được đo riêng trên nhóm khách xác minh được là chưa chốt tại cutoff.</div>
</section>

</body></html>"""


def _find_browser() -> Path:
    for cand in EDGE_CANDIDATES:
        if cand.exists():
            return cand
    raise FileNotFoundError("Không tìm thấy Microsoft Edge hoặc Google Chrome.")


def main() -> None:
    charts = _render_charts()
    OUT_HTML.parent.mkdir(parents=True, exist_ok=True)
    OUT_HTML.write_text(_build_html(charts), encoding="utf-8")

    browser = _find_browser()
    with TemporaryDirectory() as tmpdir:
        subprocess.run([
            str(browser),
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            f"--user-data-dir={tmpdir}",
            f"--print-to-pdf={OUT_PDF}",
            OUT_HTML.resolve().as_uri(),
        ], check=True)
    print(f"Wrote {OUT_HTML} and {OUT_PDF} (17 slides)")


if __name__ == "__main__":
    main()
