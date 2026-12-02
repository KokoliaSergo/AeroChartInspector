import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls


def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)


def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)


def set_table_borders(table, color="CBD5E1", sz="4", val="single"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="none"/>'
        f'<w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="none"/>'
        f'<w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def format_cell(cell, text, bold=False, color="1E293B", size=9.0, align=WD_ALIGN_PARAGRAPH.LEFT, bg_color=None):
    if bg_color:
        set_cell_background(cell, bg_color)
    set_cell_margins(cell, top=90, bottom=90, left=130, right=130)
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    run.font.name = "Arial"
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor(int(color[:2], 16), int(color[2:4], 16), int(color[4:], 16))


def add_callout_box(doc, text, title=None, border_color="0284C7", bg_color="F0F9FF"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.8)
    set_cell_background(cell, bg_color)
    set_cell_margins(cell, top=130, bottom=130, left=190, right=150)

    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="none"/>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{border_color}"/>'
        f'<w:bottom w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)

    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    if title:
        rt = p.add_run(f"{title}\n")
        rt.font.name = "Arial"
        rt.font.size = Pt(10.0)
        rt.font.bold = True
        rt.font.color.rgb = RGBColor(int(border_color[:2], 16), int(border_color[2:4], 16), int(border_color[4:], 16))
    rb = p.add_run(text)
    rb.font.name = "Arial"
    rb.font.size = Pt(9.5)
    rb.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(0)
    p_sp.paragraph_format.space_after = Pt(4)


def add_module_heading(doc, text):
    h = doc.add_heading(text, level=1)
    h.paragraph_format.space_before = Pt(14)
    h.paragraph_format.space_after = Pt(6)
    for r in h.runs:
        r.font.name = "Arial"
        r.font.size = Pt(14.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    return h


def add_sub_heading(doc, text):
    h = doc.add_heading(text, level=2)
    h.paragraph_format.space_before = Pt(10)
    h.paragraph_format.space_after = Pt(4)
    for r in h.runs:
        r.font.name = "Arial"
        r.font.size = Pt(11.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x03, 0x69, 0xA1)
    return h


def add_body_p(doc, text, space_after=5):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run(text)
    r.font.name = "Arial"
    r.font.size = Pt(9.5)
    r.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
    return p


def add_bullet(doc, bold_lead, body_text, lead_color="0F172A"):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    if bold_lead:
        rl = p.add_run(bold_lead)
        rl.font.name = "Arial"
        rl.font.size = Pt(9.5)
        rl.font.bold = True
        rl.font.color.rgb = RGBColor(int(lead_color[:2], 16), int(lead_color[2:4], 16), int(lead_color[4:], 16))
    rb = p.add_run(body_text)
    rb.font.name = "Arial"
    rb.font.size = Pt(9.5)
    rb.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
    return p


def add_step(doc, step_num: str, body_text: str):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.2)
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    rs = p.add_run(f"{step_num} ")
    rs.font.name = "Arial"
    rs.font.size = Pt(9.5)
    rs.font.bold = True
    rs.font.color.rgb = RGBColor(0x02, 0x84, 0xC7)
    rb = p.add_run(body_text)
    rb.font.name = "Arial"
    rb.font.size = Pt(9.5)
    rb.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
    return p


def add_screenshot(doc, img_path: str, width_in: float, caption: str = None):
    if not os.path.exists(img_path):
        return
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(5)
    p_img.paragraph_format.space_after = Pt(2 if caption else 6)
    p_img.add_run().add_picture(img_path, width=Inches(width_in))
    if caption:
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(0)
        p_cap.paragraph_format.space_after = Pt(6)
        rc = p_cap.add_run(caption)
        rc.font.name = "Arial"
        rc.font.size = Pt(8.5)
        rc.font.italic = True
        rc.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)


def build_training_document():
    doc = docx.Document()

    imgs_new = r"C:\Users\User\.gemini\antigravity\brain\46a6891d-368a-4bfd-9fab-7f8f386ecc9d\scratch\new_screenshots"
    imgs_old = r"C:\Users\User\.gemini\antigravity\brain\46a6891d-368a-4bfd-9fab-7f8f386ecc9d\scratch\manual_imgs"

    for s in doc.sections:
        s.top_margin = Inches(0.75)
        s.bottom_margin = Inches(0.75)
        s.left_margin = Inches(0.85)
        s.right_margin = Inches(0.85)

        hp = s.header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hr = hp.add_run("AEROCHART INSPECTOR v1.1  |  USER TRAINING GUIDE & COMPETENCY ASSESSMENT")
        hr.font.name = "Arial"
        hr.font.size = Pt(8.0)
        hr.font.bold = True
        hr.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

        fp = s.footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.LEFT
        fr = fp.add_run("AIS / Aeronautical Chart Quality Control Training Curriculum  |  Prepared by Sergo Kokolia")
        fr.font.name = "Arial"
        fr.font.size = Pt(8.0)
        fr.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    # Eyebrow & Title
    p_eye = doc.add_paragraph()
    p_eye.paragraph_format.space_after = Pt(2)
    re = p_eye.add_run("AEROCHART INSPECTOR v1.1  |  USER TRAINING CURRICULUM")
    re.font.name = "Arial"
    re.font.size = Pt(9.5)
    re.font.bold = True
    re.font.color.rgb = RGBColor(0x02, 0x84, 0xC7)

    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_after = Pt(4)
    rt = p_title.add_run("Application User Training Guide & Competency Quiz")
    rt.font.name = "Arial"
    rt.font.size = Pt(22.0)
    rt.font.bold = True
    rt.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(12)
    rs = p_sub.add_run("Hands-On Operational Training for Aeronautical Chart Quality Controllers, Cartographers & AIS Specialists")
    rs.font.name = "Arial"
    rs.font.size = Pt(11.0)
    rs.font.italic = True
    rs.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    # Course Metadata Table
    meta = doc.add_table(rows=5, cols=2)
    meta.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta.autofit = False
    set_table_borders(meta, "CBD5E1", "6")
    meta_rows = [
        ("Software Version Covered:", "AeroChart Inspector — Version 1.1 (Windows Standalone Release)"),
        ("Target Trainees:", "AIS Quality Controllers, Aeronautical Cartographers, Procedure Designers, Safety Reviewers"),
        ("Estimated Training Duration:", "90 Minutes (60 min Guided Hands-On Walkthrough + 30 min Practical Drills & Assessment Quiz)"),
        ("Prerequisites:", "Familiarity with ICAO Annex 4/15 aeronautical chart plates (IAC, SID, STAR, VAC, Enroute) in PDF format"),
        ("Competency Assessment:", "10-Question Final Quiz (Passing Score: 8 / 10 or 80%)"),
    ]
    for idx, (k, v) in enumerate(meta_rows):
        row = meta.rows[idx]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width, c1.width = Inches(2.2), Inches(4.6)
        bg = "F8FAFC" if idx % 2 == 0 else "FFFFFF"
        format_cell(c0, k, bold=True, color="334155", size=9.0, bg_color=bg)
        format_cell(c1, v, bold=(idx == 0), color="0F172A", size=9.0, bg_color=bg)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # =========================================================================
    # MODULE 1: TRAINING OBJECTIVES & WORKSPACE ORIENTATION
    # =========================================================================
    add_module_heading(doc, "Module 1: Training Objectives & Workspace Orientation")
    add_body_p(
        doc,
        "AeroChart Inspector streamlines the visual comparison of newly drafted aeronautical chart revisions (Updated chart) "
        "against previously published baseline charts (Old chart). Traditional side-by-side paper or dual-monitor reviews suffer "
        "from visual change blindness. By superimposing both editions with transparency, optical flicker, and precision alignment, "
        "inspectors achieve rapid, repeatable defect containment prior to AIRAC publication."
    )

    add_sub_heading(doc, "1.1 Learning Outcomes")
    add_bullet(doc, "Batch Chart Ingestion & Mapping: ", "Upload PDF chart batches and link Updated/Old chart pairs cleanly.")
    add_bullet(doc, "Precision Alignment & Inspection: ", "Use Drag Mode, micro-rotation (↺ -1°, ↻ +1°, ⟳ 90°), Overlay Balance, Flicker Mode, Zoom, Middle-Mouse Panning, and Dark View.")
    add_bullet(doc, "Structured Markup & Independent Callouts: ", "Distinguish between Red Discrepancy Highlights, Green Verification Marks, movable Chart Notes (NT-xxx), and Error Markers (ERR-xxx).")
    add_bullet(doc, "Severity Classification & Reporting: ", "Classify findings across 19 categories and 4 severity tiers, and export audit-ready multi-page PDF validation reports.")

    add_sub_heading(doc, "1.2 The Five-Tab Workspace & Color-Coding Conventions")
    add_body_p(
        doc,
        "The interface consists of five top-level tabs arranged in logical operational sequence: Import, Chart Comparison, "
        "Errors, Report, and Contact. Hovering over any button or control for 2 seconds reveals a uniform high-contrast "
        "light-grey tooltip with black text."
    )

    conv_tbl = doc.add_table(rows=5, cols=3)
    conv_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    conv_tbl.autofit = False
    set_table_borders(conv_tbl, "CBD5E1", "6")
    for c_i, htxt in enumerate(["UI Color Indicator", "Meaning Across Application", "Common Controls"]):
        cell = conv_tbl.rows[0].cells[c_i]
        cell.width = [Inches(1.5), Inches(2.8), Inches(2.5)][c_i]
        format_cell(cell, htxt, bold=True, color="FFFFFF", size=8.5, bg_color="0F172A", align=WD_ALIGN_PARAGRAPH.CENTER)
    conv_data = [
        ("Blue (#0284C7)", "Primary action, active Drag/Note selection, or evidence export.", "Upload Updated PDFs, Load Charts, Add Error, Save Annotated Chart to Report, Add Note (active)"),
        ("Green (#10B981)", "Ready state, positive verification, active Flicker, or final report compilation.", "Link Selected Pair, Drag Mode (OFF), Start Flicker (running), Mark (active), Generate PDF Report"),
        ("Red (#EF4444)", "Discrepancy highlight, error pinning, deletion, or session reset.", "Draw (active), Record Error (active), Clear, Remove Error, Remove Note, Reset Session"),
        ("Amber / Yellow (#F59E0B)", "Flicker standby/paused state, edit action, or yellow note callout.", "Start Flicker (idle/paused), Edit Selected Mapping, Edit Selected Error, Chart Note boxes"),
    ]
    for r_i, row_vals in enumerate(conv_data, start=1):
        bg = "F8FAFC" if r_i % 2 == 1 else "FFFFFF"
        for c_i, val in enumerate(row_vals):
            cell = conv_tbl.rows[r_i].cells[c_i]
            cell.width = [Inches(1.5), Inches(2.8), Inches(2.5)][c_i]
            format_cell(cell, val, bold=(c_i == 0), color="1E293B", size=8.5, bg_color=bg)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # =========================================================================
    # MODULE 2: BATCH IMPORT & CHART PAIRING
    # =========================================================================
    add_module_heading(doc, "Module 2: Batch Ingestion & Chart Pairing (Import Tab)")
    add_screenshot(doc, os.path.join(imgs_new, "import_tab_window.png"), 6.1, "Figure 2.1 — Import Tab workspace showing batch PDF upload boxes and pairing controls.")

    add_step(doc, "Step 1:", "Click Upload Updated PDFs (blue button) and select all revised aeronautical chart PDFs for your inspection batch.")
    add_step(doc, "Step 2:", "Click Upload Old PDFs (slate button) and select the corresponding previous baseline PDF charts.")
    add_step(doc, "Step 3:", "In Chart Mapping Configuration, select an Updated chart and its matching Old chart from the dropdowns and click Link Selected Pair.")
    add_step(doc, "Step 4:", "If a pair needs adjustment, select it in the Active Mappings List and click Edit Selected Mapping to reassign its baseline Old chart, or Remove Selected Mapping to unlink it.")
    add_step(doc, "Step 5:", "Double-click any linked pair in the Active Mappings List to automatically load both charts, switch to the Chart Comparison tab, and register the Updated chart in the Report tab's Checked Charts list.")

    add_callout_box(
        doc,
        "Open AeroChart Inspector, upload two sample charts from the 'Sample charts' folder (one Updated and one Old PDF), "
        "link them as a pair, test Edit Selected Mapping, and double-click the active mapping row to launch the Comparison tab.",
        title="HANDS-ON DRILL 1  |  BATCH IMPORT & AUTO-LAUNCH",
        border_color="10B981",
        bg_color="ECFDF5",
    )

    # =========================================================================
    # MODULE 3: VISUAL ALIGNMENT, FLICKER & NAVIGATION
    # =========================================================================
    add_module_heading(doc, "Module 3: Spatial Alignment, Flicker & Navigation (Chart Comparison Tab)")
    add_screenshot(doc, os.path.join(imgs_old, "rId9.png"), 6.3, "Figure 3.1 — Chart Comparison four-section toolbar, sub-toolbar slider, Zoom controls, and Dark View button.")

    add_sub_heading(doc, "3.1 Loading & Resetting Charts")
    add_body_p(
        doc,
        "Alternatively to the Import tab, use Browse... (Updated chart) and Browse... (Old chart) directly at the top of the "
        "Chart Comparison tab, then click Load Charts. If the Updated chart was previously linked in Import, its Old chart loads "
        "automatically. Click Reset Session to clear the current canvas while retaining previously logged findings in the Errors tab."
    )

    add_sub_heading(doc, "3.2 Aligning Offsets & Angular Skew")
    add_bullet(doc, "Drag Mode: OFF / ON: ", "Click to activate (button turns Blue). Left-click and drag on the canvas to shift the Old chart's X/Y position; Right-click and drag to smoothly rotate the Old chart.")
    add_bullet(doc, "Precision Rotation Buttons (↺ -1°, ↻ +1°, ⟳ 90°): ", "Fine-tune angular differences in 1-degree increments or 90-degree jumps while watching the live Angle: X.X° readout. Relative offsets remain locked during zoom and flicker cycles.")
    add_bullet(doc, "Reset Alignment: ", "Located directly beside Drag Mode. Snaps the Old chart back to origin (0, 0) and 0.0°.")

    add_sub_heading(doc, "3.3 Stroboscopic Flicker, Layer Isolation & Sub-Toolbar")
    add_screenshot(doc, os.path.join(imgs_old, "rId11.png"), 6.1, "Figure 3.2 — Stretched edge-to-edge sub-toolbar with Overlay Balance, Zoom, and Dark View toggle.")
    add_bullet(doc, "Overlay Balance Slider: ", "Blends alpha transparency smoothly between Updated (0%) and Old (100%) charts.")
    add_bullet(doc, "Start Flicker / Pause Flicker & Interval: ", "Select switching speed (0.2s to 3.0s) and click Start Flicker (button turns Green). Flickering triggers human motion-detection pathways so altered symbols, frequencies, or coordinates visibly flash. Starting flicker automatically disables Drag Mode.")
    add_bullet(doc, "Show Updated / Show Old: ", "Pauses flicker immediately and displays 100% of a single chart to confirm exact differences.")
    add_bullet(doc, "Zoom, Scroll & Middle-Mouse Panning: ", "Zoom between 25% and 500% using -, +, Fit, or the mouse wheel. Press and drag the middle mouse button (scroll wheel) to pan across the canvas in any active tool mode.")
    add_bullet(doc, "Dark View Toggle: ", "Switches the chart background, scroll area, and right-click context menus to Dark Slate (#1E293B / #0F172A) for low-light rooms, while adapting floating panel icons and preserving readable light-grey tooltips.")

    add_sub_heading(doc, "3.4 Floating Overlay Control Panel (Quick-Access Strip)")
    add_body_p(
        doc,
        "Positioned along the left edge of the chart viewport, this 8-button vertical strip (solid blue borders with drop-shadow "
        "elevation) lets you switch tools without moving your cursor to the top toolbar. From top to bottom, the icons are: "
        "1) Drag Mode, 2) Rotate 90°, 3) Drawing Mode (Red), 4) Mark Mode (Green), 5) Clear Drawings (immediately after Mark), "
        "6) Add Note, 7) Record Error, and 8) Save Annotated Chart."
    )

    add_callout_box(
        doc,
        "With two charts loaded, turn Drag Mode: ON and shift/rotate the Old chart slightly, then turn Drag Mode: OFF. "
        "Start Flicker at 0.5s, zoom to 200%, pan around the chart perimeter using the middle mouse button, and toggle Dark View.",
        title="HANDS-ON DRILL 2  |  ALIGNMENT, FLICKER & MIDDLE-MOUSE PANNING",
        border_color="10B981",
        bg_color="ECFDF5",
    )

    # =========================================================================
    # MODULE 4: MARKUP TOOLS, GREEN VERIFICATION & INDEPENDENT CALLOUTS
    # =========================================================================
    add_module_heading(doc, "Module 4: Discrepancy Markup, Verification Marks & Movable Callouts")
    add_screenshot(doc, os.path.join(imgs_new, "draw_mark_clear.png"), 2.9, "Figure 4.1 — Right upper toolbar: Draw, Mark, and Clear.")

    add_sub_heading(doc, "4.1 Draw (Red Highlights) vs. Mark (Green Verification Lines)")
    add_bullet(doc, "Draw (Red Discrepancy Strokes): ", "Click Draw (fills solid red) and drag to circle or point at discrepancies. Red highlights ARE captured in report evidence screenshots.", lead_color="DC2626")
    add_bullet(doc, "Mark (Green Verification Highlighter): ", "Click Mark (fills solid green) and drag thick transparent green strokes over areas you have already checked and confirmed correct. Green marks are strictly a personal tracking aid and are EXCLUDED from saved report screenshots.", lead_color="059669")

    add_sub_heading(doc, "4.2 Selective Stroke Removal (Clear Dialog)")
    add_body_p(
        doc,
        "Clicking the red Clear button (top-right or floating strip) opens the Clear / Remove Drawings & Marks dialog. "
        "Selecting any Red Highlight #N or Green Mark #N highlights that exact stroke on the chart with a sky-blue halo so "
        "you never delete the wrong stroke. Click Remove Selected for single strokes or Clear All to wipe all drawings/marks "
        "while strictly preserving Chart Notes and Error Markers."
    )
    add_screenshot(doc, os.path.join(imgs_new, "clear_dialog.png"), 3.0, "Figure 4.2 — Selective Clear / Remove Drawings & Marks dialog.")

    add_sub_heading(doc, "4.3 Independent Pin & Callout Movement (Notes & Errors)")
    add_screenshot(doc, os.path.join(imgs_new, "error_note_block.png"), 3.6, "Figure 4.3 — Center-Right toolbar grouping Record/Remove Error and Add/Remove Note.")
    add_bullet(doc, "Placing Notes & Error Markers: ", "Click Add Note (solid blue) and click the chart to place a blue target pin + yellow callout box (NT-xxx). Click Record Error (solid red) and click the chart to log a discrepancy and pin a red crosshair pin + crimson ⚠️ ERR-xxx badge.")
    add_bullet(doc, "Independent Circle & Text Box Dragging: ", "Both Chart Notes and Error Markers consist of two independently movable components—the coordinate circle pin and the callout box / badge. Drag the circle pin to refine the exact point of interest, or drag the text box / badge into open whitespace so nearby navigational data is never covered. The dashed connecting leader line tracks automatically between them.")
    add_bullet(doc, "In-Place Editing & Removal: ", "Double-click or right-click any note or error marker to edit or delete it. Use Remove Error or Remove Note (button text stays static) to remove selected items or choose from a list.")
    add_bullet(doc, "Saving Evidence Snapshots: ", "Click Save Annotated Chart to Report (or floating floppy icon) to capture a clean screenshot of ONLY the Updated chart, red highlights, notes, and error markers (ignoring Old chart, transparency, and green marks).")

    add_callout_box(
        doc,
        "Draw one Red highlight and one Green verification mark. Open Clear, select the Green Mark to observe its blue halo, "
        "and click Cancel. Then place an Add Note (NT-001) and a Record Error (ERR-001), drag the text box away from its circle pin "
        "to confirm independent movement, and click Save Annotated Chart to Report.",
        title="HANDS-ON DRILL 3  |  MARKUP, SELECTIVE CLEAR & INDEPENDENT CALLOUT DRAG",
        border_color="10B981",
        bg_color="ECFDF5",
    )

    # =========================================================================
    # MODULE 5: STRUCTURED DISCREPANCY LOGGING (ERRORS TAB)
    # =========================================================================
    add_module_heading(doc, "Module 5: Structured Discrepancy Logging & Severity Grading (Errors Tab)")
    add_screenshot(doc, os.path.join(imgs_new, "errors_tab_window.png"), 6.1, "Figure 5.1 — Errors Tab displaying recorded discrepancies, chart notes (NT-001), and Severity Guide.")

    add_sub_heading(doc, "5.1 Error Logging Dialog & 19 Aeronautical Categories")
    add_screenshot(doc, os.path.join(imgs_old, "rId13.png"), 3.1, "Figure 5.2 — Record New Error dialog showing pre-filled ID, Affected chart dropdown, and Severity tooltip.")
    add_bullet(doc, "Sequential Collision-Free IDs: ", "IDs (ERR-001, ERR-002... and NT-001...) increment cleanly and never skip numbers if a dialog is cancelled.")
    add_bullet(doc, "19 Domain Categories: ", "Covers Text, Altitude, Frequency, Navaid, Course / Bearing, Distance, Speed, Procedure, Route, Waypoint, Runway, Aerodrome, Obstacle, Terrain, Symbol, Geometry / Position, Missing Information, Formatting / Presentation, and Other.")
    add_bullet(doc, "Affected chart Dropdown: ", "Pre-populated with the currently loaded Updated chart filename plus 'Old chart' and 'Both' (or type any custom name).")
    add_bullet(doc, "Synchronized Table Controls: ", "Click any column header to sort by ID, Type, Severity, Chart, or Description. Editing or deleting a row (including Chart Notes listed with Type/Severity = N/A) updates the chart canvas automatically.")

    add_sub_heading(doc, "5.2 Using the Severity Guide (4-Tier Risk Model)")
    add_body_p(doc, "Hover over the ⓘ Severity Guide button, the table Severity column header, or the Severity label inside the dialog to review Aviation QC definitions:")
    sev_tbl = doc.add_table(rows=5, cols=3)
    sev_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    sev_tbl.autofit = False
    set_table_borders(sev_tbl, "CBD5E1", "6")
    for c_i, htxt in enumerate(["Severity", "Aviation Impact Criteria", "Example"]):
        cell = sev_tbl.rows[0].cells[c_i]
        cell.width = [Inches(1.1), Inches(3.5), Inches(2.2)][c_i]
        format_cell(cell, htxt, bold=True, color="FFFFFF", size=8.5, bg_color="0F172A", align=WD_ALIGN_PARAGRAPH.CENTER)
    sev_rows = [
        ("Critical", "Direct impact on flight safety, terrain/obstacle clearance, or navigation integrity. Must be fixed before release.", "Wrong DA/MDA, missing obstacle, wrong ILS frequency."),
        ("Major", "Operational defect affecting procedure navigation or usability without immediate collision hazard.", "Misspelled waypoint fix, erroneous turn direction profile."),
        ("Minor", "Non-safety cosmetic, typography, or minor drafting standard inconsistency.", "Overlapping non-critical label, minor font size variance."),
        ("Observation", "Informational comment, cartographic note, or quality recommendation for future AIRAC cycles.", "Suggestion to adjust symbol halo contrast over terrain."),
    ]
    for r_i, rv in enumerate(sev_rows, start=1):
        bg = "FEF2F2" if r_i == 1 else ("FFFBEB" if r_i == 2 else ("F8FAFC" if r_i == 3 else "FFFFFF"))
        clr = "991B1B" if r_i == 1 else ("D97706" if r_i == 2 else ("0284C7" if r_i == 3 else "475569"))
        for c_i, val in enumerate(rv):
            cell = sev_tbl.rows[r_i].cells[c_i]
            cell.width = [Inches(1.1), Inches(3.5), Inches(2.2)][c_i]
            format_cell(cell, val, bold=(c_i == 0), color=clr if c_i == 0 else "1E293B", size=8.5, bg_color=bg)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # =========================================================================
    # MODULE 6: REPORT COMPILATION, DIRECTORY ACCESS & CONTACT TAB
    # =========================================================================
    add_module_heading(doc, "Module 6: Audit Report Generation & Support Channels (Report & Contact Tabs)")
    add_screenshot(doc, os.path.join(imgs_new, "report_tab_window.png"), 6.1, "Figure 6.1 — Report Tab showing QC metadata, Checked Charts, Visual Evidence queue, and Summary metrics.")

    add_step(doc, "Step 1 (Metadata):", "Enter Name and Surname (mandatory), select Validation Date via Select Date... (Monday-first calendar in DD-MM-YYYY format), and enter Log Sheet Number(s).")
    add_step(doc, "Step 2 (Charts & Evidence):", "Verify List of Checked Charts (auto-populated when loading Updated charts; adjustable via Add Chart(s)... / Remove Selected Chart). In Captured Visual Evidence, double-click or click Preview Selected Evidence to inspect screenshots, or Remove Selected Evidence to discard duplicates.")
    add_step(doc, "Step 3 (Generate & Open Folder):", "Click Generate PDF Report (bottom green button). The default filename follows LogSheetNumber_NameSurname.pdf. After export completes, the confirmation pop-up displays 'Validation report successfully generated:' with a clickable folder link and an Open Folder button to launch the saved folder directly in File Explorer.")

    add_sub_heading(doc, "6.1 Contact Tab (Overview & Developer Support)")
    add_screenshot(doc, os.path.join(imgs_new, "contact_tab_window.png"), 6.1, "Figure 6.2 — Contact Tab displaying application summary and developer support links.")
    add_body_p(
        doc,
        "The 5th tab (Contact) provides an operational summary of AeroChart Inspector alongside direct clickable links for technical "
        "assistance and improvement feedback: Sergo Kokolia — E-mail (kokolia.sergo@gmail.com), WhatsApp/Viber ((+995) 577142314), "
        "GitHub (https://github.com/KokoliaSergo), and LinkedIn (https://www.linkedin.com/in/sergo-kokolia-b3573187)."
    )

    # =========================================================================
    # MODULE 7: QUICK BEST PRACTICES CHECKLIST
    # =========================================================================
    add_module_heading(doc, "Module 7: Operational Best Practices Checklist")
    add_bullet(doc, "DO Align First, Flicker Second: ", "Always calibrate border/grid shifts in Drag Mode before running Start Flicker so stationary line work doesn't strobe falsely.")
    add_bullet(doc, "DO Use Green Marks for Coverage Tracking: ", "Use Mark to shade verified chart boxes; rest assured green highlights are never exported into CAD corrective screenshots.")
    add_bullet(doc, "DO Separate Pins from Text Boxes: ", "Keep target circle pins anchored on exact coordinates while dragging callout text boxes into clean whitespace.")
    add_bullet(doc, "DON'T Confuse Notes with Errors: ", "Use Record Error for discrepancies requiring corrective action; use Add Note (NT-xxx) for reviewer context/observations.")
    add_bullet(doc, "DO Preview Evidence Before Exporting: ", "Check thumbnails in Captured Visual Evidence to confirm every red highlight and error badge is legible prior to Generate PDF Report.")

    # =========================================================================
    # MODULE 8: 10-QUESTION USER COMPETENCY QUIZ
    # =========================================================================
    doc.add_page_break()
    add_module_heading(doc, "Module 8: AeroChart Inspector v1.1 — User Competency Quiz (10 Questions)")
    add_body_p(
        doc,
        "Instructions: Read each question carefully and select the single best answer (A, B, C, or D). "
        "Trainees must achieve at least 8 out of 10 (80%) to qualify for operational chart verification sign-off.",
        space_after=8,
    )

    quiz_questions = [
        (
            "1. On the Import tab, what happens when you double-click a linked chart pair in the Active Mappings List?",
            [
                "A) The pair is deleted from the Active Mappings List.",
                "B) Both the Updated and Old PDFs are automatically loaded, the view switches to Chart Comparison, and the Updated chart is added to Checked Charts.",
                "C) A PDF Validation Report is immediately exported for that pair.",
                "D) Only the Updated chart opens in the default Windows PDF viewer.",
            ],
        ),
        (
            "2. When Drag Mode: ON is active on the Chart Comparison tab, which mouse controls pan and rotate the Old chart?",
            [
                "A) Left-click drag rotates the Old chart; Right-click drag pans it.",
                "B) Scroll wheel pans vertically; Shift + click rotates the chart.",
                "C) Left-click drag shifts (pans) the Old chart position; Right-click drag rotates it dynamically.",
                "D) Middle-click drag rotates the Old chart; Left-click drag draws red highlights.",
            ],
        ),
        (
            "3. What occurs automatically when you click Start Flicker while Drag Mode is active?",
            [
                "A) Drag Mode automatically turns OFF, the flicker button turns green, and charts alternate at the selected Interval.",
                "B) All previously placed drawings and notes are erased from the canvas.",
                "C) Both charts are locked at 50% opacity without alternating.",
                "D) The application switches automatically to the Errors tab.",
            ],
        ),
        (
            "4. What is the key functional difference between the Draw tool (red lines) and the Mark tool (green lines)?",
            [
                "A) Draw lines cannot be removed with Clear, whereas Mark lines disappear after 10 seconds.",
                "B) Draw highlights discrepancies and IS included in saved report evidence screenshots; Mark tracks verified areas and is EXCLUDED from saved report screenshots.",
                "C) Mark lines automatically log a Critical error in the Errors tab.",
                "D) Draw works only in Dark View, whereas Mark works only in Light View.",
            ],
        ),
        (
            "5. If you click Clear and then select Clear All inside the 'Clear / Remove Drawings & Marks' dialog, what happens to your Chart Notes (NT-xxx) and Error Markers (ERR-xxx)?",
            [
                "A) Everything on the canvas—including notes, errors, and drawings—is permanently deleted.",
                "B) Only Chart Notes are deleted while drawings remain.",
                "C) All freehand Red Highlights and Green Marks are removed, while Chart Notes and Error Markers are strictly preserved.",
                "D) Notes and Errors are converted into Red Highlight strokes.",
            ],
        ),
        (
            "6. After placing a Note or Error Marker on the chart, its text box overlaps an important procedure altitude. How should you resolve this?",
            [
                "A) Delete the item and re-place it far away from the feature.",
                "B) Click and drag the text box / badge independently into clear whitespace; the target circle pin stays on the exact coordinate and the dashed leader line remains connected.",
                "C) Rotate the entire Updated chart by 90°.",
                "D) Edit the Description text to make the box disappear.",
            ],
        ),
        (
            "7. How can you delete a single pinned Error Marker (e.g., ERR-002) directly while working inside the Chart Comparison tab?",
            [
                "A) Click Reset Session to wipe the workspace.",
                "B) Click Clear and select Remove Selected.",
                "C) Select the error marker (or click Remove Error directly) in the Center-Right toolbar, or right-click the marker and choose Delete Error.",
                "D) Click Fit to reset the zoom level.",
            ],
        ),
        (
            "8. You discover a missing obstacle that violates minimum terrain clearance on an Instrument Approach Chart. Which severity level must be assigned, and where can you inspect severity definitions in the Errors tab?",
            [
                "A) Minor — defined under the Contact tab.",
                "B) Observation — defined inside Reset Alignment.",
                "C) Major — defined only in the PDF report footer.",
                "D) Critical — defined by hovering over or clicking the ⓘ Severity Guide button (or Severity column header).",
            ],
        ),
        (
            "9. What filename convention is pre-filled when clicking Generate PDF Report, and how does the completion pop-up help you locate the saved PDF?",
            [
                "A) UpdatedChartName_Report.pdf; no confirmation pop-up appears.",
                "B) LogSheetNumber_NameSurname.pdf; the confirmation pop-up shows a clickable folder link and an 'Open Folder' button.",
                "C) Date_Severity_Errors.pdf; the pop-up automatically emails the file.",
                "D) AeroChart_Report_01.pdf; the application closes immediately after saving.",
            ],
        ),
        (
            "10. Which statement accurately describes button tooltips and canvas panning in AeroChart Inspector v1.1?",
            [
                "A) Tooltips appear instantaneously (0 seconds) with black backgrounds in Dark View, and panning requires switching to Drag Mode.",
                "B) Tooltips have a 2-second hover delay with unified light-grey/black styling in both Light and Dark View, and pressing the middle mouse button (scroll wheel) pans zoomed charts in any mode.",
                "C) Tooltips only work on floating panel buttons, and Dark View disables tooltips completely.",
                "D) Panning zoomed charts is only possible by clicking Save Annotated Chart to Report.",
            ],
        ),
    ]

    for q_title, opts in quiz_questions:
        pq = doc.add_paragraph()
        pq.paragraph_format.space_before = Pt(6)
        pq.paragraph_format.space_after = Pt(2)
        pq.paragraph_format.keep_with_next = True
        rq = pq.add_run(q_title)
        rq.font.name = "Arial"
        rq.font.size = Pt(9.5)
        rq.font.bold = True
        rq.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

        for opt in opts:
            po = doc.add_paragraph()
            po.paragraph_format.left_indent = Inches(0.28)
            po.paragraph_format.space_before = Pt(0)
            po.paragraph_format.space_after = Pt(1.5)
            ro = po.add_run(opt)
            ro.font.name = "Arial"
            ro.font.size = Pt(9.0)
            ro.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

    # =========================================================================
    # INSTRUCTOR ANSWER KEY (NEW PAGE)
    # =========================================================================
    doc.add_page_break()
    add_module_heading(doc, "Instructor Reference: Quiz Answer Key & Rationale")
    add_body_p(doc, "Detachable scoring key for Quality Control trainers and evaluators (Passing Score: 8 / 10).", space_after=6)

    ans_tbl = doc.add_table(rows=11, cols=3)
    ans_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    ans_tbl.autofit = False
    set_table_borders(ans_tbl, "CBD5E1", "6")
    for c_i, htxt in enumerate(["Question", "Correct Answer", "Operational Rationale"]):
        cell = ans_tbl.rows[0].cells[c_i]
        cell.width = [Inches(0.9), Inches(1.1), Inches(4.8)][c_i]
        format_cell(cell, htxt, bold=True, color="FFFFFF", size=8.5, bg_color="0F172A", align=WD_ALIGN_PARAGRAPH.CENTER)

    answers = [
        ("Q1", "B", "Double-clicking an Active Mapping entry loads both PDFs, switches to Chart Comparison, and registers the Updated chart in Checked Charts."),
        ("Q2", "C", "When Drag Mode is ON (blue), Left-click drag shifts X/Y spatial offset and Right-click drag rotates the Old chart relative to the Updated chart."),
        ("Q3", "A", "Start Flicker disables Drag Mode automatically, turns green while active, and alternates visibility at the chosen Interval (0.2s–3.0s)."),
        ("Q4", "B", "Red Draw strokes mark defects for report evidence; Green Mark strokes assist inspector coverage tracking and are excluded from saved report screenshots."),
        ("Q5", "C", "The Clear dialog strictly manages freehand Red Highlights and Green Marks while preserving all Chart Notes and Discrepancy Error markers."),
        ("Q6", "B", "Notes and Error Markers allow independent dragging of the pin circle and the callout box/badge while keeping the dashed leader line attached."),
        ("Q7", "C", "Remove Error (in the Center-Right toolbar) or the right-click context menu deletes an error marker from both the canvas and Errors log."),
        ("Q8", "D", "Safety-critical hazards (terrain/obstacle clearance, DA/MDA) must be graded Critical; criteria are shown via ⓘ Severity Guide and tooltips."),
        ("Q9", "B", "PDF exports default to LogSheetNumber_NameSurname.pdf, and completion shows a confirmation pop-up with a clickable folder link and Open Folder button."),
        ("Q10", "B", "Tooltips across all controls use a 2-second hover delay with compact light-grey/black contrast; middle-mouse drag pans zoomed charts in any mode."),
    ]
    for r_i, (qno, ans, rat) in enumerate(answers, start=1):
        bg = "F8FAFC" if r_i % 2 == 1 else "FFFFFF"
        for c_i, val in enumerate((qno, ans, rat)):
            cell = ans_tbl.rows[r_i].cells[c_i]
            cell.width = [Inches(0.9), Inches(1.1), Inches(4.8)][c_i]
            format_cell(
                cell,
                val,
                bold=(c_i < 2),
                color="0284C7" if c_i == 1 else "1E293B",
                size=8.5,
                align=WD_ALIGN_PARAGRAPH.CENTER if c_i < 2 else WD_ALIGN_PARAGRAPH.LEFT,
                bg_color=bg,
            )

    out_paths = [
        "AeroChart_Inspector_User_Training_Guide.docx",
        os.path.join("Full package", "AeroChart_Inspector_User_Training_Guide.docx"),
    ]
    for out_p in out_paths:
        doc.save(out_p)
        print(f"Successfully generated training guide: {out_p}")


if __name__ == "__main__":
    build_training_document()
