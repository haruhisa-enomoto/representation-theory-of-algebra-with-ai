# An adjoint pair and idempotence of the lifting ideal

Date: 2026-12-16T00:50:06+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
at the strictly separated cut (t,f) over algebraically closed k.
Work in the finite HRS heart h=f[1]*t of finite left B-modules.
Let 𝒫 consist of maps lifting through every epimorphism onto their
target and ℐ be the dual ideal. Write D for k-duality and τ,τ⁻ for
Auslander–Reiten translation and its inverse on the relevant stable
categories. Use t and f also for the radical and quotient functors.

## Statements

The following formulas on objects give an intrinsic adjoint pair
𝕃 ⊣ ℝ of functors on h, with 𝕃²=0=ℝ²,

    𝕃Y = (fτ H⁰Y)[1],             ℝZ = tτ⁻ H⁻¹Z.

Specifically there are natural isomorphisms

    Hom(𝕃Y,Z) ≅ Nat(D Hom(−,Z),Hom(Y,−)) ≅ Hom(Y,ℝZ).              (1)

All Hom spaces in (1) are in h and the functors in the middle
take values in k-vector spaces. Over the largest stage acting on a
positive label P, the canonical maps

    P ⊗ₖ D𝒫(Y,P) → 𝕃Y,          ℝZ → P ⊗ₖ ℐ(P,Z)                (2)

are epic and monic in h, respectively. Here the right-hand tensor
uses ℐ(P,Z) as coefficient space, since the individual maps out
of ℝZ are indexed by Dℐ(P,Z). Use the corresponding heart over the
stage. For a negative label use its shift.

In the escape case of [Claim 94](2026-12-12-205617-escape-or-stabilization-of-all-interval-simples-at-a-strict-cut.md)
the two ideals satisfy

    𝒫² = 𝒫 ≠ 0,                  ℐ² = ℐ ≠ 0.                         (3)

In the stationary case both are nilpotent. In (3), for any fixed
X,Y all maps in 𝒫(Y,X) are sums of composites of two maps in 𝒫
through a **single** sufficiently late lower tilting generator M,
allowing repetitions of M. This holds for every sufficiently late M
with the threshold depending on X,Y. There is a dual upper version.

## Representing the transformations

For fixed Y use the [source formula](2026-12-15-224401-vanishing-of-projectively-trivial-maps-out-of-an-object-and-a-change-of-heart.md).
It gives inclusions natural in X,

    D𝒫(Y,X) ↪ Hom(X,𝕃Y).

These are the images of Hom(X,(τ H⁰Y)[1]) after projection. At
X=B[1] the inclusion is an equality by projectivity of B. Thus
postcomposition with any 𝕃Y→Z following

    D Hom(Y,X) ↠ D𝒫(Y,X) ↪ Hom(X,𝕃Y)

gives, on dualizing, a transformation in (1). This construction is
injective, by evaluation at B[1]. Indeed 𝕃Y is shifted from f
and Hom(𝕃Y,Z) identifies with Hom_B(fτ H⁰Y,H⁻¹Z).

For the converse, any transformation in (1) has image in 𝒫(Y,−)
because its domain sends epimorphisms to surjections. At B[1] the
dual map therefore factors through D𝒫(Y,B[1])=fτ H⁰Y. The
resulting map into H⁻¹Z is B-linear by naturality for right
multiplications. This recovers the desired map 𝕃Y→Z. To see
that the component there suffices, every object U[1] for U∈f
is a quotient in h of sums of B[1] by an ordinary projective
cover. Use surjectivity of the domain on epimorphisms again.
Every X in h is a subobject of a sum of such U[1] by the
[upper cogenerators](2026-12-13-024816-projectively-trivial-maps-in-the-finite-tilted-heart-and-the-interval-limit.md#testing-the-ideal).
Now use injectivity of the codomain on monomorphisms. This proves
the first isomorphism, naturally in Z. The opposite proof gives the
second naturally in Y. Representability supplies the functoriality
in the other variable and the adjunction. The two squares vanish
by ordinary cohomology. Equivalently 𝕃Y is the coend in h of
D Hom(Y,X) ⊗ₖ X over X, by the universal property (1).

For (2), [detection at P](2026-12-15-235429-the-largest-stage-acting-on-one-label-and-a-quadratic-bound.md#the-intrinsic-test)
says that a map out of 𝕃Y is zero if it kills all the displayed
components from P. This is exactly epicity. Use the second
isomorphism for monicity and apply the opposite argument for
negative labels.

## Composing lifting maps

In the escape case every nonzero object admits a nonzero map
in 𝒫 ending at it by [Claim 103](2026-12-13-024816-projectively-trivial-maps-in-the-finite-tilted-heart-and-the-interval-limit.md).
Thus every nonzero b:X→Z is detected by precomposing with some
p:W→X in 𝒫. Indeed take a nonzero such map into im b and lift it
through X in 𝒫. This uses surjectivity of 𝒫(W,−) on epimorphisms,
also proved there.

Now a nonzero functional on 𝒫(Y,X) gives a nonzero b:X→𝕃Y
by the inclusion in the preceding section. Choose p as above.
By naturality bp represents the functional pulled back along
postcomposition by p, so some q in 𝒫(Y,W) has pq detected by the
original functional. As no nonzero functional annihilates 𝒫²(Y,X),
we obtain (3) by finite dimensionality and duality. Nilpotence in
the stationary case is Claim 103.

Finally choose finitely many such products spanning 𝒫(Y,X).
Every intermediate object W receives an epimorphism from a sum of
copies of M for all sufficiently late lower choices. Lift q through
it in 𝒫 and precompose p with it. Expanding the resulting matrices
gives the claimed factorization for the fixed endpoints. This does
not permit setting X=Y=M after choosing the threshold. The ideals
𝒫(M,M) in the finite endomorphism algebras are themselves nilpotent
by [Claim 104](2026-12-13-031517-small-quotients-of-the-endomorphism-algebras-near-a-strict-cut.md).

## Canonical implications

This adds (1) and the nilpotent or idempotent dichotomy to Claim 103,
and the generation and cogeneration tests (2) at the stage of
Claim 104. It leaves open which case occurs.
