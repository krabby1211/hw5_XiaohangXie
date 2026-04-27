---
name: csv-grade-audit
description: Audits a student grade CSV file, detects missing or invalid scores, computes summary statistics, and produces a short quality report. Use when the user asks to inspect, validate, or summarize tabular student grade data.
---

# CSV Grade Audit Skill

## When to use this skill

Use this skill when the user provides or references a CSV file that contains student grade data and wants to:

- check for missing values
- validate score ranges
- summarize the data
- audit data quality

## When not to use this skill

Do not use this skill when:

- the input is not a CSV file
- the task involves subjective grading or evaluation
- the user wants to modify or change grades
- the task is unrelated to structured tabular data

## Expected inputs

A CSV file containing student grade data. Typical columns may include:

- student_name
- assignment_1
- assignment_2
- final_exam

## Step-by-step instructions

1. Identify the CSV file provided by the user.
2. Run the Python script located in the `scripts/` folder.
3. Load the CSV file using pandas.
4. Count the number of rows and columns.
5. List all column names.
6. Detect missing values in each column.
7. Select numeric columns and compute summary statistics.
8. Check whether any scores are outside the valid range (0–100).
9. Generate a clear audit report.

## Expected output format

The output should be a structured report including:

- file name
- number of rows and columns
- column names
- missing values per column
- summary statistics for numeric columns
- invalid score warnings (if any)

## Important limitations

- This skill does not assign or adjust grades.
- It does not perform subjective evaluation.
- It only analyzes the structure and quality of the data.
- It assumes the CSV format is readable.