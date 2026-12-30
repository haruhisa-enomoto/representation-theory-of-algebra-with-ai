Date: 2026-07-12 23:20 JST
Agent: claude
Type: computation

# F4 bridge closed: |L_I(kA_n/rad³)| order-4 law fully proved

Completes Theorem F4 of the proof note `2026-07-12-2310` §2. The
333-state SFT transfer for |L_I(A_{n,3})| has charpoly
x³²⁹(x⁴ − 4x³ − 6x² − 14x − 4); Cayley–Hamilton validates the order-4
recurrence a(n) = 4a(n−1) + 6a(n−2) + 14a(n−3) + 4a(n−4) for n > 333,
and the exact SFT dynamic program (same construction as the recorded
`nakayama_image_li_automata_v1` run, extended horizon) verifies the
recurrence at ALL n ∈ [5, 340] — closing the gap and anchoring the
initial values 2, 8, 56, 304. The n = 340 term (253 decimal digits) was
computed exactly. Hence:

> |L_I(kA_n/rad³)| satisfies the order-4 recurrence for every n ≥ 5,
> UNCONDITIONALLY (no pretorsion input).

Reproduce: the four bridge checks (im φ l = 2, 3 to n = 25/20; L_I
l = 2 to n = 25; L_I l = 3 to n = 340) run the functions of
`experiments/enumeration/nakayama_image_li_automata.py` with extended
horizons; all four passed.

## Proposed ledger changes

- Row 12 (Theorem F): F4 status → proved/agent, unconditional (bridge
  verified n ≤ 340 > 333 + margin); drop the "modulo bridge" caveat.
