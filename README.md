# marginalia

Small lessons from the day job, each with a runnable demo.
Notes from the margins, illustrated with public-domain art.

**Read it as a website:** https://silviaelena.github.io/marginalia/

## Study library

Reference material for understanding systems and preparing for interviews.
The same Markdown pages are readable here and on the blog.

| Section | Contents |
| --- | --- |
| [System design](system-design/) | Architecture guides, diagrams, trade-offs and recall questions |
| [Spark architecture](system-design/spark/) | Nine-page field guide, overview diagram and a guided reading order |
| [Code](code/) | Structure for future coding exercises and implementation notes |

Use topic folders for reference material. Short, question-led articles continue
to live in `lessons/`, and deployment lessons in `devops/`.

## Lessons

<!-- lessons:start -->
| #   | Question | Tags | Demo |
| --- | -------- | ---- | ---- |
| 001 | [Who vouches for you?](lessons/001-who-vouches-for-you/) | identity, security, tokens | [demo](lessons/001-who-vouches-for-you/demo/) |
<!-- lessons:end -->

## DevOps

Notes on how code gets from a merge to production, numbered separately.

<!-- devops:start -->
| #   | Question | Tags | Demo |
| --- | -------- | ---- | ---- |
| 001 | [Who judges the canary?](devops/001-who-judges-the-canary/) | deployment, canary, statistics | [demo](devops/001-who-judges-the-canary/demo/) |
<!-- devops:end -->

## Running a demo

Every demo is a single HTML file with no build step. Browsers only allow the
Web Crypto API on secure origins such as `localhost`, so serve the folder:

```bash
cd lessons/001-who-vouches-for-you/demo
python3 -m http.server 8000
# open http://localhost:8000
```

## Writing a lesson

```bash
python3 scripts/lesson.py new 002 kebab-case-slug "The question?"
python3 scripts/lesson.py new devops 002 kebab-case-slug "The question?"
python3 scripts/lesson.py index   # refresh the tables above after editing front-matter
```

On every push, an automatic check opens each demo in a headless browser, and the
site is only published when every demo loads cleanly.

See [ABOUT.md](ABOUT.md) for the house rules and credits.

## Maintaining the blog

GitHub Pages builds the site from this repository's Markdown and shared Jekyll
layouts. Edit a lesson's `README.md` and front matter to update its article;
there is no separate copy of the article to maintain in a frontend project.

Study pages have their own titles and permalinks in `system-design/` and `code/`.
Keep PDFs under a topic's `docs/` folder and diagrams under `figures/`, alongside
the reading notes that explain them. Add a dated, sourced lesson when a question
is ready to become a short blog post.

Pull requests check demos and build the site. Merging to `main` runs the same
checks and publishes the resulting site through the existing Pages workflow.

## Copyright

© 2026 Silvia Nistor. All rights reserved, including use for AI training.
Artworks are public domain or CC0, as credited in each lesson.

