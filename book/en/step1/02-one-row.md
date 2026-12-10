---
title: "Lesson 2. What one row of a table means"
---

Every number we will calculate in this book is calculated over the rows of a table. How many of something there are is how many rows. A mean is the sum of the values over the rows divided by the number of rows. A share is a part of the rows out of all the rows. So as long as we do not know what one row describes, we do not know what exactly we are calculating. A number can come out exact and still answer the wrong question.

In statistics, what one row describes is called the **unit of observation**. Today we find out what it is in our tree table from the Asturias forest inventory. Along the way, we put together a method for finding it out in any table.

## The question and a guess

**Question:** what does one row of the tree table describe?

**Guess:** one row is one tree. This is the first thing that comes to mind: the table is called "trees", and it holds diameters and heights.

A guess cannot be checked just by looking at it. But we can check what follows from it. If one row is one tree, two things must be true:

1. **Each tree appears in the table once.** So whatever names a tree must not repeat.
2. **Every row holds measurements of a tree.** If a row is a tree, the tree has a diameter and a height.

We check both consequences on the data. If both hold, the guess is right. If not, we will see where it breaks and what it should really be.

## The data

The tree table is made from the open field database of the fourth National Forest Inventory (IFN4) for Asturias. The database is published by MITECO. We translated the column names into English, joined the three plot codes into one number (for example, `0446-A1`) and rounded the height to 0.1 m, as it is measured in the field. We changed nothing else. The script that does this is in the book's repository.

The file is here: https://github.com/ElviraGD-lab/field-to-code-statistics/blob/main/data/ifn4_asturias_trees.csv. Click **Download raw file**, then put the file in the `statistics-lessons/data` folder.

What is in the columns, according to MITECO's description of the database:

| Column | What it holds |
|---|---|
| `plot_id` | plot number |
| `tree_number` | number of the tree on the plot |
| `ifn3_tree` | number of the tree in the previous inventory (IFN3, in Asturias – 1998); 0 – the tree is new, it was not measured last time |
| `ifn4_tree` | number of the tree in this inventory (IFN4, 2009–2010); 0 – the tree was measured in IFN3, then felled, and the crew found only a stump |
| `species_code` | species, MITECO code |
| `diameter1_mm`, `diameter2_mm` | stem diameter at a height of 1.3 m, mm; two measurements at right angles |
| `height_m` | tree height, m |
| `quality` | stem quality, code from 1 to 6 |
| `form` | stem form, code from 1 to 6 |

We work in the file `ch02/02_one_row.py` in the `statistics-lessons` folder. Each new piece of code is added to the end of the file, and the whole file is run:

```bash
python ch02/02_one_row.py
```

Python runs the file from top to bottom, so the output of earlier steps is printed again. Under each step below, only the new part of the output is shown.

## How a line of code is read

Before we check anything, we look at what a line of code is built from. There are few signs, and each has one meaning.

**The sign `=` – name.**
The expression `name = something` means: calculate what is on the right and hang the label `name` on the result. This is not equality from mathematics. We name a result so that later we can take it by name instead of calculating it again.

**The dot `.` – "from this, take" or "with this, do".**
To the left of the dot is what we take from. To the right is what we take. In lesson 1 we wrote `pd.__version__` – "from pandas, take the version number".

**Round brackets `( )` – carry out an action.**
If a name is followed by round brackets, something is being done. Inside the brackets is what to do it with. No brackets – nothing is done; we only look at what is already there.

**Square brackets `[ ]` – take a part.**
A row from a table, columns from a table, an element from a list.

**Quotation marks – text.**
Python takes everything in quotation marks literally, as text: a file name, a column name, the plot number `0446-A1`. Numbers are written without quotation marks.

## Step 1. How many rows the table has

We start with the simplest fact: how many rows the table has. If the guess is right, this is the number of trees.

```python
# Lesson 2. What one row of a table means
# Question: what does one row of the IFN4 tree table describe?
# Run from the folder statistics-lessons:  python ch02/02_one_row.py

import pandas as pd

# Step 1. Open the table and look at its size
trees = pd.read_csv("data/ifn4_asturias_trees.csv")
print(trees.shape)
```

```text
(54107, 10)
```

**What the code says**

**`import pandas as pd`**
We load pandas, the package for tables. Python itself cannot read tables. `as pd` gives the package a short name, and from then on we write `pd` instead of `pandas`.

**`pd.read_csv(...)`**
"From pandas (`pd.`), take the action 'read CSV' (`read_csv`) and carry it out (`( )`) with this file." A CSV is a text file: each of its lines is a row of the table, the values are separated by commas, and the first line holds the column names. pandas reads the file and builds a table from it in memory. Such a table in pandas is called a **DataFrame**.

**`"data/ifn4_asturias_trees.csv"`**
The path to the file. It is text, so it is in quotation marks. The path starts from the folder where we run the script: the `data` folder, and the file inside it.

**`trees = ...`**
We hang the name `trees` on the table we have read. Without a name, the table would be read and lost: there would be nothing to refer to it by.

**`trees.shape`**
"From the table `trees`, take the size." No brackets: the table already has a size, we only look at it. Such a "thing that is there" is called a **property**. The size is two numbers: rows, then columns.

**`print(...)`**
Prints what is in the brackets. Without `print`, Python would calculate the size and show nothing.

**Interim result.** 54,107 rows, 10 columns. If the guess is right, the table holds 54,107 trees. We keep this number in mind: next we check whether it has the right to be called that.

## Step 2. What information a row records

To understand what a row describes, we need to know what is recorded in it. We look at the column names.

```python
# Step 2. The names of the columns
print(trees.columns)
```

```text
Index(['plot_id', 'tree_number', 'ifn3_tree', 'ifn4_tree', 'species_code',
       'diameter1_mm', 'diameter2_mm', 'height_m', 'quality', 'form'],
      dtype='str')
```

**What the code says**

**`trees.columns`**
"From the table `trees`, take the column names." This is also a property, without brackets.

**In the output**, what matters are the names in the square brackets. `Index` and `dtype='str'` are pandas' own labels: "this is a list of names, and the names are text".

**Interim result.** The columns fall into three groups, each with its own role:
- **who it is** – `plot_id` and `tree_number`;
- **what happened to it between the inventories** – `ifn3_tree` and `ifn4_tree`;
- **measurements** – species, diameters, height, quality, form.

From the description of the database we already know that `ifn4_tree` has the code 0 – "stump". This is a direct hint that the second consequence of the guess may not hold. But first we look at one row as a whole.

## Step 3. One row as a whole

```python
# Step 3. One row as a whole
print(trees.iloc[0])
```

```text
plot_id         0002-A1
tree_number           1
ifn3_tree             0
ifn4_tree             1
species_code       72.0
diameter1_mm      254.0
diameter2_mm      212.0
height_m            9.0
quality             2.0
form                2.0
Name: 0, dtype: object
```

**What the code says**

**`trees.iloc`**
"From the table, take a row by its position (number)." `iloc` comes from *index location*, "position by number".

**`[0]`**
Square brackets: we take a part of the table rather than carry out an action. 0 is the position number. Python counts positions from zero: the first row is 0, the second is 1. This rule is the same throughout Python, with no exceptions.

**In the output**, the row is shown "standing up": the column name on the left, the value on the right. `Name: 0` is the number of the row we took.

**Interim result.** The row reads like an entry in a field book: plot `0002-A1`, tree 1, it was not in the previous inventory (0), and in this one its number is 1 – so the tree is new. Diameter 254 and 212 mm, height 9 m. This looks like one tree, and the guess holds so far. The species code is shown as `72.0`, with a fractional part, although the code is a whole number. Why this happens we will see when we get to categories: right now it does not affect our question.

## Step 4. Checking the first consequence: does the tree number repeat?

If a row is a tree, the tree number should name one tree and appear once. We check it on number 1: if the guess is right, there will be one row with number 1.

```python
# Step 4. Test: if one row were one tree, tree number 1 would appear once
tree_1 = trees.query("tree_number == 1")
print(tree_1.shape)
```

```text
(2310, 10)
```

**What the code says**

**`trees.query(...)`**
"Table `trees`, select the rows by a condition." The brackets are round: this is an action. The result is a new table made only of the rows that match. `trees` itself does not change.

**`"tree_number == 1"`**
The condition is written as text, because pandas reads it itself and checks it on every row. It reads like a sentence: "the tree number equals 1". Inside the condition the column name is written without quotation marks: pandas recognises its own columns.

**`==`**
"Is it equal?" A single `=` is already taken: it means "name". So for the question "is it equal?" two signs are written.

**`1`**
A number, so without quotation marks.

**`tree_1 = ...`**
We name the selected table.

**`tree_1.shape`**
The size of what was selected. The first number is how many rows passed the condition. The move "select → look at the size" is the main way to count something in a table.

**Interim result.** Tree number 1 appears in 2,310 rows, not in one. The first consequence does not hold: the tree number on its own does not name a tree. Why? Each plot numbers its trees from one, just as each traverse numbers its stations. "Tree 1" without a plot is like "station 5" without the name of the traverse.

So the guess has to be refined: a tree is named by **the plot and the number together**. This also needs checking.

## Step 5. Checking the refinement: does the pair "plot + number" name one row?

If the pair "plot + number" names one tree, each pair appears in the table once. How do we check this? We take only these two columns from the table and remove the repeated pairs. If there were no repeats, the number of rows stays the same – 54,107. If there were, it gets smaller.

```python
# Step 5. Test: does the pair plot + tree number appear only once?
pairs = trees[["plot_id", "tree_number"]].drop_duplicates()
print(pairs.shape)
```

```text
(54107, 2)
```

**What the code says**

**`trees[[...]]`**
The outer square brackets: "from the table `trees`, take a part".

**`["plot_id", "tree_number"]`**
The inner square brackets are a **list**: several values separated by commas. Here it is a list of column names, each name in quotation marks because a name is text. Together with the outer brackets: "take these two columns from the table".

**`.drop_duplicates()`**
The action "remove repeats": if the same pair of values appears several times, it is kept once. The brackets are empty: the action needs nothing but the table itself. The dot at the start means that the action is applied to what stands on the left – the two-column table.

**`pairs = ...`**
We name the result: the table of pairs without repeats.

**Interim result.** After removing repeats, 54,107 rows remain – as many as there were. There are no repeated pairs: each pair "plot + number" appears exactly once. The refinement holds.

The columns that together name a row unambiguously are called the **key** of the table. The key of our table is `plot_id` + `tree_number`.

## Step 6. Checking the second consequence: is every row a measured tree?

The second consequence of the guess: every row holds measurements of a tree. According to the description of the database, `ifn4_tree` has the code 0 – stump. If such rows exist, the consequence does not hold. We look for them.

```python
# Step 6. Test: are there rows of trees cut after IFN3 (stumps)?
stumps = trees.query("ifn4_tree == 0")
print(stumps.shape)
```

```text
(2884, 10)
```

**What the code says**

**`trees.query("ifn4_tree == 0")`**
The same selection action as in step 4. The condition: "the number in this inventory equals 0". Zero is a number, so it has no quotation marks. If we wrote `'0'` in quotation marks, pandas would look for the text "0", but the column holds numbers, so it would find nothing.

**`stumps = ...`**, **`stumps.shape`**
We name what was selected and look at how many rows passed the condition.

**Interim result.** There are 2,884 such rows. The second consequence does not hold: not every row is a measured tree. But the number alone does not tell us what such a row looks like. We look at one plot where there is one.

## Step 7. What a stump row looks like close up

We take plot `0446-A1`: it has a stump, and it is small – all of it can be seen at once. We show only the columns needed for the question.

```python
# Step 7. What a stump row looks like: one plot that has one
plot_0446 = trees.query("plot_id == '0446-A1'")
print(plot_0446[["plot_id", "tree_number", "ifn3_tree", "ifn4_tree", "diameter1_mm", "height_m"]])
```

```text
      plot_id  tree_number  ifn3_tree  ifn4_tree  diameter1_mm  height_m
6990  0446-A1            1          1          1         565.0      21.0
6991  0446-A1            2          2          0           NaN       NaN
6992  0446-A1            3          0          2         227.0      11.2
6993  0446-A1            4          3          3         369.0      17.0
6994  0446-A1            5          0          4         399.0      14.8
6995  0446-A1            6          4          5         315.0      15.0
6996  0446-A1            7          5          6         613.0      19.5
```

**What the code says**

**`"plot_id == '0446-A1'"`**
The condition: "the plot number equals `0446-A1`". The plot number is text (it has letters and a hyphen), so it is in quotation marks. The whole condition is already in double quotation marks. If there were double ones inside too, Python would decide that the condition had ended too early. So the inner ones are single.

**`plot_0446[[...]]`**
From the plot table we take only the six columns we need – the same move with a list of names as in step 5. All ten columns would not fit on the screen, and pandas would hide some of them behind `...`.

**In the output**, on the left is the row number in the whole large table. **`NaN`** (*Not a Number*) is how pandas shows an empty cell.

**Interim result.** We read the plot row by row:
- **Trees 1, 4, 6 and 7** are in both the previous inventory and this one. They were measured twice.
- **Trees 3 and 5** have 0 in the previous inventory. These are new trees: in 1998 they were not yet measured.
- **Tree 2** has 0 in this inventory, and its diameter and height are empty. This is a stump: the tree was there in 1998, then it was felled.

There are 7 rows, but 6 living measured trees. This is what each of the 2,884 stump rows looks like: there is a place and a previous number, but no measurements.

## What we found

The guess "one row is one tree" did not hold. Each check showed exactly where it breaks.

1. The tree number repeats (step 4), but the pair "plot + number" does not (step 5). So a row is named by a pair of columns – the key of the table.
2. Not every row is a measured tree (steps 6–7): 2,884 rows are stumps of trees felled after the previous inventory.

This gives the answer to the question of the lesson. **The unit of observation of this table is an IFN4 inventory record about a tree on a plot.** A record is named by the pair "plot + number" and comes in three kinds: a tree measured in both inventories; a new tree; a stump. The database has other special codes too (for example, 888 – the tree has died). We will deal with them when we check the data.

What this means for the numbers we will calculate:
- **54,107 is the number of records, not of trees.** The trees measured in IFN4 are certainly fewer: even without the other special codes, no more than 54,107 − 2,884 = 51,223.
- If we count something "by rows" without remembering this, we will be wrong, even though every figure in the calculation is correct.

## How this is done on any data

The same reasoning works for any table: 112 calls, fire detections, the towers of a line.

1. **State a guess:** what one row describes.
2. **Derive its consequences:** what must be true in the data if the guess is right.
3. **Find the key:** which columns together name a row. The check: remove repeats in these columns. If the number of rows has not changed, it is the key.
4. **Find the special rows:** read the description of the data, find codes such as "0 – stump", select those rows and look at them close up.
5. **Write the conclusion in one sentence:** "one row is …, the key is …, the special rows are …". Any work with data starts with this sentence.

## The whole lesson file

```python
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
```

## What we can now write

| We want to | We write | Why |
|---|---|---|
| read a table and name it | `name = pd.read_csv("folder/file.csv")` | from pandas – the action "read CSV" – with this file; `=` – name |
| find out the size | `name.shape` | a property, no brackets: we look at what is there |
| find out the column names | `name.columns` | a property, no brackets |
| take a row by position | `name.iloc[0]` | `[ ]` – take a part; counting from zero |
| select rows by a condition | `new = name.query("column == value")` | an action; the condition is text; `==` – "is it equal?"; a text value goes in single quotation marks |
| take the columns we need | `name[["col_a", "col_b"]]` | outer `[ ]` – take a part; inner – a list of names |
| remove repeats | `name.drop_duplicates()` | an action with no extra instructions |
| count the rows that passed a condition | select, then `.shape` | the first number of the size is how many rows remain |
| check whether this is a key | take the columns, remove repeats, compare the number of rows | unchanged – so it is a key |

## Check yourself

1. Why, to find out what a row describes, did we check not the guess itself but its consequences?

::::{dropdown} Answer
The guess "a row is a tree" cannot be seen in the data directly. But its consequences can be checked: "the number does not repeat", "every row has measurements". If a consequence does not hold, the guess is wrong, and we see exactly where it breaks. That is how step 4 led us to the key, and step 6 to the stumps.
::::

2. After `drop_duplicates()` on the columns `plot_id` and `tree_number`, 54,107 rows remained. What would it mean if there were fewer?

::::{dropdown} Answer
It would mean that some pairs "plot + number" appear more than once. Then this pair would not be a key: one pair would name several rows. We would have to look for the column that is missing for a row to be named unambiguously.
::::

3. A colleague writes in a report: "54,107 trees were measured on the IFN4 plots in Asturias." What is wrong, and what should he write?

::::{dropdown} Answer
54,107 is the number of records, not of measured trees: among them are 2,884 stumps and other special records. It is more honest to write: "the table holds 54,107 records of trees; 2,884 of them are stumps of trees felled after IFN3". The exact number of measured trees will come after checking the other special codes.
::::

## Exercises

1. We check whether the plot number alone, without the tree number, can be the key of the table. First we think about what answer we expect and why, then we check it with code.

::::{dropdown} Solution
We expect that it cannot: a plot has many trees, and the plot number repeats in each of its rows. The check is the same move as in step 5: take the column, remove repeats, compare the number of rows with 54,107.

```python
plots = trees[["plot_id"]].drop_duplicates()
print(plots.shape)
```

```text
(2310, 1)
```

2,310 rows remain instead of 54,107, so the plot number repeats and is not a key. Along the way we found out how many plots with tree records the table has: 2,310 – exactly as many as the rows with tree number 1 in step 4. Every plot has its own tree 1.
::::

2. Plot `0743-A1`. We work through it the same way as `0446-A1` in step 7: which rows are trees measured twice, which are new trees, which are stumps? How many living measured trees are on the plot?

::::{dropdown} Solution
```python
plot_0743 = trees.query("plot_id == '0743-A1'")
print(plot_0743[["plot_id", "tree_number", "ifn3_tree", "ifn4_tree", "diameter1_mm", "height_m"]])
```

```text
       plot_id  tree_number  ifn3_tree  ifn4_tree  diameter1_mm  height_m
11832  0743-A1            1          1          0           NaN       NaN
11833  0743-A1            2          2          1         239.0      12.7
11834  0743-A1            3          3          2         237.0      12.5
11835  0743-A1            4          0          3         239.0      15.5
11836  0743-A1            5          0          4         394.0      16.5
11837  0743-A1            6          4          0           NaN       NaN
11838  0743-A1            7          5          5         635.0       8.9
```

- **Stumps** (0 in this inventory, no measurements): trees 1 and 6.
- **New** (0 in the previous inventory): trees 4 and 5.
- **Measured twice**: trees 2, 3 and 7.

There are 7 rows and 5 living measured trees.
::::

## Sources

- Data: Fuente: Ministerio para la Transición Ecológica y el Reto Demográfico (MITECO), Inventario Forestal Nacional (IFN4), open field database for Asturias, tree table. Download page of the IFN4 databases: https://www.miteco.gob.es/es/biodiversidad/temas/inventarios-nacionales/inventario-forestal-nacional/cuarto_inventario.html
- MITECO, «Cuarto Inventario Forestal Nacional: descripción de los códigos de la base de datos de campo» – the meaning of the tree numbers in IFN3 and IFN4, the units of diameter and height, the quality and form codes (annex 39 – tree numbers): https://www.miteco.gob.es/content/dam/miteco/es/biodiversidad/temas/inventarios-nacionales/ifn/ifn4/documentador_ifn4_campo_tcm30-536595.pdf
- MITECO, «Cuarto Inventario Forestal Nacional: Principado de Asturias» – years of the field work: IFN3 in 1998, IFN4 from October 2009 to April 2010: https://www.miteco.gob.es/content/dam/miteco/es/biodiversidad/temas/inventarios-nacionales/asturias_tcm30-531782.pdf
