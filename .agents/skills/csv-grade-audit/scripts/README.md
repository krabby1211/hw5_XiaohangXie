# Week 5: CSV Grade Audit Skill

## What this skill does

This project builds a reusable AI skill called `csv-grade-audit`. The skill audits a student grade CSV file, checks for missing or invalid scores, and produces a short report with summary statistics.

## Why I chose this skill

I chose this skill because grade data auditing requires deterministic processing. A language model can explain the results, but Python is better for reading CSV files, checking missing values, detecting invalid scores, and calculating statistics accurately.

## How to use it

Run the script with a CSV file:

```bash
python .agents/skills/csv-grade-audit/scripts/audit.py sample_grades.csv

What the script does

The Python script:

reads the CSV file
counts rows and columns
lists column names
detects missing values
calculates summary statistics for numeric columns
checks whether scores are outside the valid range of 0 to 100
Test case

I tested the skill using sample_grades.csv, which includes one missing value in assignment_2.

What worked well

The script successfully produced a clear audit report and identified missing values in the student grade data.

Limitations

This skill does not assign final grades, curve scores, or make subjective academic judgments. It only audits the structure and quality of the CSV data.

Video Walkthrough

Video link: [https://youtu.be/V9ON1j0BJWY]