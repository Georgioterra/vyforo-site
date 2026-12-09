# VYFORO website

Static site for VYFORO, an outdoor gear brand born in the Romanian mountains. Plain HTML, CSS and JavaScript: no build step.

## Languages

English pages are at the root, Romanian pages in `ro/` with the same file names. The EN/RO button in the header switches between them.

## Pages

- `index.html`: home, with the mountain gate that opens into the shop
- `shop.html`: the mannequin viewer
- `backpack.html`: the first product, the 20-liter backpack
- `story.html`, `journal.html`, `contact.html`, `404.html`

## Turn on email sign-up

1. Create a free form at [formspree.io](https://formspree.io).
2. Copy its address (it looks like `https://formspree.io/f/abcdwxyz`).
3. Paste it into `FORM_ENDPOINT` at the top of `assets/js/site.js`.

Until then the forms send nothing and say that sign-up opens soon.

## Publish with GitHub Pages

Settings → Pages → Build and deployment → Source: **Deploy from a branch**, Branch: **main**, folder **/ (root)**. The site appears at `https://<username>.github.io/vyforo-site/`. A custom domain can be added on the same screen.
