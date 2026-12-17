"""Prüft gen/news.json vor dem Veröffentlichen.

python3 -I gen/check_news.py                 prüft Meldungen von heute (Wiener Zeit)
python3 -I gen/check_news.py 2026-12-17      prüft Meldungen eines bestimmten Tages
Exit-Code 1 = nicht veröffentlichen.
"""
import collections, datetime, json, os, re, sys, urllib.error, urllib.request
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
RESSORTS = {"wien", "politik", "chronik", "wirtschaft", "bauen-wohnen", "kultur-freizeit", "gastro", "sport"}
DESKS = {"redaktion-wien", "politik-wirtschaft", "bauen-wohnen", "kultur-leben"}
FIELDS = ["slug", "ressort", "date", "time", "desk", "title", "lead", "body", "sources", "prompt"]


def source_error(url):
    if not url.startswith("https://"):
        return "keine https-Adresse"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        urllib.request.urlopen(req, timeout=20).close()
    except urllib.error.HTTPError as e:
        # 401/403/429: Seite existiert, sperrt nur automatische Abrufe
        return None if e.code in (401, 403, 429) else f"HTTP {e.code}"
    except Exception as e:
        return str(e)


def main():
    now = datetime.datetime.now(ZoneInfo("Europe/Vienna"))
    day = sys.argv[1] if len(sys.argv) > 1 else now.date().isoformat()
    with open(os.path.join(HERE, "news.json"), encoding="utf-8") as f:
        news = json.load(f)
    errors = []
    for slug, c in collections.Counter(n.get("slug") for n in news).items():
        if c > 1:
            errors.append(f"{slug}: slug kommt {c}x vor")
    if sum(bool(n.get("top")) for n in news) > 1:
        errors.append('mehr als eine Meldung hat "top": true')

    todays = [n for n in news if n.get("date") == day]
    if not todays:
        errors.append(f"keine Meldung mit Datum {day}")
    for n in todays:
        name = n.get("slug", "(ohne slug)")
        missing = [k for k in FIELDS if not n.get(k)]
        if missing:
            errors.append(f"{name}: Felder fehlen: {', '.join(missing)}")
            continue
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
            errors.append(f"{name}: slug nur a-z, 0-9 und Bindestrich")
        if n["ressort"] not in RESSORTS:
            errors.append(f"{name}: unbekanntes Ressort {n['ressort']}")
        if n["desk"] not in DESKS:
            errors.append(f"{name}: unbekannter desk {n['desk']} (keine erfundenen Autoren)")
        try:
            when = datetime.datetime.strptime(f"{n['date']} {n['time']}", "%Y-%m-%d %H:%M").replace(tzinfo=now.tzinfo)
            if when > now:
                errors.append(f"{name}: Zeitpunkt liegt in der Zukunft")
        except ValueError:
            errors.append(f"{name}: Datum/Uhrzeit ungültig")
        words = len(" ".join([n["lead"]] + [p for _, p in n["body"]]).split())
        if not 150 <= words <= 400:
            errors.append(f"{name}: {words} Wörter (Ziel 200–350)")
        for label, url in n["sources"]:
            err = source_error(url)
            if err:
                errors.append(f"{name}: Quelle {label} nicht erreichbar ({err})")
        print(f"geprüft: {name} ({words} Wörter, {len(n['sources'])} Quellen)")
    for e in errors:
        print("FEHLER", e)
    print("OK" if not errors else f"{len(errors)} Fehler, nicht veröffentlichen")
    sys.exit(bool(errors))


main()
