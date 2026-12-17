# heutereport.at

Statisches Nachrichtenportal für Wien. Medieninhaber: Digital Denker e.U. Deployment: Vercel (Projekt `heutereport`), jeder Push auf `main` geht live.

## Aufbau
- `gen/build.py` erzeugt die ganze Seite nach `public/`: `python3 -I gen/build.py public/`
- `gen/content.py`: Ressorts, SEO-Unterseiten, 10 Ratgeber-Blogs
- `gen/news.json`: alle Nachrichten (neueste werden automatisch oben angezeigt)
- `gen/style.css`: Design (wird beim Build nach `public/assets/` kopiert)
- `gen/gen.py`: Fotos über die OpenAI-Bild-API. Braucht `OPENAI_API_KEY` als Umgebungsvariable. Den Key nie in Dateien, Commits oder Logs schreiben.
- `public/img/`: Fotos. Fehlt ein News-Foto, nimmt der Build automatisch das Ressort-Foto `r-<ressort>.jpg`.

## Tägliche News (3–4 Meldungen)
1. Aktuelle Wien-Nachrichten des Tages recherchieren (z. B. presse.wien.gv.at, ots.at Rathauskorrespondenz, meinbezirk.at, vienna.at, wienerbezirksblatt.at). Nur Fakten aus den Quellen, nichts erfinden, keine Zitate erfinden.
2. Pro Meldung ein Eintrag in `gen/news.json` (gleiches Format wie bestehende): slug, ressort (wien, politik, chronik, wirtschaft, bauen-wohnen, kultur-freizeit, gastro, sport), date (YYYY-MM-DD), time (HH:MM, Wiener Zeit), desk (redaktion-wien, politik-wirtschaft, bauen-wohnen, kultur-leben), title, lead, body ([Zwischentitel, Absatz], erster Zwischentitel leer), sources ([Name, URL]), prompt (englische Bildbeschreibung, keine erkennbaren Gesichter, keine Logos). Höchstens eine Meldung pro Tag mit "top": true, bei älteren "top" entfernen.
3. Eigene Worte, 200–350 Wörter, sachlich, österreichisches Deutsch. Keine erfundenen Personen als Autoren: Byline ist immer ein Ressort, Artikel sind als KI-unterstützt gekennzeichnet.
4. Fotos: wenn `OPENAI_API_KEY` gesetzt ist, `MODEL=gpt-image-2.6-sunburst python3 -I gen/gen.py public/img jobs.json` mit `[[slug, prompt], ...]` aufrufen, danach auf 1200 px Breite verkleinern (Pillow, JPEG Qualität 80). Ohne Key: Ressort-Foto wird automatisch genutzt.
5. `python3 -I gen/build.py public/`, interne Links prüfen, committen und auf `main` pushen.

## Lead-Formulare
- Jeder Beitrag über Firmen/Leistungen (Ressorts bauen-wohnen und wirtschaft automatisch, sonst `"lead_topic": "<Thema>"` im Eintrag setzen) bekommt ein Anfrageformular mit DSGVO-Zustimmung.
- Formulare senden an `/api/lead` (Vercel-Funktion `api/lead.js`), die per FormSubmit an die Adresse in der Vercel-Umgebungsvariable `LEAD_EMAIL` mailt. Die Adresse nie ins HTML schreiben.
- Bei neuen Firmen-News (z. B. PV, Sanierung, Handwerk, Partyraum, Gastro-Betrieb) `lead_topic` setzen.
