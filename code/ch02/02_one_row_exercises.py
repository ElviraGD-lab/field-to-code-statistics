# Lesson 2. Exercises
import pandas as pd

trees = pd.read_csv("data/ifn4_asturias_trees.csv")

# Exercise 1. Does the plot number alone make a row unique?
plots = trees[["plot_id"]].drop_duplicates()
print(plots.shape)

# Exercise 2. Plot 0743-A1: which rows are stumps, new trees, trees measured twice?
plot_0743 = trees.query("plot_id == '0743-A1'")
print(plot_0743[["plot_id", "tree_number", "ifn3_tree", "ifn4_tree", "diameter1_mm", "height_m"]])
