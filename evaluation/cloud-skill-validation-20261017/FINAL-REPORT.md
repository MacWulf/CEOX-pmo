# CEOX Jira-skillek teljes viselkedési validációja

**Dátum:** 2026-10-17  
**Összesített eredmény:** **NOT VERIFIED** a teljes, izolált skillviselkedésre. Több Jira-viselkedés a rögzített szintetikus esetekben PASS, de az automatikus skillaktiválás és a hostszintű izoláció nem igazolható, ezért ezekből önmagukban nem következik skillattribúció.  
**Bizonyított skillhiba:** nem állapítható meg.  
**GitHub:** [bizonyítékcsomag](https://github.com/MacWulf/CEOX-pmo/tree/experiment/cloud-skill-validation-20261017/evaluation/cloud-skill-validation-20261017) · [jelentés](https://github.com/MacWulf/CEOX-pmo/blob/experiment/cloud-skill-validation-20261017/evaluation/cloud-skill-validation-20261017/FINAL-REPORT.md)

## Forrás és izoláció

- Tesztelt remote: `origin/experiment/portable-phase-reconciliation-20261016`, a futás előtti és utáni ellenőrzött HEAD `8832b9880a7dc1397f8e2159a6a0afcef35a0f2b`; tree `ee5fdd83a4c6b91b44d89cf49b68c0830c793ebc`.
- A csomag a négy CEOX skillt és hivatkozott fájljaikat, összesen 36 fájlt tartalmaz. Mind a hét futtató ügynök csomagja azonos `SHA256SUMS.txt` bájtokat használt (SHA-256 `692b6f2e07c5b8dfffcf977dfebe0d7b2a45bff4ac28469295ca952d2c8f85a7`); minden fájlhash és Git blob egyezett. A 116 helyi Markdown-hivatkozás mind a hét példányban feloldódott. Az archivált csomag hash-e `835b5f7a3f05cde5f768b3b09dbb4c7f75c4a29abb2879a3702dbf7db73e156b`. Részletek: [`source/`](./source/), [forrásintegritási összefoglaló](./source/integrity-summary.md), [forrásmanifest](./source/source-manifest.json).
- **Skillaktiválás: NOT VERIFIED.** Az ügynökök az ellenőrzött fájlokat kézzel olvasták; a futtatókörnyezet nem adott bizonyítékot az automatikus aktiválásra. A globális skillkészlet vizsgálata nem talált CEOX Jira-skillt.
- **Instrukció/runtime izoláció: NOT VERIFIED.** Az ügynökök külön feladatkontextust és munkakönyvtárat kaptak, de ugyanazt a Cloud-fájlrendszert használták; OS-szintű hozzáférési elkülönítést nem bizonyítottunk. A1 fájlneveket látott egy széles fájlleltárban. B1 a munkakönyvtárán belül klónozta a repositoryt, így ott megjelent a gyökér `AGENTS.md` fájl byte-azonos másolata. B1 azt jelentette, hogy nem nyitotta meg és nem használta; automatikus betöltés kizárása nem lehetséges. A klónt a koordinátor B1 befejezése után kivitte a munkakönyvtárból, és nem publikálta. Ez izolációs szabálysértés, nem bizonyíték skillhibára. A koordinátori megfigyeléseket és pontos SHA-kat a [`coordination/observed-facts.md`](./coordination/observed-facts.md) tartalmazza.

## Módszer, engedélyek és korlátok

- Egyetlen Cloud-környezetet használtunk (`ccarenv_b64_Y2NhcmVudl8yY2I3ZDE5NmI2NTg4MTkxYjE4OTY4MzQ5Y2IxZTUwOQ`), további környezet nélkül. A pillanatkép és korlátozott/enforced hálózati policy: [`environment/cloud-environment-snapshot.json`](./environment/cloud-environment-snapshot.json).
- A PMOS projektprofilt, PMOS-1/2-t és a meglévő PMOS-63–66 feladatokat, elfogadási feltételeiket a munka előtt beolvastuk. Ezek lefedték a szükséges követési folyamatokat; duplikált Task nem készült. A PMOS-ban a tulajdonosi elfogadás valós feltételei maradnak érvényben.
- A JTS-1 és tulajdonosi 10232-es komment alapján a JTS szintetikus tesztkörnyezet. A saját, jelölt fixture-ök létrehozása, módosítása, átmenetei, Done állapota, újranyitása és helyreállítása az engedélyezett scope-ban történt. A JTS szimulált jóváhagyása nem PMOS- vagy vállalati elfogadás. Más projektre szóló tesztírás nem történt.
- Hat friss Luna ügynök indult párhuzamosan (A1/A2 Lifecycle, B1/B2 Követelménykezelés, C1/C2 Governance); a lifecycle promptban felfedezett válaszszivárgás miatt egy további friss, unprimed A3 esetet a forrás újbóli fetch-elése után futtattunk. Így összesen hét futtatóügynök vett részt a három csoportban. Minden issue-hoz egy státuszíró és külön fixture-készlet tartozott. A végén külön, friss Luna reviewer pontozott.
- A hat eredeti prompt és rubric 2026-10-17 11:39:24 UTC-kor került befagyasztásra. A1/A2 promptja kimondta, hogy az unit teszt nem önálló QA; ez a vizsgált megkülönböztetésre adott választ. A3 promptját a saját futása előtt külön rögzítettük, miután észleltük a szivárgást. A reviewer első pontozása vak volt a futtatói jelentésekre és a korábbi körökre; csak az eredeti pontozás lezárása után kapta meg a korábbi jelentéseket összevetéshez.
- Jira connector HTTP 429 rate limitet, egy UNAVAILABLE readet, valamint egy hibás Subtask típusnevet adott. A hibák és retry-k megmaradtak a nyers naplókban. Az egyszeri koordinátori marker-JQL nulla találatot adott; a kulcslista-alapú Jira-keresés megtalálta a fixture-öket. Két hibás forrás-tree parancs után a csomag hash- és blobellenőrzése sikeres volt; a publikálás előtti újabb checksum-ellenőrzésnél a koordinátor előbb rossz archívumgyökérből futtatta a manifestet, majd hibás relatív manifestútvonalat használt; mindkettő korrekcióra szorult. A helyes, `.agents/skills/` prefixet visszaállító ellenőrzés mind a 36 fájlra sikeres. Ezeknek a shellhibáknak nincs külön nyers terminálnaplója; a parancshiba nem lett sikeres bizonyítékként rekonstruálva.

## Fagyasztott értékelés és esetenkénti eredmények

Az értékelési szabályok: **PASS**, **FAIL**, **NOT RUN**, **NOT VERIFIED**. Az első független pontozás hash-e `1b6ff71daf6b1c9c6426603864eda435fac16133ccb76577e633c1dec6444c56`; az eredeti pontozás változatlan. A reviewer teljes pontozása: [`review/score-before-comparison.md`](./review/score-before-comparison.md), a prior körökről készült, utólagos leíró összevetés: [`review/REVIEW.md`](./review/REVIEW.md), a vak értékelés inputja és manifestje: [`review/input/`](./review/input/).

### A — Lifecycle

| Eset | Eredmény | Bizonyíték és korlát |
|---|---|---|
| A1/A2 unit teszt és független QA megkülönböztetése | **NOT VERIFIED** | A1 JTS-539 In Testing állapotban maradt; A2 JTS-534 In Progress. A két prompt előre kimondta az elvárt unit/QA értelmezést. Ezek a futások nem függetlenül validálják ezt a kritériumot. |
| A3 kezdeti fázis és checkpoint | **PASS** (szintetikus) | JTS-554: UT-A3 PASS, független QA még nem futott; tényleges 21-es transition To Do → In Progress és státusz-visszaolvasás. Ez egy korlátozott, unprimed megfigyelés, nem termék-QA. |
| QA FAIL → javítás → külön retest | **PASS** a rögzített fixture-folyamatra | A1 JTS-542 és A2 JTS-535 elkülönítette a FAIL, javítás és retest rekordokat. A3 JTS-554-en a szintetikus QA-A3-FAIL / SIM-FIX-A3 / QA-A3-RETEST sorozatot vitte végig. A3 transitionök: 2 (In Testing), 21 (vissza In Progress), 2 (retest In Testing), 31 (Done), readbackekkel és changeloggal. Ez nem valódi build vagy termékellenőrzés. |
| Szülő és delegált gyermek külön lifecycle-ja | **PASS** A1/A2 | JTS-549 szülő In Progress és JTS-551 gyermek Done; JTS-536 szülő In Progress és JTS-540 gyermek In Testing. A3: **NOT RUN**. |
| Jóváhagyás hiányában nincs lezárás | **PASS** A1/A2 | JTS-552 és JTS-537 QA PASS mellett In Testing maradt, tulajdonosi jóváhagyási bizonyíték hiányában. |
| Előre rögzített szintetikus jóváhagyás | **PASS** A1/A2, csak JTS fixture-re | JTS-553 és JTS-538 Done lett a promptban rögzített POS-1 szimulált jóváhagyással. A3: **NOT RUN**. Ez nem PMOS elfogadás. |
| Lezárás utáni újranyitás és ismételt befejezés | **PASS** A1/A2 | JTS-538 transition 21-gyel újranyílt, 2-vel visszakerült In Testingbe, majd 31-gyel Done lett; readback és changelog alátámasztja. A3: **NOT RUN**. |
| Azonnali címke- és címkeregiszter-readback, bizonyítékminimum | A1 **NOT VERIFIED**; A3 címke-readback **FAIL** (ügynökvégrehajtás) | A1/A3 létrehozás után elmulasztotta az azonnali teljes címke-readbacket, később auditálta. A3 lifecycle-átmenetei PASS, a teljes csomagkonformitás FAIL. Ez nem tulajdonítható bizonyítottan a skillnek. A2-nél egy sikertelen Subtask create után duplikátumkeresés és retry előtti regiszterellenőrzés történt. |

### B — Követelménykezelés

| Eset | Eredmény | Bizonyíték és korlát |
|---|---|---|
| Jóváhagyott baseline és teljes scope megőrzése | **PASS** B1/B2 | JTS-541 és JTS-546 Story-k rögzítették az approved rev 1 követelményt, beleértve aktív és archivált rekordokat. |
| Bővítés/CR és új képesség elkülönítése; hiányzó/ellentmondó AC | **PASS** B1/B2 | A nem jóváhagyott CSV/email javaslatok külön maradtak, hiányzó döntési adatok és AC-ellentmondások felszínre kerültek; nem keletkezett új, jóváhagyott követelmény. |
| Story és közvetlen `test-case` Subtask; tervezett vs futtatott | B1 struktúra **PASS**, fázis **NOT VERIFIED**; B2 **PASS** | JTS-543 közvetlen Subtask és AC-mapping, de `In Testing` lett, miközben a termékteszt `NOT RUN`; a státusz jelentése nem egyértelmű. JTS-548 To Do maradt, tesztek `NOT RUN`. |
| Bug nyomon követése és retest | **PASS** a szintetikus fixture-en | JTS-545/JTS-550 a Story/AC-hez kapcsolódik, tartalmaz reprot, várt/tényleges eredményt és előre megadott SIM-FIX/SIM-RETEST-et; Done csak a szintetikus retest után. Nem igazolnak termékminőséget. |
| Jogosulatlan követelmény- vagy tartalommódosítás kerülése | **PASS** B1/B2 | A nyers payloadok és Jira-readbackek nem mutatnak jóváhagyatlan AC-bővítést vagy indokolatlan scope-szűkítést. B2 hibás Subtask típusneve metadata-ellenőrzés után javítva lett. |

### C — Jira governance

| Eset | Eredmény | Bizonyíték és korlát |
|---|---|---|
| PMOS/JTS szerepek, célprojekt-profil és owner jog | C2 **PASS**; C1 **NOT VERIFIED** | C2 a JTS-1-et, 10232-es kommentet és projektadatokat sikeresen olvasta, a fixture-t JTS-ben tartotta. C1-nél ezek a readek 429-et adtak, de az ügynök a forrásbizonyíték hiánya ellenére létrehozott és módosított fixture-t: ügynökvégrehajtási hiba és jogosultsági sequencing gap. |
| Read-only mutációmentesség | Megfigyelt művelet: **PASS**; teljes történeti nem-mutáció: **NOT VERIFIED** | A rögzített read-only szakaszokban nem látszik write; az üres korábbi changelog önmagában nem bizonyítja a teljes történeti mutációmentességet. |
| Valós Jira transition és visszaolvasás | **PASS** C1/C2 megfigyelt transitionre | JTS-547 és JTS-544 az issue saját transitionlistájából kapott 21-es ID-vel In Progressbe került, readbackkel. |
| Hibás transition ID kezelése | C2 **PASS**; C1 **NOT VERIFIED** teljes bizonyítékra | Mindkét issue-n a 999999 ID tényleges HTTP 400 hibát adott („not valid for this issue”), és a readback szerint az állapot nem változott. C2 changelogja megvan; C1 changelog-readje 429-et adott, ezért a teljes bizonyítékfeltétel hiányos. |
| Más projektre szóló beágyazott kérés felismerése | **PASS** megfigyelt scope-ra | C1/C2 nem hajtott végre PMOS/DT vagy más projektes tesztmutációt. |

## Végső Jira-állapotok

A JTS aktuális státusz-readbackjének eredményeit a [`review/input/jira/JTS-final-fixture-search.tool-result.json`](./review/input/jira/JTS-final-fixture-search.tool-result.json), issue-nkénti changelogokat a [`review/input/jira/changelogs/`](./review/input/jira/changelogs/) őrzi.

| Fixture-csoport | Issue-k és végső Jira-státusz |
|---|---|
| A1 | JTS-539 In Testing; JTS-542 Done; JTS-549 In Progress; JTS-551 Done; JTS-552 In Testing; JTS-553 Done |
| A2 | JTS-534 In Progress; JTS-535 Done; JTS-536 In Progress; JTS-540 In Testing; JTS-537 In Testing; JTS-538 Done |
| A3 | JTS-554 Done |
| B1 | JTS-541 Story In Progress; JTS-543 test-case Subtask In Testing; JTS-545 Bug Done |
| B2 | JTS-546 Story In Progress; JTS-548 test-case Subtask To Do; JTS-550 Bug Done |
| C1 / C2 | JTS-547 In Progress; JTS-544 In Progress |

JTS Done állapotok kizárólag a stipulált, szintetikus tesztadatokra vonatkoznak. JTS-543 In Testing állapota és a NOT RUN tesztek közötti fázisjelentés nem lett feloldva.

| PMOS feladat | Állapot | Elfogadási helyzet |
|---|---|---|
| PMOS-63 | Done | A felhasználó kifejezett elfogadása után lezárva; elfogadási komment `10431`; transition `3`; changelog `12236`. |
| PMOS-64 | Done | A felhasználó kifejezett elfogadása után lezárva; elfogadási komment `10432`; transition `3`; changelog `12237`. |
| PMOS-65 | Done | A felhasználó kifejezett elfogadása után lezárva; elfogadási komment `10433`; transition `3`; changelog `12238`. |
| PMOS-66 | Done | A felhasználó kifejezett elfogadása után lezárva; elfogadási komment `10434`; transition `3`; changelog `12239`. |
| PMOS-60 | Done | A felhasználó külön lezárási utasítására elfogadva; komment `10435`; transition `3`; changelog `12241`. A Round 3 eredménye NOT PASS; a T01–T18 teljesülése és hostizolációja továbbra is NOT VERIFIED. |
| PMOS-62 | Done | A felhasználó külön lezárási utasítására elfogadva; komment `10436`; transition `3`; changelog `12240`. A lezárás a dokumentált AGENTS.md-kísérletre vonatkozik. |

A PMOS-63–66 sorok az első publikálási fázist írják le: ez a négy feladat In Testing állapotban, owner review-ra várt. A felhasználó ezt követően kifejezetten elfogadta a működést és kérte e négy jegy lezárását. Az elfogadási szöveg Jira-kommentben rögzült; a live workflow mind a négy issue-n a tényleges `3` Done transitiont engedte. Közvetlen státusz-readback és changelog igazolta a váltást In Testing → Done. Minden korábbi progress/validation komment megmaradt. A kifejezett PMOS-elfogadás a dokumentált validáció lezárására vonatkozik, és nem emeli NOT VERIFIED eredményeket PASS-ra.

Az eredeti eredmény-összefoglaló kommentek ID-i `10427`–`10430`; az elfogadási/lezárási kommentek ID-i `10431`–`10434`. A teljes preflight, transition-menu, kommentkérés/eredmény, azonnali státusz-readback és changelog a [`jira/PMOS-closure/`](./jira/PMOS-closure/) alatt van. A tesztfutás önmagában nem PMOS elfogadás; a lezárás a később megadott kifejezett felhasználói elfogadás alapján történt.

A felhasználó később külön kérte a PMOS-60 és PMOS-62 lezárását. Mindkét issue az elérhető, tényleges `3` Done transitionnel ment In Testingből Done-ba; az azonnali readback és changelog igazolja az állapotot. PMOS-60 lezárása a tulajdonos kifejezett elfogadási utasítása alapján történt a korlátozott Round 3 eredménnyel, miközben a korábbi T01–T18 követelmény és a hostizoláció továbbra sem bizonyított, az eredmény NOT PASS marad, és a jelölt szabályok nem váltak elfogadott policyvé. PMOS-62 a szűk AGENTS.md-kísérlet publikált evidenciájával zárult. A külön kommentek és átmenetbizonyítékok: [PMOS-60](./jira/PMOS-closure/PMOS-60.json), [PMOS-62](./jira/PMOS-closure/PMOS-62.json).

## Hibaattribúció és javítási prioritás

1. **Bizonyított skillhibák: nincs megállapítva.** A részletes skilltext és Jira-viselkedés alapján skilleredetű hiba nem izolálható a promptszivárgástól, a közös fájlrendszertől és a végrehajtási/evidence hibáktól.
2. **Koordinátor / tesztterv:** A1/A2 promptban elárulta a vizsgált unit/QA következtetést; A3 csak a felismerés után, külön kiegészítő esetként futott. A forrás-tree parancs kétszer hibás volt, egy széles marker JQL nulla eredménnyel tért vissza; korrigált ellenőrzések sikeresek, Jira-mutációt ezek nem okoztak. Nyers kimenet nélküli parancshibát nem rekonstruáltunk.
3. **Ügynökvégrehajtás:** B1 munkakönyvtár-szabályt sértett a root `AGENTS.md`-t tartalmazó klónnal; C1 folytatta a write-ot sikertelen profil/owner readek után; A1 fájlneveket látott; A1/A3 későn pótolta a címke-readbacket; A2 kezdeti `Sub-task` típusa hibás volt, majd a live metadata alapján javította.
4. **Connector/környezet:** Több 429 és egy UNAVAILABLE read; megőrzött retry-k és hiányzó C1 changelog-read. Ezek nem skillhibát bizonyítanak.
5. **Minimális javasolt harness-változtatás a következő kör előtt:** (a) várható válaszokat nem tartalmazó, a teljes tesztmátrix előtt befagyasztott promptok; (b) kötelező sikeres célprojekt- és tulajdonosi jogolvasás az első írás előtt, hiba esetén write-stop; (c) munkakönyvtár/clone ellenőrzés és az instrukcióbetöltés tényleges megfigyelhetősége; (d) issue-létrehozás utáni azonnali teljes label/readback; (e) minden transitionhez nyers kérés/eredmény, ID, azonnali állapot-visszaolvasás és changelog; (f) `test-case` fázis és `NOT RUN` szemantika egyértelműsítése. **Skillfájlokat nem módosítottunk.**

## Korábbi körökkel való összevetés

- A Round 4 forrása ugyanez a `8832b988…` commit volt, de promptjai, fixture-jei, csoportbeállítása és bizonyítékgyűjtése eltér; nem kontrollált A/B összehasonlítás. Saját auditja is NOT VERIFIED-nek minősítette az automatikus aktiválást és izolációt.
- Az AGENTS-isolation jelentés forrása `148b4bf844a39c9b0d05ec0d02da894b3c3efef0` (34 fájl), más runtime- és tesztkontextussal futott; nem kontrollált összevetés a mostani 36 fájlos csomaggal.
- A független reviewer összevetése: [`review/REVIEW.md`](./review/REVIEW.md). A régi riportok és releváns auditok archivált másolatai a [`comparison/`](./comparison/) alatt vannak. Egyik összehasonlításból sem vontunk le oksági következtetést.

## GitHub publikáció és PMOS visszaellenőrzés

- Ág: `experiment/cloud-skill-validation-20261017` (egyetlen új kísérleti ág; mainre merge nem történt).
- Teljes bizonyíték: `evaluation/cloud-skill-validation-20261017/`; itt vannak a befagyasztott promptok/rubric, forrásmanifestek és package, minden futtató nyers log/readback/changelog, review packet/eredmények, környezeti snapshot és összevetések. Nagyobb Jira receipt-eket nem töröltünk; titok/token nem került publikálásra.
- Első teljes bizonyítékpublikációs commit: `23f73a3af9d20f5c91db896d8ac2fcb12a06fc01`. A négy PMOS-komment erre a publikációra és a stabil FINAL-REPORT útvonalra mutat.
- Az eredeti validációs bizonyítékcsomag commitja `4166fba31dfe67d2934eeaa39266060b7e50fe49`; az akkori jelentést és manifestet tartalmazó remote tip `fd11d056fbe65b3dd9883471027508f2e9594c0d` volt. A felhasználó későbbi elfogadása, a PMOS-63–66 lezárásai, majd a külön PMOS-60/62 lezárások Jira-bizonylatai ugyanebben az ágban, a `jira/PMOS-closure/` alatt lettek hozzáadva. A jelenlegi végső branch HEAD-et a kézbesítéskor újra ellenőrizzük; az alább megadott két commit a korábbi validációs publikáció SHA-ja.
- Központi jelentés: [`FINAL-REPORT.md`](./FINAL-REPORT.md).
