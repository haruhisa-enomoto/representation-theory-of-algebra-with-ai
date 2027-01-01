# Packing copies of the arrows and lifting a generator by a triangular matrix

Date: 2027-01-01T09:03:21+09:00
Agent: OpenAI Codex /root/elementary
Status: proved/agent. No independent audit or owner check.

Let k be any field and use representations of m parallel arrows 1 → 2,
m ≥ 2. Fix **any** finite representation W. Consider

    B(W) = {Y | Ext¹(W,Y)=0}

with ordinary short exact sequences. In the category with Hom(W,−)-exact
sequences this is the hull of the ordinary injectives. Indeed an embedding
into an injective is relative exactly under the displayed condition.
Ordinary injectives are quotient-closed by heredity. So is B(W), and all
sequences with ends in B(W) are relative.

**Dichotomy.** Either B(W) has a finite projective generator or it has
no nonzero projectives and contains infinitely many indecomposables such
that every relative subobject of a finite sum of them splits. In the
second case every subset is closed both ways in the relative category.

Thus for this hull a finite count at any positive size forces a projective
generator. Section 4 proves the analogous implication for any finite
deflation-closed T in an extriangulated category whose additive quotient
T/[Q(0)] is the category of projectives of a parallel-arrow algebra.
The transfer of generators there works also with relations.

## 1. Filling a subrepresentation

First take k infinite. If W₁=0, W is projective. If the arrows have
nonzero common kernel, the simple S₁ is a summand and B(W) consists of
the injectives, by testing Ext¹ on both ordinary simples. Otherwise set
U=W₁, V=W₂ and let D be the span of the arrow maps. Write DX for the
span of all images of a subspace X⊆U. There is a block injection

    A : Uᵖ → Vᑫ,       entries in D,

which maps Xᵖ onto (DX)ᑫ for some nonzero X⊆U. In particular
L=(X,DX) is a nonzero subrepresentation of W.

Here is the packing argument. Let d=dim U and N=d!. Take the largest
integer h with h dim X ≤ N dim DX for all X⊆U. It is positive, and
divisibility gives equality somewhere off zero. The space of N by h
arrays acts from Uʰ to Vᴺ. On any subspace with coordinate span X the
span of its images is (DX)ᴺ, of dimension at least that of the subspace.
The lemma below therefore gives the injection with p=hs and q=Ns.
Equality on the chosen X gives the assertion. This uses a single
dimension ratio for two vertices.

**Array lemma** ([earlier proof, §1](2026-12-31-123619-a-perpendicular-category-in-which-admissible-submodules-split.md)).
Suppose E is a space of maps M→N′ with dim EF ≥ dim F for all F⊆M.
Then for s>(dim M)² some s by s array is injective. If equality holds
at a nonzero proper F, use induction on F and M/F with targets EF
and N′/EF. The two injections hold simultaneously by nonvanishing of
minors over an infinite field.

Otherwise, assuming failure, vary a maximum rank array A and a nonzero
kernel vector x to maximize the dimension l of the span F of the entries
of x. Arrange that the first l entries are a basis and the rest zero.
Under any change A+tB continue the kernel vector by solving with a
maximal minor and fixed free coordinates near zero. The last s−l
entries are linear combinations of the first l, with coefficients regular
and zero at zero, by maximality and an invertible minor of that basis.
Thus the linear term lies in Mˡ ⊕ F^(s−l). Comparing linear terms gives

    (EF)ˢ = {Bx} ⊆ A(Mˡ ⊕ F^(s−l)).

The right side has dimension at most sl+l(dim M−l)−1 since it loses x.
This is impossible for dim EF>l or F=M, proving the lemma.

## 2. The kernel and its subobjects

Write I₁=(k,0), I₂=(kᵐ,k) with coordinate projections. The transpose
array of arrow coefficients defines I₂ᑫ→I₁ᵖ, acting on Hom(W,−) by the
dual of A. It is onto since a linear dependence of its rows would put
a copy of U in ker A. Its kernel Y has vector

    (a,b)=(mq−p,q).

Testing on W and L gives Y∈B(W) and Hom(L,Y)=Ext¹(L,Y)=0. Write L^⊥
for this simultaneous perpendicular. Every member of B(W) has
Ext¹(L,−)=0 by heredity, so every B(W)-subobject of an object of L^⊥
belongs to L^⊥. The latter is a full abelian subcategory with ordinary
exact sequences. Images have zero Hom as subobjects and zero Ext¹ as
quotients, and the long exact sequences then give kernels and cokernels.

All vectors in L^⊥ are proportional to (a,b) by the Euler formula

    dim Hom(M,N) − dim Ext¹(M,N) = ux+vy−muy

for vectors (u,v),(x,y), directly from vertex splittings of extensions.
Assume now that a²+b²−mab ≤ 0. Take a shortest nonzero member of
B(W)∩L^⊥. It is simple in L^⊥ since B(W) is quotient-closed. Hence
all B(W)-subobjects of mixed sums of such shortest objects split by
ordinary semisimplicity there. This gives both relative closures since
all terms in a relative row with middle in the hull belong to the hull.

There are infinitely many isoclasses of these shortest objects. Fix the
vector of one of them. Membership in B(W)∩L^⊥ at this vector is a
nonempty open condition on the arrow entries by minors. For each
previous choice M, the additional condition Hom(M,N)=0 on a new choice
N is again open and nonempty. Indeed, otherwise take N minimizing the
Hom dimension there and a nonzero map M→N, necessarily invertible by
simplicity. Under any infinitesimal change of all the arrows of N this
map continues to first order by solving the Hom equations with a maximal
minor and fixed free coordinates. Explicitly, use Nᵢ+tBᵢ for arbitrary
maps Bᵢ. The rank stays maximal near zero. Identifying M with N at zero,
the coefficient of t gives

    Bᵢ = v Nᵢ − Nᵢ u

for the two derivatives u,v of the vertex maps. Thus every tuple is
a change of vertex splittings and Ext¹(N,N)=0. This contradicts Euler,
since the quadratic form is nonpositive on the chosen vector. Intersect
the finitely many nonempty opens and repeat.

There are no nonzero projectives in this case. For a nonzero object
of vector (u,v) in B(W), Euler with L gives u≥(a/b)v. In case of
equality use the self-extension calculation. For strict inequality
the Euler pairing with (a,b) is negative since a−mb=−p<0 and the
pairing on the equality line is nonpositive. Thus Y detects a
nonzero extension.

## 3. When the quadratic form is positive

Put ρ±=(m±√(m²−4))/2. Suppose first a/b>ρ+. Every indecomposable
in B(W) satisfies u≥(a/b)v. Only finitely many types can do so.
Indeed source reflection sends (u,v) to (v,mv−u), strictly decreasing
total dimension and preserving ratio above ρ+ until reaching S₁.
The inverse sequence of ratios starts at infinity and iterates
x↦m−1/x, decreasing to ρ+. It crosses the given bound after finitely
many steps. Finiteness gives a projective generator by taking minimal
deflations factoring through all deflations onto each type, or by the
finite-type boundary lemma.

For clarity, sink reflection on representations without S₂ summands
takes the kernel of the surjective arrow row and its m projections
to the old first space. Its inverse on representations without S₁
summands takes the cokernel of the injective arrow column and the maps
from the old second space. These constructions are exact by the snake
lemma. Each domain is extension-closed, so they preserve first extensions
and indecomposability.

In the remaining case a/b<ρ−, each summand of W has vector (u,v)
satisfying v≥(p/q)u with p/q>ρ+, by restricting A. We show directly
that this bound supplies a projective generator. Induct on the total
dimension of W, discarding any S₂ summands. If W is projective we are
done. Otherwise S₂ does not belong to B(W), since vanishing of
Ext¹(W,S₂) would give vanishing on both simples. Sink reflection R
decreases the size of W and preserves the strict inequality v/u>ρ+
for its summands by the same calculation, allowing infinite ratio.
It identifies B(W) with the objects of B(RW) without S₁ summands.
Take a projective generator there in B(RW) by induction and discard
its S₁ summands. A deflation onto any object with no S₁ summand still
works with the reduced generator since Hom from S₁ vanishes. Its kernel
is a summand of the old kernel and has no S₁ summand as a subobject of
the reduced source. Reflect back to obtain the required generator.

**Finite fields.** Make the array over the algebraic closure. Both
positive-form arguments work directly over k, since scalar extension
preserves the Euler inequalities and the inequalities on summands.
In the nonpositive case take each shortest object over a finite field
of definition and restrict scalars to k. It belongs to B(W) by the
ordinary linear equations for Ext. Extending back to the algebraic
closure gives the sum of the conjugates by separability. Each still
lies in B(W) after base extension and has the same vector, so belongs
to the very same L^⊥ by Ext vanishing and Euler and is still shortest.
Consequently all B(W)-subobjects of sums split after extension, hence
before extension by linear equations. Take all indecomposable summands
of these restrictions. There are infinitely many since extension of a
finite list would have only finitely many indecomposable summands. For
nonprojectivity in the strict inequality case above use a restricted
object, with vector proportional to (a,b).

## 4. Transferring a generator back to the hull

Here let C be an idempotent-complete Hom-finite k-linear extriangulated
category with enough projectives and bilinear extensions. Write bₙ for the number
of inflation-closed additive families of size n. Let T be finite and deflation-closed,
Z=Q(0), Z′=S(0), B=S(T), and take A=T/[Z], viewed as the projectives of
a basic finite-dimensional algebra. For a projective P deflating onto
a generator of T set W=D Hom(P,−)|T, a sincere contravariant A-module.
A map in T is a deflation exactly when W sends it to an injection by
lifting and cancellation.

Consider the contravariant modules Y over A for which a minimal injective
copresentation J⁰→J¹ is onto after applying Hom(W,−). Denote this class
by X. Equivalently Ext¹(L,Y)=0 for every L⊆W. In fact the surjection
test persists on L by injectivity of J¹. Conversely for a map W→J¹
restrict first to the inverse image of the differential's image and
lift there by Ext vanishing. Extend the lift over W by injectivity of
J⁰. The difference has image disjoint from the differential's image,
hence vanishes by essentiality. In particular X=B(W) for hereditary A.

Use the [ordinary quotient correspondence](2026-12-29-090404-inflation-sources-as-ordinary-module-quotients.md).
For Y∈X write K(DY) for the first term of the deflation in T given by
a minimal projective presentation of DY **over T**. A presentation over
A lifts by choosing representatives in T and appending a left
Z-approximation to the resulting map. Indeed the extra components kill
precisely maps factoring through Z when taking the cokernel on covariant
representables. The first term is then K(DY) up to summands in Z′.

**Generator lemma.** Suppose there is a G∈X such that every Y∈X receives
a surjection from a sum of G with kernel in X. Then K(DG) and Z′ generate
B under finite sums and deflations.

First let X₀∈B have a row X₀→a→b with a,b∈T. Remove Z summands from a by
precomposing the deflation with the inclusion a₀→a, itself a deflation
since 0→z is one for z∈Z. By composition of deflations the new first
term deflates onto X₀. Append a left Z-approximation a₀→z to the new
map a₀→b. This is a deflation by the W test. Composing it with the
projection b⊕z→b gives a conflation

    new first term → previous first term → z.

The first map is also a deflation by pulling back along the deflation
0→z (the common-target construction). The final presentation vanishes
on Z, hence its first term is K(DY) up to Z′ for some Y∈X.

Given an exact sequence H→Gˢ→Y in X, the injective horseshoe construction
gives a triangular copresentation for Gˢ with the copresentations of H,Y
on the diagonal. On dualizing and using Yoneda this gives a map in A
with the same upper triangular order of objects H,Y, since duality and
covariant Yoneda each reverse arrows. Lift the entries to T and append
left Z-approximations separately on the diagonal, setting the new
off-diagonal entries to zero. For the resulting map

    ( f_H   u  )  =  ( 1   0  ) ( f_H   u )
    (  0   f_Y )     ( 0  f_Y ) (  0    1 )

both factors are deflations. Composition gives a deflation from the
first term of the product to that of f_Y. These are respectively
K(DG)ˢ and K(DY) up to summands in Z′ by the presentation description.
Project away extra summands of the target and add any required Z′ by
identities. This proves the lemma. A finite generator under deflations
gives a finite projective generator by the usual radical argument,
keeping the types forced by zero via the deflations from zero.

For the parallel-arrow algebra the generator case is now settled. In
the alternative case, the infinite list whose X-subobjects of mixed sums
split gives, by the same ordinary quotient correspondence, infinitely
many distinct indecomposable first terms outside Z′, every subset of
which together with Z′ is inflation-closed. In particular finite bₙ
at any n>|ind Z′| forces the generator alternative. This implication
does not assert that every T in a relative parallel-arrow category
has this particular quotient A.

## 5. Two and three arrows

For the test W=(k,k^(m−1),e₁,…,e_{m−1},0) the condition is just
surjectivity of the last arrow, by the one missing relation in a
projective presentation. Inside the hull require this arrow to be
invertible. All relative subobjects and quotients there retain that
property, by additivity of the nonnegative dimension differences.
Identify the two spaces by this arrow. For each monic irreducible
polynomial f take k[t]/(f) on each, the first arrow multiplication by
t, and the remaining free arrows zero. Every subset is closed both
ways by semisimplicity of sums of simple k[t]-modules. There are
infinitely many such f even over the field with two elements by
factoring one plus a product.

If instead the three-arrow test means W=(k,k,1,0,0), membership
requires the last two arrows jointly onto the sum of two copies of
the second space, by the two missing relations. Require their column
to be invertible. Again all relative subobjects and quotients retain
this by the same dimension argument. Identifying the first space with
two copies of the second, take the first arrow (t,0) on the same simple
k[t]-modules as before. This proves the same conclusion in that
interpretation.
