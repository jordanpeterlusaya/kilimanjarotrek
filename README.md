# Kilimanjaro Treks

English-language tourism site for **Kilimanjaro Treks** (logo wordmark: Mount Kilimanjaro Treks).

## Pages

- `index.html` — home
- `kilimanjaro.html` — full Mount Kilimanjaro guide (introduction, geography, nature/zones, history & culture, routes comparison, choosing a route, summit night, safety, why climb, cited sources)
- `blog/index.html` — blog listing
- `blog/posts/*.html` — individual posts (add a new file here, then link it from the blog index)

Nav covers **Home**, **Kilimanjaro**, and **Blog** only.

## Stack

Static HTML, CSS, and JavaScript. Typography matches the Wild Legacy Safaris reference feel: **Literata** (display), **Caveat** (script / muandiko accents), **Karla** (body).

## Local preview

```bash
python3 -m http.server 8080 --bind 127.0.0.1
```

Open `http://127.0.0.1:8080`.

## Soft links

Natural bold phrases in Kilimanjaro content (for example “guided Lemosho trek”, “Lemosho Route”) link to the Ultimate Kilimanjaro Lemosho page. The raw URL is never shown as visible text.
