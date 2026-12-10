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

### Sumu rinnekameroista Carvabilityyn
Rinnekameroiden kuvasta mitataan, kuinka sumuista rinteessä on juuri nyt, ja sumu laskee CB:tä (esim. 10–20 %: tasainen valo ja huono näkyvyys haittaavat, vaikka rinne olisi hyvä). Korjaa Open-Meteon näkyvyys- ja pilviennustetta vain nykyhetkelle; huomisaamuun kamera ei kerro mitään.
- **Testattu 9.12.2026:** YouTube päivittää liveistä esikatselukuvan noin 5 min välein (`https://i.ytimg.com/vi/<id>/maxresdefault_live.jpg`, 1280×720). Haku on tavallinen kuvan lataus, ei botti-tarkistusta. Klo 12.46 kuvat olivat 0–4 min vanhoja.
- **Mittaus:** verrataan kaukaisen alueen kontrastia (esim. tunturin laki, kaukainen metsänraja) lähellä olevan metsän kontrastiin. Sumu himmentää kaukaisia kohteita eniten, joten suhde ei riipu valaistuksesta. Lumisateisena päivänä suhde oli West 0,49, Gondolin ala-asema 0,53, South Point 0,76 (kaukoalueella katuvalot, rajaus korjattava). Kirkkaalla säällä suhde on lähempänä 1:tä.
- Kuva, jossa lähetys on poikki ("stream is down", lähes musta kuva), tunnistetaan ja jätetään pois. Mittausalueet rajataan kameroittain käsin; jos kamera kääntyy tai zoomaa, alue pitää tarkistaa.
- **Tuoreus on ongelma:** selain ei voi lukea YouTuben kuvia (ei CORS-lupaa), ja GitHub Actionsin tunnin ajastus käynnistyi vain 5 kertaa 6.–9.12. Vaihtoehdot: (1) ilmainen Cloudflare Worker välittää kuvan CORS-otsakkeella ja sivu laskee sumun itse avattaessa (oikeasti live, vaatii käyttäjän oman Cloudflare-tilin), tai (2) Actions laskee sumun `sumu.json`-tiedostoon (ei uutta tiliä, mutta tieto usein tunteja vanhaa).
- Mietittävää: raja-arvot vaativat muutaman päivän kuvia myös kirkkaalta säältä; kaamoksessa pimeällä mittaus toimii vain valaistuilla rinteillä; lumisade ja huurtunut linssi näyttävät sumulta. Vaihtoehtona kontrastille tekoäly (esim. Claude) arvioi kuvan, mutta vaatii API-avaimen ja maksaa vähän.

### Rinnetilanne päivittymään useammin
Rinnetilanne (`rinteet.json`) haetaan levi.fi:stä GitHub Actionsilla, mutta GitHubin ajastus on epäluotettava: 6.–9.12.2026 tunnin välein ajastettu ajo käynnistyi vain 5 kertaa, osa tunteja myöhässä (esim. klo 4.37). Siksi sivu näytti päivälläkin "Rinteet auki 0/49". Auki olevien rinteiden määrä on toistaiseksi poistettu sivulta (9.12.2026), ja näkyvissä ovat vain huomautukset suljetuista rinteistä.
- **Ulkoinen ajastin (suositus):** ilmainen palvelu (esim. cron-job.org) käynnistää työnkulun 30 min välein GitHubin rajapinnalla (`workflow_dispatch`), jonka GitHub ajaa heti toisin kuin ajastetut. Käyttäjä luo itse GitHubiin avaimen (fine-grained token vain tähän repoon, oikeus Actions: read and write) ja cron-job.org-tilin; Claude antaa ohjeet ja asetukset.
- **Vanhentuneen tiedon merkintä:** jos tieto on rinteiden aukioloaikana yli 2 h vanha, rivi näyttää "tieto klo 4.37, voi olla vanhentunut" eikä yöllistä "0/49 auki".
- Vaihtoehto: Clauden pilviajastus hakee tiedot tunnin välein (raskas ja kallis pieneen tehtävään).
- Suora haku sivulta ei onnistu: levi.fi lataa tiedot kirjautumista vaativasta rajapinnasta, joten tarvitaan selaimella sivun avaava ajo.
- Kun haku on luotettava, auki olevien rinteiden määrä ("Rinteet auki X/49 · hissit") palautetaan näkyviin.

### Kalibrointihavainnot
Omia havaintoja CB:n todellisesta tasosta. Näillä tarkistetaan, ovatko laskennan kertoimet oikean suuruisia.
- **4.12.2026 klo 17.04, Levi West:** sivu 52, todellinen noin 30 tai alle (erittäin jäinen ja kovia möykkyjä). Ks. *Rinnekohtainen Carvability*.
- **10.12.2026 klo 17–18 (torstai, hiljainen alkukausi):** sivu 19 / 12, todellinen lähes 80. Syy: malli kulutti rinnettä kuin sesonkipäivänä. Korjattu: kauden vaihe väkimäärään (alkukausi ×0,3), päivän väkirytmi (hiljenee klo 16 jälkeen) ja yölumen kasautuminen väkimäärän mukaan. Korjauksen jälkeen sivu näyttää samalle päivälle 78 / 76.

## Työn alla

## Tehty

### Rinnetilanne: mitkä rinteet ovat auki (6.12.2026)
Mittarin alla on avattava rivi "🎿 Rinteet auki 10/49 · hissit 11/28 · ⚠️ 4 huomautusta". Auki-näkymässä näkyvät Levin omat huomautukset (treenit, kisat, sulut), auki olevat rinteet ja päivitysaika.
- Lähde: levi.fi/laskettelu-ja-hiihto/rinteet-ja-hissit. Sivu lataa tiedot JavaScriptillä, joten `scripts/rinteet.py` avaa sen headless-Chromiumilla (Playwright) samassa Actions-ajossa kuin ratavaraukset ja tallentaa `rinteet.json`-tiedoston.
- Avaustavoitteet ("Avaustavoite joulukuun puoliväli", luonnonlumirinteet) jätetään huomautuksista pois.
- Somepäivityksiä (Instagram, Facebook) ei voi lukea automaattisesti, koska ne vaativat kirjautumisen.

### Ratavaraukset: treenaajat rinteissä (6.12.2026)
Levin treeniratojen varaukset näkyvät mittarin tekijärivillä (🚩 "treenit: Glacier 4/6" tai "ei ratavarauksia").
- Lähde: FISSI Lanes -ratavarauskalenteri (https://levi.lanes.fissi.fi/, julkinen vain luku -näkymä). Talteen otetaan vain ratojen määrät, ei seurojen nimiä.
- GitHub Actions (`.github/workflows/ratavaraukset.yml`) ajaa `scripts/ratavaraukset.py`-skriptin tunnin välein klo 6.15–21.15 ja tallentaa `ratavaraukset.json`-tiedoston repoon (commit vain, jos varaukset muuttuivat). Sivu lukee tiedoston.
- Ratavaraukset eivät vaikuta Carvabilityyn (6.12.2026 alkaen): Levillä on aina paljon rinteitä ilman varauksia, joten ne näytetään vain tietona. Aiemmin kokonaan varatut radat vähensivät enintään 15 %.
- Westin treenivaraukset ovat rinteellä W.3. Kun yleisön rinteet W.1 tai W.2 ovat auki (luetaan automaattisesti `rinteet.json`-tiedostosta), Westin varaukset näytetään merkinnällä 🏁 eikä "West kiinni" -varoituksella.
