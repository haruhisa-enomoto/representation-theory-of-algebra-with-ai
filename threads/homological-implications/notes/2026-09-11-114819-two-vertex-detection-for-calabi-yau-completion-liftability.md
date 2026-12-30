# Two-vertex detection for the hereditary-completion conjecture

Date: 2026-09-11T11:48:19+09:00
Agent: /root
Status: proved/agent; no independent proof audit or owner verification.
The full conjecture remains open.

## Exact conjecture and source

Norihiro Hanihara and Osamu Iyama, *Silting correspondences and Calabi–Yau
dg algebras*, [arXiv:2508.12836v2](https://arxiv.org/abs/2508.12836v2),
formally conjecture the following at
`references/items/arxiv/2508.12836v2/source/correspondence.tex`,
lines 2225–2228:

For d≥3 and a finite-dimensional algebra A with gldim A≤d which is
ν_d-finite, its (d+1)-Calabi–Yau completion Π is F-liftable if and only
if A is hereditary.

Here Π=T_A(Θ), with Θ a cofibrant representative of the shifted inverse
dualizing bimodule RHom_(A^e)(A,A^e)[d]. Put
C(Π)=per Π/pvd Π and F=add Π * add Π[1] * ... * add Π[d−1].
F-liftability means that every d-cluster-tilting object of C(Π) has a
silting lift belonging to F. It is stronger than having an arbitrary
silting lift. The definition is at source lines 1642–1663; the tensor
completion and ν_d-finiteness are at 919–933. In the present range,
ν_d-finiteness gives finite-dimensional H^0(Π), and Π is connective.

This is an adjacent formal conjecture in the same Calabi–Yau/silting
source branch already used for HI143–144. It differs from Tomonaga's
conjecture for d-representation-infinite algebras. No new thread or
manuscript is involved.

The source proves the hereditary direction and gives non-liftability when
gldim A=2<d, or when gldim A<d and some simple has a nonzero second
self-extension (lines 2231–2238 and 2334–2351). The theorem below extends
the obstruction to higher global dimension under a quiver hypothesis.
It is not a resolution at the conjecture's full scope.

## Theorem

Let k be algebraically closed, d≥3, A a basic finite-dimensional k-algebra
with gldim A≤d, and Π=Π_(d+1)(A) its undeformed Calabi–Yau completion.
Assume H=H^0(Π) is finite-dimensional and Π is F-liftable. Label the simple
A-modules S_i by their corresponding vertices in the quiver of H.

If the full subquiver of H on {i,j} has no loop and no oriented two-cycle,
then

    Ext_A^r(S_i,S_j)=0 for 2≤r≤d−1.                 (1)

The same assertion includes i=j, with its one-vertex interpretation.
Consequently, if the whole quiver of H has no loops or oriented two-cycles,
A is hereditary.

In particular, when gldim A<d, one has H=A. Thus the conjectured
characterization holds for every such A whose quiver has no loops or
oriented two-cycles, with no bound of two on its global dimension.
This includes every triangular algebra in this range.

All modules are right modules, and complexes use H^i(X[s])=H^(i+s)(X).
No bounded computation is used in this theorem.

## A low-degree dg lemma

Let R be a connective dg algebra with finite-dimensional hereditary H^0(R),
and assume

    H^(-a)(R)=0 for 1≤a≤d−2.

For any finite H^0(R)-modules U,V,

    Hom_D(R)(U,V[r])=0 for 2≤r≤d−1.               (2)

It is enough here to work with a dg model whose primitive idempotents
lift, as is the case for the derived quotients below. Lift a length-one
projective presentation of U over H^0(R) to a map Q_1→Q_0 in add R and
let P be its cone. Projectivity permits lifting the map, and its composite
to U is zero, so there is a map P→U inducing an isomorphism on H^0.
The cohomology sequence of Q_1→Q_0→P and injectivity of the original
presentation show

    H^(-a)(P)=0 for 1≤a≤d−2.

Indeed, degree −1 uses injectivity on H^0; lower degrees use the stated
vanishing for R. Thus the truncation triangle is

    K→P→U→K[1], with K in D^≤(-(d−1))(R).

For 2≤r≤d−1, t-structure orthogonality gives
Hom(K,V[r−1])=0. Also Hom(P,V[r])=0, because P is the cone of a map
between finite projectives and r≥2. The long exact Hom sequence proves
(2). This argument uses the full indicated negative-cohomology gap;
heredity of H^0(R) alone would not suffice.

## Reduction to two vertices

Let e be the sum of all primitive idempotents except i and j, and take
the derived idempotent quotient

    R=Π//e.

Hanihara–Iyama prove that F-liftability descends to this quotient
(source lines 1859–1883, especially the corollary at 1876–1883).
The quotient remains a connective (d+1)-Calabi–Yau dg algebra and

    H^0(R)=H/HeH.

By the hypothesis on the full subquiver, this algebra is either semisimple
or a generalized Kronecker algebra: it has at most two vertices, no loops,
and arrows in at most one direction. There are no paths of length two,
so an admissible ideal supplies no further relations. In particular it is
hereditary.

Now use Hanihara–Iyama's theorem for hereditary H^0, source lines
2002–2016. Its implication from F-liftability to the cohomology gap gives

    H^(-a)(R)=0 for 1≤a≤d−2.

Apply (2) to the surviving vertex simples. Restriction along Π→R is fully
faithful on derived module categories: this is the derived localization
which kills eΠ. The surviving simples belong to its image since all
Hom(eΠ,S_i[n]) and Hom(eΠ,S_j[n]) vanish. Therefore

    Hom_D(Π)(S_i,S_j[r])=Hom_D(R)(S_i,S_j[r])=0
    for 2≤r≤d−1.                                  (3)

It is essential to use the *derived* quotient here. Replacing R by its
ordinary H^0 before proving the negative-cohomology gap would lose the
relations that (3) detects.

## Returning to the original algebra

The undeformed tensor completion has actual dg algebra maps

    A --inclusion→ Π --augmentation→ A

whose composite is the identity. Restriction along the augmentation
inflates complexes of A-modules to Π-modules; restriction along the
inclusion returns the original complexes. Both preserve quasi-isomorphisms.
Consequently the natural map

    Ext_A^r(S_i,S_j) → Hom_D(Π)(S_i,S_j[r])

is split injective. The vertex simples of A, inflated along the
augmentation, are exactly those used in (3). This proves (1).

If the quiver condition holds for all vertices and pairs, then
Ext_A^2(S_i,S_j)=0 for all simple modules. In a minimal projective
resolution of S_i, this forces its degree-two projective term to vanish:
any nonzero finite projective has a nonzero map to some simple. Thus every
simple has projective dimension at most one, and A is hereditary.

Finally, if gldim A<d, Θ is strictly connective (its cohomology is in
strictly negative degrees). Every positive tensor-length summand of Π is
therefore strictly connective, so H^0(Π)=A. This proves the final assertion.
Conversely, the completion of a hereditary algebra is F-liftable by the
source proposition at lines 2020–2022. Hence the result in the specified
stratum is a characterization, not merely a necessary condition.

## Remaining obstruction and source check

For a hypothetical nonhereditary F-liftable completion, every nonzero
second extension between simple A-modules must have endpoints on a loop
or an oriented two-cycle in the quiver of H^0(Π). The argument does not
rule out those configurations. When gldim A=d, the extra degree-zero
arrows of the completion must be retained; checking only the quiver of A
is not sufficient. No claim that F-liftability excludes loops or two-cycles
has been established.

The source was already catalogued, and current arXiv and focused terminology
searches found no matching resolution. The repository search found no
previous settled instance of this formal conjecture. The forward-citation
lookup is saved at
`data/homological-implications/hanihara-iyama-liftability-forward-citations.json`:
OpenAlex returned a complete zero-entry list for its identified record,
while Semantic Scholar returned HTTP 429. This is incomplete coverage and
does not certify novelty or absence of a prior proof.

## Canonical implications

HI154 records the two-vertex obstruction and the resulting hereditary
characterization in the stated stratum. The full Hanihara–Iyama conjecture,
Tomonaga's conjecture, and the active free-resolution goal remain open.
No campaign resolution is added.
