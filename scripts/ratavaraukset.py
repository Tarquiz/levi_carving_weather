#!/usr/bin/env python3
"""Hakee Levin treeniratojen varaukset FISSI Lanes -kalenterin julkisesta (vain luku) näkymästä
ja tallentaa niistä yhteenvedon tiedostoon ratavaraukset.json.

Tallennetaan vain määrät (montako rataa on varattu / vapaana / suljettu kullakin aikavälillä),
ei seurojen nimiä. Ajetaan GitHub Actionsissa tunnin välein (.github/workflows/ratavaraukset.yml).
Pelkkä Pythonin vakiokirjasto, ei asennettavia paketteja.
"""
import datetime as dt
import html
import json
import re
import sys
import urllib.request
from zoneinfo import ZoneInfo

BASE = "https://levi.lanes.fissi.fi/"
UA = "levi-carving-weather/1.0 (+https://tarquiz.github.io/levi_carving_weather/)"
TZ = ZoneInfo("Europe/Helsinki")


def get(params):
    req = urllib.request.Request(BASE + "?" + params, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def slopes(page):
    """Rinnevalitsimen vaihtoehdot: (id, nimi, onko treenikäytössä)."""
    sel = re.search(r'<select name="slope_id".*?</select>', page, re.S)
    out = []
    for m in re.finditer(r'<option value="(\d+)"([^>]*)>\s*(.*?)\s*</option>', sel.group(0) if sel else "", re.S):
        name = html.unescape(m.group(3)).strip()
        closed = "disabled" in m.group(2) or "SULJETTU" in name.upper()
        out.append((int(m.group(1)), re.sub(r"\s*\(SULJETTU\)", "", name, flags=re.I), not closed))
    return out


def parse(page, today):
    """Palauttaa {päivä: [{from, to, reserved, free, freeski, closed, athletes}]} yhden rinteen sivulta.
    free = treeniradaksi varattavissa, freeski = rata vapaalaskijoiden käytössä, closed = suljettu."""
    lanes = len(re.findall(r'class="cal-head lane"', page))
    days, cur = {}, None
    # Käydään läpi päivämäärä-, aika- ja ratasolut siinä järjestyksessä kuin ne ovat sivulla
    tok = re.compile(r'class="cal-date[^"]*".*?<span class="dm">(\d{2})\.(\d{2})</span>'
                     r'|class="cal-time[^"]*">(\d{2}:\d{2})–(\d{2}:\d{2})<'
                     r'|class="cal-cell ([a-z-]+)"(?: title="([^"]*)")?', re.S)
    slot = None
    for m in tok.finditer(page):
        if m.group(1):
            d, mo = int(m.group(1)), int(m.group(2))
            year = today.year + (1 if mo < today.month - 6 else 0) - (1 if mo > today.month + 6 else 0)
            cur = dt.date(year, mo, d).isoformat()
            days.setdefault(cur, [])
        elif m.group(3) and cur:
            slot = {"from": m.group(3), "to": m.group(4), "reserved": 0, "free": 0, "freeski": 0, "closed": 0, "athletes": 0}
            days[cur].append(slot)
        elif m.group(5) and slot is not None:
            kind = m.group(5)
            if kind == "closed":
                slot["closed"] += 1
            elif kind == "empty":
                slot["free"] += 1
            elif kind == "freeski":
                slot["freeski"] += 1
            elif kind.startswith("r-"):
                slot["reserved"] += 1
                n = re.search(r"—\s*(\d+)\s*·", html.unescape(m.group(6) or ""))
                slot["athletes"] += int(n.group(1)) if n else 0
    return lanes, days


def main(path):
    today = dt.datetime.now(TZ).date()
    first = get(f"resort_id=1&lang=fi&start={today}")
    result = {"updated": dt.datetime.now(TZ).isoformat(timespec="minutes"), "source": BASE, "slopes": []}
    for sid, name, active in slopes(first):
        entry = {"id": sid, "name": name, "active": active, "lanes": 0, "days": {}}
        if active:
            entry["lanes"], entry["days"] = parse(get(f"resort_id=1&slope_id={sid}&lang=fi&start={today}"), today)
        result["slopes"].append(entry)
    if not result["slopes"]:
        sys.exit("Rinteitä ei löytynyt: sivun rakenne on ehkä muuttunut")
    try:   # ei kirjoiteta tiedostoa (eikä synny committia), jos vain päivitysaika muuttuisi
        with open(path, encoding="utf-8") as f:
            if json.load(f).get("slopes") == result["slopes"]:
                print("Ei muutoksia")
                return
    except (OSError, ValueError):
        pass
    with open(path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, separators=(",", ":"))
    print(json.dumps({s["name"]: sum(x["reserved"] for d in s["days"].values() for x in d) for s in result["slopes"]}))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "ratavaraukset.json")
