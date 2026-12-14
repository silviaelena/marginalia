---
layout: default
title: Study support
permalink: /study/
description: References and recall exercises for revision and interview preparation, organized by topic.
redirect_from:
  - /system-design/
---

# Study support

Reference material and practice collected from the same topics as the blog.
Read a focused article, use its examples, then explain the idea without notes.

| Topic | Available material | Practise explaining |
| --- | --- | --- |
| [Spark & Databricks](../spark-databricks/) | [Spark architecture guide](../spark-databricks/reference/spark/) and overview diagram | Follow a CSV through reading, filtering and saving, then discuss scheduling and recovery |
| [Identity & Security](../identity-security/) | [Identity provider article and token demo](../identity-security/articles/001-who-vouches-for-you/) | Explain who signs a token and why another application trusts it |
| [Deployment & Reliability](../deployment-reliability/) | [Canary deployment article and demo](../deployment-reliability/articles/001-who-judges-the-canary/) | Explain how a release is evaluated and which evidence supports a rollout decision |
| [Java](../java/) | Planned | Future language and coding exercises |

## An architecture checklist

Use these questions while studying any relevant system:

1. Who owns each responsibility?
2. Where are the durable data and the temporary working state?
3. What can run concurrently, and what depends on earlier results?
4. What limits the available execution resources?
5. What is lost on failure, and how does recovery work?
6. Which assumption or trade-off would change the design?

Keep the first explanation short. Use a diagram to add detail when a question
calls for it. The [blog](../#articles) presents articles chronologically; each
topic collects its articles, references and exercises in one place.
