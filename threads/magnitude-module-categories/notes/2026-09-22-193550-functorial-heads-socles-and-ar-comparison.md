# Heads, socles, and the functorial meaning of AR comparison

Date: 2026-09-22T19:35:50+09:00
Agent: Codex (GPT-6)
Status: proved/agent for the comparison statements below. Classical inputs
are identified in part 7. No independent audit or novelty claim is made.

Let C=mod A for a finite-dimensional algebra over an algebraically closed
field k, and let S be a representation-finite Serre subcategory. The ambient
algebra need not be representation-finite or directed. Write F(C) and F(S)
for the categories of finitely presented contravariant additive k-linear
functors to vector spaces, and res:F(C)→F(S) for restriction.

For an indecomposable Z write

    h_Z=C(−,Z),          s_Z=h_Z/rad_C(−,Z).

Use superscripts C or S when the ambient category matters. Simple functors
are indexed by indecomposable modules, including nonsimple modules.
The terms top and soc refer to the largest semisimple quotient and the
largest semisimple subfunctor. All heads and socles used below are finite
semisimple objects, as follows from the displayed AR formulas.

Let c_VW=dim Irr_S(V,W)−dim Irr_C(V,W), c=sum c_VW, and let r count
almost split S-sequences that are not almost split in C. The conclusion is
that c counts additional heads of radical Hom functors, while r counts
additional socles of Ext functors. Equivalently they are the total increases
in Ext¹ and Ext² between retained simple functors.

## 1. Restriction preserves simple functors and representables in specific ways

Put RZ=i^!Z, the largest S-subobject of Z. Adjunction gives

    res h_Z^C ≅ h_(RZ)^S.

Restriction is pointwise exact and carries finite presentations to finite
presentations. It therefore defines the stated exact functor and preserves
projective functors. It also satisfies

    res s_Z^C = s_Z^S if Z lies in S, and 0 otherwise.

For Z in S this follows from fullness and equality of the radicals between
retained objects. For other Z, the simple functor vanishes on every
indecomposable in S.

For X in S, Serre extension closure gives an isomorphism of functors

    res Ext_C¹(−,X) ≅ Ext_S¹(−,X).                   (1)

The extension spaces at retained objects are unchanged. The actions of
morphisms involving objects outside S are removed. This is what can change
the socle of the functor.

## 2. The number r measures the failure of socle to commute with restriction

For an indecomposable noninjective X, the classical socle description is

    soc_(F(C)) Ext_C¹(−,X) ≅ s_(tau_C^−X)^C.        (2)

For injective X the Ext functor is zero. One way to see (2) is AR duality:
Ext_C¹(−,X) is the dual of the stable representable
underline_Hom_C(tau_C^−X,−), whose top is the corresponding simple
covariant functor.

In concrete terms, an almost split class xi in Ext_C¹(Y,X) induces the
natural transformation

    h_Y→Ext_C¹(−,X),          f↦f*xi.

Its kernel is rad_C(−,Y), so its image is the simple functor s_Y. This
is socle in the functor category, involving all radical maps from all
objects, not merely the socle under the action of End(Y).

For X in S, restriction gives a canonical inclusion

    res soc_(F(C)) Ext_C¹(−,X)
      ↪ soc_(F(S)) Ext_S¹(−,X).

Let R_X be its cokernel. If X is injective in S, R_X=0. Otherwise let
0→X→U→Y→0 be its almost split S-sequence. Formula (2) gives

    R_X = 0      if this sequence is inherited from C,
    R_X ≅ s_Y^S  if it is new.                       (3)

Indeed the ambient socle is supported at tau_C^−X. If that object lies
in S, the entire ambient sequence lies in S by extension closure and is
the inherited sequence. Otherwise restriction kills the ambient socle.
The same observation proves the zero assertion when X is injective in S.

Consequently the canonical semisimple functor R_new=direct_sum_X R_X
has length r. Thus r measures the additional socle exposed by restriction.

There is also a useful description of each individual changed class xi.
Its ambient contravariant defect is

    Delta_xi=Im(h_Y^C→Ext_C¹(−,X)).

It has simple head s_Y^C, because it is a nonzero quotient of h_Y^C.
Since xi is almost split in S, res Delta_xi=s_Y^S and

    res(rad Delta_xi)=0.

If xi is new, rad Delta_xi is nonzero; otherwise Delta_xi is simple and
xi is right almost split in C, hence almost split since X is indecomposable.
Thus a changed sequence has a nonsimple ambient defect whose radical is
supported outside S. Restriction makes this defect simple and its image
becomes the new socle class in (3).

## 3. The number c measures additional heads of radical Hom functors

For Y in S put a_Y^C=rad_C(−,Y). Fullness gives

    res a_Y^C = a_Y^S.

The top of a_Y has values Irr(−,Y), so restriction gives a canonical
epimorphism

    top_(F(S))(res a_Y^C) → res(top_(F(C)) a_Y^C).

Let K_Y be its kernel. At an indecomposable V in S,

    K_Y(V) = rad_C²(V,Y)/rad_S²(V,Y)
           = ker(Irr_S(V,Y)→Irr_C(V,Y)).             (4)

Indeed rad_S² is contained in the restriction of rad_C²; the difference
consists precisely of factorizations using discarded intermediate objects.
Both the source and target of the displayed epimorphism are semisimple,
so K_Y is semisimple and

    K_Y ≅ direct_sum_V (s_V^S)^(c_VY).

The canonical semisimple functor K_new=direct_sum_Y K_Y therefore has
length c. Combining (3) and (4),

    c−r = length K_new − length R_new.              (5)

Equivalently let M be the sum of one representative of every indecomposable
in S, a=rad_C(−,M), and e=Ext_C¹(−,M). Then the two functors in (5)
are characterized by the canonical exact sequences

    0→K_new→top_(F(S))(res a)→res(top_(F(C)) a)→0,
    0→res(soc_(F(C)) e)→soc_(F(S))(res e)→R_new→0.

## 4. The same comparison is between degrees one and two in functor Ext

An almost split sequence 0→X→U→Y→0 in C is equivalent to the minimal
projective resolution of its simple functor

    0→h_X→h_U→h_Y→s_Y→0.                            (6)

For a projective Y, replace the first two terms by h_(rad Y). Applying
Hom_(F(C))(−,s_V), all differentials become zero by minimality. Hence

    dim Ext¹_(F(C))(s_Y,s_V) = dim Irr_C(V,Y),
    dim Ext²_(F(C))(s_Y,s_V) = [Y nonprojective and V≅tau_C Y].

The same formulas hold in S. In particular c is the total increase of
Ext¹ dimensions between the retained simple functors. Every ambient
almost split sequence with both endpoints in S lies entirely in S.
It is inherited, so r is exactly the total increase of Ext² dimensions.

More precisely let T_C=direct_sum_(Z in ind S) s_Z^C and
T_S=res T_C. The natural restriction maps

    Ext^i_(F(C))(T_C,T_C) → Ext^i_(F(S))(T_S,T_S)

are injective for i=1,2, with cokernel dimensions c and r respectively.
For i=1, an extension of retained simple functors is supported on S;
a splitting after restriction extends by zero outside S. For i=2, a
nonzero source component comes from an ambient almost split sequence
whose endpoints, and hence middle term, lie in S. Resolution (6) is
unchanged on restriction, so that component remains nonzero. The dimension
statements then follow from the displayed formulas.

Define the Euler form by

    <F,G> = dim Hom(F,G) − dim Ext¹(F,G) + dim Ext²(F,G).

These dimensions are finite for the functors considered here. Higher Ext
vanishes: an arbitrary finite presentation h_V→h_W→F→0 has the
projective resolution 0→h_(ker(V→W))→h_V→h_W→F→0. Therefore

    c−r = <T_C,T_C>_(F(C)) − <T_S,T_S>_(F(S)).      (7)

When C is representation-finite, F(C) is a module category over its
Auslander algebra. The two numbers then count new arrow generators and
new minimal relation classes between the retained vertices of the
Auslander algebras. The relation classes are the AR meshes. Formula (7)
is the functor-category version of the mesh-matrix correction, without
requiring directedness or a single excluded simple.

## 5. Where the positivity enters

Identities (3)–(7) hold for every Serre inclusion under the stated finite
counting hypotheses. Their difference need not be nonnegative for formal
reasons alone.

The [separated-support comparison](2026-09-22-190818-ar-comparison-by-separated-extension-supports.md)
provides the positivity theorem. If E is the sum of the excluded simples,
the two functors

    H=Ext_C¹(E,−)|S,          G=Ext_C¹(−,E)|S

are representable by L(rad P_E) and R(I_E/E). If their supports on
indecomposables are disjoint, a newly exposed AR socle forces a new arrow
detected by H or G. Distinct new socles can be assigned distinct new arrows.
This proves length R_new≤length K_new, hence (5) is nonnegative.

K_new and R_new are generally supported on different simple functors, so
this length inequality is not a natural inclusion of R_new into K_new.
The boundary functors supply the comparison across those different supports.
No stronger functor-level monomorphism is asserted.

## 6. The three-vertex example in functor language

Take C=Rep_k(1→0←2), with S the representations vanishing at 2.
Let K_U be the representation with k at 0 and at the leaves in
U⊆{1,2}, and identity maps into 0. The relative almost split sequence is

    xi: 0→S0→K_{1}→S1→0.

The ambient almost split sequence starting at S0 instead ends at K_{1,2}.
Thus

    soc_(F(C)) Ext_C¹(−,S0)=s_(K_{1,2})^C,
    soc_(F(S)) Ext_S¹(−,S0)=s_(S1)^S.

Restriction kills the first simple functor and exposes the second. The
ambient defect of xi has the exact sequence

    0→s_(K_{1,2})^C→Delta_xi→s_(S1)^C→0.

This follows directly by evaluating pullbacks: Delta_xi has value k at
S1 and K_{1,2}, zero at the other indecomposables, and the map induced
by K_{1,2}→S1 is nonzero. The pullback is the ambient almost split
sequence 0→S0→K_{1}⊕K_{2}→K_{1,2}→0.

The unique new arrow is K_{1}→S1, which factors through K_{1,2} in C.
Consequently

    K_new≅s_(K_{1})^S,          R_new≅s_(S1)^S,
    c=r=1.

The equal lengths illustrate both the comparison and the different supports
of the two semisimple functors.

## 7. Classical sources and scope of the deduction

The identification of AR sequences with socles of Ext is classical.
Iyama, *Higher dimensional Auslander–Reiten theory on maximal orthogonal
subcategories*, [arXiv:math/0407052v3](https://arxiv.org/abs/math/0407052v3),
§2.4 and Corollary 2.4.1, states the simple-socle formula in higher degree.
For n=1 the maximal 0-orthogonal category is the whole module category,
giving precisely (2), with no representation-finiteness hypothesis.
Local TeX: `references/items/arxiv/math-0407052v3/source/arxiv-source.tex`,
lines 537–553; the article's left-module convention transfers by taking
the opposite algebra. Its introduction, line 298, also states the
classical projective-resolution interpretation of AR sequences.

Auslander, *A functorial approach to representation theory*, in
[*Representations of Algebras*, LNM 944](https://link.springer.com/book/10.1007/BFb0094055)
(1982), 105–179, §§2–4, supplies the simple-functor and restriction
framework. The local retyped derivative, lines 695–865 and 1290–1357,
was checked. The formulas for c and r above are deductions proved here,
not claims attributed to those sources as stated.

## Canonical implications

Claim 133 records the canonical head and socle defects and the functor-Ext
comparison. Claim 132 remains the positivity theorem; no extra positivity
for arbitrary Serre subcategories is claimed. The owner prefers this
functorial organization. No manuscript, main-theorem evidence status,
computation, or data output was changed.
