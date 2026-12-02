"""Generate a 100% Canva-safe 18-slide 16:9 PPTX presentation for H=3 Wide Rolling.

Preserves the exact 18-slide design, palette, typography, tables, and high-DPI charts of
H3_WIDE_ROLLING_PRESENTATION.pdf, using flat native PowerPoint shapes (zero drop shadows,
clean 1pt borders, native rounded rectangles, native editable tables and text) so that
importing into Canva produces crisp, fully editable slides with zero shadow/border glitches.
"""
from __future__ import annotations

import csv
from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Inches, Pt

REPO_ROOT = Path(__file__).resolve().parents[2]
FIG_DIR = REPO_ROOT / "outputs" / "h3_wide_rolling" / "figures_deck"
SHAP_CHART = REPO_ROOT / "outputs" / "h3_propensity" / "figures" / "pres_03_m4_shap_beeswarm.png"
RESULT_DIR = REPO_ROOT / "outputs" / "h3_wide_rolling" / "parallel_test"
OUT_PPTX = REPO_ROOT / "presentations" / "H3_WIDE_ROLLING_PRESENTATION_CANVA.pptx"

FONT_MAIN = "Segoe UI"

# Exact palette from H3_PROPENSITY_PRESENTATION_REVISED.pdf
NAVY = RGBColor(0x0E, 0x19, 0x2D)
TEAL = RGBColor(0x0D, 0x94, 0x88)
TEAL_LIGHT = RGBColor(0x14, 0xB8, 0xA6)
MINT_TEXT = RGBColor(0x2D, 0xD4, 0xBF)
MINT_SOFT_TEXT = RGBColor(0x99, 0xF6, 0xE4)
ORANGE = RGBColor(0xEA, 0x58, 0x0C)
ORANGE_SOFT = RGBColor(0xFD, 0xBA, 0x74)
SLATE = RGBColor(0x64, 0x74, 0x8B)
SLATE_LIGHT = RGBColor(0x94, 0xA3, 0xB8)
SLATE_DARK = RGBColor(0x47, 0x55, 0x69)
DARK_TEXT = RGBColor(0x0F, 0x17, 0x2A)
BODY_TEXT = RGBColor(0x33, 0x41, 0x55)
CARD_GRAY = RGBColor(0xF8, 0xFA, 0xFC)
CARD_MINT = RGBColor(0xF0, 0xFD, 0xFA)
CARD_PEACH = RGBColor(0xFF, 0xF7, 0xED)
PILL_MINT_BG = RGBColor(0xCC, 0xFB, 0xF1)
PILL_MINT_FG = RGBColor(0x0F, 0x76, 0x6E)
PILL_PEACH_BG = RGBColor(0xFF, 0xED, 0xD5)
PILL_PEACH_FG = RGBColor(0xC2, 0x41, 0x0C)
BORDER_LIGHT = RGBColor(0xE2, 0xE8, 0xF0)
TRACK_BG = RGBColor(0xE2, 0xE8, 0xF0)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
SUB_LIGHT = RGBColor(0xCB, 0xD5, 0xE1)
DARK_BOX_BG = RGBColor(0x18, 0x26, 0x3D)
DARK_BOX_LINE = RGBColor(0x2B, 0x3C, 0x56)
DARK_ORANGE_BG = RGBColor(0x30, 0x22, 0x24)
DARK_TEAL_BG = RGBColor(0x11, 0x2F, 0x38)


def _fmt(val: float, digits: int = 5, signed: bool = False) -> str:
    s = f"{val:+.{digits}f}" if signed else f"{val:.{digits}f}"
    return s.replace(".", ",").replace("-", "−")


def _load_test_rows() -> dict[str, dict[str, dict[str, str]]]:
    data: dict[str, dict[str, dict[str, str]]] = {}
    for m in ("2022-10", "2022-11"):
        with (RESULT_DIR / m / "test_by_seed.csv").open(encoding="utf-8", newline="") as f:
            data[m] = {r["model"]: r for r in csv.DictReader(f)}
    return data


def _no_shadow(shape) -> None:
    try:
        shape.shadow.inherit = False
    except NotImplementedError:
        pass


def _set_bg(slide, color: RGBColor) -> None:
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def _add_rect(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    fill_color: RGBColor,
    *,
    border_color: RGBColor | None = None,
    border_pt: float = 1.0,
    rounded: bool = True,
    radius: float = 0.08,
):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    sh = slide.shapes.add_shape(shape_type, Inches(left), Inches(top), Inches(width), Inches(height))
    if rounded and len(sh.adjustments) > 0:
        sh.adjustments[0] = radius
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_color
    if border_color is not None:
        sh.line.color.rgb = border_color
        sh.line.width = Pt(border_pt)
    else:
        sh.line.fill.background()
    _no_shadow(sh)
    return sh


def _add_oval(
    slide,
    left: float,
    top: float,
    size: float,
    fill_color: RGBColor,
    text: str = "",
    font_size: float = 12,
    text_color: RGBColor = WHITE,
):
    sh = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(left), Inches(top), Inches(size), Inches(size))
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_color
    sh.line.fill.background()
    _no_shadow(sh)
    if text:
        tf = sh.text_frame
        tf.word_wrap = False
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = text
        r.font.name = FONT_MAIN
        r.font.size = Pt(font_size)
        r.font.bold = True
        r.font.color.rgb = text_color
    return sh


def _add_text(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    text: str,
    *,
    size: float = 13,
    bold: bool = False,
    color: RGBColor = DARK_TEXT,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    valign: MSO_ANCHOR = MSO_ANCHOR.TOP,
    line_spacing: float | None = None,
):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.02)
    tf.margin_right = Inches(0.02)
    tf.margin_top = Inches(0.01)
    tf.margin_bottom = Inches(0.01)
    lines = text.split("\n")
    for idx, line in enumerate(lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        if line_spacing is not None:
            p.line_spacing = line_spacing
        r = p.add_run()
        r.text = line
        r.font.name = FONT_MAIN
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.color.rgb = color
    _no_shadow(tb)
    return tb


def _add_header(slide, kicker: str, title: str, subtitle: str, kicker_color: RGBColor = TEAL) -> None:
    _set_bg(slide, WHITE)
    _add_text(slide, 0.68, 0.45, 11.95, 0.28, kicker.upper(), size=10.2, bold=True, color=kicker_color)
    _add_text(slide, 0.68, 0.72, 11.95, 0.50, title, size=22.5, bold=True, color=DARK_TEXT)
    _add_text(slide, 0.68, 1.24, 11.95, 0.34, subtitle, size=11.5, bold=False, color=SLATE)


def _add_picture_fit(slide, img_path: Path, left: float, top: float, max_w: float, max_h: float) -> None:
    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = iw / ih
    box_ratio = max_w / max_h
    if ratio >= box_ratio:
        w = max_w
        h = max_w / ratio
    else:
        h = max_h
        w = max_h * ratio
    x = left + (max_w - w) / 2
    y = top + (max_h - h) / 2
    pic = slide.shapes.add_picture(str(img_path), Inches(x), Inches(y), width=Inches(w), height=Inches(h))
    _no_shadow(pic)


def _set_cell_border(cell, color_hex: str = "E2E8F0", width_emu: int = 6350) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    for edge in ("lnL", "lnR", "lnT", "lnB"):
        for old in tcPr.findall(f"{{http://schemas.openxmlformats.org/drawingml/2006/main}}{edge}"):
            tcPr.remove(old)
        ln = OxmlElement(f"a:{edge}")
        ln.set("w", str(width_emu))
        ln.set("cap", "flat")
        ln.set("cmpd", "sng")
        ln.set("algn", "ctr")
        solidFill = OxmlElement("a:solidFill")
        srgbClr = OxmlElement("a:srgbClr")
        srgbClr.set("val", color_hex)
        solidFill.append(srgbClr)
        ln.append(solidFill)
        tcPr.append(ln)


def _add_table(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    headers: list[str],
    rows: list[list[str]],
    *,
    col_widths: list[float] | None = None,
    col_aligns: list[PP_ALIGN] | None = None,
    row_fills: dict[int, RGBColor] | None = None,
    row_bold: set[int] | None = None,
    font_size: float = 10.5,
    header_size: float = 10.2,
):
    n_rows = len(rows) + 1
    n_cols = len(headers)
    tbl_shape = slide.shapes.add_table(n_rows, n_cols, Inches(left), Inches(top), Inches(width), Inches(height))
    tbl = tbl_shape.table
    tbl.first_row = False
    tbl.horz_banding = False
    _no_shadow(tbl_shape)

    if col_widths:
        for i, w in enumerate(col_widths):
            tbl.columns[i].width = Inches(w)

    for c, h_text in enumerate(headers):
        cell = tbl.cell(0, c)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.margin_left = Inches(0.10)
        cell.margin_right = Inches(0.10)
        cell.margin_top = Inches(0.06)
        cell.margin_bottom = Inches(0.06)
        _set_cell_border(cell, "0E192D", 6350)
        p = cell.text_frame.paragraphs[0]
        p.alignment = col_aligns[c] if col_aligns else PP_ALIGN.LEFT
        r = p.add_run()
        r.text = h_text
        r.font.name = FONT_MAIN
        r.font.size = Pt(header_size)
        r.font.bold = True
        r.font.color.rgb = WHITE

    row_fills = row_fills or {}
    row_bold = row_bold or set()
    for r_idx, row_data in enumerate(rows):
        bg = row_fills.get(r_idx, WHITE)
        is_b = r_idx in row_bold
        for c, val in enumerate(row_data):
            cell = tbl.cell(r_idx + 1, c)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.10)
            cell.margin_right = Inches(0.10)
            cell.margin_top = Inches(0.05)
            cell.margin_bottom = Inches(0.05)
            _set_cell_border(cell, "E2E8F0", 6350)
            p = cell.text_frame.paragraphs[0]
            p.alignment = col_aligns[c] if col_aligns else PP_ALIGN.LEFT
            r = p.add_run()
            r.text = val
            r.font.name = FONT_MAIN
            r.font.size = Pt(font_size)
            r.font.bold = is_b or (c == 0 and is_b)
            r.font.color.rgb = DARK_TEXT if is_b else BODY_TEXT
    return tbl_shape


def _add_hbar_panel(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    panel_title: str,
    items: list[tuple[str, float, str, RGBColor, bool]],
    *,
    label_w: float = 2.15,
    val_w: float = 1.65,
    footer_note: str = "",
) -> None:
    _add_rect(slide, left, top, width, height, CARD_GRAY, radius=0.06)
    _add_text(slide, left + 0.25, top + 0.18, width - 0.5, 0.30, panel_title, size=11.5, bold=True, color=DARK_TEXT)
    n = len(items)
    usable_h = height - (0.95 if footer_note else 0.72)
    step = usable_h / max(n, 1)
    track_x = left + 0.25 + label_w + 0.10
    track_w = width - 0.50 - label_w - val_w - 0.22
    bar_h = min(0.28, step * 0.52)

    for i, (lbl, pct, val_txt, col, bold_lbl) in enumerate(items):
        ry = top + 0.58 + i * step
        _add_text(
            slide, left + 0.25, ry - 0.02, label_w, bar_h + 0.06, lbl,
            size=10.5, bold=bold_lbl, color=col if bold_lbl else DARK_TEXT, valign=MSO_ANCHOR.MIDDLE,
        )
        _add_rect(slide, track_x, ry, track_w, bar_h, TRACK_BG, rounded=True, radius=0.25)
        fill_w = max(0.2, track_w * pct)
        _add_rect(slide, track_x, ry, fill_w, bar_h, col, rounded=True, radius=0.25)
        _add_text(
            slide, track_x + track_w + 0.10, ry - 0.02, val_w, bar_h + 0.06, val_txt,
            size=10.5, bold=True, color=col if bold_lbl else DARK_TEXT,
            align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE,
        )
    if footer_note:
        _add_text(slide, left + 0.25, top + height - 0.34, width - 0.5, 0.26, footer_note, size=9.5, color=SLATE)


def _add_vbars(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    bars: list[tuple[str, str, str, float, RGBColor]],
    *,
    ref_y_frac: float | None = None,
    ref_label: str = "",
) -> None:
    """bars: (top_val, inside_txt, bottom_lbl, height_frac [0..1], color)"""
    n = len(bars)
    col_w = width / n
    bar_w = min(col_w * 0.62, 1.05)
    base_y = top + height - 0.52
    max_bar_h = height - 0.92

    if ref_y_frac is not None:
        ry = base_y - max_bar_h * ref_y_frac
        ln = _add_rect(slide, left + 0.12, ry, width - 0.24, 0.02, ORANGE, rounded=False)
        _no_shadow(ln)
        if ref_label:
            _add_text(slide, left + width - 2.1, top + 0.02, 2.0, 0.24, ref_label, size=9.2, bold=True, color=ORANGE, align=PP_ALIGN.RIGHT)

    for i, (top_val, inside_txt, bot_lbl, frac, col) in enumerate(bars):
        cx = left + i * col_w + col_w / 2
        bh = max(0.35, max_bar_h * frac)
        by = base_y - bh
        _add_text(slide, cx - col_w / 2, by - 0.28, col_w, 0.24, top_val, size=10.2, bold=True, color=col if col in (TEAL, ORANGE) else DARK_TEXT, align=PP_ALIGN.CENTER)
        sh = _add_rect(slide, cx - bar_w / 2, by, bar_w, bh, col, rounded=True, radius=0.12)
        if inside_txt:
            tf = sh.text_frame
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            r = p.add_run()
            r.text = inside_txt
            r.font.name = FONT_MAIN
            r.font.size = Pt(10.2)
            r.font.bold = True
            r.font.color.rgb = WHITE
        _add_text(slide, cx - col_w / 2, base_y + 0.06, col_w, 0.44, bot_lbl, size=9.6, bold=True, color=BODY_TEXT, align=PP_ALIGN.CENTER)


def _add_banner(slide, left: float, top: float, width: float, height: float, badge: str, badge_color: RGBColor, text: str) -> None:
    _add_rect(slide, left, top, width, height, WHITE, border_color=BORDER_LIGHT, border_pt=1.0, radius=0.14)
    _add_oval(slide, left + 0.20, top + (height - 0.28) / 2, 0.28, badge_color, badge, font_size=11)
    _add_text(slide, left + 0.60, top + 0.08, width - 0.78, height - 0.16, text, size=10.6, color=BODY_TEXT, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.22)


def build_pptx() -> None:
    test_rows = _load_test_rows()
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # ==================== SLIDE 1: DARK COVER ====================
    s = prs.slides.add_slide(blank)
    _set_bg(s, NAVY)
    _add_text(s, 0.90, 2.25, 11.2, 0.30, "BÁO CÁO THỰC NGHIỆM DỮ LIỆU  •  PROPENSITY H=3 WIDE ROLLING  •  29/11/2026", size=10.5, bold=True, color=ORANGE)
    _add_text(s, 0.90, 2.62, 11.4, 1.45, "Mô Hình Dự Đoán Xu Hướng Mua Hàng\nHorizon = 3 Tháng • Kho Biến Rộng", size=36, bold=True, color=WHITE, line_spacing=1.15)
    _add_text(
        s, 0.90, 4.18, 10.6, 0.78,
        "Từ thiết kế chống rò rỉ 2 kỳ Locked Test song song (lag = 0), đối chứng Baselines, 11 kiểm chứng kỹ thuật,\nsàng lọc nhóm biến TRX + Tương tác đến kiểm định Bootstrap & Ablation DIALOG",
        size=14.5, color=SLATE_LIGHT, line_spacing=1.35,
    )
    _add_rect(s, 0.90, 5.20, 0.72, 0.055, TEAL, rounded=True, radius=0.4)

    # ==================== SLIDE 2: DESIGN & ANTI-LEAK ====================
    s = prs.slides.add_slide(blank)
    _add_header(
        s,
        "Thiết Kế Bài Toán • Chống Rò Rỉ Thời Gian",
        "Cửa Sổ Trượt H=3 (lag = 0) & Hai Kỳ Locked Test Chạy Song Song",
        "Chia 5-Fold Out-of-Client (100.224 khách hàng)  |  Lọc cứng toàn bộ lịch sử < 00:00 Moscow (UTC+3)  |  Fit riêng theo từng cutoff Test",
    )
    _add_rect(s, 0.68, 1.80, 11.97, 1.18, CARD_GRAY, radius=0.10)
    months_tl = [
        ("2022-02\nTrain", TRACK_BG, DARK_TEXT, None),
        ("2022-03\nTrain", TRACK_BG, DARK_TEXT, None),
        ("2022-04\nTrain", TRACK_BG, DARK_TEXT, None),
        ("2022-05\nVal #1", PILL_MINT_BG, PILL_MINT_FG, None),
        ("2022-06\nVal #2", PILL_MINT_BG, PILL_MINT_FG, None),
        ("2022-07\nVal #3", PILL_MINT_BG, PILL_MINT_FG, None),
        ("2022-08\nĐóng Val", PILL_PEACH_BG, PILL_PEACH_FG, ORANGE),
        ("2022-09\nĐóng Val", PILL_PEACH_BG, PILL_PEACH_FG, ORANGE),
        ("2022-10\nTEST #1", TEAL, WHITE, None),
        ("2022-11\nTEST #2", TEAL, WHITE, None),
        ("2022-12\n(H3 m+1)", CARD_MINT, TEAL, TEAL),
        ("2023-01\n(H3 m+2)", CARD_MINT, TEAL, TEAL),
    ]
    bw = 0.915
    gap = 0.06
    for i, (txt, bg, fg, bdr) in enumerate(months_tl):
        bx = 0.85 + i * (bw + gap)
        sh = _add_rect(s, bx, 1.98, bw, 0.82, bg, border_color=bdr, border_pt=1.2, rounded=True, radius=0.14)
        tf = sh.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = tf.margin_right = Inches(0.02)
        for li, line in enumerate(txt.split("\n")):
            p = tf.paragraphs[0] if li == 0 else tf.add_paragraph()
            p.alignment = PP_ALIGN.CENTER
            r = p.add_run()
            r.text = line
            r.font.name = FONT_MAIN
            r.font.size = Pt(8.6)
            r.font.bold = True
            r.font.color.rgb = fg

    _add_table(
        s, 0.68, 3.25, 11.97, 3.15,
        ["Giai đoạn", "Tháng đánh giá", "Snapshot Train", "Tỷ lệ nền H=3", "Rào chắn chống rò rỉ (LABELS_READY_NEXT_MONTH = True)"],
        [
            ["Validation (3 bước trượt)", "2022-05 → 2022-07", "[02] → [02..04]", "2,92%–3,06%", "100% nhãn train đóng xong trước eval_month; toàn bộ cửa sổ nhãn Val kết thúc tại 09/2022."],
            ["Locked Test #1 (Song song)", "2022-10 (phủ 10..12)", "02–07/2022 (6 snap)", "2,364%", "Fit riêng cho cutoff 01/10/2022; khóa cấu hình 328fd0e3 trước khi mở Test."],
            ["Locked Test #2 (Song song)", "2022-11 (phủ 11..01)", "02–08/2022 (7 snap)", "2,168%", "Fit riêng cho cutoff 01/11/2022; toàn bộ 7 tháng nhãn H=3 đã đóng tại 2022-10-31."],
        ],
        col_widths=[2.35, 1.90, 2.00, 1.35, 4.37],
        col_aligns=[PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
        row_fills={1: CARD_PEACH, 2: CARD_MINT},
        row_bold={1, 2},
        font_size=10.5,
    )

    # ==================== SLIDE 3: WIDE RAW FEATURES ====================
    s = prs.slides.add_slide(blank)
    _add_header(
        s,
        "Mục 1 • Kho Biến Thô Rộng (Wide Raw Features)",
        "190–233 Biến Thô Rộng (raw_*) Xoay Quanh Gì & Cách Tính Chống Rò Rỉ",
        "Quét đủ 7 cửa sổ thời gian (7, 14, 30, 60, 90, 180 ngày & toàn lịch sử) trước 00:00 Moscow (UTC+3)  |  Lọc sạch trong từng fold train",
    )
    _add_rect(s, 0.68, 1.80, 11.97, 1.15, CARD_GRAY, radius=0.10)
    _add_text(s, 0.92, 1.94, 11.4, 0.28, "Cấu trúc Kho Biến Thô Rộng trên 4 nguồn dữ liệu (190v TB trên Val → 212v Val 07 → 233v Test)", size=11, bold=True, color=DARK_TEXT)
    segs = [
        (4.80, NAVY, "TRX: Giao dịch (7 cửa sổ + 11 trường mã)"),
        (2.85, TEAL, "Prior: Lịch sử mua (p1..p4)"),
        (1.90, ORANGE, "DIALOG: Hội thoại"),
        (1.78, SLATE, "GEO: Vị trí"),
    ]
    sx = 0.92
    for sw, scol, stxt in segs:
        sh = _add_rect(s, sx, 2.34, sw, 0.42, scol, rounded=True, radius=0.18)
        tf = sh.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = stxt
        r.font.name = FONT_MAIN
        r.font.size = Pt(9.8)
        r.font.bold = True
        r.font.color.rgb = WHITE
        sx += sw + 0.07

    _add_table(
        s, 0.68, 3.20, 11.97, 3.55,
        ["Nhóm biến", "Xoay quanh tín hiệu gì?", "Cách tính cốt lõi (< YYYY-MM-01 00:00 MSK, lọc trong từng fold train)"],
        [
            ["1. raw_trx_*", "Tần suất, độ tươi, đa dạng mã & giá trị tiền tệ", "count, active_days, recency, tenure trên 7 cửa sổ; nunique 11 trường src/dst/event/currency; tổng/TB/max/std riêng cho currency = 11."],
            ["2. raw_prior_*", "Thói quen mua lặp & từng sản phẩm p1..p4", "Chỉ lấy nhãn 1-tháng đã đóng t ≤ s-1: cờ từng mua, lag 1/2/3/6m, số tháng mua trong 1/2/3/6/all, recency đầu/cuối cho từng SP & months_observed (giữ NaN khi chưa quan sát)."],
            ["3. raw_dialog_*", "Mức độ & độ gần tương tác tư vấn/CSKH", "Số sự kiện, số ngày hoạt động, recency (ngày từ lần cuối) & tenure (ngày từ lần đầu) trên đủ 7 cửa sổ trước cutoff."],
            ["4. raw_geo_*", "Độ phủ địa lý & tần suất mở ứng dụng", "event_count, active_days, recency, tenure và độ đa dạng geohash_4 / 5 / 6 duy nhất trên đủ 7 cửa sổ (bắt đầu từ 12/2021)."],
        ],
        col_widths=[1.95, 3.05, 6.97],
        row_fills={1: CARD_MINT, 2: CARD_PEACH},
        row_bold={1, 2},
        font_size=10.2,
    )

    # ==================== SLIDE 4: BASELINES ====================
    s = prs.slides.add_slide(blank)
    _add_header(
        s,
        "Mục 2 • Hệ Thống Baselines Trên Kho Biến Thô Rộng",
        "Thang Đo Baselines Val 05–07: CatBoost Dẫn Đầu Tuyệt Đối (0,07770 PR-AUC)",
        "Đối chứng trực tiếp trên Val 05–07/2022 (190 biến thô, Seed 42, 400 cây)  |  Kèm mốc LogReg & LightGBM từ lượt lịch sử 9200c98",
    )
    _add_hbar_panel(
        s, 0.68, 1.95, 6.45, 3.55,
        "Val 05–07/2022 PR-AUC (190 biến thô, Seed 42)",
        [
            ("Rule RFM (Lượt mới)", 0.70, "0,06846 (4,53×)", SLATE_LIGHT, False),
            ("XGBoost 400 (Lượt mới)", 0.80, "0,07313 (3,96×)", SLATE, False),
            ("LogReg L2 (9200c98)", 0.82, "0,07386 (4,51×)", SLATE_DARK, False),
            ("LightGBM (9200c98)", 0.87, "0,07516 (4,18×)", TEAL_LIGHT, False),
            ("CatBoost Thô Rộng (Mới)", 0.96, "0,07770 (4,68×)", TEAL, True),
        ],
        label_w=2.05, val_w=1.42,
    )
    _add_table(
        s, 7.38, 1.95, 5.27, 3.55,
        ["Mô hình (Val 05–07)", "PR-AUC", "Lift@1%", "ROC-AUC"],
        [
            ["Rule RFM (Mới)", "0,06846", "4,533×", "0,6461"],
            ["XGBoost (Mới)", "0,07313", "3,962×", "0,7189"],
            ["LogReg (9200c98)", "0,07386", "4,511×", "0,7048"],
            ["LightGBM (9200c98)", "0,07516", "4,181×", "0,7217"],
            ["CatBoost Thô Rộng", "0,07770", "4,676×", "0,7231"],
        ],
        col_widths=[2.12, 1.05, 1.05, 1.05],
        col_aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_fills={4: CARD_MINT},
        row_bold={4},
        font_size=10.2,
    )
    _add_rect(s, 0.68, 5.82, 5.86, 0.96, CARD_MINT, radius=0.14)
    _add_text(s, 0.92, 5.96, 5.38, 0.68, "+13,5% PR-AUC (CatBoost vs Rule)  •  +6,3% PR-AUC & +0,71× Lift (vs XGBoost)", size=11.5, bold=True, color=TEAL, valign=MSO_ANCHOR.MIDDLE)
    _add_rect(s, 6.79, 5.82, 5.86, 0.96, CARD_PEACH, radius=0.14)
    _add_text(s, 7.03, 5.96, 5.38, 0.68, "CatBoost Thô Rộng dẫn đầu cả 3 chỉ số xếp hạng (LogLoss = 0,12769) → chọn làm xương sống duy nhất.", size=11.2, bold=True, color=DARK_TEXT, valign=MSO_ANCHOR.MIDDLE)

    # ==================== SLIDE 5: AUDIT 1 - DIALOG LAG ====================
    s = prs.slides.add_slide(blank)
    _add_header(
        s,
        "Kiểm Chứng 1 / 6 (Lượt 9200c98) • Cảnh Báo Rò Rỉ DIALOG",
        "Độ Nhạy Khi Lùi Hoặc Bỏ DIALOG (Lag 0 / 7 / 14 Ngày & Bỏ Hẳn)",
        "Đối chứng trên Val 07/2022 (fit 02–04, 212 biến tham chiếu): kiểm tra tín hiệu DIALOG sát cutoff có suy giảm tự nhiên hay không",
        kicker_color=ORANGE,
    )
    _add_hbar_panel(
        s, 0.68, 2.05, 7.45, 4.30,
        "PR-AUC & Lift@1% trên Val 07/2022 theo Độ trễ cắt DIALOG",
        [
            ("Full (Lag 0 ngày)", 0.94, "0,07955 (5,37×)", NAVY, False),
            ("Cắt lùi 7 ngày", 0.82, "0,07726 (5,02×)", TEAL, True),
            ("Cắt lùi 14 ngày", 0.71, "0,07476 (4,61×)", TEAL_LIGHT, True),
            ("Bỏ hẳn DIALOG", 0.76, "0,07599 (−4,5%)", ORANGE, True),
        ],
        label_w=1.70, val_w=1.55,
        footer_note="ROC-AUC giảm đơn điệu: 0,7347 (0d) → 0,7302 (7d) → 0,7279 (14d) → 0,7272 (bỏ DIALOG).",
    )
    _add_rect(s, 8.40, 2.05, 4.25, 2.02, CARD_MINT, radius=0.08)
    _add_text(s, 8.66, 2.24, 3.75, 0.24, "TÍN HIỆU NHẠY CẬN CUTOFF", size=9.5, bold=True, color=TEAL)
    _add_text(s, 8.66, 2.50, 3.75, 0.56, "−0,00356", size=30, bold=True, color=TEAL)
    _add_text(s, 8.66, 3.12, 3.75, 0.28, "Tụt PR-AUC khi bỏ hẳn DIALOG trên Val 07", size=11, bold=True, color=DARK_TEXT)
    _add_text(s, 8.66, 3.44, 3.75, 0.46, "Lift@1% giảm từ 5,37× → 4,82× và ROC-AUC mất −0,00754.", size=10.2, color=BODY_TEXT)

    _add_rect(s, 8.40, 4.30, 4.25, 2.05, WHITE, border_color=BORDER_LIGHT, border_pt=1.0, radius=0.08)
    _add_text(s, 8.66, 4.50, 3.75, 0.24, "KIỂM ĐỊNH ĐỘC LẬP TRÊN TEST", size=9.5, bold=True, color=ORANGE)
    _add_text(s, 8.66, 4.80, 3.75, 0.30, "Chạy song song nhánh Có & Bỏ DIALOG", size=11.5, bold=True, color=DARK_TEXT)
    _add_text(s, 8.66, 5.15, 3.75, 1.00, "Do tín hiệu sát cutoff có thể phản ánh cả tư vấn lẫn quy trình chốt đơn, lượt chạy mới đo trực tiếp ablation DIALOG trên cả Test 10 & Test 11.", size=10.2, color=BODY_TEXT, line_spacing=1.28)

    # ==================== SLIDE 6: AUDIT 2 - PRIOR DELAY & STEP3 ====================
    s = prs.slides.add_slide(blank)
    _add_header(
        s,
        "Kiểm Chứng 2 / 6 (Lượt 9200c98) • Độ Trễ Nhãn prior_* & Lịch Ngắn step3",
        "Độ Trễ Nhãn prior_* Tác Động Mạnh Nhất (−4,8% PR-AUC & −0,85× Lift)",
        "Đối chứng trực tiếp trên Val 07/2022 khi trễ nhãn 1 tháng (lag = 1), bỏ hẳn prior_* và cắt còn 1 snapshot không gối (step3)",
        kicker_color=ORANGE,
    )
    _add_rect(s, 0.68, 2.05, 7.45, 4.30, CARD_GRAY, radius=0.08)
    _add_text(s, 0.94, 2.25, 6.9, 0.30, "So sánh PR-AUC & Lift@1% trên Val 07/2022", size=11.5, bold=True, color=DARK_TEXT)
    _add_vbars(
        s, 0.88, 2.75, 7.05, 3.40,
        [
            ("0,07955", "5,37×", "Đối chứng\nlag=0 (212v)", 0.94, TEAL),
            ("0,07575", "4,51×", "Trễ nhãn 1m\n(197v)", 0.72, ORANGE),
            ("0,07216", "4,00×", "Bỏ toàn bộ\nprior_* (189v)", 0.54, NAVY),
            ("0,07667", "4,48×", "1 snap step3\n(213v)", 0.77, SLATE),
        ],
    )
    _add_rect(s, 8.40, 2.05, 4.25, 2.05, CARD_PEACH, radius=0.08)
    _add_text(s, 8.66, 2.24, 3.75, 0.24, "TỔN THẤT KHI SLA NHÃN TRỄ 1 THÁNG", size=9.5, bold=True, color=ORANGE)
    _add_text(s, 8.66, 2.50, 3.75, 0.56, "−4,8% / −9,3%", size=28, bold=True, color=ORANGE)
    _add_text(s, 8.66, 3.12, 3.75, 0.28, "Mất −0,85× Lift (lag=1) và −1,37× (bỏ prior)", size=10.8, bold=True, color=DARK_TEXT)
    _add_text(s, 8.66, 3.44, 3.75, 0.50, "Chứng minh SLA nhãn đúng hạn lag = 0 là đòn bẩy quan trọng nhất của toàn hệ thống.", size=10.2, color=BODY_TEXT)

    _add_rect(s, 8.40, 4.32, 4.25, 2.03, WHITE, border_color=BORDER_LIGHT, border_pt=1.0, radius=0.08)
    _add_text(s, 8.66, 4.52, 3.75, 0.24, "KIỂM CHỨNG CỬA SỔ TRƯỢT (STEP3)", size=9.5, bold=True, color=TEAL)
    _add_text(s, 8.66, 4.82, 3.75, 0.30, "Không gối nhãn vẫn giữ ROC-AUC 0,7353", size=11.2, bold=True, color=DARK_TEXT)
    _add_text(s, 8.66, 5.18, 3.75, 0.96, "Giảm Lift xuống 4,48× chỉ do mất 2/3 dữ liệu train → xác nhận cửa sổ trượt step = 1 an toàn, không tạo lift ảo.", size=10.2, color=BODY_TEXT, line_spacing=1.28)

    # ==================== SLIDE 7: AUDITS 3, 4, 5 ====================
    s = prs.slides.add_slide(blank)
    _add_header(
        s,
        "Kiểm Chứng 3, 4 & 5 / 6 (Lượt 9200c98) • Múi Giờ, Tenure Censor & GEO Drift",
        "Mỗi Cảnh Báo Một Biểu Đồ: An Toàn Múi Giờ & Nhích Nhẹ Với cap365",
        "Đối chiếu trực tiếp PR-AUC & Lift@1% trên Val 07/2022 (212 biến tham chiếu) cho từng yếu tố nhiễu dữ liệu",
        kicker_color=ORANGE,
    )
    cards7 = [
        (
            CARD_GRAY, PILL_MINT_BG, PILL_MINT_FG, "CẢNH BÁO 3 • MÚI GIỜ", "MSK (UTC+3) vs UTC (0h)",
            [("0,07955", "5,37×", "MSK (+3h)", 0.85, TEAL), ("0,07942", "5,09×", "UTC (0h)", 0.82, SLATE_LIGHT)],
            "Lệch PR cực nhỏ (−0,00013); MSK giữ Lift@1% tốt hơn (+0,27×), không rò rỉ biên giờ.",
        ),
        (
            CARD_MINT, PILL_MINT_BG, PILL_MINT_FG, "CẢNH BÁO 4 • TENURE CENSOR", "Gốc vs Chặn trần cap365",
            [("0,07955", "5,37×", "Gốc (212v)", 0.82, SLATE), ("0,07985", "5,33×", "cap365 (212v)", 0.92, TEAL)],
            "Chặn trần 365d nhích nhẹ +0,00030 PR-AUC; khắc phục left-censoring TRX (01/2021).",
        ),
        (
            CARD_GRAY, PILL_PEACH_BG, PILL_PEACH_FG, "CẢNH BÁO 5 • GEO DRIFT", "Có GEO (212v) vs Bỏ GEO (170v)",
            [("0,07955", "5,37×", "Có GEO", 0.85, SLATE), ("0,07941", "5,19×", "Bỏ GEO", 0.81, ORANGE)],
            "Missing geo_90 giảm 40,1% → 36,6% (02→07/22); bỏ GEO giảm −0,17× Lift@1%.",
        ),
    ]
    for i, (cbg, pbg, pfg, ptxt, ctitle, bars, note) in enumerate(cards7):
        cx = 0.68 + i * 4.07
        _add_rect(s, cx, 2.05, 3.83, 4.45, cbg, radius=0.08)
        psh = _add_rect(s, cx + 0.24, 2.26, 2.25, 0.28, pbg, rounded=True, radius=0.45)
        tf = psh.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = ptxt
        r.font.name = FONT_MAIN
        r.font.size = Pt(8.5)
        r.font.bold = True
        r.font.color.rgb = pfg
        _add_text(s, cx + 0.24, 2.64, 3.35, 0.30, ctitle, size=11.5, bold=True, color=DARK_TEXT)
        _add_vbars(s, cx + 0.24, 3.05, 3.35, 2.50, bars)
        _add_text(s, cx + 0.24, 5.65, 3.35, 0.72, note, size=9.8, color=BODY_TEXT, line_spacing=1.25)

    # ==================== SLIDE 8: AUDIT 6 - SHUFFLED SANITY ====================
    s = prs.slides.add_slide(blank)
    _add_header(
        s,
        "Kiểm Định Chống Rò Rỉ Tuyệt Đối (Lượt 9200c98) • Shuffled-Label Sanity",
        "Xáo Trộn Nhãn (Shuffled Sanity): Điểm Rơi Về Gần Mức Ngẫu Nhiên",
        "Khi xáo ngẫu nhiên nhãn trên Val 07/2022, mô hình không thể học được gì: ROC-AUC rơi về 0,507 và PR-AUC khớp tỷ lệ nền 0,0292",
    )
    _add_rect(s, 0.68, 2.10, 5.85, 4.25, CARD_GRAY, radius=0.08)
    _add_text(s, 0.94, 2.30, 5.35, 0.30, "ROC-AUC: Mô hình Thật vs Xáo Nhãn (Đường chuẩn = 0,50)", size=11.2, bold=True, color=DARK_TEXT)
    _add_vbars(
        s, 0.90, 2.75, 5.40, 3.40,
        [
            ("0,7347", "Thật", "MSK Tham chiếu", 0.90, TEAL),
            ("0,5181", "", "Xáo nhãn Train", 0.56, SLATE_LIGHT),
            ("0,5072", "", "Xáo nhãn Eval", 0.53, SLATE),
        ],
        ref_y_frac=0.52, ref_label="--- Ngẫu nhiên 0,50",
    )
    _add_rect(s, 6.80, 2.10, 5.85, 4.25, CARD_MINT, radius=0.08)
    _add_text(s, 7.06, 2.30, 5.35, 0.30, "PR-AUC: Mô hình Thật vs Xáo Nhãn (Tỷ lệ nền = 0,0292)", size=11.2, bold=True, color=DARK_TEXT)
    _add_vbars(
        s, 7.02, 2.75, 5.40, 3.40,
        [
            ("0,07955", "5,37×", "MSK Tham chiếu", 0.90, TEAL),
            ("0,03372", "1,33×", "Xáo nhãn Train", 0.38, SLATE_LIGHT),
            ("0,02971", "1,23×", "Xáo nhãn Eval", 0.33, ORANGE),
        ],
        ref_y_frac=0.33, ref_label="--- Tỷ lệ nền 0,0292",
    )

    # ==================== SLIDE 9: 7-GROUP SCREENING ====================
    s = prs.slides.add_slide(blank)
    _add_header(
        s,
        "Mục 3 • Sàng Lọc 7 Nhóm Biến Nâng Cao (Lượt Song Song Mới)",
        "Chỉ TRX Nâng Cao & Tương Tác Đa Nguồn Qua Cổng Val 07/2022",
        "Sàng lọc độc lập từng nhóm bổ sung vào bộ Thô Rộng (CatBoost 200 cây, đối chứng 212 biến đạt PR-AUC 0,07968 & Lift@1% 5,297×)",
    )
    _add_table(
        s, 0.68, 2.00, 11.97, 4.55,
        ["Nhóm biến nâng cao", "Tổng biến", "Val 07 PR-AUC", "Δ PR-AUC", "Lift@1%", "ROC-AUC", "Quyết định cổng Val"],
        [
            ["1. Tương tác (interactions)", "220", "0,08051", "+0,00083", "5,468×", "0,73304", "GIỮ • QUA CỔNG"],
            ["2. TRX nâng cao (trx)", "291", "0,07988", "+0,00020", "5,160×", "0,73486", "GIỮ • QUA CỔNG"],
            ["3. DIALOG PCA (dialog_pca)", "236", "0,07946", "−0,00022", "5,024×", "0,73041", "LOẠI"],
            ["4. GEO nâng cao (geo)", "233", "0,07929", "−0,00038", "4,921×", "0,73288", "LOẠI"],
            ["5. DIALOG recency (dialog)", "217", "0,07888", "−0,00079", "5,160×", "0,73249", "LOẠI"],
            ["6. DIALOG embedding (embedding)", "310", "0,07883", "−0,00085", "5,160×", "0,73162", "LOẠI"],
            ["7. Purchase nâng cao (purchase)", "224", "0,07822", "−0,00145", "5,160×", "0,73195", "LOẠI"],
        ],
        col_widths=[3.25, 1.15, 1.55, 1.40, 1.30, 1.35, 1.97],
        col_aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_fills={0: CARD_MINT, 1: CARD_MINT, 6: CARD_PEACH},
        row_bold={0, 1},
        font_size=10.5,
    )

    # ==================== SLIDE 10: K SELECTION WORKFLOW ====================
    s = prs.slides.add_slide(blank)
    _add_header(
        s,
        "Mục 4 • Chọn Lọc Số Biến K (Val-Only Selection)",
        "Quy Trình 4 Bước Thuần Validation: K=100 & Full Qua Vòng Sàng Lọc",
        "Tuyệt đối không nhìn hai kỳ Locked Test 10/2022 & 11/2022  |  Quét K trên tổ hợp raw_* + TRX nâng cao + Tương tác",
    )
    steps10 = [
        ("01", NAVY, CARD_GRAY, "Sàng lọc 7 nhóm", "Chỉ TRX nâng cao & Tương tác vượt đối chứng Val 07."),
        ("02", TEAL, CARD_GRAY, "Quét K trên Val 07", "Thử K = 100, 150, 250, Full (200 cây); K=150 & 250 tụt Lift."),
        ("03", TEAL, CARD_GRAY, "Xác nhận Val 05–07", "Chạy 400 cây trên đủ 3 tháng Val cho K=100 và Full."),
        ("04", ORANGE, CARD_PEACH, "Khóa Full (k=None)", "Full thắng cả PR-AUC lẫn Lift@1% → khóa cấu hình 328fd0e3."),
    ]
    cw10 = 2.75
    for i, (num, ccol, bg, st, sd) in enumerate(steps10):
        cx = 0.68 + i * 3.07
        _add_rect(s, cx, 1.95, cw10, 1.72, bg, radius=0.10)
        _add_oval(s, cx + (cw10 - 0.44) / 2, 2.12, 0.44, ccol, num, font_size=11.5)
        _add_text(s, cx + 0.14, 2.66, cw10 - 0.28, 0.28, st, size=11.5, bold=True, color=DARK_TEXT, align=PP_ALIGN.CENTER)
        _add_text(s, cx + 0.14, 2.98, cw10 - 0.28, 0.58, sd, size=9.6, color=BODY_TEXT, align=PP_ALIGN.CENTER, line_spacing=1.25)
        if i < 3:
            _add_text(s, cx + cw10 + 0.02, 2.62, 0.28, 0.36, "→", size=16, bold=True, color=TEAL, align=PP_ALIGN.CENTER)

    _add_hbar_panel(
        s, 0.68, 3.92, 11.97, 2.82,
        "Kết quả Quét K trên Val 07/2022 (200 cây, đối chứng 0,07968 / 5,297×)",
        [
            ("Full sau lọc (299v)", 0.95, "0,08154 (5,19×) • Qua", TEAL, True),
            ("K = 250 biến", 0.88, "0,08124 (5,02×) • Loại", SLATE_LIGHT, False),
            ("K = 150 biến", 0.76, "0,08045 (5,02×) • Loại", SLATE_LIGHT, False),
            ("K = 100 biến", 0.74, "0,08039 (5,33×) • Qua", ORANGE, True),
        ],
        label_w=2.10, val_w=2.10,
    )

    # ==================== SLIDE 11: CONFIRMATION & FINAL ARCH ====================
    s = prs.slides.add_slide(blank)
    _add_header(
        s,
        "Mục 5 • Xác Nhận Trên Val 05–07 & Kiến Trúc Final Model",
        "Xác Nhận 400 Cây Trên Val 05–07 & Chốt Toàn Bộ Biến Sau Lọc (k = None)",
        "Đối chiếu trực tiếp Full (277v), K=100 và Thô Rộng (190v) trên đủ 3 tháng Validation trước khi mở hai kỳ Locked Test song song",
    )
    kpis11 = [
        (WHITE, BORDER_LIGHT, TEAL, "VAL 05–07 PR-AUC (FULL)", "0,07935", "Tăng +0,00165 so với Thô Rộng (0,07770)", "Vượt ứng viên rút gọn K=100 (0,07834) một cách rõ ràng."),
        (CARD_PEACH, None, ORANGE, "VAL 05–07 LIFT@1% (FULL)", "4,816×", "Tăng +0,140× so với Thô Rộng (4,676×)", "Cao hơn hẳn K=100 (4,622×); giữ trọn tín hiệu xếp hạng đỉnh."),
        (WHITE, BORDER_LIGHT, DARK_TEXT, "GIAO THỨC FIT SONG SONG", "2 Nhánh", "Fit riêng Test 10 (02–07) & Test 11 (02–08)", "Hai nhánh Có/Bỏ DIALOG dùng cùng lịch train, khách hàng, 5 fold và seed 42."),
    ]
    for i, (bg, bdr, col, ktxt, hnum, hlbl, hsub) in enumerate(kpis11):
        cx = 0.68 + i * 4.07
        _add_rect(s, cx, 2.05, 3.83, 2.35, bg, border_color=bdr, border_pt=1.0, radius=0.08)
        _add_text(s, cx + 0.26, 2.25, 3.32, 0.24, ktxt, size=9.2, bold=True, color=col)
        _add_text(s, cx + 0.26, 2.52, 3.32, 0.56, hnum, size=30, bold=True, color=col)
        _add_text(s, cx + 0.26, 3.16, 3.32, 0.34, hlbl, size=10.8, bold=True, color=DARK_TEXT)
        _add_text(s, cx + 0.26, 3.56, 3.32, 0.68, hsub, size=9.8, color=BODY_TEXT, line_spacing=1.25)

    _add_rect(s, 0.68, 4.72, 11.97, 1.85, NAVY, radius=0.08)
    _add_text(s, 0.96, 4.92, 11.4, 0.26, "KIẾN TRÚC MÔ HÌNH CHỐT  •  CẤU HÌNH KHÓA 328FD0E3603D311356A6 (RUN 45B6100B)", size=9.5, bold=True, color=MINT_TEXT)
    arch_boxes = [
        (0.96, 3.15, DARK_BOX_BG, DARK_BOX_LINE, MINT_TEXT, "Full Biến Sau Lọc (k=None)", "raw_* + TRX nâng cao + Tương tác"),
        (4.56, 4.25, DARK_ORANGE_BG, ORANGE, ORANGE_SOFT, "CatBoost Oblivious Trees (Seed 42)", "trees=400 • depth=6 • 5-Fold Out-of-Client • lag=0"),
        (9.26, 3.11, DARK_TEAL_BG, TEAL, MINT_SOFT_TEXT, "2 Locked Test Song Song", "Test 10: 6,83× • Test 11: 8,65×"),
    ]
    for bx, bw, bg, bdr, tcol, t1, t2 in arch_boxes:
        _add_rect(s, bx, 5.30, bw, 0.98, bg, border_color=bdr, border_pt=1.1, radius=0.14)
        _add_text(s, bx + 0.12, 5.44, bw - 0.24, 0.30, t1, size=11.2, bold=True, color=tcol, align=PP_ALIGN.CENTER)
        _add_text(s, bx + 0.12, 5.78, bw - 0.24, 0.34, t2, size=9.8, color=SUB_LIGHT, align=PP_ALIGN.CENTER)
    _add_text(s, 4.16, 5.56, 0.36, 0.36, "→", size=16, bold=True, color=MINT_TEXT, align=PP_ALIGN.CENTER)
    _add_text(s, 8.86, 5.56, 0.36, 0.36, "→", size=16, bold=True, color=MINT_TEXT, align=PP_ALIGN.CENTER)

    # ==================== SLIDE 12: VALIDATION DUAL CHART ====================
    s = prs.slides.add_slide(blank)
    _add_header(
        s,
        "Đối Chứng Toàn Diện Trên Validation (Val 05–07 & Sàng Lọc Val 07)",
        "TRX Nâng Cao & Tương Tác Cải Thiện Rõ Rệt Cả PR-AUC Lẫn Lift@1%",
        "Trái: Đối chiếu 5 cấu hình 400 cây trên đủ 3 tháng Val 05–07  |  Phải: Đóng góp Δ PR-AUC của từng nhóm trên Val 07",
    )
    _add_picture_fit(s, FIG_DIR / "deck_val_comparison.png", 0.68, 1.78, 11.97, 4.25)
    _add_banner(
        s, 0.68, 6.20, 11.97, 0.78, "✓", TEAL,
        "Kết quả xác nhận thuần Validation: Tổ hợp TRX nâng cao + Tương tác dùng toàn bộ biến hợp lệ sau lọc (k=None) dẫn đầu cả PR-AUC (0,07935) lẫn Lift@1% (4,816×), sẵn sàng mở hai kỳ Locked Test.",
    )

    # ==================== SLIDE 13: LOCKED TEST SONG SONG ====================
    s = prs.slides.add_slide(blank)
    _add_header(
        s,
        "Mục 6 • Locked Test Song Song (Run 45b6100b • Seed 42)",
        "Hiệu Năng Mô Hình Chốt & Đối Chứng Có Và Bỏ DIALOG Trên Hai Kỳ Test",
        "Test 10 fit snapshot 02–07/2022  |  Test 11 fit riêng snapshot 02–08/2022  |  CatBoost 400 cây, depth 6, 5-fold tách khách",
    )
    _add_picture_fit(s, FIG_DIR / "deck_locked_test.png", 0.68, 1.66, 11.97, 2.42)
    order = [
        ("Mô hình chốt", CARD_MINT, True),
        ("CatBoost thô rộng", WHITE, False),
        ("Mô hình chốt (bỏ DIALOG)", CARD_PEACH, True),
        ("CatBoost thô rộng (bỏ DIALOG)", WHITE, False),
    ]
    rows13: list[list[str]] = []
    fills13: dict[int, RGBColor] = {}
    bold13: set[int] = set()
    idx = 0
    for m in ("2022-10", "2022-11"):
        for name, bg, is_b in order:
            r = test_rows[m][name]
            rows13.append([
                m, name,
                _fmt(float(r["PR_AUC"]), 5),
                _fmt(float(r["precision_1"]) * 100, 2) + "%",
                _fmt(float(r["lift_1"]), 3) + "×",
                _fmt(float(r["ROC_AUC"]), 5),
                _fmt(float(r["LogLoss"]), 5),
            ])
            fills13[idx] = bg
            if is_b:
                bold13.add(idx)
            idx += 1
    _add_table(
        s, 0.68, 4.18, 11.97, 2.86,
        ["Kỳ", "Mô hình", "PR-AUC", "Precision@1%", "Lift@1%", "ROC-AUC", "LogLoss"],
        rows13,
        col_widths=[1.25, 3.62, 1.42, 1.48, 1.38, 1.42, 1.40],
        col_aligns=[PP_ALIGN.LEFT, PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
        row_fills=fills13,
        row_bold=bold13,
        font_size=9.4,
        header_size=9.5,
    )

    # ==================== SLIDE 14: PAIRED BOOTSTRAP CI ====================
    s = prs.slides.add_slide(blank)
    _add_header(
        s,
        "Kiểm Định Thống Kê • Paired Client-Cluster Bootstrap (1.000 Mẫu)",
        "Chốt Thắng Thô Rộng Ở Tháng 10; Bỏ DIALOG Giảm Điểm Ở Cả Hai Kỳ",
        "Chênh lệch tính theo mô hình thứ hai trừ mô hình thứ nhất  |  Màu xanh: KTC 95% > 0  |  Màu cam: KTC 95% < 0  |  Màu xám: KTC chứa 0",
    )
    _add_picture_fit(s, FIG_DIR / "deck_bootstrap_ci.png", 0.68, 1.80, 11.97, 3.92)
    _add_banner(
        s, 0.68, 5.96, 11.97, 0.96, "!", ORANGE,
        "Diễn giải thống kê trung thực: Mô hình chốt tăng PR-AUC +0,00354 ở tháng 10 (KTC 95% [+0,00140, +0,00609] > 0) và +0,00120 ở tháng 11 (chứa 0); ROC-AUC tăng có ý nghĩa ở cả 2 kỳ. Bỏ DIALOG trong Mô hình chốt làm giảm PR-AUC −0,00573 & −0,00451 (cả 2 KTC < 0). Các KTC của Δ Lift@1% đều chứa 0 (1 seed).",
    )

    # ==================== SLIDE 15: PROTOCOL EVOLUTION ====================
    s = prs.slides.add_slide(blank)
    _add_header(
        s,
        "Đối Chiếu Ba Giao Thức & Phạm Vi Giải Thích DIALOG",
        "SLA Nhãn lag = 0 & Fit Riêng Theo Cutoff Đẩy Lift@1% Lên 8,65×",
        "So sánh Wide Rolling lag=1 (df773d1), lag=0 đóng băng (9200c98) và lượt Locked Test song song mới (45b6100b)",
    )
    _add_picture_fit(s, FIG_DIR / "deck_protocol_evolution.png", 0.68, 1.95, 7.55, 4.45)

    _add_rect(s, 8.48, 2.02, 4.17, 2.15, CARD_MINT, radius=0.08)
    _add_text(s, 8.74, 2.20, 3.68, 0.24, "ĐÒN BẨY VẬN HÀNH LỚN NHẤT", size=9.2, bold=True, color=TEAL)
    _add_text(s, 8.74, 2.46, 3.68, 0.56, "+16,2% PR", size=29, bold=True, color=TEAL)
    _add_text(s, 8.74, 3.06, 3.68, 0.28, "Từ 0,07572 (lag=1) lên 0,08796 (Song song)", size=10.5, bold=True, color=DARK_TEXT)
    _add_text(s, 8.74, 3.38, 3.68, 0.70, "Đảm bảo nhãn lag = 0 + retrain thêm snapshot 08/2022 kéo Lift@1% từ 7,13× → 8,29× → 8,65× và LogLoss xuống 0,09423.", size=9.8, color=BODY_TEXT, line_spacing=1.25)

    _add_rect(s, 8.48, 4.38, 4.17, 2.02, CARD_PEACH, radius=0.08)
    _add_text(s, 8.74, 4.56, 3.68, 0.24, "PHẠM VI ĐÁNH GIÁ DIALOG", size=9.2, bold=True, color=ORANGE)
    _add_text(s, 8.74, 4.86, 3.68, 0.28, "Cải thiện rõ trên giao dịch ghi nhận", size=11.0, bold=True, color=DARK_TEXT)
    _add_text(s, 8.74, 5.20, 3.68, 1.05, "Bỏ DIALOG làm giảm mạnh PR-AUC ở cả 2 kỳ test. Tuy nhiên, giá trị cho khách chưa chốt tại cutoff vẫn cần xác minh riêng bằng trạng thái CRM hoặc A/B test.", size=9.8, color=BODY_TEXT, line_spacing=1.28)

    # ==================== SLIDE 16: SHAP BEESWARM ====================
    s = prs.slides.add_slide(blank)
    _add_header(
        s,
        "Giải Thích Mô Hình • TreeSHAP Trên Locked OOT (2022-11)",
        "SHAP: Yếu Tố Nào Liên Quan Mạnh Nhất Tới Khả Năng Mua?",
        "M4 lịch sử · Bản tái lập trên 129 biến bảng · Fold 0 · Beeswarm trên mẫu 3.500 khách",
    )
    _add_picture_fit(s, SHAP_CHART, 0.58, 1.85, 8.35, 4.70)

    _add_rect(s, 9.15, 2.15, 3.50, 1.92, CARD_MINT, radius=0.08)
    _add_text(s, 9.40, 2.34, 3.02, 0.24, "CÁCH ĐỌC BIỂU ĐỒ", size=9.5, bold=True, color=TEAL)
    _add_text(
        s, 9.40, 2.66, 3.02, 1.28,
        "Vị trí ngang là đóng góp SHAP.\nBên phải 0 làm tăng log-odds mua.\nMàu thể hiện giá trị của biến.\nĐiểm xám biểu thị giá trị thiếu.",
        size=10.4, color=DARK_TEXT, line_spacing=1.35,
    )

    _add_rect(s, 9.15, 4.30, 3.50, 2.02, CARD_PEACH, radius=0.08)
    _add_text(s, 9.40, 4.48, 3.02, 0.24, "PHẠM VI GIẢI THÍCH", size=9.5, bold=True, color=ORANGE)
    _add_text(
        s, 9.40, 4.80, 3.02, 1.38,
        "10 biến được xếp theo trung bình |SHAP| trên fold OOT.\nBiểu đồ này giải thích M4 lịch sử; bản TreeSHAP riêng cho Wide Rolling sẽ cập nhật sau khi chạy lại trên fold 0 của cấu hình khóa mới.",
        size=10.0, color=DARK_TEXT, line_spacing=1.32,
    )

    # ==================== SLIDE 17: BUSINESS IMPACT ====================
    s = prs.slides.add_slide(blank)
    _add_header(
        s,
        "Tác Động Kinh Doanh & Khuyến Nghị Triển Khai",
        "Hiệu Quả Trên Nhóm 1% Điểm Cao Nhất (1.003 Khách Hàng / Đợt)",
        "Mô hình chốt Wide Rolling (TRX nâng cao + Tương tác • Full sau lọc • CatBoost 400 cây, depth 6, seed 42)",
    )
    kpis17 = [
        (CARD_MINT, None, TEAL, "TEST 10/2022 • TOP 1% (1.003 KHÁCH)", "6,83×", "~162 người mua (16,15% chốt)", "Gấp 6,83 lần ngẫu nhiên (2,36%); vượt Thô rộng +6 khách mua (Δ PR-AUC +0,00354, KTC > 0)."),
        (WHITE, BORDER_LIGHT, ORANGE, "TEST 11/2022 • TOP 1% (1.003 KHÁCH)", "8,65×", "~188 người mua (18,74% chốt)", "Gấp 8,65 lần ngẫu nhiên (2,17%); vượt Thô rộng +9 khách mua (LogLoss 0,09423)."),
        (WHITE, BORDER_LIGHT, DARK_TEXT, "TÁC ĐỘNG KHI BỎ DIALOG", "−17 khách", "Tháng 11 tụt từ 8,65× xuống 7,86×", "PR-AUC giảm −0,00573 (T10) & −0,00451 (T11); cả 2 KTC 95% nằm hoàn toàn dưới 0."),
    ]
    for i, (bg, bdr, col, ktxt, hnum, hlbl, hsub) in enumerate(kpis17):
        cx = 0.68 + i * 4.07
        _add_rect(s, cx, 2.35, 3.83, 2.45, bg, border_color=bdr, border_pt=1.0, radius=0.08)
        _add_text(s, cx + 0.26, 2.56, 3.32, 0.24, ktxt, size=9.0, bold=True, color=col)
        _add_text(s, cx + 0.26, 2.84, 3.32, 0.56, hnum, size=31, bold=True, color=col)
        _add_text(s, cx + 0.26, 3.48, 3.32, 0.30, hlbl, size=11.0, bold=True, color=DARK_TEXT)
        _add_text(s, cx + 0.26, 3.84, 3.32, 0.78, hsub, size=9.8, color=BODY_TEXT, line_spacing=1.25)

    _add_banner(
        s, 0.68, 5.20, 11.97, 1.05, "!", ORANGE,
        "Phương án triển khai linh hoạt: (1) Nếu SLA nhãn đạt lag = 0 và retrain hàng tháng: ưu tiên Mô hình chốt (TRX + Tương tác, Full) hoặc CatBoost Thô Rộng nếu cần tối giản pipeline không tính bảng tương tác; (2) Nếu hệ thống thực tế chốt nhãn trễ 1 tháng (lag = 1): dùng CatBoost K=150 (raw + trx + interactions) để bù thiếu hụt prior_*.",
    )

    # ==================== SLIDE 18: DARK CLOSING ====================
    s = prs.slides.add_slide(blank)
    _set_bg(s, NAVY)
    _add_text(s, 1.10, 2.25, 11.13, 0.30, "SẴN SÀNG TRIỂN KHAI & KIỂM ĐỊNH NGHIỆP VỤ  •  PROPENSITY H=3 WIDE ROLLING", size=10.5, bold=True, color=MINT_TEXT, align=PP_ALIGN.CENTER)
    _add_text(
        s, 0.90, 2.66, 11.53, 1.25,
        "Chốt CatBoost Wide Rolling (TRX + Tương Tác • Full)\nTest 11: PR-AUC 0,08796 • Lift@1% 8,65× • ROC-AUC 0,7714",
        size=27, bold=True, color=WHITE, align=PP_ALIGN.CENTER, line_spacing=1.22,
    )
    _add_rect(s, (13.333 - 0.68) / 2, 4.10, 0.68, 0.055, ORANGE, rounded=True, radius=0.4)
    _add_text(
        s, 1.35, 4.42, 10.63, 0.90,
        "3 điều kiện Go-Live: Đảm bảo SLA nhãn lag = 0 trước ngày 01 • Retrain định kỳ theo từng cutoff tháng • Đo uplift thực tế của DIALOG trên nhóm khách xác minh chưa chốt tại cutoff (CRM / A/B Test)",
        size=13.5, color=SUB_LIGHT, align=PP_ALIGN.CENTER, line_spacing=1.42,
    )

    prs.save(str(OUT_PPTX))
    print(f"Generated {OUT_PPTX} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build_pptx()
