# Britnie Chin — UX Research Portfolio

The source for **chinbritnie.com**. It's plain HTML, CSS and a little JavaScript. There is no build step, no framework and nothing to install. GitHub Pages publishes whatever is in the `main` branch, usually within 1–2 minutes of a change.

You can make every common change below **in your browser on github.com**, with no tools and no AI.

---

## How to edit anything (in the browser)

1. Go to **github.com/britniechin8/portfolio** and click the file you want to change, for example `about.html`.
2. Click the **pencil icon** (top right of the file) to edit.
3. Make your change. Use **Ctrl/Cmd + F** to find the text you want.
4. Click **Commit changes**, then **Commit changes** again.
5. Wait 1–2 minutes, then open chinbritnie.com and hard-refresh (**Cmd + Shift + R** on a Mac, **Ctrl + Shift + R** on Windows).

**To upload a photo or PDF:** open the folder (for example `assets/img/photos`), then click **Add file → Upload files**.

**To undo a mistake:** open the file, click **History**, open the earlier version, and copy its text back in. Nothing is ever lost, because every change is saved in the history.

> Tip: text sits between tags, like `<p>Your words here</p>`. Change only the words, and leave the `<…>` parts alone.

---

## Where everything lives

```
index.html                     Homepage: headline, photos, 5 featured projects, More work list, contact
about.html                     About: bio, experience timeline, photo archive, contact
work/                          One page per case study
  driver-onboarding.html
  exclusive-offers.html
  ai-dispatch.html
  p2p-fundraising.html
  maintenance.html
  support-center.html          (in the More work list)
  why-give.html                (in the More work list)
  quotas-cli.html              (in the More work list)
assets/css/style.css           All styling. Colors are in the block at the VERY END of the file.
assets/js/main.js              Small interactions: fade-ins, photo viewer, copy-to-clipboard
assets/img/me/                 Photos of you (homepage, About, contact)
assets/img/photos/             The photo archive on the About page
assets/img/work/               Screenshots used inside case studies
assets/img/topo.svg, flower.svg  The topo map and pressed flower on your About photo
assets/img/cursor-star*.svg    The star mouse cursor
assets/fonts/                  DM Sans (and older fonts), self-hosted
assets/Britnie_Chin_UX_Researcher_Resume.pdf   The resume every "Resume" link opens
CNAME                          Tells GitHub to serve the site at chinbritnie.com. DO NOT DELETE.
.nojekyll                      Tells GitHub not to process the files. Leave it.
tools/                         Optional scripts (see the bottom). You never need them.
```

---

## Common changes

### Change text (bio, headline, a case study)
Open the page's file, find the sentence, edit it and commit.
- Homepage headline and intro: `index.html`, near the top (`<h1 class="underlined">`).
- About bio: `about.html`, the `<div class="bio">` section.
- A case study: `work/<name>.html`. Each section is labelled, for example "The question", "How I approached it" and "Key findings".

### Replace the resume
Export your resume as a PDF and rename it exactly **`Britnie_Chin_UX_Researcher_Resume.pdf`**. Upload it to `assets/`. GitHub will ask to replace the old one, so say yes. Every Resume link updates automatically.
*Keep phone numbers and confidential numbers off this public copy.*

### Add, remove or reorder archive photos (About page)
1. Resize the photo so its long edge is about **1400px**, and export it as a JPG under about 500 KB. Portrait (2:3) photos fit best.
2. Upload it to `assets/img/photos/`, for example as `photo-15.jpg`.
3. In `about.html`, find `<div class="photo-wall">`. Each photo is one line starting with `<button`. Copy a line and change the three spots:
   - `photo-XX.jpg` (it appears twice)
   - `alt="…"`, a short description for screen readers
   - the place name (it appears twice: `data-caption="…"` and inside `<span class="pc">…</span>`)
4. **Remove** a photo by deleting its whole `<button … </button>` line. **Reorder** by moving lines.

### Change which projects are featured
In `index.html`, each featured project is a block starting with `<a class="card row` and ending with `</a>`. The **More work** list is near the end, under `<div class="more-work`.
- To move a project into More work, delete its card block and add a `<li>` line to the More work list (copy an existing one).
- Left and right image placement alternates automatically, using `class="card row"` and `class="card row alt"`. Keep them alternating top to bottom.

### Add a new case study
1. In `work/`, open a case study similar to the new one, copy all its text, and create a new file (**Add file → Create new file**), for example `work/new-project.html`.
2. Change the title, text and facts. Remove any sections you don't need, each from `<section` to its closing `</section>`.
3. Add a card for it in `index.html` (copy an existing `<a class="card row` block) and point `href="work/new-project.html"` at it.
4. **The cover** (the colored box with a question and a line drawing) is written right in the HTML: `<span class="lab">` is the small label, `<span class="qq">` is the question (wrap one word in `<em>` to color it), and `--tint: var(--d-rust)` picks the color (`--d-forest`, `--d-rust`, `--d-ochre`, `--d-lake` or `--d-earth`). Reusing another project's drawing is fine.

### Change colors
Go to the **very end** of `assets/css/style.css`. The block titled **SITE COLORS** lists every color with a comment. Change a hex code (like `#7a2433`) and it changes across the whole site.

### Change or remove the star cursor
Delete the block starting `/* Custom cursor` in `style.css` to go back to the normal mouse, or edit the two `cursor-star*.svg` files.

---

## The domain (chinbritnie.com)

- **Where the domain is:** Squarespace (Domains → chinbritnie.com). It **auto-renews** each year, so just keep the payment card on your Squarespace account up to date. You don't need a Squarespace *website* plan, only the domain.
- **DNS records** (Squarespace → DNS Settings → Custom records). These must stay as they are:
  | Host | Type | Data |
  |---|---|---|
  | @ | A | 185.199.108.153 |
  | @ | A | 185.199.109.153 |
  | @ | A | 185.199.110.153 |
  | @ | A | 185.199.111.153 |
  | www | CNAME | britniechin8.github.io |
- **GitHub side:** Settings → Pages. "Custom domain" should say `chinbritnie.com`, with **Enforce HTTPS** ticked.
- If the site ever shows "Not secure" or a 404, check those two places first.

---

## Content rules (confidentiality)

- **Amazon:** keep everything high level. No business numbers or percentages, no internal tool or team names (for example Relay, ACM, PDD, Compass), no screenshots of real UI, and no participant quotes. Participant counts and dates are fine.
- **Google:** keep it high level, like Amazon. No customer names, no internal research artifacts (workflow maps, mocks, ratings), no findings or recommendations. Each Google and Amazon page ends with an invitation to email for a full walkthrough.
- **Compassion:** the screens include photos of children. Keep using only the ones already approved.

---

## If you get help from someone (or any AI) later

Tell them: *"It's a static HTML/CSS site on GitHub Pages with no build step. Edit the HTML files directly, and put CSS changes at the end of `assets/css/style.css`, because later rules win."*

`style.css` was built up in layers, so older rules near the top are often overridden lower down. That's why **new styles should always go at the end of the file**.

---

## Optional tools (you never have to use these)

These need Python on a computer. Skip them unless you're comfortable with that.

- `tools/case-studies/gen_cases.py`, with `covers.json`. This is how the case study pages were originally generated: all the content lives in one Python file. **Running it overwrites every page in `work/`**, so any edits made directly to those HTML files would be lost. If you edit the HTML directly (recommended), ignore this script.
  Run from the repo folder: `python3 tools/case-studies/gen_cases.py`
- `tools/resume/build_resume.py` rebuilds the website copy of the resume PDF from text inside the script. Run `pip install reportlab`, then `python3 tools/resume/build_resume.py`. Exporting a PDF from your own resume document and uploading it works just as well.
