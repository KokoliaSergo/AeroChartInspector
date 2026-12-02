import os
import shutil
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from PIL import Image


def set_bold_prefix_paragraph(p, prefix: str, body: str, font_name: str = "Sylfaen", font_size_pt: float = 11.0):
    """Clears paragraph text runs (while preserving non-text drawing runs if any) and sets bold prefix + normal body."""
    p.text = ""
    if prefix:
        r_pre = p.add_run(prefix)
        r_pre.font.name = font_name
        r_pre.font.size = Pt(font_size_pt)
        r_pre.font.bold = True
    if body:
        r_body = p.add_run(body)
        r_body.font.name = font_name
        r_body.font.size = Pt(font_size_pt)
        r_body.font.bold = False


def set_plain_paragraph(p, text: str, font_name: str = "Sylfaen", font_size_pt: float = 11.0, bold: bool = False):
    p.text = ""
    r = p.add_run(text)
    r.font.name = font_name
    r.font.size = Pt(font_size_pt)
    if bold:
        r.font.bold = True


def insert_paragraph_after(paragraph, text="", style=None):
    """Inserts a new paragraph immediately after the given paragraph."""
    new_p = OxmlElement("w:p")
    paragraph._p.addnext(new_p)
    new_para = docx.text.paragraph.Paragraph(new_p, paragraph._parent)
    if style:
        new_para.style = style
    if text:
        new_para.add_run(text)
    return new_para


def insert_bold_prefix_after(paragraph, prefix: str, body: str, font_name: str = "Sylfaen", font_size_pt: float = 11.0, space_after_pt: float = 4.0):
    p = insert_paragraph_after(paragraph)
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(space_after_pt)
    set_bold_prefix_paragraph(p, prefix, body, font_name=font_name, font_size_pt=font_size_pt)
    return p


def replace_image_blip(doc, paragraph, rid: str, new_img_path: str, emu_per_px: int = 6350):
    """Replaces an embedded image's bytes and updates its display dimensions proportionally."""
    part = doc.part.related_parts[rid]
    with open(new_img_path, "rb") as f:
        part._blob = f.read()

    im = Image.open(new_img_path)
    w_px, h_px = im.size
    new_cx = str(int(w_px * emu_per_px))
    new_cy = str(int(h_px * emu_per_px))

    # Find the drawing containing this blip r:embed == rid and update its wp:extent & a:ext
    for drawing in paragraph._element.xpath(".//w:drawing"):
        blips = drawing.xpath(".//a:blip/@r:embed")
        if rid in blips:
            for ext in drawing.xpath(".//wp:extent"):
                ext.set("cx", new_cx)
                ext.set("cy", new_cy)
            for a_ext in drawing.xpath(".//a:xfrm/a:ext"):
                a_ext.set("cx", new_cx)
                a_ext.set("cy", new_cy)


def update_textbox_label(paragraph, new_label: str):
    """Updates text inside all w:txbxContent w:t elements of a paragraph."""
    for wt in paragraph._element.xpath(".//w:txbxContent//w:t"):
        wt.text = new_label


def create_manual_v1_1():
    basis_path = os.path.join("Full package", "Manual_v1.1_s.docx")
    if not os.path.exists(basis_path):
        raise FileNotFoundError(f"Basis manual not found: {basis_path}")

    print(f"Loading basis manual: {basis_path} ...")
    doc = docx.Document(basis_path)

    screenshots_dir = r"C:\Users\User\.gemini\antigravity\brain\46a6891d-368a-4bfd-9fab-7f8f386ecc9d\scratch\new_screenshots"

    # Anchor paragraph references BEFORE inserting any new paragraphs
    p_ch1_arch = doc.paragraphs[46]
    p_imp_link = doc.paragraphs[56]
    p_imp_list = doc.paragraphs[57]
    p_imp_remove = doc.paragraphs[58]

    p_comp_intro = doc.paragraphs[61]
    p_comp_drag = doc.paragraphs[71]
    p_comp_draw = doc.paragraphs[80]
    p_comp_mark = doc.paragraphs[81]
    p_comp_clear = doc.paragraphs[82]
    p_comp_note = doc.paragraphs[83]
    p_comp_err = doc.paragraphs[84]
    p_comp_save = doc.paragraphs[85]

    p_fp_desc = doc.paragraphs[88]
    p_fp_draw_box = doc.paragraphs[94]
    p_fp_mark_box = doc.paragraphs[96]

    p_sub_overlay = doc.paragraphs[109]
    p_sub_zoom = doc.paragraphs[110]
    p_sub_fit = doc.paragraphs[111]
    p_sub_dark = doc.paragraphs[112]
    p_sub_scroll = doc.paragraphs[113]

    p_err_sort = doc.paragraphs[121]
    p_err_notes = doc.paragraphs[122]
    p_err_chart = doc.paragraphs[137]

    p_rep_gen = doc.paragraphs[150]
    p_rep_end = doc.paragraphs[156]
    p_ch3_heading = doc.paragraphs[157]

    p_s1_pair = doc.paragraphs[165]
    p_s2_pan = doc.paragraphs[178]
    p_s3_draw = doc.paragraphs[182]
    p_s3_img1 = doc.paragraphs[183]
    p_s3_save = doc.paragraphs[184]
    p_s3_img2 = doc.paragraphs[185]
    p_s3_clear = doc.paragraphs[186]
    p_s4_err = doc.paragraphs[189]
    p_s4_img = doc.paragraphs[190]
    p_s5_gen = doc.paragraphs[199]

    p_ch5_icon = doc.paragraphs[205]

    # -------------------------------------------------------------------------
    # 1. CHAPTER 1: Five-Tab Architecture & Tooltip Standard
    # -------------------------------------------------------------------------
    set_plain_paragraph(
        p_ch1_arch,
        "To execute this quality assurance workflow efficiently, the application implements a modular, five-tab "
        "workspace architecture: Import, Chart Comparison, Errors, Report, and Contact. All buttons and controls across "
        "every tab feature unified high-contrast pop-up tooltips (compact light-grey background with black text) "
        "appearing after a standardized 2-second hover delay."
    )

    # -------------------------------------------------------------------------
    # 2. CHAPTER 2.1: Import Tab (Add Edit Selected Mapping)
    # -------------------------------------------------------------------------
    insert_bold_prefix_after(
        p_imp_list,
        "Edit Selected Mapping: ",
        "Allows modifying the paired Old baseline chart for an existing mapping entry in the Active Mappings List "
        "without removing and recreating the pair."
    )

    # -------------------------------------------------------------------------
    # 3. CHAPTER 2.2: Chart Comparison Tab Updates
    # -------------------------------------------------------------------------
    set_plain_paragraph(
        p_comp_intro,
        "The Chart Comparison tab is the primary visual inspection workspace for overlaying, aligning, rotating, "
        "flickering, zooming, and annotating charts. Its toolbar is organized into four symmetric, two-row sections: "
        "Alignment & Rotation (Left), Flicker & Layer Isolation (Center-Left), Error & Note Management (Center-Right: "
        "Record Error / Remove Error above Add Note / Remove Note), and Drawing & Evidence Export (Right: Draw / Mark / "
        "Clear above Save Annotated Chart to Report)."
    )

    set_bold_prefix_paragraph(
        p_comp_draw,
        "Draw: ",
        "Toggles freehand discrepancy highlight mode (button label remains 'Draw' and fills solid red when active). "
        "When active, the cursor changes to a crosshair, allowing you to draw crimson highlight circles, arrows, or "
        "underlines directly over chart discrepancies."
    )

    set_bold_prefix_paragraph(
        p_comp_mark,
        "Mark: ",
        "Toggles freehand verification mark mode (button label remains 'Mark' and fills solid green when active), "
        "allowing you to draw thick transparent green lines over already verified areas and data directly on the chart. "
        "Green verification marks are automatically excluded from saved PDF report screenshots so drafters see only defect markups."
    )

    set_bold_prefix_paragraph(
        p_comp_clear,
        "Clear: ",
        "Styled in prominent red and placed immediately adjacent to Draw and Mark in the Right toolbar section. "
        "Clicking Clear opens the 'Clear / Remove Drawings & Marks' dialog listing each individual Red Highlight (#N) "
        "and Green Mark (#N) stroke. Highlighting an entry previews it directly on the chart with a bright sky-blue "
        "halo and label badge. You can remove an individual stroke via Remove Selected or delete all strokes at once via "
        "Clear All (static label), while strictly preserving all Chart Notes and Discrepancy Error markers."
    )
    clear_dlg_img = os.path.join(screenshots_dir, "clear_dialog.png")
    if os.path.exists(clear_dlg_img):
        p_clr_cap = insert_paragraph_after(p_comp_clear)
        p_clr_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_clr_cap.paragraph_format.space_before = Pt(4)
        p_clr_cap.paragraph_format.space_after = Pt(6)
        p_clr_cap.add_run().add_picture(clear_dlg_img, width=Inches(3.1))

    set_bold_prefix_paragraph(
        p_comp_note,
        "Add Note & Remove Note: ",
        "Add Note (Center-Right, lower row; fills solid blue when active) toggles interactive chart note mode. "
        "Clicking anywhere on the chart canvas opens a dedicated word-wrapping text dialog to place a blue target "
        "circle pin connected by a dashed leader line to a yellow callout box (NT-xxx). Both the target circle pin and "
        "the text box can be dragged independently across the chart while the dashed leader line automatically stays "
        "connected between them. Notes feature smart boundary clamping, can be edited via double-click or right-click "
        "context menu, and sync automatically with the Errors tab and PDF report. Remove Note maintains a static "
        "'Remove Note' button label even when a note is selected and removes the selected note (or prompts to choose one)."
    )

    set_bold_prefix_paragraph(
        p_comp_err,
        "Record Error & Remove Error: ",
        "Record Error (Center-Right, upper row; fills solid red when active) toggles in-situ discrepancy pinning. "
        "Clicking on a chart defect location opens the Record New Error dialog pre-filled with the next sequential "
        "Error ID (ERR-xxx) and affected chart name, pinning a red crosshair circle marker connected via a dashed "
        "leader line to a crimson ⚠️ ERR-xxx badge. Just like Chart Notes, the red circle pin and the ERR-xxx badge can "
        "be moved independently by dragging, keeping surrounding chart text clear while maintaining the leader line link. "
        "Markers can be edited in-place via double-click or right-click menu. Clicking Remove Error (red button next to "
        "Record Error) deletes the selected error marker from both the chart canvas and the Errors tab log (or prompts to "
        "choose an error when none is selected)."
    )

    # 2.2.3 Floating Overlay Control Panel
    set_plain_paragraph(
        p_fp_desc,
        "Semi-transparent quick-access vertical control strip anchored to the left edge of the chart viewport. "
        "Each button features a solid blue rounded border, subtle drop-shadow elevation for floating depth, high-DPI "
        "vector icons that remain razor-sharp in both Light View and Dark View modes, and unified compact light-grey "
        "tooltips (black text) appearing after a 2-second hover. The Clear Drawings button is positioned immediately "
        "after Mark Mode:"
    )
    update_textbox_label(p_fp_draw_box, "Draw Mode")
    update_textbox_label(p_fp_mark_box, "Mark Mode")

    # 2.2.4 Sub-Toolbar & Navigation Controls
    set_bold_prefix_paragraph(
        p_sub_dark,
        "Dark View / Light View Button: ",
        "Located at the right end of the edge-to-edge sub-toolbar alongside Overlay Balance and Zoom controls. "
        "Toggles the chart canvas, viewport scroll background, and right-click context menus between light slate and "
        "dark slate (#1E293B / #0F172A), while dynamically adapting floating overlay button icons for sharp contrast "
        "and keeping pop-up tooltips uniform light-grey with black text."
    )
    set_bold_prefix_paragraph(
        p_sub_scroll,
        "Navigation & Middle-Mouse Panning: ",
        "Vertical and horizontal scroll bars scale automatically with the zoomed chart dimensions (25%–500%). "
        "In addition, pressing and dragging the middle mouse button (scroll wheel) pans directly across the chart canvas "
        "in any active tool mode."
    )

    # -------------------------------------------------------------------------
    # 4. CHAPTER 2.3: Errors Tab Updates
    # -------------------------------------------------------------------------
    set_bold_prefix_paragraph(
        p_err_chart,
        "Affected chart Dropdown: ",
        "Editable dropdown pre-populated with the currently loaded Updated chart filename along with 'Old chart' and "
        "'Both' (generic 'Updated chart' entry removed for clarity). Custom chart names may also be typed directly."
    )

    # -------------------------------------------------------------------------
    # 5. CHAPTER 2.4: Report Tab Updates (Clickable Folder Link + Open Folder)
    # -------------------------------------------------------------------------
    set_bold_prefix_paragraph(
        p_rep_gen,
        "Generate PDF Report Button: ",
        "Styled in Emerald Green (#10B981). Prompts to save using the standardized naming convention "
        "LogSheetNumber_NameSurname.pdf (e.g., 123_SergoKokolia.pdf). Upon completion, a confirmation pop-up displays "
        "'Validation report successfully generated:' along with a clickable folder path link and an 'Open Folder' action "
        "button to launch the destination folder directly in File Explorer. The compiled PDF supports Georgian and full "
        "Unicode typography across six structured sections:"
    )

    # -------------------------------------------------------------------------
    # 6. NEW SECTION 2.5: Contact Tab (Inserted before Chapter 3)
    # -------------------------------------------------------------------------
    p_c_h2 = p_ch3_heading.insert_paragraph_before("2.5 Contact Tab (Application Overview & Developer Credentials)", style=doc.styles["Heading 2"])
    p_c_h2.paragraph_format.space_before = Pt(12)
    p_c_h2.paragraph_format.space_after = Pt(4)

    p_c_intro = p_ch3_heading.insert_paragraph_before()
    p_c_intro.paragraph_format.space_after = Pt(4)
    set_plain_paragraph(
        p_c_intro,
        "The Contact tab serves as the dedicated reference and support hub inside AeroChart Inspector. It presents a "
        "concise operational summary of the application's core capabilities (Dual-Chart Comparison & Overlay, Rapid "
        "Visual Flicker Mode, Aviation Discrepancy Logging, Independent Markup & Callouts, and Automated Audit-Ready PDF "
        "Reporting) alongside direct developer contact credentials with clickable links:"
    )

    contact_bullets = [
        ("E-mail: ", "kokolia.sergo@gmail.com (opens default mail client via mailto link)"),
        ("WhatsApp / Viber: ", "(+995) 577142314"),
        ("GitHub: ", "https://github.com/KokoliaSergo"),
        ("LinkedIn: ", "https://www.linkedin.com/in/sergo-kokolia-b3573187"),
    ]
    for b_pre, b_txt in contact_bullets:
        bp = p_ch3_heading.insert_paragraph_before(style=doc.styles["List Paragraph"])
        bp.paragraph_format.space_before = Pt(1)
        bp.paragraph_format.space_after = Pt(2)
        set_bold_prefix_paragraph(bp, b_pre, b_txt)

    contact_img = os.path.join(screenshots_dir, "contact_tab_window.png")
    if os.path.exists(contact_img):
        p_c_img = p_ch3_heading.insert_paragraph_before()
        p_c_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_c_img.paragraph_format.space_before = Pt(6)
        p_c_img.paragraph_format.space_after = Pt(8)
        p_c_img.add_run().add_picture(contact_img, width=Inches(6.2))

    # -------------------------------------------------------------------------
    # 7. CHAPTER 3: End-to-End QC Process Steps & Updated Step Screenshots
    # -------------------------------------------------------------------------
    set_plain_paragraph(
        p_s1_pair,
        "In the Chart Mapping Configuration box, select an updated chart and its matching old chart from the dropdowns, "
        "then click Link Selected Pair. Repeat for all pairs in your batch. Use Edit Selected Mapping if you need to "
        "reassign a pair's baseline chart."
    )

    set_plain_paragraph(
        p_s3_draw,
        "Click Draw (turning solid red) to draw highlight circles or arrows over discrepancies, or click Mark (turning "
        "solid green) to draw transparent green highlight lines over verified items (excluded from saved report evidence). "
        "Click Add Note (or floating note icon) to place a yellow callout note; after placement, you can drag the blue "
        "circle pin and yellow text box independently while keeping their dashed leader line connected."
    )
    dmc_img = os.path.join(screenshots_dir, "draw_mark_clear.png")
    if os.path.exists(dmc_img):
        replace_image_blip(doc, p_s3_img1, "rId22", dmc_img, emu_per_px=6350)

    save_btn_img = os.path.join(screenshots_dir, "save_annotated_btn.png")
    float_save_img = os.path.join(screenshots_dir, "float_save.png")
    if os.path.exists(save_btn_img):
        replace_image_blip(doc, p_s3_img2, "rId23", save_btn_img, emu_per_px=5500)
    if os.path.exists(float_save_img):
        replace_image_blip(doc, p_s3_img2, "rId24", float_save_img, emu_per_px=7600)

    set_plain_paragraph(
        p_s3_clear,
        "Click Clear (red button next to Draw and Mark, or the floating Clear icon right after Mark Mode) to open the "
        "Clear / Remove Drawings & Marks dialog, remove individual highlighted strokes via Remove Selected, or click Clear All "
        "while preserving all Chart Notes and Error Markers."
    )

    # Note: p_s4_err (P189) contains rId25 (ERR-003 badge inline drawing) inside one of its runs! Preserve that drawing run!
    text_updated = False
    for r in p_s4_err.runs:
        if r._element.xpath(".//w:drawing | .//a:blip | .//w:pict"):
            continue
        if not text_updated:
            r.text = (
                "Discrepancies can be logged either by clicking Add Error in the Errors tab, or directly from the Chart "
                "Comparison tab by clicking Record Error (or floating ⚠️) and clicking the error location on the chart "
                "to pin an interactive ⚠️ ERR-xxx badge. Drag the red crosshair circle pin and crimson badge "
                "independently as needed, or click Remove Error to delete an error marker. "
            )
            r.font.name = "Sylfaen"
            r.font.size = Pt(11)
            text_updated = True
        else:
            r.text = ""

    rec_btn_img = os.path.join(screenshots_dir, "record_error_btn.png")
    float_err_img = os.path.join(screenshots_dir, "float_error.png")
    if os.path.exists(rec_btn_img):
        replace_image_blip(doc, p_s4_img, "rId26", rec_btn_img, emu_per_px=6350)
    if os.path.exists(float_err_img):
        replace_image_blip(doc, p_s4_img, "rId27", float_err_img, emu_per_px=7600)

    set_plain_paragraph(
        p_s5_gen,
        "Click Generate PDF Report (green button). The system formats the output filename as LogSheetNumber_NameSurname.pdf, "
        "compiles the QC report with full Georgian and Unicode support, and displays a confirmation dialog with a clickable "
        "folder link and Open Folder button."
    )

    # -------------------------------------------------------------------------
    # 8. CHAPTER 4: Control and Functions Table (Table 1)
    # -------------------------------------------------------------------------
    table1 = doc.tables[1]
    col_widths = [828040, 1000760, 800100, 2171700, 1691640]

    new_table_rows = [
        # Import Tab
        ["Import Tab", "Upload Updated PDFs", "Button", "Opens a file browser to select one or more revised PDF charts.", "Click to select and batch upload revised PDF charts to the Updated Charts list."],
        ["Import Tab", "Upload Old PDFs", "Button", "Opens a file browser to select one or more baseline/legacy PDF charts.", "Click to select and batch upload previous baseline charts to the Old Charts list."],
        ["Import Tab", "Updated / Old Dropdown Menus", "Dropdown", "Allow manual selection of an Updated chart and its corresponding Old baseline chart for pairing.", "Select an Updated chart and a matching Old chart from the dropdown menus."],
        ["Import Tab", "Link Selected Pair", "Button", "Pairs the currently selected Updated and Old charts from the dropdown menus.", "Click after selecting both charts to add the pair to the Active Mappings List."],
        ["Import Tab", "Active Mappings List", "Interactive Box", "Displays all linked chart pairs.", "Double-click any row to immediately load both charts into the Chart Comparison tab."],
        ["Import Tab", "Edit Selected Mapping", "Button", "Modifies the paired Old baseline chart for the highlighted mapping entry.", "Highlight a mapping row and click to reassign its baseline Old chart."],
        ["Import Tab", "Remove Selected Mapping", "Button", "Deletes the highlighted chart pair from the Active Mappings List.", "Highlight a chart pair and click to remove the mapping without deleting uploaded files."],

        # Chart Comparison Tab - File Bar
        ["Chart Comparison Tab", "Browse... (Updated chart)", "Button", "Selects a single Updated PDF chart directly from disk; auto-maps paired Old chart and populates Checked Charts.", "Click to select an Updated PDF chart. Previously linked pairs load automatically."],
        ["Chart Comparison Tab", "Browse... (Old chart)", "Button", "Selects a single Old baseline PDF chart directly from disk.", "Click to select an Old PDF chart."],
        ["Chart Comparison Tab", "Load Charts", "Button", "Renders high-resolution views of both charts onto the canvas and unlocks comparison controls.", "Click once both Updated and Old charts are selected."],
        ["Chart Comparison Tab", "Reset Session", "Button", "Clears currently loaded charts, drawings, marks, and annotations from the comparison view.", "Click to reset the comparison view while preserving existing logs in the Errors tab."],

        # Chart Comparison Tab - Left & Center-Left Sections
        ["Chart Comparison Tab", "Drag Mode: OFF / ON", "Button", "Toggles manual spatial pan and rotation mode for the Old chart (Green when OFF, Blue when ON).", "When ON (Blue), Left-drag pans the Old chart and Right-drag rotates it."],
        ["Chart Comparison Tab", "Reset Alignment", "Button", "Snaps a manually panned and rotated Old chart back to origin (0, 0) and 0.0° rotation.", "Click to reset alignment offsets back to default."],
        ["Chart Comparison Tab", "↺ -1° / ↻ +1° / ⟳ 90°", "Buttons", "Precision rotation controls for the Old chart (1° CCW, 1° CW, or 90° CW).", "Click to adjust rotational alignment while monitoring the live Angle readout."],
        ["Chart Comparison Tab", "Angle: X.X°", "Label", "Displays the live angular rotation offset applied to the Old chart.", "Monitor during manual or button-driven rotations."],
        ["Chart Comparison Tab", "Start Flicker / Pause Flicker", "Button", "Starts or pauses automated alternating visibility between charts (Yellow when idle, Green while running).", "Click to begin flickering (turns off Drag Mode); click again to pause."],
        ["Chart Comparison Tab", "Interval", "Dropdown", "Controls switching speed during Flicker mode.", "Choose 0.2s, 0.5s, 1.0s, 2.0s, or 3.0s."],
        ["Chart Comparison Tab", "Show Updated / Show Old", "Buttons", "Pauses flicker and isolates either the Updated chart or the Old chart at 100% visibility.", "Click to inspect only the Updated or only the Old chart."],

        # Chart Comparison Tab - Center-Right Section (Errors & Notes)
        ["Chart Comparison Tab", "Record Error", "Button", "Toggles in-situ discrepancy pinning (Center-Right upper row; turns solid red when active).", "Click, then click a location on the chart to log an error and place a movable pin + ⚠️ ERR-xxx badge."],
        ["Chart Comparison Tab", "Remove Error", "Button", "Removes the selected error marker (or prompts to pick one) from chart and Errors log (red button).", "Click to delete an error marker from both the canvas and Errors tab."],
        ["Chart Comparison Tab", "Add Note", "Button", "Toggles interactive text callout placement (Center-Right lower row; turns solid blue when active).", "Click, then click on the chart to place a movable blue circle pin + yellow callout box (NT-xxx)."],
        ["Chart Comparison Tab", "Remove Note", "Button", "Static red button that removes the selected note (or prompts to select one) from chart and Errors log.", "Click to delete a note; button text always remains 'Remove Note'."],
        ["Chart Comparison Tab", "Independent Pin & Box Drag", "Canvas Action", "Allows moving the circle pin and text box/badge separately for both Notes and Error markers.", "Drag the circle pin or drag the callout/badge independently; the dashed leader line stays connected."],

        # Chart Comparison Tab - Right Section (Draw, Mark, Clear, Save)
        ["Chart Comparison Tab", "Draw", "Button", "Toggles red freehand highlight mode (Right upper row; turns solid red when active).", "Click and drag on the canvas to draw red discrepancy highlight strokes."],
        ["Chart Comparison Tab", "Mark", "Button", "Toggles green transparent verification marker mode (Right upper row; turns solid green when active).", "Click and drag to highlight checked areas; green marks are excluded from saved report screenshots."],
        ["Chart Comparison Tab", "Clear", "Button", "Red button (Right upper row) opening the 'Clear / Remove Drawings & Marks' dialog.", "Select an individual Red Highlight or Green Mark (previewed with sky-blue halo) to Remove Selected, or click Clear All."],
        ["Chart Comparison Tab", "Save Annotated Chart to Report", "Button", "Captures clean screenshot of Updated chart, red highlights, notes, and error markers (ignores Old chart & green marks).", "Click to append the annotated chart snapshot to the Report tab evidence list."],

        # Chart Comparison Tab - Floating Panel & Sub-Toolbar
        ["Chart Comparison Tab", "Floating Overlay Panel (8 Buttons)", "Overlay Buttons", "Solid-bordered, shadow-elevated high-DPI buttons: Drag, Rotate 90°, Draw, Mark, Clear, Note, Error, Save.", "Quick tool switching on the left edge of the chart; Clear sits immediately after Mark Mode."],
        ["Chart Comparison Tab", "Overlay Balance (Updated/Old)", "Slider", "Adjusts alpha blend between Updated and Old charts (0% to 100%) across the stretched sub-toolbar.", "Drag slider to blend layers visually."],
        ["Chart Comparison Tab", "- / + / Fit", "Buttons", "Zooms out/in (25%–500%) or resets zoom to 100%.", "Click buttons or use mouse wheel over the chart canvas."],
        ["Chart Comparison Tab", "Dark View / Light View", "Toggle Button", "Switches chart canvas, scroll area, and right-click context menus to Dark slate theme.", "Toggle for low-light viewing; floating icons adapt cleanly while tooltips stay light-grey with black text."],
        ["Chart Comparison Tab", "Middle-Mouse Panning & Scroll Bars", "Navigation", "Allows panning zoomed charts freely in any mode.", "Press and drag middle mouse button (scroll wheel) or drag vertical/horizontal scroll bars."],

        # Errors Tab
        ["Errors Tab", "ⓘ Severity Guide", "Button", "Displays safety criteria guidelines for Critical, Major, Minor, and Observation levels.", "Hover or click to view Aviation QC Severity Classification Guidelines."],
        ["Errors Tab", "Add Error", "Button", "Opens Record New Error dialog to log a discrepancy manually and sync a marker onto the chart corner.", "Click to manually add a discrepancy entry."],
        ["Errors Tab", "Edit Selected Error", "Button", "Edits the selected error or chart note and updates linked canvas callouts.", "Select a row (or double-click) and click to modify details."],
        ["Errors Tab", "Delete Selected Error", "Button", "Deletes the selected error or note from the table and chart canvas.", "Highlight a row and click to delete after confirmation."],
        ["Errors Tab", "Table Column Sorting", "Header Control", "Sorts entries by ID, Type, Severity, Chart, or Description while preserving unique-ID tracking.", "Click any column header to sort."],
        ["Errors Tab (Dialog)", "Error ID", "Label", "Auto-generated, collision-free sequential ID (ERR-001..., NT-001...).", "Automatically assigned without skipping numbers when dialogs are cancelled."],
        ["Errors Tab (Dialog)", "Error Type", "Dropdown", "19 standardized aeronautical categories (Altitude, Frequency, Runway, Obstacle, Symbol, etc.).", "Select the appropriate category from the dropdown."],
        ["Errors Tab (Dialog)", "Affected chart", "ComboBox", "Editable dropdown populated with the loaded Updated chart name, 'Old chart', and 'Both'.", "Select from suggestions or type a custom chart reference ('Updated chart' removed)."],
        ["Errors Tab (Dialog)", "Severity & Tooltips", "Dropdown", "Assigns Critical, Major, Minor, or Observation severity with inline per-level tooltips.", "Select safety impact level."],

        # Report Tab
        ["Report Tab", "Name and Surname / Date / Log Sheet", "Inputs", "Quality Controller name, Monday-first DD-MM-YYYY calendar date selector, and Log Sheet tracking.", "Fill metadata fields prior to report export."],
        ["Report Tab", "List of Checked Charts", "List / Buttons", "Auto-populated with inspected charts; supports manual Add Chart(s)... and Remove Selected Chart.", "Review or adjust checked chart inventory."],
        ["Report Tab", "Captured Visual Evidence", "List / Buttons", "Thumbnail gallery with Preview Selected Evidence, Remove Selected Evidence, and dynamic count.", "Double-click thumbnails or click Preview to inspect evidence prior to export."],
        ["Report Tab", "Validation Review Summary", "Summary Box", "Live metrics showing checked charts, error severity breakdown, notes, and saved evidence counts.", "Updates automatically in real time."],
        ["Report Tab", "Generate PDF Report", "Button", "Exports formatted multi-page PDF report (LogSheetNumber_NameSurname.pdf) with Unicode/Georgian support.", "Upon completion, displays confirmation pop-up with clickable folder link and Open Folder button."],

        # Contact Tab
        ["Contact Tab", "About AeroChart Inspector", "Overview Card", "Displays application introduction banner and summary of key operational QC capabilities.", "View application scope and system capabilities."],
        ["Contact Tab", "Developer Contact Credentials", "Links Card", "Provides direct clickable E-mail, WhatsApp/Viber, GitHub, and LinkedIn contact links.", "Click any credential link to contact Sergo Kokolia for support or feedback."],
    ]

    # Clear existing rows in table1 beyond header
    for row in list(table1.rows)[1:]:
        table1._tbl.remove(row._tr)

    # Re-populate table1 preserving column widths and clean Sylfaen font
    for row_data in new_table_rows:
        new_row = table1.add_row()
        for c_idx, text in enumerate(row_data):
            cell = new_row.cells[c_idx]
            cell.width = col_widths[c_idx]
            cell.text = ""
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            r = p.add_run(text)
            r.font.name = "Sylfaen"
            r.font.size = Pt(9.5)
            if c_idx == 1:
                r.font.bold = True

    # Ensure header row uses crisp bold formatting
    for c_idx, cell in enumerate(table1.rows[0].cells):
        cell.width = col_widths[c_idx]
        for r in cell.paragraphs[0].runs:
            r.font.name = "Sylfaen"
            r.font.size = Pt(10.5)
            r.font.bold = True

    # -------------------------------------------------------------------------
    # 9. CHAPTER 5: Application Branding, Icon & Packaging Spec
    # -------------------------------------------------------------------------
    set_plain_paragraph(
        p_ch5_icon,
        "The application features updated aeronautical branding via app_icon2.ico (with automatic fallback to app_icon.ico). "
        "During runtime, the custom icon is dynamically registered with the Windows Shell using Windows AppUserModelID "
        "'kokolia.aerochartinspector.v1.1' so taskbar grouping and window title bar icons display sharply across Windows 10 "
        "and Windows 11. The build pipeline (AeroChartInspector.spec) compiles all assets, PySide6 vector renderers, and PDF "
        "reporting engines into a standalone single-file executable under 100 MB (AeroChartInspector.exe / AeroChartInspector_v1.1.exe)."
    )

    # -------------------------------------------------------------------------
    # 10. Save updated Manual outputs (keeping Manual_v1.1_s.docx intact as basis)
    # -------------------------------------------------------------------------
    outputs = [
        "Manual_v1.1.docx",
        "Manual.docx",
        os.path.join("Full package", "Manual_v1.1.docx"),
        os.path.join("Full package", "Manual.docx"),
    ]

    doc.save(outputs[0])
    print(f"Saved: {outputs[0]}")
    for out_path in outputs[1:]:
        if os.path.exists(os.path.dirname(out_path)) or not os.path.dirname(out_path):
            try:
                shutil.copy2(outputs[0], out_path)
                print(f"Synchronized: {out_path}")
            except PermissionError:
                print(f"Warning: Could not overwrite locked file {out_path}")


if __name__ == "__main__":
    create_manual_v1_1()
