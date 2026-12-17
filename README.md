# Behance Case Study: an agent skill

**Turn a design project into a finished Behance case.** The agent asks about the project, writes the story, lays out 4:3 frames in code, renders GIFs, makes a photo cover, writes the title and tags, and uploads it all through the Behance editor in your own browser.

Works with Claude Code, Codex and other agents that read `SKILL.md`. Free, MIT.

![The AKSI MEADERY case built with this skill, frame by frame](docs/demo.gif)

Made by **Alexey Borodin**, logo and brand identity designer. Examples and details in Russian: **[logo-rostov.ru/skill-behance](https://logo-rostov.ru/skill-behance)** · Portfolio: [behance.net/borodin](https://www.behance.net/borodin) · [Русская версия](README.ru.md)

## Quick start

**1. Install**, in Claude Code:

```
/plugin marketplace add TuneyLunes/behance-case-study
/plugin install behance-case-study@logo-rostov
```

Other ways are under [Install](#install).

**2. Open your project folder** with the agent: final files, early versions, photos of the printed result.

**3. Say:**

> Make a Behance case from this project

The agent asks a few questions first (what to show, your role, how the project started), then builds the case page and shows it to you. Nothing goes to Behance until you say so.

## Cases built with it

Four projects of different kinds, each one a full case on Behance. Click a picture to open it.

| | |
|---|---|
| [![AKSI MEADERY](docs/example-aksi-cover.jpg)](https://www.behance.net/gallery/158172037/AKSI-MEADERY-mead-label-design) | [![RTA](docs/example-rta.jpg)](https://www.behance.net/gallery/259994709/RTA) |
| **[AKSI MEADERY](https://www.behance.net/gallery/158172037/AKSI-MEADERY-mead-label-design)**: mead labels. An old project with stock mockups, rebuilt in place with GIFs and a photo cover | **[RTA](https://www.behance.net/gallery/259994709/RTA)**: logo and brand book for an agricultural company |
| [![MAXWELL Sim Racing](docs/example-maxwell.jpg)](https://www.behance.net/gallery/258102965/MAXWELL-Sim-Racing-Brand-Identity) | [![190 000](docs/example-190000.jpg)](https://www.behance.net/gallery/257563709/190-000-a-mobile-RPG-built-with-a-studio-of-AI-agents) |
| **[MAXWELL Sim Racing](https://www.behance.net/gallery/258102965/MAXWELL-Sim-Racing-Brand-Identity)**: brand identity for a sim racing club, from the logo to rigs, merch and websites | **[190 000](https://www.behance.net/gallery/257563709/190-000-a-mobile-RPG-built-with-a-studio-of-AI-agents)**: a mobile RPG; the case shows the game UI, the art and how it was made |

![Frames of the AKSI MEADERY case](docs/example-aksi-frames.jpg)

GIFs play inline and loop on Behance:

![Flavours GIF from the AKSI MEADERY case](docs/example-aksi-flavours.gif)

## What the agent does

1. **Asks first**: what to show, languages, your role, how the project started. It does not invent facts, numbers or clients.
2. **Writes the story**: where it started, the search, before and after, the rules of the system, carriers, a final frame with contacts.
3. **Lays out frames in HTML/CSS** in the project's own style. Every frame is 4:3 and sized in container units, so it scales like a picture. Two languages on one page.
4. **Slices** the page into 1920 px frames for each language and checks it at 1400 and 390 px.
5. **Renders GIFs** from animated frames. Behance plays GIFs inline and in a loop; video gets a 16:9 player and no autoplay.
6. **Makes the cover**: one juicy photo or render with the mark on a real object, no captions. See [references/covers.md](references/covers.md).
7. **Writes the fields**: title (up to 55 characters, or Behance will not save), description, tags, categories.
8. **Uploads** through the Behance editor in your signed-in browser, checks that every file finished uploading and that the frames are in order. It saves a draft and publishes only on your word.

## Install

**Claude Code, as a plugin** (updates with `/plugin`):

```
/plugin marketplace add TuneyLunes/behance-case-study
/plugin install behance-case-study@logo-rostov
```

**Claude Code, as a personal skill:**

```bash
git clone https://github.com/TuneyLunes/behance-case-study ~/.claude/skills/behance-case-study
```

**Skills CLI:**

```bash
npx skills add TuneyLunes/behance-case-study
```

**Codex:**

```bash
git clone https://github.com/TuneyLunes/behance-case-study ~/.codex/skills/behance-case-study
```

**By hand:** download the [zip](https://github.com/TuneyLunes/behance-case-study/archive/refs/heads/main.zip) and put the folder into your agent's skills folder.

### Requirements

- Python 3.10+ with `pip install playwright pillow` and `playwright install chromium`. The agent can install these for you if you allow it.
- `python scripts/check_setup.py` shows what is installed and what is missing.
- ffmpeg, for GIFs.
- For the upload: an agent that can drive your browser, for example Claude in Chrome. Without it, the skill prepares every file and a click-by-click list.

## Files

```
SKILL.md                     the steps the agent follows
references/covers.md         what makes a strong cover
references/behance-upload.md the editor's traps and the upload order
templates/case-starter.html  frames, language switch, typographer, animation hook
templates/cover-starter.html covers at 2134×1669
templates/TEXTS.md           title, description, tags
examples/rta-TEXTS.md        the same, filled for a published case
scripts/slice.py             slice frames, or check the page
scripts/resize_for_upload.py 1920 px JPEG for upload
scripts/gif.py               GIF from an animated frame
scripts/covers_shot.py       shoot covers, preview them in your grid
scripts/check_setup.py       check Python, Playwright, Chromium and ffmpeg
```

## Limits

- Behance has no public API. The upload goes through the editor page and may break when Behance changes it. The files are ready either way, and you can upload them by hand.
- Use your own work only. The skill does not use stock mockups or other designers' images.

## Feedback

Found a bug or have an idea? [Open an issue](https://github.com/TuneyLunes/behance-case-study/issues/new/choose). If the skill helped you, a star helps other designers find it.

## License

MIT. If you build on it, a link back to [logo-rostov.ru/skill-behance](https://logo-rostov.ru/skill-behance) is welcome.
