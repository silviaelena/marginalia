---
layout: lesson
topic: deployment-reliability
permalink: /deployment-reliability/articles/001-who-judges-the-canary/
redirect_from:
  - /devops/001-who-judges-the-canary/
number: "001"
title: Who judges the canary?
summary: How a canary deploy decides on its own whether a new version is safe, and why it starts two new copies of the app instead of one.
date: 2026-12-14
last_verified: 2026-12-14
tags: [deployment, canary, statistics]
takeaways:
  - A **canary** runs the new version on a few machines first and compares it with the old one.
  - The fair comparison is with a **fresh copy of the old version** (the baseline), not with the long-running production machines.
  - The judge runs a **statistical test per metric**, turns the results into a **score from 0 to 100** and compares it with two thresholds.
  - A passing canary means *"no worse than before"*, not *"correct"*.
---

# 001 · Who judges the canary?

![Artwork: to be chosen, see art/CREDIT.md](art/art.jpg)

> *Festina lente.* Make haste slowly.
>
> A favourite saying of Augustus, recorded by Suetonius, *Lives of the Caesars*, Augustus 25

## The question

You merge a change and the pipeline builds it. The production deploy starts,
and the rollout dashboard shows something odd. Before any new machines appear,
the system starts **two** extra copies of the app: one called *experiment*
and one called *control*. Then it waits, sometimes for an hour, and runs an
"analysis". Only after that does it replace the old machines.

Why two copies? What is it waiting for? And who decides that the new version
is good enough?

## The lesson

### The bird in the mine

Coal miners once carried canaries underground. The bird reacted to poisonous
gas before people did, so a sick canary was a warning to get out
(**TODO (verify):** [Wikipedia, *Animal sentinel*](https://en.wikipedia.org/wiki/Animal_sentinel)).

Software kept the name. The SRE Workbook defines canarying as *"a partial and
time-limited deployment of a change in a service and its evaluation"*. The part
that gets the change is the **canary**, and the rest is the **control**
([Google SRE Workbook, ch. 16](https://sre.google/workbook/canarying-releases/)).
If the canary gets sick, only a small slice of users notices, and the rollout stops.

### Why two new copies, not one

The obvious plan is to start one machine with the new version and compare it with
the production machines that are already running. Netflix explains why that
comparison is unfair: old machines have been running for days, with warm caches,
fuller memory and long-lived connections. A newly started machine looks different
**even if the code is identical**
([Netflix Tech Blog, 2018](https://netflixtechblog.com/automated-canary-analysis-at-netflix-with-kayenta-3260bc7acc69)).

So the system starts two machines at the same moment, with the same share of
traffic:

| Group | Version | Age | Role |
| ----- | ------- | --- | ---- |
| **production** (stable) | old | days | serves almost everyone; not part of the test |
| **baseline** (control) | old | minutes | the fair comparison |
| **canary** (experiment) | new | minutes | the thing being judged |

The baseline and the canary differ in **only one thing**: the code. Any
difference in their metrics is then most likely caused by the change.

<figure class="diagram">
  <img src="figures/canary-timeline.svg" alt="Timeline of a canary rollout. Old production pods run the whole time. When the rollout starts, a baseline pod with the old version and a canary pod with the new version start together. They run side by side during the analysis window. At the end the judge scores them. On a pass, new-version pods scale up and the old production pods scale down, and the baseline and canary are removed. On a fail, the new pods never start and production is unchanged.">
  <figcaption>The baseline and canary are born together and judged together. Production carries on untouched until the judge says pass.</figcaption>
</figure>

In [Argo Rollouts](https://argo-rollouts.readthedocs.io/en/stable/features/experiment/),
a Kubernetes rollout controller, this pair is an **Experiment**: two short-lived
ReplicaSets, one from the stable pod spec and one from the new one, with an
**AnalysisRun** beside them. When the experiment ends, the two ReplicaSets scale
down. If the analysis passes, the rollout carries on and replaces the old pods.

### The judge

The judge most often paired with this setup is
[Kayenta](https://github.com/spinnaker/kayenta), an automated canary analysis
service that Netflix and Google open-sourced in 2018
([Netflix](https://netflixtechblog.com/automated-canary-analysis-at-netflix-with-kayenta-3260bc7acc69),
[Google Cloud](https://cloudplatform.googleblog.com/2018/04/introducing-Kayenta-an-open-automated-canary-analysis-tool-from-Google-and-Netflix.html)).
Argo Rollouts can call it as an analysis provider
([docs](https://argo-rollouts.readthedocs.io/en/stable/analysis/kayenta/)).

Kayenta fetches the same metrics for both groups from a monitoring system, such
as latency, error rate, CPU and memory. Its default judge then works in four
steps ([Spinnaker, *How canary judgment works*](https://spinnaker.io/docs/guides/user/canary/judge/)):

1. **Check the data.** A metric with no data is set aside. If half or more of the
   metrics have no data, the canary fails.
2. **Remove outliers** (optional).
3. **Compare each metric** with a
   [Mann–Whitney U test](https://en.wikipedia.org/wiki/Mann%E2%80%93Whitney_U_test)
   at 98% confidence. The metric is labelled `Pass`, `High` (canary significantly
   higher) or `Low`.
4. **Score:** the share of metrics that passed, from 0 to 100, as a weighted
   average over metric groups. A failing **critical** metric sets the score to 0.

The score is then compared with two thresholds that you choose. Argo's example
uses `pass: 90` and `marginal: 75`:

| Score | Result |
| ----- | ------ |
| ≥ pass | **Pass**: the rollout continues |
| ≥ marginal | **Marginal**: in between; the rollout tool decides how to treat it |
| below marginal | **Fail**: the rollout aborts and traffic returns to the stable version |

### Why a rank test, not averages

Metrics from real machines are noisy and rarely follow a bell curve. A single
slow request can move an average a lot. The Mann–Whitney test asks a simpler
question: *if I pick one sample from each group, how often is the canary's
higher?* It only looks at the **order** of the values, so one wild value counts
like any other high value. The judge also ignores differences that are tiny
compared with the size of the shift, so small noise doesn't fail a deploy.

> [!IMPORTANT]
> **A canary answers "is the new version worse than the old one?", not "is it
> correct?"** A bug that is in both versions, or that no metric measures, passes.
> A service with very little traffic produces too few samples to show any
> difference. Canaries add to tests and reviews; they don't replace them.

## The demo

A baseline, a canary and a judge, in one HTML file. The metrics are simulated
in your browser. Nothing is deployed.

<figure class="demo">
  <iframe src="demo/" title="Demo: a canary judge" loading="lazy"></iframe>
  <figcaption><a href="demo/">Open the demo full screen</a>, or run it locally:
  <code>cd demo &amp;&amp; python3 -m http.server 8000</code></figcaption>
</figure>

What to try:

1. Run the analysis with no changes. Both groups run the same code, so every
   metric passes and the score is 100.
2. Make the canary **20% slower**. Latency is labelled `High` and the score drops
   to 75: marginal.
3. Make it only **3% slower**. The test can't tell this apart from noise, so it
   passes. Raise the number of samples and run again.
4. Add **errors** to the canary. Errors are marked critical, so the score goes
   straight to 0.
5. Tick **"Compare with long-running production instead of a fresh baseline"**,
   with no change to the code. The old machines are warmer, so the identical
   canary looks worse. This is why the baseline exists.
6. Keep the 20% slowdown and raise the **noise** to 50%. The slowdown now hides
   in the noise between machines and slips through.

## Under AI

<div class="card now" markdown="1">

### Now (facts, with sources)

- **More AI use went with less stable delivery in 2024.** Google's DORA research
  estimated that a 25% increase in AI adoption was associated with a 7.2% drop in
  delivery stability and a 1.5% drop in throughput
  ([Google Cloud, 2024 DORA report](https://cloud.google.com/blog/products/devops-sre/announcing-the-2024-dora-report)).
- **In 2025 throughput recovered, stability did not.** The 2025 DORA report found
  about 90% of respondents using AI, now linked to higher delivery throughput,
  but still associated with more instability
  ([Google, 2025 DORA report](https://blog.google/innovation-and-ai/technology/developers-tools/dora-report-2025/)).
  **TODO:** link the primary report on dora.dev.
- **The classic judge is statistics, not machine learning.** Kayenta's default
  judge uses a Mann–Whitney U test with fixed constants such as 98% confidence
  ([Spinnaker docs](https://spinnaker.io/docs/guides/user/canary/judge/)).
- **TODO (verify, vendor claim):** commercial delivery tools advertise ML-based
  deployment verification, for example Harness *Continuous Verification*.

</div>

<div class="card next" markdown="1">

### Next (my opinion)

- **The canary becomes the reviewer that never trusts the author.** When code is
  written faster than people can read it, the deploy gate that measures real
  behaviour matters more, not less.
- **Agents that deploy will need the same gate as people.** An agent that can
  merge and release should hit the same baseline, canary and judge, with no
  shortcut.
- **AI explains, statistics decide.** I expect language models to summarise why a
  canary failed (which metric, which endpoint, which commit). The pass/fail
  decision should stay with a test that gives the same answer every time.
- The epigraph still holds: the faster the code arrives, the more a deploy
  should *make haste slowly*.

</div>

## Sources

- Google SRE Workbook, ch. 16, *Canarying Releases*: <https://sre.google/workbook/canarying-releases/>
- Netflix Tech Blog, *Automated Canary Analysis at Netflix with Kayenta* (2018): <https://netflixtechblog.com/automated-canary-analysis-at-netflix-with-kayenta-3260bc7acc69>
- Google Cloud Blog, *Introducing Kayenta* (2018): <https://cloudplatform.googleblog.com/2018/04/introducing-Kayenta-an-open-automated-canary-analysis-tool-from-Google-and-Netflix.html>
- Spinnaker, *How canary judgment works*: <https://spinnaker.io/docs/guides/user/canary/judge/>
- Argo Rollouts, *Experiment CRD*: <https://argo-rollouts.readthedocs.io/en/stable/features/experiment/>
- Argo Rollouts, *Kayenta analysis*: <https://argo-rollouts.readthedocs.io/en/stable/analysis/kayenta/>
- Kayenta source: <https://github.com/spinnaker/kayenta>
- Mann–Whitney U test: <https://en.wikipedia.org/wiki/Mann%E2%80%93Whitney_U_test>
- Google Cloud Blog, *Announcing the 2024 DORA report*: <https://cloud.google.com/blog/products/devops-sre/announcing-the-2024-dora-report>
- Google, *How are developers using AI? Inside Google's 2025 DORA report*: <https://blog.google/innovation-and-ai/technology/developers-tools/dora-report-2025/>
- TODO: Suetonius, *Augustus* 25, public-domain translation (e.g. LacusCurtius)
- TODO: Wikipedia, *Animal sentinel*, or a primary source on canaries in mines

**Art:** see [art/CREDIT.md](art/CREDIT.md).
