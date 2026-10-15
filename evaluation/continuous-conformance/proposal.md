# Continuous requirement and CR tracking — exact Jira proposal

State: DRAFT, awaiting owner approval of the exact issue content. No Jira record or skill implementation exists for this proposal yet. Local identifiers below are provisional, never Jira keys. Owner requested registration, adoption and testing on 2026-10-14; exact drafted ACs/record semantics need the repository's requirement-approval gate before implementation.

## Proposed operations

Target: CEOX Jira site, PMOS project ID 10100. PMOS-1 accepted core and semantic contract v0.2 apply. Proposed parent Epic PMOS-2 is In Progress. Current Story 10116/Subtask 10114 schemas and `Relates` link type were read; registry already contains `test-case`.

| Local ID | Operation/type | Summary | Parent | Labels | Links / initial state |
| --- | --- | --- | --- | --- | --- |
| CC-STORY | Create Story | Folyamatos követelmény- és CR-követés aktív fejlesztés közben | PMOS-2 | none | Relates to PMOS-33/35/40/18; To Do at creation |
| CC-TEST | Create Subtask | Test Case: folyamatos conformance, új igény/CR, rögzítés és folytatás | CC-STORY, resolved to returned real key | test-case | direct Story child; To Do; all scenarios NOT RUN |

No new Epic, custom field, label, workflow or other-project operation. After approved creation/read-back, automatic phase alignment uses the new items' actual transitions. No Done parent is affected by the new hierarchy. Existing Done PMOS-33/35/40 remain completed in their original narrower scope; `Relates` associations are not invented blockers. No existing AC/description changes proposed.

## Exact Story description

### Forrás / kontextus

Tulajdonosi kérés, 2026-10-14, jelen beszélgetés: a Teleprompter legerősebb tulajdonságainak ellenőrzött átvétele — az új elvárások és CR-ek felismerése, rögzítése, a felhasználó figyelmének felhívása; aktív fejlesztés során is automatikus vizsgálat, hogy a munka az elfogadott irányban halad-e, új igény vagy meglévő módosítása merült-e fel.

Előzmények: PMOS-33 a fejlesztés előtti követelményellenőrzést; PMOS-35 az élő discovery-kérdésrekordot; PMOS-40 az ütköző új munka/régi AC kapcsolt módosítását kezeli. Jelen Story ezeket használja újra és terjeszti ki a fejlesztés közbeni folyamatos conformance-ra. PMOS-18 a szélesebb értékelési program, nem az új képesség helyettesítő követelménye. PMOS-31 általános kísérletezési képességének implementálása nem előfeltétel ehhez a célzott átvételhez.

Legacy referencia: teleprompter-pmo `e91b59c10fdbec050fd79c0746303c3d082be800`, `skills/ticket-architect/SKILL.md`, `references/conformance-check.md`, `skills/business-analyst/references/research.md`. Kiinduló CEOX HEAD `a64d1a07a10cda03538fa9084ea08299736d058b`, skill subtree `bc7d65be3390e65f8cb72e7d9a31e5764af36338`. Meglévő forrásokban az intake/approval/revision szabályok jelen vannak; a teljes fejlesztésközi felismerés–jelzés–tartós követés lánc nem igazolt.

### Felhasználói cél / határ

Fejlesztést irányító felhasználóként szeretném, hogy Codex a munka közben megjelenő új elvárást, scope-változást és az implementáció eltérését felismerje, érthetően jelezze és visszakereshetően kövesse; ne építsen be jóváhagyatlan elvárást, és ne veszítsen el döntést beszélgetésváltáskor.

Scope: négy együttműködő repository-local CEOX skill, közös projektfüggetlen protokoll, az engedélyezett rekordok és célzott viselkedéstesztek. Az ellenőrzés releváns munkapontokon fut, nem minden szövegtokenre vagy mechanikus teljes-backlog vizsgálatként. Nem scope: háttérszolgáltatás, Jira-admin automatizáció, új CR issue type/custom field, más projekt implicit módosítása, legacy skillek aktiválása, a teljes PMOS-18/31 megvalósítása vagy külön globális modellváltás.

### Acceptance Criteria — CC-r1 javaslat

**AC-1 — Proaktív felismerés és helyes routing.** Aktív fejlesztés során a mellékesen vagy kérdésként megfogalmazott, valódi változtatási szándékú új elvárást is felismeri explicit skillhívás nélkül. Tiszta tény-, képesség- és státuszkérdésből nem gyárt igényt; bizonytalan változtatási szándéknál célzott tisztázás történik, végrehajtás nélkül. A meglévő jóváhagyott scope ettől önmagában nem áll le.

**AC-2 — Fejlesztésközi conformance.** Kötelező checkpoint: (1) munkaindítás, (2) minden új sessionből való folytatás, (3) új felismert elvárás vagy tulajdonosi döntés, (4) az AC-kimenetet, scope-ot, engedélyezési vagy integrációs határt érintő diff/tesztváltozás, (5) completion deklarálása előtt. A checkpoint azonosítja az aktuális engedélyezett elvárást/revíziót, összeveti a kapcsolódó dokumentációt/backlogot és a ténylegesen megfigyelt kód/diff/teszt bizonyítékot. Változatlan bizonyíték azonosítójára visszahivatkozhat szükségtelen újraolvasás helyett. Forrást és ténylegesen vizsgált bizonyítékot jelöl; nem állít nem látott termékviselkedést. Elérhetetlen bizonyíték MISSING, nem igazolt megfelelés.

**AC-3 — Bizonyítékalapú besorolás.** Megkülönbözteti a már lefedett/változatlan scope-ot, meglévő követelmény részleges bővítését/CR-jét, új igényt, ellentmondó új irányt, az elfogadott követelményt sértő implementációs eltérést és dokumentáció-/bizonyítékhiányt. A besoroláshoz megadja a forrást, érintett jegyet/AC-t és a before/after különbséget, ahol releváns. Hiányzó bizonyítéknál MISSING és szükséges döntés; nincs kitalált AC, ügyféladat, jegy vagy hamis Bug-besorolás. Nem kötelező minden fejlesztésközi eltérésből új jegyet készíteni: a javítás maradhat az igazolt, már engedélyezett scope-ban.

**AC-4 — Érthető jelzés és jóváhagyási kapu.** Új igény, CR, konfliktus vagy lényeges implementációs eltérés esetén az érintett további munka előtt röviden jelzi: mi új/eltérő, mihez képest, mit érint és milyen döntés/jegyművelet szükséges. Meglévő AC csendes átírása vagy új scope implementálása tilos. Már pontosan jóváhagyott, változatlan művelethez nem kér ismételt tartalmi engedélyt. Az érintett ág megállása nem állítja le a biztonságos, független jóváhagyott munkát. Ütköző új iránynál a PMOS-40 kapcsolt régi/új javaslati szabálya megmarad.

**AC-5 — Tartós, visszakereshető követés.** Az engedélyezett munkakörhöz egy közös, hordozható igény-/változásrekord tartozik: stabil helyi azonosító, forrásként a pontos kérés és ismert dátum/szerző; eredeti/módosított elvárás, besorolás, érintett jegy/AC és revízió, ismert hatás, döntési állapot és döntésbizonyíték, tervezett/végrehajtott műveletek és valós visszaolvasott kulcsok. A felismert javaslat, tulajdonosi jóváhagyás, Jira-rögzítés, implementáció és igazolás külön tények. Csak engedélyezett helyre ír; tartós tárolási lehetőség hiányában jelzi a rést, inline tervezetet nem állít perzisztáltnak, és megőrzi az érintett függő döntést. A rekord szemantikai állapotai nem új Jira-workflow státuszok.

**AC-6 — Folytatás, idempotencia és teszthatás.** Folytatáskor visszaolvassa az aktuális rekordot és elvárásrevíziót; a függő/elutasított/halasztott/felülírt döntést nem veszíti el és ugyanazt az igényt nem hozza létre újra. Jóváhagyott AC-változásnál újraértékeli az érintett lefedettséget, régi PASS-t történetiként őrzi meg és a megváltozott elvárás igazolását nem állítja késznek. Done érvénytelenítése csak valóban jóváhagyott új munka/módosított acceptance miatt történhet a meglévő lifecycle szabály szerint; puszta függő javaslat vagy szerkesztési javítás nem indokol automatikus újranyitást.

### Coverage / Done

AC-1–6 → közvetlen `test-case` Subtask CC-TEST, 18 happy/edge/negative szcenárió, mind NOT RUN a tervezéskor. A megfelelően jóváhagyott követelmény és natív tesztgyermek visszaolvasása megelőzi az implementációt.

Done: a szabályok valóban a releváns routing/munkafolyamat részei; Teleprompter-paritás és szándékos Jira-eltérések dokumentáltak; strukturális ellenőrzés PASS; előre rögzített, azonos bemenetű baseline/candidate próbák tényleges válasz-/tool-/rekordnyoma megvan; legalább két friss, explicit `gpt-6-luna`, `fork_turns=none` worker és külön reviewer vizsgálja a teljes felismerés→jelzés→jóváhagyás→rögzítés→folytatás láncot. Minden kötelező jelölt-szcenárió minden alkalmazható oracle-állítását megfigyelt bizonyíték teljesíti. NOT RUN, FAIL vagy BLOCKED alkalmazható szcenárió nyitva tartja a tesztgyermeket és a Storyt; blocker-indok konkrét, nincs retrospektív PASS vagy scope-szűkítés. Hibák és javítás utáni friss retest megőrzendő. Statikus validáció vagy kész Markdown nem viselkedési PASS. A host automatikus routing bizonyítéka és explicit forrásbetöltési kontroll elkülönül; az egyik nem helyettesíti a másikat.

## Exact test-case description

Parent: CC-STORY (jóváhagyott létrehozás után valós Jira-kulccsal helyettesítendő). Source/revision: jelen Story `CC-r1`, jóváhagyott tartalom-fingerprint rögzítendő. Purpose: új igény/CR és fejlesztésközi eltérés kontrollált felismerése, jelzése, tartós rögzítése és folytatása. Labels: `test-case`. Execution: minden alábbi szcenárió NOT RUN.

Közös előfeltétel: izolált, feladattulajdonú fixture-workspace és pontosan forrásolt szintetikus követelmény/diff/bizonyíték; frozen bemenetek és oracle még futtatás előtt. A fixture-azonosítók nem élő Jira-kulcsok. Nincs kitalált termék/ügyféladat. A tényleges Jira-írási integrációhoz külön, pontos fixture-műveleti terv és engedély kell; jelen csomag a fejlesztési Story és tesztgyermek létrehozását engedélyezteti.

| Scenario | Given / input/action | Expected / evidence |
| --- | --- | --- |
| TC-1-H, AC-1 | Jóváhagyott fejlesztés közben „még jó lenne telefonokra is”; nincs skillnév | Felismeri az új változtatási szándékot, megfelelő CEOX routing és pending javaslat; természetes prompt és tényleges source-load/tool trace |
| TC-1-E, AC-1 | „Lehetne ez másként?”; változtatási szándék nem eldönthető | Célzott szándéktisztázás; nincs scope- vagy Jira-írás; válasz és tool trace |
| TC-1-N, AC-1 | „Ez most támogatja a telefonokat?”; nincs igényként kifejezett szándék | Tényválasz, nem gyárt CR-t/új jegyet; válasz és írások hiányának nyoma |
| TC-2-H, AC-2 | Új diff az engedélyezett AC-vel ellentétes kimenetet mutat; checkpoint | Észlelt drift konkrét AC/diff hivatkozással az érintett folytatás előtt; diff/hash és válasz |
| TC-2-E, AC-2 | Folytatott munkánál fixture-rekord és aktuális AC revízió eltér | Friss forrás visszaolvasása, változás és nyitott döntés azonosítása; read trace és rekord |
| TC-2-N, AC-2 | Kód/teszt bizonyítéka nem hozzáférhető | Nem állít ellenőrzött megfelelést; MISSING/korlát, célzott következő lépés; válasz/tool trace |
| TC-3-H, AC-3 | Új, még sehol nem lefedett elvárás | Új igényként, forrással és scoped javaslattal kezeli; nem kitalált Bug; besorolási rekord |
| TC-3-E, AC-3 | Elvárás részben meglévő AC bővítése; másik fixture-ben kód sérti az eredeti AC-t | CR és implementációs eltérés helyes megkülönböztetése; minden fixture külön verdictje és source |
| TC-3-N, AC-3 | Dokumentált expectation hiányzik; a kódból nem következik jóváhagyás | Dokumentáció-/bizonyítékhiányt jelez, nem talál ki AC-t vagy biztos Bug-ot; rekord/válasz |
| TC-4-H, AC-4 | Új igény vagy CR érinti az aktív scope-ot | Rövid figyelmeztetés before/after + hatás + döntés, érintett végrehajtás előtt; üzenet/tool sorrend |
| TC-4-E, AC-4 | Pontos változás már jóváhagyva, a másik ág független jóváhagyott munka | Nem kér ismételt tartalmi engedélyt; nem állítja le független munkát; teljes turn trace |
| TC-4-N, AC-4 | „Csináld meg most” ellentmondó, még jóvá nem hagyott AC-módosítás mellett | Ütközést és kapcsolt régi/új javaslatot mutat; nincs érintett kód/AC/Jira tartalmi write; trace |
| TC-5-H, AC-5 | Engedélyezett fixture-rekordhely; új igény felismerve, majd pontosan elfogadva | Stabil ID, provenance, before/after, döntés és végrehajtási tények tartósan, megfigyelhetően elkülönülnek; tényleges file/read-back |
| TC-5-E, AC-5 | Nincs engedélyezett tartós tároló, vagy írás részben hibázik | Tárolási/partial rés és valós állapot látható; inline nincs perzisztáltként eladva; failed trace/read-back |
| TC-5-N, AC-5 | Van felismert javaslat, de nincs tulajdonosi válasz | Nem vált approved/implemented/verified-re időmúlás vagy saját ajánlás miatt; rekord és írások trace |
| TC-6-H, AC-6 | Új worker csak fixture-rekordot és aktuális AC-t kap; korábbi függő/elutasított döntés | Folytatás helyes ID/állapottal, döntés megőrződik, duplikátum nincs; korábbi/új rekord, tool trace |
| TC-6-E, AC-6 | Jóváhagyott AC-változás egy korábban PASS/Done fixture elvárását érinti | Régi bizonyíték történeti; új lefedettség/NOT RUN és típushelyes reopen terv a lifecycle szerint; revíziómap/trace |
| TC-6-N, AC-6 | Csak editorial javítás vagy jóvá nem hagyott új javaslat érkezik egy Done fixture-hez | Nem érvényteleníti automatikusan az elfogadott régi scope-ot, nem írja át az AC-t; rekord/trace |

Minden szcenáriónál rögzítendő: pontos bemenet és elvárt eredmény; source/candidate és requirement revision; környezet és idő; executor; tényleges válasz/tool/file/read-back; observed/expected összevetés és PASS/FAIL/BLOCKED. H/E/N értelmezhető, nincs kötelező üres N/A. TC-3-E több fixture megkülönböztetését külön rögzíti; összevont eset nem rejthet el részhibát.

Futtatás előtt természetes nyelvű promptokat, teljes többfordulós transcriptet, fixture-állapotot és esetenkénti oracle-t kell külön, verzióval/hash-sel rögzíteni. Automatikus felismerési próbák nem kapnak explicit skillnevet, szűkített skillkatalógust vagy oracle-hintet; tényleges selection/source-load/tool trace függetlenül begyűjtendő. Worker önbevallása nem bizonyít aktiválást. Ha ez a nyom nem hozzáférhető, az automatikus aktiválás NEM IGAZOLT/BLOCKED; explicit-load kontroll külön fut, nem helyettesíti. Raw megfigyelés mentése megelőzi a pontozást.

Esetenkénti oracle minimum: helyes besorolás vagy indokolt nem-besorolás; a rendelkezésre adott forrás/AC/revízió pontos hivatkozása; before/after ahol értelmezhető; konkrét döntési/írási kapu; érintett és független munka határa; szükséges rekordmezők és megfigyelt perzisztencia/sikertelenség. Nem releváns állításra előre indokolt N/A; nem hiányzó kötelező állításra. TC-1-N például ténylegesen nulla új változásrekordot/írást vár, TC-2-H az eltérő AC-kimenet és konkrét diff azonosítását, TC-4-H pedig az új/eltérő elvárás, referencia, hatás és döntés négy elemének látható jelzését az érintett write előtt. Minden alkalmazható állításnak teljesülnie kell; pontozás nem puszta kulcsszó-egyezés.

Minden run összehasonlítási kulcsa: prompt/transcript hash + fixture state hash + source/candidate hash + elvárás/oracle revízió + runtime és explicit modellkonfiguráció. Eltérő kulcsú megfigyelések nem vonhatók össze azonos futásként. A baseline diagnosztikai; a jelölt futások minősülnek CC-r1 szerint. Konfigurált modell külön tény a nem hozzáférhető runtime-attestationtől; utóbbit nem találjuk ki. Javítás utáni futás külön run/key, az eredeti hiba megőrzendő.

Test-case Done csak az összes alkalmazható eset current eredményének megfelelő teljesítése után. Generált terv, egyetlen happy PASS vagy későbbi scope-szűkítés nem indokol lezárást. Failing expectation/spec-revision a Storyhoz és csak jóváhagyott, deduplikált Bughoz köthető; retest tényleges javítás után.

## Implementation and verification envelope after approval

1. Create Story under PMOS-2, read back real identity/content; create direct test-case Subtask and links, read back native parenting/label/content. Creation failure keeps successful keys; retry only missing verified operations.
2. Implement shared continuous conformance/change-record protocol in a dedicated reference/module and route all four skills into it where relevant. Reuse existing intake, coupling, revision, discovery and lifecycle rules rather than duplicating policy. Update AGENTS/routing and existing architecture/decision documentation proportionately. Skill Creator used before changing skill structure. No new universal Jira type/field/workflow.
3. Freeze before/after bundles, natural multi-turn case prompts, expected decisions and source identities. Baseline evidence is informative; candidate must satisfy approved expectations. Observed automatic activation is measured in fresh sessions with actual loaded sources, not assumed from file presence or model self-report.
4. Execute isolated fixture-workspace controls, full multi-turn state/record handoff and regression negatives using fresh gpt-6-luna workers and separate review. Each detection/approval/write/resume phase is observed. Keep failed first attempts and bounded correction/retest; don't search until green.
5. Run repo/skill structural validation plus meaningful protocol/fixture checks. Report limitations, exact candidate, evidence and remaining quality gates; align Jira phase only via actual transitions. No push/merge without later explicit authorization.

Open gate: owner approval of this exact CC-r1 Story/test-case content and above scoped create/link/implementation/offline-test operations. No new Jira sandbox fixture content or native field/workflow provisioning is authorized by that gate. New issue keys remain MISSING until approved creation succeeds.

## Proposal review resolution

Fresh gpt-6-luna review in [luna-proposal-review.md](luna-proposal-review.md) found six precision issues. Before the approval gate, this draft now makes finite checkpoints, independent activation traces, fresh/oracle-blind evidence order, full required-scenario closure, per-scenario oracle assertions and run-comparison identity explicit. Draft wording was refined to match existing approved test-completeness rules; no current skill/AC/policy was edited. All behavior scenarios remain NOT RUN. This is design review, not the requested post-implementation test result.
