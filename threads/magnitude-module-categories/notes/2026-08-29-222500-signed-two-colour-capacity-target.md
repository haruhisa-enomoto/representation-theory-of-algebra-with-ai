# Signed two-colour capacity target

Date: 2026-08-29T22:25:00+09:00
Agent: Codex (GPT-5.6)

## Scope

Continue in Claim 30's terminal representation-finite category.  This note
isolates a signed capacity statement which is sufficient for the terminal
magnitude inequality and survives the boundary-transpose counterexample of
Claim 35.  **Status correction (2026-08-29T23:28:46+09:00): the proposal is
refuted.**  Claim 37 gives a terminal algebraically closed counterexample to
boundary normalization, and its exact finite-field AR profiles also violate
the stronger numerical inequality and local signed supply.  The corrected
two-sided Hall target is recorded in
[`2026-08-29-232846-boundary-normalization-counterexample-and-hall-pivot.md`](2026-08-29-232846-boundary-normalization-counterexample-and-hall-pivot.md).
The remainder of this note preserves the proposed route and its earlier
diagnostic evidence for provenance.

For an irreducible arm `a`, define its normalized label by

```text
lambda(a)=coker(a)                 if a is mono,
lambda(a)=tau^(-1)ker(a)          if a is epi.
```

Let `A_1` be the set of labels at one-arm meshes.  Retain the two boundary
sets of Claim 33:

```text
B_P = projective-end mono-cokernel labels,
B_I = injective-start normalized epi-kernel labels.
```

A signed occurrence `(mono,L)` is usable when `L in A_1` and `L notin B_P`.
A signed occurrence `(epi,L)` is usable when `L in A_1` and `L notin B_I`.

## 1. Exact sufficient theorem

It is enough to prove all three assertions below.

1. **Boundary normalization:** `B_P union B_I` is contained in `A_1`.
2. **One endpoint per sign:** for every `L in A_1`, the usable signed pair
   `(mono,L)` occurs at at most one three-arm mesh, and the usable signed pair
   `(epi,L)` occurs at at most one three-arm mesh.
3. **Local signed supply:** every three-arm mesh contains at least three
   distinct usable signed pairs among its six arm occurrences.

Indeed, assertion 3 gives at least `3E_3` incidences.  Assertions 1--2 bound
them above by

```text
sum_(L in A_1) [(1-1_(L in B_P))+(1-1_(L in B_I))]
  =2E_1-|B_P|-|B_I|
  =2(E_1-ell).
```

Hence

```text
3E_3 <= 2(E_1-ell).                                      (1)
```

If `E_3>0`, `(1)` implies `E_1-ell>=3E_3/2>=E_3`; if `E_3=0` the desired
terminal inequality is immediate.  Thus the three assertions imply
`E_1>=ell+E_3`, which is exactly Claim 30's terminal target.

The two colours are essential.  Claim 35 gives a terminal complex example in
which `B_P` and `B_I` are disjoint, so replacing the two indicators by
membership in one common boundary set is false.

## 2. Why the factor orders point to this formulation

For a fixed one-arm label `L`, there are two separate factor orders.

- Mono occurrences with cokernel `L` are ordered through their quotient maps.
  The one-arm occurrence is one order extremum.  A projective-end occurrence,
  when `L in B_P`, supplies the boundary extremum relevant to this order.
- Epi occurrences with kernel `tau L` are ordered through their kernel
  inclusions.  The one-arm occurrence is one order extremum.  An
  injective-start occurrence, when `L in B_I`, supplies the boundary extremum
  relevant to this order.

Claim 32 proves that a two-arm smoothing is a cover in the appropriate order.
The missing converse is now precise: after excluding the corresponding
boundary extremum, a three-arm occurrence should be able to occupy the other
extremum only once.  Total comparability by itself does not prove this
converse; a gap between consecutive fixed-charge strands remains possible
without an additional module-theoretic argument.

Boundary normalization is also substantive.  Claim 33 allows a simple
exceptional mono label supported at an all-epi mesh and a simple exceptional
epi label supported at an all-mono mesh.  The projective/injective
factorizations in that claim have not been identified with actual boundary
occurrences, and terminality has not yet been proved to eliminate them.

## 3. Exact bounded diagnostics

Two exact diagnostics support the formulation but do not prove it.

1. Among the existing 75-algebra corpus, 20 algebras are already terminal as
   actual module categories.  Adjoining the terminal algebra
   `Pi(A_4)/soc(Pi(A_4))` gives 21 cases, four with three-arm meshes.  In all
   21 cases boundary normalization holds; in each of the four branching cases
   every three-arm mesh has at least three distinct usable labels; and every
   usable label occurs at most once for each sign.
2. An exhaustive enumeration, up to relabelling, of connected
   radical-square-zero algebras on at most four vertices whose separated
   quiver has positive Dynkin form was examined through enumeration case 75.
   Exactly 45 of those cases were already terminal, including 20 with
   three-arm meshes.  The same three assertions held in all 45 cases.  Later
   `E_8`-sized cases were not included because exact QPA charge extraction was
   stopped after becoming disproportionately slow.

These runs used the QPA Python engine at port commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99` over `GF(2)`, with right modules
and the repository path-composition conventions.  They were exploratory
scratch runs, not a durable exhaustive certificate.  In particular, the
field and finite scope prevent promoting any of the three assertions to a
claim.

## 4. Revised Auslander-Gorenstein input

The revised v2 of Klász--Kleinau--Marczinzik--Marquardt proves that a
finite-dimensional algebra is Auslander--Gorenstein exactly when it has the
relevant well-defined Auslander--Reiten/grade bijection.  Its proof also forces
multiplicity one in the last projective term of the minimal projective
resolution of each indecomposable injective.  For acyclic naturally labelled
algebras satisfying their additional property, the Coxeter matrix has the
stated permutation--upper-triangular factorization.

For the Auslander algebra of a representation-finite algebra, this controls
the endpoint permutation: it is compatible with Claim 36's canonical pairing
of boundary ends.  It does not bound the number of indecomposable summands in
the preceding projective term.  Those summands are exactly the middle-term or
three-arm multiplicities which assertions 2--3 must control.  Moreover, the
Coxeter factorization theorem in v2 assumes an acyclic quiver and an additional
coresolution property, while the terminal AR quiver in this campaign may have
oriented cycles.  Thus v2 supplies no implication to any of assertions 1--3.

Checkable source locators:

- Viktória Klász, Markus Kleinau, René Marczinzik, Judith Marquardt,
  *A new characterisation of Auslander-Gorenstein algebras*,
  arXiv:2608.03856v2, source lines 200--245, 440--466, and 544--579 in
  `mainfileversion2.tex`.
- Viktória Klász and René Marczinzik, *A survey on Auslander-Gorenstein
  algebras*, arXiv:2508.19079v1, source lines 628--650 and 1081--1105 in
  `main.tex`.

## Canonical implications

- Assertions 1--3 and `(1)` are no longer active targets.  Boundary
  normalization is refuted under the campaign hypotheses, while `(1)` and
  local signed supply fail in the exact finite-field profile of Claim 37.
- Replace this route by Claim 38's two-sided Hall condition, which targets
  `ell+E_3<=E_1` without the unnecessary signed strengthening.
- Record that the revised Auslander--Gorenstein characterization controls the
  endpoint permutation but not the middle projective multiplicities.
