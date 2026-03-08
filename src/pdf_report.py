from __future__ import annotations

from pathlib import Path
from typing import Dict

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas


def generate_pdf_report(summary: Dict[str, object], output_path: str | Path) -> None:
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    c = canvas.Canvas(str(output_path), pagesize=A4)
    width, height = A4

    x = 20 * mm
    y = height - 20 * mm

    c.setFont("Helvetica-Bold", 16)
    c.drawString(x, y, "Student Performance Report")

    y -= 12 * mm
    c.setFont("Helvetica", 11)

    stats = summary["general_statistics"]
    top_student = summary["top_student"]
    subject_means = summary["subject_means"]
    ranking = summary["ranking"]

    lines = [
        f"Mean average: {stats['mean_average']}",
        f"Max average: {stats['max_average']}",
        f"Min average: {stats['min_average']}",
        f"Top student: {top_student['name']} ({top_student['average']})",
        f"Passed students: {summary['passed_students']}",
        f"Failed students: {summary['failed_students']}",
        "",
        "Subject means:",
        f"- Math: {subject_means['math']}",
        f"- Physics: {subject_means['physics']}",
        f"- Programming: {subject_means['programming']}",
        "",
        "Ranking:",
    ]

    for line in lines:
        c.drawString(x, y, line)
        y -= 7 * mm

    for item in ranking:
        if y < 20 * mm:
            c.showPage()
            y = height - 20 * mm
            c.setFont("Helvetica", 11)

        c.drawString(x + 5 * mm, y, f"{item['position']}. {item['name']} - {item['average']}")
        y -= 6 * mm

    c.save()