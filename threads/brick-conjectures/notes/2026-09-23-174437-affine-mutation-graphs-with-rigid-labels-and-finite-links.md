# Infinite mutation graphs with rigid labels and hexagonal links

Date: 2026-09-23T17:44:37+09:00
Agent: /root
Status: proved/agent, using the explicitly identified literature inputs below

## Statement and scope

Over every algebraically closed field k there is a 15-dimensional algebra A
with three simple modules such that:

1. A has infinitely many basic support tau-tilting pairs.
2. Every basic support tau-rigid pair with one indecomposable summand has
   exactly six support tau-tilting completions.
3. Every brick occurring in the two-term simple-minded collection of a
   support tau-tilting pair is ordinarily rigid.
4. A nevertheless has an infinite semibrick of nonrigid modules, all of
   dimension vector (1,1,1).

Thus finite rank-two links and rigidity of every canonical mutation label
do not force brick finiteness. This tests a proposed positive proof mechanism;
it is not a counterexample to any of the campaign's eight conjectures.
In particular, A does not satisfy cofinite ordinary rigidity.

## The finite algebra and its central lift

Use right modules, with paths multiplied in traversal order. Indices are
in Z/3. The doubled triangle has arrows

```text
x_i : i -> i+1,     y_i : i+1 -> i.
```

Define A by the relations x_i y_i = y_i x_i = 0 for every i, and by setting
every length-three path consisting entirely of x arrows or entirely of y
arrows equal to zero. A mixed path has a consecutive reversal and is zero.
The surviving paths are the three trivial paths, six arrows and six
length-two paths with constant orientation. They form a basis; hence
dim_k A=15 and rad(A)^3=0.

Let Pi be the complete preprojective algebra of the triangle, with relations

```text
x_i y_i = y_(i-1) x_(i-1).
```

Set z=sum_i x_i y_i. Let u be the sum of the three clockwise cycles of
length three, and v the sum of the three counterclockwise cycles of length
three. These elements are central and uv=z^3. For example, commuting a
consecutive reversal past an arrow uses precisely the displayed preprojective
relation; this verifies centrality of z. The same operation gives centrality
of u and v and the product relation.

Every path is a power of z times a path with constant orientation. Removing
length-three cycles then expresses it as an R-linear combination of the
15 paths above, where

```text
R = k[[u,v,z]]/(uv-z^3),     m=(u,v,z).
```

For completeness R embeds centrally in Pi. Map e_i to E_ii, x_i to
s E_(i,i+1), and y_i to t E_(i+1,i) in Mat_3(k[[s,t]]). The relations are
satisfied; u,v,z map to s^3 times the identity, t^3 times the identity,
and st times the identity. The map from R is injective: after eliminating
monomials divisible by uv, the remaining monomials have distinct exponent
pairs in s,t. This argument works in every characteristic.

If J is the arrow ideal, J^3 is contained in m Pi and m Pi is contained
in J^2. The two adic topologies therefore agree. The path reduction just
given works for convergent formal sums and proves that Pi is module-finite
over the complete noetherian local ring R. Finally,

```text
Pi/m Pi = A.
```

Indeed z kills every reversal, and u,v kill the oriented length-three
cycles. Conversely these are exactly the defining monomial relations of A.

## The full fan and its links

Kimura's central reduction theorem identifies the two-term silting posets
of Pi and A by tensoring with A. It preserves mutation and g-vectors.
Kimura--Mizuno classify all two-term silting complexes of Pi: their cones
are

```text
w C_+ and -w C_+,       w in W(affine A_2),
```

where W acts by the contragredient geometric representation and C_+ is
the positive coordinate cone. In particular, there are infinitely many.
The sources use left modules; the path-reversing anti-isomorphism exchanging
x_i and y_i fixes the vertices and identifies their conventions with ours.

Here is also why reduction preserves the individual rays, rather than only
the list of maximal cones. A two-term silting complex over Pi has three
indecomposable summands with a unimodular g-matrix. For any such summand P,
the map End_K(P) -> End_K(P tensor A) is surjective. Indeed lift a chain
endomorphism modulo m to a degreewise map f. Its failure to commute with
the differential lies in m Hom(P^(-1),P^0). Presilting means that the
degree-zero differential of the endomorphism complex surjects onto
Hom(P^(-1),P^0). One can therefore correct f by a degreewise map with
entries in m to obtain a chain map. Passing to homotopy gives the claimed
surjection. Since End_K(P) is local, so is its nonzero quotient after
reduction. The reduction is nonzero because its g-vector is unchanged.
It is therefore indecomposable. The three reduced summands have distinct
g-vectors, so are pairwise nonisomorphic. Surjectivity of central reduction
then identifies all the maximal cones and their rays.

Put delta=(1,1,1) in the root lattice. W fixes delta. Every nonzero point
of w C_+ has strictly positive pairing with delta, since this is true in
C_+. The negative family has strictly negative pairing. Intersecting the
positive family with

```text
E = {theta : theta dot delta = 1}
```

gives the affine A_2 alcove tiling. Each alcove is a triangle, and exactly
six alcoves meet at each vertex. Every ray in the positive family cuts E
in such a vertex. Thus it belongs to exactly six maximal cones. The same
holds in the negative family, and no nonzero ray is shared between the
two families. The support tau-tilting dictionary and Jasso reduction now
give exactly six completions for every pair with one fixed indecomposable
summand. This proves assertions 1 and 2.

## All canonical labels are rigid

For a basic algebra over an algebraically closed field, the classes of the
two-term simple-minded collection are the basis dual to the g-vectors of
its silting complex. This is Asai's Grothendieck-group duality theorem.
The basis dual to the rays of w C_+ is the image under w of the simple-root
basis; the negative family changes signs. Hence every brick in one of
these simple-minded collections has dimension vector a real root of
affine A_2.

We give the required self-extension calculation directly. For a finite
nilpotent representation M of Pi with dimension vector d, the usual
block-matrix description of extensions gives

```text
Ext^1_Pi(M,M) = ker(d^1)/im(d^0),
C^0 = direct-sum_i End_k(M_i),
C^1 = direct-sum_(a in doubled triangle) Hom_k(M_source(a),M_target(a)),
C^2 = direct-sum_i End_k(M_i).
```

Here d^0 differentiates change of bases and d^1 differentiates the
preprojective relations. Trace pairings on C^0,C^2 and the alternating
pairing exchanging opposite arrows on C^1 identify d^1 with the adjoint
of d^0, up to sign. These pairings are nondegenerate in every characteristic.
Thus rank(d^1)=rank(d^0), while ker(d^0)=End_Pi(M). It follows that

```text
dim Ext^1_Pi(M,M) = 2 dim End_Pi(M) - (d,d),
(d,d) = 2 sum_i d_i^2 - 2 sum_i d_i d_(i+1).
```

This computation applies to the complete algebra too: any extension of
two finite nilpotent modules is nilpotent, so the block-matrix calculation
describes exactly its finite extensions. It is the familiar preprojective
Hom--Ext formula, but the calculation avoids importing a Dynkin-only
statement into the affine case.

If B is one of the canonical bricks, then End_Pi(B)=End_A(B)=k and its
real-root dimension vector has (d,d)=2. Consequently Ext^1_Pi(B,B)=0.
Inflation from A to Pi is exact and fully faithful, and induces an
injection on Ext^1. Therefore Ext^1_A(B,B)=0, proving assertion 3.

## The bricks outside these labels

For each lambda in k define X_lambda by putting k at every vertex and
using

```text
x_0=1,     x_1=1,     y_2=lambda,
x_2=y_0=y_1=0.
```

Every defining relation of A is satisfied. A morphism X_lambda -> X_mu
has three scalar components. The two identity arrows force these scalars
to agree, say with value c, and the remaining arrow gives c lambda=mu c.
Hence each X_lambda is a brick and Hom(X_lambda,X_mu)=0 for lambda!=mu.

A nonsplit self-extension has k^2 at every vertex, x_0=x_1=I_2, and
y_2 a single Jordan block with eigenvalue lambda; all other arrows are
zero. The invariant line of that block defines its submodule X_lambda,
and the quotient is X_lambda. A splitting would give a common invariant
complement, which a nontrivial Jordan block does not have. This proves
assertion 4. Their dimension vector delta has (delta,delta)=0, so these
bricks cannot appear among the real-root canonical labels above.

## Checked source inputs

- Yusuke Kimura--Yuya Mizuno, *Two-term tilting complexes for preprojective
  algebras of non-Dynkin type*, arXiv:1908.02424v2. Local source
  `references/items/arxiv/1908.02424v2/source/arxiv-source.tex`, lines
  199--219 and 592--607: complete affine classification; lines 648--708:
  geometric-representation cones and the affine alcove description.
- Yusuke Kimura, *Tilting and silting theory of Noetherian algebras*,
  arXiv:2006.01677v2. Local source
  `references/items/arxiv/2006.01677v2/source/arxiv-source.tex`, lines
  1585--1599: lifting two-term presilting objects; lines 1631--1692:
  central reduction over a complete local coefficient ring and preservation
  of mutation. The module-finiteness and ideal hypotheses were verified
  above, rather than inferred from finite-dimensional central reduction.
- Sota Asai, *Semibricks*, arXiv:1610.05860v5. Local source
  `references/items/arxiv/1610.05860v5/source/arxiv-source.tex`, lines
  3400--3488, theorem labelled `P_X_dual_Gro`: g/c duality.
- Eric J. Hanson--Xinrui You, *Morphisms and extensions between bricks over
  preprojective algebras of type A*, arXiv:2303.11513v2, local source
  `references/items/arxiv/2303.11513v2/source/arXiv_v2.tex`, lines 587--598,
  recalls the Hom--Ext formula and its general-quiver provenance in
  Crawley-Boevey's *On the exceptional fibres of Kleinian singularities*
  (2000). Its displayed theorem is for Dynkin A only. The affine
  self-extension formula needed here is proved directly above.

## Canonical implications

The rank-two ordinary-rigidity theorem and its uniform 2r+6 completion
bound remain unchanged. Their global extension cannot rely only on
finiteness of all rank-two links or rigidity of the canonical labels:
both properties hold in the infinite example above. A positive proof
using cofinite ordinary rigidity must also control bricks outside the
functorially finite boundary labels. None of the eight full nodes is
resolved or refuted by this obstruction.
