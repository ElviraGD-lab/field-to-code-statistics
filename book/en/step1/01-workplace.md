---
title: "Lesson 1. The workplace"
---

A surveyor does not go into the field with an unchecked level. First comes the check: the instrument is set up on a point of known height to see whether it reads what it should. Only then do the measurements begin.

Our instrument in this book is the computer: Python and a set of packages for statistics. The question of the book – can we trust a number? – starts right here. If we end up with different versions of the packages, the same code may give different numbers, and we will not understand why. So today we set up the workplace once and properly, and then we check it like an instrument: does it give an answer we know in advance?

## What the workplace is made of

We need three things, and each has its own role.

**Miniforge** installs Python and the packages. Its main skill is keeping separate **environments**. An environment is a separate box with its own version of Python and its own set of packages. Whatever we install for other work, the book's box stays untouched.

**The book's environment** is called `field-to-code-statistics`. Its contents are written in the file `environment.yml`: Python 3.12 and all the packages we will need to the end of the book. We install it once.

**VS Code** is the editor in which we write code and run it.

## Step 1. We install Miniforge

The installers are on the page <https://conda-forge.org/download/>: for macOS with Apple Silicon and Intel processors, for Linux and for Windows.

**macOS and Linux.** We download the installer for our computer, open Terminal in the downloads folder and run it:

```bash
bash Miniforge3-$(uname)-$(uname -m).sh
```

We answer `yes` to the installer's questions. Then we close Terminal and open it again.

**Windows.** We download the `.exe` file and run it like any other program. We type all the following commands in the **Miniforge Prompt** program from the Start menu.

We check that conda is in place:

```bash
conda --version
```

If the command printed a version number, Miniforge is installed.

## Step 2. We create the book's environment

First we make a folder where all our lessons will live: `statistics-lessons` inside the `projects` folder in the home folder. Inside it go two more: `data` for the data and `ch01` for the code of this lesson. We create the folders as usual, in Finder or in File Explorer.

Then we download the environment file. We open https://github.com/ElviraGD-lab/field-to-code-statistics/blob/main/environment.yml, click the **Download raw file** button on the right and put the file in `statistics-lessons`.

In the terminal we go to this folder.

macOS and Linux:

```bash
cd ~/projects/statistics-lessons
```

Windows (Miniforge Prompt):

```bat
cd %USERPROFILE%\projects\statistics-lessons
```

We create the environment from the file:

```bash
conda env create -f environment.yml
```

This takes a few minutes: conda downloads several dozen packages and checks that they fit together.

We activate the environment:

```bash
conda activate field-to-code-statistics
```

`(field-to-code-statistics)` appears at the start of the terminal line. This is the sign that we are inside the book's box.

## Step 3. We install VS Code

We download VS Code from https://code.visualstudio.com and install it. Inside it, we open **Extensions** on the left, find **Python** by Microsoft and click **Install**.

Now we link VS Code to our box:

1. **File → Open Folder…** → the `statistics-lessons` folder.
2. **View → Command Palette…** → we type **Python: Select Interpreter** → we choose the line with `field-to-code-statistics`.
3. **Terminal → New Terminal.** The line should start with `(field-to-code-statistics)`.

We start every lesson with these three actions until they become a habit. If the second is skipped, VS Code takes some other Python, and the book's code will not find its packages.

## Step 4. The check

In the `ch01` folder we create the file `01_workplace.py`. We build it in two passes. After each pass we run the file and look at what it printed.

### Pass 1. Is this the right instrument?

The first question of the check: are the Python and the packages we installed the ones that are running? We type:

```python
# Lesson 1. The workplace
# Check the tool before we measure: is this the book environment,
# and does it give an answer we already know?
# Run from the folder statistics-lessons:  python ch01/01_workplace.py

# Step 1. Which Python and which pandas are we using?
import sys
import pandas as pd

print("Python:", sys.version.split()[0])
print("pandas:", pd.__version__)
```

We go through the lines:

- **Lines that start with `#`** are comments. Python skips them; they are for us.
- **`import sys`** loads a tool that knows which Python is running now.
- **`import pandas as pd`** loads pandas, the main package for tables, which we will work with throughout the book. For brevity we call it `pd`, as is the custom.
- **`print(...)`** prints what is in the brackets. Text in quotation marks is printed as it is, and after a comma comes a value.
- **`sys.version.split()[0]`** is the Python version number. The full version string is long, and this expression keeps only the number. How it does that does not matter now: in this lesson we need only the number itself.
- **`pd.__version__`** is the version number of pandas. The dot after `pd` means "from pandas, take…".

We run it in the VS Code terminal:

```bash
python ch01/01_workplace.py
```

On our computer the output is:

```text
Python: 3.12.16
pandas: 3.1.1
```

**What we see.** Python starts with `3.12`, exactly as written in the environment file. So the Python from the book's box is running. pandas loaded without an error, so the packages are in place. The last digits of the numbers may be newer: conda installs fresh releases. That is normal.

### Pass 2. A known answer

The second question of the check: does the instrument give an answer we know in advance? Like a level on a point of known height. We take the heights of three trees – 18, 21 and 24 m – and add them up. By hand: 18 + 21 + 24 = 63.

We add to the end of the file:

```python
# Step 2. A known answer: three tree heights in metres added together
print("Sum of heights, m:", 18.0 + 21.0 + 24.0)
```

Here Python first calculates the sum, and then `print` prints it. We write the unit (`m`) right in the label, so that in a month we do not have to guess whether these are metres or centimetres.

We run the same file:

```bash
python ch01/01_workplace.py
```

```text
Python: 3.12.16
pandas: 3.1.1
Sum of heights, m: 63.0
```

**What we see.** The computer gave 63.0 – the same as we calculated by hand. `.0` means that Python calculated with a fractional part: that is how we wrote the heights, `18.0`. The instrument is checked, and we can work.

### The whole lesson file

```python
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
```

### If something is wrong

The error `ModuleNotFoundError: No module named 'pandas'` means that the wrong Python is running. We repeat **Python: Select Interpreter** and open a new terminal.

The error `can't open file … 01_workplace.py` means that the terminal is not in the `statistics-lessons` folder. We open exactly that folder in VS Code.

## Check yourself

1. Why does the book need a separate environment if the computer already has Python?

::::{dropdown} Answer
So that everyone who works through the book has the same set of packages, and other programs do not touch it. Then the same code gives the same numbers. Otherwise a difference in the output may come from the package versions, not from the data.
::::

2. The terminal line does not start with `(field-to-code-statistics)`. What happens if we run the script?

::::{dropdown} Answer
A different Python runs. Most likely the script stops with a `ModuleNotFoundError`, because the book's packages are not there. If the packages happen to be there but in other versions, the script may work. That is even worse: the numbers may differ, and the cause is not visible.
::::

3. Why did we use a sum we know in advance for the check?

::::{dropdown} Answer
An instrument can only be checked on an answer that is known without it. A level is checked on a point of known height. If the computer gives 63 where we got 63 by hand, it can be trusted with a calculation that can no longer be done by hand.
::::

## Exercises

1. We add a fourth tree, 27 m tall. First we add the four heights by hand, then we change the line of pass 2 and run the file.

::::{dropdown} Solution
By hand: 18 + 21 + 24 + 27 = 90.

```python
print("Sum of heights, m:", 18.0 + 21.0 + 24.0 + 27.0)
```

```text
Sum of heights, m: 90.0
```
::::

2. The book's environment has one more package, numpy, a package for working with numbers. We check it the same way as pandas: load it and print its version.

::::{dropdown} Solution
```python
import numpy as np

print("numpy:", np.__version__)
```

```text
numpy: 2.5.4
```

Your number may be newer – what matters is that the package loaded without an error.
::::

## Sources

- conda-forge, Miniforge: https://conda-forge.org/download/
- Visual Studio Code: https://code.visualstudio.com
- The book's environment file: `environment.yml` in the repository https://github.com/ElviraGD-lab/field-to-code-statistics
