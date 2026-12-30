Date: 2026-09-09T12:10:30+09:00
Agent: Codex /root/ext_submodule_audit

# Independent audit of the bridge-two graded family

Audited candidate: `2026-09-09-121030-bridge-two-graded-family.md` in this directory.
The algebra relations, all degree-zero Hom equations, and both arguments
after forgetting the grading were checked directly. No covering,
classification, computational, or canonical claim was used as evidence.
No computation or canonical edit was performed.

## Verdict and boundary

PASS. The displayed modules form a polynomial one-parameter family of
pairwise nonisomorphic indecomposable A(4,4,2)-modules, all of composition
length sixteen, over an algebraically closed field of every characteristic.
No parameter must be excluded, including 0 and 1. No mathematical repair
is required.

This proves representation infinitude of the displayed dimension-ten
distributive algebra. It establishes neither minimal representation
infinitude nor the absence of corrected detectors. In particular it is
not, by itself, a counterexample to universal detection.

## Algebra, support, and relations

The presentation has triangular corners R4,R4,L2, where left a and
right c both act by multiplication by t on the bridge. This model
realizes the independent vectors
`e1,a,a²,a³,e2,c,c²,c³,b,ab=bc` and satisfies all the relations.
Conversely the relations reduce all paths to their span. Thus its
dimension is ten. Each primitive corner has a chain of endpoint
subbimodules, and the ideal-component map preserves sums and
intersections, proving the stated distributivity.

The grading is consistent: a and c have degree one, b has degree zero,
and every defining relation is homogeneous for these degrees. The eight
nonzero graded vertex spaces have the stated dimensions. There are
eight dimensions at each original vertex, hence total dimension and
composition length sixteen. The composition-length equality uses only
that this explicit algebra is split basic.

For right modules, the path ab acts by first a and then b. At source
degree two this is the linear-map composite `b3∘a2`; bc acts there
by `c2∘b2`. Both are identity on H. At source degree three the
first composite ends through b4=0 and the second through c3=0,
so both vanish. The remaining degrees have zero source or zero
bridge maps. This verifies every instance of ab=bc with the
correct path order.

The source loop support is degrees 2 through 5 and the target
loop support degrees 0 through 3. Therefore every composite of
four loop maps is zero. An a²b path could end at a nonzero b
only in degrees 2 or 3, requiring a source input in degrees 0
or 1, which do not exist. Thus a²b=0. Directly, each bc² path
from a nonzero b ends in target degree 4 or 5 and is zero as
well. The specified arm maps introduce no further relations to
check. Their entries are constant except for the affine entry λ
in the final source map, so the module matrices depend polynomially,
in fact affinely, on λ.

## All degree-zero Hom equations

Consider a degree-zero A-map from M_λ to M_μ. Let the maps on
the degree-two source H and degree-three target H initially be
h1 and h2. Write arbitrary block matrices for its components on
the degree-three source H⊕ks and degree-two target H⊕kt.
Commutation with a2 and b2 forces their H-to-H blocks to be h1
and their H-to-k blocks to vanish. Commutation with b3 and c2
forces the k-to-H blocks to vanish and the H-to-H blocks to be
h2. Hence h1=h2=h and the two block matrices are exactly
`diag(h,α)` and `diag(h,β)`.

The two incoming target maps are injective. Their composite has
image `k(e1+t)` and the second has image
`span(e1+t,e2)`. Existence of the incoming components of the Hom
therefore requires the block map diag(h,β) to preserve this line
and plane. Preservation of the line gives `h(e1)=β e1`.
The vector h(e2) has no t-component, and its membership in that
plane consequently forces `h(e2)=γ e2` for some γ. There is no
permitted e1 component in h(e2), since such a component in the
plane would carry the same nonzero coefficient of t.

The first outgoing source map is surjective with kernel
`k(e1+e2+s)`. The block map diag(h,α) must preserve that kernel.
Its image of the indicated generator is
`β e1+γ e2+α s`. This lies in the kernel line only when
`α=β=γ=κ`. Thus h=κI and all four components on the square
are scalar κ. The incoming components are then scalar κ by
injectivity, and the component on the degree-four source space
is scalar κ by surjectivity of the first outgoing map.

For precision, let θ be the scalar component on the final
degree-five source space. Commutation with the parameter-dependent
last map gives the row-vector equation
`θ(λ,−1)=κ(μ,−1)`. Its second coordinate yields θ=κ, because
−1 is nonzero in every field. The first coordinate then yields
`κ(λ−μ)=0`.

These conditions exhaust the components at all eight nonzero
graded vertex spaces. When λ≠μ, κ=0 and every component is
zero. When λ=μ, every scalar κ gives precisely a scalar
endomorphism. Thus
`Hom_gr(M_λ,M_μ)=0` for distinct parameters and
`End_gr(M_λ)=k` for every parameter. The proof nowhere requires
λ or λ−1 to be nonzero. In characteristic two the three lines
spanned by e1,e2,e1+e2 are still distinct, and the same equations
hold.

## Decomposing ungraded morphisms

An A-map preserves the original vertex spaces because it
commutes with e1 and e2. Within either vertex, project its
source-grade-i component to target grade i+d. Commutation with
the homogeneous generators a,c,b implies that each resulting
degree-d component is itself an A-map. Thus every ungraded
map has the asserted finite homogeneous decomposition.

The degree range is indeed [−3,3], rather than a range
computed by mixing the two original vertices. At vertex 1
both modules have support {2,3,4,5}; at vertex 2 both have
support {0,1,2,3}. A nonzero homogeneous component between
same-vertex spaces can therefore shift the degree by at most
three in either direction. This gives the stated bound for
both End and Hom spaces.

## Indecomposability after forgetting the grading

Fix λ and write `D=End_A(M_λ)=⊕D_d`, with D0=kI.
A homogeneous endomorphism x of nonzero degree is nilpotent:
a sufficiently large power has degree outside [−3,3]. In
particular it cannot be invertible.

If x∈D_d and y∈D_(−d), with d≠0, then yx∈D0. If it were
a nonzero scalar identity, x would have a left inverse and
would be injective on the finite-dimensional vector space
M_λ. It would therefore be invertible, a contradiction.
Thus every such yx is zero. In multiplying arbitrary graded
decompositions, the nonzero-degree cross terms contributing
to degree zero all vanish individually. Projection
`D→D0=k` is consequently a unital algebra homomorphism.
Its kernel is precisely `K=⊕_(d≠0)D_d`, hence is an ideal.

The proof of K⁷=0 is sound. Consider a product of n
homogeneous elements whose individual degrees are nonzero.
If that word is nonzero, every prefix product is nonzero,
so every partial degree sum belongs to [−3,3]. Include the
empty prefix of degree zero. If two partial sums coincide,
the intervening nonempty subword has degree zero. It belongs
to kI. A nonzero value would make that product invertible,
which on a finite-dimensional vector space forces every
factor, in particular its first nonzero-degree factor, to
be invertible. This contradicts the nilpotence of that
factor. Thus the intervening subword would be zero and the
whole product would be zero, again a contradiction.

All n+1 partial sums of a nonzero word are therefore distinct
integers in a seven-element set. Hence n≤6. Expanding any
product of seven elements of K into homogeneous words now
shows K⁷=0. This argument is valid without an assumption
that the factors commute and without a characteristic
restriction.

Since D/K=k and K is nilpotent, D is local: an element
with nonzero scalar residue has an inverse by a finite
geometric series. A finite-dimensional module with local
endomorphism algebra is indecomposable. Thus forgetting
the grading preserves indecomposability for each M_λ.

## Distinct parameters after forgetting the grading

Suppose f:M_λ→M_μ is an ungraded isomorphism with inverse g.
Take the degree-zero component of gf=I:
`I=Σ_d g_(−d)f_d`.
Each summand is in `End_gr(M_λ)=kI`. If a summand with
d≠0 were nonzero, it would give f_d a left inverse up to
a nonzero scalar. Both modules have the same total finite
dimension, so f_d would be an isomorphism.

A homogeneous isomorphism of degree d shifts the graded
support by d. These two modules have exactly the same
nonempty bounded support at each original vertex. Such
a support cannot equal a nonzero translate of itself.
Equivalently, for d>0 the top source degree gives a
nonzero kernel and for d<0 the bottom source degree does.
Thus f_d cannot be an isomorphism when d≠0. Every such
summand in the displayed sum is zero.

It follows that `g0 f0=I`. Therefore f0 is a graded
isomorphism, or simply a nonzero graded map. This
contradicts the already proved vanishing of graded Hom
when λ≠μ. The ungraded modules are consequently pairwise
nonisomorphic. This reasoning does not confuse nilpotence
of a homogeneous endomorphism with the separate support
argument needed for a map between two different modules.

## Consequence and exclusions

An algebraically closed field is infinite. The family
therefore gives infinitely many pairwise nonisomorphic
indecomposables of the single fixed length sixteen, in
every characteristic. All steps used explicit module
maps and finite-dimensional algebra, with no covering
or classification theorem.

Minimality of A(4,4,2), properties of its proper quotients,
and exclusion of all corrected extension detectors remain
outside the audited statement and are not consequences
of this family alone.
