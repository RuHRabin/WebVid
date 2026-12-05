# WebVid: films made entirely in code

Small films and video tools that run in your browser. Every frame is drawn on a canvas, the music is synthesized live with the Web Audio API, and the result can be saved as a real video file. Nothing is uploaded; everything happens on your own machine.

**[Watch SIGNAL in your browser](https://ruhrbin.site/WebVid/)**

![SIGNAL, a film synthesized in the browser: a widescreen frame of a sunset over hills with a play timeline and an Export .webm button](.github/preview.webp)

## What's inside

| Page | What it does |
|---|---|
| [SIGNAL](https://ruhrbin.site/WebVid/) (`index.html`) | A 24-second widescreen (2.39 : 1) film synthesized in real time. Every frame is a pure function of time, so you can drag the timeline and the film follows, grain included. **Export .webm** replays the reel and records the canvas plus the synthesized score into a real `.webm` file. |
| [Heartstring Studio](https://ruhrbin.site/WebVid/0.html) (`0.html`) | Turns a short story into a video file with music. Pick one of four stories, add a title and a dedication, choose the length (up to 30 minutes), resolution (720p or 1080p) and frame rate (24, 30 or 60 fps), and use generated piano music, your own song or no music. Then preview it, or record and download it. |
| [Nostalgic Memory, VHS 1997](https://ruhrbin.site/WebVid/nostalgia.html) (`nostalgia.html`) | A generative VHS-tape memory: click to "insert the cassette" for grainy, colour-shifted visuals and sound, made with Canvas 2D and Web Audio. |

## Controls (SIGNAL)

- <kbd>Space</kbd>: play or pause
- <kbd>←</kbd> <kbd>→</kbd>: seek
- Drag the timeline to scrub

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

Made by **Rakib Ul Hasan Rabin** ([ruhrbin.site](https://ruhrbin.site), [@RuHRabin](https://x.com/RuHRabin)). Want generative visuals or an interactive page like this? See the [services](https://ruhrbin.site/#services).

## License

[MIT](LICENSE).
