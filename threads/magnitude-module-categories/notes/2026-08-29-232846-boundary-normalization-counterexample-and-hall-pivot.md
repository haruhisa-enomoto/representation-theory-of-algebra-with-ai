# Boundary-normalization counterexample and two-sided Hall pivot

Date: 2026-08-29T23:28:46+09:00
Agent: Codex (GPT-5.6)

## Scope and status

This note closes the signed two-colour capacity route isolated in the
22:25 note.  Its boundary-normalization assertion is false under the exact
terminal and algebraically closed hypotheses.  The counterexample does not
refute the magnitude conjecture.  It instead identifies a strictly stronger
numerical inequality which the conjecture does not require and replaces it by
an exact two-sided Hall target.

**Status correction (2026-08-30T07:39:29+09:00): the universal endpoint-only
Hall condition proposed here is refuted.** Claim 39 gives a field-independent
terminal six-point incidence algebra whose Hall graph has an isolated orbit
demand. Claim 38's sufficient implication remains correct. The active repair
expands a non-one-arm boundary endpoint through its support mesh; see
[`2026-08-30-073929-exceptional-boundary-hall-obstruction-and-support-expansion.md`](2026-08-30-073929-exceptional-boundary-hall-obstruction-and-support-expansion.md).
The remainder of Section 5 preserves the original proposal and its earlier
diagnostic evidence for provenance.

The field-independent counterexample below is `proved/agent`.  The full AR
profiles and Hall matchings over the seven listed finite fields are
`verified-computationally` at exactly those scopes.

## 1. The algebra

Let `k` be an algebraically closed field and let `A=kQ/I`, where

```text
a1:e->u1,  a2:e->u2,  b1:u1->t,  b2:u2->t,  c:v->t
```

and

```text
I=(a1 b1-a2 b2).
```

Thus `A` is the incidence algebra of the poset

```text
e<u1<t,  e<u2<t,  v<t.
```

Dimension vectors below are ordered as `(e,u1,u2,v,t)` and use right-module
conventions.

## 2. Representation-finiteness and terminality

The indecomposable projectives have dimension vectors

```text
(1,1,1,0,1), (0,1,0,0,1), (0,0,1,0,1),
(0,0,0,1,1), (0,0,0,0,1),
```

and the indecomposable injectives have dimension vectors

```text
(1,0,0,0,0), (1,1,0,0,0), (1,0,1,0,0),
(0,0,0,1,0), (1,1,1,1,1).
```

The two lists are disjoint, so `A` has no projective--injective
indecomposable at all.

The only projective radical which is not zero or simple is

```text
rad P_e=(0,1,1,0,1).
```

It is indecomposable: its two one-dimensional branches meet at the
one-dimensional space at `t`.  Hence every indecomposable projective has a
separated radical, so `A` is simply connected by the separation criterion.

The Tits form is

```text
q_A(x)=x_e^2+x_u1^2+x_u2^2+x_v^2+x_t^2
       -x_e x_u1-x_e x_u2-x_u1 x_t-x_u2 x_t-x_v x_t
       +x_e x_t.
```

Twice its symmetric matrix, in the displayed vertex order, is

```text
[ 2 -1 -1  0  1 ]
[-1  2  0  0 -1 ]
[-1  0  2  0 -1 ]
[ 0  0  0  2 -1 ]
[ 1 -1 -1 -1  2 ].
```

Its leading principal minors are `2,3,4,8,4`.  Sylvester's criterion makes
the form positive definite, hence weakly positive.  The simply connected
Tits criterion therefore makes `A` representation-finite.  A checkable
source for the separation and Tits criteria is Qi Wang,
*On tau-tilting finite simply connected algebras*, arXiv:1910.01937v4,
source lines 184--190 and 221--235 of `simply-connected-alg-final.tex`.

Thus `A` belongs to Claim 30's terminal category.

## 3. A projective-boundary label with two arms

The inclusion

```text
rad P_e -> P_e
```

is irreducible because `rad P_e` is indecomposable and the radical inclusion
is the minimal right almost-split morphism ending at the indecomposable
projective `P_e`.  Its cokernel is the simple `S_e`.  Consequently

```text
S_e in B_P.
```

It remains to calculate the number of middle summands in the almost-split
sequence ending at `S_e`.  Let `U_i` have one-dimensional spaces at `e` and
`u_i`, with `a_i` the identity and all other spaces zero, and let `T` have
one-dimensional spaces at `e,u1,u2`, with both `a_i` identities.  There is an
exact sequence

```text
0 -> T -> U_1 direct_sum U_2 -> S_e -> 0,                 (1)
```

where the first map is diagonal at `e` and the last map is `(1,-1)` at `e`.

Sequence (1) is almost split.  Indeed, write the two outgoing structure maps
of an arbitrary module `X` as

```text
A_i:X_e->X_(u_i).
```

A morphism `f:X->S_e` is a functional `phi:X_e->k`.  It is a retraction
exactly when some `x in ker A_1 intersection ker A_2` satisfies
`phi(x) != 0`.  Thus a nonretraction satisfies

```text
ker A_1 intersection ker A_2 subseteq ker phi.
```

Finite-dimensional duality then gives

```text
phi=psi_1 A_1+psi_2 A_2
```

for suitable functionals `psi_i`, which is precisely a factorization through
`U_1 direct_sum U_2 -> S_e`.  The two modules `U_1,U_2` are nonisomorphic,
their cross-Hom spaces vanish, and their endomorphism rings are `k`; hence
the right almost-split map is right minimal.  Therefore (1) is the
almost-split sequence ending at `S_e`, and

```text
alpha(S_e)=2.
```

This proves

```text
B_P is not contained in A_1,
```

so boundary normalization is false under the campaign hypotheses.

## 4. Exact finite-field AR profile

The durable uncapped QPA verifier repeats the calculation over

```text
GF(2), GF(4), GF(8), GF(3), GF(9), GF(5), GF(25).
```

Every run exhausts with the same profile:

```text
18 indecomposables, 25 AR arrows,
(E_1,E_2,E_3)=(8,2,3), ell=4,
E_1-ell-E_3=1.
```

Thus the terminal conjectural inequality holds, while the signed route's
stronger numerical target fails at every listed scope:

```text
3E_3=9 > 8=2(E_1-ell).
```

The three three-arm local types are `(3,3)`, `(1,2)`, and `(0,3)`.  Their
numbers of usable signed pairs are respectively `3`, `4`, and `2`.  Hence
the proposed pointwise local supply of three pairs also fails at these exact
scopes.  These finite-field AR counts are not asserted here as an
algebraically closed computation; the field-independent proof in Section 3
already refutes the boundary premise required by the route.

The verifier and manifest are

- [`verify_boundary_normalization_counterexample.py`](../../../experiments/magnitude-module-categories/verify_boundary_normalization_counterexample.py),
- [`boundary-normalization-counterexample.md`](../../../results/magnitude-module-categories/boundary-normalization-counterexample.md).

The local machine-readable output is
`data/magnitude-module-categories/boundary-normalization-counterexample.json`.

## 5. Corrected two-sided Hall target

The failed signed count assigned three local units to each three-arm mesh and
then bounded every one-arm label separately in the mono and epi colours.  It
therefore tried to prove the unnecessary strengthening
`3E_3<=2(E_1-ell)`.  The terminal target itself only asks for

```text
ell+E_3<=E_1.                                           (2)
```

There is a direct Hall formulation of (2).  For every irreducible arrow `a`,
write

```text
lambda(a)=coker(a)              for a mono,
lambda(a)=tau^(-1)ker(a)        for an epi.
```

Construct a bipartite graph with right vertex set `A_1` and two kinds of left
vertices.

1. For each finite arrow-translation orbit `O`, take the labels at both its
   injective-start and projective-end arrows, discard any label outside
   `A_1`, and use the remaining set as the neighbours of `O`.
2. For each three-arm mesh `X`, take the normalized labels of all three
   incoming arrows and their three translated outgoing partners, discard any
   label outside `A_1`, and use the remaining set as the neighbours of `X`.

Claim 36 gives exactly `ell` left vertices of the first kind, and there are
`E_3` of the second kind.  Therefore a matching saturating the left side
immediately proves (2).  Equivalently, the missing statement is the exact
Hall inequality

```text
|N(S)|>=|S|
```

for every set `S` of finite arrow orbits and three-arm meshes.

This graph survives the counterexample.  Its left side has four orbit
vertices and three mesh vertices; its right side has eight one-arm labels.
It is connected, its left degrees are

```text
1,2,2,2,5,6,6,
```

and it has a left-saturating matching of size seven.  The bad endpoint
`S_e` is simply discarded from one finite orbit, whose other endpoint still
supplies a one-arm neighbour.  The same diagnostic graph has a
left-saturating matching in all 75 earlier terminal corpus states.

The Hall condition is open.  It is sharper than the failed signed theorem:
it uses either boundary endpoint of an orbit, permits compensation between
different three-arm meshes, and asks for exactly one label per term in
`ell+E_3` rather than three signed incidences per mesh.

## 6. Literature consequence

The recent Auslander--Gorenstein papers still control endpoint permutations
and last-projective multiplicity, not this Hall neighbourhood.  In
particular, neither arXiv:2508.19079v1 nor arXiv:2608.03856v2 forces a
projective-boundary label to be one-arm; the explicit `S_e` above shows that
such a theorem would be false.  They therefore do not repair the signed
route.  Any useful input from those structures must instead constrain Hall
deficiency sets involving both endpoints and the three-arm branch labels.

## Canonical implications

- Mark boundary normalization in the 22:25 signed-capacity note as refuted.
- Remove `3E_3<=2(E_1-ell)` and the three signed assertions from the active
  route.  The stronger inequality fails in the exact finite-field profiles.
- Retain Claim 30 and the magnitude conjecture: this witness has terminal
  surplus one.
- Replace the immediate terminal target by the two-sided Hall condition in
  Section 5.
- Record the field-independent counterexample as Claim 37 and the Hall
  sufficiency reduction as Claim 38.
