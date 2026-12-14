---
title: About
permalink: /about/
---

# About

**marginalia** is a notebook of small lessons from everyday software engineering.
Each lesson takes one question I ran into at work, explains it in plain words,
lets you try it in a runnable demo, and asks how AI is changing the answer.

Medieval scribes wrote in the margins of the books they copied: corrections,
questions, small drawings. This is my margin.

## House rules

1. **Ideas, not workplaces.** Lessons are general questions. They never name an
   employer, client, internal system or colleague.
2. **One question per lesson.** A reader should finish it in about ten minutes.
3. **Runnable, forever.** Every demo is a single HTML file with no build step,
   no accounts and no API keys. An automatic check opens every demo on each change.
4. **Sourced.** Every factual claim links to a public source. Vendor statistics are
   labelled as vendor statistics.
5. **Under AI.** Every lesson ends with how the topic is changing because of AI.
   *Now* holds dated, sourced facts. *Next* holds predictions, labelled as opinion,
   so they can be checked later.
6. **Public-domain art.** One credited CC0 or public-domain artwork per lesson.

## Anatomy of a lesson

```
<topic>/articles/NNN-slug/
  README.md   the lesson
  demo/       a single-file demo you can run locally
  figures/    hand-made SVG diagrams, only where a picture beats a paragraph
  art/        one public-domain artwork and its credit
```

Topics are Spark & Databricks, Identity & Security, Deployment & Reliability,
and Java. Each topic has its own article numbering. Longer reference material
and implementation exercises live under that topic's `reference/` and
`exercises/` folders when available. The [study page](https://silviaelena.github.io/marginalia/study/) collects
material for revision and interview preparation.

Sections: artwork and epigraph · in short · the question · the lesson · the demo ·
under AI (now / next) · sources.

Short articles aim for roughly 500–800 words, with a focused example and diagram.
Longer architecture guides are reference material and have a separate reading
order; they do not have to fit the article template.

## Credits

- The idea of pairing plain markdown writing with art comes from
  [HUMAN.md](https://www.human-md.ai/). The theme, wording, diagrams and code here
  are my own.
- Art comes from open-access collections:
  [The Met](https://www.metmuseum.org/about-the-met/policies-and-documents/open-access),
  [Rijksmuseum](https://www.rijksmuseum.nl/en/research/conduct-research/data/policy),
  [Art Institute of Chicago](https://www.artic.edu/open-access/open-access-images),
  [Smithsonian](https://www.si.edu/openaccess) and the
  [British Library](https://www.flickr.com/photos/britishlibrary/).

## Copyright

© 2026 Silvia Nistor. All rights reserved. You are welcome to read and link to
these lessons. Copying, republishing or reusing the text, diagrams or code,
including for training AI models, requires my written permission.

Artworks are in the public domain or CC0, as credited in each lesson.
