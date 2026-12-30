# Module categories over the center field on every wide interval

Date: 2026-12-22T02:18:25+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over any field k and take a maximal proper
wide interval I=[u,s] of corank at least two. Fix t∈I. Write
L for the [field of the infinite semibrick](2026-12-22-021141-the-field-of-an-infinite-semibrick-and-the-center-of-its-pure-filtrations.md)
at s_H=s. Use the [category B_s(t)](2026-12-22-021523-the-largest-subcategory-with-pure-heart-subquotients.md)
of shifted modules with pure heart subquotients, written as
ordinary modules. Its shift is closed under all subobjects
and quotients in the large tilted heart H_t. The same holds
in the quotient Q_I via
[the equivalence across the interval](2026-12-22-021703-pure-transport-and-universal-extensions-by-a-wide-subcategory.md).

All algebras are unital and modules are left modules. For a
nonzero k-algebra R the following are equivalent.

1. There is a k-linear fully faithful exact embedding of Mod R
   into B_s(t) with image closed under subobjects and quotients.
2. R is locally finite-dimensional and of at most countable
   k-dimension, with a k-embedding L→Z(R).

One may require the embedding to preserve all colimits and
to use any specified central embedding of L, after identifying
the field via its action on a minimal simple of the group.
The construction takes short exact sequences to ordinary
pure exact sequences and has

    dimₖ Φ(V) = max(ℵ₀, dimₖ V)   when V≠0.

In particular the division rings occurring as endomorphism
rings of infinite almost torsion modules of annihilator s are
**exactly** the division k-algebras satisfying 2. This also
lists the endomorphism rings of all simple types of Q_I.
Neither splitting of A nor separability of L/k is assumed.

## Necessity

The image of the regular module is finitely generated in H_t,
since the property can be checked by directed unions of
subobjects, whose lattice is unchanged. Its endomorphism
algebra Rᵒᵖ is therefore locally finite-dimensional of at most
countable dimension by the
[finitely generated object bound](2026-12-22-012311-module-categories-with-all-subobjects-in-a-large-tilted-heart.md).
The central action of L restricts to its endomorphism ring
by naturality and fullness. This proves necessity. A simple
has the same finite generation and the same central action.

## Constructing the embedding

Take K in the group of least endomorphism dimension. Then
End_A(K)=L, so K is a vector space over L with A acting
L-linearly. We extend the
[coefficient construction](2026-12-22-012311-module-categories-with-all-subobjects-in-a-large-tilted-heart.md)
using the new finite tests. Regard R as an L-algebra by
the chosen embedding. Write R as an increasing union of
finite-dimensional L-subalgebras R_i, with chosen L-bases
r_{i,l} including 1. Enumerate the positive labels in t.

Take finite L-stable A-submodules B_i⊆X_i⊆K. Start with any
nonzero B₁. At each step choose X_i by the field theorem, so

* X_i^m/Az∈t for every tuple of L-independent elements of B_i,
* every extension of one of the first i positive labels by B_i^m
  has, on pushing out to X_i^m, a torsion submodule surjecting
  onto the label,
* every A-map X_i→K is L-linear.

Choose A-maps a_{i,l}:X_i→K, one per basis vector of R_i,
such that their restrictions to B_i give a monic row from
the direct sum of copies of B_i. Indeed Hom_A(X_i,K) is
infinite-dimensional. Any nonzero such map is injective on
B_i by the first test. Inductively project to the finite
sum of the previous images by a vector space projection
and impose zero composite on X_i. This leaves a nonzero
map as required. Include all the images of X_i in B_{i+1}
together with B_i and the next term of an exhaustion of K.
This is possible because L/k is finite.

For a left R-module V set

    Φ(V) = colim_i (B_i⊗_L V,  Σ_l a_{i,l}⊗r_{i,l}).

The maps on the first factors are restricted to B_i. The
identity term and the monic row imply injectivity of each
transition. The formula gives functoriality, preservation
of colimits, the dimension assertion and purity, since an
exact sequence is split over L at every stage. All terms lie
in s^⊥ by sums and the colimit does too. Every nonzero Φ(V)
has the same finite submodule types as K, using copies of
B_i in one direction and finite sums in the other.

For clarity, the calculation of subobjects works over this
field even though the ordinary module tests are still over k.
For z∈B_i⊗_L V let C_i(z) be the L-span of all slices by
L-linear forms on B_i. Then

    C_j(z) = R_{j−1} C_i(z)     for j>i

on later representatives, since the row is monic over L.
Write V_z=R C_i(z). Then Φ(V_z)/Az∈Gen t for z≠0. Indeed
any element of Φ(V_z) has its coefficient span contained in
C_j(z) at a sufficiently late stage j. In an L-basis of that
space z has L-independent coordinates. Apply the first test
at j and map on from X_j via the extended row. This proves
the assertion, using the A-submodule Az itself.

There is no nonzero degree-zero subobject of Φ(V)[1].
Equivalently every quotient Y/Φ(V) with Y∈t^⊥ is in t^⊥.
Otherwise an extension by a positive label occurs in Y.
Represent the extension at a finite sum of B_i in B_i⊗_L V,
with i large enough to test the label. The second test and
the extended row produce a torsion submodule still surjecting
onto the label, impossible in Y.

A shifted subobject U[1] has ordinary quotient in t^⊥, so
each z∈U forces Φ(V_z)⊆U. Taking sums gives U=Φ(V′) for
an R-submodule V′⊆V, uniquely by coefficient spans. For an
arbitrary heart subobject apply this to its shifted part,
then divide out by that part. Its degree-zero remainder
embeds into Φ(V/V′)[1], so vanishes. Graphs now give fullness,
since the graph in Φ(V⊕W)[1] comes from a submodule whose
projection to V must be invertible. This proves all the
subobject and quotient assertions, including purity of the
induced sequences. The simple subquotients are infinite by
the dimension formula and have annihilator s, so the image
is in B_s(t).

The natural L-action of the field theorem on this image is
the specified one. In fact for its fixed finite test X every
A-map X→B_i is L-linear by composition with the inclusion into
K, so every map X→Φ(V) is L-linear by finite presentation.
These maps determine the central action. Finally take R to
be the opposite of the desired division ring and apply the
construction to its simple regular module. The description
of the simples of Q_I follows by simple lifting.

## A bound without a purity assumption in the quotient

For any wide interval J=[a,b] and E-finite A, every finitely
generated object Z in Q_J has locally finite-dimensional
endomorphism algebra of at most countable k-dimension. In
particular when A is split, for the interval I of the theorem,
Mod R admits a k-linear fully faithful exact embedding with
subobject- and quotient-closed image in **all of Q_I** iff
R is locally finite-dimensional of at most countable dimension.
Indeed L=k for split A by divisibility. For general A this
last criterion without the field condition is only necessary.

To prove the bound, use the upper endpoint b with kernel
Ind W_J in degree zero. Take a finitely presented object P
in H_b whose image surjects onto Z. This exists by finite
generation and the small quotient description. The image Y
of the adjoint map from P to the section of Z is finitely
generated, maps to Z and has no nonzero subobject in the
kernel. Here and below the image of Y under localization
is isomorphic to Z. Its ordinary H⁰ is finite-dimensional.
Remove any nonzero quotient of Y in the kernel by passing
to the corresponding subobject. The quotient is a finite
module since H⁰ takes heart epimorphisms to surjections.
It is therefore finitely presented in H_b. The new subobject
is finitely generated, by lifting to a finitely presented
covering object and using local coherence. Its H⁰ has
strictly smaller dimension by the cohomology sequence.
This process ends with a finitely generated lift having
neither subobjects nor quotients in the kernel. Its endomorphism
ring is that of Z by the fraction formula. Apply the same
finitely generated object bound as before. For the assertion
on embeddings use the image of the regular module.
