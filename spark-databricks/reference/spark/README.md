---
layout: default
title: Apache Spark architecture
permalink: /spark-databricks/reference/spark/
redirect_from:
  - /system-design/spark/
description: A runtime map, a nine-page field guide and interview questions for understanding Apache Spark.
---

[Spark & Databricks](../../) / Apache Spark

# Apache Spark architecture

A map of one classic distributed Spark application: who plans the work, who
executes it, where the bytes live and what happens on failure.

**[Open the nine-page guide](docs/Apache_Spark_Architecture_Guide.pdf)**
· **[Open the overview diagram](figures/Apache_Spark_Architecture_Map.png)**

Prepared on 14 December 2026. The original guide includes its scope and eighteen
official documentation and source-code links on page 9. These copies preserve
the original PDF and diagram.

## The runtime map

[![Spark application architecture: a driver coordinates executor processes on three worker nodes; the executors read and write shared storage and exchange shuffle data. A cluster manager allocates resources and a separate metastore supplies table metadata.](figures/Apache_Spark_Architecture_Map.png)](figures/Apache_Spark_Architecture_Map.png)

Open the image at full size to inspect the labels. Treat it as a reference map;
work through one path before trying to recall every component.

## Read in layers

| Order | Pages | Question to answer |
| --- | --- | --- |
| 1 | [1–2](docs/Apache_Spark_Architecture_Guide.pdf#page=1) | What runs on each machine, and what lives inside each process? |
| 2 | [3](docs/Apache_Spark_Architecture_Guide.pdf#page=3) | How does a CSV get read, filtered and saved? |
| 3 | [6](docs/Apache_Spark_Architecture_Guide.pdf#page=6) | How do partitions, tasks, cores and executor slots relate? |
| 4 | [4](docs/Apache_Spark_Architecture_Guide.pdf#page=4) | Why do intermediate results need to move between executors? |
| 5 | [5](docs/Apache_Spark_Architecture_Guide.pdf#page=5) | What belongs in shared storage, memory and local disk? |
| 6 | [7](docs/Apache_Spark_Architecture_Guide.pdf#page=7) | What survives a failure, and what work must be retried? |
| 7 | [8–9](docs/Apache_Spark_Architecture_Guide.pdf#page=8) | Where do the software layers fit, and where can I verify a claim? |

## Explain it without notes

**Our fixed example:** a plain, uncompressed CSV with one record per line lives
in shared storage. Keep sales where `price > 50`, then save the kept rows back
to shared storage. The program supplies the path and schema directly.

1. Trace the request from the driver to executor tasks and saved output.
2. Name what the driver sends to executors and where the input bytes come from.
3. Explain why a task, a partition, an executor and a machine are different things.
4. Give separate examples of waiting for an input and waiting for an executor slot.
5. Change the query to a total per customer. Why do partial totals for the same
   customer need to meet in a downstream aggregation task?
6. Explain what happens when an operation's working state exceeds available RAM.
7. Describe the response to a failed task, a lost executor and a lost driver.

<details markdown="1">
<summary>Check the distinctions after answering</summary>

- The cluster manager allocates resources across applications; a driver schedules
  its application's tasks on its executors.
- The DAGScheduler tracks stage dependencies; the TaskScheduler dispatches task
  attempts to available executor slots.
- A metastore describes a named table. It is not the source of the table's rows,
  and direct-path reading does not require resolving a table name.
- Executors read the input and write distributed output. A write does not require
  collecting the entire result in the driver.
- Shuffle brings contributions for a key together in the appropriate downstream
  partition. Every executor does not need every other executor's result.
- Spill files are temporary operator working data; shuffle files are intermediate
  exchange data; cached blocks support reuse. All can use local disk for different
  reasons. Saved output has a separate storage lifetime.
- Recovery depends on the failure, source availability, configuration and retry
  limits. Retrying work does not automatically make arbitrary external side
  effects exactly-once.

</details>

## Follow-up questions for an interview

- Twelve input partitions, three executors and two usable task slots per executor:
  how many tasks can run at once, assuming one core per task and no other constraint?
- Why might adding executors fail to make a query faster?
- Why can losing a shuffle block cause earlier work to run again?
- What changes when the result is collected in the driver instead of written out?

Use the guide's page 9 sources to check an answer, and state your deployment
assumptions. This guide describes classic batch Spark; it does not claim that
every Databricks execution environment has identical internals.

## Short articles to develop

Each planned article should answer one question in roughly 500–800 words, use
one focused diagram and reuse a small fictional sales example. Browser demos
illustrate mechanisms and should be labelled as simulations.

1. Where does Spark actually run?
2. How does one query become many tasks?
3. Why do executors exchange data?
4. What happens when an executor runs short of RAM?
5. What happens when a worker disappears?
6. How does a table name lead to actual files?

Later articles can connect this model to Databricks, Delta tables and query
profiles. These titles are a writing plan; the articles are not published yet.
