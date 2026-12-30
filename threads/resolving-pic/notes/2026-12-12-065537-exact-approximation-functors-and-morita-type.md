# Exact special approximation functors and a graded Morita-type lift

Date: 2026-12-12T06:55:37+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Fix a split basic finite-dimensional algebra A over a field k and a complete
hereditary cotorsion pair (C,V) in finite left modules with basic core T.
Put B=End_A(T)^op. For the Morita-type conclusion also suppose B split.
These hypotheses suffice over ℂ after basic reduction. Write D for k-duality.

There are k-linear **exact functors** on mod A in natural short exact sequences

    0 → G → F → Id → 0,           0 → Id → E → H → 0,

with F,H valued in C and G,E valued in V. The sequences can be prescribed
on the simples up to isomorphism, including choosing minimal approximations
there. Thus every component is a special approximation sequence. Minimality
on all modules is not asserted.

With the second functorial sequence, Wakamatsu's equivalence between the
stable categories of the trivial extensions of A and B is induced by a
graded bimodule projective on both sides. Its adjoint gives the inverse
with projective bimodule errors. The functor on a module concentrated in
degree zero takes values in degrees zero and one. Simple counting for this
particular class of equivalences remains open.

## A lifting argument with noncommutative coefficients

Here is a generalization of the [bar lifting argument](2026-11-18-103931-lifting-complete-pairs-in-algebra-deformations.md).
Let R be any split basic finite-dimensional k-algebra, J its radical, and
M an A–R bimodule projective on the right. Put R₀=R/J, a product of copies
of k. Prescribe special sequences on each column of M/MJ, where a column
is the component at a primitive idempotent of R₀. Either orientation can
be used, uniformly across the columns.

For the preenvelope orientation write the resulting sequence over R₀ as

    0 → M₀ → E₀ → H₀ → 0.

Lift H₀ as a right module to a finite projective P over R by lifting
idempotents. Use M⊕P as the underlying right module for E, identifying
its reduction with E₀ via a right R₀-linear splitting. We lift the A-action
preserving M with its prescribed action. At the step from R/Jⁿ to
R/Jⁿ⁺¹ lift all matrices k-linearly, keeping the unit fixed and the
first column prescribed. This is possible by projectivity of P.
With I=Jⁿ/Jⁿ⁺¹, the multiplication error ρ(a)ρ(b)−ρ(ab) belongs to

    Hom_{R₀}(H₀, E₀ ⊗_{R₀} I).

Indeed it vanishes on M, has image in the last radical layer, and kills
the source radical. The identification of the last layer uses right
projectivity. Associativity gives the normalized Hochschild 2-cocycle
identity with source action on H₀ and target action on E₀. Changing the
lift by a 1-cochain in this space adds its coboundary since I²=0.
The coefficient space as an A-bimodule is a sum of Hom_k(H₀ᵢ,E₀ⱼ)
with multiplicities dim eⱼ I eᵢ. The normalized bar resolution of each
H₀ᵢ identifies the degree-two cohomology with the corresponding sum of
Ext²_A(H₀ᵢ,E₀ⱼ), which vanish by heredity. This removes the error and
induction terminates by nilpotence.

For the precover orientation start with 0 → G₀ → F₀ → M₀ → 0, lift
G₀ projectively on the right, and keep the quotient action prescribed.
The error space is Hom_{R₀}(F₀,G₀ ⊗ I), with the same vanishing.
In either orientation we get a sequence of bimodules split on the right.
Tensoring with any finite left R-module preserves the sequence. All three
functors are exact, and the desired class memberships follow by a
composition series from the prescribed columns. Applying this to R=A
and M the diagonal gives the assertion.

In particular F² ≅ F ⊕ GF as functors. The functor GF has values in
add T because the precover of a C-object splits. Its representing
bimodule is a sum of Tⱼ ⊗ₖ eₐA. Indeed its simple columns belong to
add T, and the trivial columnwise lift is unique up to isomorphism:
at each radical layer the difference of two actions agreeing at the
preceding step is a 1-cocycle, removable by conjugation with 1+h by
Ext¹_A(T,T)=0. The sequence GF → F² → F splits as bimodules by the
same argument with Ext¹_A(F(Sₐ),GF(S_b))=0 for simples Sₐ,S_b.
Explicitly the sequence splits on the right, and the off-diagonal
action can be killed first modulo J and then layer by layer via
changes of the right-linear section. The same reasoning applies to E²,
using 0 → E → E² → HE → 0 with HE valued in add T.

## A tensor functor on the trivial extensions

Use the [good counterpart equivalences](2026-10-08-195746-good-wakamatsu-equivalences.md)
and the construction and theorem of Xiao-Wu Chen and Jiaqun Wei,
[arXiv:1610.09649v1](https://arxiv.org/abs/1610.09649v1), TeX lines
218–288, 305–324, 378–424 and 436–441. Write R=A⋉DA and S=B⋉DB,
with the dual ideals in degree one. The cited stable equivalence uses
a special V-preenvelope for the underlying A-module of each R-module.
Take the natural map α_X:X→E(X) above, and the actual maps E(f) on
morphisms. The displayed monomorphism of Chen–Wei (TeX label `equ:1`) then gives a functorial cokernel
in ordinary modules. More explicitly the underlying B-module sequence is

    0 → DT ⊗_A X → Hom_A(T,E(X)) ⊕ (DT ⊗_A E(X)) → L(X) → 0.

The second component is DT ⊗ α_X. The first is adjoint to the negative
of the composite T ⊗_B DT ⊗_A X ≅ DA ⊗_A X → X → E(X), using the
given R-action. The middle S-action is induced by evaluation from the
first summand to the second via DB ≅ DT ⊗_A T. The cited construction
supplies the S-submodule and the identification with the stable functor.
Naturality now gives strict identities and composition before stabilization.

The second component is monic by Ext¹_A(H(X),T)=0. Thus there is a
natural short exact sequence of underlying B-modules

    0 → Hom_A(T,E(X)) → L(X) → DT ⊗_A H(X) → 0.

Both ends are exact functors by the two cross-Ext vanishings. Hence L is
exact. For graded inputs apply E and H degreewise and raise the degree
of the second summand and of the source DT ⊗ X by one. All defining maps
then have degree zero, with the dual-ideal action of degree one.

Set M=L(R) with right action induced by right multiplications. For any
X the maps R→X given by elements of X give the tensor comparison
M ⊗_R X → L(X). It is an isomorphism on free modules, hence on all
finite modules by presentations. The same maps on homogeneous elements
respect the grading, since L shifts degrees of maps by their original
degree. Exactness makes M right projective. It is left projective since
the stable functor kills R. Its degrees are contained in [0,2], and
the images of degree-zero stalks are supported in [0,1].

## The bimodule identities

Let N=Hom_S(M,S) with all homogeneous degrees. It is projective on both
sides by symmetry of R and S, since after forgetting grades it is DM.
The adjunction descends to stable categories because both functors
preserve projectives. Its stable unit and counit are isomorphisms by the
equivalence theorem. For the ordinary counit

    M ⊗_R N → S

tensor with each simple left S-module. The resulting arrow is onto,
since a stable isomorphism to a nonprojective simple is nonzero.
There are no projective simples by the dual ideal in each projective.
Right exactness and Nakayama give surjectivity of the bimodule map.
It splits on the right. After tensoring with any simple the kernel is
projective, since the epimorphism is a stable isomorphism over a
self-injective algebra (use the triangle of the short exact sequence).
The kernel is itself right projective.

For a split basic algebra S, a right projective S-bimodule W whose
simple columns W ⊗_S Lⱼ are left projective is projective as a bimodule.
Lift those columns left-linearly to W eⱼ, then extend to a map

    ⊕ⱼ (W ⊗_S Lⱼ) ⊗ₖ eⱼS → W.

It is an isomorphism on right tops and both sides are right projective,
so it is an isomorphism. This proves projectivity of the counit kernel.
It is injective as well since the enveloping algebra is symmetric, so
the counit splits as a bimodule map. Apply the same proof to the stable
inverse with its own right adjoint. Its graded dual is M again with
shifts cancelling because both symmetrizing traces have degree one.
Ungraded liftings and splittings of degree-zero maps between graded
modules can be replaced by their degree-zero parts. We obtain

    M ⊗_R N ≅ S ⊕ Q,      N ⊗_S M ≅ R ⊕ P

with graded projective bimodule errors. This proves the Morita-type
assertion for the specific equivalence associated to this pair.
It gives no derived lift.

## Canonical implications

The two functorial sequences apply in particular to every complex pair.
Claim 5 gains graded Morita type in the split case. The distinction
between stable and derived equivalence remains relevant.
