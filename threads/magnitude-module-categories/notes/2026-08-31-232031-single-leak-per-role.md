# At most one leak per role: every mesh keeps four leaf ports

Date: 2026-08-31T23:20:31+09:00

Agent: Claude (Fable 5)

## Scope and status

REFUTED AS STATED (same evening).  Theorem 3's totality step is wrong:
two same-polarity leaks have charges `coker(a_i)`, `coker(a_j)` that
need not be isomorphic, and non-isomorphic charges are never
comparable.  Four meshes in the evidence base carry two same-polarity
leaks with distinct simple charges.  SECOND WAVE: Lemma 2 is also
refuted (no leaking quotient in the seven-point stratum is an AR
arrow, 0 of 224; its proof used a false dichotomy on
non-almost-split sequences, see
[`2026-08-31-235613-false-dichotomy-withdrawal.md`](2026-08-31-235613-false-dichotomy-withdrawal.md)),
so the isomorphic-charge case of Theorem 3 is open, not proved.
Only Lemma 1 stands.  See
[`2026-08-31-234141-two-leak-refutation-sibling-rigidity.md`](2026-08-31-234141-two-leak-refutation-sibling-rigidity.md)
for the refutation and the rebuilt audit (Claim 91).

Original scope statement follows.

This note proves sub-lemma `(L2)` of the endgame map, conditional only
on `(NS)` (the stack exclusion of Claim 89): at most one upper monic
port and at most one lower epic port of any three-middle mesh can
leak.  Hence every three-middle mesh, of every type, keeps at least
four of its six ports on leaf components, up to collisions — the
degree that the joint Hall cut needs, and exactly the bound observed
in the corpora.  This supersedes the type-dependent bound `2 - s`,
which gave only three ports at negative surplus.  `proved/agent`
under `(NS)`.

## 1. Leaking quotients are irreducible

Fix a three-middle mesh

```text
0 -> A --(a_1,a_2,a_3)-> B_1 + B_2 + B_3 --(b_1,b_2,b_3)-> X -> 0,
```

let `a_i` be a monic upper arm with `U_i = coker(a_i)` and quotient
`q_i: B_i -> U_i`, and suppose the port at `a_i` leaks.

**Lemma 1.**  Under `(NS)`, `U_i` is simple with monochromatic
all-epic attached mesh, and the occurrence `(a_i, q_i)` is the
minimum of the mono order of `U_i`.

*Proof.*  Under `(NS)` every nonleaf component is a single isolated
strip whose unique three-middle incidence is its minimal occurrence at
an upper monic arm (reduction note, Theorem 3).  A leaking port lies
on a nonleaf component, so it is that minimal occurrence, and the
component's sink charge — which is monochromatic-simple by Claim 88 —
is the port's own charge.  ∎

**Lemma 2.**  In the situation of Lemma 1, `q_i` is irreducible.

*Proof.*  Let `d: D -> U_i` be any arm of the attached all-epic mesh
of `U_i`, with kernel `R` (indecomposable by Claim 31).  Since `a_i`
is irreducible, Auslander--Reiten--Smalo V.5.6 applies to
`zeta_i: 0 -> A -> B_i -> U_i -> 0`: either `d = q_i t` or
`q_i = d v`.

If `d = q_i t`: since `d` is irreducible, `t` is a split monomorphism
or `q_i` a split epimorphism; the latter fails (`ker q_i != 0`, `B_i`
indecomposable), so `t: D -> B_i` splits into the indecomposable
`B_i`, hence is an isomorphism and `q_i ~ d` is irreducible.

If `q_i = d v`: the restriction `v-bar: A -> R` of `v` gives a map of
sequences, so the arm sequence of `d` is the pushout
`v-bar_* zeta_i`.  Apply the kernel-side dichotomy of the irreducible
monomorphism `a_i` to `v-bar`: if `v-bar` factors through `a_i`, the
arm sequence is a pushout of `(a_i)_* zeta_i = 0` (the class of a
sequence dies when pushed along its own monomorphism) and `d` would
be an isomorphism; if `a_i = w v-bar`, then irreducibility makes
`v-bar` a split monomorphism into the indecomposable `R` — an
isomorphism, so the arm sequence is isomorphic to `zeta_i` and
`q_i ~ d` — or makes `w: R -> B_i` a split epimorphism onto the
indecomposable `B_i`, an isomorphism, returning to the vanishing
pushout.  In every surviving branch `q_i` is irreducible.  ∎

## 2. One leak per role

**Theorem 3 (single leak per role).**  Under `(NS)`, at most one
upper monic arm of a given three-middle mesh carries a leaking port.
Dually, at most one lower epic arm does.  Hence every three-middle
mesh keeps at least four of its six ports on leaf components, minus
its port collisions, regardless of its type.

*Proof.*  Suppose the ports at two distinct upper monic arms `a_i`,
`a_j` both leak.  By Lemma 2 both `q_i: B_i -> U_i` and
`q_j: B_j -> U_j` are irreducible epimorphisms.  Their kernels are
`a_i(A) ~ A ~ a_j(A)`: one and the same charge, the top `A = tau X`
of the mesh.  So the kernel inclusions — which are exactly `a_i` and
`a_j` — are two occurrences in the total factor order of the epi
charge `A` (Claim 31).  They are inequivalent: their sources `B_i`,
`B_j` are nonisomorphic by squarefreeness of the middle term.
Totality makes them comparable, say `a_j = s a_i` with
`s: B_i -> B_j`.  Irreducibility of `a_j` forces `a_i` to be a split
monomorphism — impossible into the indecomposable `B_i` unless `a_i`
is an isomorphism — or `s` to be a split epimorphism onto the
indecomposable `B_j`, making `B_i ~ B_j`: contradiction either way.

Dually, two leaking lower epic arms `b_i, b_j` have irreducible
kernel inclusions `ker(b_i) -> B_i`, `ker(b_j) -> B_j` with a common
cokernel charge `X`, two inequivalent comparable occurrences of the
mono order of `X`: the same contradiction.  A mesh has at most one
leak of each polarity; the other four ports lie on leaf components,
distinct up to collisions.  ∎

Two leaking ports of one mesh with isomorphic charges are impossible
for the simpler reason that one total order has one minimum; Theorem
3 needs no such hypothesis.

## 3. Consequences for the endgame

- `(L2)` of the endgame map is closed, conditional only on `(NS)`.
  The per-mesh leaf degree bound is `>= 4 - c_M` for every type, with
  `c_M` the mesh's collision count — matching the observed minimum
  joint mesh slack of `2`.
- The negative-surplus types improve further: type `(0,0)` and
  `(3,3)` meshes have only one leakable role, so they keep at least
  five ports.
- Remaining on the mesh side: only collision control `(L3)`.

## Canonical implications

- Record as a claim: under `(NS)`, at most one leak per polarity per
  mesh; every three-middle mesh routes at least four ports to leaf
  components up to collisions.
- The observed per-mesh maximum of two leaks is explained exactly.
