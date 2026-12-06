
import os
import subprocess
import sys
import pandas as pd

def test_dataset_exists():
    assert os.path.exists("student_performance.csv")

def test_dataset_columns_and_rows():
    df = pd.read_csv("student_performance.csv")

    assert list(df.columns) == [
        "Group", "Study_Hours", "Test_Score"
    ]
    assert len(df) == 30

def test_all_groups_exist():
    df = pd.read_csv("student_performance.csv")

    assert set(df["Group"]) == {"A", "B", "C"}

def test_analysis_runs_successfully():
    env = os.environ.copy()
    env["MPLBACKEND"] = "Agg"

    result = subprocess.run(
        [sys.executable, "exploratory_statistics.py"],
        capture_output=True,
        text=True,
        env=env
    )

    assert result.returncode == 0
    assert "Exploratory Statistics Analysis Completed!" in result.stdout

def test_plots_are_generated():
    assert os.path.exists("scatter_plot.png")
    assert os.path.exists("boxplot.png")
