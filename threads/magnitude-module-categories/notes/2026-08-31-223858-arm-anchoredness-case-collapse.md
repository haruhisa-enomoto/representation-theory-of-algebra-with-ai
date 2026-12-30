# Arm-charge anchoredness: the case collapse

Date: 2026-08-31T22:38:58+09:00

Agent: Claude (Fable 5)

## Scope and status

This note continues the attack on `(NS)` (Claim 89): the cokernel `C`
of a monic lower arm `b_3: B_3 -> X` of a three-middle mesh never has a
monochromatic attached mesh.  The four sub-cases of the reduction note
collapse to two sharply constrained configurations.  Everything here is
`proved/agent`; the notation is that of
[`2026-08-31-222539-per-mesh-leak-bound-reduction.md`](2026-08-31-222539-per-mesh-leak-bound-reduction.md):
`eps: 0 -> A -> B_1 + B_2 + B_3 -> X -> 0` almost split, `b_3` monic,
`C = coker(b_3) = X / B_3` simple, `a_1, a_2` epic, and, for
contradiction, `delta: 0 -> tau C -> D_1 + ... + D_{alpha_C} -> C -> 0`
almost split with all component maps epic, `alpha_C in {2, 3}`,
`zeta: 0 -> B_3 -> X -> C -> 0` the arm sequence, `q: X -> C`.

WITHDRAWN IN PART (2026-08-31, late evening): Proposition 1's proof
uses the kernel-side "V.5.6 dichotomy" on a non-almost-split
sequence; that dichotomy is false (see
[`2026-08-31-235613-false-dichotomy-withdrawal.md`](2026-08-31-235613-false-dichotomy-withdrawal.md)),
so Proposition 1 and everything conditioned on it revert to open.
The dichotomy-free parts (Claim 56 sequences, length pincers) stand.

## 1. Case (ii) collapses to an irreducible port

**Proposition 1.**  If some arm `d_l` of `delta` satisfies
`q = d_l v_l`, then `D_l ~ X`, the arm sequence of `d_l` is isomorphic
to `zeta`, and `q` is itself irreducible.

*Proof.*  Write `R_l = ker(d_l)`; it is indecomposable by Claim 31.
Since `d_l v_l b_3 = q b_3 = 0`, the map `v_l` restricts to
`v: B_3 -> R_l`, and `(v, v_l, id_C)` is a map of short exact sequences
from `zeta` to the arm sequence, so the arm sequence is the pushout
`v_* zeta`.

Apply the kernel-side dichotomy of the irreducible monomorphism `b_3`
(Auslander--Reiten--Smalo V.5.6) to `v`: either `v = u b_3` for some
`u: X -> R_l`, or `b_3 = w v` for some `w: R_l -> X`.

In the first case `v_* zeta = u_*((b_3)_* zeta)`.  But `(b_3)_* zeta =
0`: in the long exact sequence of `zeta` under `Hom(C, -)`, the class
`[zeta]` is the image of `id_C` under the connecting map, and the
composition of consecutive maps `(b_3)_* circ partial` vanishes.  So
the arm sequence splits, making `d_l` an isomorphism — impossible for
an irreducible map.

In the second case `b_3 = w v` with `b_3` irreducible, so `v` is a
split monomorphism or `w` is a split epimorphism.  If `w` is a split
epimorphism onto the indecomposable `X` then, `R_l` being
indecomposable, `w` is an isomorphism and `v = w^(-1) b_3`; the pushout
`v_* zeta` is then again `(b_3)_* zeta` transported by an isomorphism,
and splits: the same contradiction.  So `v` is a split monomorphism
into the indecomposable `R_l`, hence an isomorphism `B_3 ~ R_l`, and
the arm sequence is isomorphic to `zeta`.  In particular `D_l ~ X` and
`d_l` corresponds to `q`, which is therefore irreducible.  ∎

Together with the all-lift analysis of the reduction note, `(NS)` now
has exactly two remaining configurations:

- **Case I:** `q` is irreducible — `X` is a middle of `delta` and
  `zeta` is one of its arm sequences;
- **Case II:** every arm lifts: `d_l = q t_l` with every `t_l`
  noninvertible and `q` not irreducible, forcing the rigidity of
  Proposition 7 there.

## 2. Case I: the nonsimple kernel dies

**Proposition 2.**  In Case I, `B_3` is simple, and consequently
`length(X) = 2` with socle `B_3` and top `C`.

*Proof.*  `B_3` is noninjective (a monomorphism out of an injective
splits) and nonprojective is not needed.  Suppose `B_3` nonsimple.
Since `B_3 = ker(q)` with `q` an irreducible epimorphism, Claim 31
makes the almost-split sequence starting at `B_3` one-middle.  Its
unique middle is the target of the unique arrow out of `B_3`, which is
`X` via `b_3`.  So `0 -> B_3 -> X -> tau^(-1)B_3 -> 0` is that
almost-split sequence and `C ~ tau^(-1)B_3`, i.e. `B_3 ~ tau C`.  But
every irreducible map out of `tau C` is epic (the upper arms of the
monochromatic `delta`), while `b_3` is monic: contradiction.  So `B_3`
is simple and `length(X) = length(B_3) + 1 = 2`; a length-two
indecomposable is uniserial, with socle `b_3(B_3)` and top `C`.  ∎

In Case I the upper arm of `delta` landing on `X` is an irreducible
epimorphism `tau C -> X`, so `tau C` is a middle of `eps`: after
renumbering, `B_1 ~ tau C` with `b_1` epic; `length(B_1) >= 3`, and by
squarefreeness of middle terms `b_2` is also epic, and `a_3` is epic
onto the simple `B_3`.  All six maps of `eps` except `b_3` are epic.

## 3. Case I: both attached meshes must be three-middle

Write `S = B_3` and let `mu` be the almost-split sequence starting at
`S` (it exists: `S` is noninjective).  Since `S = ker(q)` with `q`
irreducible, Claim 33's dual makes every irreducible map out of `S`
monic and `mu` either one-middle or monochromatic all-monic with two
or three middles.

**Proposition 3.**  `mu` is not one-middle.

*Proof.*  Otherwise its unique middle is `X` (the target of `b_3`),
so `0 -> S -> X -> tau^(-1)S -> 0` is almost split and `C ~
tau^(-1)S`, giving `S ~ tau C ~ B_1`, of length at least three:
contradiction with `S` simple.  ∎

**Proposition 4 (order pincer).**  `mu` has three middles, and
`alpha_C = 3`.

*Proof.*  Since `q` is irreducible, the occurrence `(b_3, q)` is the
minimum of the mono order of `C`: a strictly nearer occurrence would
factor `q` through two noninvertible maps.  Dually, since the kernel
inclusion `b_3` is irreducible, the epi occurrence of charge `S`
carried by `q` is the minimum of the epi order of `S`.

Suppose `mu` had two middles.  It is all-monic, so its opposite arm
pairs are same-kind smoothing pairs (Claim 32), and `b_3` is one of
its upper arms.  By the smoothing direction rule the upper-arm
occurrence of a smoothing is the farther one, so `(b_3, q)` sits
strictly above its partner in the mono order of `C` — contradicting
minimality.  Hence `mu` has three middles.

Suppose `alpha_C = 2`.  Then `delta` is an all-epic two-middle mesh
with `q` as one of its lower arms, and its opposite pairs are epi
smoothing pairs with shared kernel charge: exactness gives `ker(e_2) ~
ker(d_1) = S`, where `e_2` is the upper arm opposite `q`.  By the dual
direction rule the lower-arm occurrence of an epi smoothing is the
farther one, so the epi occurrence of `S` carried by `q` is strictly
above its partner — contradicting the dual minimality.  Hence
`alpha_C = 3`.  ∎

## 4. Where (NS) now stands

The failure of `(NS)` is confined to two configurations:

**Case I (doubly monochromatic stack).**  A length-two uniserial `X`
with simple socle `S` and simple top `C`, such that simultaneously:
the mesh ending at `X` has three middles `tau C, B_2, S` with all arms
epic except the socle inclusion; the mesh ending at `C` is all-epic
with three middles including `X`; and the mesh starting at `S` is
all-monic with three middles including `X`.  Both `q` and `b_3` are
irreducible and both are order minima.  Known constraints:
`length(tau C) >= 3`, `length(B_2) >= 3`, `length(tau X) =
length(tau C) + length(B_2) - 1 >= 5`, `X` noninjective and
nonprojective, and Claim 56 at the two monochromatic meshes makes all
their opposite-side charges nonsimple extensions.

**Case II (all-lift).**  Every arm of `delta` lifts through `q` with
noninvertible lifts, `q` is not irreducible, and `B_1 + B_2` is a
direct summand of the middle term of `delta`; for `alpha_C = 2` this
forces `B_1 + B_2 ~ D_1 + D_2`, `length(A) = length(tau C)` with `A`
not isomorphic to `tau C`, and doubled `C`-multiplicity in each
`top B_r`.

A micro-probe over the 29 + 102 five- and six-point incidence algebras
finds that the attached mesh of every monic-lower-arm cokernel of
every three-middle mesh is one-middle without exception (all 963 arm
instances, simple and nonsimple charges alike), so both surviving
configurations are vacuous in the exact scope, as `(NS)` predicts.

## 5. The orbit-geometry lever on Case I

In Case I all three meshes ending at `X`, at `C`, and at `tau^(-1)S`
have three middles.  The middles of `delta` are nonprojective (an
irreducible epimorphism cannot land in a projective) and the middles
of `mu` are noninjective (an irreducible monomorphism cannot leave an
injective), while `X` is neither.  In the stable quiver `Z Delta / G`
of Riedtmann's theorem, a vertex whose full mesh survives has the
degree of its tree vertex, and a Dynkin tree has at most one vertex of
degree three; moreover `X` has arrows to both `C` and `tau^(-1)S`,
which are nonisomorphic (`length 1` against `length >= 5`).  If the
stable meshes of `C` and `tau^(-1)S` are full, both lie on the unique
branch orbit and `X` has two arrows into one orbit — impossible over
an unfolded tree, since a tree vertex carries at most one edge toward
any other vertex.  Two gaps keep this from closing Case I: a middle
`D_l` of `delta` may be injective and a middle `W_j` of `mu`
projective, deflating the stable degrees; and an admissible group `G`
containing a diagram automorphism folds distinct tips of `D_4` (or the
two fork tips of `D_n`, or the arms of `E_6`) into one orbit, so two
arrows from the branch vertex into a folded tip orbit are not by
themselves absurd.  Closing Case I along this route means classifying
which folded `Z Delta / G` admit the full local configuration — three
stacked three-middle meshes around a length-two branch module with
simple socle and top on tip orbits — and killing each Dynkin type.

## Canonical implications

- Update Claim 89: `(NS)`'s open content is exactly Case I (the
  doubly monochromatic stack around a length-two module) and Case II
  (all-lift); the projective/injective side conditions and the `C`
  injective sub-case are no longer needed.
- The next lever on Case I is Section 5's orbit geometry (close the
  injective-middle and folding gaps, then kill each Dynkin type), and
  on Case II the doubled-top rigidity against Claim 30's terminal
  axioms.
