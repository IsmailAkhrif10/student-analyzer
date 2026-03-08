# Student Analyzer

## Description

Student Analyzer is a Python project that reads student grades from a CSV file, computes statistics, generates charts, and creates a PDF report.

## Features

- Load data from CSV
- Calculate average grades
- Detect passed and failed students
- Create student ranking
- Generate charts with matplotlib
- Generate PDF report with reportlab
- Unit testing with pytest

## Project structure

```text
student-analyzer/
│
├── data/
│   └── students.csv
├── reports/
├── src/
│   ├── __init__.py
│   ├── analyzer.py
│   ├── charts.py
│   ├── pdf_report.py
│   └── main.py
├── tests/
│   └── test_analyzer.py
├── requirements.txt
└── README.md