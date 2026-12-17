# Behance Case Study: an agent skill

An agent skill for Claude Code, Codex and other agents that read `SKILL.md`. It turns a design project into a Behance case study: the story, 4:3 frames laid out in code, GIF animations, a photo cover and the field texts, then uploads it all through the Behance editor in your own browser.

Made by **Alexey Borodin**, a logo and brand identity designer from Rostov-on-Don. About the skill in Russian, with examples: **[logo-rostov.ru/skill-behance](https://logo-rostov.ru/skill-behance)**. Portfolio: [behance.net/borodin](https://www.behance.net/borodin).

[Русская версия](README.ru.md)

![Frames of the AKSI MEADERY case built with this skill](docs/example-aksi-frames.jpg)

## What it does

- **Asks first**: what to show, languages, the author's role, how the project started. It does not invent facts, numbers or clients.
- **Writes the story**: where it started, the search, before → after, the system of rules, carriers, the final frame with contacts.
- **Lays out frames in HTML/CSS** in the project's own style. Each frame is 4:3 and sized in container units, so it scales like a picture. Two languages on one page.
- **Slices** the page into 1920 px JPEG frames for each language and checks it at 1400 and 390 px.
- **Renders GIFs** from an animated frame. Behance plays GIFs inline and in a loop; video gets a 16:9 player and no autoplay.
- **Makes the cover**: one juicy photo or render with the mark on a real object, 2134×1669, previewed in your portfolio grid.
- **Writes the fields**: title (up to 55 characters, or Behance will not save), description, tags, categories.
- **Uploads** through the Behance editor in your signed-in browser (Claude in Chrome or other browser tools). It checks that every file finished uploading and that the frames are in order. It never publishes without your "go".

## Examples

- AKSI MEADERY, mead labels: [behance.net/gallery/158172037](https://www.behance.net/gallery/158172037/AKSI-MEADERY-mead-label-design). An old project rebuilt with this skill.
- RTA, agro company brand book: [behance.net/gallery/259994709](https://www.behance.net/gallery/259994709/RTA)

| Cover | GIF frame |
|---|---|
| ![AKSI cover](docs/example-aksi-cover.jpg) | ![Flavours GIF](docs/example-aksi-flavours.gif) |

## Install

Claude Code, for all projects:

```bash
git clone https://github.com/TuneyLunes/behance-case-study ~/.claude/skills/behance-case-study
```

Or with the skills CLI:

```bash
npx skills add TuneyLunes/behance-case-study
```

Codex: clone into `~/.codex/skills/behance-case-study`.

Then ask the agent: "Make a Behance case from this project", "Rebuild my old Behance project", or "Make a Behance cover".

## Requirements

- Python 3.10+ with `pip install playwright pillow` and `playwright install chromium`
- ffmpeg, for GIFs
- For upload: an agent that can drive your browser (for example Claude in Chrome). Without it, the skill prepares the files and a click-by-click list.

## Files

```
SKILL.md                     the steps the agent follows
references/covers.md         what makes a strong cover
references/behance-upload.md the editor's traps and the upload order
templates/case-starter.html  frames, language switch, typographer, animation hook
templates/cover-starter.html covers at 2134×1669
templates/TEXTS.md           title, description, tags
scripts/slice.py             slice frames, or check the page
scripts/resize_for_upload.py 1920 px JPEG for upload
scripts/gif.py               GIF from an animated frame
scripts/covers_shot.py       shoot covers, preview them in your grid
```

## Limits

- Behance has no public API. The upload works through the editor page and may break when Behance changes it. If it does, the skill still prepares every file and you upload by hand.
- Use your own work only. The skill does not use stock mockups or other designers' images.

## License

MIT. If you build on it, a link back to [logo-rostov.ru/skill-behance](https://logo-rostov.ru/skill-behance) is welcome.
