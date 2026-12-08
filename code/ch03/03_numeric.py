# Lesson 3. Numeric variables
# Question: which columns of the tree table are real numbers we can calculate with,
# and what can we do with them?
# Run from the folder statistics-lessons:  python ch03/03_numeric.py

import pandas as pd

trees = pd.read_csv("data/ifn4_asturias_trees.csv")

# Step 1. How pandas stores each column
print(trees.dtypes)

# Step 2. One column: one variable
print(trees["diameter1_mm"])

# Step 3. Two trees of plot 0446-A1 side by side
plot_0446 = trees.query("plot_id == '0446-A1'")
print(plot_0446.iloc[0])
print(plot_0446.iloc[6])

# Step 4. A difference that means something, and one that does not
print(plot_0446["diameter1_mm"].iloc[6] - plot_0446["diameter1_mm"].iloc[0])
print(plot_0446["species_code"].iloc[6] - plot_0446["species_code"].iloc[0])

# Step 5. Change the unit: millimetres to centimetres, as a new column
trees["diameter1_cm"] = trees["diameter1_mm"] / 10
plot_0446 = trees.query("plot_id == '0446-A1'")
print(plot_0446[["plot_id", "tree_number", "diameter1_mm", "diameter1_cm"]])

# Step 6. The largest and the smallest height
print(trees["height_m"].max())
print(trees["height_m"].min())

# Step 7. Comparing with a threshold: trees taller than 30 m
tall = trees.query("height_m > 30")
print(tall.shape)

# Step 8. A count: how many trees were measured on plot 0446-A1
measured_0446 = plot_0446.query("ifn4_tree > 0")
print(measured_0446.shape)
