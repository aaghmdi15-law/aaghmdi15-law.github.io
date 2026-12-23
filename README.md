# موقع المحامي عبدالرحمن الغامدي

Static site served by GitHub Pages from `main`.

- Edit content in `_src/` (`home.html`, `articles/`), and styles in `style.css`.
- Run `python3 _src/build.py`, then commit the generated `index.html`, `articles/`, `sitemap.xml` and `favicon.svg`.

To add an article, create `_src/articles/YYYY-MM-DD-slug.html`:

```
title: ...
category: ...
date: YYYY-MM-DD
source: ...
summary: ...
---
<h2>...</h2>
<p>...</p>
```
