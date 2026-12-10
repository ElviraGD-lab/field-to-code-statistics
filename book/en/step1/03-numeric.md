---
title: "Lesson 3. Numeric variables"
site:
  hide_footer_links: true
---

In lesson 2 we found out what one row of the tree table describes: a record of a tree on a plot. Now we look at the table from the other side, by columns.

Each column is one property recorded for every row: diameter, height, species. In statistics such a property is called a **variable**: its value varies from row to row. In GIS we know it under another name: a field of the attribute table, an **attribute**. One cell is the **value** of the variable in one row.

Can we calculate with any variable? In lesson 2 we saw that pandas showed the species code as `72.0` – to all appearances an ordinary number. But subtracting one species from another is clearly meaningless. So some numbers in the table are real quantities we can calculate with, while others are only written in digits. Today's question: **how do we tell them apart, and what can we do with real numbers?** Everything that follows depends on the answer. Every calculation in the book – a mean, a spread, a relationship, a model – is done only with real numbers.

## The question and a guess

**Question:** which columns of the tree table are numeric variables we can calculate with?

**Guess:** numeric variables are the columns in which pandas stores numbers.

If the guess is right, two things must hold:

1. Every column in which pandas stores numbers is a numeric variable.
2. For any such column, arithmetic gives a meaningful answer. For example, the difference between the values of two trees measures something.

We check.

## The data and the file

The table is the same as in lesson 2: `data/ifn4_asturias_trees.csv`, the trees of the open IFN4 database for Asturias. We work in a new file, `ch03/03_numeric.py`. Each step is added to the end of the file, and the whole file is run:

```bash
python ch03/03_numeric.py
```

Under each step, only the new part of the output is shown. The start of the file reads the table, as in lesson 2:

```python
# Lesson 3. Numeric variables
# Question: which columns of the tree table are real numbers we can calculate with,
# and what can we do with them?
# Run from the folder statistics-lessons:  python ch03/03_numeric.py

import pandas as pd

trees = pd.read_csv("data/ifn4_asturias_trees.csv")
```

## Step 1. In which columns pandas stores numbers

The first consequence of the guess is about how pandas stores the columns. So the first thing to do is to see that.

```python
# Step 1. How pandas stores each column
print(trees.dtypes)
```

```text
plot_id             str
tree_number       int64
ifn3_tree         int64
ifn4_tree         int64
species_code    float64
diameter1_mm    float64
diameter2_mm    float64
height_m        float64
quality         float64
form            float64
dtype: object
```

**What the code says**

**`trees.dtypes`**
"From the table `trees`, take the storage types of the columns." This is a property, without brackets, like `shape` and `columns` in lesson 2. *dtype* comes from *data type*.

**In the output** is the storage type of each column. There are three of them:
- **`str`** – text;
- **`int64`** – whole numbers;
- **`float64`** – numbers that can have a fractional part.

`64` is how much memory is set aside for one number. That does not matter to us now.

**Interim result.** Only `plot_id` is stored as text. pandas stores the other nine columns as numbers. If the guess is right, the table has nine numeric variables.

This also answers the question from lesson 2: why the species code is shown as `72.0`. The column `species_code` is stored as `float64`, although the codes are whole numbers. It has empty cells (for the stumps), and an ordinary column of whole numbers (`int64`) has no room for an empty cell. So as soon as an empty cell appears in a column of whole numbers, pandas, when it reads the file, stores the whole column as fractional numbers and writes the empty cell as `NaN`. This tells us how the column is stored, not that the code has become fractional.

## Step 2. One column – one variable

Before checking the second consequence, we look at one variable as a whole, from top to bottom.

```python
# Step 2. One column: one variable
print(trees["diameter1_mm"])
```

```text
0         254.0
1         109.0
2           NaN
3           NaN
4           NaN
          ...  
54102     172.0
54103     225.0
54104     297.0
54105     239.0
54106    1082.0
Name: diameter1_mm, Length: 54107, dtype: float64
```

**What the code says**

**`trees["diameter1_mm"]`**
Square brackets – "take a part". In lesson 2 we used double brackets with a list of names and got a table of several columns. Here the brackets are single, with one column name inside, in quotation marks. We get one column, one variable. One column in pandas is called a **Series** – "a series of values".

**In the output**, on the left is the row number and on the right the diameter value in that row. pandas did not print all 54,107 values: it showed the first five and the last five, with `...` between them. At the bottom are the column name, its length (`Length: 54107`, the same as the number of rows in the table) and its storage type.

**Interim result.** A variable is a column read from top to bottom: one property, taken through all the rows. The stumps (rows 2–4) have no value – `NaN`.

## Step 3. Two trees side by side

The second consequence of the guess is that arithmetic is meaningful for any numeric column. To check it, we need two trees whose values we will compare. We take plot `0446-A1` from lesson 2: on it, the first and the last trees are living, and both were measured.

```python
# Step 3. Two trees of plot 0446-A1 side by side
plot_0446 = trees.query("plot_id == '0446-A1'")
print(plot_0446.iloc[0])
print(plot_0446.iloc[6])
```

```text
plot_id         0446-A1
tree_number           1
ifn3_tree             1
ifn4_tree             1
species_code      255.0
diameter1_mm      565.0
diameter2_mm      570.0
height_m           21.0
quality             4.0
form                5.0
Name: 6990, dtype: object
plot_id         0446-A1
tree_number           7
ifn3_tree             5
ifn4_tree             6
species_code       54.0
diameter1_mm      613.0
diameter2_mm      596.0
height_m           19.5
quality             2.0
form                2.0
Name: 6996, dtype: object
```

**What the code says**

**`trees.query("plot_id == '0446-A1'")`**
Selecting rows by a condition, as in lesson 2: keep the rows of plot `0446-A1`.

**`plot_0446 = ...`**
We name the plot table.

**`plot_0446.iloc[0]`** and **`plot_0446.iloc[6]`**
Rows by position, counting from zero, but now in the small plot table. It has seven rows, positions 0 to 6. So `0` is the first tree of the plot, and `6` the last.

**`Name: 6990` and `Name: 6996` in the output**
A row keeps the number it had in the large table. But `iloc` counts positions in the table it is applied to. So position 0 in the plot table is the row numbered 6990 in the large table.

**Interim result.** We have two trees in front of us: tree 1 and tree 7 of the same plot. Both have all nine numeric columns filled. Now they can be compared.

## Step 4. A difference that means something, and a difference that means nothing

We subtract the values of the second tree from those of the first in two columns: diameter and species code. If the guess is right, both differences measure something.

```python
# Step 4. A difference that means something, and one that does not
print(plot_0446["diameter1_mm"].iloc[6] - plot_0446["diameter1_mm"].iloc[0])
print(plot_0446["species_code"].iloc[6] - plot_0446["species_code"].iloc[0])
```

```text
48.0
-201.0
```

**What the code says**

**`plot_0446["diameter1_mm"]`**
From the plot table we take one column – the diameter, as in step 2.

**`.iloc[6]`** and **`.iloc[0]`**
From this column we take a value by position: the last and the first tree of the plot. `iloc` works the same way as with a table: square brackets, counting from zero.

**`-`**
Ordinary subtraction.

**Interim result.** We read both differences.

**48.0** – the diameter of tree 7 is 48 mm larger than that of tree 1: 613 − 565 = 48. This is a quantity in millimetres; it can be laid on the stem with a tape.

**−201.0** – the difference of the species codes: 54 − 255. What is "minus 201 species"? Nothing. The codes 54 and 255 are names of species written in digits. A difference of names measures nothing.

The second consequence does not hold, and with it the guess fails: **how pandas stores a column says nothing about what its numbers mean.** Storage is the computer's business. Meaning is the business of the data, and we learn it from the description of the data and from one question: *does the difference between two values mean something, in units of measurement?*

We take this question through all nine "numeric" columns:

| Column | Difference of two values | What it is |
|---|---|---|
| `diameter1_mm`, `diameter2_mm` | yes: how many millimetres thicker | numeric variable |
| `height_m` | yes: how many metres taller | numeric variable |
| `tree_number` | no: "tree 7 minus tree 1" is not a quantity | a number, the name of the tree on the plot |
| `ifn3_tree`, `ifn4_tree` | no: numbers, and 0 and 888 are special codes | numbers and codes |
| `species_code` | no: −201 means nothing | species code |
| `quality`, `form` | no: "class 4 minus class 2" measures nothing in units | class codes |

Of the nine columns that pandas stores as numbers, three are real numeric variables: the two diameters and the height. The other six are numbers and codes. What kind of variables these are and how to handle them we will work through in the next lesson. What matters now is that we cannot calculate with them as quantities.

This also explains what we have been doing from the start: the name of every real numeric column carries a unit – `_mm`, `_m`. A quantity always has a unit of measurement. A code has none.

## Step 5. What we can do with a numeric variable: convert units

Now that we know which columns are quantities, we look at what we can do with them. The first thing is something impossible with a code: converting to other units. Foresters usually talk about diameter in centimetres. We turn millimetres into centimetres.

```python
# Step 5. Change the unit: millimetres to centimetres, as a new column
trees["diameter1_cm"] = trees["diameter1_mm"] / 10
plot_0446 = trees.query("plot_id == '0446-A1'")
print(plot_0446[["plot_id", "tree_number", "diameter1_mm", "diameter1_cm"]])
```

```text
      plot_id  tree_number  diameter1_mm  diameter1_cm
6990  0446-A1            1         565.0          56.5
6991  0446-A1            2           NaN           NaN
6992  0446-A1            3         227.0          22.7
6993  0446-A1            4         369.0          36.9
6994  0446-A1            5         399.0          39.9
6995  0446-A1            6         315.0          31.5
6996  0446-A1            7         613.0          61.3
```

**What the code says**

**`trees["diameter1_mm"] / 10`**
We take the diameter column and divide it by 10. The division is applied **to every value of the column at once**: all 54,107 numbers are divided by 10 in one line, without going through them one by one. An empty cell, `NaN`, stays empty: "we do not know" divided by 10 is still "we do not know".

**`trees["diameter1_cm"] = ...`**
To the left of `=` is a column that the table does not have yet. Such an expression means: create a new column with this name in the table and put into it what is on the right. We invent the name ourselves and write the unit into it straight away (`_cm`).

**`plot_0446 = trees.query(...)`**
We select the plot again. The plot table from step 3 was made before the new column appeared, and it does not have it. `query` gives a new table from what is in `trees` now.

**`plot_0446[[...]]`**
We show only the columns we need – double brackets with a list of names, as in lesson 2.

**Interim result.** 565 mm became 56.5 cm, and the stump is still empty. The table now has 11 columns: the original ten and our new one. The original file on disk has not changed – the new column lives only in the table `trees` in memory, while the script is running.

## Step 6. What we can do with a numeric variable: find the extreme values

The second thing we can do with a quantity is find its largest and smallest value. With a code this is meaningless: "the largest species" means nothing. With height, it is a first look at what the forest in Asturias can be like.

```python
# Step 6. The largest and the smallest height
print(trees["height_m"].max())
print(trees["height_m"].min())
```

```text
49.5
1.5
```

**What the code says**

**`trees["height_m"]`**
One column – the height.

**`.max()`** and **`.min()`**
The actions "find the largest" and "find the smallest". The brackets are empty: apart from the column itself, the action needs nothing. pandas skips the empty cells. An empty cell is not a height, and it does not enter the search for the largest.

**Interim result.** The tallest measured tree is 49.5 m, the shortest 1.5 m. These are the extreme values, not the "usual" height. We will talk about the usual one when we get to the distribution. Whether the extreme values themselves are plausible is a question of checking the data, and we will come to it.

## Step 7. What we can do with a numeric variable: compare with a threshold

The third thing we can do with a quantity is compare it with a threshold – "taller than 30 m", "thinner than 10 cm". Comparing "greater – smaller" is only possible where the numbers measure something. We count the trees taller than 30 m.

```python
# Step 7. Comparing with a threshold: trees taller than 30 m
tall = trees.query("height_m > 30")
print(tall.shape)
```

```text
(863, 11)
```

**What the code says**

**`"height_m > 30"`**
A condition for `query`. The sign `>` means "greater than". For "less than" we write `<`. The number 30 has no quotation marks.

**`tall = ...`**, **`tall.shape`**
We name what was selected and look at its size. This is the same move as in lesson 2: select, then look at how many rows passed.

**Interim result.** There are 863 trees taller than 30 m. The size shows 11 columns: the new column from step 5 is in place.

## Step 8. Numbers that come from counting

Diameter and height are **measured**. A measured value can be anything within the limits of the instrument: a height of 19.5 m, 19.52 m, 19.523 m – the precision is limited only by the instrument. Such a variable is called **continuous**.

There are numbers of another kind – those that come from **counting**: how many trees there are on a plot. We count the measured trees of plot `0446-A1`. In lesson 2 we found that a stump is a row with `ifn4_tree` equal to 0, and we saw all the rows of this plot: apart from stumps, it has no other special codes. So here the measured trees are the rows where this number is greater than zero. For the whole table this rule is not enough: the column also holds other special codes, for example 888 – the tree has died. We look at them in the next lesson.

```python
# Step 8. A count: how many trees were measured on plot 0446-A1
measured_0446 = plot_0446.query("ifn4_tree > 0")
print(measured_0446.shape)
```

```text
(6, 11)
```

**What the code says**

**`plot_0446.query("ifn4_tree > 0")`**
A selection from the plot table: the number in this inventory is greater than zero, that is, not a stump.

**`measured_0446.shape`**
The first number is how many such rows there are.

**Interim result.** The plot has 6 measured trees, as we counted by hand in lesson 2. The number of trees can be 5, 6 or 7, but not 6.4. There are no other values between neighbouring values. Such a variable is called **discrete**: its values come from counting.

We note whose property this is. Diameter is a property of a tree, and it is in every row of the table. "The number of trees" is a property of a plot, not of a tree. Our table has no such column: we got the value by counting. In a table of plots, where one row is one plot, it would be an ordinary column. Every variable belongs to its own unit of observation.

## What we found

The guess "a numeric variable is a column in which numbers are stored" did not hold. Of nine such columns, three are real quantities. Here is what we now know.

A **variable** is a property recorded for every row; a column of the table; in GIS, an attribute. A **value** is one cell.

A **numeric variable** is one where the difference between two values measures something in units. It always has a unit of measurement. Numeric variables come in two kinds:
- **continuous** – they come from measuring and can take any value within the precision of the instrument (diameter, height);
- **discrete** – they come from counting and are only whole numbers (the number of trees on a plot).

**What we can do with a numeric variable** is what we cannot do with a code: convert units, add and subtract, find the largest and the smallest, compare with a threshold.

**The pandas storage type is not the kind of variable.** `int64` and `float64` tell us how the computer stores numbers, but not what they mean. The tree number is stored as a whole number, but it is a name.

The whole picture of variables, seen from above:

```text
Variable
├── Numeric: the difference of two values means something, in units
│   ├── continuous — measured  (diameter, height)
│   └── discrete   — counted   (number of trees on a plot)
└── Categorical: values are names of groups, even when written as numbers
    (species code, quality class, tree number) — next lesson
```

## How this is done on any data

For every column of any table – four questions:

1. **Whose property is it?** Which unit of observation does it belong to – a tree, a plot, a day, a municipality?
2. **Does the difference between two values mean something, in units?** Yes – a numeric variable. No – a number or a code, even if it is written in digits.
3. **Was it measured or counted?** Measured – continuous. Counted – discrete.
4. **In what units?** Write the unit into the column name (`_mm`, `_m`, `_cm`) and do not mix units in a calculation.

We look at the storage type in pandas (`dtypes`), but we do not decide the kind of variable by it.

## The whole lesson file

```python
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
```

## What we can now write

| We want to | We write | Why |
|---|---|---|
| see the storage types of the columns | `name.dtypes` | a property, no brackets |
| take one column | `name["column"]` | single `[ ]` and one name – one column (Series) |
| take a value of a column by position | `name["column"].iloc[0]` | first the column, then the position in it, counting from zero |
| recalculate a whole column | `name["column"] / 10` | the action is applied to every value at once; `NaN` stays `NaN` |
| create a new column | `name["new_column"] = ...` | a column that does not exist, to the left of `=` – create it |
| largest and smallest | `name["column"].max()`, `.min()` | actions; empty cells are skipped |
| select by a threshold | `name.query("column > 30")`, `"column < 5"` | `>` – greater than, `<` – less than; a number without quotation marks |

## Check yourself

1. pandas stores the column `tree_number` as `int64`, whole numbers. Why is it not a numeric variable?

::::{dropdown} Answer
The difference between two numbers measures nothing: "tree 7 minus tree 1" is not a quantity in any units. The number is the name of a tree on the plot, written in digits. The storage type only tells us how the computer holds the value, not what it means.
::::

2. Why does pandas show the species code `72` as `72.0`?

::::{dropdown} Answer
The column `species_code` has empty cells – for the stumps. An ordinary column of whole numbers (`int64`) has no room for an empty cell; in a column of fractional numbers (`float64`) it is written as `NaN`. So the whole column is stored as fractional numbers, and a whole code is shown with `.0`. The code itself has not become fractional.
::::

3. Are the area of an inventory plot and the number of trees on it continuous or discrete variables? Whose property are they – a tree's or a plot's?

::::{dropdown} Answer
The area is measured and can be anything within the precision – continuous. The number of trees is counted and is only a whole number – discrete. Both are properties of the plot, not of a tree. In a table where a row is a tree, they have no place as columns. Their place is in a table where a row is a plot.
::::

## Exercises

1. We make a column of the second diameter in centimetres and find its largest value. Before running it, we think: will the result be plausible?

::::{dropdown} Solution
We divide the whole column by 10 and put the result in a new column with the unit in its name. Then we look for the largest value.

```python
trees["diameter2_cm"] = trees["diameter2_mm"] / 10
print(trees["diameter2_cm"].max())
```

```text
251.4
```

A stem 2.5 m thick. For a very old tree this happens, but it may also be a recording error. One number cannot tell us: such values need checking, and we will do that when we check the data. A habit worth starting straight away: when you see an extreme value, ask yourself whether it is plausible.
::::

2. How many measured trees are on plot `0743-A1`? First we recall from lesson 2 how many there should be, then we check with code.

::::{dropdown} Solution
In lesson 2 we worked through this plot by hand: seven rows, two stumps, five measured trees. Apart from stumps, it has no other special codes either, so we check with the same move as in step 8.

```python
plot_0743 = trees.query("plot_id == '0743-A1'")
measured_0743 = plot_0743.query("ifn4_tree > 0")
print(measured_0743.shape)
```

```text
(5, 11)
```

Five, as we counted by hand. There are 11 columns if `diameter1_cm` from step 5 was created beforehand.
::::

3. How many trees are shorter than 5 m?

::::{dropdown} Solution
A threshold from the other side – the sign `<`.

```python
low = trees.query("height_m < 5")
print(low.shape)
```

```text
(689, 11)
```

There are 689 trees shorter than 5 m.
::::

## Sources

- Data: Fuente: Ministerio para la Transición Ecológica y el Reto Demográfico (MITECO), Inventario Forestal Nacional (IFN4), open field database for Asturias, tree table. Download page of the IFN4 databases: https://www.miteco.gob.es/es/biodiversidad/temas/inventarios-nacionales/inventario-forestal-nacional/cuarto_inventario.html
- MITECO, «Cuarto Inventario Forestal Nacional: descripción de los códigos de la base de datos de campo» – diameters in millimetres, height in metres, the codes for tree numbers, species, quality and form: https://www.miteco.gob.es/content/dam/miteco/es/biodiversidad/temas/inventarios-nacionales/ifn/ifn4/documentador_ifn4_campo_tcm30-536595.pdf
- pandas documentation: data types (`dtypes`), skipping of empty values in `max` and `min`.
