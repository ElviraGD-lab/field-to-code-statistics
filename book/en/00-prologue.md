---
title: "Prologue. Why an engineer needs statistics"
---

## Where this book comes from

The *From Field to Code* series is the path of an engineer who worked in the field for many years and is now learning modern geospatial engineering. We learn not from tools but from a real project: each book teaches one tool from scratch and does its own part of the shared work.

The project is called Pajares. It is a mountain pass between Asturias and León: forest, snow, steep slopes and power lines on one small patch of land. The project has three parts:

1. **Forest growth near the lines** – from repeated airborne LiDAR surveys.
2. **A catalogue of storms, forest damage and outages** – what happened before and where.
3. **A risk model** – where trees are most likely to fall on the line in a storm.

Each of the three parts produces numbers: metres per year, a number of incidents, a probability. This book is about which of these numbers can be trusted, and how far. Its question:

**Where will the forest fall on the lines in a storm – and which numbers can we trust?**

The first half of the question is the business of the whole project. The second is the business of this book, and without it the first cannot be answered. We show this with one day.

## One day in the data

At the end of October 2018 snow fell on the mountains of Asturias. The trees were still in full leaf, and under the weight of the snow they came down in their hundreds. The fallen trunks got in the way of the repair crews and the snowploughs. This is what a local newspaper writes about the municipalities of Somiedo, Teverga and Quirós. About Lena and Pajares the article says not a word.

Another newspaper writes about our place, the next day. According to it, 679 customers of the company Viesgo were still without power: 384 in Pajares, 79 in the upper part of Casomera, 224 in the upper part of Tuiza. We add them up: 384 + 79 + 224 = 687. Not 679. One of the four numbers is wrong, and the article does not let us tell which. What exactly damaged the lines, the article does not say.

So the event happened, but the newspaper's numbers cannot go into a calculation. We need data.

We have a table from the 112 Asturias service: incidents involving trees and power lines by day and municipality, from 15 June 2012 to 19 November 2026. It has 32,847 rows and 35,461 incidents in 78 municipalities. For 28 October 2018, in the municipality of Lena, where the pass lies, 20 incidents are recorded:

| Type of incident | Number |
|---|---|
| tree or branch on a road or vehicle | 9 |
| fallen tree | 8 |
| loss of electricity supply | 2 |
| fallen power line or pole | 1 |

Is twenty a lot or a little? On its own the number says nothing. It has to be compared with something. We compare it with the other days of Lena in the same table:

- days in the table in total – 5,271;
- days when at least one incident is recorded in Lena – 371;
- on 236 of them there is one incident;
- 28 October 2018 is the biggest day of the whole period; the second is 5 February 2018, with 15 incidents.

Now the number has a meaning: an ordinary day in Lena is zero, a rare one is one, and here there are twenty. The storm shows in the data.

But this cannot be read as "20 trees fell". The 112 service itself warns: these are calls, not verified damage, and one event may appear under several types. A tree that fell in the forest, where there was nobody to call, never reached the table at all.

## What the regulation asks and what we ask

The Spanish regulation for overhead lines, ITC-LAT 07, deals with trees near lines in section 5.12.1. The trees to be felled are those that could reach the conductors if they lean or fall. The regulation names what the danger depends on: the species and condition of the tree, the slope and condition of the ground, the position of the tree relative to the line. The section gives no way of assessing whether a tree will fall.

The regulation asks: will the tree reach the conductor if it falls? The project adds a second question: will it fall in a storm? Along a mountain line there are very many trees that could reach, and we need an order: which to start with. To get it, we have to know how the forest grows near the lines and what happened in past storms, and join the two with a model. Each of these three pieces of knowledge is a number with an error.

## Signal and noise

We take the first: forest growth. Asturias was flown with LiDAR in the summer of 2012 and in the summer of 2024. Tree height in the second survey minus height in the first is the growth over 12 seasons.

**How much we are looking for.** According to the fourth national forest inventory, beech in Asturias at 1,201–1,400 m, the altitude of the pass, gains on average 0.104 m per year (777 trees). Over 12 seasons that is about 1.2 m.

**How far the surveys disagree by themselves.** We have a check where the answer is known in advance. The pass was flown in 2024 and in 2025. We take open, flat ground: it did not change in a year, so the height difference should be zero. This was worked out in a preliminary calculation of the Pajares project on 17 October 2026. The method: a terrain model with 1 m cells was built from the ground points of each survey, one was subtracted from the other, and only cells with a slope under 10° and no vegetation in either survey were kept. There are 187,211 such cells. The centre of the differences (the median) came out at −0.025 m, and the typical deviation from it at 0.089 m. The ground is the same, yet the numbers differ.

This is the best case: two new dense surveys, a flat open place. The 2012 survey is ten times sparser: 0.5 points per square metre against five. Its technical specification requires an overall height error of no more than 0.20 m and states that in closed forest and on steep slopes the error may be three times larger, that is, up to 0.60 m.

What a slope does is shown by a second preliminary calculation of the project, of 10 November 2026, on the 2010 survey of the other side of the pass, the León side. Neighbouring strips of the same flight were compared: in each 5 m cell the lowest point of each strip was taken. On flat ground, with a slope of up to 5°, the strips differ by 0.074 m, and on slopes steeper than 30° by 0.55–0.95 m.

The book will repeat both calculations itself, in the chapter on the centre and spread of numbers, where we learn to compute this "typical deviation". If our numbers come out different, we will correct them here too.

Puerto de Pajares is closed forest on steep slopes. We are looking for about 1.2 m where the error of each of the two surveys may be tens of centimetres. Whether the growth is visible with such an error cannot be judged by eye. It has to be calculated.

What we want to know we call the **signal**: the trees grew by so much. Everything else that got into the number is **noise**: instrument error, slope, point density, a different season. A measured number always consists of two parts:

`measurement = signal + noise`

The same two parts are in every number of this prologue:

| Number | Signal | Noise |
|---|---|---|
| growth of about 1.2 m over 12 seasons | how much the trees grew | the height error in each of the two surveys |
| 20 incidents in Lena | what the storm did to the forest and the lines | double counting; someone did not call; ordinary days produce calls too |
| 679 customers without power | how many people were left without power | an error in the article itself: the parts add up to 687 |

Statistics is a set of ways to separate signal from noise and to say how much noise is left. Without it the project produces numbers but does not know what they are worth: we cannot say whether the forest grew or the two surveys simply disagree, whether the calls are many or that many come without a storm too, whether the model is better than a simple rule or was just lucky.

## What this book gives and what it does not

**It gives.** The whole foundation of statistics from scratch, and spatial statistics in Python – to the extent needed by the project and by an engineer's work in a company:

- looking at the data before calculating, and understanding what they do not see;
- describing spread and the relationship between two quantities;
- understanding randomness through experiments on the computer;
- giving a number its uncertainty and deciding whether it can be trusted;
- working with points, rasters and areas, and taking into account that nearby places are alike;
- building surfaces and maps together with a map of uncertainty;
- testing a model on places and storms it has not seen.

At the end of the book we use these tools to solve the project's tasks: forest growth with its uncertainty, the share of outages caused by trees, the risk model against a simple rule.

**It does not give.** The Python language itself: the book *PyQGIS from Scratch* teaches it, and here every line of code is explained in words, but what we are learning is statistics. Mathematical proofs. Methods that neither the project nor the work needs: they are not in the book.

## How we will learn

One lesson is one topic, covered in full. First the meaning and an experiment on the data, then the formula. The data are all real: the 33 towers and 34 spans of the 400 kV line at Puerto de Pajares, the 112 table, LiDAR, the forest inventory. Every number in the book comes from a calculation that can be repeated or from a document that can be opened. If a result does not match what we expected, we show it: mistakes and dead ends are part of the path.

Every lesson has questions and exercises with answers, and at the end a place where the same thing can be tried on your own data. What is needed for the work and how the lessons are built is described on the next page, "How to work with this book".

## Sources

- The 112 table. «Fuente: Servicio de Emergencias del Principado de Asturias (SEPA) – 112 Asturias. Extracción de 19/11/2026». All the numbers about Lena are calculated from this table.
- October 2018: La Voz del Trubia, 29 October 2018, https://lavozdeltrubia.es/2018/10/29/somiedo-teverga-y-parte-de-quiros-siguen-sin-luz-por-el-temporal/ ; OKDiario, 30 October 2018, https://okdiario.com/espana/temporal-deja-sin-luz-tres-dias-mas-4-500-personas-asturias-3291859 . The press here only tells the story of the event; its numbers do not go into the calculations.
- ITC-LAT 07, section 5.12.1 (Real Decreto 223/2008): https://normatia.com/es/normativa/reglamento-lineas-alta-tension/2025/instruccion-tecnica-complementaria-itc-lat-07-lineas-aereas-con-conductores/
- Beech growth: Cuarto Inventario Forestal Nacional, Asturias, table 926, *Fagus sylvatica*, 1,201–1,400 m belt, 777 trees. Fuente: MITECO.
- Technical specifications of the PNOA surveys of 2012 (RMSEZ ≤ 0.20 m; in closed vegetation and on steep slopes, up to 3 × RMSE) and of 2010. «PNOA cedido por © Instituto Geográfico Nacional».
- Comparison of the 2024 and 2025 surveys (17 October 2026) and of the 2010 strips (10 November 2026): preliminary calculations of the Pajares project on PNOA LiDAR; in the book they are recalculated in the chapter "Numbers: centre and spread".
- Towers and spans: © OpenStreetMap contributors, ODbL 1.0; position checked against the orthophoto and PNOA LiDAR.
