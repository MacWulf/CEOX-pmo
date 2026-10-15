## Forrás / kontextus

2026-10-12, tulajdonosi kérés ebben a beszélgetésben: „ez egy új user story, kelleni fog új project létrehozásakor mit teszünk. kérlek vedd fel a jegyet”.<br>
PMOS-1: saját projekt-meta/label registry, projektfüggetlen skillek, ellenőrizhető Jira-metadata és scoped authorization.<br>
Kapcsolódó: [PMOS-20](https://ceox-team.atlassian.net/browse/PMOS-20) a meglévő meta-jegy feloldását javítja; [PMOS-13](https://ceox-team.atlassian.net/browse/PMOS-13) a registry-t kezeli.<br>
Megfigyelt hiány: a skillek hiányzó meta esetén megállnak, de nincs teljes inicializálási eljárás és első meta-jegy contract. A bootstrap kivételt a normál, meta-függő írási kaputól el kell választani.

## Felhasználó / cél

CEOX projektgazdaként azt szeretném, hogy új Jira-projekt indításakor a PMO-skillek végigvezessenek a projekt létrehozásán vagy azonosításán, saját profiljának és első meta-jegyének kialakításán, hogy a normál ticketkezelés egy ellenőrzött, projektfüggetlen szabályzatból induljon.

## Scope

* Még nem létező Jira-projekt létrehozási útja, illetve már létrehozott, saját meta-jegy nélküli projekt inicializálása.
* Célsite/projekt és jogosultság ellenőrzése; valódi connector-capability felmérése.
* Első meta-jegy minimális tartalmi contractja: cél/határok, azonosított projekt, policy-forrás és verzió/jóváhagyás, módszertan, megfigyelt workflow-mapping, opcionális gate-ek, alap/projektspecifikus label registry, nyitott eltérések.
* Szűk bootstrap írási kivétel, idempotencia, részleges siker kezelése, visszaolvasás és átadás a normál resolvernek.
* BA/Architect/Writer/Governance megfelelő routingja; dokumentáció és viselkedési ellenőrzés.

A mostani kérés backlog-regisztrációt engedélyez. Nem engedélyez tényleges új Jira-projekt/meta létrehozást, admin/workflow változtatást vagy más projekt írását. Nem tartalmaz általános Jira-admin automatizációt, Confluence-t, örökölt skill reaktiválást vagy kötelező új projekttípus bevezetését.

## Acceptance Criteria — javaslat, véglegesítendő

* AC-1: A rendszer megkülönbözteti a nem létező projektet, a létező meta nélküli projektet és a már inicializált projektet. Jogosultság/olvasási hiba vagy több meta esetén nem állítja, hogy a projekt/meta hiányzik; explicit feloldandó állapotot jelent.
* AC-2: Az első meta-jegyhez célprojektre kötött, forrásolt tervezet készül az előbbi minimális tartalommal. Elfogadott alapelvek és projektgazda-döntések külön szerepelnek a javaslatoktól; ismeretlen kötelező adat MISSING, tervezett státusz/mező nem jelenhet meg telepített tényként. Nem másolja át más projekt konfigurációját.
* AC-3: Létezik explicit, műveletenként határolt bootstrap-folyamat: a projekt és első meta létrehozása saját jóváhagyott tervvel elvégezhető az előzetesen még nem létező meta nélkül. A kivétel nem jogosít normál ticket/label/workflow írásra. Connector/admin capability hiányában pontos megállási állapot és végrehajtható kézi lépés készül; nincs kitalált API vagy siker.
* AC-4: Újrafuttatás nem duplikál projektet/meta-jegyet. Részleges siker után a tényleges azonosítókat és fennmaradó lépéseket jelenti, újraolvas és onnan folytat; konfliktusnál nem választ önkényesen és nem töröl ismeretlen adatot.
* AC-5: Inicializálás után visszaolvassa a tényleges site/projekt tagságot, meta-tartalmat, registry-t és Jira képességeket. Normál ticketkezelés csak validált saját profil és az adott művelet felhatalmazása után indul. Hiány/ellentmondás fennmaradása blokkolja az érintett írást; quality-gate/Done nem automatikus.

## Test coverage / ellenőrzés

Közvetlen Story-gyermek Subtask + `test-case`: AC-1–5 mind happy/edge/negative szcenárióval. Létrehozás után natív subtasks kapcsolatban visszakereshető.<br>
Tesztek tervezettek; eredmény: NOT RUN. A tesztterv nem bizonyít implementációt. Valós létrehozási/admin próbákhoz külön megnevezett sandbox és explicit műveleti engedély szükséges.

## Kapcsolatok / függőségek

Natív Epic parent: PMOS-2.<br>
Relates: PMOS-20 (resolver), PMOS-13 (registry). Ezek kapcsolódó munka, nem igazolt Blocks függőségek.

## Nyitott döntések / readiness

Kidolgozandó: első meta-jegy végleges contractja és típusa; bootstrap-konfiguráció/approvals tárolása; támogatott Jira project template-ek; pontos kivétel- és partial-failure szabályok.<br>
Állapot: specifikációs backlog, implementációra még nem véglegesített contract. A regisztráció nem jóváhagyás az összes javasolt megoldásra.
