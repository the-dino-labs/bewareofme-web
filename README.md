# bewareofme.app

Website for the Beware of Me app (The Dino Labs LLC). Plain HTML and CSS plus one tiny script (assets/site.js, the energy level picker on the home page) and the inline one on `/get/`. No cookies, no tracking, no third-party requests.

- Pages: home, `/privacy/`, `/support/`, `/legal-notice/`, `/get/` (download page, the link for Instagram) in English (root), `/pt-br/`, `/pt-pt/` and `/de/`.
- `/get/` has a small inline script: visitors from outside the site go straight to Google Play on Android, or to the page in their language. Its QR code is `assets/img/qr-get.svg`.
- Fonts (Young Serif, Nunito) are self-hosted in `assets/fonts/`.
- To change text: edit `_build/content.py`, then run `python3 _build/build.py .` from this folder. It rewrites every `index.html`, `404.html`, `sitemap.xml`, `robots.txt` and `CNAME`.
- `CNAME` and `.nojekyll` are for GitHub Pages; harmless on any other host.
