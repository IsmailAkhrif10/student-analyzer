from __future__ import annotations

import json
from pathlib import Path

from analyzer import build_summary, load_data
from charts import generate_average_histogram, generate_subject_means_chart
from pdf_report import generate_pdf_report


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]

    csv_path = project_root / "data" / "students.csv"
    reports_dir = project_root / "reports"

    histogram_path = reports_dir / "average_histogram.png"
    subject_means_path = reports_dir / "subject_means.png"
    pdf_path = reports_dir / "student_report.pdf"
    json_path = reports_dir / "summary.json"

    df = load_data(csv_path)
    summary = build_summary(df)

    generate_average_histogram(df, histogram_path)
    generate_subject_means_chart(df, subject_means_path)
    generate_pdf_report(summary, pdf_path)

    reports_dir.mkdir(parents=True, exist_ok=True)
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=4)

    print("Project executed successfully.")
    print(f"PDF report: {pdf_path}")
    print(f"JSON summary: {json_path}")
    print(f"Histogram: {histogram_path}")
    print(f"Subject means chart: {subject_means_path}")


if __name__ == "__main__":
    main()