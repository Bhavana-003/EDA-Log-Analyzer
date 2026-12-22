# EDA Log Analyzer and Failure Detection

Extracts errors, warnings and timestamps from EDA-style logs, classifies them (TF-IDF + Logistic Regression), flags unusual 5-minute windows (Isolation Forest) and plots the results.

## Run
    pip install -r requirements.txt
    python generate_logs.py
    python analyzer.py sample.log

Outputs: `issues.csv`, `report.png`.

## Limitations
- All data is synthetic. Classifier scores are very high because messages come from a few templates, so they say nothing about real-world accuracy.
- Expects lines like `YYYY-MM-DD HH:MM:SS LEVEL: message`.
- Isolation Forest is set to flag about 5% of windows, even in a healthy log.

Built with AI assistance.
