# Lesson 1.1. Solution of exercise 1 (exercises 2 and 3 are done in the terminal)
# Run from the folder statistics-lessons:  python ch01/01_01_exercises.py

from pathlib import Path

spans_file = Path("data") / "spans.csv"
print("Data file:", spans_file)
print("Found:", spans_file.exists())
