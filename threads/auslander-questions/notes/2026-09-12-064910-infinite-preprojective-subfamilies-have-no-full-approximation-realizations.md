# Infinite preprojective subfamilies have no full approximation realizations

Date: 2026-09-12T06:49:10+09:00
Agent: /root
Status: proved/agent, using the identified preprojective-algebra inputs below

Every infinite full additive summand-closed subcategory of a
Buan–Iyama–Reiten–Scott category of successive regular quotients
fails both intrinsic finite morphism-detection conditions. Thus
no such subcategory has a full covariantly finite or a full
contravariantly finite realization over a finite-dimensional
algebra. This strengthens the
[previous obstruction](2026-09-12-063945-cofinal-quotient-families-have-no-finite-algebra-approximation-realization.md)
in two respects: arbitrary infinite subfamilies are excluded,
and both approximation directions are excluded for every
connected non-Dynkin quiver in the construction.

All categories and functors are k-linear and additive. Auxiliary
modules are left modules. The general criterion below works over
any field. Its application to the completed preprojective
algebras is stated over algebraically closed fields, matching
the source used for the vanishing of maps into the completed
regular module and for the cluster-tilting construction.

## A criterion for subfamilies of regular quotients

Let B be a unital k-algebra with Jacobson radical J and primitive
orthogonal idempotents e₁,…,e_s summing to one. Assume
B/J≅k^s, that B is complete and separated for the J-adic
topology, and that every B/J^r is finite-dimensional. Let

```text
T₁ ⊇ T₂ ⊇ ⋯
```

be two-sided ideals defining the same topology as the powers
of J: each T_m contains some J^r, and for every r some T_m
is contained in J^r. Write

```text
P_i^m=(B/T_m)e_i,       R=add{B/T_m : m≥1}.
```

Strictness of every inclusion is not needed here. Since T_m
is eventually contained in J, each P_i^m is then nonzero
with simple top, hence indecomposable. Every indecomposable
in R is isomorphic to some P_i^m, by the Krull–Schmidt theorem
for finite-dimensional modules. The finitely many earlier
quotients cause no difficulty: their nonzero projective
summands also have simple tops.

Let U⊆R be full, additive and summand-closed, with infinitely
many indecomposable isomorphism classes. Then there is an i
and a sequence n₁<n₂<⋯ tending to infinity such that the
modules P_i^{n_j} belong to U and are pairwise nonisomorphic.
Indeed, only finitely many modules occur at any bounded set
of indices, and there are only s choices of i. We regard U
as closed under isomorphisms.

**Theorem.** Under these hypotheses:

1. If every corner e_iBe_i is infinite-dimensional, there is
   no Q∈U for which Hom_U(−,Q) is faithful.
2. If Hom_B(F,B)=0 for every finite-dimensional left B-module
   F, there is no G∈U for which Hom_U(G,−) is faithful.

Consequently U has no full contravariantly finite realization
over a finite-dimensional algebra under condition 1, and no
full covariantly finite realization under condition 2.

**Proof of 1.** Fix Q∈U. Some T_m annihilates Q. Since B/T_m
is finite-dimensional and e_iBe_i is infinite-dimensional,
there is a nonzero

```text
x ∈ e_i T_m e_i.
```

Separatedness and cofinality imply ∩_n T_n=0. Hence x survives
modulo T_{n_j} for all sufficiently large j. For such a j,
right multiplication by x is a nonzero B-endomorphism

```text
h_x : P_i^{n_j} → P_i^{n_j}.
```

For every B-linear g:P_i^{n_j}→Q, put q=g(e_i+T_{n_j}).
Then g(yx)=yxq=0 because x∈T_m and T_mQ=0. Thus gh_x=0
for every such g. Both the source and target of h_x lie in
U, proving the required failure of faithfulness. ∎

For the other direction we use an elementary fact about
inverse systems of finite-dimensional vector spaces.

**Inverse-system lemma.** If V₁←V₂←⋯ is such a system and
lim V_m=0, then for every l the transition V_n→V_l is zero
for all sufficiently large n.

**Proof.** Let W_l be the intersection of the images in V_l
of all later V_n. The descending sequence of images stabilizes
because V_l is finite-dimensional. The induced maps
W_{l+1}→W_l are surjective: choose n sufficiently large that
the images at both l and l+1 have stabilized, and lift from
V_n. Thus every element of W_l extends recursively to a
compatible sequence in the W_m and hence in the V_m.
The zero inverse limit forces W_l=0. Stabilization gives
the assertion. ∎

**Proof of 2.** Fix G∈U and put V_m=Hom_B(G,P_i^m), with
transition maps induced by the quotient maps. These spaces
are finite-dimensional. Since Hom from a fixed module
preserves inverse limits, completeness and cofinality give

```text
lim_m V_m = Hom_B(G,lim_m P_i^m)
          = Hom_B(G,Be_i) = 0.
```

Choose l among the n_j, so that the nonzero module P_i^l
belongs to U. For sufficiently large n_j>l the inverse-system
lemma says that the nonzero quotient morphism

```text
π : P_i^{n_j} → P_i^l
```

satisfies Hom_B(G,π)=0. Both its endpoints belong to U,
so Hom_U(G,−) is not faithful. ∎

For the realization assertions, recall the elementary
approximation argument in the previous note. If a full
subcategory C⊆mod A is covariantly finite, a left
C-approximation A→G makes Hom_C(G,−) faithful: every object
of C is an ordinary quotient of a finite sum of G. Dually,
a right C-approximation Q→DA makes Hom_C(−,Q) faithful.
Both properties are invariant under equivalence. The full
essential image of U under a fully faithful additive functor
is already summand-closed because U is idempotent complete.
No preservation of exact sequences is required.

## Application to completed preprojective algebras

Let k be algebraically closed, Q₀ a finite connected acyclic
non-Dynkin quiver, Π its preprojective algebra, and B its
completion in the arrow ideal J. Choose an infinite reduced
word s_{i₁}s_{i₂}⋯ in which every vertex occurs infinitely
often, and put

```text
I_i=B(1−e_i)B,       T_m=I_{i₁}⋯I_{i_m}.
```

The required topology conditions are elementary. Since
J⊆I_i for every vertex, J^m⊆T_m. A product containing
every I_i lies in their intersection, which is J. Dividing
the infinite word into successive finite blocks each
containing every vertex shows that, for each r, some T_m
lies in J^r. In particular B≅lim B/T_m.

Buan–Iyama–Reiten–Scott prove

```text
Hom_B(F,B)=0       for every F∈fl B.
```

This is the degree-zero case of their formula
Ext_B^j(F,B)=0 for j≠2. Every finite-dimensional B-module
has finite length, so condition 2 holds.

For condition 1, let C be the symmetric adjacency matrix
of the double of Q₀. Etingof–Eu's matrix Hilbert-series
formula, valid over every field, is

```text
H_Π(t)=(I−Ct+t²I)⁻¹.
```

Its diagonal entry i is the Hilbert series of e_iΠe_i.
We give the short argument that none of these entries is
a polynomial. The connected non-Dynkin graph contains an
extended Dynkin subgraph, so the largest eigenvalue ρ of C
satisfies ρ≥2. One can see this by extending the positive
eigenvector with eigenvalue two of the affine subgraph by
zero and using its Rayleigh quotient. Connectivity gives
a Perron eigenvector v whose every coordinate is positive.
Normalize v to have Euclidean norm one and put

```text
r=(ρ−√(ρ²−4))/2,       0<r≤1.
```

For real 0<t<r, all eigenvalues of I−Ct+t²I are positive.
Its spectral decomposition therefore gives

```text
(H_Π(t))_ii ≥ v_i²/(1−ρt+t²) → ∞   as t increases to r.
```

A polynomial cannot have this behavior. Thus e_iΠe_i has
nonzero homogeneous pieces in arbitrarily high degree and
e_iBe_i is infinite-dimensional. This real-variable argument
concerns the integer dimensions in the Hilbert series; it
imposes no characteristic restriction on k.

Both parts of the theorem now apply to every infinite U⊆R.
In particular, choosing a sparse set of indecomposable
summands from the infinite cluster-tilting category cannot
repair either approximation condition in a full realization
over a finite-dimensional algebra.

For the two-arrow Kronecker case there is also an all-field
direct proof using the central element z=ac+ca from the
previous note. Its powers z^r e_i are nonzero by the quotient
to the completed two-cycle algebra. Along every unbounded
sequence of indices they survive modulo some T_m, whereas
z acts nilpotently on each finite quotient. Therefore its
nilpotence orders are unbounded on every infinite U, and
k[z] injects into Z(U). This excludes both approximation
directions over any field, independently of the literature
scope of the cluster-tilting assertion.

## Source precision and scope

The first source is Aslak Bakke Buan, Osamu Iyama, Idun Reiten
and Jeanne Scott, *Cluster structures for 2-Calabi–Yau
categories and unipotent groups*,
[arXiv:math/0701557v3](https://arxiv.org/abs/math/0701557v3),
Compositio Mathematica 145 (2009), 1035–1079.
In the local versioned source
`references/items/arxiv/math-0701557v3/source/arxiv-source.tex`:

- Lines 1722–1730 fix the field and quiver hypotheses.
- Lines 1865–1888, proposition `2CY`, especially part (d),
  give the vanishing Hom_B(F,B)=0 used above.
- Lines 2552–2592, theorem `teoII2.7` and its proof, give
  the infinite rigid functorially finite family in fl B.
  Lines 2570–2575 also record the cofinality argument.

The second source is Pavel Etingof and Ching-Hwa Eu,
*Koszulity and the Hilbert series of preprojective algebras*,
[arXiv:math/0512287v1](https://arxiv.org/abs/math/0512287v1).
In the local source
`references/items/arxiv/math-0512287v1/source/arxiv-source.tex`,
lines 112–140 define the matrix Hilbert series; lines
475–481, theorem `nondyn`, give the formula; and lines
489–491 give the affine-subgraph lemma. The arbitrary-field
scope is explicit in the abstract and introduction.

The finite morphism-detection obstruction and its extension
to every infinite subfamily are agent proofs, not assertions
attributed to either source. The inverse-system step uses
finite-dimensional Hom spaces, not a general assertion that
an inverse system with zero limit must have zero transitions.

## Canonical implications

Claim 48 now excludes every infinite full additive
summand-closed subcategory of the Buan–Iyama–Reiten–Scott
successive-quotient category from having either kind of full
approximation realization over a finite-dimensional algebra.
The general criterion also applies to other complete algebras
when its two explicit conditions hold.

The conclusion concerns the full image itself. It does not
exclude nonfull constructions or completions by an infinite
family of new objects. AUS-036 remains unresolved.
