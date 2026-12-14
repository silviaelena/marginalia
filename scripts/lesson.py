#!/usr/bin/env python3
"""Create articles inside a topic and refresh the Markdown indexes.

  python3 scripts/lesson.py new spark-databricks 001 slug "Question?"
  python3 scripts/lesson.py index
  python3 scripts/lesson.py index --check

Topic identifiers are defined in _data/topics.json. Numbering is per topic.
"""
import datetime
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOPICS = {item["id"]: item for item in json.loads((ROOT / "_data/topics.json").read_text())}
README = ROOT / "README.md"

LESSON_TEMPLATE = """---
layout: lesson
topic: {topic}
permalink: /{topic}/articles/{number}-{slug}/
number: "{number}"
title: {title_yaml}
summary: TODO one sentence.
date: {today}
last_verified: {today}
tags: []
takeaways:
  - TODO three or four one-line points, shown as "In short".
---

# {number} · {title}

![Artwork: to be chosen, see art/CREDIT.md](art/art.jpg)

> *Epigraph.*
>
> Author, *Work*

## The question

## The lesson

## The demo

<figure class="demo">
  <iframe src="demo/" title="Demo: TODO" loading="lazy"></iframe>
  <figcaption><a href="demo/">Open the demo full screen</a>, or run it locally:
  <code>cd demo &amp;&amp; python3 -m http.server 8000</code></figcaption>
</figure>

What to try:

1.

## Under AI

<div class="card now" markdown="1">

### Now (facts, with sources)

</div>

<div class="card next" markdown="1">

### Next (my opinion)

</div>

## Sources

**Art:** see [art/CREDIT.md](art/CREDIT.md).
"""

DEMO_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noai, noimageai">
<title>{number} · {html_title}</title>
</head>
<body>
<main>
  <h1>{html_title}</h1>
</main>
<script>
</script>
</body>
</html>
"""

CREDIT_TEMPLATE = """# Art credit

| Field       | Value |
| ----------- | ----- |
| Title       |       |
| Artist      |       |
| Date        |       |
| Institution |       |
| Source URL  |       |
| Licence     | CC0 / public domain |
"""


def front_matter(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        sys.exit(f"{path}: missing front matter")
    data = {}
    for line in match.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep and not line.startswith(" "):
            value = value.strip()
            if value.startswith('"'):
                value = json.loads(value)
            data[key.strip()] = value
    return data


def lessons(topic):
    root = ROOT / topic / "articles"
    if not root.is_dir():
        return
    for folder in sorted(p for p in root.iterdir() if p.is_dir() and not p.name.startswith("_")):
        fm = front_matter(folder / "README.md")
        if fm.get("topic") != topic:
            sys.exit(f"{folder}: front-matter topic must be {topic}")
        yield folder, fm


def table(topic=None):
    articles = [(key, folder, fm) for key in TOPICS if topic in (None, key)
                for folder, fm in lessons(key)]
    articles.sort(key=lambda item: (item[2].get("date", ""), item[0], item[1].name), reverse=True)
    if not articles:
        return "No articles have been published in this topic yet."
    if topic:
        rows = ["| Date | Question | Demo |", "| --- | --- | --- |"]
    else:
        rows = ["| Date | Topic | Question | Demo |", "| --- | --- | --- | --- |"]
    for key, folder, fm in articles:
        link = f"articles/{folder.name}/" if topic else f"{key}/articles/{folder.name}/"
        title = fm["title"].replace("|", r"\|")
        question = f"[{title}]({link})"
        demo = f"[demo]({link}demo/)"
        if topic:
            rows.append(f"| {fm['date']} | {question} | {demo} |")
        else:
            label = TOPICS[key]["title"]
            rows.append(f"| {fm['date']} | [{label}]({key}/) | {question} | {demo} |")
    return "\n".join(rows)


def index(check):
    paths = [(README, None)] + [(ROOT / key / "README.md", key) for key in TOPICS]
    for path, topic in paths:
        text = path.read_text(encoding="utf-8")
        start, end = "<!-- articles:start -->", "<!-- articles:end -->"
        pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
        if not pattern.search(text):
            sys.exit(f"{path}: article index markers not found")
        updated = pattern.sub(lambda _: f"{start}\n{table(topic)}\n{end}", text)
        if check and updated != text:
            sys.exit(f"{path.relative_to(ROOT)}: index is out of date; run python3 scripts/lesson.py index")
        if not check and updated != text:
            path.write_text(updated, encoding="utf-8")
    print("Article indexes are up to date" if check else "Article indexes updated")


def new(topic, number, slug, title):
    if topic not in TOPICS or not re.fullmatch(r"\d{3}", number) or not re.fullmatch(r"[a-z0-9-]+", slug) or not title.strip():
        sys.exit(__doc__)
    root = ROOT / topic / "articles"
    root.mkdir(exist_ok=True)
    folder = root / f"{number}-{slug}"
    if any(p.name.startswith(number + "-") for p in root.iterdir()):
        sys.exit(f"{topic} {number} already exists")
    values = {"number": number, "title": title, "html_title": html.escape(title),
              "title_yaml": json.dumps(title, ensure_ascii=False), "topic": topic,
              "slug": slug, "today": datetime.date.today().isoformat()}
    for name in ("demo", "art", "figures"):
        (folder / name).mkdir(parents=True)
    (folder / "README.md").write_text(LESSON_TEMPLATE.format(**values), encoding="utf-8")
    (folder / "demo/index.html").write_text(DEMO_TEMPLATE.format(**values), encoding="utf-8")
    (folder / "art/CREDIT.md").write_text(CREDIT_TEMPLATE, encoding="utf-8")
    print(f"created {folder.relative_to(ROOT)}")
    index(check=False)


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["new"] and len(args) == 5:
        new(*args[1:])
    elif args[:1] == ["index"]:
        index(check="--check" in args)
    else:
        sys.exit(__doc__)
