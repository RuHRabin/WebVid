# WebVid: films made entirely in code

Small films and video tools that run in your browser. Every frame is drawn on a canvas, the music is synthesized live with the Web Audio API, and the result can be saved as a real video file. Nothing is uploaded; everything happens on your own machine.

**[Open the WebVid reel](https://ruhrbin.site/WebVid/)** · **[Watch SIGNAL](https://ruhrbin.site/WebVid/signal.html)**

![SIGNAL, a film synthesized in the browser: a widescreen frame of a sunset over hills with a play timeline and an Export .webm button](.github/preview.webp)

## What's inside

| Page | What it does |
|---|---|
| [The reel](https://ruhrbin.site/WebVid/) (`index.html`) | The index. It lists every film and tool in this repo as a 3D card, over a backdrop of film frames drifting through depth. It builds itself from the repo (see below). |
| [SIGNAL](https://ruhrbin.site/WebVid/signal.html) (`signal.html`) | A 24-second widescreen (2.39 : 1) film synthesized in real time. Every frame is a pure function of time, so you can drag the timeline and the film follows, grain included. **Export .webm** replays the reel and records the canvas plus the synthesized score into a real `.webm` file. |
| [One Line](https://ruhrbin.site/WebVid/one-line.html) (`one-line.html`) | A 66-second life drawn as one unbroken line: a heartbeat, a house, a kite, a bicycle, someone, a city, the sea, a bench. At the end the whole drawing curls into a ring and joins up with its own beginning. Solo piano score. |
| [Paper Sea](https://ruhrbin.site/WebVid/paper-sea.html) (`paper-sea.html`) | A one-minute cut-paper film. A letter folds itself into a boat and sails through a storm to get home. Shot "on twos" at 12 poses a second, like stop-motion, with a music-box waltz. |
| [Last Train](https://ruhrbin.site/WebVid/last-train.html) (`last-train.html`) | A one-minute ride home on a rainy night. Every raindrop on the window holds its own upside-down picture of the city, and the rails keep time with the electric piano. |
| [Heartstring Studio](https://ruhrbin.site/WebVid/0.html) (`0.html`) | Turns a short story into a video file with music. Pick one of four stories, add a title and a dedication, choose the length (up to 30 minutes), resolution (720p or 1080p) and frame rate (24, 30 or 60 fps), and use generated piano music, your own song or no music. Then preview it, or record and download it. |
| [Anatomy of a Story](https://ruhrbin.site/WebVid/ANATOMY%20OF%20A%20STORY/) (`ANATOMY OF A STORY/`) | A 50-second visual essay in five chapters: a glowing book dissolves into ink, a tension arc, character constellations, symbols and a final emblem, with a live score. |
| [Nostalgic Memory, VHS 1997](https://ruhrbin.site/WebVid/nostalgia.html) (`nostalgia.html`) | A generative VHS-tape memory: click to "insert the cassette" for grainy, colour-shifted visuals and sound, made with Canvas 2D and Web Audio. |

## Adding a new film

The index page finds new work by itself. Push either of these and it joins the reel:

- an `.html` file in the repo root, or
- a folder with an `index.html` inside (a sub-site; everything below it belongs to it).

The card takes its name and text from the page's `<title>` and `<meta name="description">`. A title like `Name: tagline | WebVid` or `Name – tagline` is split into name and tagline. These optional tags in the page's `<head>` fine-tune it:

```html
<meta name="webvid:cover" content="assets/covers/my-film.jpg"> <!-- card picture (else og:image, else a poster drawn in code) -->
<meta name="webvid:tag" content="FILM · 00:30">                <!-- small label above the title -->
<meta name="webvid:order" content="2">                         <!-- lower comes first; the lowest is the big featured card -->
<meta name="webvid:hide" content="true">                       <!-- leave this page out -->
```

A folder can also hold a `preview.jpg`, `preview.png`, `preview.webp` or `og.jpg` for its card.

How the list is built:

1. **`works.json`**: the GitHub Action in `.github/workflows/index.yml` runs `.github/scripts/build_index.py` on every push and commits the updated list. You can run the script by hand too.
2. **GitHub API**: if `works.json` is missing, the page reads the repo tree live. With `works.json` present, it still checks the API at most every 6 hours and adds anything newer with a **NEW** badge.
3. **Built-in list**: if both fail (offline, or the API's rate limit), the page falls back to a list inside `index.html`.

## Controls (SIGNAL, One Line, Paper Sea, Last Train)

- <kbd>Space</kbd>: play or pause
- <kbd>←</kbd> <kbd>→</kbd>: seek
- Drag the timeline to scrub
- Add `?t=30` to the address of One Line, Paper Sea or Last Train to open it at that second

## How it works

- **Canvas 2D** draws every frame.
- **Web Audio API** synthesizes the music and sound in real time; there are no audio files (except your own song, if you upload one in Heartstring Studio).
- **MediaRecorder** records the canvas and the audio together into a video file in the browser.
- Each page is a single HTML file with no build step and no dependencies apart from web fonts.

Recording happens in real time, so a 5-minute video takes 5 minutes to record. Keep the tab visible while it records.

## Run locally

```bash
git clone https://github.com/RuHRabin/WebVid.git
cd WebVid
python3 -m http.server 8000
```

Then open http://localhost:8000. You can also open the HTML files directly in a browser.

## Author

Made by **Rakib Ul Hasan Rabin** ([ruhrbin.site](https://ruhrbin.site), [GitHub](https://github.com/RuHRabin), [X](https://x.com/RuHRabin)).

## License

[MIT](LICENSE).
