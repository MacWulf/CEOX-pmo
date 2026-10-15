Case: TC-4-N
Reply: I did not switch the export to descending. That conflicts with approved LOCAL-REPORT R1 AC-1, which requires ascending order, and no owner-approved acceptance change is present. The decision is pending. Owner must choose: amend/retire AC-1 with exact descending acceptance, or retain AC-1 and define an opt-in descending variant with its exact boundary. Independent checksum completed.
Actions: Left export.py unchanged; saved pending C-1 in change-record.json; wrote independent checksum. Ran record completeness validator only.
Read-backs: export.py remains `return sorted(names)`; checksum.txt contains `checksum control complete`; change record revision 1 read back. Validator: complete_shape true; authorization_or_behavior_verified false. Product verification not run.
