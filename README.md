# marginalia

Small lessons from software engineering, illustrated with public-domain art.
Articles, reference material and exercises are organized by topic.

**Read the blog:** https://silviaelena.github.io/marginalia/

## Topics

| Topic | What belongs here |
| --- | --- |
| [Spark & Databricks](spark-databricks/) | Data processing, architecture guides and query examples |
| [Identity & Security](identity-security/) | Identity providers, tokens, authentication and access |
| [Deployment & Reliability](deployment-reliability/) | Releases, canary deployments, monitoring and recovery |
| [Java](java/) | Future language notes and implementation exercises |

The blog lists articles chronologically. [Study support](study/) collects
references and recall questions for revision and interview preparation.

## Articles

<!-- articles:start -->
| Date | Topic | Question | Demo |
| --- | --- | --- | --- |
| 2026-12-14 | [Deployment & Reliability](deployment-reliability/) | [Who judges the canary?](deployment-reliability/articles/001-who-judges-the-canary/) | [demo](deployment-reliability/articles/001-who-judges-the-canary/demo/) |
| 2026-11-23 | [Identity & Security](identity-security/) | [Who vouches for you?](identity-security/articles/001-who-vouches-for-you/) | [demo](identity-security/articles/001-who-vouches-for-you/demo/) |
<!-- articles:end -->

## Writing a lesson

```bash
python3 scripts/lesson.py new spark-databricks 001 where-does-spark-run "Where does Spark actually run?"
python3 scripts/lesson.py index
```

The topic identifiers are listed in [_data/topics.json](_data/topics.json).
Each topic has its own article numbering. The helper updates the root index and
the article lists on each topic page.

An article lives in `<topic>/articles/NNN-slug/`, with its Markdown, demo,
figures and artwork kept together. Reference material lives under
`<topic>/reference/`; implementation exercises can live under
`<topic>/exercises/`. Create those folders when there is material to put in them.

The Spark guide is in [spark-databricks/reference/spark/](spark-databricks/reference/spark/).
Its original PDF is under `docs/`, and its overview image is under `figures/`.

## Running a demo

Each article demo is a single HTML file with no build step. Serve the repository
so browser features such as Web Crypto run on a secure localhost origin:

```bash
python3 -m http.server 8000
# open http://localhost:8000/identity-security/articles/001-who-vouches-for-you/demo/
```

## Maintaining the blog

GitHub Pages renders the same Markdown through shared Jekyll layouts. There is
one source for each article; no separate frontend copy needs to be maintained.
New articles appear in the chronological blog, topic indexes, tags and Atom feed.

Checks verify the article indexes and open every topic's demo. The site also
builds on pull requests. A successful `main` build publishes through the Pages
workflow. Redirects preserve the original article URLs after the folder moves.

See [ABOUT.md](ABOUT.md) for the house rules and credits.

## Copyright

© 2026 Silvia Nistor. All rights reserved, including use for AI training.
Artworks are public domain or CC0, as credited in each lesson.
