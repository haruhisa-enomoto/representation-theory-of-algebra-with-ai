# One Hall commutator returns to the same full class and builds projective bundles

Date: 2026-12-16T15:22:38+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use the [coherent heart](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md) 𝓗 and its
[rank-two stability](2026-12-16-111239-a-pseudo-anosov-serre-functor-and-harder-narasimhan-filtrations.md) over k. Let P=S_p and D=S_o
be the first two simples of A-mod at the initial stage, Φ the twist
restricting to F on that stage. Denote by e_i the classes of the
simples in the **full** K₀(𝓗)=ℤⁿ.

There is a particularly short recurrence on objects. Start with
W₀=D. At each step take **any nonsplit extension**

    0 → Φ⁻¹ W_{j−1} → W_j → P → 0.                                (1)

**Theorem.** Every W_j is absolutely stable of the same full class
e_o. Distinct steps have disjoint isomorphism classes. Each step
parametrizes the extensions in (1) by the lines of an extension
space. Its dimension h_j is independent of the earlier choices.
Explicitly, set

    m₀=0,    m₁=1,    m_{j+1}=(σ+2)m_j−m_{j−1},
    u_j=m_j−m_{j−1},                 h_j=n u_j−2m_{j−1}   (j≥1).

Over algebraically closed k of characteristic zero these give
**open and closed connected components** of the [stable moduli
scheme](2026-12-16-151230-one-step-stability-and-a-projective-exhaustion-of-the-moduli.md) of full class e_o. Starting with a point, the
j-th component is a projective bundle with fibre ℙ^{h_j−1} over the
preceding one. In particular these are smooth projective rational
varieties of dimensions

    d_j = Σ_{r=1}^j (h_r−1)  ≍  λ^j,        λ+1/λ=σ+2,   λ>1,         (2)

with d₀=0. This strengthens the unboundedness for [Kronecker
components](2026-12-16-151415-projective-kronecker-components-at-one-charge-and-the-extensions-between-them.md) which used different lifts of a fixed
numerical class. The class e_o is the class of a single simple
in the original finite heart.

Over a finite field of size Q let [Z] denote a basis vector of the
ordinary untwisted Hall algebra of 𝓗, with left factor the quotient.
On this algebra set

    L(a) = [P] Φ⁻¹(a) − Φ⁻¹(a) [P].

Then Lʲ([D]) is exactly the sum of all the isomorphism classes at step
j, with coefficient one. Its support size is

    ∏_{r=1}^j (Q^{h_r}−1)/(Q−1).                                    (3)

Thus one homogeneous piece of the full K₀ grading contains an infinite
linearly independent sequence given by a single returning operation.
In particular the sum of the reciprocals of automorphism group orders
of stable objects even just of class e_o diverges. Each individual
product in the Hall algebra is finite.

## 1. Why the class and stability return

In the original matrix the o-column is the p-column plus e_o.
Consequently

    Φ⁻¹ e_o=e_o−e_p.

Use numerical coordinates (p,b), where b is the sum of the other
coordinates. The charges of the subobject and quotient in (1) are

    (−1,1),    (1,0).

They form a lattice basis. The subobject has smaller phase, since
p divided by the positive rank ρ=(1−1/λ)p+b increases with phase.
The ranks are 1/λ and 1−1/λ. The twist and its inverse preserve
stability and the ordering of phases.

Here is the general elementary argument for such adjacent directions.
If stable A₀,B₀ have charges forming an integral basis and the phase
of A₀ is smaller, every nonsplit extension of B₀ by A₀ is stable.
Indeed the phase of any subobject is at most that of B₀, by its
intersection with A₀ and image in B₀. A destabilizing subobject
would be in the closed sector from the sum to B₀. Its charge there
is a nonnegative integral combination of the two basis vectors.
Because its rank is strictly below the rank of the sum, it would
have to be on the B₀ ray. Equality of phases with B₀ forces the
intersection with A₀ to vanish and the image to be B₀, splitting
the extension.

Conversely in an extension with those charges, if the middle term
and B₀ are stable, so is A₀. A destabilizing proper subobject of
A₀ would have phase between A₀ and the middle term with strictly
smaller rank than A₀, again impossible in that unimodular cone.
Any nonzero map from a stable object of the sum class to B₀ is
onto, by applying the same observation to its image between the sum
and B₀. This argument uses the lattice of charges and positivity
of rank, with no discreteness of the ranks themselves. It applies
after scalar extension. For the comparison with empty triangles in
the elliptic Hall algebra see [Burban–Schiffmann](https://arxiv.org/abs/math/0505148v2),
local arxiv-source.tex lines 2362–2378. Here we will use individual
objects and an untwisted product.

## 2. Rigidity and the size of the choice at each step

Write the j-th step at **stage j**, so that E_j=Φ^j W_j is an
ordinary module. Then E₀=D and (1) becomes

    0 → E_{j−1} → E_j → B_j → 0,         B_j=Fʲ P.                   (4)

All extensions are already there, because the finite stages are full
and extension closed. This follows from full faithfulness on first
extensions and exactness of F, or by representing an extension at
a common stage. The needed elementary pairings are

    Hom_A(D,B_j)=Ext¹_A(D,B_j)=Hom_A(B_j,D)=0     (j≥1),
    Ext¹_A(B_j,B_i)=0                            (i,j≥1),
    dim Hom_A(B_j,B_i)= 0      for j<i,
                       1      for j=i,
                       u_{j−i} for j>i.                            (5)

Use the [two unit calculations](2026-12-16-151415-projective-kronecker-components-at-one-charge-and-the-extensions-between-them.md#1-two-objects-and-all-the-extensions-between-them)
and generation at o by p. For the last two lines cancel common
powers of F. Maps and first extensions from P to a positive image
vanish by the [source calculation](2026-12-16-144210-a-contraction-for-complete-resolutions-and-cm-free-counterexamples.md#2-why-the-first-two-columns-vanish).
For maps to P use injectivity of the source simple and read the
source coordinate. For clarity, (B_j)_p has dimension u_j and
(B_j)_o has dimension m_j. The latter follows by summing the former
from 1 to j, and the former follows from the displayed recurrence or
the two-dimensional matrix g.

Consequently E_j is an extension of V_j=⊕_{r=1}^j B_r by D. The
submodule D is canonical, the whole o-socle, and V_{j−1}⊂V_j is
preserved by every automorphism by (5). Its preimage in E_j is
E_{j−1}. We also have

    Hom_A(E_{j−1},B_j)=Ext¹_A(E_{j−1},B_j)=0,
    Hom_A(B_j,E_{j−1})=0.                                          (6)

The first line follows by (5) and filtration. The second follows
from stability, since B_j has higher phase, by §1 in the common
stage. To use induction here only the stability of the preceding
object is needed.

Formula (3) of the Kronecker proof gives

    dim Ext¹_A(B_j,D) = (n+1)u_j−m_j.

Apply Hom_A(B_j,−) to the extension V_{j−1} by D. The incoming space
Hom_A(B_j,V_{j−1}) has dimension Σ_{r<j} u_{j−r}=m_{j−1}, where
1≤r<j. It injects by (6) and the outgoing first extension space with
V_{j−1} vanishes. Thus

    dim Ext¹_A(B_j,E_{j−1}) = n u_j−2m_{j−1} = h_j.

This is positive since m_j≥(σ+1)m_{j−1} for j≥2. All extensions
in (4) are computed by linear equations over the base field, so a
nonzero class remains nonzero under extension of scalars. Starting
with D now proves the construction and absolute stability. Both
ends have scalar endomorphisms. By (6) the map to B_j is unique
up to scalar, so isomorphism types over E_{j−1} correspond to
projective lines in the sense of one-dimensional subspaces, and
different preceding isomorphism types never coincide.

For j>0 the module E_j contains D, and by (5) no F-image does.
Thus j is the first possible stage for W_j. This proves disjointness
also from W₀. Finally m_j=(λ^j−λ^{−j})/(λ−λ⁻¹), proving (2).

## 3. The projective bundles are components

Work now over an algebraically closed field of characteristic zero.
For any j take the locus of extensions of V_j by D in the indicated
ordinary representation stack, with no stability condition yet.
As in the [open extension calculation](2026-12-16-151415-projective-kronecker-components-at-one-charge-and-the-extensions-between-them.md#3-why-these-are-whole-components)
this is open: D and V_j are rigid by (5), and maps and first
extensions from D to V_j vanish, giving unique infinitesimal lifting
of the submodule. The subobject and quotient are canonical in
families, and the flag V₁⊂⋯⊂V_j in the quotient is intrinsic by
(5). The flag can be formed locally after trivializing the rigid
quotient and descends by invariance under its automorphism group.

All these middle terms are A₁-modules in the notation of the
[one-step calculation](2026-12-16-151230-one-step-stability-and-a-projective-exhaustion-of-the-moduli.md#1-a-quotient-which-sees-everything-after-one-step).
Indeed modulo D the assertion holds, the only new entries are on
p→o and no linear combination of those arrows is killed on all
F-images. Subsequent arrows kill the added D. Thus for j≥1
stability in the finite stage is equivalent to stability in 𝓗,
since the slope r/p is m_{j+1}/m_j>λ and §3 of that calculation
applies. Stage zero is just D, stable also in 𝓗. By the two
directions of §1 applied to the recovered successive extensions,
the stable locus is precisely that given by (4) with each step
nonsplit. Conversely each such extension belongs to this open
by (5), since after removing D the sequence with quotient B_j
splits. On passage to a common later open chart in the moduli
theorem this is still an open substack: F is an open immersion
of representation stacks on the corresponding vectors, and
stability in 𝓗 is unchanged. The same applies at j=0, where the
ordinary representation stack at vector e_o has just the one
isomorphism type.

Inductively there is a universal family of the preceding E_{j−1}
over the preceding smooth projective base, starting with D. The
groups Ext¹_A(B_j,E_{j−1}) form a vector bundle there. For example
use a finite projective resolution of B_j. The first Hom vanishes
and the first Ext has constant dimension h_j, so the differentials
needed in degrees zero and one have constant rank over the reduced
base. This gives the bundle and base change for these groups.
Projectivize its lines. The tautological extension class gives an
extension by the preceding family tensored with the dual tautological
line. On affines this is the ordinary extension construction, and
on overlaps uniqueness preserving the end terms follows from the
vanishing of Hom_A(B_j,E_{j−1}), giving descent. Conversely the
intrinsic flag and a family of middle terms recover the preceding
family and the line, allowing the usual tensoring of a family by a
line bundle on the base. This identifies the resulting ordinary
moduli scheme with the projective bundle, including on infinitesimal
families.

The full class e_o is primitive. Its locus is open and closed in the
moduli for its numerical pair by the locally constant full class on
every chart. The above open immersions into it are closed as well by
projectivity and separatedness. The bundles are connected and smooth,
and rational by trivializing successively over dense open sets. Hence
each is a connected component as claimed.

## 4. The Hall operation

The heart over a finite field is finitary for the ordinary Hall
product, by finite Hom and first extensions in a common stage.
For (1) both cross Hom spaces vanish by (6), and extensions in
the other direction split. In the product [P][Φ⁻¹W_{j−1}] every
possible middle term has exactly one subobject of the prescribed
type with that quotient, by uniqueness of the map to P up to scalar.
In the other product only the direct sum occurs and has coefficient
one by the other Hom vanishing. Thus subtraction leaves precisely
the nonsplit middle terms. Recovery of all earlier steps prevents
any multiplicities from different inputs. Induction gives (3).
In particular log base Q of the support size is d_j+O(j), and the
growth rate of the logarithm is λ, the expansion on the numerical
lattice. All these classes have scalar automorphism group k^×.

## 5. The mixed first extensions

One can recover more than disjointness. For any two objects W_i,W_j
as above with i<j,

    dim Ext¹_𝓗(W_i,W_j) = d_j+j−i−1,
    dim Ext¹_𝓗(W_j,W_i) = d_i+n+1.                                 (7)

Within the same component the dimension is d_i for identical points
and d_i−1 for distinct points. For the latter assertion there is no
distinct pair when i=0.

Here is the computation. Work at stage j, putting k₀=j−i and
Z=F^{k₀} E_i. Distinct stable objects of the given phase have zero
maps. All extensions in the following calculation are first extensions
over A. For i<j, Ext¹(Z,B_r)=0 for every 1≤r≤j. If r≤k₀ use
injectivity of P after cancellation. Otherwise use (5) and the
filtration of E_i. The corresponding Hom dimensions are m_{j−r}
for r≤k₀ and 1+m_{j−r} for r>k₀ by (5), also when i=0.
Thus dim Hom(Z,V_j)=i+Σ_{u=0}^{j−1} m_u. Since the arrows to o
span Z_o, formula (3) of the Kronecker proof gives

    dim Ext¹(Z,D)=(n+1)m_j−1−Σ_{u=1}^j m_u.

Apply Hom(Z,−) to the extension of V_j by D. Its middle Hom is
zero. Subtraction gives the first line of (7).

For the reverse order Hom(D,Z) and Ext¹(D,Z) vanish. Thus the
extension dimension is the sum of dim Ext¹(B_r,Z). The terms for
r<k₀ vanish by the source test. At r=k₀ the dimension is n+1,
by applying Hom(P,−) to E_i and using (5) and the source test.
For r>k₀ the terms are dim Ext¹(B_l,E_i) with l=r−k₀≤i. These
are h_l−1, by the same computation as in §2 with V_i in place of
V_{l−1}: one extra scalar Hom at l is subtracted. Their sum proves
the second line. For two objects at the same step replace V_j by
its individual B_l in the first variable and use these h_l−1
values. In the exact sequence starting with maps from D to the
second middle term, its one-dimensional Hom receives the scalar
restriction precisely for identical points. This gives the stated
same-component dimensions.
