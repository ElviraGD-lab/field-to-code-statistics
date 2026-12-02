# Lesson 1.1. The workplace
# Checks that the environment and the data are in place.
# Run from the folder statistics-lessons:  python ch01/01_01_workplace.py

from pathlib import Path
import sys

import pandas as pd

# 1. Which Python and which pandas are running this script
print("Python:", sys.version.split()[0])
print("pandas:", pd.__version__)

# 2. Where the data file should be, written relative to the working folder
towers_file = Path("data") / "towers.csv"
print("Data file:", towers_file)
print("Found:", towers_file.exists())
