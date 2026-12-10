---
title: "Prologue. Can we trust a number?"
---

This book is the third in the *From Field to Code* series. The series is a field engineer's path into modern geospatial engineering. Each book teaches one tool from scratch, and we apply it straight away to a real project. The project is called Pajares. It is about forest, storms and power lines in the north of Spain, and it rests on three questions: how the forest grows along the lines, which storms and outages have already happened here, and where trees are most likely to fall on the conductors.

The other books in the series acquire and assemble data: LiDAR gives point clouds, the satellite gives images, the database brings everything together in one place. This book is about what to do with the data next: how to get from them a conclusion that can be trusted. That is what statistics is. And since every one of our measurements has a place on the map, it is spatial statistics. Without it, none of the three Pajares questions gets an answer. Why is easiest to show with the first of them.

## Will we see the forest grow?

The first part of the project wants to know how fast the forest grows along the lines. The data are the national PNOA LiDAR surveys. Asturias has a LiDAR survey from 2012 and a newer one, the PNOA 2024 coverage. We subtract the canopy height of the old survey from the new one and get the growth. It sounds simple.

Now we look at the numbers. According to the National Forest Inventory, beech in Asturias gains on average 0.117 m in height per year. This is the mean over 3,285 beeches that were measured twice, in the third and the fourth inventory. Over the twelve years between the surveys, that is about 1.4 m.

And here is the accuracy of the old survey. The PNOA 2012 technical specification requires a height error of no more than 0.20 m. But in closed vegetation and on steep slopes it allows errors up to three times larger, that is, up to 0.60 m. It also allows neighbouring strips of the survey to differ in height by up to 0.40 m. The beech forest at Puerto de Pajares is exactly that: closed forest on steep slopes.

So we are looking for growth of 1.4 m, while each survey in such a place may be off by tens of centimetres, and the new survey has its own error too. At a single point, the growth and the error are of the same order. So the question is simple and honest: will we see the forest grow, or will we see noise and call it growth?

## How statistics answers this

The answer is built from the very steps we will take in this book.

First we **describe**. There are millions of height differences, and one number cannot describe them. We need to see how they are distributed: where the centre is, what the spread is, where the outliers come from. An outlier may be a conductor, a felled tree or a survey error.

Then we decide **whether a number can be trusted**. If the errors are random, they cancel each other out when many points are averaged, and the mean growth of a site is known far more precisely than the growth at one point. How much more precisely, statistics tells us. It also gives the answer in an honest form: "the growth on this site is between such and such a number".

Next comes **place**, and here everything changes. Survey errors are not scattered over the points independently: neighbouring points often have the same error. A whole strip of the survey may sit slightly higher or lower than its neighbour. A million neighbouring points with a shared error are not a million independent pieces of evidence, and simple averaging gives false confidence. Near things are like near things – in the forest and in the errors alike. All of spatial statistics rests on this idea.

And finally, **the map and how it is checked**. We need not one number but a map of growth along the line, and next to it a map of where we may be wrong. A model that builds such a map is checked honestly: on places it has not seen. Otherwise the neighbourhood helps it "guess" and hides its weakness.

The other two Pajares questions are built the same way. Do more trees fall in some municipality because it really is more dangerous there? Or is there simply more forest there, and more people who call 112, while in a small municipality the share jumps with a single case? And if a model predicts where a tree will fall on a conductor, how far can it be trusted away from the places where it was trained?

## Why this is the foundation

This is not a peculiarity of our project. Every geospatial engineering project works this way: we measure at separate points, but the decision is needed for the whole territory. Between the points and the territory there is always the same question: can we trust what we got from the data?

The code for any such calculation takes a few lines, and it can be copied. Understanding whether the answer is right cannot be copied. That is why this book is above all about understanding, and the code in it is the tool with which we test that understanding.

## What we will cover

We start from zero; no prior knowledge of statistics is needed: what is recorded in one row of a table and how to describe many numbers. Then randomness, the sample and the question of whether a number can be trusted. Then place: neighbours, surfaces between points, events on the map. And at the end, models on the map and how to check them honestly, exactly as far as the Pajares project needs. We work in Python, on real data for Asturias: open data (the forest inventory, fire detections from satellites and a terrain model) and calls to the 112 service, obtained on request.

How the lessons are built and how to work with them is on the next page.

## Sources

- MITECO, Cuarto Inventario Forestal Nacional, Asturias, table 926 «Media del incremento anual de altura por formación arbolada, especie, clase diamétrica, altitud y exposición»: *Fagus sylvatica* – 341 rows, 3,285 trees; mean annual height increment weighted by the number of trees – 0.117 m (recalculated 7 December 2026, file `33-926.xls`).
- IGN/CNIG, PNOA, «Especificaciones técnicas — vuelo LiDAR», 2012, section 2.2, items s, t, v: RMSEz ≤ 0.20 m; in areas of closed vegetation and steep slopes, errors of up to 3 × RMSE are allowed; height difference between strips ≤ 0.40 m.
