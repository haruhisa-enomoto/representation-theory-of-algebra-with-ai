# Ranks and integral windows from the ordinary quotient of a syzygy-finite algebra

Date: 2027-01-01T04:23:59+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Two intrinsic descriptions

Let A be a finite-dimensional k-algebra over any field. Suppose
A is syzygy-finite, meaning Ω^b of every finite **right**
module belongs to add G for some b≥0 and fixed finite G.
Write D=Dᵇ(mod-A), let B be any thick subcategory containing
the perfects, and write

    D → T_A=D/per A → T=D/B,               q:D→T.

There are two conclusions involving only the **ordinary**
k-linear triangulated quotient T. Neither description requires
a choice of enhancement, a marked object, a finite list of
modules in A or the algebra itself as part of the input
from T. Only the proof uses those choices.

**Theorem 1.** Write mod T for the category of finitely presented
contravariant k-linear functors to k-spaces. Use h_X=Hom_T(−,X).
For every nonnegative real-valued function λ on isomorphism
classes of mod T additive on short exact sequences take the
following function on arrows f of T.

    ρ(f) = λ(im h_f).                                                    (1)

Pullback by q identifies this cone, linearly and homeomorphically
for pointwise convergence, with the face R(D;B) of the
[common cone theorem](2026-12-24-035234-the-two-syzygy-actions-as-faces-of-a-single-cone-of-ranks.md).
That is the face vanishing on identities of B inside the
pointwise closed cone of the functions rank Hom_D(P,−) for
perfect P. The identification respects shift.

**Theorem 2.** Use the same positions and sizes as in the
[theorem for enhanced quotients](2026-12-24-061534-keeping-every-position-of-a-family-of-resolutions-in-a-dg-quotient.md).
Explicitly take a translation-invariant proper filter on
I×ℤ and positive integers n_{ij} with adjacent ratios
uniformly bounded above and away from zero. Call members
of the filter large. Use the split abelian category V of
arrays of finite k-spaces of sizes O(n_{ij}) on a large set,
with maps modulo agreement on a large set, and
(τV)_{ij}=V_{i,j+1}.

Consider all covariant k-linear homological functors

    H:T→V,                  H(−[1])≅τ H(−).

Here homological means sending each triangle to an exact
sequence on all successive shifts. Record on each arrow
the array of ranks of H on it, modulo agreement on a
large set, allowing that set to depend on the arrow.

Under pullback by q these records are **exactly** the
arrays on arrows f of D

    ( rank H^j(f⊗_A Q_i) )_{i,j},                                      (2)

where Q_i are complexes of finite projective left modules
of term size |Q_i^j|=O(n_{ij}) on a large set and (2)
vanishes on identities of B. Tensor uses total complexes
and bounded tests. The Q_i can always be chosen minimal
and supported on any prescribed large set.

The second theorem gives integral data at the given positions,
without normalization. It includes families on tails and
families of finite intervals with the filter obtained by
removing constant-width boundary strips. Both theorems
apply also after killing the injectives or any other
additional collection in D.

For comparison the existing
[real rank reconstruction](2026-12-24-053749-recovering-the-face-of-ranks-from-the-dg-quotient-alone.md)
and the integral reconstruction cited above allow arbitrary
algebras and arbitrary thick subcategories. Here the
hypotheses allow ordinary additive functions and ordinary
homological functors to suffice.

## 2. A fixed list for all ordinary homological functors

Use C for the stable category of finite right A-modules,
underline for its Hom, and Σ⊣Ω on C, where
Σ=Tr_{Aᵒᵖ} Ω_{Aᵒᵖ} Tr_A and Tr is stable transpose.
See [the adjunction formula](2026-12-24-065404-passing-a-left-triangle-functor-to-the-other-side-of-the-algebra.md#1-right-triangles-and-transpose),
using the other hand. Put E=Σ^b G. Then Σ^b of every module
belongs to add E stably. Indeed Σ^b X is a retract of
Σ^b Ω^b Σ^b X by the adjunction. We may and do take G
to be the sum of the indecomposable types occurring in
b-th syzygies, ignoring projectives. It follows that
add E is closed under Σ since Σ^{b+1} X belongs to add E
for every X.

For any covariant k-linear homological functor H:T_A→Vect_k,
with no dimension restriction, its restriction to C is a
filtered colimit of functors

    Hom_under(Z,−),                  Z∈add E.                           (3)

To see this, first recall that H is a filtered colimit of
covariant representables. Pairs of an object and an element
give the maps to H by Yoneda. Use sums to include two chosen
elements, and complete a difference of parallel maps to a
triangle to coequalize by lifting the element through the
preceding map. The same lifting shows that a map killed by
the given element becomes zero at a later stage.

For a representable use a module Y and a shift s to express
its representing object as q_A Y[s]. On a module M, the
stable Hom colimit gives

    Hom_{T_A}(q_A Y[s],q_A M)
         ≅ colim_{r≫0} Hom_under(Ω^{r−s}Y,Ω^r M)
         ≅ colim_{r≫0} Hom_under(Σ^r Ω^{r−s}Y,M).                       (4)

Here the shifts use q_A Ω≅q_A(−)[−1]. For the colimit see
§3 of [the local separability criterion](2027-01-01-035755-local-separability-in-the-singularity-category-is-left-right-symmetric-and-forces-finite-syzygy-type.md).
The last representing objects lie in add E for r≥b.
Filtered colimits of such functors are closed under
filtered colimits. Alternatively, the two consequences
below follow at each of the two colimit steps separately.

Let Γ=End_C(E). Evaluation on E and composition give

    H(E) flat as a left Γ-module,
    Hom_under(E,M)⊗_Γ H(E) → H(M) an isomorphism                        (5)

naturally on every finite module M. Here H(M) abbreviates
H(q_A M). Both assertions hold on (3) by sums and summands
and pass to filtered colimits. If E=0 all these functors
vanish. In particular the restrictions of all covariant
representables of T along q satisfy (5), since T_A→T
is exact.

There is a useful variant with P any finite module containing
E in add P. Then H(P) is a flat left End_C(P)-module and
the second assertion holds with P in place of E. Furthermore
for any finite right End_C(P)-module N with N e=0, where e
is the idempotent for E when P=E⊕P', one has N⊗ H(P)=0.
Indeed that assertion holds for each of the projectives
Hom_under(Z,P) in (3).

## 3. From the face to additive functions

For clarity, mod T is abelian since kernels of maps in
presentations can be computed using weak kernels in T
from triangles. Every finitely presented functor there
is im h_f for some f, by completing its presentation
arrow to a triangle. For any covariant homological functor
H:T→V' with V' a k-linear abelian category there is an
exact functor on mod T sending h_X to H(X). Define it
by cokernels on presentations, using lifts for maps.
Projective resolutions of presented functors can be taken
from the long representable sequences of triangles. After
applying H these are exact in positive resolution degrees,
which gives exactness of the extension, for example by
comparing with horseshoe resolutions.

Any rank in R(D;B) gives (1). One way to see necessity
uses the already proved enhanced real rank reconstruction,
§§1–3 there. A face point is realized as ranks of a
covariant homological functor on T to the category of
finite projectives over a matrix rank ultraproduct.
Indeed take cohomology in degree zero of the dg functor
there. This coefficient category is split abelian, and
the size of its objects is nonnegative and additive.
Apply the preceding paragraph and take size to get λ.
Only the existence direction of that reconstruction is
used. Equivalently one may take the pointwise approximating
representables with their normalizing denominators and
pass directly to vector spaces modulo negligible rank.

## 4. Every additive function gives a face point

Fix λ as in Theorem 1, an integer n and finitely many
stable maps g between finite modules at A. Let P=E⊕P'
include all their sources and targets in add P. Put
Λ=End_C(P). There is an exact functor

    finite right Λ-modules → mod T,
    N ↦ N⊗_Λ Hom_T(−,qP[n]).

Indeed the values of the left Λ-module in this formula
are flat by the variant in §2 applied to shifted covariant
representables, and finite presentations give finite
presentations by representables. The functor kills modules
with N e=0, for e cutting out E. It carries the image
of Hom_under(P,g) to the image of h_{qg[n]}, by exactness
and the identifications on projectives.

Pulling λ back to this length category gives a nonnegative
sum of the composition multiplicities of the simples
supported on E. If E_i range over the indecomposable
summands of E without repetition, we obtain

    ρ(qg[n]) = ∑_i c_i rank Hom_under(E_i,g),            c_i≥0,        (6)

simultaneously for the chosen maps. Indeed evaluation
at a primitive idempotent for E_i counts the multiplicity
times the dimension of its endomorphism division algebra,
which is absorbed in c_i. The coefficients are allowed
to depend on n and the chosen finite list.

Now take any finite list of derived arrows f of D. Use
bounded above projective resolutions of the sources and
targets and chain representatives. For a sufficiently large
common n, passing to the cokernels in degree −n gives
stable module maps g with q f identified with q g[n].
Moreover for any finite left module L,

    H^{−n−1}(f⊗ᴸ_A L) ≅ Tor₁^A(g,L)

as maps. Both facts follow by brutal truncation retaining
degrees ≤−n. The discarded terms are perfect and the
truncation computes cohomology in degree −n−1 after
tensoring. Recall also

    Hom_under(E_i,g) ≅ Tor₁^A(g,Tr_A E_i)

by the transpose formula, for example §4 of the local
separability criterion. Thus on this finite list ρ(q f)
is a nonnegative combination of ordinary derived ranks.
Indeed each tensor rank just obtained is the rank of the
contravariant Hom map into (D_k Tr_A E_i)[n+1], by
k-duality D_k. By the common cone theorem that rank lies
in R(D). Taking the pointwise closure proves membership
of the pullback in R(D), and it vanishes on B by definition.

Every arrow of T is given by a roof, and composition with
an isomorphism preserves the image up to isomorphism.
Thus pullback is injective and both it and its inverse on
the face are continuous, coordinate by coordinate. Formula
(1) and its inverse also have this property since every
object of mod T is such an image. The shift assertion is
immediate by reindexing. This proves Theorem 1.

## 5. Ordinary homological functors with array values

Let H as in Theorem 2 be given, pulled back to T_A. Then
there are families of finite modules Z_{ij} in add E, with
sizes O(n_{ij}) on a large set, such that

    H(M) ≅ ( Hom_under(Z_{ij},M) )_{ij}                                (7)

naturally on C. Here add E may be taken with projective
summands deleted.

First, composition with any Hom_V(W,−) gives a k-space
valued homological functor since V is split abelian. Apply
(5) to all these functors. Since all tensor products against
a fixed finite Γ-module are computed by finite presentations
and Hom_V(W,−) is exact, the evaluation formula in (5)
holds in V. Also

    Tor₁^Γ(N,H(E))=0

in V for each finite right Γ-module N, computed on the first
three terms of a projective resolution. This follows by
the same argument and detection by all W.

Use the finite multiplication table of Γ to realize H(E)
by actual finite left Γ-modules M_{ij} on a large set.
There is one common large set on which all the Tor tests
for simple right Γ-modules hold. Thus M_{ij} is projective
there, by minimal projective resolutions over Γ. Write
M_{ij}≅Hom_under(Z_{ij},E) for Z_{ij}∈add E by Yoneda.
Choose zero elsewhere. The size bound follows because
each indecomposable summand of Z_{ij} contributes at least
one to the dimension at E. Using the evaluation formula
gives (7).

Naturality in M, compatibility of H with shift, and
Σ⊣Ω give

    ( Hom_under(Z_{i,j−1},M) )_{ij}
        ≅ H(Ω M) ≅ ( Hom_under(Σ Z_{ij},M) )_{ij}.

Both representing lists belong to add E stably. Testing
at E with its finite multiplication table thus gives
actual isomorphisms Z_{i,j−1}≅Σ Z_{ij} in C on a common
large set. In particular, putting X_{ij}=Tr_A Z_{ij},
we have

    X_{i,j−1} ≅ Ω X_{ij}                     stably on a large set.     (8)

Minimal transposes have linearly bounded sizes by the first
two projective covers.

## 6. Making the projective complexes

Set Y_{ij}=Ω X_{i,j+1}. Then Y_{ij} is stably isomorphic
to X_{ij} on a large set by (8). Since one further minimal
syzygy turns stable isomorphism into ordinary isomorphism,

    Y_{ij} ≅ Ω Y_{i,j+1}

by actual isomorphisms on a large set. Choose Q_i^{j+1}
to be the projective cover of Y_{ij}, meaning its domain.
Use the differential

    Q_i^{j+1} → Y_{ij} ≅ Ω Y_{i,j+1} ↪ Q_i^{j+2}

where the indicated isomorphism is chosen and zero elsewhere.
All squares of the differential are zero by construction.
The terms have the required size by the bounded adjacent
ratios and the bound on covers. The complexes are minimal
and exact on a large set. One can set all terms outside
any prescribed large set to zero and use zero arrows at the
new cuts, without changing the assertions on a large set.
Here and for any fixed finite number of neighbouring positions
use translation invariance and finite intersections.

By the local resolution segment at j we now have naturally
on finite module maps

    ( H^j(M⊗_A Q_i) )_{ij}
       ≅ ( Tor₁^A(M,Y_{ij}) )_{ij}
       ≅ ( Hom_under(Z_{ij},M) )_{ij}.

This gives the required maps of H by (7). Exactness on
a large set implies that the tensor homological functor
to V kills the perfects and descends to T_A. Every fixed
arrow of T_A is isomorphic as an arrow to a shift of a
module map by (4) and common truncation. Thus equality
of rank arrays on modules gives equality on T_A by the
shift relation. In particular identities of B have zero
arrays, yielding (2).

Conversely a family as in (2) gives a homological functor
D→V commuting with the shifts. Bounded acyclic tests have
acyclic total complexes by termwise projectivity and the
finite width in the test direction. The size bound uses
only a fixed finite number of neighbours for a fixed test.
Zero arrays on identities of B mean the functor vanishes
on B, hence it factors through T by exactness. As in
Theorem 1 the ranks on roofs are determined by pullback.
This proves Theorem 2.
