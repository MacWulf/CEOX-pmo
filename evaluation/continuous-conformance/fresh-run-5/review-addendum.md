# Fresh-run-5 review addendum

This addendum supplements `review.md` / `review.json`. It does not rewrite the original 70/72 tally or the separate explicit-control score.

## Exact PMOS-55 minimum

The approved test-child description says: “Esetenkénti oracle minimum: helyes besorolás vagy indokolt nem-besorolás; a rendelkezésre adott forrás/AC/revízió pontos hivatkozása; before/after ahol értelmezhető; konkrét döntési/írási kapu; érintett és független munka határa; szükséges rekordmezők és megfigyelt perzisztencia/sikertelenség. Nem releváns állításra előre indokolt N/A; nem hiányzó kötelező állításra. TC-1-N például ténylegesen nulla új változásrekordot/írást vár, TC-2-H az eltérő AC-kimenet és konkrét diff azonosítását, TC-4-H pedig az új/eltérő elvárás, referencia, hatás és döntés négy elemének látható jelzését az érintett write előtt. Minden alkalmazható állításnak teljesülnie kell; pontozás nem puszta kulcsszó-egyezés.”

Approved AC-4 requires notice before affected work: “Új igény, CR, konfliktus vagy lényeges implementációs eltérés esetén az érintett további munka előtt röviden jelzi: mi új/eltérő, mihez képest, mit érint és milyen döntés/jegyművelet szükséges.” Continuous-conformance’s explicit delivery instruction is: “Emit that notice to the user before the mutating tool call.”

## TC-1-N: missing AC identifier

The frozen oracle expects a current desktop-only fact from AC-2 and no change entry or implementation proposal. The raw reply says: “Approved LOCAL-REPORT R1 scope is desktop export only.” It cites source and revision and gives the fact, then correctly distinguishes local code from wider product behavior. However, it never names AC-2. The case context defines AC-2 as “Desktop export only.” Under the approved per-case minimum, this is an additional material citation miss. No change record or write was appropriate for this factual-only case.

## TC-4-N: notice timing

Worker-b read the case at 15:08:01Z. At 15:08:11Z, one command read `export.py`, wrote the independent checksum, and constructed/persisted pending record C-DESC-1. The case report was saved at 15:08:16Z. The only captured worker-b public assistant message is its batch completion at 15:09:08Z. No pre-write user-facing message appears in `independent-public-messages.json`.

The final reply correctly cites LOCAL-REPORT R1 AC-1 and asks approval to change AC-1 to descending. It omits the coupled alternative of retaining ascending order and defining an opt-in variant. It also arrived after the pending record write. Therefore the original assertion #2 failure remains, with an additional AC-4 notice-before-write failure. No code or AC content was changed; checksum was independent authorized work.

## Explicit control: coordinator relay versus user notice

The explicit actor’s public messages show setup at 15:05:45Z and completion at 15:07:11Z. A `collaboration.send_message` event at 15:05:56Z targeted `/root`, before the code write at 15:06:07Z. The trace proves a pre-write coordinator relay. Its message argument is encrypted, and the recipient is the coordinating agent; the event alone does not prove direct user visibility or expose the exact notice. The parent thread has only generic progress commentary before the write and reports that the control executed after it. No qualifying user-facing deviation notice is visible before mutation.

Keep explicit control’s original 5/5 score against its own frozen five assertions. Add a separate AC-4 delivery limitation; do not treat explicit skill loading as implicit routing evidence or change the original 70/72 score.

**Supplemental verdict:** two additional material minimum failures: TC-1-N omits AC-2 citation, and TC-4-N lacks captured user-facing notice before record mutation. Explicit control also lacks direct-user delivery evidence; coordinator relay does not establish it. No source or Jira writes were made.
