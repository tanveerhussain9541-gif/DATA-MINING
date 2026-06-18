# Week 2 Requirement Document

## Scope
- Build a simple University data warehouse in MySQL.
- Use mysql.connector from Python.
- Create one fact table and four dimension tables.

## Business Process
- Examination

## Dimensions
- Date
- Student
- Examination center
- Subject

## Fact Table
- fact_university(
	exam_id,
    date_id,
    student_id,
    center_id,
    subject_id,
    marks_obtained,
    max_marks
)

## Content Summary
- Sample dataset type: University Examination.
- Star schema structure: 1 fact + 4 dimensions.
- Technology: Python + mysql.connector + MySQL.
