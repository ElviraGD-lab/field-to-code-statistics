# Lesson 1. The workplace
# Check the tool before we measure: is this the book environment,
# and does it give an answer we already know?
# Run from the folder statistics-lessons:  python ch01/01_workplace.py

# Step 1. Which Python and which pandas are we using?
import sys
import pandas as pd

print("Python:", sys.version.split()[0])
print("pandas:", pd.__version__)

# Step 2. A known answer: three tree heights in metres added together
print("Sum of heights, m:", 18.0 + 21.0 + 24.0)
