from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from analyzer import (
    add_average_column,
    build_summary,
    get_general_statistics,
    get_passed_and_failed,
    get_ranking,
    get_top_student,
    load_data,
)


def test_load_data(tmp_path: Path):
    csv_file = tmp_path / "students.csv"
    csv_file.write_text(
        "name,math,physics,programming\nAna,8,7,9\nLuis,5,6,5\n",
        encoding="utf-8",
    )

    df = load_data(csv_file)
    assert list(df.columns) == ["name", "math", "physics", "programming"]
    assert len(df) == 2


def test_add_average_column(tmp_path: Path):
    csv_file = tmp_path / "students.csv"
    csv_file.write_text(
        "name,math,physics,programming\nAna,8,7,9\n",
        encoding="utf-8",
    )

    df = load_data(csv_file)
    result = add_average_column(df)

    assert "average" in result.columns
    assert round(float(result.loc[0, "average"]), 2) == 8.0


def test_get_general_statistics(tmp_path: Path):
    csv_file = tmp_path / "students.csv"
    csv_file.write_text(
        "name,math,physics,programming\nAna,8,7,9\nLuis,5,6,5\n",
        encoding="utf-8",
    )

    df = load_data(csv_file)
    stats = get_general_statistics(df)

    assert stats["mean_average"] == 6.67
    assert stats["max_average"] == 8.0
    assert stats["min_average"] == 5.33


def test_get_top_student(tmp_path: Path):
    csv_file = tmp_path / "students.csv"
    csv_file.write_text(
        "name,math,physics,programming\nAna,8,7,9\nLuis,5,6,5\nCarlos,10,9,10\n",
        encoding="utf-8",
    )

    df = load_data(csv_file)
    top_name, top_avg = get_top_student(df)

    assert top_name == "Carlos"
    assert top_avg == 9.67


def test_get_passed_and_failed(tmp_path: Path):
    csv_file = tmp_path / "students.csv"
    csv_file.write_text(
        "name,math,physics,programming\nAna,8,7,9\nPablo,2,3,4\n",
        encoding="utf-8",
    )

    df = load_data(csv_file)
    passed, failed = get_passed_and_failed(df)

    assert len(passed) == 1
    assert len(failed) == 1
    assert passed.iloc[0]["name"] == "Ana"
    assert failed.iloc[0]["name"] == "Pablo"


def test_get_ranking(tmp_path: Path):
    csv_file = tmp_path / "students.csv"
    csv_file.write_text(
        "name,math,physics,programming\nAna,8,7,9\nLuis,5,6,5\nCarlos,10,9,10\n",
        encoding="utf-8",
    )

    df = load_data(csv_file)
    ranking = get_ranking(df)

    assert ranking.iloc[0]["name"] == "Carlos"
    assert ranking.iloc[1]["name"] == "Ana"
    assert ranking.iloc[2]["name"] == "Luis"


def test_build_summary(tmp_path: Path):
    csv_file = tmp_path / "students.csv"
    csv_file.write_text(
        "name,math,physics,programming\nAna,8,7,9\nLuis,5,6,5\nCarlos,10,9,10\n",
        encoding="utf-8",
    )

    df = load_data(csv_file)
    summary = build_summary(df)

    assert "general_statistics" in summary
    assert "top_student" in summary
    assert "ranking" in summary
    assert summary["top_student"]["name"] == "Carlos"