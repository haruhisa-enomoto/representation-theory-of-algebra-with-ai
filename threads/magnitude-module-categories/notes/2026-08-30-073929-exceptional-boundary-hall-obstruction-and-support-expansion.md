# Exceptional-boundary Hall obstruction and support expansion

Date: 2026-08-30T07:39:29+09:00
Agent: Codex (GPT-5.6)

## Scope and status

This note corrects the endpoint-only two-sided Hall target proposed in the
23:28 note. That matching condition is sufficient for the terminal magnitude
inequality, as Claim 38 states, but it is not automatic: it fails for a
representation-directed incidence algebra over every field. The terminal
magnitude inequality itself is not threatened; the witness has surplus four.

The algebraically closed obstruction is `proved/agent`, using an exact
`GF(2)` representation-directed certificate and the field-specialization
theorem of Kasjan--Kosakowska. The seven finite-field AR profiles are
`verified-computationally` at their stated scopes. The exceptional-support
expanded Hall condition is open; its finite diagnostics are not a proof.

## 1. The six-point incidence algebra

Let `A_k` be the incidence algebra, over a field `k`, of the poset whose Hasse
arrows are

```text
0->1, 0->2, 1->3, 1->5, 2->3, 2->4.
```

Thus `A_k=kQ/I`, where the only relation is

```text
(0->1->3)=(0->2->3).                                  (1)
```

Dimension vectors below use the vertex order `(0,1,2,3,4,5)` and right-module
conventions. The algebra has dimension 15 and Loewy length three.

Twice the symmetric matrix of its Tits form is

```text
[ 2 -1 -1  1  0  0 ]
[-1  2  0 -1  0 -1 ]
[-1  0  2 -1 -1  0 ]
[ 1 -1 -1  2  0  0 ]
[ 0  0 -1  0  2  0 ]
[ 0 -1  0  0  0  2 ].
```

Its leading principal minors are `2,3,4,4,4,3`, so it is positive definite.
The durable verifier also finds 35 vectors of value one in the box
`{0,1,2}^6`; these are exactly the 35 dimension vectors in the computed AR
quiver.

## 2. Field-independent representation-directed structure

Uncapped QPA knitting over `GF(2)` exhausts at 35 indecomposables. Every one
has one-dimensional endomorphism ring. To check the definition of
representation-directed rather than merely inspect the irreducible-arrow
graph, the verifier computes every nonzero Hom relation and its transitive
closure. For every indecomposable `X` and every nonprojective indecomposable
`Y`, it checks that the two relations

```text
X <= tau Y,  Y <= X
```

do not hold simultaneously. Hence every indecomposable is directing, and
`A_GF(2)` is representation-directed.

The standard integral incidence order is

```text
A_Z=ZQ/(path_013-path_023).                             (2)
```

Kasjan--Kosakowska's specialization theorem starts with any
representation-directed `KQ/J`, chooses a multiplicative basis, and forms the
integral ideal spanned by its zero paths and commutativity differences. It
proves that every field specialization is representation-directed and that
the dimension-labelled AR quiver and irreducible maps are independent of the
field. For (1), their construction gives exactly (2): there are no zero paths
and the only commutativity class is the pair of paths from 0 to 3. Therefore
their theorem applies to `A_GF(2)` and gives the same AR quiver for `A_k` over
every field `k`.

The exact source is Stanisław Kasjan and Justyna Kosakowska, *On Lie algebras
associated with representation directed algebras*, arXiv:0902.3348v1,
`arxiv-source.tex` lines 750--779 for the theorem and lines 783--856 for the
integral order and field-independent AR data.

At a projective end, an irreducible boundary arrow is necessarily mono, and
its cokernel dimension vector is the difference of the endpoint vectors. At
an injective end it is necessarily epi, and its kernel vector is the
difference. Representation-directed algebras have at most one indecomposable
of each dimension vector, while the theorem preserves translation. Hence the
normalized boundary labels computed below are also preserved by
specialization. This upgrades the endpoint-only Hall obstruction to every
field, including the campaign's algebraically closed fields.

## 3. Exact terminal profile

The durable verifier repeats uncapped knitting over

```text
GF(2), GF(4), GF(8), GF(3), GF(9), GF(5), GF(25).
```

All seven runs give

```text
35 indecomposables, 54 irreducible arrows, 29 nonprojective meshes,
(E_1,E_2,E_3)=(13,12,4), ell=5,
E_1-ell-E_3=4.
```

The six projectives and six injectives have disjoint dimension-vector lists,
so there is no projective--injective indecomposable. The algebra is therefore
already terminal for Claim 30.

The verifier and manifest are

- [`verify_exceptional_boundary_hall_obstruction.py`](../../../experiments/magnitude-module-categories/verify_exceptional_boundary_hall_obstruction.py),
- [`exceptional-boundary-hall-obstruction.md`](../../../results/magnitude-module-categories/exceptional-boundary-hall-obstruction.md).

The local machine-readable output is
`data/magnitude-module-categories/exceptional-boundary-hall-obstruction.json`.

## 4. Failure of the endpoint-only graph

There are five finite arrow-translation orbits and four three-arm meshes, so
Claim 38's graph has nine left demands. Four boundary orbits have two one-arm
endpoint candidates. The fifth has none: its normalized labels at the
injective and projective ends are respectively

```text
L_I=(0,1,1,1,1,1),   L_P=(1,0,0,0,0,0),
```

and

```text
alpha(L_I)=alpha(L_P)=2.
```

Thus this orbit is an isolated left vertex. The remaining eight demands have
a matching to the 13 one-arm labels, but the full graph has maximum matching
size eight instead of nine. This proves that the universal endpoint-only Hall
condition proposed after Claim 38 is false.

The finite orbit containing the obstruction has eight arrows, with endpoint
labels as above. The two exceptional support meshes are

```text
tau L_I=(0,0,0,1,0,0) ->
  (0,0,1,1,1,0) direct_sum (0,1,0,1,0,1) -> L_I,

tau L_P=(1,1,1,0,0,0) ->
  (1,0,1,0,0,0) direct_sum (1,1,0,0,0,0) -> L_P.
```

## 5. Exceptional-support expansion

Claim 33 locates every normalized non-one-arm boundary label at a
monochromatic two- or three-arm support mesh. This suggests a canonical
one-step expansion. For a normalized label `L`, define

```text
Supp_1(L)={L}                         if alpha(L)=1,
```

and otherwise let `Supp_1(L)` be the set of one-arm normalized labels on the
incoming arms of the mesh ending at `L` and their translated outgoing
partners. Replace the neighbour set of a finite orbit with endpoint labels
`L_I,L_P` by

```text
Supp_1(L_I) union Supp_1(L_P).                         (3)
```

Leave every three-arm demand unchanged. A matching saturating this expanded
left side is still sufficient for `ell+E_3<=E_1`, because the right side is
still the set of `E_1` one-arm labels.

For the bad orbit above,

```text
Supp_1(L_I)={(0,0,1,0,1,0),(0,1,0,0,0,1)},
Supp_1(L_P)={(1,0,1,0,1,0),(1,1,0,0,0,1)}.
```

The expanded graph is connected. It has 13 right labels, nine left demands,
left degrees

```text
2,2,2,2,4,5,5,6,6,
```

and a matching of size nine. The missing boundary unit has moved one mesh
inward, exactly through the support information supplied by Claim 33.

## 6. Diagnostic scope of the repair

The same one-step expansion was tested on the earlier corpus and an
independent incidence-algebra stratum.

```text
75 earlier terminal corpus states:                 0 failures,
Claim 37 and Pi(A4)/soc examples:                  0 failures,
29 positive-definite connected five-point posets: 0 failures,
102 positive-definite connected six-point posets: 0 failures.
```

The connected-poset enumeration is up to isomorphism: there are 44 connected
unlabelled five-point posets and 238 connected unlabelled six-point posets,
of which respectively 29 and 102 have positive-definite Tits form. Uncapped
knitting exhausted in every retained case. The endpoint-only graph fails in
nine six-point cases; the expansion
repairs all nine.

The durable exhaustive verifier is
[`verify_exceptional_support_hall_diagnostics.py`](../../../experiments/magnitude-module-categories/verify_exceptional_support_hall_diagnostics.py),
with local machine-readable output
`data/magnitude-module-categories/exceptional-support-hall-diagnostics.json`.
It records two further uniform features.

First, every exceptional boundary endpoint in this 131-state incidence
stratum resolves completely in one step. The exact support profiles are

```text
alpha(L)=2: four support occurrences, all with alpha=1  (54 endpoints),
alpha(L)=3: six support occurrences, all with alpha=1   (2 endpoints).
```

Second, Hall is strict for every subset containing a three-arm demand:

```text
S contains a three-arm demand  =>  |N(S)|-|S|>=1.       (4)
```

The 75-state corpus also has no tight mixed subset after expansion. Thus the
diagnostics suggest that the useful theorem is the strict form (4), not just
left-saturating matchability. If (4) holds generally, then any terminal
category with `E_3>0` has positive surplus, which supplies the terminal
equality step as well as the inequality.

This is bounded evidence only. The new exact open statement is Hall's
inequality for every mixed subset of expanded boundary-orbit demands and
three-arm mesh demands.

## 7. Consequence for the campaign

The original two-sided Hall route was one mesh layer too shallow. Its failure
does not point back to coverings or to the signed `3/2` strengthening. The
counterexample identifies the precise missing datum: a boundary charge may
itself sit on a monochromatic support mesh, and its one-arm capacity becomes
visible only after crossing that mesh.

The next proof targets are therefore:

1. the one-step resolution lemma saying that every non-one-arm boundary
   endpoint has only one-arm normalized labels on its support arms;
2. the strict expanded Hall inequality (4), which prevents boundary and
   three-arm demands from exhausting the same support cluster.

A proof must use the factor order and cover relations of Claims 31--32 to
control overlaps; the mere existence of the support meshes from Claim 33 is
not enough.

## Canonical implications

- Claim 38 remains a correct sufficient implication but its proposed
  universal Hall hypothesis is refuted.
- The active Hall route must use the exceptional-support expansion (3), not
  endpoint-only boundary labels.
- The strict mixed Hall form (4) is the preferred target because it would
  settle the terminal equality case simultaneously.
- The six-point incidence algebra is a field-independent terminal test case
  for every future boundary-capacity proposal.
