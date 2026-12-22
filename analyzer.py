"""Parse a log, classify errors and warnings, flag unusual time windows, plot results."""
import re
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline

LINE = re.compile(r"^(\S+ \S+) (INFO|WARNING|ERROR): (.*)$")

def parse(path):
    with open(path) as f:
        rows = [m.groups() for line in f if (m := LINE.match(line.strip()))]
    df = pd.DataFrame(rows, columns=["timestamp", "level", "message"])
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    return df

def clean(text):
    return re.sub(r"\d+", " ", text.lower())

def train(path="training_data.csv"):
    data = pd.read_csv(path)
    X_train, X_test, y_train, y_test = train_test_split(
        data.message, data.category, test_size=0.25, stratify=data.category, random_state=42)
    model = make_pipeline(TfidfVectorizer(preprocessor=clean), LogisticRegression(max_iter=1000))
    model.fit(X_train, y_train)
    print(classification_report(y_test, model.predict(X_test)))
    return model

def detect_anomalies(df):
    counts = pd.crosstab(df.timestamp.dt.floor("5min"), df.level)
    counts = counts.reindex(columns=["INFO", "WARNING", "ERROR"], fill_value=0)
    forest = IsolationForest(contamination=0.05, random_state=42)
    counts["anomaly"] = forest.fit_predict(counts) == -1
    # z-score: how many standard deviations each window's errors are from the average
    errors = counts.ERROR.to_numpy(dtype=float)
    spread = np.std(errors)
    z = (errors - np.mean(errors)) / spread if spread else np.zeros_like(errors)
    counts["error_zscore"] = np.round(z, 2)
    return counts

def main(log_path):
    df = parse(log_path)
    if df.empty:
        sys.exit("No matching log lines found.")
    issues = df[df.level != "INFO"].copy()
    if not issues.empty:
        issues["category"] = train().predict(issues.message)
        issues.to_csv("issues.csv", index=False)
    windows = detect_anomalies(df)
    print("Unusual 5-minute windows:\n", windows[windows.anomaly])

    fig, (a, b) = plt.subplots(2, 1, figsize=(10, 7))
    a.plot(windows.index, windows.ERROR, label="errors")
    bad = windows[windows.anomaly]
    a.scatter(bad.index, bad.ERROR, color="red", label="anomaly")
    a.set_title("Errors per 5 minutes")
    a.legend()
    if not issues.empty:
        issues.category.value_counts().plot.bar(ax=b, title="Issues by category")
    plt.tight_layout()
    plt.savefig("report.png")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "sample.log")
