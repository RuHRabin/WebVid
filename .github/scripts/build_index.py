#!/usr/bin/env python3
"""Build works.json: the list of every page and sub-folder site in this repo.

The WebVid index page (index.html) reads works.json to draw its cards.
A GitHub Action runs this on every push, so a new page or folder shows up
on the index by itself. You can also run it by hand:

    python3 .github/scripts/build_index.py

Rules
  * every .html file in the repo root is a work (except index.html and 404.html)
  * every folder that has an index.html is one work (a "sub-site")
  * in a folder with no index.html, each .html file is a work
  * folders starting with "." or "_", plus assets/ and node_modules/, are skipped
  * a page can opt out with <meta name="webvid:hide" content="true">

Optional per-page metadata (all read from the page's <head>):
  <title>, <meta name="description">, <meta property="og:image">,
  <meta name="webvid:title">, <meta name="webvid:tagline">,
  <meta name="webvid:order" content="1">  (lower comes first),
  <meta name="webvid:tag" content="FILM">,
  <meta name="webvid:cover" content="cover.jpg">  (card picture; else og:image)
A folder can also hold preview.jpg / preview.png / preview.webp / og.jpg
to use as its card picture.
"""
import html
import json
import os
import re
import sys
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "works.json")
SITE = "https://ruhrbin.site/WebVid/"  # public base URL, used to turn og:image links back into repo paths
SKIP_FILES = {"index.html", "404.html"}
SKIP_DIR = re.compile(r"^(\.|_)|^(assets|node_modules)$")
PREVIEWS = ("preview.webp", "preview.jpg", "preview.png", "og.jpg", "og.png", "cover.jpg", "cover.png")


class Head(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta, self.title, self._in_title, self.done = {}, "", False, False

    def handle_starttag(self, tag, attrs):
        if self.done:
            return
        a = dict(attrs)
        if tag == "title":
            self._in_title = True
        elif tag == "meta":
            key = (a.get("property") or a.get("name") or "").lower()
            if key and "content" in a and key not in self.meta:
                self.meta[key] = a["content"] or ""
        elif tag == "body":
            self.done = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def split_title(raw):
    t = re.sub(r"\s*[|·]\s*WebVid\s*$", "", html.unescape(raw or "").strip())
    m = re.match(r"^(.+?)\s+[–—-]\s+(.+)$", t) or re.match(r"^(.+?):\s+(.+)$", t)
    return (m.group(1).strip(), m.group(2).strip()) if m else (t, "")


def local_image(url, page_path):
    """Turn an og:image URL into a path relative to the repo root when it points into this site."""
    if not url:
        return ""
    if url.startswith(SITE):
        url = url[len(SITE):]
    elif urlparse(url).scheme:
        return url  # some other site: keep the full URL
    rel = urljoin(page_path, url)
    return rel if os.path.isfile(os.path.join(ROOT, rel)) else ""


def read_work(path, kind):
    with open(os.path.join(ROOT, path), encoding="utf-8", errors="replace") as f:
        p = Head()
        p.feed(f.read(200_000))
    m = p.meta
    if m.get("webvid:hide", "").lower() in ("1", "true", "yes"):
        return None
    name, tagline = split_title(p.title)
    folder = os.path.dirname(path)
    if not name:
        name = (folder or os.path.splitext(os.path.basename(path))[0]).replace("-", " ").replace("_", " ")
    image = local_image(m.get("webvid:cover") or m.get("og:image") or m.get("twitter:image"), path)
    if not image and kind == "folder":
        image = next((f"{folder}/{n}" for n in PREVIEWS if os.path.isfile(os.path.join(ROOT, folder, n))), "")
    href = (folder + "/") if kind == "folder" else path
    try:
        order = float(m.get("webvid:order", "50"))
    except ValueError:
        order = 50
    return {
        "href": href,
        "kind": kind,
        "title": m.get("webvid:title") or name,
        "tagline": m.get("webvid:tagline") or tagline,
        "description": m.get("description") or m.get("og:description") or "",
        "image": image,
        "tag": m.get("webvid:tag", ""),
        "order": order,
    }


def find_works():
    found = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        rel = os.path.relpath(dirpath, ROOT).replace(os.sep, "/")
        rel = "" if rel == "." else rel
        dirnames[:] = sorted(d for d in dirnames if not SKIP_DIR.search(d))
        htmls = sorted(f for f in filenames if f.lower().endswith(".html"))
        if not rel:
            found += [(f, "page") for f in htmls if f not in SKIP_FILES]
        elif "index.html" in htmls:
            found.append((f"{rel}/index.html", "folder"))
            dirnames[:] = []  # a sub-site owns everything below it
        else:
            found += [(f"{rel}/{f}", "page") for f in htmls if f != "404.html"]
    return found


def main():
    works = [w for w in (read_work(p, k) for p, k in find_works()) if w]
    works.sort(key=lambda w: (w["order"], w["title"].lower()))
    data = {"generated": True, "count": len(works), "works": works}
    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    old = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
    if text != old:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"works.json: {len(works)} works" + ("" if text != old else " (unchanged)"))
    for w in works:
        print(f"  {w['href']:32} {w['title']}")


if __name__ == "__main__":
    main()
