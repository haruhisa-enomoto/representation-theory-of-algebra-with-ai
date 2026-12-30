# Mandatory terminal controls are removed by global toggles

Date: 2026-07-15T17:36:45+09:00

Command: `uv run python experiments/op-invariance/terminal_mandatory_controls_exclusion.py`

Conventions: right modules; exact split AR meshes; projective wall is the complement of dom(tau); terminal charge is (-1)^(packet size + sink-SCC count); a source toggle pairs every wall-terminal packet with opposite charge.

This is a mechanism-guided gate on the four mandatory controls, not a census.

| control | Q mechanism | S mechanism | terminal-wall residue |
|---|---|---|---|
| crossing | graph sources `3,4` | graph sources `6,7` | empty |
| hereditary D4 | graph sources `1,2,3` | graph source `4` | empty |
| hereditary D5 | acyclic-source theorem | acyclic-source theorem | empty |
| loop_two_exits | global wall toggles `1,2` | global wall toggles `4,5` | empty |

The crossing and D4 source rows satisfy exact translation incidence, are acyclic, and have every graph source and its successors on the projective wall. The stored D4 Q wall-terminal family was also checked directly under all three displayed source toggles (96/96 vertices each); its stored S terminal family is empty.

The loop has `192/8` Q/S wall-terminal terms, no positive raw anchor and no relay. Its recorded full-family coordinates pair every term with opposite charge. Hereditary D5 is covered structurally because hereditary Dynkin AR quivers are directed, and the same source theorem applies after reversal.

Therefore the first surviving wall sector must be AR-cyclic and must lack a global sign-reversing coordinate on at least one shore; these four controls cannot supply it.
