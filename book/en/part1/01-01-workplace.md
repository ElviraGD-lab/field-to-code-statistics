---
title: "1.1. The workplace"
---

**Skill:** install the book's environment, open the lessons folder in VS Code, select the interpreter, run a script and check its output; tell from the output which Python is running and from which folder.
**In the project:** every Pajares calculation is run the same way – in its own environment, from its own folder – so that anyone can repeat it.
**Based on:** the Miniforge README (conda-forge); the VS Code documentation "Python environments"; the conda documentation.

## Where we are

We have the question of the book: where the forest will fall on the lines in a storm, and which numbers we can trust. We have the data of the Pajares project: the table of towers of the 400 kV line at Puerto de Pajares, the table of calls to the 112 Asturias service, a layer of municipalities. We have not yet opened them with a program.

Today we set up the place where we will calculate, and test it with a first script.

## What we need

- a computer with macOS, Windows or Linux and an internet connection, to download everything once;
- about 3 GB of free space;
- the book's repository: https://github.com/ElviraGD-lab/field-to-code-statistics – from it we take the file `environment.yml` and the folder `data`.

## Why statistics needs a workplace

A number can be trusted only if it can be repeated: the same calculation on the same data gives the same number for anyone. This is called **reproducibility**. Three things provide it:

1. **The environment** – a separate folder that holds its own Python and its own packages in the versions we need. The list of packages is written in the file `environment.yml`, and the program **conda** builds the environment from this list.
2. **The lessons folder** – one place that holds the data and the scripts. A script looks for a file by its path from this folder.
3. **The way we run things** – from this folder, in this environment.

Now we set them up one by one.

## Step 1. Miniforge

Miniforge is conda together with a setting under which all packages come from the open repository `conda-forge`.

::::{tab-set}
:::{tab-item} macOS
Download the `.pkg` installer for your processor (Intel or Apple Silicon) from https://github.com/conda-forge/miniforge/releases/latest and go through the installation steps. macOS 11 or newer is needed. If the installer asks whether to set up conda for the shell, answer "yes".
:::
:::{tab-item} Windows
Download and run `Miniforge3-Windows-x86_64.exe`: https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-Windows-x86_64.exe . After installation, **Miniforge Prompt** appears in the Start menu: type all conda commands in it.
:::
:::{tab-item} Linux
In the terminal:

```bash
curl -L -O "https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-$(uname)-$(uname -m).sh"
bash Miniforge3-$(uname)-$(uname -m).sh
```

When asked whether to set up conda for the shell (`conda init`), answer "yes".
:::
::::

Close the terminal and open it again. The check:

```bash
conda --version
```

A version number appears, for example `conda 26.1.1`.

## Step 2. The lessons folder and the data

1. Open https://github.com/ElviraGD-lab/field-to-code-statistics, click the green **Code** button → **Download ZIP** and unpack the archive.
2. Create a folder `statistics-lessons` wherever is convenient for you.
3. Copy into it, from the archive, the file `environment.yml` and the whole `data` folder.
4. Create an empty folder `ch01` inside it.

The result looks like this:

```text
statistics-lessons/
├── environment.yml
├── data/
│   ├── towers.csv
│   ├── spans.csv
│   ├── lines.csv
│   ├── sepa_112_trees_powerlines_2012_2026.csv
│   └── asturias_municipalities.gpkg
└── ch01/
```

## Step 3. The environment

In the terminal, go to the lessons folder with the command `cd` (change directory). After `cd` comes the path to **your** folder. The easiest way is to type `cd`, a space, and drag the `statistics-lessons` folder from Finder (on Windows, from File Explorer) into the terminal window: the path is filled in by itself. Press Enter.

Check that you are in the right place:

```bash
ls
```

`ls` shows what is in the folder: there should be `ch01`, `data`, `environment.yml`. On Windows, use `dir` instead of `ls`.

We build the environment from the list:

```bash
conda env create -f environment.yml
```

`conda env create` – create an environment; `-f environment.yml` – take the list of packages from this file. This takes a few minutes. The name of the environment is written in the first line of the file: `field-to-code-statistics`.

We activate it:

```bash
conda activate field-to-code-statistics
```

`(field-to-code-statistics)` appears at the start of the terminal line. Now we check which Python will run:

```bash
which python
```

`which` shows which program a command will start. On Windows, use `where` instead of `which`. Our output is:

```text
/opt/miniconda3/envs/field-to-code-statistics/bin/python
```

The key part of this path is `envs/field-to-code-statistics`: this is the Python of the book's environment. The start of the path depends on where conda is installed; after installing Miniforge, yours will start with the folder `miniforge3`.

## Step 4. VS Code – before every working session

1. Install Visual Studio Code: https://code.visualstudio.com . On the left, open **Extensions** and install the **Python** extension by Microsoft.
2. **File → Open Folder…** → the `statistics-lessons` folder.
3. **Select the interpreter** – the Python that VS Code will use to run scripts. At the bottom right of the window, click the Python version (or **View → Command Palette…** → **Python: Select Interpreter**) and choose the line with `field-to-code-statistics`.
4. Open a new terminal: **Terminal → New Terminal**. The line should start with `(field-to-code-statistics)`.

Items 2–4 are repeated every time you sit down to work. If item 3 is skipped, VS Code runs the first Python it finds on the computer, and that one does not have the book's packages.

## Step 5. The first script, in three passes

In VS Code, create the file `01_01_workplace.py` in the `ch01` folder.

**Pass 1. Which Python is running.** Write in the file:

```python
import sys

print("Python:", sys.version.split()[0])
```

- `import sys` – we load the module `sys`. It is part of Python itself and knows which Python is running now.
- `sys.version` – a string about the version, for example `3.12.16 (main, Oct 26 2026, 11:52:02) [Clang 21.1.8 ]`. We need only the first word.
- `.split()` cuts the string into pieces at the spaces, `[0]` takes the first piece.
- `print(...)` writes to the terminal everything in the brackets, separated by spaces.

Run it in the VS Code terminal:

```bash
python ch01/01_01_workplace.py
```

```text
Python: 3.12.16
```

This is Python 3.12, the one written in `environment.yml`.

**Pass 2. The environment's packages are in place.** Add the line `import pandas as pd` near the top of the file, under `import sys`, and one more `print` at the end:

```python
import sys

import pandas as pd

print("Python:", sys.version.split()[0])
print("pandas:", pd.__version__)
```

- `import pandas as pd` – we load pandas, the package for tables, under the short name `pd`. It is not part of Python itself: it exists only in our environment. So if this line runs, the Python of the book's environment is running.
- `pd.__version__` – the version number of pandas.

We run it with the same command (in the terminal, the up arrow brings back the previous command):

```text
Python: 3.12.16
pandas: 3.1.1
```

**Pass 3. The data are in place.** We add a check of the towers file. The complete file:

```python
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
```

What is new here:

- Lines starting with `#` are **comments**: Python does not run them; they are for people.
- `from pathlib import Path` – a tool for file paths. It writes the path the way the system expects: `data/towers.csv` on macOS and Linux, `data\towers.csv` on Windows.
- `towers_file = Path("data") / "towers.csv"` – we build the path "the `data` folder, and the file `towers.csv` inside it" and give it the name `towers_file`. The `/` sign here means "inside", not division. The path is **relative**: it is counted from the folder the script is run from.
- `towers_file.exists()` – whether there is a file at this path: `True` (yes) or `False` (no).

Run:

```text
Python: 3.12.16
pandas: 3.1.1
Data file: data/towers.csv
Found: True
```

**What we see.** Python 3.12 of the book's environment is running with pandas 3.1, and the towers file is where every lesson will look for it. The workplace is ready. If you install the environment later than we did, the last digit of a version may differ; the first two should match.

## Worth knowing

A computer usually has more than one Python. The command `which -a python3` shows all the ones the terminal finds, in order: the first in the list is the one that runs. On our computer, with the environment active:

```text
/opt/miniconda3/envs/field-to-code-statistics/bin/python3
/usr/local/bin/python3
/usr/bin/python3
/opt/miniconda3/bin/python3
```

Four different Pythons: the book's environment, one installed separately, the one built into macOS, and the base Python of conda itself. In `/usr/local/bin/python3` we have Python 3.14 without pandas. When VS Code runs a script with it, the result is `ModuleNotFoundError: No module named 'pandas'`. That is exactly why the interpreter is selected explicitly.

## Programmer's tricks

- The **up arrow** in the terminal brings back previous commands; **Tab** completes the name of a file or folder.
- **Dragging a folder into the terminal** is the most reliable way to write its path.
- **Which Python is running:** `which python` (on Windows, `where python`). The path should contain `field-to-code-statistics`.

## New terms

| Term | In code and documents | What it is |
|---|---|---|
| reproducibility | reproducibility | the same calculation on the same data gives the same number for anyone |
| environment | environment | a separate folder with its own Python and packages in the versions needed |
| package | package | a ready-made set of tools for Python, for example pandas |
| interpreter | interpreter | the Python program that runs a script; selected explicitly in VS Code |
| working directory | working directory | the folder the script is run from; relative paths are counted from it |
| relative path | relative path | a path from the working directory, for example `data/towers.csv` |

## Possible errors

| What we see | Why | What to do |
|---|---|---|
| `cd: no such file or directory` | there is no folder at this path: it is somewhere else | type `cd `, drag the folder into the terminal, Enter; check with `ls` |
| `conda: command not found` (macOS, Linux) or `'conda' is not recognized` (Windows) | conda is not set up for this shell | close and reopen the terminal; on Windows, work in Miniforge Prompt |
| `ModuleNotFoundError: No module named 'pandas'`; the run command starts with a path like `/usr/local/bin/python3` | a different Python is running, not the one from the book's environment | select the `field-to-code-statistics` interpreter (step 4, item 3), open a new terminal, run again |
| `Found: False` | the script was not run from the `statistics-lessons` folder | `cd` to the lessons folder; in VS Code, open exactly that folder |
| `prefix already exists` during `conda env create` | the environment has already been created | no need to install it: `conda activate field-to-code-statistics` |

## Try it on your own data

Put your own CSV table in the `data` folder, for example an export from QGIS. In the script, replace `"towers.csv"` with the name of your file and run it. `Found: True` means you can repeat the following lessons on it.

In the Pajares project, the `canopy-growth` tool has its own environment, built from its own file, and the versions are recorded next to every result.

## Three questions

1. Why select the interpreter in VS Code if the environment has already been created?

:::{dropdown} Answer
The environment is a folder with Python and packages, but VS Code does not know by itself which Python to run the script with. If we do not select one, it takes the first it finds, for example `/usr/local/bin/python3`, which has no pandas. Selecting the interpreter tells VS Code: run the Python of the book's environment.
:::

2. The script printed `Found: False`, although the file `towers.csv` is in place. Why?

:::{dropdown} Answer
The path `data/towers.csv` is relative: Python looks for the `data` folder inside the folder the script is run from. If it is run from another folder, the file is not there. The script must be run from `statistics-lessons`.
:::

3. Why is the line `import pandas as pd` also a check of the workplace?

:::{dropdown} Answer
Pandas is not part of Python itself; it exists only in the book's environment. If the line runs without an error, the environment's Python is running. If `ModuleNotFoundError` appears, a different Python is running.
:::

## Three exercises

This is the first lesson with code and there is nothing to revise yet, so all three exercises are on this lesson.

**Exercise 1.** Change the script so that it checks the spans file `spans.csv` instead of the towers file, and run it.

:::{dropdown} Solution
One line changes – the file name:

```python
spans_file = Path("data") / "spans.csv"
print("Data file:", spans_file)
print("Found:", spans_file.exists())
```

```text
Data file: data/spans.csv
Found: True
```

The name `towers_file` could also stay as it was; Python does not care. But it is better to change the name together with the meaning: in a month, a `towers_file` that points to the spans will cause confusion.
:::

**Exercise 2.** In the terminal, go to your home folder (`cd ~`, on Windows `cd %USERPROFILE%`) and run the script from there, giving its full path (the easiest way is to drag the file into the terminal after the word `python `). What does the last line print, and why? Then go back to the lessons folder.

:::{dropdown} Solution
The last line is `Found: False`. The script is the same and the file is in place, but the working directory is now the home folder, and Python looks for `data/towers.csv` in it. This is exactly how this error looks in real work. To go back: `cd`, a space, drag the `statistics-lessons` folder, Enter.
:::

**Exercise 3.** Run `which python` with the environment active, then `conda deactivate` and `which python` again. How do the paths differ? Activate the environment again.

:::{dropdown} Solution
Ours:

```text
/opt/miniconda3/envs/field-to-code-statistics/bin/python
```

after `conda deactivate`:

```text
/opt/miniconda3/bin/python
```

The second path has no `envs/field-to-code-statistics`: it is the base Python of conda itself, without the book's packages. The `(field-to-code-statistics)` label at the start of the line has also gone. To activate it again: `conda activate field-to-code-statistics`.
:::

## Sources

- Miniforge, README: https://github.com/conda-forge/miniforge
- Visual Studio Code, Python environments: https://code.visualstudio.com/docs/python/environments
- conda, Managing environments: https://docs.conda.io/projects/conda/en/stable/user-guide/tasks/manage-environments.html
- Towers and spans: © OpenStreetMap contributors, ODbL 1.0; «PNOA cedido por © Instituto Geográfico Nacional»; «Obra derivada de MDT02-cob2 2015-2021 CC-BY 4.0 scne.es».
