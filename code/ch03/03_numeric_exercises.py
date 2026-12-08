# Lesson 3. Exercises
import pandas as pd

trees = pd.read_csv("data/ifn4_asturias_trees.csv")

# Exercise 1. The second diameter in centimetres; the largest one
trees["diameter2_cm"] = trees["diameter2_mm"] / 10
print(trees["diameter2_cm"].max())

# Exercise 2. Plot 0743-A1: how many trees were measured (repeats lesson 2)
plot_0743 = trees.query("plot_id == '0743-A1'")
measured_0743 = plot_0743.query("ifn4_tree > 0")
print(measured_0743.shape)

# Exercise 3. Trees lower than 5 m
low = trees.query("height_m < 5")
print(low.shape)
