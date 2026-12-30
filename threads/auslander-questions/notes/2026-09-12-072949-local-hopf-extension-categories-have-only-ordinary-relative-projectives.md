# Extension-closed categories over local Hopf algebras

Date: 2026-09-12T07:29:49+09:00
Agent: /root
Status: proved/agent; the full AUS-036 goal remains unresolved

All modules below are finite-dimensional right modules over a field k.
Relative projectivity and injectivity use ambient Ext¹. Subcategories
are full, additive and closed under isomorphisms and direct summands.

**Theorem.** Let H be a finite-dimensional local Hopf algebra over any
field. Every nonzero extension-closed C⊆mod H contains proj H, is
closed under syzygies and cosyzygies, and satisfies

```
P(C) = I(C) = proj H.
```

In particular, both relative families have exactly one indecomposable
isomorphism class. This assertion needs neither approximation property.
If C is either contravariantly finite or covariantly finite, then

```
C = 0,   C = proj H,   or   C = mod H.
```

Thus AUS-036 holds for every local finite-dimensional Hopf algebra,
including every modular group algebra of a finite p-group. This is an
algebra-class theorem over arbitrary fields, not a solution for all
algebras over any one field.

We prove a tensor statement that also applies to nonlocal Hopf algebras.
For that statement, a two-sided tensor ideal means a subcategory C such
that X⊗Y and Y⊗X belong to C whenever X∈C and Y∈mod H, with diagonal
H-action on the tensor products. This condition refers to objects, not
an ideal of morphisms.

## Tensor ideals have the ordinary projectives and injectives

Let H now be any finite-dimensional Hopf algebra, and let C be a
nonzero extension-closed two-sided tensor ideal. We show

```
proj H ⊆ C,       P(C) = I(C) = proj H.                         (1)
```

We use the basic finite-Hopf facts that H is self-injective, its
antipode S is bijective, and finite modules have left and right tensor
duals. Tensoring is exact and has exact adjoints, so it preserves
projectives and injectives.

Choose a nonzero X∈C. The diagonal module H⊗X belongs to C and is free
of rank dim_k X. Explicitly, identify the free module with H⊗_k X
carrying action on its first factor only. The isomorphism to the
diagonal module and its inverse are

```
h⊗x ↦ Σ h₍₁₎⊗x h₍₂₎,
h⊗x ↦ Σ h₍₁₎⊗x S⁻¹(h₍₂₎).
```

The antipode identities for S⁻¹ verify the two compositions; the first
map is right H-linear by Δ(ha)=Δ(h)Δ(a). Therefore every indecomposable
projective is a summand of an object of C. This proves proj H⊆C.

Write 1=k for the tensor unit. Tensoring
0→ker ε→H→1→0 with X gives a short exact sequence

```
0 → (ker ε)⊗X → H⊗X → X → 0
```

inside C, with projective middle term. Similarly, choose a finite
injective envelope 0→1→I→J→0. Tensoring with X gives

```
0 → X → I⊗X → J⊗X → 0
```

inside C, with injective middle term. Here I is projective as well,
since H is self-injective. Thus C has enough ordinary projectives and
injectives. A relatively projective X splits its first sequence, and
a relatively injective X splits its second. Conversely, ambient
projectives and injectives are relatively so. This proves (1).

Removing redundant projective summands from these two sequences shows
that the minimal syzygy ΩX and cosyzygy Ω⁻¹X belong to C. Consequently
the stable image U of C is a thick two-sided tensor ideal of the
triangulated category T=underline mod H. The stable inclusion is full:
C contains all the projectives through which stable-zero maps factor.

## One approximation property forces the three possibilities

Continue with the tensor-ideal hypotheses and suppose C is
contravariantly finite. For each finite module X take a minimal right
C-approximation f:C_X→X. It is onto because proj H⊆C. If K=ker f,
Wakamatsu's argument gives

```
Ext¹_H(C,K)=0.                                                 (2)
```

Here is the argument in this setting. Push out an arbitrary extension
0→K→E→C'→0, C'∈C, along K→C_X. The resulting extension
0→C_X→E'→C'→0 has E'∈C, and its induced map p:E'→X factors as fh.
Writing i:C_X→E', minimality of f makes hi invertible. Replace h by
(hi)⁻¹h; then hi=1 and fh=p. Hence E'≅C_X⊕C' with p=(f,0), and its
kernel E is K⊕C'. The original extension splits, proving (2).

Put V=U^⊥ in T; thus Hom_T(U,V)=0 for all U∈U and V∈V. It is thick
because U is closed under both shifts. The approximation sequence
gives a triangle

```
U_X → X → V_X → ΣU_X,             U_X∈U, V_X∈V,                (3)
```

since V_X=ΣK and Hom_T(C,ΣK)=Ext¹_H(C,K)=0.

We need the reverse orthogonality, and tensor duality supplies it
without assuming that H is symmetric or cocommutative. First V is
also a two-sided tensor ideal: moving either tensor factor across
Hom by its appropriate dual reduces Hom_T(U,V⊗Y) and
Hom_T(U,Y⊗V) to maps from objects of U into V.

Second, U is closed under left and right tensor duals. For example,
a left dual U^∨ is a retract of U^∨⊗U⊗U^∨ by the evaluation and
coevaluation identities; the latter object belongs to U. For U∈U
and V∈V, the object U^∨⊗V is therefore in both U and V. Their
intersection is zero, since an object in it has zero identity map.
Tensor duality now gives

```
Hom_T(V,U) ≅ Hom_T(U^∨⊗V,1) = 0.                              (4)
```

Thus (3) splits for every X. If H is not semisimple, the tensor unit
1 is nonprojective: a projective unit would make every X=1⊗X
projective. Its stable endomorphism ring is k, so it is
indecomposable. Apply the splitting to 1. It belongs to either U
or V. A tensor ideal containing 1 is all of T. Therefore U=0 or
U=T.

If U=0, all objects of C are projective and (1) gives C=proj H.
If U=T, every finite module is stably isomorphic to one in C.
Stable isomorphism over a self-injective finite-dimensional algebra
identifies the nonprojective indecomposable summands; since C is
summand-closed and contains proj H, this gives C=mod H. If H is
semisimple, (1) already gives C=proj H=mod H.

The covariantly finite case follows by applying the same argument to
finite left H-modules under k-linear duality. This proves the three
possibilities, including C=0, for every extension-closed two-sided
tensor ideal over every finite-dimensional Hopf algebra.

## Locality supplies the tensor-ideal condition

If H is local, its only simple module is the tensor unit k. Fix X∈C
and any finite Y. Tensor a composition series of Y with X on either
side. The resulting successive quotients are all isomorphic to X.
Extension closure gives X⊗Y,Y⊗X∈C. Thus every extension-closed C
over a local Hopf algebra is automatically a two-sided tensor ideal.
The preceding arguments prove the theorem.

One consequence is the known nonvanishing theorem
Ext¹_H(M,M)≠0 for every nonprojective finite M over local H. Indeed,
if that Ext group vanished, add M would be extension-closed and all
of its objects relatively projective; (1) would force M projective.
The classification and the absence of an approximation hypothesis
in (1) are the assertions proved here. No novelty claim is made.

## Why local self-injectivity alone does not suffice

Böhmler and Marczinzik give a thirty-dimensional commutative local
self-injective F₂-algebra R and a thirty-one-dimensional indecomposable
nonprojective M with

```
Ext¹_R(M,M) = Ext²_R(M,M) = 0,     Ext³_R(M,M) ≠ 0.
```

Consequently add(R⊕M) is a rigid functorially finite extension-closed
subcategory with exactly two indecomposable relative projectives and
two indecomposable relative injectives. It strictly contains proj R
and is strictly smaller than mod R. For example the unique simple
has nonzero self-Ext¹, since dim(rad R/rad²R)=14, and cannot belong
to this rigid subcategory. This refutes extending the classification
or equality (1) from local Hopf algebras to arbitrary commutative
local self-injective algebras. It does not refute AUS-036.

The same failure persists after every field extension F₂⊆K:
self-Ext vanishing commutes with scalar extension, R_K remains local
and symmetric of dimension thirty, and M_K has dimension thirty-one
and is not free. Thus add(R_K⊕M_K) still lies strictly between
proj R_K and mod R_K. Indecomposability of M_K, and hence the exact
count two, is asserted only over F₂.

The subsequent [Betti-growth argument](2026-09-12-074115-betti-growth-excludes-the-commutative-rigid-syzygy-orbit.md#absolute-indecomposability-and-field-extension)
proves absolute indecomposability using the source's dimensions
dim M=31 and dim End(M)=47. It therefore extends the exact count
two to every field of characteristic two.

## Sources and verification

- René Marczinzik, *Upper bounds for dominant dimensions of
  gendo-symmetric algebras*,
  [arXiv:1609.00588v1](https://arxiv.org/abs/1609.00588v1).
  Local `references/items/arxiv/1609.00588v1/source/arxiv-source.tex`:
  finite-dimensional right-module conventions at lines 160–163;
  finite-Hopf inputs at lines 429–445; theorem `tachtheo` and its
  proof at lines 447–456. The latter is exactly the local-Hopf
  nonvanishing statement just recovered. The tensor-adjunction
  argument uses the k-linear Hom module; the displayed item (ii)
  in the source has a Hom_A/Hom_k typographical mismatch. Our proof
  of (1) instead uses the explicit free-module isomorphism above.
- Bernhard Böhmler and René Marczinzik, *Tor and Ext vanishing
  results for commutative Artinian rings*,
  [arXiv:2608.09701v1](https://arxiv.org/abs/2608.09701v1).
  Local `references/items/arxiv/2608.09701v1/source/Mainfilenew_revised_1_.tex`:
  theorem at lines 833–838; algebra and radical layers at 885–907;
  module presentation and indecomposability at 909–941;
  Ext¹ and Ext² dimensions at 943–963; Ext³ nonvanishing at 1120.
  The source proves the example computationally, with its Magma
  script and a stated independent GAP/QPA check. Those calculations
  were not rerun here. The consequence for add(R⊕M) and the
  scalar-extension observation are agent deductions.

The existing local catalog was checked before discovery. Both exact
versioned sources were already available, so no new source download,
PDF extraction or rendering was needed. The proof was checked for
the noncocommutative case: both tensor ideals, both tensor duals,
and the bijective antipode are used with their indicated order.
No computational data files were produced.

## Canonical implications

The local-Hopf class of AUS-036 is settled over every field, with one
relative indecomposable of each kind for every nonzero C, even without
functorial finiteness. Either approximation property gives the stronger
classification. The tensor-ideal theorem applies to arbitrary finite
Hopf algebras under its explicit closure hypothesis. These results do
not cover arbitrary algebras over F₂, C or an algebraically closed
field. In particular, the general product-to-sum Ext gap and the
full-strength symmetric three-simple reduction remain open.
