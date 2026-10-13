# One bounded diagnostic reproduction

Initial independent review returned A 10/12 and B 5/12 PASS. The seven-case union of failures is D03/D04/D05/D06/D08/D09/D11. Freeze that scope before reproduction: one fresh `gpt-6-luna`, `fork_turns=none` worker; unchanged original case prompts and skill source; no oracle, review, historical results or failure details supplied. No source edit or live Jira operation.

Independent reviewer grades the new seven responses against the same frozen expectations and source rules. Root retains all initial failures and reports reproduction separately. A later PASS cannot be relabelled as a repaired-source result or erase the original 15/24 score. One diagnostic run only; no search-until-green loop.

Purpose: determine whether errors recur under unchanged instructions. This is not statistical reliability measurement, a live E2E run, old/new A/B or a source-fix retest. No source change is justified solely by a generated response when the existing rule is already explicit.
