# Kehitysideat – Levin carving-sää

Uudet ideat lisätään **Uudet ideat** -osion loppuun. Kun idean työstäminen alkaa, se siirretään kohtaan **Työn alla**, ja valmiina kohtaan **Tehty** päivämäärän kanssa.

## Uudet ideat

### Tuulen vaikutus Carvabilityyn
Huipun tuuli otetaan mukaan Carvability-laskentaan.
- Kova tuuli huipulla tekee laskemisesta epämukavaa ja voi kuljettaa lunta rinteeseen kasoiksi tai puhaltaa rinteen jäiseksi.
- Huipun tuulennopeus (m/s) on jo valmiiksi haettu sivulle (sääkuvan rengas), joten tietoa ei tarvitse hakea erikseen.
- Mietittävää: mistä tuulennopeudesta rangaistus alkaa (esim. 10 m/s?), onko se kerroin vai osa perusosaa ja näytetäänkö tuuli mittarin tekijärivillä (💨).

### Ratavaraukset: treenaajat rinteissä
Tarkistetaan Levin ratavarauskalenterista, onko seuraavana päivänä rinteissä varattuja harjoitusratoja (kilpalaskijoiden treenit).
- Tieto haetaan edellisen päivän iltana.
- Varaukset näytetään sivulla, esimerkiksi omana rivinään Carvability-mittarin alla: mikä rinne ja mihin aikaan.
- Mahdollinen vaikutus Carvabilityyn: varattu rinne on pois yleisestä käytöstä tai kapeampi.
- Mietittävää: mistä kalenteri löytyy ja voiko sen lukea sivulta suoraan. Selaimessa toimiva sivu ei välttämättä saa hakea toisen sivuston tietoja suoraan, joten haku voi vaatia esimerkiksi ajastetun GitHub Actions -ajon, joka tallentaa varaukset repoon tiedostoksi.

### Rinnetilanne: mitkä rinteet ovat auki
Haetaan Levin sivuilta rinteiden ja hissien tilatieto ja näytetään sivulla, mitkä rinteet ovat auki ja mitkä kiinni.
- Näytetään esimerkiksi tiivis lista tai yhteenveto Carvability-mittarin alla: "Auki 38/43 rinnettä", ja avattavana listana rinteet nimineen ja tiloineen (🟢 auki / 🔴 kiinni).
- Hyödyllisin tieto carvaajalle: ovatko pitkät, jyrkät ja hyvin hoidetut rinteet (esim. eturinteen ja Levi Black -alueen rinteet) auki. Näistä voisi tehdä oman "suosikkirinteet"-rivin.
- Haku: Levin sivua ei todennäköisesti voi lukea suoraan selaimesta (CORS). Ratkaisuksi ajastettu GitHub Actions -ajo (esim. 15–30 min välein aukioloaikaan), joka hakee tiedon, muuntaa sen yksinkertaiseksi tiedostoksi (`rinteet.json`: rinteen nimi, numero, tila, päivitysaika) ja tallentaa sen repoon. Sivu lukee vain tämän tiedoston.
- Sama hakuputki sopii myöhemmin myös ratavarauksille, joten ne kannattaa toteuttaa samalla mallilla.
- Mietittävää: missä muodossa tieto Levin sivulla on (valmis rajapinta/JSON vai pelkkä HTML-sivu, jota pitää jäsentää), saako tietoa käyttää (käyttöehdot), ja miten toimitaan, jos sivun rakenne muuttuu (näytetään "tietoa ei saatavilla" eikä vanhaa tietoa ilman päivitysaikaa).
- Mahdollinen vaikutus Carvabilityyn: ei suoraan, mutta jos kaikki jyrkät rinteet ovat kiinni, siitä voisi näyttää huomautuksen.

### 3D-rinnekartta Levitunturista
Sivulle interaktiivinen 3D-malli Levitunturista, jota voi pyöritellä ja zoomata sormella tai hiirellä. Mallin päällä näkyvät rinteet ja niiden tila (auki/kiinni).
- Maasto oikeasta korkeusdatasta, jotta malli näyttää juuri Leviltä: Maanmittauslaitoksen avoin korkeusmalli (esim. 10 m tai 2 m ruudukko, CC BY 4.0) rajattuna Levitunturin alueeseen. Korkeusdata muunnetaan kerran valmiiksi kevyeksi tiedostoksi (esim. korkeuskuva PNG:nä), jottei sivu hidastu.
- Rinteiden ja hissien reitit OpenStreetMapista (rinteet on merkitty tunnisteella `piste:type=downhill`, hissit `aerialway`), jolloin niitä ei tarvitse piirtää käsin. Lisenssi ODbL, lähde mainitaan sivulla.
- Rinteet piirretään viivoina maaston pintaan: väri kertoo tilan (esim. vihreä = auki, punainen/harmaa = kiinni), vaikeustason voi näyttää viivan reunuksella tai merkillä. Rinnettä napauttamalla näkyy nimi, pituus, pudotus ja tila.
- Tilatieto tulee suoraan edellisen idean `rinteet.json`-tiedostosta, joten tämä kannattaa toteuttaa sen jälkeen. Rinteiden nimet pitää yhdistää OSM:n ja Levin tiedon välillä (pieni käsin tehty vastaavuustaulukko).
- Toteutus esimerkiksi three.js-kirjastolla (WebGL). Lisäksi voisi näyttää kameroiden paikat tai sääaseman/huipun tuulen nuolena mallissa.
- Mietittävää: puhelimen suorituskyky (maastoverkon tarkkuus, latautuvan datan koko), avautuuko malli omaan näkymäänsä vai upotetaanko sivulle, ja tarvitaanko pintaan väritys tai ilmakuva (esim. lumi valkoisena, metsänraja korkeuden mukaan) vai riittääkö pelkkä varjostettu maasto.

## Työn alla

## Tehty
