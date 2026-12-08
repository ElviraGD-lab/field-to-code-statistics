# Lesson 2. What one row of a table means
# Question: what does one row of the IFN4 tree table describe?
# Run from the folder statistics-lessons:  python ch02/02_one_row.py

import pandas as pd

# Step 1. Open the table and look at its size
trees = pd.read_csv("data/ifn4_asturias_trees.csv")
print(trees.shape)

# Step 2. The names of the columns
print(trees.columns)

# Step 3. One row as a whole
print(trees.iloc[0])

# Step 4. Test: if one row were one tree, tree number 1 would appear once
tree_1 = trees.query("tree_number == 1")
print(tree_1.shape)

# Step 5. Test: does the pair plot + tree number appear only once?
pairs = trees[["plot_id", "tree_number"]].drop_duplicates()
print(pairs.shape)

# Step 6. Test: are there rows of trees cut after IFN3 (stumps)?
stumps = trees.query("ifn4_tree == 0")
print(stumps.shape)

# Step 7. What a stump row looks like: one plot that has one
plot_0446 = trees.query("plot_id == '0446-A1'")
print(plot_0446[["plot_id", "tree_number", "ifn3_tree", "ifn4_tree", "diameter1_mm", "height_m"]])
