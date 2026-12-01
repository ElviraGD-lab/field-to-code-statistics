---
title: "Part I. Data and how to look at them"
---

## Where we are

We have the question of the book: where the forest will fall on the lines in a storm, and which numbers we can trust. We have the main idea: any measured number is signal plus noise. And we have the data of the Pajares project, which we have not opened even once.

That is where we start. This part has not a single inference formula and not a single model. We learn one thing: to look at the data before calculating.

## Why we cannot calculate straight away

A computer will calculate anything. Give it a column of numbers and it returns the mean without asking what the numbers are. An error in a calculation usually shows: the program stops. An error in understanding the data does not show at all: the program runs, a number comes out, and it is wrong.

So before any calculation three questions need an answer:

1. **What is one row?** One tree, one call, one day, one site?
2. **What does each column mean**, and in what units is it?
3. **Where do these data come from**, and what do they not see?

We show with a live example how easy it is to go wrong on the very first question.

## Four rows of one table

Here are the first four rows of the table of the 112 Asturias service, exactly as they are in the file `sepa_112_trees_powerlines_2012_2026.csv`:

| Fecha | Concejo | Localidad | Tipo de incidencia | Número de incidencias |
|---|---|---|---|---|
| 15/06/2012 | Villayón | ONETA | Caída de árbol | 1 |
| 15/06/2012 | Villayón | ONETA | Árbol o rama sobre vía o vehículo | 1 |
| 02/07/2012 | Lena | | Caída de árbol | 1 |
| 24/07/2012 | Ribadesella | | Árbol o rama sobre vía o vehículo | 2 |

There are five columns: date, municipality (in Asturias it is called a *concejo*), locality, type of incident and number of incidents.

Now the question: what is one row?

**First guess: a row is one call.** We look at the fourth row. The last column holds 2. One row, two incidents. So a row is neither a call nor an incident. The whole table has 32,847 rows, and they hold 35,461 incidents. In 30,768 rows there is a one, in 1,757 a two, and the largest number in a single row is 19.

**Second guess: a row is everything that happened in one place in a day.** We look at the first two rows. One day, one municipality, one locality, yet two rows: their type of incident differs. So this is wrong too.

**What it really is.** One row is the number of incidents of **one type** in **one locality** of one municipality on **one day**.

And the next question follows at once. The first two rows: on 15 June 2012 a tree fell in Oneta, and on the same day, in the same place, a tree or branch ended up on a road. Are these two different trees, or one that fell on the road and was recorded twice? The table cannot tell us. The 112 service says so in its notes to the data: one incident may appear under several types, so the number of distinct incidents in the table is somewhere between 25,908 and 35,461.

We get a ladder of four steps, with its own number on each:

| Step | How many |
|---|---|
| rows in the table | 32,847 |
| incidents (the sum of the last column) | 35,461 |
| distinct incidents | from 25,908 to 35,461 |
| fallen trees | unknown |

Whoever mixes up the steps gets a confident and wrong number. And we have not calculated anything yet – we have only read four rows.

## What this part contains

Five chapters. Each answers one question and ends with a result the project needs.

| Chapter | Question | Data | Result of the chapter | Why the project needs it |
|---|---|---|---|---|
| 1. How to open any data | what is in the table? | the 33 towers of the 400 kV line | a table of towers with a dictionary: what each column means | the towers are the basis of every calculation along the line |
| 2. Tables at work | how do we ask a table a question? | towers, spans, 112 calls | 112 calls by year and municipality | the first layer of the catalogue of storms and outages |
| 3. A chart for each type of data and the first map | how do we see the data? | spans, 112 calls, municipalities | a map of 112 calls with the class rule written down | the risk map will be built the same way |
| 4. Where the data come from | what do these data not see? | 112 calls, FIRMS fires, OpenStreetMap | a list of "what these data do not see" | without it no conclusions can be drawn about trees and outages |
| 5. Numbers: centre and spread | how do we describe many numbers with two or three? | spans, the difference between two terrain models, slope aspect | the typical disagreement of two surveys as one robust number | the first estimate of the noise for forest growth |

The first chapter has two lessons that are not about statistics but about the workplace: how to install the programs and how to set out, run and save each lesson. After them, everything we do can be repeated on your own computer.

The part ends with a check: one task on another dataset of the project, which you solve on your own, from "open" to "describe in words".

## New terms

| Term | In code and documents | What it is |
|---|---|---|
| row | row | one record of the table; what it means we find out before calculating |
| column | column | one property recorded for every row |
| incident | incident | what the last column of the 112 table counts; not a call and not a fallen tree |
| municipality | municipality | an administrative unit; officially a *concejo* in Asturias |

## Three questions

1. The 112 table has 32,847 rows in all. How many incidents does it hold, and why is that a different number?

:::{dropdown} Answer
35,461. Incidents are counted by the last column, *Número de incidencias*, and it does not always hold a one: 1,757 rows hold a 2, and it goes up to 19. The number of rows only says how many records the table has.
:::

2. On 15 June 2012 two rows are recorded in Oneta: "Caída de árbol" and "Árbol o rama sobre vía o vehículo". How many trees fell?

:::{dropdown} Answer
The table cannot tell us. They may be two different trees, or one tree that fell on the road and was recorded under two types. The 112 service itself warns of this double counting. The answer to the question is: "at least one event; how many trees is unknown".
:::

3. In the third row (Lena, 2 July 2012) the *Localidad* column is empty. Does that mean the tree fell nowhere?

:::{dropdown} Answer
No. An empty cell means the locality was not recorded, not that there was none. There are 9,533 such rows out of 32,847, that is, 29%. An empty value means "we do not know", and it must not be counted as zero or as a separate place.
:::

## Sources

- The 112 table: «Fuente: Servicio de Emergencias del Principado de Asturias (SEPA) – 112 Asturias. Extracción de 19/11/2026». The file and the notes to it are in the `data/` folder of the book's repository: https://github.com/ElviraGD-lab/field-to-code-statistics/tree/main/data
- Towers, spans and line sections: © OpenStreetMap contributors, ODbL 1.0; position checked against the orthophoto and PNOA LiDAR. «PNOA cedido por © Instituto Geográfico Nacional».
