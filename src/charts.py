from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from analyzer import add_average_column, get_subject_means


def generate_average_histogram(df: pd.DataFrame, output_path: str | Path) -> None:
    """
    Generate histogram of student averages.
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    df = add_average_column(df)

    plt.figure(figsize=(8, 5))
    plt.hist(df["average"], bins=5, edgecolor="black")
    plt.title("Distribution of Student Averages")
    plt.xlabel("Average Grade")
    plt.ylabel("Number of Students")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()


def generate_subject_means_chart(df: pd.DataFrame, output_path: str | Path) -> None:
    """
    Generate bar chart of average per subject.
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    means = get_subject_means(df)
    subjects = list(means.keys())
    values = list(means.values())

    plt.figure(figsize=(8, 5))
    plt.bar(subjects, values, edgecolor="black")
    plt.title("Average Grade by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Average Grade")
    plt.ylim(0, 10)
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()