#!/usr/bin/env python3
"""Check built navigation, topic pages, study resources and legacy redirects."""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
SITE = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "_site").resolve()
BASE = re.search(r"^baseurl:\s*(.*?)\s*$", (ROOT / "_config.yml").read_text(), re.M).group(1).strip("\"'")
TOPICS = json.loads((ROOT / "_data/topics.json").read_text())


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if value and (key == "href" or (tag == "img" and key == "src")):
                self.urls.append(value)


def built_file(url):
    path = unquote(urlsplit(url).path)
    if BASE and (path == BASE or path.startswith(BASE + "/")):
        path = path[len(BASE):]
    result = SITE / path.lstrip("/")
    return result / "index.html" if result.is_dir() else result


pages = ["/", "/study/", "/tags/", "/spark-databricks/reference/spark/"]
pages += [f"/{topic['id']}/" for topic in TOPICS]
for path in pages:
    source = built_file(BASE + path)
    assert source.is_file(), f"Missing built page: {path}"
    parser = Links()
    parser.feed(source.read_text())
    for link in parser.urls:
        if urlsplit(link).scheme or link.startswith("//"):
            continue
        target = built_file(urljoin(BASE + path, link))
        assert target.is_file(), f"{path}: broken link {link}"

home = (SITE / "index.html").read_text()
feed = ET.fromstring((SITE / "feed.xml").read_text().lstrip())
entries = feed.findall("{http://www.w3.org/2005/Atom}entry")
articles = []
for topic in TOPICS:
    for source in (ROOT / topic['id'] / 'articles').glob('*/README.md'):
        route = re.search(r"^permalink:\s*(\S+)", source.read_text(), re.M).group(1)
        assert built_file(BASE + route).is_file(), f"Missing article: {route}"
        assert BASE + route in home, f"Article missing from chronological blog: {route}"
        articles.append(route)
assert len(entries) == len(articles), "Atom feed does not include every article"

redirects = {
    "/lessons/001-who-vouches-for-you/": "/identity-security/articles/001-who-vouches-for-you/",
    "/devops/001-who-judges-the-canary/": "/deployment-reliability/articles/001-who-judges-the-canary/",
    "/lessons/001-who-vouches-for-you/demo/": "/identity-security/articles/001-who-vouches-for-you/demo/",
    "/devops/001-who-judges-the-canary/demo/": "/deployment-reliability/articles/001-who-judges-the-canary/demo/",
    "/system-design/spark/": "/spark-databricks/reference/spark/",
    "/system-design/": "/study/",
    "/code/": "/java/",
}
for old, new in redirects.items():
    source = built_file(BASE + old)
    assert source.is_file(), f"Missing redirect: {old}"
    assert BASE + new in source.read_text(), f"Wrong redirect destination: {old}"
    assert built_file(BASE + new).is_file(), f"Missing redirect destination: {new}"

print(f"Checked {len(pages)} navigation pages, {len(articles)} articles, feed and {len(redirects)} redirects.")
