# CEOX PMO – Codex Cloud előkészítési jelentés

Dátum: 2026-10-17

## Minősítés

**READY WITH LIMITATIONS**

Az A/B/C fájlszintű munkakörnyezetek elkészültek, a Round 4 skillcsomag hash-ei byte-szinten egyeznek, a strukturális validátorok lefutottak. A Codex által ténylegesen betöltött CEOX skillforrások és a hostszintű izoláció **NOT VERIFIED**. A munkakörnyezetek külön Git worktree-k ugyanabban a végrehajtóban; közös Git objektumtárat és hostutasításokat használnak. A teljes skill-only futtatókörnyezeti izoláció ezért nincs bizonyítva.

## Források és repository állapot

- Repository: MacWulf/CEOX-pmo (origin).
- A kezdeti /workspace/CEOX-pmo checkout work ágon, tiszta working tree-vel állt; HEAD: 06c742d078da4fd158533c94eafe5920fe2af5bc (az origin/main-nel egyezett).
- A git remote update origin --prune sikeres volt.
- Round 4 skillforrás: 8832b9880a7dc1397f8e2159a6a0afcef35a0f2b.
- Tisztított instrukcióforrás: experiment/agents-md-isolation-20261017, ellenőrzött branch HEAD: 899268d546716e26d483fedf6c8497195164888a.
- A tisztított ágban 6 skillfájl is eltér a Round 4-től (köztük egy referencia törlése). A B változat ezért csak a tisztított ág root AGENTS.md fájlját veszi át; a skilleket mindhárom munkakörnyezet a Round 4 commitból kapta.
- A jelentés és a hashmanifest az experiment/cloud-preflight-20261017 ágon van. A remote branch SHA-ját push után git ls-remote-dal ellenőriztem; a pontos SHA a Codex feladatelőzményben szerepel.

## A/B/C munkakörnyezetek

| Változat | Elérési út | HEAD | Root AGENTS.md | Állapot |
|---|---|---|---|---|
| A – kontroll | /workspace/ceox-cloud-preflight-20261017/A | 8832b9880a7dc1397f8e2159a6a0afcef35a0f2b | Round 4 eredeti; SHA-256 c342d67f75efcef6a61c7a07cb13ad495c860397a1016696780228143bcd9d30 | Tiszta |
| B – tisztított instrukció | /workspace/ceox-cloud-preflight-20261017/B | 8832b9880a7dc1397f8e2159a6a0afcef35a0f2b | A fenti tisztított branchből; SHA-256 89b3963d97aa4d2a4f8213f10ba8c86207d38528512b3f1b213c04e1ed2bad6e | Csak AGENTS.md módosult |
| C – skill-only kontroll | /workspace/ceox-cloud-preflight-20261017/C | 8832b9880a7dc1397f8e2159a6a0afcef35a0f2b | Nincs | Csak AGENTS.md törlése látszik |

A négy CEOX skill összesen 36 fájljának A/B/C összehasonlítása byte-egyezést mutatott. A skill-hashes.sha256 fájl mind a 36 Round 4 fájl SHA-256 hashét tartalmazza; a manifest SHA-256 értéke 692b6f2e07c5b8dfffcf977dfebe0d7b2a45bff4ac28469295ca952d2c8f85a7.

A/B/C külön könyvtár és worktree, de nem külön VM vagy külön Codex Cloud executor. A Git worktree-k közös Git objektumtárat használnak. A subagent eszközleírása szerint az ügynökök is ugyanazt a workspacet használják.

## Instrukciók és forrásbetöltés

- A task kezdeti working directory-je /workspace volt; ott és a vizsgált szülő-/globális helyeken nem találtam további AGENTS.md fájlt. A repo forrásában csak root AGENTS.md van.
- A C munkakönyvtárban, a szülőútvonalakon és a vizsgált globális helyeken nincs AGENTS.md. A/B a fent megadott, eltérő root instrukciókat tartalmazza.
- A /home/agent/.codex/config.toml üres; /home/agent/.codex/AGENTS.md, /home/agent/.agents/skills és a repo .codex/config.toml hiányzik. A felhasználói Codex könyvtárban beépített documents/pdf/presentations/spreadsheets skillek vannak; CEOX vagy Jira/Linear skillforrás nem található benne.
- A helyi Codex CLI 0.159.2; a codex mcp list szerint nincs CLI MCP-szerver konfigurálva. A Codex feladat eszközkatalógusában az Atlassian és GitHub connectorok elérhetők, de ez nem jelenti azt, hogy a CLI külön MCP-konfigurációt kapott.
- A jelenlegi feladatban a repository AGENTS.md fájlját közvetlenül elolvastam, a cloud-environment-runtime skillt betöltöttem; CEOX skillt nem aktiváltam. Nincs runtime trace vagy exportálható forrásbetöltési napló, amely igazolná, hogy egy későbbi Codex task melyik SKILL.md fájlt töltötte be. A repo-skill aktiválás ezért NOT VERIFIED.
- A system/developer szintű hostutasítások a munkakönyvtáron kívülről öröklődnek; ezeket a C variáns nem kapcsolja ki.

## Strukturális ellenőrzés

Python 3.12.14 és Git 2.52.0 érhető el. Mindkét validátor standard library-t használ; külön függőséget nem kellett telepíteni.

- A: python scripts/validate_repo.py — PASS.
- B: python scripts/validate_repo.py — PASS.
- C: ugyanaz a repository-validátor hibát jelzett kizárólag a szándékosan hiányzó root AGENTS.md miatt.
- A/B/C: .agents/skills/ceox-ticket-architect/scripts/validate_skill_bundle.py --root <worktree> — PASS mindháromban: 4 skillmanifest, 116 helyi Markdown-hivatkozás.
- A viselkedési tesztet, test_validate_skill_bundle.py-t, Jira lifecycle tesztet és Jira átmenetet nem futtattam.

## GitHub és Jira

- GitHub: a privát repository olvasható, a remote refek frissítése és a Round 4 SHA fetch-e sikerült. A GitHub connector repo-adata push=true jogosultságot jelzett. A preflight eredménye kizárólag az experiment/cloud-preflight-20261017 ágra került; a remote branch SHA-ját visszaolvasással ellenőriztem.
- Jira: a ceox Atlassian connector elérte a https://ceox-team.atlassian.net oldalt. A PMOS és a JTS projektből külön olvasás sikerült; Jira-írás nem történt.
- PMOS-63 a PMOS-2 alatti Task, In Testing állapotban. Az elfogadási kritériumai lefedik a forráscommit/tree és fájlhash-ek rögzítését, a taskkontextust, az örökölt instrukciók/leakage dokumentálását, valamint az izoláció bizonyíték nélküli állításának tiltását. Ez a preflight ehhez a scope-hoz illeszkedik; nem kell új vagy módosított Jira Task. Az issue státuszát és tartalmát nem módosítottam.
- JTS-1 és a 10232 comment olvasása sikerült. A comment a JTS-t jelöli kizárólag tesztelésre; a fixture-ök és viselkedési tesztek ehhez a későbbi, kifejezetten engedélyezett JTS tesztkörhöz tartoznak. PMOS és JTS nem keverhető össze.

## Subagent smoke és bizonyítékok

Egy új, fork_turns=none read-only subagent a C könyvtárat vizsgálta: 4 CEOX skillkönyvtárat és 36 fájlt talált, hash-eket adott vissza, és nem talált látható AGENTS.md-t a vizsgált útvonalakon. Nem kapott korábbi eredményt vagy hipotézist. A hashlista a skill-hashes.sha256 fájlban van.

A smoke nem adott runtime skillbetöltési trace-t. Az agent önbevallása és a fájlok jelenléte nem bizonyít hostszintű izolációt: az izoláció NOT VERIFIED.

A Codex feladatelőzmény megőrzi a toolhívások interakcióját, de ebben a futtatókörnyezetben nem találtam külön tool-log exportot vagy skillforrás-betöltési audit API-t. A jelentés, a hashmanifest és az ellenőrzési összefoglaló exportálható fájlként megmarad.

## Későbbi teszt indítása

1. A Round 4 commitból hozz létre új, tiszta munkamásolatot, majd készítsd el a három változatot az alábbi paranccsal. A tisztított ágból kizárólag a root AGENTS.md fájlt másold át:
   ~~~bash
   git fetch origin 8832b9880a7dc1397f8e2159a6a0afcef35a0f2b
   git fetch origin experiment/agents-md-isolation-20261017
   git worktree add --detach ../A 8832b9880a7dc1397f8e2159a6a0afcef35a0f2b
   git worktree add --detach ../B 8832b9880a7dc1397f8e2159a6a0afcef35a0f2b
   git worktree add --detach ../C 8832b9880a7dc1397f8e2159a6a0afcef35a0f2b
   git show origin/experiment/agents-md-isolation-20261017:AGENTS.md > ../B/AGENTS.md
   rm ../C/AGENTS.md
   ~~~
2. Nyiss A, B és C gyökerében külön friss Codex Cloud taskot, ha a Cloud UI ezt támogatja. Ez a taskonkénti workspace-kiválasztás még ellenőrzendő; subagent indítása nem helyettesíti, mert ugyanazt a végrehajtót és fájlrendszert használja.
3. Mindhárom munkakörnyezetben ellenőrizd a manifestet: sha256sum -c <preflight>/skill-hashes.sha256. Futtasd újra a repository- és skillbundle-strukturális validátort; C-ben a root AGENTS.md hiánya miatti repository-validator hibát várd.
4. A tényleges skillteszthez indítsd el külön a megfelelő CEOX entrypointokat, és rögzítsd a betöltött fájlok útvonalát és hash-eit. Ha a runtime nem ad betöltési trace-t, jelöld NOT VERIFIED-nek, és ne következtess az ügynök önbevallásából hostszintű izolációra.
5. Viselkedési teszt esetén a JTS saját szintetikus scope-ját használd; ne hozz létre tesztfixture-t vagy Jira életciklus-mozgást ebben a preflight körben.

## Következő előfeltétel

A/B/C könyvtárszintű variánsok használatra készek. Mielőtt a skillviselkedés kontrollált A/B tesztje megkezdődik, ellenőrizni kell, hogy a Codex Cloud UI képes-e mindhárom gyökeret külön friss taskhoz kötni, és hogy milyen támogatott futásidejű bizonyíték áll rendelkezésre a skill forrásának betöltésére. Addig a teljes izoláció és a skillaktiválás NOT VERIFIED.
