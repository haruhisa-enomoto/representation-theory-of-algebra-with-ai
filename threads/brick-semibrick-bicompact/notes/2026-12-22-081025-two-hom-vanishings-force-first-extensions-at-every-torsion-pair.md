# Two Hom vanishings force first extensions at every torsion pair

Date: 2026-12-22T08:10:25+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional E-finite algebra over **any**
field k. Fix an arbitrary torsion pair (t,f) of finite left
modules. With D denoting k-duality put

    D(t) = {Y∈Mod A : Hom(t,Y)=0=Hom(Y,f)},
    ℰ(t) = {Y∈Mod A : Hom(t,Y)=0=Ext¹(f,Y)}.

## The separation

One has **D(t)∩ℰ(t)=0**. More precisely there exist T∈t, F∈f
and a positive integer c such that for every left module Y
each of the following two quantities is at least dimₖ Y
after multiplication by c:

    hom(T,Y) + dimₖ(DF⊗_A Y) + ext¹(F,Y),
    hom(T,Y) + dimₖ(DF⊗_A Y) + dimₖ Tor₁ᴬ(DT,Y).                 (1)

Here hom and ext¹ denote k-dimensions, including cardinals.
Thus if 0≠Y∈D(t), writing μ=dimₖ Y,

    dimₖ Ext¹_A(F,Y) = dimₖ Tor₁ᴬ(DT,Y) = μ,
    Ext¹_A(Y,T) ≅ D Tor₁ᴬ(DT,Y).

For finite Y the last term of the second line in (1) is just
ext¹(Y,T). On **every** approximation to the common zero
face C_t both fixed extension dimensions are bounded below
by a positive multiple of ordinary dimension.

The two tests for [brick-infinitude](2026-12-22-072043-orthogonality-with-coefficients-and-a-brick-brauer-thrall-test.md) therefore
call for different infinite modules at an E-finite algebra.
In particular the [least category for the infinite bricks](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md)
at I and the [relative injective category](2026-12-22-065108-relative-injectives-and-all-definable-subcategories-through-a-torsion-pair.md)
ℰ(I) have zero intersection, as do the former and the
elementary dual of the corresponding relative injectives on
the other side.

## Passing to a faithful module

Suppose 0≠Y∈D(t)∩ℰ(t). Pass to C=A/ann Y with the restricted
torsion pair. Both torsion decompositions and the two Hom
tests restrict, and the comparison on ordinary Ext¹ between
C-modules is injective. Thus the same hypotheses hold over C,
which is E-finite by [the quotient theorem](2026-12-22-073659-surjections-of-torsion-lattices-and-canonical-semibricks.md).
In the proof below use A,t,f for these new data.

We now have

    {}_A A ∈ f,                 D(A_A) ∈ t.                    (2)

Indeed the regular module embeds by evaluation in a finite
sum of copies of Y, using faithfulness and finite dimension
of A. Also the maps Y→D(A_A) given by k-linear forms λ on
Y via y↦(a↦λ(ay)) have images spanning the dual regular
module, since the common annihilator in A of these images
is zero. A finite sum suffices. This proves (2) by the Hom
vanishings.

## A positive size

Use the [calculation of ordinary tests](2026-12-22-065108-relative-injectives-and-all-definable-subcategories-through-a-torsion-pair.md)
for ℰ(t). By (2) the category of its coherent tests with
arrows reversed is h_t=f[1]∗t. The definable closure of Y
is nonzero, and so is represented by a quotient by a proper
Serre subcategory. By [separation for wide intervals](2026-12-22-063043-wide-intervals-and-multiplicities-of-simples-in-the-tilted-heart.md)
this quotient admits a nonzero nonnegative additive size λ.
On h_t its pullback has the form θ applied to the alternating
ordinary class, with θ nonnegative on t and nonpositive on f.
In particular θ≠0.

The resulting size on ordinary coherent tests is exactly

    n_θ(X) = −θ[X/tX] = max_{V⊆X} θ[V] − θ[X]                  (3)

on Hom(X,−), because the reversed functor sends that test to
(X/tX)[1]. The size is determined by these values via the
three representables in a presentation, using the cokernel
of the presenting module map for the third. The value n_θ(A)
is strictly positive: all tests are subquotients of finite
sums of the underlying space test. By
[the ordinary profile formula](2026-12-21-235236-the-diagonal-derivative-of-the-real-e-pairing.md)
n_θ normalized by this value is a limit of profiles of finite
modules over k.

This limit lies in C_t: the tests on t and the outgoing tests
on f vanish identically on the definable closure of Y. Here
use the tensor tests for the latter. By the
[zero deficit formula](2026-12-21-233452-hom-at-a-weakly-separated-torsion-pair.md#the-zero-set-of-the-support-deficit)
the limiting composition vector has θ-value zero. Indeed
the strict numerical torsion and free classes of θ are
contained in t and f, and the deficit bounds the absolute
weight. In unnormalized notation,

    θ[v(n_θ)] = 0.                                              (4)

## Positivity using just the dual regular module

For clarity we give the argument with nonsplit conventions.
Use one indecomposable projective P_i per simple type and
write θ=Σ θ_i dimₖ Hom(P_i,−) with real coefficients. Define
the rational quadratic form on these coordinates by

    q(x) = x(Σ_i x_i [P_i]).

Using (2) and (3) in (4) gives

    0 = Σ_i θ_i n_θ(P_i) = −q(θ).                               (5)

This contradicts strict positivity of q at any nonzero θ
nonnegative on all quotients of D(A_A).

Here is that positivity argument, extending the
[finite-stage version](2026-12-12-210451-positive-quadratic-values-tending-to-zero-on-the-interval-images.md#strict-positivity-at-each-finite-image)
to weak inequalities. These finitely many quotient-class
inequalities give a rational polyhedral cone. For every
nonzero integral x in it take a two-term presilting complex
P of class x, using E-finiteness. Its differential is
monic: the dimension of Hom(P,D(A_A)[1]) is the maximum
of the negative x-weights of quotients of D(A_A), hence
zero by the [presilting formula](2026-12-21-233710-a-continuous-e-pairing-on-real-weights.md).
Equivalently apply Hom to the differential and use the
injective cogenerator. The Euler self-pairing of P is now
the dimension of its endomorphism space, since P is a
module up to quasi-isomorphism and presilting. This pairing
is q(x), so q(x)>0.

It follows that q is nonnegative on the cone. A nonzero zero
in the relative interior of any face would belong to the
kernel of the polar form restricted to the span of that
face, by differentiation in all directions there. This
kernel is rational, giving a nonzero rational zero in the
same relative interior, impossible by scaling. This proves
strict positivity, and therefore the separation.

## Uniform tests and duality

In the abelian category of coherent functors on finite modules,
the tests Hom(T,−), DF⊗− and Ext¹(F,−) as T,F vary generate
the whole category as a Serre subcategory. Indeed their common
zero category is zero by separation, so apply the
[Serre correspondence for definable categories](2026-12-22-065108-relative-injectives-and-all-definable-subcategories-through-a-torsion-pair.md).
In particular the underlying space functor is filtered by
subquotients of finite sums of these tests. Take the sums
of the finitely many T,F used. Evaluation is exact, also
on infinite modules by filtered colimits, yielding the first
bound in (1). Apply the opposite result and elementary duality
of coherent tests for the second bound. In detail, duality
on finite modules followed by vector-space duality takes
the three right tests to the two Hom or tensor tests shown
and Tor₁ᴬ(DT,−). Their finite filtrations by subquotients
dualize, then pass to arbitrary modules by filtered colimits.
Enlarge T,F to common sums. The upper bounds for infinite
Y follow by finite projective terms, and the last identity
is ordinary Hom-tensor duality.

## A nonsplit sequence that persists under every embedding

Let I=[u,s] be a maximal interval avoiding functorially finite
points. There exist negative labels U,V at s and a nonsplit
sequence

    0 → U → E → V → 0

such that **every** map E→U′ to a negative label at s kills U.
This holds even for maps to arbitrary modules whose finite
submodules embed in negative labels. There is a dual result
at u for positive labels. One can require U arbitrarily
large with V fixed.

Indeed at t=s some nonzero member of 𝓜_I has nonzero
Ext¹ from an object of f by (1). Filter that object by
negative labels to get V with Ext¹(V,−) nonzero on 𝓜_I.
The surviving element test yields a class in Ext¹(V,U)
whose pushout is nonzero along every embedding into a
negative label. Every nonzero map U→U′ is such an embedding.
Now use the connecting sequence. Push forward first to any
sufficiently long U to obtain the last assertion. For the
dual use the opposite interval.

Consequently there are single finite labels V negative at
s and P positive at u such that

    hom(V,X),     hom(X,P),     ext¹(V,X),     ext¹(X,P)

are **all** at least c′ dimₖ X on every sufficiently long
label X of either list, with c′>0. Apply the quantitative
part of the least category theorem to Ext¹(V,−) and
Tor₁ᴬ(DP,−), and the ordinary label tests. These Ext¹
and Tor₁ tests each have value of dimension dimₖ Y on
every nonzero Y in either of the categories L,R there.
