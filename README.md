# Team project · Introduction to Programming with Python

MSc Applied Informatics · Harokopio University of Athens · 2026–27

> **Team:** team-energy3
> **Members:** Athanasia Tolidou (@ap25011), Ioannis Panagiotis Kefalakis (@j-kef)
> **Theme:** Building energy-use tracker

## What this application does

This app helps campus staff track monthly electricity usage for each building. It calculates electricity costs and helps staff identify buildings with high energy usage. 

## How to run it

```bash
python -m pip install -r requirements.txt
python -m app            # runs the application (from week 2)
python -m pytest         # runs the tests (from week 2)
```

## Project structure

```
app/            your application code (from week 2)
tests/          your automated tests (from week 2)
members/        one file per team member (week 1)
data/           data files the application reads and writes (from week 4)
```

## How we work

Read [CONTRIBUTING.md](CONTRIBUTING.md) before your first change. In short:
**nobody pushes to `main`**. Every change is a branch, then a pull request, then a review by a teammate, then a merge.

## Weekly deliverables

| Week | Date | Deliverable |
|---|---|---|
| 1 | 24 Nov | Every member: one merged PR (`members/<name>.py`) and one written review |
| 2 | 1 Dec | First functions in `app/`, each with at least one test |
| 3 | 8 Dec | Records stored in lists/dicts; tests written before the code |
| 4 | 15 Dec | Code split into modules; data saved to and loaded from a file; bad input handled |
| 5 | 22 Dec | Code refactored into classes; GitHub Actions runs the tests on every PR |
| 6 | 12 Jan | A pandas analysis of your data with one chart |
| 7 | 19 Jan | Final demo |
