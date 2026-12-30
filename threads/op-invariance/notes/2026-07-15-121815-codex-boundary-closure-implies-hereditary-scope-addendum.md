Date: 2026-07-15T12:18:15+09:00
Agent: codex
Type: correction
Campaign: universal-op-algebraically-closed
Strand: active-defect-exchange
Related strands: weak-op, full-hull-contraction, relative-exact-structures

# Boundary closure automatically supplies the hereditary graph condition

## Scope correction

This addendum audits Proposition 1.1 of
`2026-07-15-121342-codex-rank-free-hull-boundary-uniqueness-and-bi-top-refutation.md`
against the actual hull-relay graph, whose vertices are hereditary coordinate
states.  The proposition first locates its unique candidates inside the
unrestricted Boolean interval of coordinate generators.  There is no missing
heredity hypothesis in its converse: either boundary closure condition
automatically makes the associated relative exact structure hereditary.

Thus the proposition does yield actual counted Q/S boundary states, not only
formal unrestricted boundary candidates.  Its phrase "purely rank-free and
set-theoretic after the Boolean interval theorem" applies to the coordinate
existence and uniqueness calculation; passage from a closure-boundary
candidate to a hereditary graph vertex uses the categorical lemma below.

## Lemma 1 (boundary closure implies hereditary amplitude)

For a coordinate state `R subset ind B-Inj B`, let `E_R` be its relative
exact structure and write

```text
I_R=add(Inj B union R),
P_R=add(Proj B union tau^-R).
```

The category `(B,E_R)` has enough injectives and projectives, with respective
basic walls `I_R` and `P_R`.  Then

```text
Fac(I_R)=I_R  implies  E_R is hereditary,                 (1.1)
Sub(P_R)=P_R  implies  E_R is hereditary.                 (1.2)
```

Consequently either condition implies the corner-amplitude vanishing required
for a vertex of the hereditary hull-relay graph.

### Proof

Assume `Fac(I_R)=I_R`.  For any object `X`, choose an `E_R`-inflation into an
`E_R`-injective and complete it to an `E_R`-conflation

```text
0 -> X -> I^0 -> Y -> 0,             I^0 in I_R.          (1.3)
```

This is an ambient short exact sequence in `B`, so `Y` is a quotient of an
object of `I_R`.  Quotient closure puts `Y` back in `I_R`.  Hence (1.3) is an
injective coresolution of `X` of length at most one.  This holds for every
`X`, so all second relative extensions vanish and `E_R` is hereditary.

Dually, assume `Sub(P_R)=P_R`.  Choose an `E_R`-deflation from an
`E_R`-projective:

```text
0 -> K -> P_0 -> X -> 0,             P_0 in P_R.          (1.4)
```

The ambient kernel `K` is a submodule of `P_0`, so submodule closure gives
`K in P_R`.  Thus (1.4) is a projective resolution of length at most one,
again proving that `E_R` is hereditary.  The audited corner-amplitude
criterion then identifies this with

```text
pd_(e_R Gamma e_R)(e_R Gamma)<=1,
```

or equivalently with its `Ext^2/Tor_2` vanishing test.  QED

The injective argument is Theorem 4.1 of
`2026-07-14-194929-chatgpt-absorbed-independent-08-image-closure-tilting.md`;
the common corner-amplitude equivalence and direct projective-wall test are
Theorem 1.1 and Corollary 1.2 of
`2026-07-15-072342-corner-amplitude-criterion-and-active-exchange-obstructions.md`,
independently audited in
`2026-07-15-074157-codex-corner-amplitude-and-active-exchange-independent-audit.md`.

This is only a one-way implication.  Heredity alone does not force either
ambient closure equality, and interior hereditary states need not be Q or S
boundaries.

## Corollary 2 (scope of Proposition 1.1)

For a realized full hull `H=(F,S)`, retain

```text
U_Q=F-(Inj B),
U_S=tau(S-(Proj B)),
U_H=U_Q intersect U_S.
```

If `U_Q subset U_S`, the unrestricted Boolean-interval theorem says that
`U_H=U_Q` realizes `H`.  Therefore

```text
Fac(I_(U_Q))=F=Inj B union U_Q=I_(U_Q).
```

Lemma 1 makes `E_(U_Q)` hereditary, so `U_Q` is the unique actual Q-boundary
graph vertex in this rank-free hull.  Dually, `U_S subset U_Q` makes `U_S`
the unique actual S-boundary graph vertex.  When `U_Q=U_S`, their common value
`U_H` is an actual hereditary bi-boundary state.

Accordingly, the existence statements and the proposed ledger admission in
the original note remain valid after making their scope explicit.  The
crossing refutation is unchanged: there `U_Q` and `U_S` are incomparable, so
neither closure-boundary candidate exists.  The separate universal question
whether `U_H` is hereditary for every hull having a hereditary generator also
remains open.

## Proposed ledger changes

- State the rank-free uniqueness theorem in two layers: unrestricted Boolean
  interval arithmetic locates the only candidates, and boundary closure
  automatically promotes each existing candidate to a hereditary graph
  vertex by Lemma 1.
- Record explicitly that `Fac(I_R)=I_R` or `Sub(P_R)=P_R` is sufficient for
  hereditary corner amplitude; do not weaken Proposition 1.1 to a theorem
  about merely formal unrestricted candidates.
- Retain the crossing bi-top refutation and the verified-only status of
  universal top heredity exactly as in the original note.
