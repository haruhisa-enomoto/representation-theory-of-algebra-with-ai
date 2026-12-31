# Magnitude of finite hereditary torsionfree classes

Date: 2026-12-31T17:48:14+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent, without independent audit or owner check

## Statement

Over an algebraically closed field k, let C be a faithful hereditary
torsionfree class in the finite-dimensional right modules of a finite-
dimensional algebra A. Thus C contains A, and C consists of modules with
socle supported on a set J of simple modules. Suppose C has only finitely
many indecomposables. Then the magnitude of C, using the Hom dimensions
between its indecomposables, satisfies

    χ(C) ≥ |J|.                                                   (1)

The algebra A can have infinite representation type. By duality the
corresponding statement holds for finite cofaithful torsion classes with
Serre torsionfree complement. Equivalently, every finite-dimensional
Auslander-regular algebra Γ of global dimension at most two satisfies

    χ(proj Γ) ≥ # indecomposable projective-injective Γ-modules.

Indeed Iyama's realization theorem and the [boundary count of Claim 35](2026-09-12-200023-auslander-regular-magnitude-and-monomial-branching.md)
identify that formulation with (1). We use no claim that radical layers
of A split, or that C contains every A-module.

## 1. Preliminaries on positive additive functions

We can and do use basic A. Write θ⁺ and θ⁻ for the middle terms of the
right and left τ-sequences, τ⁺ and τ⁻ for the opposite ends, and
Φ⁺=1−θ⁺+τ⁺, Φ⁻=1−θ⁻+τ⁻. A positive additive function d on a finite
τ-category means a positive integral function on indecomposables, extended
additively to sums, whose defects d Φ⁺ and d Φ⁻ are nonnegative and
supported on τ-projectives and τ-injectives respectively. Its positive
right and left defect sets are denoted by d⁺ and d⁻.

We use Iyama's results listed below. A Hom-finite k-linear Krull–Schmidt
τ-category with finitely many indecomposables and a positive additive
function is strict and admits a faithful hereditary torsionfree realization.
In this realization the τ-projectives are the ambient projectives, and
d⁺ consists precisely of the projectives with allowed simple top. In
particular its cardinality is b=|J|, independent of the positive additive
function. The realizing algebra can be taken finite-dimensional over k,
since the minimal realization uses evaluation at the sum of the
τ-projectives, with target the modules over its endomorphism algebra.
These statements apply also to the opposite category.

If N counts indecomposables, a arrows with multiplicity and t nonzero
translated pairs, [Claim 33](2026-09-12-190320-magnitude-of-finite-tau-categories.md)
gives

    H⁻¹=Φ⁺,                  χ=N−a+t.                            (2)

For i∈J, with P_i its projective cover and I_i its ambient injective hull,
the possibly vanishing function

    d_i(M)=[M:S_i]=dim Hom(P_i,M)=dim Hom(M,I_i)

has defects [X=P_i] on the right and [X=I_i] on the left. This follows
from the strict τ-sequences by evaluating the two representables. Their
sum over i∈J is positive. More generally the right defects determine the
function uniquely by invertibility in (2).

We will use the quotient by all objects supporting value zero of a
nonnegative function d satisfying the same defect equations (nonnegative,
supported at the appropriate boundaries). Remove those indecomposables and
factor by maps through them. Iyama's factor theorem retains the arrows
between survivors, deletes removed summands in middle terms, and retains
a translated pair with both ends surviving provided the middle term
survives. This last proviso is automatic here, since in each interior
mesh the value of the middle term is the sum of those at its ends.
Consequently d descends to a positive additive function with precisely
the old defects on surviving vertices. Each positive-defect vertex
survives. The quotient category therefore again admits the realization
above. This argument gives strictness even if strictness under arbitrary
factor categories is unavailable.

## 2. Deletion in a directed category

Assume first that C is directed. Choose i∈J with

    [I_i:S_j]=0         for j∈J other than i.                     (3)

Such a choice exists. In a topological order of the projectives P_j for
j∈J, with nonzero nonisomorphisms pointing forwards, take P_i last.
Indeed [I_i:S_j]=dim Hom(P_i,P_j), by evaluation and duality.
Set E=S_i and d=d_i. Let S be the full subcategory of C on d=0 and
D=C/[S]. The induction parameter for (1) on S is b−1. To see this, S is
the class of modules over A/Ae_iA with socles supported on J minus i.
For faithfulness one may further divide by the annihilator of an additive
generator of S. The regular module of the resulting algebra embeds into
a finite sum of copies of this generator, so belongs to S. Its allowed
simple modules remain exactly the b−1 indicated ones. Directedness and
finiteness persist. Use χ(0)=0 when b=1.

The category D is directed and has a positive additive function d with
both defects singletons of value one. Thus by the [directed one-simple
bound, Claim 38](2026-09-12-202725-torsionfree-magnitude-localization-and-nakayama.md)
applied to its faithful realization,

    χ(D) ≥ 1.                                                     (4)

We also need d(Z)=1 for every τ-projective or τ-injective Z of D.
Here is a direct verification. In a faithful realization with one allowed
simple E', the right defect fixes d as the multiplicity of E' by (2).
For an ambient indecomposable projective Z and I'=I(E'), there is at
most one dimension of maps Z→I'. The nonzero images are indecomposable
since their socle is simple, and they lie in the torsionfree class.
Two maps with isomorphic images are proportional. Indeed the induced
isomorphism of images extends to an endomorphism of I' by injectivity,
and the resulting epimorphism from Z onto the second image lifts along
the other epimorphism by projectivity of Z. Both endomorphisms obtained
are nonzero scalars by directedness. Finiteness of the images up to
isomorphism over an infinite field now proves the assertion. Positivity
gives value one. Apply the same argument to D opposite for τ-injectives.

Let c be the sum over indecomposables V,W of S of

    dim Irr_S(V,W) − dim Irr_C(V,W),

which are nonnegative differences, since only factorizations disappear
under restriction. Let r count almost split sequences in S which are
not almost split in C. Then

    χ(C)=χ(D)+χ(S)+c−r.                                          (5)

Here are the counting details. Interior τ-sequences in C and S are
ordinary short exact almost split sequences in their respective classes.
Indeed the kernel of a sink belongs to the class by submodule closure,
and at a nonprojective the projective cover factors through the sink,
which is then surjective. Use the faithful quotient for S if needed.
Short exactness of maps between S-objects is unaffected by this quotient.
Pairs with both endpoints in S have middle term there and are exactly
the inherited almost split sequences of S. Pairs with both endpoints
outside S count t(D). A pair with one endpoint in S and the other outside
has that other endpoint on a τ-boundary of D, with value one. Additivity
gives exactly one middle occurrence outside S. It contributes exactly one
arrow crossing the partition at the S-endpoint. Conversely every crossing
arrow is so obtained. At a τ-projective in S, the right defect forces
the d-value of the whole incoming middle to be zero, and dually for
τ-injectives in S, so a crossing cannot use a missing sequence. Therefore,
with z crossing arrows, a(C)=a(D)+a(S)−c+z and
t(C)=t(D)+t(S)−r+z, proving (5).

## 3. An extension forcing a new arrow

We prove c≥r. The need for (3) comes at the very end of the argument.
For any module M let RM be its largest submodule with no E composition
factor. Every nonzero submodule of M/RM has E as a composition factor.
Thus M/RM embeds into a sum of copies of I_i, in particular it belongs
to C. For M∈C the submodule RM belongs to S.

Take an almost split sequence in S ending at Y. Its nonsplit
epimorphism implies Y is nonprojective in C. Write the C-sequence as

    0 → T → V → Y → 0.

Then restriction gives the almost split sequence in S,

    0 → X=RT → U=RV → Y → 0.                                    (6)

In fact RV→Y is right almost split by factoring maps from S, and it is
surjective because the original S-sequence factors through it. It has
no section. Its kernel RT is nonzero. For Q=T/RT we have Hom(Y,Q)=0.
Also Ext¹_A(Q,T)=0. Otherwise a nonsplit extension of Q by T belongs
to C by extension closure, and its first map factors through T→V.
The induced map Y→Q vanishes, so the map from V into the extension
lands in T, splitting T→V. This contradiction proves the vanishing.
Now End(T)→Hom(RT,T)=End(RT) is onto, so RT is indecomposable.
A redundant summand of RV→Y would split its kernel as that summand plus
the nonzero kernel of a nonsplit epimorphism, which proves minimality.
This proves (6) without replacing relative stable Hom by ordinary Hom.

If the sequence is new, T is outside S, so Q≠0. The extension

    0 → X → T → Q → 0

defines a nonzero ξ∈Ext¹_A(Q,X) since T is indecomposable. By (3), Q
has no allowed composition factors except E, while Y belongs to S.
Therefore Hom(Q,Y)=0, since any nonzero image in Y has a simple
submodule in J minus i. Applying Hom(Q,−) to (6) shows that ξ stays
nonzero in Ext¹_A(Q,U).

Decompose V=V_in⊕V_out according as its indecomposable summands are in
or outside S. The image of ξ on V_in is zero because X→U→V_in extends
across X→T. Consequently R V_out is nonzero. Comparing the multiplicities
in the minimal sinks V→Y and U=V_in⊕R V_out→Y gives at least one new
irreducible occurrence ending at Y. Different new sequences have
different right endpoints. Hence c≥r.

Together (4) and (5) give χ(C)≥χ(S)+1. Induction proves (1) in the
directed case. This proves the deletion estimate at any i satisfying
(3) in that case, without requiring it at all vertices.

## 4. Removing directedness by finite height intervals

Use the AR quiver of C and an integer m>0. Choose a fixed H₀≥0 so that
all radical layers above H₀ vanish. First repeat the quiver at heights
modulo M=m+H₀+3, with arrows rising one step and τ⁺ lowering two,
retaining all multiplicities and boundary marks. Take the split complete
mesh category over k for this translation quiver.

For clarity, this category is finite and strict. Iyama's radical-layer
recursion starts with θ₀=1, θ₁=θ⁺ and uses

    θₙ(v)=(θ⁺θₙ₋₁(v)−τ⁺θₙ₋₂(v))₊.

At a vertex (X,h), layer n is exactly the old layer at X placed at
h−n, by induction, including the coordinatewise positive part. Hence
termination holds with the same H₀. Proposition 4.2 gives artinianness,
and the additive generator has finite-dimensional endomorphism algebra,
since its semisimple quotient is a finite product of k. The pullback of
Σ_{i∈J}d_i is positive additive with right defects one at each (P_i,h),
i∈J, and vanishing elsewhere. The mesh category therefore has a faithful
hereditary torsionfree realization by Section 1. In particular the
objects (P_i,h) are projectives with allowed simple tops.

Let u be the sum of the functions dim Hom((P_i,h),−) over i∈J and
0≤h<m in this cyclic category. Each function has the two-sided defect
property by the faithful realization. Quotient by the zero set of u
as in Section 1. The resulting category C_m has exactly mb positive
right defects, one for each chosen projective. Moreover:

- Any surviving vertex has height in [0,m−1+H₀]. This follows from the
  layer formula and the chosen heights of the projectives.
- Every vertex at heights H₀ through m−1 survives. Indeed each original
  X has Hom(P_i,X)≠0 for some i∈J. A nonzero radical layer n of that Hom
  gives a map from (P_i,h−n) to (X,h) and 0≤h−n<m.

Hence C_m is directed. Its quiver has no wraparound arrows, and the
radical is nilpotent. Away from a bounded number of end heights it
has exactly the original vertices, incoming arrows and translated pairs
per height. In particular N(C_m)=mN(C)+O(1) and the same estimates hold
for a and t, with errors bounded independently of m. By (2) and the
directed case,

    mχ(C)+O(1)=χ(C_m) ≥ mb.

Divide by m and let m tend to infinity. This proves (1).

## Source details

- O. Iyama, *The relationship between homological properties and
  representation theoretic realization of artin algebras*,
  [arXiv:math/0307392v1](https://arxiv.org/abs/math/0307392v1),
  `references/items/arxiv/math0307392v1/source/TAU4new.tex` lines
  401–419 (factor category, mesh category, additive functions, radical
  layers), 474–475 and 544–560 (minimal realization and strictness),
  575–589, 640–675 (Theorem 3.1 and §3.2 including the two boundary
  identifications), 817–840 (translation quivers and Proposition 4.2).
- Iyama, *τ-Categories II*, §1.4 for factor sequences, with the
  zero-middle qualification in [F1, input I1](2026-09-10-211227-frozen-research-proof.md).
  See also [the checked locators](2026-08-28-204419-iyama-import-verification.md).
- The directed one-simple input is [the earlier proof, §4](2026-09-12-202725-torsionfree-magnitude-localization-and-nakayama.md).
  The comparison in §3 adapts the restriction argument of
  [the module proof](../SIMPLIFIED-PROOF.md) to the relative situation,
  using Q itself as the first Ext variable. The cyclic layer argument
  is analogous to [the Artin equidistribution proof, §3](../../op-invariance/notes/2026-12-15-222135-quotient-submodule-equidistribution-artin-algebras.md).

## Canonical implications

Claim 36 is proved/agent. The sharper comparison with the magnitude of
the abelian localization and its proposed equality criterion do not
follow from the bound above. The one-simple and Nakayama results retain
their additional equality information.
