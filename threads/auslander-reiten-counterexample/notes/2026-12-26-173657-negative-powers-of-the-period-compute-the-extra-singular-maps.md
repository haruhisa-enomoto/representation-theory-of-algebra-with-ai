# Negative powers of the period compute the extra singular maps

Date: 2026-12-26T17:36:57+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

A change of variable t↦at+c on the arrows of a quiver describes
[ordinary derived maps](2026-12-26-163119-an-exact-sequence-for-extensions-after-a-change-of-period.md#1-the-polynomial-object) after passing
to periodic complexes. The answer on each vertex uses polynomials
in t. There is a complementary calculation of the singular maps.
Use exactly the same changes of variable on the negative powers
of t, now with maps of finite support as coefficients.

The proof uses coefficient extraction at t⁻¹. The change of
variable need not have commuting coefficients. We also obtain
the other half of the Gysin sequence. In §4 composition with one
extension tests full faithfulness on a category, with formulas
for every extra map in the singularity category.

## 1. The two objects over the original algebra

Use finite left modules over finite-dimensional k-algebras. Let
Γ be the diagram algebra of exact k-linear functors F_e on a
finite acyclic quiver. Write e:i→j for an arrow, A_i for a vertex
algebra and f_e:F_e Y_i→Y_j for a comparison of Y. Choose a common
even d≥2. At each vertex take d-periodic complexes, and on each
arrow take a [lift with the cycle property](2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#1-what-is-classified)
with parameters (c_e,a_e). Thus c_e is a d-extension of F_e by
itself through exact functors, and a_e an automorphism of F_e.
Call the diagram algebra Λ and write j for insertion of stalks
in position zero. In formulas on a single arrow omit e. Use

    O_A(X,Y) = RHom_A(X,Y),
    I_A(X,Y) = RHom_A(X,A) ⊗ᴸ_A Y.

The latter uses finite sums on the diagonals between projective
resolutions, giving the subcomplex of maps of finite support.
Write S_A(X,Y) for the quotient, whose cohomology calculates maps
in the singularity category for bounded objects, by [comparison](2026-12-25-182111-a-diagram-of-partial-injections-computes-the-maps-between-high-syzygies.md#4-what-changes-on-high-syzygies).
Use all modules to form unbounded derived categories.

**Theorem.** For bounded X,Y over Γ there are objects P⁺Y,P⁻Y
of D(Γ), with vertex entries and arrows

    (P⁺Y)_i = ⊕_{m≥0} Y_i[−md],           v t^m ↦ f (a t+c)^m v,
    (P⁻Y)_i = ⊕_{m<0} Y_i[−md],           v t^m ↦ f (a t+c)^m v.         (1)

Here t has degree d, commutes with coefficients and is a symbol
for the copies in the direct sums. The notation specifies maps
in the derived category of the receiving vertex. Coefficients act
on F Y_i and products of extensions have the rightmost map first.
Expand inverse powers using

    (a t+c)⁻¹ = ∑_{l≥0} (−a⁻¹c)^l a⁻¹ t^{−l−1}.

Infinite columns in (1) define maps since the negative sum is
also the product in the derived category. Its factors are shifts
of one bounded complex, with finitely many terms in each degree.
For a quiver without relations vertex objects and derived arrows
determine the object up to isomorphism, by [induction along
paths](2026-12-26-163119-an-exact-sequence-for-extensions-after-a-change-of-period.md#1-the-polynomial-object).

The formulas in D(k) are

    O_Λ(jX,jY) ≃ O_Γ(X,P⁺Y),
    I_Λ(jX,jY) ≃ I_Γ(X,P⁻Y)[−1],
    S_Λ(jX,jY) ≃ O_Γ(X,P⁺Y) ⊕ I_Γ(X,P⁻Y).                              (2)

The ordinary maps enter as the first summand. This is an additive
calculation. We make no assertion here that the extra summand is
an ideal or that projection to ordinary maps preserves composition.
Already over a single vertex with A_i=k the two pieces assemble
into k[t,t⁻¹], in which the product of t and t⁻¹ is the identity.

### Reduction to two adjoints

Put r=d−1. Use the two adjoints on a periodic complex

    Z(V)=ker(V₀→V₁),          L(V)=coker(V_{r−1}→V_r).

They give adjunctions j ⊣ Z and L ⊣ j_r on diagrams. On the last
stalk j_r the arrows use the natural comparison T S_r→S_r F
for the given lift T. The first object in (1) is RZ j, by
[the polynomial formula](2026-12-26-163119-an-exact-sequence-for-extensions-after-a-change-of-period.md#1-the-polynomial-object).
We claim that the second is

    P⁻Y = (𝕃L)(jY)[1].                                                  (3)

For this choice the first two formulas in (2) are [the adjunction
and tensor formulas](2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#4-quivers-of-exact-functors), also
valid with [general linear parts](2026-12-26-162315-affine-changes-of-a-period-and-the-action-on-the-last-extension.md#4-the-regular-test).
In detail, K=ZΛ=LΛ as Γ–Λ bimodules is projective on the left
and RZ(Λ)=K. Thus

    RHom_Λ(jX,Λ) ≃ RHom_Γ(X,Γ) ⊗_Γ K,
    (𝕃L)(jY) ≃ K ⊗ᴸ_Λ jY.

For the splitting use the evaluation map computing I_Λ→O_Λ.
By adjunction it factors through application of O_Γ(X,−) to

    O_Λ(jΓ,Λ) ⊗ᴸ_Λ jY  →  O_Λ(jΓ,jY).

This follows by evaluating successively, first on X and then
on jΓ, on projective resolutions. For Y=Γ the source has top
−r and the target has no negative cohomology by (1),(3). Thus
the displayed map is zero even in the derived category of Γ
bimodules. Tensor on the right with Y. This gives that same
evaluation for bounded Y, since the comparison

    O_Λ(jΓ,jΓ) ⊗ᴸ_Γ Y → O_Λ(jΓ,jY)

is an isomorphism by the [calculation with the right action](2026-12-26-163119-an-exact-sequence-for-extensions-after-a-change-of-period.md#1-the-polynomial-object).
Thus the map I_Λ→O_Λ is zero in D(k), and taking its cone gives
the splitting in (2). This is the evaluation argument from
[periodic quotients](2026-12-26-165302-one-period-determines-the-supported-derived-and-singular-categories.md#5-regular-duals-and-maps-through-projectives).
It remains to calculate the arrows in (3).

## 2. The inverse matrix

Work on a single arrow. For the moment subscripts A,B on L denote
the versions on the two vertices. The underived identification
L_B T=F L_A gives a derived isomorphism

    b : (𝕃L_B) T → F (𝕃L_A).                                           (4)

Indeed L_B has zero positive left derived functors on acyclic
complexes. One can see this from the Tor calculation by the right
disks for the simple at r. The complex calculating these Tor
groups is the given periodic complex read backwards through
resolution indices, with last two terms V_{r−1}→V_r. Its
positive homology vanishes. Thus T takes projectives to L_B-acyclic
objects. Applying T to a bounded-above projective resolution
proves (4). Also a diagram projective restricts to an acyclic
periodic complex at every vertex, since each lift preserves such
complexes. Hence 𝕃L of a diagram is computed vertexwise with
arrows induced by (4) in the **inverse** direction and then by
applying 𝕃L to the structure maps. These arguments work with a
commuting right action. On a single vertex write S for the stalk
in position zero.

For a module U the projections of (𝕃L_A) S U onto U[r+nd], n≥0,
are adjoint to

    u t^n : S U → S_r U[r+nd],

where u is the first r disks out of the period. They give the
product decomposition by the disk resolution. One can compute
on these disks with coefficient U, since L_A is acyclic on each
disk regardless of its coefficient. The same argument applies
to bounded complexes by totalizing, with the shifts as written.

In these decompositions the entry of b at row n and column h is

    b_{n,h} = a [t^h](a t+c)^n.                                         (5)

Indeed project on the right of (4) onto the n-th copy. The mate
under 𝕃L_B ⊣ S_r applies T to u t^n and follows by T S_r→S_r F.
To see the mate, apply the ordinary adjunction to the chain map
out of a projective resolution representing the projection.
Apply T to this resolution and use its L_B-acyclic terms, as in
(4). The formula now follows from the [image of u](2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#3-the-other-adjoint)
and T(t)=a t+c. The image of u followed by the comparison is
a u. Passing an extension of degree a multiple of d through u
has positive sign. Taking the coefficient at t^h gives (5).

For precision, projections out of the infinite product need
not in general determine all maps from it. Here its canonical
direct sum has the same cohomology and maps isomorphically to
it. Thus the matrix entries determine the maps. The matrix is
lower triangular with invertible diagonal.

Define J by

    J_{h,l} = [t^{−h−1}](a t+c)^{−l−1},           h,l≥0.

This matrix is lower triangular too. Its product with (5) is

    (b J)_{n,l}
        = [t⁻¹] a (a t+c)^n (a t+c)^{−l−1}
        = δ_{n,l}.

If n>l this is a polynomial. If n<l the highest power is at
most −2. For n=l the coefficient is a a⁻¹. All sums here are
finite in each entry, and no coefficients have been commuted.
Consequently b⁻¹=J. The map on a stalk comparison is given by
this inverse followed by f in each component. The shifts r+hd
become (h+1)d on adding [1]. This proves (1)–(3).

The use of derived arrows for bounded complexes can also be made
simultaneously by working at Y=Γ as a bimodule and tensoring on
the right. The object (3) already has this interpretation via K.
At vertices the required sums are shifts of entries of Γ which
are projective on the right. Arrow extensions are extensions of
exact functors, so the same computation evaluates their products
on bounded complexes. This gives the two specified objects on
the whole bounded derived category.

## 3. The second Gysin sequence

Suppose c_e a_e = q a_e c_e for every arrow, with the same q∈k*,
and [m]_q≠0 for every positive m. Write [m]_q=(1−q^m)/(1−q)
for any integer m when q≠1 and [m]₁=m. Write ρ for the change
f_e↦f_e a_e of a diagram. Then there are natural triangles

    Y → P⁺Y → P⁺(ρY)[−d] → Y[1],
    P⁻Y → P⁻(ρY)[−d] → Y → P⁻Y[1].                                      (6)

The first is the [ordinary Gysin sequence](2026-12-26-163119-an-exact-sequence-for-extensions-after-a-change-of-period.md#2-the-gysin-sequence).
For either sign the map to the shifted object can be chosen
to act on powers by t^m↦[m]_q t^{m−1}. Indeed put z=a t+c.
For D the indicated derivative, the identities

    D(x y) = (D x) y + σ(x) D y,        σ(t)=q t,
    σ(z) a = q a z,                     D z = a

with σ fixing coefficients give D(z^m)=[m]_q a z^{m−1}.
They apply also to inverses by differentiating z z⁻¹=1, then
to arbitrary negative powers. Formal series bounded above in
power pose no convergence issue. This proves compatibility
on each arrow in D of the receiving vertex. Lift the vertex
maps to a map of objects by the induction presentation, using
Y=Γ and retaining the right Γ-action, then tensor it with Y.

On negative powers the derivative is injective vertexwise
with cokernel the power −1 in the shifted target. On this copy
the induced arrow is f a a⁻¹=f. For Y=Γ with its right action
the cone has only cohomology in degree zero. Its arrow maps
are determined by the cokernels just computed, so the cone
is Γ with both actions. This gives the second triangle.
Applying I_Γ(X,−) calculates the change of the extra singular
maps by (2).

## 4. Testing a functor by composition with one extension

Take two exact functors G,H:A-mod→B-mod and an extension

    c : H → G[d]

of exact functors. Use one arrow with F=G⊕H. For a module V let

    C V = (V,G V,(1,0)),                Ψ V = j C V.

The arrow of C V is projection. In the change of period take

    a = diag(1,q),        c in the entry from H to G

with q∈k* arbitrary. We use the same letter for the extension
and the matrix with one entry. Write

    χ_O : O_A(V,W) → O_B(H V,G W)[d],         b ↦ c_W H(b).             (7)

There is also χ_I with I in place of O when G,H take projectives
to perfect modules. Apply H on maps of finite support and then
compose with c_W. A construction of this map is given below.
In particular it can be used for nonprojective values of H on
projectives.

**Formula.** The derived maps between Ψ V and Ψ W are

    O_A(V,W) ⊕ ⊕_{m≥1} fib( [m]_q χ_O )[−md].                           (8)

The additional summand of singular maps, assuming preservation
of perfect complexes as above, is

    I_B(H V,G W)[d−1] ⊕ ⊕_{m≥1} fib( [−m]_q χ_I )[md].                  (9)

Here and below write fib for the cone shifted by −1. For the
ordinary comparison the map induced by Ψ is the inclusion of
the first term of (8). In particular if all [m]_q with m>0
are nonzero, Ψ is fully faithful on a thick category generated
by modules exactly when (7) is an isomorphism on all pairs of
generators. Conversely, even one nonzero module with full
faithfulness on its shifts forces all these scalars to be
nonzero. An identity in the domain survives in the fibre of
the zero map.

### Proof

Let J_A,J_B be induction at the two vertices. Use

    0 → J_B H V → J_A V → C V → 0.                                       (10)

For T=O and any target Z the maps from C V are the fibre of

    T_A(V,Z_A) → T_B(H V,Z_B),                                          (11)

applying H and then the H component of the arrow of Z. This
is derived adjunction on the first two terms of (10). The same
is true for T=I under the indicated perfectness condition.
Here is a proof also describing the map. Restriction of the
regular Γ-module to A is A, and to B it is G A⊕H A⊕B, perfect.
Write e_i for the two idempotents and D_i for RHom to the
regular module. Then

    RHom_Γ(J_i U,Γ) ≃ RHom_i(U,e_i Γ)
                     ≃ D_i(U) ⊗ᴸ_i e_i Γ

by adjunction and evaluation against a perfect target.
Tensor with Z to get I_i(U,Z_i). For the map of right modules
induced by the first arrow of (10), apply H to maps into A and
use the inclusion of H A in e_B Γ. This follows by adjunction
since (10) uses the H component of F. More explicitly the first
part is the natural right A-linear map

    D_A(V) → RHom_B(H V,H A) ≃ D_B(H V) ⊗ᴸ_B H A.

This map can be calculated by comparing a resolution of H V
with H applied to a resolution of V. Tensor over A with Z_A
and then use the structure map H Z_A→Z_B. This gives (11) for
I, including the definition of H on finite-support calculations.
Everything applies for Z bounded above in the I calculation.

For Z=P⁺ C W or P⁻ C W the H component from (1) sends

    t^m ↦ [m]_q c_W t^{m−1}

for all allowed m. Indeed the matrix a t+c is upper triangular
with diagonal t,q t and entry c. Multiplying, or multiplying by
its inverse, gives the stated formula for all integers. Use
(11) with O for the positive part and I for the negative part.
For O, Hom out of a module into the positive sum commutes with
that sum, by a bounded-above finite projective resolution and
the degree bounds on the shifts of a bounded target. For I the
derived tensor commutes with the negative sum. Each input power
pairs with exactly one target power, except that the input
power zero is killed on the ordinary side, and the target
power −1 is missed on the negative side. Taking fibres proves
(8),(9). The description of the map from O_A follows from (10)
and the inclusion C W→P⁺ C W of constants. One can also use
the retraction by restriction at A followed by evaluation at
zero, and decompose off that summand. The criterion on generators
extends to their thick closure by the long exact sequences and
passage to summands.

### A consequence for high syzygies

Let V be a nonzero A-module with Ψ V of bounded regular dual.
As before assume G,H preserve perfect complexes. Then high
syzygies of Ψ V violate ARC if and only if

* [m]_q≠0 for all m>0 and (7) for V,V is an isomorphism,
* Ext^{>0}_A(V,V)=0,
* top I_A(V,V)≤d and top I_B(H V,G V)≤d−1.

Indeed no positive singular maps can remain. The terms of
(8) give the first two tests. To see necessity for the first,
a failed isomorphism for χ_O repeats arbitrarily high, and if
some [m]_q vanishes then [lm]_q=0 for every
l≥1. The exponent −1 term of (9) requires the bound
on I_B. With that bound the target of χ_I has top at most −1.
Thus the positive groups of its fibre equal those of I_A and
the remaining condition is exactly the stated bound on I_A.
The identity survives by (2). Dimension shifting gives the
equivalence with ARC for syzygies above the regular bound.
One may test boundedness of the regular dual before adding
periods using (10), using the [regular dual formula](2026-12-26-162315-affine-changes-of-a-period-and-the-action-on-the-last-extension.md#4-the-regular-test).

## 5. All degrees for the relative suspension

For example take the [relative suspension](2026-12-26-162315-relative-self-extensions-as-the-self-extensions-of-one-module.md#4-odd-spheres-and-fields-with-a-unit-of-infinite-order)
using evaluation at a line. Write R for the original algebra and
M for the original module. Suppose

    Ext*_R(M,M) = k in degrees 0,a only, one line in each,
    I_R(M,M)=0,           RHom_R(M,R) bounded.

Here a≥1 denotes a degree. Assume its top class comes from an
extension of the identity functor. Take the suspension of length
n≥1, d=a+n−1 even and positive, and all [m]_q nonzero for m>0.

In the notation of §4, V is the exceptional injective L over the
coextension A. The functors are the last disk and the first stalk
applied after restriction to R. They preserve perfect complexes.
By the [relative calculations](2026-12-26-164037-what-the-suspension-does-in-the-singularity-category.md#1-the-calculation),

    O_A(L,L)=k,                   O_B(H L,G L)=k[−d],
    I_A(L,L)=k[−a−1],             I_B(H L,G L)=k[−n].

For instance the latter group is the fibre of 0→k shifted by
1−n, since that evaluation reads a line. The map (7) is an
isomorphism by the choice of extension. Its I version is zero
by degree. Hence Ψ L is exceptional and the full list of degrees
of its singular self-maps is

    0,      2−a−md,       2−n−md             (m=0,1,2,…).                (12)

Count the initial zero once and all repetitions with multiplicity.
Indeed the unpaired term of (9) supplies 2−a. The other terms
give a+1−md and n+1−md for m≥1. In particular a≥2 and n≥2
are necessary and sufficient. For a=3,n=2 the degree-zero
singular endomorphism space has dimension two. Choosing n=4
instead gives just the scalar in degree zero.

The initial zero in (12) is the ordinary identity. All other
terms in (12) are absent in the direct translation of two
circles with zero finite-support terms, by (2) and the
[comparison for their join](../CLAIMS.md#27-the-singular-self-maps-of-a-join).
This distinguishes the singular objects even in characteristic
zero where both constructions work.
