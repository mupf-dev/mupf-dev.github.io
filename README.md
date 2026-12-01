# mupf-dev.github.io

Persönliches Entwicklungsportfolio mit allen öffentlichen Projekten von [mupf-dev](https://github.com/mupf-dev) – live unter
**https://mupf-dev.github.io/**.

Die Projektliste wird nicht von Hand gepflegt: Der Workflow `.github/workflows/pages.yml` liest bei jedem Push und
einmal täglich alle öffentlichen, eigenen Repositories (ohne Forks) über die GitHub-API aus, erzeugt daraus
`repos.json`, baut die Seite mit dem gemeinsamen Design-Kern site-kit (`build.py`, `kit/`, Theme „portfolio“) und
veröffentlicht sie. Hat ein Repository GitHub Pages aktiviert, verlinkt die Karte direkt
auf dessen Projektseite; Titel und Screenshots werden automatisch von dieser Projektseite übernommen
(`og:image` und die Bilder auf der Seite, `scripts/enrich.py`). Ist die Projektseite eines reinen Website-Repos
(z. B. `aigw-site`) als Homepage eines Code-Repos eingetragen (`ai-gw`), erscheint nur die Karte des Code-Repos.

Lokal testen:

```bash
./scripts/build-data.sh repos.json   # benötigt gh + jq
./check-leaks.sh                     # baut nach docs/ und prüft
python3 -m http.server -d docs 8000  # dann http://localhost:8000
```
