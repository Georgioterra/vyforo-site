# VYFORO website

Static site for VYFORO, an outdoor gear brand born in the Romanian mountains. Plain HTML, CSS and JavaScript: no build step.

## Languages

English pages are at the root, Romanian pages in `ro/` with the same file names. The EN/RO button in the header switches between them.

## Pages

- `index.html`: home, with the flight over the ridge to the lake that leads into the shop
- `shop.html`: both mannequins on a black stage on the lake; choosing one opens the pieces and the product panel
- `backpack.html`: the 20-liter backpack; it turns while you scroll (pictures: `build/pack_media.py`)
- `journal.html`: photos that come closer while you scroll, then the full grid
- `story.html`, `contact.html`, `404.html`

## Edit text and images

- **Text, in both languages:** everything is in `build/site_gen.py`, in the `T` dictionary (English block first, then Romanian). Change it there, then run `python build/site_gen.py` from this folder. It rewrites every `.html` page. Do not edit the `.html` files by hand: the next build overwrites them.
- **Shop panel texts:** `assets/js/shop.js` (`PRODUCTS_EN` and `PRODUCTS_RO`).
- **Images:** `assets/img/`. To swap a photo, replace the file with one of the same name, or point to a new file name in `build/site_gen.py`.
- **Scroll effects:** `assets/js/motion.js`, with GSAP and ScrollTrigger in `assets/js/vendor/` (free, [standard licence](https://gsap.com/standard-license)).
- **Colors and layout:** `assets/css/site.css`. The brand colors are at the top.

- **Clips and mannequins:** `build/higgsfield_jobs.json` says which Higgsfield result is used where (`pick`). `python build/media_ingest.py` downloads the originals and writes every size: 1080p for computers, a portrait `-m` version for phones, the still pictures and the shop's cut-out pieces. Clips load only when they are close to the screen.

## Preview on your computer

Run `python -m http.server 8000` in this folder and open http://localhost:8000. Or install the Live Server extension in VS Code and click **Go Live**.

## Turn on email sign-up

1. Create a free form at [formspree.io](https://formspree.io).
2. Copy its address (it looks like `https://formspree.io/f/abcdwxyz`).
3. Paste it into `FORM_ENDPOINT` at the top of `assets/js/site.js`.

Until then the forms send nothing and say that sign-up opens soon.

## Publish with GitHub Pages

Settings → Pages → Build and deployment → Source: **Deploy from a branch**, Branch: **main**, folder **/ (root)**. The site appears at `https://<username>.github.io/vyforo-site/`. A custom domain can be added on the same screen.
