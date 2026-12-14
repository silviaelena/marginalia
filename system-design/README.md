---
layout: default
title: System design
permalink: /system-design/
description: Architecture references and interview practice, one system at a time.
---

# System design

Architecture references to read slowly, revisit and explain from memory.
Each topic keeps its diagrams and longer guides beside a short study index.

## Topics

| Topic | Material | Start here |
| --- | --- | --- |
| [Apache Spark](spark/) | Nine-page architecture guide, overview diagram and recall questions | Trace a CSV from shared storage through executor tasks to saved output |

## Practise the architecture

For each system, be able to explain:

1. **Responsibilities:** which component owns each decision?
2. **Data movement:** where are the durable data and the temporary working state?
3. **Concurrency:** which operations can overlap, and which depend on earlier results?
4. **Resources:** what limits the number of tasks running at once?
5. **Failure:** what is lost, what survives, and who retries the work?
6. **Trade-offs:** which assumption would change your design?

Start with a two-minute explanation. Add implementation details only when you
can locate them on the architecture diagram.

## Reading notes and published lessons

These pages are study references. Short articles in [Lessons](../#lessons)
take one question at a time and link back to the relevant reference material.
[DevOps](../#devops) covers deployment and operations; [Code](../code/) is for
future implementation exercises.
