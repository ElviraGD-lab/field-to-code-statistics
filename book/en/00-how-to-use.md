---
title: "How to work with this book"
---

## Who it is for

For an engineer who has worked with maps, surveys and data in the field and wants to understand numbers as confidently as the terrain. No statistics is needed: we start with the question "what is one row of a table" and go as far as a risk model and how it is checked.

## What you need to know before you start

Not much, and a field engineer already has nearly all of it:

- **Reading tables and maps.** Knowing what a layer, coordinates and a coordinate reference system are. Experience with any GIS is enough.
- **Working with files and folders** on your own computer: creating a folder, finding a file, unpacking an archive.
- **The basics of Python** – desirable, but not required. The book *PyQGIS from Scratch* in this series teaches the language from scratch. Here we explain every line of code in words, and afresh every time, so it is possible to go on without it. The first lessons with code will simply go more slowly.

No higher mathematics is needed. There are formulas in the book, but each one appears after we have reached the same answer by experiment on the data, and every letter in it is explained.

## What you need on the computer

An ordinary laptop with macOS, Windows or Linux and an internet connection, to download the programs and the data once. The book is written on a MacBook with an Intel processor. Where something is done differently on Windows or Linux, it is shown alongside, on a separate tab.

There are three programs, all free:

| Program | What for |
|---|---|
| **Miniforge** | installs Python and all the packages we need in a separate environment, `field-to-code-statistics`, without touching the rest of the computer |
| **Visual Studio Code** | the editor in which we write and run code |
| **a browser** | to read the book and the documentation |

How to install and check all this is explained step by step in the first lesson of the book, "The workplace". Until then no programs are needed: the prologue and this page can be read without a computer.

QGIS is not required for the book. We make the maps in Python. But if you have QGIS installed, you can open any data file of the book in it and look at it with your own eyes – that is always useful.

## How a lesson is built

One lesson is one topic, covered in full. A lesson does not lean on "as we remember": everything needed to understand it is said in the lesson itself, including the explanation of code that has appeared before. The repetition is deliberate: that is how things stick.

Each lesson starts with three lines: **Skill** – what you will be able to do after it; **In the project** – where the Pajares project needs it; **Based on** – the book and chapter the lesson is built on.

Every lesson has the same sections:

| Section | What is in it |
|---|---|
| **Where we are** | what we already have and which question we are answering now |
| **What we need** | the data files, where they come from, and the packages |
| **The topic of the lesson** | the explanation step by step: the whole picture first, then part by part; before each calculation we show the data that go into it; code in small blocks, explained line by line; after each run, the real output and what we see in it |
| **Worth knowing** | one story on the topic |
| **Programmer's tricks** | techniques that save time |
| **New terms** | a table: the word, its English spelling in code and documents, the meaning in one sentence |
| **Possible errors** | what can go wrong, why, and what to do; our own mistakes are here too |
| **Try it on your own data** | how to repeat the same thing on your own table or your own site |
| **Three questions** | on the most important points of the lesson; the answer is under each one and opens with a button |
| **Three exercises** | one on the topic of the lesson and two that revise earlier topics; the solutions are under a button |
| **Sources** | everything we relied on, with links |

Each part of the book starts with a map: what it will contain and why the project needs it. A part ends with a check: one real task on different data, which you solve on your own.

## How to learn so that it stays in the head

1. **Run the code yourself.** Code that is read is forgotten; code that is run stays. The code in the book can be copied; it works as it is. But after running it, change one thing in it – a number, a column name – and see what changes.
2. **Compare the output.** The lesson shows the real output of the program. If yours is different, that is not a detail: stop and find the cause. Most often it is described in "Possible errors".
3. **Answer first, then open the button.** Questions and exercises only work this way. An answer read straight away teaches nothing.
4. **Do not skip the revision exercises.** They seem unnecessary, but they are what turns "I understand" into "I can do it".
5. **Say it in words.** After every chart and every number, one sentence: what I see and what it means for the task. If the sentence will not come, the lesson is not yet understood.
6. **Do the same on your own data.** Your own table raises questions that the book's table never will.
7. **One lesson at a time.** One short lesson to the end is better than three half done.

## What is in the book's repository and what can be taken

Repository: https://github.com/ElviraGD-lab/field-to-code-statistics

| Folder or file | What it is |
|---|---|
| `data/` | the data for the lessons: towers, spans, line sections, 112 calls, municipalities; large files are added together with the chapter that first uses them |
| `data/README.md` | the data passport: where each file comes from, its licence, how to cite it |
| `code/` | tested code: one file per lesson, runs from top to bottom without errors; the output in a lesson is the output of this file |
| `environment.yml` | the list of packages from which Miniforge builds the book's environment |
| `book/` | the source text of the pages |

Everything can be taken, on these terms:

- **Text and figures** – CC BY 4.0 licence: they can be used and changed, with the author credited.
- **Code** – Apache 2.0 licence: it can be used in your own projects, including work projects.
- **Data** – each dataset has its own licence and its own required attribution; they are recorded in `data/README.md`. For example, the 112 table can be used with the attribution «Fuente: Servicio de Emergencias del Principado de Asturias (SEPA) – 112 Asturias. Extracción de 19/11/2026» and without changing the meaning of the data: these are calls, not verified damage.

## If something does not work or you have found a mistake

Write to us: https://github.com/ElviraGD-lab/field-to-code-statistics/issues/new

So that we can help quickly, please state:

1. the page and the language (Spanish or English);
2. what exactly is wrong: a sentence, a number or a line of code;
3. how it should be, if you know;
4. if the code does not run – the exact command, the full text of the error, your system and the versions of Python and of the package.

The book is published in Spanish and English, and both versions are made from one source text. That is why corrections are accepted as a message, not as an edit to one page: we correct the source, and both versions stay the same.

## One last thing

The book is written as we walk this path ourselves. A lesson appears when the topic has been worked through, the code has been run and the numbers have been checked. That is why it contains real difficulties and how we got out of them.
