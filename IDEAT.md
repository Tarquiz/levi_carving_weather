# Kehitysideat – Levin carving-sää

Uudet ideat lisätään **Uudet ideat** -osion loppuun. Kun idean työstäminen alkaa, se siirretään kohtaan **Työn alla**, ja valmiina kohtaan **Tehty** päivämäärän kanssa.

## Uudet ideat

### Tuulen vaikutus Carvabilityyn
Huipun tuuli otetaan mukaan Carvability-laskentaan.
- Kova tuuli huipulla tekee laskemisesta epämukavaa ja voi kuljettaa lunta rinteeseen kasoiksi tai puhaltaa rinteen jäiseksi.
- Huipun tuulennopeus (m/s) on jo valmiiksi haettu sivulle (sääkuvan rengas), joten tietoa ei tarvitse hakea erikseen.
- Mietittävää: mistä tuulennopeudesta rangaistus alkaa (esim. 10 m/s?), onko se kerroin vai osa perusosaa ja näytetäänkö tuuli mittarin tekijärivillä (💨).

### 3D-rinnekartta Levitunturista
Sivulle interaktiivinen 3D-malli Levitunturista, jota voi pyöritellä ja zoomata sormella tai hiirellä. Mallin päällä näkyvät rinteet ja niiden tila (auki/kiinni).
- Maasto oikeasta korkeusdatasta, jotta malli näyttää juuri Leviltä: Maanmittauslaitoksen avoin korkeusmalli (esim. 10 m tai 2 m ruudukko, CC BY 4.0) rajattuna Levitunturin alueeseen. Korkeusdata muunnetaan kerran valmiiksi kevyeksi tiedostoksi (esim. korkeuskuva PNG:nä), jottei sivu hidastu.
- Rinteiden ja hissien reitit OpenStreetMapista (rinteet on merkitty tunnisteella `piste:type=downhill`, hissit `aerialway`), jolloin niitä ei tarvitse piirtää käsin. Lisenssi ODbL, lähde mainitaan sivulla.
- Rinteet piirretään viivoina maaston pintaan: väri kertoo tilan (esim. vihreä = auki, punainen/harmaa = kiinni), vaikeustason voi näyttää viivan reunuksella tai merkillä. Rinnettä napauttamalla näkyy nimi, pituus, pudotus ja tila.
- Tilatieto tulee suoraan edellisen idean `rinteet.json`-tiedostosta, joten tämä kannattaa toteuttaa sen jälkeen. Rinteiden nimet pitää yhdistää OSM:n ja Levin tiedon välillä (pieni käsin tehty vastaavuustaulukko).
- Toteutus esimerkiksi three.js-kirjastolla (WebGL). Lisäksi voisi näyttää kameroiden paikat tai sääaseman/huipun tuulen nuolena mallissa.
- Mietittävää: puhelimen suorituskyky (maastoverkon tarkkuus, latautuvan datan koko), avautuuko malli omaan näkymäänsä vai upotetaanko sivulle, ja tarvitaanko pintaan väritys tai ilmakuva (esim. lumi valkoisena, metsänraja korkeuden mukaan) vai riittääkö pelkkä varjostettu maasto.

### Rinnekohtainen Carvability: Levi West näyttää liian hyvää
Havainto **4.12.2026 klo 17.04 (UTC+2)**: sivu näytti Carvabilityksi **52**, mutta Levi Westin rinteillä todellinen arvo oli lähempänä **30 tai alle**.
- Rinteen kunto havaintohetkellä: **erittäin jäinen** ja täynnä **todella kovia möykkyjä**, eli pinta oli hyvin epätasainen. Laskenta ei nyt tunnista tätä yhdistelmää: jäisyysrangaistus tulee vain suojasään tai vesisateen jälkeen, ja illan kuluminen on vain lievä kerroin.
- Nyt Carvability lasketaan yhdellä arvolla koko tunturille (kylän sää + huipun arvot interpoloituna 531 metriin), eikä se tunne rinteiden eroja.
- Mahdollisia syitä Westin huonompaan keliin (tarkistettava): rinteet ovat lännen puolella ja alttiina länsi- ja luoteistuulille, jotka puhaltavat rinteen jäiseksi tai kasaavat lunta; illalla rinteet ovat ajettuja ja valaistuksen varassa (kaamos, tasainen valo); hoitorytmi ja tamppausajat voivat poiketa eturinteestä.
- Korjausvaihtoehtoja: (1) rinne- tai aluekohtainen kerroin (esim. West, eturinne, South), (2) tuulen suunnan huomioiminen: tuuli rinteen suuntaan rankaisee enemmän (liittyy ideaan *Tuulen vaikutus Carvabilityyn*), (3) illan kulumisen rankaisu kovemmin kuin nyt (klo 17 kerroin on 0,56).
- Mietittävää: näytetäänkö yksi arvo vai oma arvo per alue, ja kerätäänkö lisää omia havaintoja (aika, rinne, sivun arvo, oma arvio), jotta laskentaa voi kalibroida. Tämä havainto on ensimmäinen kalibrointipiste.

## Työn alla

## Tehty

### Rinnetilanne: mitkä rinteet ovat auki (6.12.2026)
Mittarin alla on avattava rivi "🎿 Rinteet auki 10/49 · hissit 11/28 · ⚠️ 4 huomautusta". Auki-näkymässä näkyvät Levin omat huomautukset (treenit, kisat, sulut), auki olevat rinteet ja päivitysaika.
- Lähde: levi.fi/laskettelu-ja-hiihto/rinteet-ja-hissit. Sivu lataa tiedot JavaScriptillä, joten `scripts/rinteet.py` avaa sen headless-Chromiumilla (Playwright) samassa Actions-ajossa kuin ratavaraukset ja tallentaa `rinteet.json`-tiedoston.
- Avaustavoitteet ("Avaustavoite joulukuun puoliväli", luonnonlumirinteet) jätetään huomautuksista pois.
- Somepäivityksiä (Instagram, Facebook) ei voi lukea automaattisesti, koska ne vaativat kirjautumisen.

### Ratavaraukset: treenaajat rinteissä (6.12.2026)
Levin treeniratojen varaukset vaikuttavat Carvabilityyn ja näkyvät mittarin tekijärivillä (🚩 "treenit: Glacier 4/6" tai "ei ratavarauksia").
- Lähde: FISSI Lanes -ratavarauskalenteri (https://levi.lanes.fissi.fi/, julkinen vain luku -näkymä). Talteen otetaan vain ratojen määrät, ei seurojen nimiä.
- GitHub Actions (`.github/workflows/ratavaraukset.yml`) ajaa `scripts/ratavaraukset.py`-skriptin tunnin välein klo 6.15–21.15 ja tallentaa `ratavaraukset.json`-tiedoston repoon (commit vain, jos varaukset muuttuivat). Sivu lukee tiedoston.
- Laskenta: tunnin osuus = varatut radat / treenirinteiden avoimet radat (varattu + vapaa + free ski, suljettuja ei lasketa). Carvability kerrotaan luvulla 1 − 0,15 × osuus, eli kaikki radat varattuina −15 %.
- Westin treenivaraukset ovat rinteellä W.3. Kun yleisön rinteet W.1 tai W.2 ovat auki (luetaan automaattisesti `rinteet.json`-tiedostosta), Westin varaukset näytetään vain tietona (🏁) eivätkä laske Carvabilityä.
- Mietittävää jatkossa: rangaistuksen suuruus (nyt enintään 15 %) ja pitäisikö kokonaan varatun rinteen (esim. West 3/3) rangaista enemmän.
