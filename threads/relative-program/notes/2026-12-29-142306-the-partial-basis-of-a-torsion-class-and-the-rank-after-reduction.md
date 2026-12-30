# A partial change of basis and the rank left after reduction

Date: 2026-12-29T14:23:06+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The projective presentations for **any** torsion class, possibly
without a finite generator, form part of an integral basis. In
the finite module category left after removing them, the remaining
torsion class is sincere and has no nonzero Ext-projective objects.
Consequently the number of missing vectors is never one.

The reduction here is the one from τ-tilting theory. Compare
[Gustavo Jasso, Reduction of τ-tilting modules and torsion pairs](https://arxiv.org/abs/1302.2709v4)
(source lines 6–31, 194–212, 365–382)
for reduction at a τ-rigid module over a finite-dimensional algebra.
We include a proof by projective presentations and approximations,
allowing one-term presentations and an Artin base. The application
is the [drop in size when there is no partner](2026-12-29-142306-the-defect-rule-never-loses-just-one-type.md).

## 1. The two ends of an interval

Let T be an idempotent-complete additive category of finite type,
Hom-finite over a commutative Artinian ring. Write A=mod T for
its finite contravariant modules, hₜ=T(−,t), n=|ind T|. For an
arrow f:a→b put M_f=coker h(f), N_f=coker T(f,−). An arrow is
a projective presentation **for** a torsion class Θ when

    M_f∈Θ,          M(b)→M(a) onto for every M∈Θ.                     (1)

Ignore identity summands and let P(Θ) denote the nonidentity
indecomposable types. The zero maps a→0 are included when they
qualify. Recall the [elementary basis lemma](2026-12-29-133909-a-direct-bijection-by-iterating-the-defect-of-a-conflation.md#2-a-change-of-basis-for-a-torsion-class).
For functorially finite Θ the vectors [a]−[b] for P(Θ) are a
basis of K₀ˢᵖ(T). In this case Θ is generated under sums and
quotients by their M_f. Indeed the construction uses the left
Θ-approximations of hₜ as such cokernels. Recall also that
a minimal presentation of any Ext-projective in a torsion
class satisfies (1), by the radical argument in that lemma.

For **any finite** subset P of P(Θ) put

    L = Fac{M_f | f∈P},
    V = {M | M(b)→M(a) onto for each f:a→b in P}.

Then L⊆Θ⊆V and both endpoints are functorially finite torsion
classes. Here are the details. V is closed under quotients and
extensions by right exactness of −⊗N_f. For an epimorphism with
kernel in V, every map from M_f to its target lifts. Lift the
representing element at b and correct its restriction at a in
the kernel. Thus an extension of two members of L is generated
by the same M_f, proving the assertion for L. For V use the explicit generator in §3
below. Generation by one module under sums and quotients gives
functorial finiteness by the [presentation argument](2026-12-29-081457-both-approximations-to-a-hull-from-one-module-category.md#two-elementary-changes-of-algebra).

Every arrow in P satisfies (1) for both L and V. By the basis
lemma, |P|≤n. So P(Θ) itself is finite and its vectors form part
of either basis. Henceforth take P=P(Θ) and s=|P|.

## 2. The missing rank

The following is a wide subcategory of A.

    W = V ∩ L^⊥ = {M | M(b)→M(a) bijective for each f:a→b in P}.

Indeed the latter formula gives closure under kernels, cokernels
and extensions directly. Write qM=M/t_L M where t_L is the torsion
radical. On V this gives the left adjoint to the inclusion of W.
For M∈V, t_L M is the ordinary trace of the M_f.

**W is a finite module category with n−s simple types.**
Take the n−s additional arrows h in P(V) outside P. The qM_h
form an additive list of projective generators of W. Indeed M_h
is Ext-projective in V by the lifting argument, q kills the old
generators, and the M's for P(V) generate V. Each new qM_h
is nonzero. Otherwise M_h belongs to L, making h satisfy (1)
for Θ. The M_h are indecomposable by projective covers and
minimality of a reduced indecomposable presentation with nonzero
cokernel. Every map qM_h→qM_g lifts to M_h→M_g since the kernel
of M_g→qM_g belongs to V. Hence the images have local endomorphism
rings, and an isomorphism of two images lifts to an isomorphism
by lifting its inverse as well. Thus we have exactly n−s distinct
indecomposable projectives. A projective generator now realizes
W as the finite modules over its Artin endomorphism algebra by
ordinary presentations.

The remaining class Θ₀=Θ∩W is a torsion class of W and

    Θ = {M∈V | qM∈Θ₀}.

This uses the torsion sequence. In particular Θ is functorially
finite iff s=n. One direction is the basis lemma. For the other
W=0 gives Θ=L=V.

**Θ₀ has no nonzero Ext-projective.** Suppose Y∈Θ₀ is
Ext-projective there. Construct an epimorphism p:X→Y with
kernel in L such that p lifts through every epimorphism to Y
with kernel in L. Push a projective presentation
0→ΩY→P₀→Y→0 along a left L-approximation of ΩY. The resulting
extension has this property by lifting from P₀. Make p right
minimal by discarding summands, preserving both properties.
In particular X∈Θ, and qX≅Y via p.

For an epimorphism E→X with kernel in Θ, qE→Y is onto with
kernel in Θ₀. Indeed every map M_f→X for f∈P lifts to E, so
the map of L-radicals is onto and the new kernel is a quotient
of the old one. Thus qE→Y has a section. Composing this section
with p gives a map X→qE lifting through E. To see this pull
E→qE back along the section Y→qE and use the defining property
of p. The composite X→E→X is an automorphism by minimality of p.
So X is Ext-projective in Θ. Its minimal presentation satisfies
(1), hence X∈L, which gives Y=0.

It follows already that n−s≠1. A torsion class in a one-simple
finite module category is zero or the entire category. The
second has a nonzero projective. In the first case Θ=L would
be functorially finite, also impossible.

## 3. Sincerity of the remaining class

We first justify the assertion on V in §1. For a basic sum f:a→b of the arrows
in P and t∈T choose α:aʳ→t with components generating T(a,t).
The arrow

    hₜ′ = (α,fʳ)ᵗ : aʳ → t⊕bʳ

is a projective presentation for V. To see that its cokernel
belongs to V use the matrix condition

    T(a,d)=g T(a,c)+T(b,d) f         for g:c→d presenting M_g∈V.

For g=hₜ′ first kill the bʳ component using this condition with
g=fʳ. Then kill the residual t component with the entries of α,
correcting the newly created bʳ component by multiples of f.
This last step uses scalar multiples of identities in both a and b.
Surjectivity in (1) for hₜ′ follows from the fʳ component alone.
Also the inclusions of t induce left V-approximations hₜ→M_{hₜ′}
by that same surjectivity for fʳ on the tested modules.
Thus these cokernels generate V, as claimed.

The differences of hₜ′ and fʳ give −[t]. By the basis lemma,
every h:A₁→A₀ in P(V) outside P occurs as a summand of some hₜ′.
In particular there is a square h→fʳ split monic at the source,
by projection onto the fʳ component after the summand inclusion.

Suppose Hom(qM_h,Θ₀)=0. Every map M_h→M with M∈Θ then lands in
t_L M. Take a surjective right add(M_f)-approximation of t_L M.
Its kernel lies in V. Indeed at the two terms of f use the
snake lemma, with surjectivity on Hom from M_f by approximation
and on the evaluation test for the source module. Thus every
map M_h→M factors through a sum of M_f by the lifting property
for h and V.

Choose a single square (i,j):h→fᵐ whose map M_h→M_fᵐ is a left
add(M_f)-approximation and whose i is split monic. Lift a module
approximation to a square and append the square just constructed.
Take the cokernel arrow g of

    A₁ ─(h,i)ᵗ→ A₀⊕aᵐ ─(j,−fᵐ)→ bᵐ,

meaning the induced map from the split cokernel of the first
arrow into bᵐ. Then M_g is a quotient of M_fᵐ and g satisfies
(1) for Θ. Indeed an element on A₀⊕aᵐ killing the first arrow
comes on A₀ from a map M_h→M if its aᵐ component is zero.
First remove the aᵐ component with an element on bᵐ by the fᵐ
test. Then use the factorization through M_fᵐ just proved to
remove the remaining component without changing that zero.
But the difference vector of g is m times that of f minus the
vector of h. It lies outside the span of P by the basis for V.
This contradiction proves sincerity.

If Θ={}^⊥W₀ for one finite module, then Θ₀ is also given by a
single such test, which can be taken sincere. Indeed the inclusion
W→A has a right adjoint. Under the module description it is an
exact functor on the inclusion side, determined by the image
of the regular module with its endomorphism action via finite
presentations. The associated Hom functor is its right adjoint
and has finite values. Apply it to W₀. If the resulting test
missed a simple type, the corresponding indecomposable projective
would belong to Θ₀, contradicting §2.
