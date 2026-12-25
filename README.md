# pilothouse-site

Website for [Pilothouse](https://github.com/aemresrbyk/pilothouse), live at **https://usepilothouse.com**.

Static HTML served by GitHub Pages from `main` (root). DNS is on Cloudflare (DNS only, not proxied) pointing at GitHub Pages; the `CNAME` file holds the domain.

The home page exists in English, Turkish, Spanish and Japanese. Edit `i18n/template.html` (and the translations in `i18n/*.json`), then run `python3 i18n/build.py`; do not edit the generated `index.html` files. `app/` is generated too, by `scripts/build-web-app.ts` in the app repository.
