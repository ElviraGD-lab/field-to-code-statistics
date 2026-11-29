---
title: "Part I. Data, and how to look at it"
---

(en-p1-map-lesson)=
## Map of the part

### Where we left off

The project has one question: where will the forest fall on the lines in a storm – and which numbers can we trust? We've already seen how a single number can mislead us: 679 customers in the report, but 687 when we add up the parts.

### What we want to know

Where does work with any data begin, and what will we do in this part?

**The main idea: before we calculate anything, we need to find out what's in the data.** It's just like checking the instrument and the control points before a survey.

This part has five chapters. Each one answers one question we ask of the data. Right now we'll put all five questions to one real table – in words, with no code.

### Starting data

In this part we work with two of the project's tables.

| Table | File | What's in it | Where it comes from |
|---|---|---|---|
| Towers | `towers.csv` | 33 towers of the 400 kV lines near Puerto de Pajares; 28 columns | Pajares project: tower positions taken from OpenStreetMap and checked against PNOA orthophotos and laser survey |
| 112 calls | `sepa_112_trees_powerlines_2012_2026.csv` | 32,847 rows, 5 columns; from 15 June 2012 to 19 November 2026 | Servicio de Emergencias del Principado de Asturias (SEPA) – 112 Asturias, extracted 19 November 2026 |

Here's the first row of the calls table, exactly as it's written in the file:

```text
15/06/2012;Villayón;ONETA;Caída de árbol;1
```

It holds five values: the date, the municipality, the locality, the incident type and a count. The table has five incident types:

1. fallen tree;
2. tree or branch on a road or vehicle;
3. tree or branch on a power line;
4. fallen power line or pole;
5. loss of electricity supply.

### Five questions for the table

**Question 1. What is one row?**

It looks as if one row is one phone call. It isn't. One row is one day, one place and one incident type. And the last value tells us how many such incidents there were.

That's why there are 32,847 rows but 35,461 incidents in total. If we counted rows, we'd be out by 2,614.

This is the first chapter: open the table and understand what each row and each column means.

**Question 2. How do we get what we need out of the table?**

We rarely need the whole table. We might need, for example, only the 'tree or branch on a power line' incidents in the municipality of Lena, year by year. For that we have to be able to select rows, group them, count them, and join one table to another.

There's a trap waiting for us here as well. The 112 service warns that one incident can be listed under several types at once. A tree falls, breaks a wire, the power goes – that's three rows about one event. So the real number of incidents isn't 35,461, but somewhere between 25,908 and 35,461.

This is the second chapter.

**Question 3. How do we look at it?**

We can't read thirty thousand rows by eye. A chart shows what the table hides: which years have many incidents and which have few. A map shows where. But both a chart and a map can be drawn in a way that misleads.

This is the third chapter.

**Question 4. Where does this data come from, and what can't it see?**

The table has a 'loss of electricity supply' type. But these are only the cases where somebody rang 112. If the power went off and nobody called 112, it isn't in the table. So this isn't a list of all outages.

And one more thing: these are calls, not verified damage. Nobody went out and confirmed every fallen tree.

This is the fourth chapter: all data has things it can't see.

**Question 5. Which single number describes it?**

How many incidents are there on an ordinary day? And on a storm day? To answer, we need two numbers: what value is typical, and how widely the values are spread. Then we can tell an ordinary day from an unusual one.

This is the fifth chapter. It's also where we meet a number that will stay with us through the whole book: a measure of the error when we compare two terrain surveys.

### What we found

We haven't calculated anything yet, but we already know four important things about the calls table:

1. a row is not a call;
2. the total of incidents is inflated, because one event is listed under several types;
3. 'loss of electricity supply' is not all outages;
4. a call is not verified damage.

Each of these would have changed the result if we'd started calculating straight away.

Here's what we'll have at the end of each chapter:

| Chapter | Question for the data | Result for the project |
|---|---|---|
| How to open any data | what's in the table | the tower table with a description of every column |
| Tables at work | how to get what we need | 112 calls by year and municipality |
| Charts and a first map | how to look at it | a map of 112 calls |
| Where the data comes from | what the data can't see | a list of our data's limitations |
| Numbers: centre and spread | which number describes it | the error when comparing two terrain surveys |

### Your data

The same five questions work for any table: a survey log, a list of boreholes, an export from the land registry. It's best to start with the first one: what is one row?

### Summary

- **Table row** – one record. What exactly it means has to be found out before any calculation. Example: in the calls table, a row is a day, a place and an incident type, not a call.
- **Column** – one property recorded for every row. Example: the date, the municipality, the number of incidents.
- **Key point:** first the five questions for the data, then the calculation.

### Exercise

We put the same five questions to the tower table. It has 33 rows. Among its columns are the tower's name, its coordinates, the tower's height and the slope of the ground beneath it. We answer the first and fourth questions in words:

1. What is one row?
2. What might this table not see? Hint: the tower positions come from OpenStreetMap, and that map is drawn by volunteers.

[Answer](#en-p1-map)

### The open question

We've talked about tables in words. How do we open the tower table on the computer and see its rows and columns?

### Notes and sources

1. Servicio de Emergencias del Principado de Asturias (SEPA) – 112 Asturias. Incidents involving trees and power lines, 2012–2026. Extracted 19 November 2026; data description in SEPA's accompanying report.
2. Pajares project, table of 400 kV line towers near Puerto de Pajares, 17 October 2026. © OpenStreetMap contributors; «PNOA cedido por © Instituto Geográfico Nacional».
