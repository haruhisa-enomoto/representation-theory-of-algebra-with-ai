# Reflecting arbitrary free corner coefficients and their duals

Date: 2026-11-18T18:06:51+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional basic algebra over an algebraically
closed field k. Fix a brick L of a vertex corner uAu and an
indecomposable R of a vertex corner vAv. Put F=End_{vAv}(R), f=dimₖ F
and P=vAu. The space V=Hom_{vAv}(P⊗_{uAu}L,R) is a left F-module
by postcomposition.

**Theorem.** Suppose V is projective or injective as a left F-module.
If infinitely many pairwise nonisomorphic A-bricks are generated at
u, cogenerated at v, and restrict at these corners to powers of L and
R, then A contains an infinite semibrick of one ordinary dimension
vector. The rank of the projective module or the multiplicity of the
indecomposable injective can be arbitrary. The corners may overlap
and vertices outside their union are allowed. The result has a dual
form with a brick on the cogenerating side.

The rank-one case also holds as soon as one A-module has the two
prescribed restrictions with multiplicity one and is generated and
cogenerated at the indicated corners. [The one-copy test and the
Frobenius pairing](2026-11-18-180252-brick-families-over-powers-of-two-corner-modules-and-a-frobenius-pairing.md#removing-an-invertible-block).
We prove the general result by reflecting matrix systems at their two
vertices.

## Open orbits and two changes of sizes

Write s,t for the positive multiplicities of L,R. The parameter
space is Mat_{t,s}(V). A point is admissible when its ordinary row
on (P⊗L)ˢ is surjective onto Rᵗ and its adjoint column on Lˢ is
injective. For admissible points the morphisms and isomorphisms are
exactly those of the matrix systems. Their change-of-basis group is
GLₛ(k)×GLₜ(F). [Maps on the images of induction in coinduction](2026-11-18-174659-hereditary-quiver-test-on-generating-and-cogenerating-corners.md#the-map-from-induction-to-coinduction).

Suppose A is brick-discrete, so there are finitely many bricks of
each ordinary dimension vector. At a fixed (s,t) the ordinary vectors
are bounded by induction. Every admissible brick orbit is open since
brickness and admissibility are open and these finitely many orbits
all have the same dimension. The local algebra F is split with one
indecomposable projective and one indecomposable injective. Thus V
is either Fᵉ or the k-dual of e copies of the regular right F-module,
for some e≥1 in the presence of nonzero admissible points. Orbit
dimension gives

    q(s,t) = s² + f t² − ef st = 1.                                (1)

If there are infinitely many admissible bricks then s,t are
unbounded, and along a subsequence both tend to infinity. The
quadratic form in (1) is positive definite if e²f<4, which rules
this out. At e²f≥4 the limiting ratios are roots α₋≤α₊ of
r²−ef r+f=0.

We use formal matrix systems before imposing admissibility. With
free coefficient they are tuples Zᵢ∈Mat_{t,s}(F), 1≤i≤e. A
morphism to Z′ is a pair of matrices a over k and b over F with
bZᵢ=Z′ᵢa. Equivalently b acts by right F-module maps on free
columns Fᵗ, with matrix entries multiplying on the left.

1. At the scalar vertex the joint column z:kˢ→(Fᵗ)ᵉ is injective
   at a brick. Otherwise any nonzero a with image in its kernel
   gives the endomorphism (a,0). Take the annihilator of im z in
   the k-dual of (Fᵗ)ᵉ, with any basis. This gives a joint column
   of source dimension s′=ef t−s with cofree coefficient over Fᵒᵖ.
   By cofree we mean a direct sum of k-duals of the regular right
   module of the acting algebra. Conversely the same construction
   changes cofree to free. It reverses Hom. A target matrix induces a
   morphism precisely when it carries the first image into the second,
   and its dual then carries their annihilators in the reverse order.
   Injectivity determines the scalar map uniquely. The reflected
   sizes are S(s,t)=(ef t−s,t).

2. At the F vertex of a free system use the joint right F-linear
   row g:(Fˢ)ᵉ→Fᵗ of all Zᵢ. It is onto at a brick. A nonzero
   quotient of its target has a simple quotient, and the unique
   simple right F-module embeds in Fᵗ. Their composite would give
   a nonzero endomorphism (0,b). The epimorphism g splits and its
   kernel is free of rank t′=es−t. Project the kernel to the e
   copies of Fˢ, then take the dual Hom_F(−,F) on these free
   right modules. This gives a free system over Fᵒᵖ of sizes
   T(s,t)=(s,es−t). Hom is again reversed. Before dualizing, the
   scalar matrix a determines a map of kernels exactly when the
   induced map on the middle free modules descends to the
   cokernels, in which case it determines b. Duality on finite
   free modules then reverses this same morphism space.

These arguments also give reflections for any mutually Hom-orthogonal
pair of systems of equal positive sizes. Indeed a noninjective
scalar column in either member would receive a nonzero morphism
from the other. A nonsurjective free row in either member would
give a nonzero morphism to the other. Both reflections preserve
mutual orthogonality whenever the resulting sizes are positive.
Direct expansion shows that S and T preserve q.

## A sequence on a real root forces F to be Frobenius

If the original coefficient is cofree, first use S to obtain a free
system over Fᵒᵖ. Only finitely many sizes with q=1 can have zero
reflected multiplicity. An unbounded sequence stays unbounded since
S is an invertible integral change of sizes. We can therefore start
with free systems. Pass to a subsequence whose ratios tend to one
root. Equation (1) puts every ratio strictly outside the closed
interval [α₋,α₊]. If necessary use T at points on the small side:
positive reflected ratios are r/(er−1), a decreasing function
interchanging α₋ and α₊. The case es=t in (1) forces s=1.
We now have free bricks on the large side over one of F,Fᵒᵖ.
Denote this algebra by B.

Reflect the large-side systems at the scalar vertex. They now have
cofree coefficient over Bᵒᵖ and a positive source multiplicity
s′=ef t−s with s′/t<α₋. Let h be the dimension of the left socle
of Bᵒᵖ. A matrix b with entries in that socle sends each coordinate
of the cofree coefficient into its socle, of dimension e. Brickness
requires the evaluations of all such matrices on the joint column
to have zero kernel as a map on b, since a kernel element gives
(0,b). Counting dimensions gives

    h t² ≤ e s′t,       h ≤ e s′/t < eα₋ ≤ 2.

The last inequality follows from eα₋=2/(1+√(1−4/(e²f))).
Consequently h=1, including at the double root. A finite-dimensional
split local algebra with one-dimensional left socle is Frobenius:
a functional nonzero on the socle vanishes identically on no
nonzero left ideal, and multiplication followed by the functional
is a perfect bilinear pairing. The same argument holds on the right.
Thus F is Frobenius. In particular free and cofree modules of each
multiplicity are isomorphic over F and over Fᵒᵖ. Both reflections
can now be applied repeatedly in free coordinates.

## Pairs inside the interval between the roots

For e≥2 start at (s,t)=(1,1). The e-tuples with first entry 1 and
second entries 0 and 1, respectively, have zero Hom in both
directions. Their other entries may be zero. The first equation
sets b=a and the second forces a=0. Here q(1,1)=1−(e−1)f≤0.

For e=1 we have f≥4. Let J=rad F, let D be its common
one-dimensional left and right socle, choose a functional ℓ nonzero
on D, and put H=J∩ker ℓ. The pairing ℓ(xy) on H is nondegenerate:
on J its kernels are the socles, since every nonzero left or right
ideal contains the corresponding socle. Thus H has dimension f−2≥2.
Choose independent x,y∈H with ℓ(yx) and ℓ(xy) both nonzero. These
conditions are nonempty open conditions on H×H. At (2,1) take the
two free rows [1,x] and [1,y]. For a morphism from the first to the
second the first column gives b=a₁₁+ya₂₁. Reduction modulo J of the
second equation gives a₁₂=0, and applying ℓ gives
a₂₁ℓ(yx)=0. Independence of x and y then gives a₁₁=a₂₂=0.
The reverse direction uses ℓ(xy). These rows have zero Hom in both
directions and q(2,1)=4−f≤0.

At a double root the starting ratio equals that root. Otherwise it
lies strictly between α₋ and α₊. Both reflections preserve this
open interval and keep the sizes positive. Alternating two reflections
returns to the original acting algebra, since each single reflection
takes the opposite. On the ratio r=s/t, the composition ST satisfies

    ST(r)−r = −e(r²−ef r+f)/(er−1) > 0.

Its only fixed points are α₋ and α₊. Its positive iterates on the
interval tend to α₊ and those of its inverse TS to α₋. The
orthogonal starting pair thus gives pairs of free systems of equal
sizes approaching either root from the inside.

## Returning to admissible modules

At sizes s,t admissibility up to multiplying both by a common
positive integer is a rational closed condition on the ratio. To
see this, let U be the vector space of adjoint column maps L→Hom(P,R)
and W the space of row maps P⊗L→R, both obtained from the entire
coefficient V. The tensor blowup criterion for the column and for
the dual row gives the inequalities

    s dim X ≤ t dim U(X)     for X⊆L,
    t dim Y ≤ s dim W*(Y)    for Y⊆R*.

The two rank conditions are nonempty opens at a common multiple,
so they hold jointly there. Only finitely many dimension pairs
enter the inequalities. [The two corner rank tests and the rational
cone](2026-11-18-174659-hereditary-quiver-test-on-generating-and-cogenerating-corners.md#the-quiver-and-the-cone-of-admissible-multiplicities)
and [the full-column tensor blowup criterion](https://arxiv.org/abs/1512.03531v6).

This rational interval contains the limiting root from the original
unbounded sequence. At a double root it contains the starting ratio.
At distinct roots both are irrational. For e≥3 the discriminant
(ef)²−4f lies strictly between (ef−1)² and (ef)². For e=2 and f≥2
it is (2f−1)²−1 strictly between consecutive squares. For e=1 and
f≥5 it is (f−2)²−4, strictly larger than (f−3)². Thus a limiting
root is interior to the rational interval, which contains one of the
reflected pair's ratios. Repeating both members diagonally gives
zero Hom in both directions at every multiple of this size.

At an admissible multiple, orthogonality and admissibility are
nonempty opens of the space of pairs of matrices in V, so they
intersect. On a dense open of the single-matrix space all ordinary
vertex ranks of its induced-to-coinduced map are constant. In local
bases the images give an irreducible family of A-modules of one
vector. A pair with zero Hom occurs there by openness. Its members
lie in one ordinary irreducible component, which gives an infinite
semibrick of some fixed ordinary dimension vector and contradicts
brick-discreteness. [Mousavand–Paquette, equivalences following
Corollary D](https://arxiv.org/abs/2407.20877v2).
