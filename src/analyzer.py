from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Tuple

import pandas as pd


REQUIRED_COLUMNS = ["name", "math", "physics", "programming"]


def load_data(csv_path: str | Path) -> pd.DataFrame:
    """
    Load student data from CSV and validate required columns.
    """
    csv_path = Path(csv_path)
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    df = pd.read_csv(csv_path)

    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    return df


def add_average_column(df: pd.DataFrame) -> pd.DataFrame:
    """
    Return a copy of the dataframe with an 'average' column.
    """
    result = df.copy()
    result["average"] = result[["math", "physics", "programming"]].mean(axis=1)
    return result


def get_general_statistics(df: pd.DataFrame) -> Dict[str, float]:
    """
    Compute overall statistics from the average column.
    """
    df = add_average_column(df)

    return {
        "mean_average": round(float(df["average"].mean()), 2),
        "max_average": round(float(df["average"].max()), 2),
        "min_average": round(float(df["average"].min()), 2),
    }


def get_top_student(df: pd.DataFrame) -> Tuple[str, float]:
    """
    Return the student with the highest average.
    """
    df = add_average_column(df)
    top_row = df.sort_values(by="average", ascending=False).iloc[0]
    return str(top_row["name"]), round(float(top_row["average"]), 2)


def get_passed_and_failed(df: pd.DataFrame, pass_mark: float = 5.0) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    Split dataframe into passed and failed students according to average.
    """
    df = add_average_column(df)
    passed = df[df["average"] >= pass_mark].copy()
    failed = df[df["average"] < pass_mark].copy()
    return passed, failed


def get_ranking(df: pd.DataFrame) -> pd.DataFrame:
    """
    Return students ranked by average descending.
    """
    df = add_average_column(df)
    ranking = df.sort_values(by="average", ascending=False).reset_index(drop=True)
    ranking.index = ranking.index + 1
    return ranking


def get_subject_means(df: pd.DataFrame) -> Dict[str, float]:
    """
    Return average grade per subject.
    """
    return {
        "math": round(float(df["math"].mean()), 2),
        "physics": round(float(df["physics"].mean()), 2),
        "programming": round(float(df["programming"].mean()), 2),
    }


def build_summary(df: pd.DataFrame) -> Dict[str, object]:
    """
    Build a summary dictionary for reporting.
    """
    stats = get_general_statistics(df)
    top_name, top_avg = get_top_student(df)
    passed, failed = get_passed_and_failed(df)
    subject_means = get_subject_means(df)
    ranking_df = get_ranking(df)

    ranking_list: List[Dict[str, object]] = []
    for position, row in ranking_df.iterrows():
        ranking_list.append({
            "position": int(position),
            "name": str(row["name"]),
            "average": round(float(row["average"]), 2),
        })

    return {
        "general_statistics": stats,
        "top_student": {
            "name": top_name,
            "average": top_avg,
        },
        "passed_students": int(len(passed)),
        "failed_students": int(len(failed)),
        "subject_means": subject_means,
        "ranking": ranking_list,
    }