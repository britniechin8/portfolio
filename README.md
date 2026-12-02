# Britnie Chin — Portfolio

Source for chinbritnie.com. Plain HTML, CSS and JavaScript with no build step, hosted on GitHub Pages.

## Structure

```
index.html                 Home: intro + project cards grouped by company
about.html                 About: bio, timeline, photo wall
work/*.html                Case studies (copy one to start a new one)
assets/css/style.css       All styles (colors and fonts are at the top)
assets/js/main.js          Interactions: rotating headline, scroll fade-ins, flip cards, reveals, lightbox
assets/img/me/             Photos of Britnie
assets/img/photos/         Photography for the About page
assets/fonts/              DM Sans + Gelasio (OFL licensed)
assets/Britnie_Chin_UX_Researcher_Resume.pdf
```

## Common updates

- **New case study:** copy any file in `work/`, edit the text, then turn its card in `index.html` into a link (`<a class="card" href="work/your-file.html">`) and swap "Case study coming soon" for the Read link.
- **Swap the resume:** replace `assets/Britnie_Chin_UX_Researcher_Resume.pdf` and keep the same file name.
- **Add photos:** resize to about 1400px on the long edge, drop them in `assets/img/photos/`, and add a `<button>` to the photo wall in `about.html`.
