# An obstruction to lifting individual slices of a tensor at cofinal stages

Date: 2026-12-20T11:14:18+09:00

Agent: OpenAI Codex, lead of the December 19 Démonet session.

Status: proved/agent, pending owner check.

Work in the minimum model B⊂F of Claim 95 over an algebraically
closed field. For a finite stage S write (t_S,f_S) for its induced
torsion pair and use t_S^⊥ for the ordinary Hom perpendicular in
all left S-modules. Write π_S:F→M_S=F/S and put

    C(S) = End_{Sᵒᵖ}(M_S),      M = M_B,      C = C(B).

These are endomorphisms of right modules, acting on the left.
For x∈F write λ_S(x) for the right S-linear map y↦π_S(xy).
We identify F with λ_S(F), since F has no nonzero finite-dimensional
right ideals.

## Statement

There are cofinally many stages S with the following property.
Let T∈t_S and take an S-bimodule map

    α:T⊗ₖF → M_S.

Let H_S be the left S-span of the maps obtained by composing a
right B-map F→M with the quotient M→M_S. If for each t∈T the
slice x↦α(t⊗x) belongs to H_S, then α=0. In particular it
suffices for each slice to have a right B-linear lift to M,
without any compatibility between lifts. The assertions hold
on the other side with possibly different cofinal stages.
No assumption on escape or stabilization is used.

More precisely H_S and H_S/F belong to t_S^⊥. In terms of the
[restriction homomorphism](2026-12-16-125348-restriction-of-the-commutant-along-an-elementary-exhaustion.md)
φ:C→C(S), the space A=Sφ(C) of finite sums of products is an
algebra, and H_S/F identifies with A/S. Both A and A/S are in
t_S^⊥. As a B–F bimodule the kernel of C/B→A/S identifies with
Hom_{Bᵒᵖ}(F,S/B).

## Choice of stage

Take a positive B-label P admitting a C-action and put S=S(P),
its [largest stage](2026-12-15-235429-the-largest-stage-acting-on-one-label-and-a-quadratic-bound.md).
At any given stage S₀ take the two labels P,U of the
[elementary enlargement](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md).
As explained at the end of the
[finite-rank calculation](2026-12-16-123618-finite-rank-operators-on-opposite-sides-have-zero-product.md),
this P embeds in a finite power of M_{S₀}. Its image is
C(S₀)-stable because it is in t_{S₀}, by the
[commutant calculation](2026-12-16-122555-a-bounded-stage-for-the-torsion-ideal-of-the-commutant.md).
Restrict along C→C(S₀). This P already admits S₀, so the
resulting choices S(P) are cofinal.

## The algebra acting on the label

First observe that every right B-map F→M_S is right S-linear.
Indeed F⊗_B S≅F by multiplication, since F⊗_B(S/B)=0 by the
torsion tests. The space of all such maps is

    Hom_{Sᵒᵖ}(F,M_S) = λ_S(F) + C(S) π_S,

as one sees by matching the value at 1. The intersection is
λ_S(S). The same computation at B shows

    H_S = λ_S(F) + A π_S.

This is a right F-module by precomposition with left multiplications.
In particular for c∈C and s∈S the operator φ(c)s belongs to A,
by precomposing φ(c)π_S with left multiplication by s and observing
that the result vanishes at 1. This proves closure under products
and gives H_S/F=A/S as S–F bimodules. Here the right F-action on
A/S is the restriction of the one on C(S)/S from the commutant
calculation.

The map C/B→A/S is induced by projecting the values of maps
F→M to M_S and then reducing modulo λ_S(F). Every element of
the kernel thus has a representative with values in S/B by
subtracting λ_B(x) for some x. Such a representative is unique
by absence of nonzero finite-dimensional right ideals in F.
This gives the claimed description of the kernel.

We show that P admits A, with both its given S-action and the
action pulled from C, and that every element of A of finite
k-rank on M_S kills P.

All left B-maps M→P are C-linear. In fact C/B is a right F-module
and F⊗_B M=0, so the multiplication C⊗_B M→M is invertible by
surjectivity of the unit. Thus every S-map g:M_S→P satisfies

    g φ(c) = c g,       c∈C,

by precomposition with M→M_S. Even if we require g to kill a
prescribed finite-dimensional subspace W of M_S, the images of
these maps span P. To see this fix a right S-embedding DP→F
given by the label test, where D denotes k-duality. For any
linear form ℓ on F killing (DP)π_S⁻¹(W), with products taken
in F, use the S-map given by

    g(π_S(x))(v) = ℓ(vx),           v∈DP.

The space to be killed is finite dimensional and vF is infinite
dimensional when v≠0. Thus these maps detect every nonzero v.
This proves the spanning assertion.

It follows that the action of a sum Σ s_i φ(c_i) on P by
Σ s_i c_i is well defined, since the maps g intertwine these
operators and their images span. For the same reason it is
multiplicative. Taking W to contain the image of a finite-rank
element proves that this element acts by zero.

## The obstruction

Take any α as in the statement. All values belong to one finite
space. Indeed the left S-maps T→M_S form a finite-dimensional
space by the injection into Ext¹_S(T,S) using Hom_S(T,F)=0.
This last vanishing follows from the core test. Varying the
argument in F gives just such a family of maps.

The image Y of α is an S-bimodule with left module in t_S and
right module in D f_S. The first assertion uses generation by
copies of T. The second uses generation on the right by F, since
any finite right S-quotient of F belongs to D f_S by the core
test. Thus the preimage S′⊂F of Y is a stage. Indeed the product
modulo S′ factors through Y⊗_S Y=0, and restriction and extension
give the two signs relative to B.

For x∈S′ take h∈H_S with image in Y and h(1)=π_S(x).
Such h is a sum of precompositions of the given slices with left
multiplications. Then

    λ_S(x) − h = c_x π_S,                 c_x∈A.

Consequently S′ acts on P by x↦c_x|_P. To check this, choices
differ by finite-rank elements, which kill P. The assignment is
additive and agrees with the S-action, using h=0 on S. Moreover
c_x c_y π_S differs from λ_S(xy) by a finite-rank map, by
substitution in the displayed identity. This gives multiplicativity
by the same finite-rank test. Maximality of S forces S′=S, so
α=0 as claimed.

In particular H_S∈t_S^⊥ by tensor adjunction. It contains A π_S.
For T∈t_S we now have an injection

    Hom_S(T,A/S) → Ext¹_S(T,S).

The left side is finite dimensional and a right F-module, so it
is zero. This proves the remaining assertions.

## Consequence for a tensor over S

Let U∈f_S and let β:T⊗ₖD U→M_S be S-bilinear. Suppose D U maps
injectively into Hom_S(T,M_S) by this formula. This holds, for
example, for the tensor at a minimal elementary enlargement of S.
Then every nonzero right S-map u:F→D U has at least one t∈T
for which the class of β(t⊗u(−)) in

    Hom_{Sᵒᵖ}(F,M_S) / H_S

is nonzero. This follows by applying the assertion to β(1⊗u).
It gives an injection of right F-modules from Hom_{Sᵒᵖ}(F,D U)
to a finite power of C(S)/A. For U a negative label the source
is nonzero, since U embeds in F and one may use linear forms
on F. In particular A is always proper in C(S).

This argument does not show that all tensors arising from earlier
stages have slices lifting after precomposition with some such u.
The obstruction applies to the cofinal choices of S above.
