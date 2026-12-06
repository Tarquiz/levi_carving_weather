#!/usr/bin/env python3
"""Hakee Levin rinteiden ja hissien tilan sivulta levi.fi/laskettelu-ja-hiihto/rinteet-ja-hissit
ja tallentaa sen tiedostoon rinteet.json.

Sivu lataa tiedot selaimessa JavaScriptillä, joten se avataan headless-Chromiumilla (Playwright)
ja luetaan samat rivit, jotka kävijäkin näkee: nimi, pituus, aukioloaika, tila ja Levin huomautus.
Ajetaan GitHub Actionsissa (.github/workflows/ratavaraukset.yml).
"""
import datetime as dt
import json
import sys
from zoneinfo import ZoneInfo

from playwright.sync_api import sync_playwright

URL = "https://www.levi.fi/laskettelu-ja-hiihto/rinteet-ja-hissit/"
UA = "levi-carving-weather/1.0 (+https://tarquiz.github.io/levi_carving_weather/)"
ROW = '[class*="SkiResortAmenitiesstyled__Row-"]'
EXTRACT = """() => [...document.querySelectorAll('%s')].map(r => {
  const lines = r.innerText.split('\\n').map(s => s.trim()).filter(Boolean);
  const hours = r.querySelector('[class*="StatusCell"] > span')?.textContent.trim() || '';
  const info = [...r.querySelectorAll('[class*="__Info-"] > span')].map(s => s.textContent.trim());
  const hi = lines.indexOf(hours);
  return {group: r.closest('[class*="ListContent"]')?.querySelector('h4')?.textContent.trim() || '',
    id: r.querySelector('[class*="LiftIdentifier"]')?.textContent.trim() || '',
    name: info[0] || (hi > 0 ? lines[hi - 1] : lines[0]) || '', length: info[1] || '',
    hours, icons: [...r.querySelectorAll('figure')].map(f => f.getAttribute('type')),
    note: hi >= 0 ? lines.slice(hi + 1).join(' ') : ''};
})""" % ROW


def status(icons):
    if "slope-open" in icons:
        return "open"
    if "slope-closed" in icons:
        return "closed"
    return next((i for i in icons if i.startswith("slope-") and i != "slope-has-lighting"), "unknown")


def convert(rows):
    lifts, slopes = [], []
    for r in rows:
        base = {"name": r["name"], "hours": r["hours"], "status": status(r["icons"])}
        if r["note"]:
            base["note"] = r["note"]
        if r["group"] == "Hissit":
            lifts.append({"id": r["id"], **base})
        elif r["group"] == "Rinteet":
            slopes.append({**base, "length": r["length"], "lit": "slope-has-lighting" in r["icons"],
                           "snowmaking": "snowmaking" in r["icons"]})
    return lifts, slopes


def main(path):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(user_agent=UA, locale="fi-FI")
        page.goto(URL, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_selector(ROW, timeout=60000)
        page.wait_for_timeout(3000)   # annetaan kaikkien listojen latautua
        rows = page.evaluate(EXTRACT)
        browser.close()
    lifts, slopes = convert(rows)
    if len(slopes) < 10 or len(lifts) < 5:
        sys.exit(f"Liian vähän rivejä ({len(slopes)} rinnettä, {len(lifts)} hissiä): sivun rakenne on ehkä muuttunut")
    result = {"updated": dt.datetime.now(ZoneInfo("Europe/Helsinki")).isoformat(timespec="minutes"),
              "source": URL, "lifts": lifts, "slopes": slopes}
    try:   # ei kirjoiteta (eikä synny committia), jos vain päivitysaika muuttuisi
        with open(path, encoding="utf-8") as f:
            old = json.load(f)
            if old.get("lifts") == lifts and old.get("slopes") == slopes:
                print("Ei muutoksia")
                return
    except (OSError, ValueError):
        pass
    with open(path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, separators=(",", ":"))
    print(f"Rinteitä auki {sum(s['status'] == 'open' for s in slopes)}/{len(slopes)}, "
          f"hissejä {sum(l['status'] == 'open' for l in lifts)}/{len(lifts)}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "rinteet.json")
