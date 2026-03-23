from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os
import json
import textwrap

from app.services.report_service import generate_reports


# =========================
# CLEAN TEXT
# =========================
def clean_text(text: str):
    if not text:
        return ""

    # Fix escaped characters
    text = text.replace("\\n", "\n")
    text = text.replace("\\t", " ")
    text = text.replace('\\"', '"')

    return text


# =========================
# PARSE CONTENT SAFELY
# =========================
def format_content(content):
    """
    Handles:
    - dict
    - JSON string
    - normal string
    """

    if isinstance(content, dict):
        return json.dumps(content, indent=2)

    if isinstance(content, str):
        try:
            # Try parsing JSON string
            parsed = json.loads(content)
            return json.dumps(parsed, indent=2)
        except:
            return content

    return str(content)


# =========================
# DRAW WRAPPED TEXT
# =========================
def draw_wrapped_text(c, text, x, y, max_chars=90):
    lines = text.split("\n")

    for line in lines:
        wrapped = textwrap.wrap(line, max_chars)

        for w in wrapped:
            if y < 50:
                c.showPage()
                c.setFont("Helvetica", 10)  # reset font after page break
                y = 800

            c.drawString(x, y, w)
            y -= 15

    return y


# =========================
# MAIN PDF FUNCTION
# =========================
def export_full_report_pdf(db, project_id: str, analysis_id: str, run_id: str):
    """
    Generate clean PDF using SAME data as report endpoint
    """

    reports = generate_reports(db, project_id, analysis_id, run_id)

    if not reports:
        return None

    path = f"storage/reports/{project_id}_{analysis_id}_{run_id}.pdf"
    os.makedirs(os.path.dirname(path), exist_ok=True)

    c = canvas.Canvas(path, pagesize=A4)

    y = 800

    # Title
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "Full Report")
    y -= 30

    # Metadata
    c.setFont("Helvetica", 10)
    c.drawString(50, y, f"Project: {project_id}")
    y -= 15
    c.drawString(50, y, f"Analysis: {analysis_id}")
    y -= 15
    c.drawString(50, y, f"Run: {run_id}")
    y -= 30

    # Loop reports
    for report in reports:

        # Section header
        c.setFont("Helvetica-Bold", 11)
        c.drawString(50, y, f"--- {report.type.upper()} ---")
        y -= 20

        c.setFont("Helvetica", 10)

        # ✅ FIXED CONTENT HANDLING
        formatted = format_content(report.content)
        formatted = clean_text(formatted)

        y = draw_wrapped_text(c, formatted, 60, y)

        y -= 20

    c.save()

    return path