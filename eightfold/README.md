# Multi-Source Candidate Data Transformer

## Overview

This project reads candidate information from two sources:

- CSV (structured data)
- Resume (TXT or PDF)

It transforms both into a single canonical JSON profile using Pydantic validation.

---

## Features

- CSV parsing
- Resume parsing (TXT and PDF)
- Deterministic identity matching
  - Email first
  - Phone second
- Field merging
- Confidence score for every field
- JSON export
- Command Line Interface
- Basic validation with Pydantic

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Run

TXT Resume

```bash
python main.py --csv data/candidates.csv --resume data/resume.txt
```

PDF Resume

```bash
python main.py --csv data/candidates.csv --resume data/resume.pdf
```

Specify output file

```bash
python main.py \
--csv data/candidates.csv \
--resume data/resume.pdf \
--output profile.json
```

---

## Confidence Scores

| Source | Score |
|----------|-------|
| Resume | 0.95 |
| CSV | 0.80 |
| Combined Skills | 0.90 |

---

## Identity Matching

1. Match using Email
2. If email unavailable, match using Phone
3. If mismatch is detected, the pipeline raises an error.

---

## Output

The final candidate profile is exported as JSON.

Example:

```json
{
  "candidate": {
    "name": "...",
    "email": "...",
    "skills": []
  },
  "confidence": {
    "name": 0.95
  }
}
```