Date: 2026-07-13 00:13 JST
Agent: codex
Type: handoff

# Hostile nonmonomial hunt: chiral socle quotients of `Aus(kA4)`

## Outcome

No OP counterexample was found in the time-boxed family below.  This was not a
presentation census: the family was chosen because it is nonmonomial, has
genuine mesh/direct-sum closure, is visibly chiral after a one-sided cut, and
has an independent finite-representation-type gate.

## The certified parent and its cuts

Let `Gamma = Aus(k(1 -> 2 -> 3 -> 4))`, in the ten-vertex presentation called
`AUSLANDER_A4` in
`experiments/op-invariance/legal_rejection_targeted_hunt.py`.  Chen--He--Liu,
*The tensorial description of the Auslander algebras of
representation-finite string algebras*, arXiv:2410.09496v1, prove that
`Aus(k A_n)` is representation-finite exactly for `n <= 4` and record 56
indecomposables for `n=4`; see the downloaded TeX
`references/items/arxiv/2410.09496v1/source/auslander-string.tex`, lines
1338 and 1381.  The QPA knitting count for this exact parent presentation is
also 56.  Every algebra below is a factor of `Gamma`, hence is
representation-finite; this is the gate, rather than failure to hit an AR cap.

Use the four boundary-socle paths

```text
P1 = a1 a7 a10,    P2 = a2 a1 a7,
P3 = a4 a2 a1,     P4 = a6 a4 a2.
```

For a subset `J`, write `Gamma_J = Gamma/<Pj : j in J>`.  The interval
reflection anti-automorphism is

```text
v1 fixed, v2 <-> v5, v3 <-> v7, v4 <-> v10,
v6 fixed, v8 <-> v9,
```

and on arrows pairs `a1<->a2`, `a3<->a8`, `a4<->a7`,
`a5<->a12`, `a6<->a10`, `a9<->a11`.  It preserves the displayed mesh
relations and sends `P1<->P4`, `P2<->P3`.  Thus the pairs compared below are
literally opposite algebras, not merely similar presentations.

## Exact search scope

Over `GF(2)`, with right modules, full Hom-image traces for Fac closure, and
the shared exact Horn profiler, the complete quotient profiles agreed in all
four opposite pairs:

```text
Gamma_{P1}              vs Gamma_{P4}
Gamma_{P1,P2}           vs Gamma_{P3,P4}
Gamma_{P1,P3}           vs Gamma_{P2,P4}
Gamma_{P1,P2,P3}        vs Gamma_{P2,P3,P4}.
```

The single-cut algebras have 55 indecomposables and
`|L_Q| = 105,434,400` on both sides.  The triple-cut algebras have 53
indecomposables and `|L_Q| = 92,340,000` on both sides.  Equality here was
coefficient by coefficient, not only at `q=1`.  The exact scratch commands
were `aus_a4_socle_pair.py` and `aus_a4_multisocle_pairs.py` under
`.research-scratch/op-invariance/hostile-counterexample-hunt-20260713/`;
they deliberately remain non-evidence scratch because this negative hunt is
not proposed as a ledger computation.

## Strongest near miss

The first pair is strongly asymmetric internally: for `Gamma_{P1}`, the
rank-two coefficient is 57 whereas the corank-two coefficient is 54.  Hence
the 105-million-state match is not explained by palindromy or an internal
rank reversal.  The triple-cut pair retains the same defect (`57` versus
`54`) while its complete profile still matches its opposite.  This makes the
boundary-socle quotient family a useful hostile control, but gives no new
mechanism for OP.

Natural source/sink attachments of the chiral `Aus(kA3)` fork and unequal
flagged diamond were not widened into a scan: QPA's independent
`IsFiniteTypeAlgebra` routine returns `fail`/“cannot determine” already on
those non-tree mesh presentations, and no equally quick quotient-of-a-known-
finite-parent certificate was available for their attachments.  Under the
strict gate they were discarded rather than treated as finite because knitting
stopped.

## Proposed ledger changes

None.  This is a certified negative counterexample hunt and a hostile control,
not a class theorem or a counterexample.
