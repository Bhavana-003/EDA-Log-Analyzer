# EDA Log Analyzer and Failure Detection

A Python-based log analysis tool that extracts errors, warnings, and timestamps from EDA-style log files, classifies log messages using Machine Learning, detects unusual activity, and generates visual reports.

## Features

- Extracts timestamps, warnings, and errors from log files.
- Classifies log messages using TF-IDF and Logistic Regression.
- Detects unusual activity in 5-minute time windows using Isolation Forest.
- Exports detected issues into a CSV file.
- Generates a visualization of log activity and anomalies.

## Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- TF-IDF
- Logistic Regression
- Isolation Forest
- Matplotlib

## Project Structure

```text
EDA-Log-Analyzer/
├── analyzer.py
├── generate_logs.py
├── training_data.csv
├── sample.log
├── requirements.txt
├── issues.csv
├── report.png
└── README.md
```

## Installation and Execution

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Generate sample log data:

```bash
python generate_logs.py
```

Run the analyzer:

```bash
python analyzer.py sample.log
```

## Sample Outputs

The analyzer generates:

- **issues.csv** – Contains detected log issues.
- **report.png** – Visualization of log activity and detected anomalies.

### Report Preview

![EDA Log Analyzer Report](report.png)

## Limitations

- The training and test datasets are synthetic. High classifier scores on this data do not represent real-world accuracy.
- The analyzer expects log entries in the format `YYYY-MM-DD HH:MM:SS LEVEL: message`.
- Isolation Forest is configured to flag approximately 5% of windows as anomalies, which can include normal activity.
- Further validation with real-world EDA logs is required.

## Future Improvements

- Support additional EDA log formats.
- Train and evaluate the classifier using real-world datasets.
- Improve anomaly detection and reduce false positives.
- Develop more advanced failure classification techniques.

## Acknowledgement

Built with AI assistance as a machine learning and log analysis project.
