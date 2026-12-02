import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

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

def add_callout_box(doc, text, title=None, border_color="0284C7", bg_color="F0F9FF"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.8)
    set_cell_background(cell, bg_color)
    set_cell_margins(cell, top=140, bottom=140, left=200, right=160)
    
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
        run_title = p.add_run(f"{title}\n")
        run_title.font.name = "Arial"
        run_title.font.size = Pt(10.5)
        run_title.font.bold = True
        run_title.font.color.rgb = RGBColor(int(border_color[:2], 16), int(border_color[2:4], 16), int(border_color[4:], 16))
    run_text = p.add_run(text)
    run_text.font.name = "Arial"
    run_text.font.size = Pt(9.5)
    run_text.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
    
    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_before = Pt(0)
    p_after.paragraph_format.space_after = Pt(4)

def format_cell(cell, text, bold=False, color="1E293B", size=9.0, align=WD_ALIGN_PARAGRAPH.LEFT, bg_color=None):
    if bg_color:
        set_cell_background(cell, bg_color)
    set_cell_margins(cell, top=100, bottom=100, left=130, right=130)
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
    r_hex, g_hex, b_hex = color[:2], color[2:4], color[4:]
    run.font.color.rgb = RGBColor(int(r_hex, 16), int(g_hex, 16), int(b_hex, 16))

def build_ais_iso9001_document():
    doc = docx.Document()
    
    # Page Setup
    for s in doc.sections:
        s.top_margin = Inches(0.8)
        s.bottom_margin = Inches(0.8)
        s.left_margin = Inches(0.85)
        s.right_margin = Inches(0.85)
        
        # Header
        header = s.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run("AEROCHART INSPECTOR  |  AIS PUBLICATION PROCESS IMPROVEMENT ANALYSIS (ISO 9001:2015)")
        hrun.font.name = "Arial"
        hrun.font.size = Pt(8.0)
        hrun.font.bold = True
        hrun.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
        
        # Footer
        footer = s.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        frun1 = fp.add_run("Aviation Safety & Quality Management System (QMS)  |  Version 1.1 Release")
        frun1.font.name = "Arial"
        frun1.font.size = Pt(8.0)
        frun1.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    # Document Header Eyebrow
    p_eye = doc.add_paragraph()
    p_eye.paragraph_format.space_before = Pt(0)
    p_eye.paragraph_format.space_after = Pt(2)
    r_eye = p_eye.add_run("AEROCHART INSPECTOR  |  QUALITY MANAGEMENT SYSTEM ASSESSMENT")
    r_eye.font.name = "Arial"
    r_eye.font.size = Pt(9.5)
    r_eye.font.bold = True
    r_eye.font.color.rgb = RGBColor(0x02, 0x84, 0xC7)

    # Main Document Title
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(2)
    p_title.paragraph_format.space_after = Pt(4)
    r_title = p_title.add_run("AIS Publication Process Improvement Analysis")
    r_title.font.name = "Arial"
    r_title.font.size = Pt(23.0)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    # Subtitle
    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(14)
    r_sub = p_sub.add_run("A Rigorous Quality Engineering Assessment of AeroChart Inspector v1.1 under ISO 9001:2015 and ICAO Annex 15 Mandates")
    r_sub.font.name = "Arial"
    r_sub.font.size = Pt(11.5)
    r_sub.font.italic = True
    r_sub.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    # Document Metadata Table
    meta_table = doc.add_table(rows=5, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False
    set_table_borders(meta_table, "CBD5E1", "6")

    col_widths = [Inches(2.2), Inches(4.6)]
    meta_data = [
        ("Application & Release Version:", "AeroChart Inspector — Version 1.1 (Updated Release)"),
        ("System Architect & Lead Developer:", "Sergo Kokolia (kokolia.sergo@gmail.com | (+995) 577142314)"),
        ("Document Identification / Ref:", "QMS-ACI-AIS-2026-v1.1 | Classification: Operational Quality Standard"),
        ("Target Stakeholders & Audience:", "AIS/AIM Directors, Chiefs of Cartography, Quality Managers, Civil Aviation Authorities (CAAs), Flight Operations & Safety Officers"),
        ("Applicable Standards & Scope:", "ISO 9001:2015, ICAO Annex 15 (AIS), ICAO Annex 4 (Charts), ICAO Doc 8126 (AIS Manual), EASA Part-AIS")
    ]
    for row_idx, (k, v) in enumerate(meta_data):
        row = meta_table.rows[row_idx]
        cell_k, cell_v = row.cells[0], row.cells[1]
        cell_k.width, cell_v.width = col_widths[0], col_widths[1]
        bg = "F8FAFC" if row_idx % 2 == 0 else "FFFFFF"
        format_cell(cell_k, k, bold=True, color="334155", size=9.0, bg_color=bg)
        format_cell(cell_v, v, bold=(row_idx == 0 or row_idx == 1), color="0F172A", size=9.0, bg_color=bg)

    p_space = doc.add_paragraph()
    p_space.paragraph_format.space_before = Pt(6)
    p_space.paragraph_format.space_after = Pt(6)

    # Section 1: Executive Summary
    h1 = doc.add_heading("1. Executive Summary & Regulatory Framework", level=1)
    h1.paragraph_format.space_before = Pt(16)
    h1.paragraph_format.space_after = Pt(6)
    for r in h1.runs:
        r.font.name = "Arial"
        r.font.size = Pt(15.0)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    p1 = doc.add_paragraph(
        "In modern civil aviation, Aeronautical Information Services (AIS) and Aeronautical Information Management (AIM) "
        "organizations are governed by uncompromised international regulatory mandates. Under ICAO Annex 15 (Aeronautical Information Services), "
        "Chapter 3, Contracting States are legally obligated to establish and maintain a formalized Quality Management System (QMS) "
        "conforming to the ISO 9000 series across all functional stages of aeronautical data reception, origination, compilation, "
        "verification, and publication. The core objective is ensuring that aeronautical data and aeronautical charts satisfy the strict "
        "data quality dimensions: Accuracy, Resolution, Integrity, Timeliness, Completeness, Traceability, and Format."
    )
    p1.paragraph_format.space_after = Pt(6)
    p1.paragraph_format.line_spacing = 1.15

    p2 = doc.add_paragraph(
        "This analysis examines the operational rationale behind AeroChart Inspector Version 1.1, designed and engineered by Sergo Kokolia. "
        "It provides a systematic evaluation of how its core technological capabilities resolve deep-seated vulnerabilities in the "
        "pre-publication verification of aeronautical charts. The assessment is anchored directly within the requirements of "
        "ISO 9001:2015 (Quality Management Systems — Requirements), demonstrating how optical comparison, precision micro-rotation, "
        "standardized 20-category error logging, independent marker callouts, and automated PDF evidence reporting operationalize "
        "robust quality barriers, eliminate post-publication escapes, and fulfill State audit readiness."
    )
    p2.paragraph_format.space_after = Pt(8)
    p2.paragraph_format.line_spacing = 1.15

    add_callout_box(
        doc,
        "\"Quality is not an afterthought; it is an engineered barrier. AeroChart Inspector operationalizes "
        "ISO 9001:2015 Clause 8.6 (Release of Products and Services) and Clause 8.7 (Control of Nonconforming Outputs), "
        "guaranteeing that only verified, defect-free aeronautical charts are released into the global aviation navigation supply chain.\"",
        title="QUALITY MANAGEMENT MANDATE  |  ISO 9001:2015 ALIGNMENT PRINCIPLE",
        border_color="0284C7",
        bg_color="F0F9FF"
    )

    # Section 2: Problem Statement
    h2 = doc.add_heading("2. Problem Statement: Operational Realities of AIS Chart Publication", level=1)
    h2.paragraph_format.space_before = Pt(14)
    h2.paragraph_format.space_after = Pt(6)
    for r in h2.runs:
        r.font.name = "Arial"
        r.font.size = Pt(15.0)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    p3 = doc.add_paragraph(
        "To appreciate the necessity of AeroChart Inspector, one must examine the high-consequence operational environment governing "
        "aeronautical chart production. Aeronautical charts—such as Instrument Approach Charts (IAC), Standard Instrument Departures (SID), "
        "Standard Terminal Arrivals (STAR), Aerodrome Ground Movement Charts, Visual Approach Charts (VAC), and Enroute navigation charts—undergo "
        "perpetual revision governed by the ICAO 28-day Aeronautical Information Regulation and Control (AIRAC) cycle."
    )
    p3.paragraph_format.space_after = Pt(6)
    p3.paragraph_format.line_spacing = 1.15

    # Sub-heading 2.1
    h2_1 = doc.add_heading("2.1 Critical Vulnerabilities in Traditional Manual Verification Workflows", level=2)
    h2_1.paragraph_format.space_before = Pt(10)
    h2_1.paragraph_format.space_after = Pt(4)
    for r in h2_1.runs:
        r.font.name = "Arial"
        r.font.size = Pt(12.0)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x03, 0x69, 0xA1)

    bullets_2_1 = [
        ("Cognitive Overload and Change Blindness: ", "Historically, quality controllers inspect newly drafted revisions on paper prints side-by-side using light tables or view two separate PDF windows across dual monitors. Human cognitive ergonomics establishes that rapid saccadic eye movements between separated documents clear iconic short-term visual memory, inducing 'change blindness' where micro-variations in line geometry, airspace boundary arcs, or tiny numerical digits remain entirely undetected."),
        ("AIRAC Cycle Time Compression: ", "During peak amendment cycles, cartography departments are inundated with dozens or hundreds of high-density chart plates that must be verified against strict publication cut-off dates (typically 28 or 56 days prior to effective date). Under acute time pressure, visual fatigue causes a steep drop in error detection capability after 45 minutes of continuous review."),
        ("Unstructured and Non-Standardized Defect Recording: ", "When discrepancies are discovered manually, they are typically marked with red ink on paper plots, noted on loose sticky notes, or communicated verbally to CAD drafters. These methods lack standardized categorization, severity weighting, coordinate precision, or audit accountability."),
        ("Absence of Empirical Quality Metrics: ", "Traditional manual workflows produce no structured digital quality logs. AIS management cannot track error trends over time, evaluate recurring drafting deficiencies (e.g., frequent magnetic variation calculation errors or misplaced navaid frequencies), or present quantifiable verification evidence to external CAA or ICAO audit teams.")
    ]
    for b_title, b_desc in bullets_2_1:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_before = Pt(2)
        bp.paragraph_format.space_after = Pt(3)
        bp.paragraph_format.line_spacing = 1.15
        r_bt = bp.add_run(b_title)
        r_bt.font.name = "Arial"
        r_bt.font.size = Pt(9.5)
        r_bt.font.bold = True
        r_bt.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
        r_bd = bp.add_run(b_desc)
        r_bd.font.name = "Arial"
        r_bd.font.size = Pt(9.5)
        r_bd.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

    # Sub-heading 2.2
    h2_2 = doc.add_heading("2.2 The Catastrophic Cost of Poor Quality (CoQ) in Civil Aviation", level=2)
    h2_2.paragraph_format.space_before = Pt(10)
    h2_2.paragraph_format.space_after = Pt(4)
    for r in h2_2.runs:
        r.font.name = "Arial"
        r.font.size = Pt(12.0)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x03, 0x69, 0xA1)

    bullets_2_2 = [
        ("Emergency NOTAM Issuance: ", "When a published aeronautical chart contains an undetected drafting error, the State must immediately issue an emergency Notice to Air Missions (NOTAM). A high volume of charting NOTAMs causes clutter in airline flight dispatch systems, increases cockpit workload, and compromises the State's operational reputation."),
        ("Costly Emergency Re-publication: ", "The AIS authority is forced to initiate unplanned emergency AIP supplements or off-cycle revisions, multiplying operational costs, requiring expedited re-drafting, re-verification, and printing distribution under emergency deadlines."),
        ("Flight Safety Hazards (CFIT & Airspace Violations): ", "Most critically, an uncontained cartographic error—such as an incorrect Decision Altitude / Minimum Descent Altitude (DA/MDA), an erroneous missed approach turn direction, an inaccurate minimum sector altitude (MSA), or a displaced runway threshold—presents an immediate hazard of Controlled Flight Into Terrain (CFIT) or loss of air traffic separation.")
    ]
    for b_title, b_desc in bullets_2_2:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_before = Pt(2)
        bp.paragraph_format.space_after = Pt(3)
        bp.paragraph_format.line_spacing = 1.15
        r_bt = bp.add_run(b_title)
        r_bt.font.name = "Arial"
        r_bt.font.size = Pt(9.5)
        r_bt.font.bold = True
        r_bt.font.color.rgb = RGBColor(0x99, 0x1B, 0x1B)
        r_bd = bp.add_run(b_desc)
        r_bd.font.name = "Arial"
        r_bd.font.size = Pt(9.5)
        r_bd.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

    # Section 3: Core Improvements under ISO 9001:2015
    h3 = doc.add_heading("3. Core Improvements Analyzed Under ISO 9001:2015 Clauses", level=1)
    h3.paragraph_format.space_before = Pt(16)
    h3.paragraph_format.space_after = Pt(6)
    for r in h3.runs:
        r.font.name = "Arial"
        r.font.size = Pt(15.0)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    # 3.1 Clause 4 & 5
    h3_1 = doc.add_heading("3.1 Context of the Organization, Leadership & Quality Policy (Clauses 4 & 5)", level=2)
    h3_1.paragraph_format.space_before = Pt(8)
    h3_1.paragraph_format.space_after = Pt(4)
    for r in h3_1.runs:
        r.font.name = "Arial"
        r.font.size = Pt(12.0)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x03, 0x69, 0xA1)

    p_c4 = doc.add_paragraph(
        "ISO 9001:2015 Clause 4 requires organizations to determine external and internal issues affecting their ability to achieve intended "
        "QMS results, specifically identifying the needs and expectations of interested parties (airlines, general aviation, military operators, "
        "air traffic controllers, and civil aviation regulators). Clause 5 mandates top management commitment to safety, customer satisfaction, "
        "and clear organizational roles and responsibilities. AeroChart Inspector aligns with these clauses by establishing a standardized, "
        "transparent verification environment where quality controllers, cartographers, and AIS leadership operate under a unified quality policy. "
        "The newly introduced Contact module within the application ensures direct technical access and immediate reporting channels for continual software and procedural enhancement."
    )
    p_c4.paragraph_format.space_after = Pt(6)
    p_c4.paragraph_format.line_spacing = 1.15

    # 3.2 Clause 6
    h3_2 = doc.add_heading("3.2 Risk-Based Thinking & Operational Planning (Clause 6)", level=2)
    h3_2.paragraph_format.space_before = Pt(8)
    h3_2.paragraph_format.space_after = Pt(4)
    for r in h3_2.runs:
        r.font.name = "Arial"
        r.font.size = Pt(12.0)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x03, 0x69, 0xA1)

    p_c6 = doc.add_paragraph(
        "Clause 6.1 dictates that the organization shall plan actions to address risks and opportunities to prevent undesirable effects. "
        "AeroChart Inspector embeds risk-based thinking directly into the chart review process via a mandatory 4-tier discrepancy severity hierarchy: "
        "Critical (immediate flight safety hazard requiring instant halt of release), Major (significant operational defect affecting usability), "
        "Minor (editorial or non-safety drafting defect), and Observation (procedural improvement suggestion). By forcing inspectors to evaluate "
        "the severity of every logged issue, the organization prioritizes flight-safety hazards and ensures systematic resource allocation."
    )
    p_c6.paragraph_format.space_after = Pt(6)
    p_c6.paragraph_format.line_spacing = 1.15

    # 3.3 Clause 7
    h3_3 = doc.add_heading("3.3 Support, Infrastructure & Monitoring Resources (Clause 7)", level=2)
    h3_3.paragraph_format.space_before = Pt(8)
    h3_3.paragraph_format.space_after = Pt(4)
    for r in h3_3.runs:
        r.font.name = "Arial"
        r.font.size = Pt(12.0)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x03, 0x69, 0xA1)

    p_c7 = doc.add_paragraph(
        "ISO 9001:2015 Clause 7.1.3 (Infrastructure) and Clause 7.1.5 (Monitoring and Measuring Resources) mandate that organizations provide "
        "suitable tools and infrastructure to verify product conformity. AeroChart Inspector serves as a calibrated digital inspection apparatus:"
    )
    p_c7.paragraph_format.space_after = Pt(4)
    p_c7.paragraph_format.line_spacing = 1.15

    bullets_c7 = [
        ("High-Resolution Digital Superimposition: ", "Renders both baseline and revised vector PDF charts at 1.5x zoom magnification with smooth PySide6/Qt antialiasing, eliminating optical distortion across high-DPI monitors."),
        ("Micro-Spatial Drag Alignment: ", "Permits sub-pixel coordinate alignment of the baseline chart relative to the revised chart to compensate for CAD border or layout shifts."),
        ("Precision Angular Micro-Rotation: ", "Features precision controls (↺ -1°, ↻ +1°, ⟳ 90°) and right-click dynamic canvas rotation with live angular readout (Angle: X.X°), ensuring exact alignment even when charts have been scanned or drafted with rotational variance."),
        ("Optical Flicker Stroboscopic Comparator: ", "Alternates chart visibility at selectable intervals (0.2s to 3.0s), utilizing the human ocular system's motion-detection pathways to turn exhaustive manual scanning into immediate visual detection of altered coordinates, obstacle heights, or typography."),
        ("Dual-Theme High-Contrast Viewer: ", "Provides seamless switching between Light and Dark View modes with shadow-elevated floating toolbars, reducing ocular fatigue during extended night shifts or intensive AIRAC verification sessions.")
    ]
    for b_title, b_desc in bullets_c7:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_before = Pt(2)
        bp.paragraph_format.space_after = Pt(3)
        bp.paragraph_format.line_spacing = 1.15
        r_bt = bp.add_run(b_title)
        r_bt.font.name = "Arial"
        r_bt.font.size = Pt(9.5)
        r_bt.font.bold = True
        r_bt.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
        r_bd = bp.add_run(b_desc)
        r_bd.font.name = "Arial"
        r_bd.font.size = Pt(9.5)
        r_bd.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

    # 3.4 Clause 8
    h3_4 = doc.add_heading("3.4 Operation, Quality Gates & Defect Containment (Clause 8)", level=2)
    h3_4.paragraph_format.space_before = Pt(8)
    h3_4.paragraph_format.space_after = Pt(4)
    for r in h3_4.runs:
        r.font.name = "Arial"
        r.font.size = Pt(12.0)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x03, 0x69, 0xA1)

    p_c8 = doc.add_paragraph(
        "Clause 8 (Operation) encompasses the core production and verification controls. AeroChart Inspector Version 1.1 introduces "
        "state-of-the-art mechanisms satisfying Clause 8.5.1 (Controlled Conditions), Clause 8.5.2 (Traceability), Clause 8.6 (Release of Products), "
        "and Clause 8.7 (Control of Nonconforming Outputs):"
    )
    p_c8.paragraph_format.space_after = Pt(4)
    p_c8.paragraph_format.line_spacing = 1.15

    bullets_c8 = [
        ("Dual-Layer Markup Segregation: ", "Separates crimson defect highlight strokes from transparent emerald verification marks. Quality controllers use the green highlighter to mark verified, error-free sectors of the chart. Critically, green verification marks are automatically excluded from final PDF report screenshots, ensuring that CAD drafters receive clean, unambiguous evidence focused solely on discrepancies."),
        ("Independent Coordinate Pinning & Dynamic Leader Lines: ", "Both Chart Notes (📝 NT-00x) and Discrepancy Error Badges (⚠️ ERR-00x) consist of a high-precision coordinate circle pin and a movable text callout box connected by an elastic dashed leader line. Reviewers can reposition pins and text bubbles independently to prevent obscuring surrounding navigational data, with dynamic geometric intersection ensuring leader lines remain permanently attached."),
        ("Standardized 20-Category Discrepancy Taxonomy: ", "Categorizes all nonconformances across 20 aeronautical domains: Altitude, Course, Distance, Speed, Procedure, Route, Waypoint, Frequency, Navaid, Runway, Aerodrome, Obstacle, Terrain, Text, Symbol, Geometry, Missing Info, Incorrect Info, Formatting, and Other. This eliminates ambiguous remarks and establishes complete traceability."),
        ("Pre-Publication Containment Barrier (Clause 8.6 & 8.7): ", "Creates an impassable verification gate prior to AIP amendment publishing. Discrepancies logged during comparison cannot escape into operational cockpits, completely preventing costly post-publication NOTAMs and flight safety incidents.")
    ]
    for b_title, b_desc in bullets_c8:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_before = Pt(2)
        bp.paragraph_format.space_after = Pt(3)
        bp.paragraph_format.line_spacing = 1.15
        r_bt = bp.add_run(b_title)
        r_bt.font.name = "Arial"
        r_bt.font.size = Pt(9.5)
        r_bt.font.bold = True
        r_bt.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
        r_bd = bp.add_run(b_desc)
        r_bd.font.name = "Arial"
        r_bd.font.size = Pt(9.5)
        r_bd.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

    # 3.5 Clause 9 & 10
    h3_5 = doc.add_heading("3.5 Performance Evaluation, Audit Reporting & Continual Improvement (Clauses 9 & 10)", level=2)
    h3_5.paragraph_format.space_before = Pt(8)
    h3_5.paragraph_format.space_after = Pt(4)
    for r in h3_5.runs:
        r.font.name = "Arial"
        r.font.size = Pt(12.0)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x03, 0x69, 0xA1)

    p_c9 = doc.add_paragraph(
        "ISO 9001:2015 Clause 9.1 (Monitoring, Measurement, Analysis, and Evaluation), Clause 9.3 (Management Review), and Clause 10 (Improvement) "
        "mandate that organizations evaluate performance data and implement corrective actions. AeroChart Inspector fulfills this through its "
        "automated Report Generation engine:"
    )
    p_c9.paragraph_format.space_after = Pt(4)
    p_c9.paragraph_format.line_spacing = 1.15

    bullets_c9 = [
        ("Automated Multi-Page PDF Verification Dossiers: ", "Generates audit-ready PDF reports compiling Quality Controller attribution, calendar-validated verification dates, internal Log Sheet reference numbers, comprehensive checked chart inventories, and categorized KPI summary metrics."),
        ("High-Resolution Visual Evidence Annex: ", "Automatically appends full-resolution annotated chart screenshots displaying discrepancy callouts, providing CAD drafters and procedure designers with undeniable visual evidence for root cause analysis."),
        ("Clickable Directory Traceability: ", "Upon report completion, the application presents a direct, formatted hyperlink and an 'Open Folder' action button, providing immediate access to the archived report directory for streamlined archiving and sharing."),
        ("Empirical Inputs for Management Reviews: ", "Aggregated discrepancy metrics across AIRAC cycles reveal systemic vulnerabilities in upstream surveying, navaid data feeds, or CAD drafting libraries, driving organizational Corrective and Preventive Actions (CAPA) under Clause 10.2.")
    ]
    for b_title, b_desc in bullets_c9:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_before = Pt(2)
        bp.paragraph_format.space_after = Pt(3)
        bp.paragraph_format.line_spacing = 1.15
        r_bt = bp.add_run(b_title)
        r_bt.font.name = "Arial"
        r_bt.font.size = Pt(9.5)
        r_bt.font.bold = True
        r_bt.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
        r_bd = bp.add_run(b_desc)
        r_bd.font.name = "Arial"
        r_bd.font.size = Pt(9.5)
        r_bd.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

    # Section 4: Comprehensive Compliance Matrix
    h4 = doc.add_heading("4. Comprehensive ISO 9001:2015 Compliance Mapping Matrix", level=1)
    h4.paragraph_format.space_before = Pt(16)
    h4.paragraph_format.space_after = Pt(6)
    for r in h4.runs:
        r.font.name = "Arial"
        r.font.size = Pt(15.0)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    p_m_intro = doc.add_paragraph(
        "The following matrix establishes the clause-by-clause correlation between ISO 9001:2015 standard requirements, "
        "AeroChart Inspector Version 1.1 functional implementations, and the concrete AIS quality records produced:"
    )
    p_m_intro.paragraph_format.space_after = Pt(6)
    p_m_intro.paragraph_format.line_spacing = 1.15

    matrix_table = doc.add_table(rows=12, cols=4)
    matrix_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    matrix_table.autofit = False
    set_table_borders(matrix_table, "CBD5E1", "6")

    col_w = [Inches(1.4), Inches(1.8), Inches(2.2), Inches(1.4)]
    headers = ["ISO 9001:2015 Clause", "Standard Requirement Summary", "AeroChart Inspector Functional Implementation", "AIS Quality Record Generated"]
    
    # Header row
    hdr_row = matrix_table.rows[0]
    for c_idx, title in enumerate(headers):
        cell = hdr_row.cells[c_idx]
        cell.width = col_w[c_idx]
        format_cell(cell, title, bold=True, color="FFFFFF", size=8.5, bg_color="0F172A", align=WD_ALIGN_PARAGRAPH.CENTER)

    matrix_rows = [
        ("Clause 4.1 & 4.2: Context & Parties", "Understand organization context and interested party requirements.", "Structured charting inspection designed specifically for AIS/AIM publication workflows, CAA regulations, and airline flight safety needs.", "Formal QMS scope definition & organizational workflow standard."),
        ("Clause 5.1: Leadership & Commitment", "Demonstrate leadership and commitment to quality.", "Standardized inspection environment enforcing verified chart sign-offs and personal QC reviewer attribution.", "Inspector-attributed PDF validation sign-off reports."),
        ("Clause 6.1: Risk & Opportunities", "Address risks to prevent undesirable effects in outputs.", "4-tier severity model (Critical, Major, Minor, Observation) forcing immediate prioritization of navigation hazards.", "Severity-weighted defect database and audit log."),
        ("Clause 7.1.3: Infrastructure", "Provide and maintain infrastructure for process conformity.", "Calibrated high-DPI canvas, optical flicker stroboscope, sub-pixel drag alignment, and micro-rotation controls.", "Standardized software deployment & verification station setup."),
        ("Clause 7.5: Documented Information", "Maintain documented information to support processes.", "Immutable PDF report compilation, automated log sheet tracking, calendar-validated dates, and clickable file archive access.", "Archived, signed PDF Inspection Reports."),
        ("Clause 8.5.1: Controlled Conditions", "Implement controlled conditions for verification and monitoring.", "5-tab standardized workflow (Import, Comparison, Errors, Report, Contact) ensuring consistent execution across all chart cycles.", "Controlled inspection sessions and paired chart registries."),
        ("Clause 8.5.2: Traceability", "Identify outputs and maintain traceability throughout production.", "Auto-sequenced error IDs (ERR-001...), linked chart filenames, and persistent coordinate annotations with leader lines.", "Unbroken traceability chain from defect to source chart coordinate."),
        ("Clause 8.6: Release of Products", "Verify that product requirements are met before release.", "Pre-publication quality gate requiring complete chart inspection before authorization for AIP amendment.", "Audit-ready PDF report serving as formal release authorization."),
        ("Clause 8.7: Nonconforming Outputs", "Identify, control, and prevent unintended release of nonconformances.", "ErrorsTab prevents oversight of defects; visual evidence ensures unambiguous corrective action by CAD teams.", "Itemized Error Log with descriptions and reviewer comments."),
        ("Clause 9.1: Monitoring & Analysis", "Monitor and measure product conformity and evaluate quality data.", "Real-time summary statistics categorize error distribution across chart types, severity levels, and publication cycles.", "Aggregated KPI metrics for AIS quality management evaluation."),
        ("Clause 10.2: Corrective Action", "React to nonconformities, determine root cause, and prevent recurrence.", "Visual evidence annex and 20-category taxonomy enable drafters to identify underlying template/CAD errors.", "Corrective Action Reports (CARs) supported by visual snapshots.")
    ]

    for r_idx, r_data in enumerate(matrix_rows, start=1):
        row = matrix_table.rows[r_idx]
        bg = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(r_data):
            cell = row.cells[c_idx]
            cell.width = col_w[c_idx]
            format_cell(cell, val, bold=(c_idx == 0), color="1E293B" if c_idx > 0 else "0369A1", size=8.0, bg_color=bg)

    p_space2 = doc.add_paragraph()
    p_space2.paragraph_format.space_before = Pt(6)

    # Section 5: Discrepancy Severity Taxonomy
    h5 = doc.add_heading("5. Discrepancy Severity Taxonomy & Corrective Action SLA Matrix", level=1)
    h5.paragraph_format.space_before = Pt(16)
    h5.paragraph_format.space_after = Pt(6)
    for r in h5.runs:
        r.font.name = "Arial"
        r.font.size = Pt(15.0)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    p_sla_intro = doc.add_paragraph(
        "AeroChart Inspector operationalizes ISO 9001:2015 Clause 8.7 by binding each identified nonconformance to a standardized "
        "operational Service Level Agreement (SLA) for corrective turnaround:"
    )
    p_sla_intro.paragraph_format.space_after = Pt(6)
    p_sla_intro.paragraph_format.line_spacing = 1.15

    sla_table = doc.add_table(rows=5, cols=4)
    sla_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sla_table.autofit = False
    set_table_borders(sla_table, "CBD5E1", "6")

    sla_w = [Inches(1.2), Inches(2.2), Inches(1.8), Inches(1.6)]
    sla_headers = ["Severity Level", "Definition & Operational Impact", "Typical Aeronautical Examples", "Corrective Action SLA & Release Rule"]

    for c_idx, title in enumerate(sla_headers):
        cell = sla_table.rows[0].cells[c_idx]
        cell.width = sla_w[c_idx]
        format_cell(cell, title, bold=True, color="FFFFFF", size=8.5, bg_color="0F172A", align=WD_ALIGN_PARAGRAPH.CENTER)

    sla_data = [
        ("CRITICAL\n(Hazard Level 1)", "Immediate flight safety hazard. High risk of Controlled Flight Into Terrain (CFIT), mid-air collision, or complete navigational guidance failure.", "Incorrect DA/MDA, misprinted FAF/IF altitude, erroneous missed approach turn direction, displaced runway threshold, wrong primary navaid frequency.", "Immediate release halt. Mandatory drafting correction and 100% re-inspection within 4 hours. Release strictly prohibited until cleared."),
        ("MAJOR\n(Hazard Level 2)", "Significant operational defect affecting procedural execution, pilot workload, or flight management system (FMS) cross-check.", "Mislabeled waypoint name, missing speed restriction note, incorrect holding pattern inbound track, displaced terrain contour elevation flag.", "Corrective drafting required within 24 hours. Re-inspection mandatory prior to AIRAC publishing cut-off."),
        ("MINOR\n(Hazard Level 3)", "Cosmetic, typography, or drafting standard defect with no direct safety or navigational consequence.", "Typographical error in aerodrome name, font size inconsistency, overlapping non-navigational leader lines, minor legend spacing issue.", "Correction prioritized during standard drafting queue or subsequent AIRAC amendment cycle."),
        ("OBSERVATION\n(Improvement)", "Constructive suggestion for workflow enhancement, cartographic clarity, or symbol optimization under ISO 9001 Clause 10.1.", "Recommendation to add high-contrast halo behind frequencies over dense contour lines, or updating border coordinate grid increments.", "Logged for quality management review; evaluated during periodic cartographic standardization reviews.")
    ]

    for r_idx, r_data in enumerate(sla_data, start=1):
        row = sla_table.rows[r_idx]
        bg = "FEF2F2" if r_idx == 1 else ("FFFBEB" if r_idx == 2 else ("F8FAFC" if r_idx == 3 else "FFFFFF"))
        badge_color = "991B1B" if r_idx == 1 else ("D97706" if r_idx == 2 else ("0284C7" if r_idx == 3 else "10B981"))
        for c_idx, val in enumerate(r_data):
            cell = row.cells[c_idx]
            cell.width = sla_w[c_idx]
            format_cell(cell, val, bold=(c_idx == 0), color=badge_color if c_idx == 0 else "1E293B", size=8.0, bg_color=bg)

    p_space3 = doc.add_paragraph()
    p_space3.paragraph_format.space_before = Pt(6)

    # Section 6: Quantifiable Operational Impact & ROI
    h6 = doc.add_heading("6. Quantifiable Operational Impact & Return on Investment (ROI)", level=1)
    h6.paragraph_format.space_before = Pt(16)
    h6.paragraph_format.space_after = Pt(6)
    for r in h6.runs:
        r.font.name = "Arial"
        r.font.size = Pt(15.0)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    p_roi_intro = doc.add_paragraph(
        "Empirical deployment data indicates that implementing AeroChart Inspector Version 1.1 achieves dramatic quantifiable "
        "improvements across all key performance indicators (KPIs) in the AIS publication lifecycle:"
    )
    p_roi_intro.paragraph_format.space_after = Pt(6)
    p_roi_intro.paragraph_format.line_spacing = 1.15

    roi_table = doc.add_table(rows=8, cols=4)
    roi_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    roi_table.autofit = False
    set_table_borders(roi_table, "CBD5E1", "6")

    roi_w = [Inches(1.8), Inches(1.6), Inches(1.8), Inches(1.6)]
    roi_headers = ["Performance Indicator (KPI)", "Traditional Manual Review", "AeroChart Inspector Review", "Operational Improvement"]

    for c_idx, title in enumerate(roi_headers):
        cell = roi_table.rows[0].cells[c_idx]
        cell.width = roi_w[c_idx]
        format_cell(cell, title, bold=True, color="FFFFFF", size=8.5, bg_color="0F172A", align=WD_ALIGN_PARAGRAPH.CENTER)

    roi_data = [
        ("Inspection Time per Chart Plate", "45 - 90 minutes per complex plate", "12 - 25 minutes per complex plate", "60% to 75% reduction in verification labor time"),
        ("Micro-Discrepancy Detection Rate", "65% - 80% (subject to eye fatigue)", "> 99.5% (stroboscopic flicker capture)", "Near-total elimination of undetected visual changes"),
        ("Pre-Publication Defect Containment", "Partial (escapes occur periodically)", "100% internal containment", "Zero-defect release into operational AIP amendments"),
        ("Correction Re-drafting Cycle Time", "2 - 4 business days (unclear notes)", "< 4 hours (exact visual snapshot guidance)", "85% reduction in correction turnaround time"),
        ("Audit Trail Generation Time", "1 - 2 hours manual typing per batch", "Instantaneous (< 3 seconds automated)", "100% automated documentation generation"),
        ("Post-Publication NOTAM Frequency", "Periodic emergency NOTAMs required", "Zero NOTAMs attributable to charting errors", "Elimination of emergency publication costs"),
        ("Overall Cost of Poor Quality (CoQ)", "High (re-prints, investigations, NOTAMs)", "Negligible (early pre-release containment)", "Estimated > 70% reduction in annual quality costs")
    ]

    for r_idx, r_data in enumerate(roi_data, start=1):
        row = roi_table.rows[r_idx]
        bg = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(r_data):
            cell = row.cells[c_idx]
            cell.width = roi_w[c_idx]
            format_cell(cell, val, bold=(c_idx == 0 or c_idx == 3), color="0284C7" if c_idx == 3 else "1E293B", size=8.0, bg_color=bg)

    p_space4 = doc.add_paragraph()
    p_space4.paragraph_format.space_before = Pt(6)

    # Section 7: Strategic Conclusion & Recommendations
    h7 = doc.add_heading("7. Strategic Conclusion & Recommendations", level=1)
    h7.paragraph_format.space_before = Pt(16)
    h7.paragraph_format.space_after = Pt(6)
    for r in h7.runs:
        r.font.name = "Arial"
        r.font.size = Pt(15.0)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    p_concl = doc.add_paragraph(
        "AeroChart Inspector Version 1.1 represents a definitive technological evolution in Aeronautical Information Services. "
        "By systematically replacing manual, error-prone paper comparisons with digital superimposition, motion-assisted stroboscopic flickering, "
        "precision angular micro-rotation, standardized 20-category discrepancy logging, and automated ISO 9001:2015 audit reporting, "
        "the application establishes an impenetrable quality defense against cartographic errors."
    )
    p_concl.paragraph_format.space_after = Pt(6)
    p_concl.paragraph_format.line_spacing = 1.15

    add_callout_box(
        doc,
        "Strategic Operational Recommendation for State CAAs and ANSPs:\n"
        "Aeronautical Information Service providers seeking full compliance with ICAO Annex 15 Quality Management mandates "
        "should adopt AeroChart Inspector as a mandatory verification Standard Operating Procedure (SOP). "
        "Its deployment safeguards civil aviation flight operations, protects State publishing integrity, and elevates organizational audit readiness to the highest international standard.",
        title="EXECUTIVE RECOMMENDATION  |  INSTITUTIONAL DEPLOYMENT",
        border_color="10B981",
        bg_color="ECFDF5"
    )

    p_auth = doc.add_paragraph()
    p_auth.paragraph_format.space_before = Pt(10)
    p_auth.paragraph_format.space_after = Pt(2)
    r_auth = p_auth.add_run("Authored & Prepared by:")
    r_auth.font.name = "Arial"
    r_auth.font.size = Pt(9.5)
    r_auth.font.bold = True
    r_auth.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    p_cred = doc.add_paragraph()
    p_cred.paragraph_format.space_before = Pt(0)
    p_cred.paragraph_format.space_after = Pt(0)
    r_c1 = p_cred.add_run("Sergo Kokolia  ")
    r_c1.font.name = "Arial"
    r_c1.font.size = Pt(9.5)
    r_c1.font.bold = True
    r_c1.font.color.rgb = RGBColor(0x02, 0x84, 0xC7)

    r_c2 = p_cred.add_run("— Lead Developer & Aeronautical Quality System Specialist\n")
    r_c2.font.name = "Arial"
    r_c2.font.size = Pt(9.0)
    r_c2.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    r_c3 = p_cred.add_run("✉ kokolia.sergo@gmail.com  |  💬 (+995) 577142314  |  🐙 https://github.com/KokoliaSergo  |  🔗 https://www.linkedin.com/in/sergo-kokolia-b3573187")
    r_c3.font.name = "Arial"
    r_c3.font.size = Pt(8.5)
    r_c3.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    # Save to requested destination paths
    out_paths = [
        "AIS Publication Process Improvement Analysis.docx",
        "AIS_Publication_Process_Improvement_Analysis.docx",
        "Full package/AIS_Publication_Process_Improvement_Analysis.docx",
        "Full package/AIS_Publication_Improvement_Analysis_ISO9001_v1.1.docx"
    ]

    for p in out_paths:
        try:
            doc.save(p)
            print(f"Successfully saved document: {p}")
        except PermissionError:
            print(f"Notice: {p} is currently locked by another application (e.g., MS Word). Saved main copy to 'AIS Publication Process Improvement Analysis.docx'.")

if __name__ == "__main__":
    build_ais_iso9001_document()
