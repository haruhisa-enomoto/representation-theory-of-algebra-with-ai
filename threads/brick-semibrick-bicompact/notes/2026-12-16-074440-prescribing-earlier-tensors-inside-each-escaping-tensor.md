# Prescribing earlier tensors inside each escaping tensor

Date: 2026-12-16T07:44:40+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the complex minimum model of
[Claim 113](2026-12-16-073440-triangular-matrices-in-the-endomorphisms-of-both-tensor-inputs.md).
Write R for the interval limit and F for the simple target.
Use 𝕃⊣ℝ for the adjunction on h and 𝒫,ℐ for the two ideals
of Claim 103. Write p for the additive length on h given by
the strict separator. All tensor inputs below have the signs

    T∈t,    U∈f,    α:T⊗ₖD U→F/B

with α a B-bimodule map. Recall the
[tensor identifications](2026-12-12-224121-the-image-of-the-interval-limit-and-maps-between-tilting-generators.md)
and their [natural transformation form](2026-12-16-005006-an-adjoint-pair-and-idempotence-of-the-lifting-ideal.md).

## Statement

To α correspond adjoint maps

    c_α : T → ℝ(U[1]),          h_α : 𝕃T → U[1]

and a unique lift α̃ to R/B. We will use the equivalent tests

    c_α∈𝒫       ⇔       h_α∈ℐ.                                    (1)

Take a sequence α_i whose images eventually lie outside every
fixed stage modulo B. Then the following hold.

* For any fixed Y∈t and V∈f, eventually there is one map
  a:Y→T_i in 𝒫 such that every β:Y⊗ₖD V→F/B satisfying (1)
  is obtained as

      β = α_i (a⊗D b),        b:U_i→V,    b[1]∈ℐ.                (2)

  Thus one can prescribe any fixed finite array of these earlier
  tensors, including zeros, between direct sums of inputs.
* For every finite-dimensional subspace E of R/B, all sufficiently
  late images of α̃_i contain E. The analogous statement holds
  for α_i in F/B. Consequently for each such E one finite stage
  bounds the F/B images of all tensors whose lifts miss E.
* Every finite t-submodule of any L of Claim 112 embeds in every
  sufficiently late T_i by a map in 𝒫. This includes any fixed
  finite number of copies. There is a dual assertion for D U_i.
  In particular p(T_i) and p(U_i[1]) both tend to infinity.

Thus a uniform bound on **either** input length at the cut gives
a uniform finite-stage bound. The same holds if one input is
restricted to subobjects of any fixed object in h, or dually
to quotients. The size of the cohomology modules may be unbounded.

## Computing an evaluation

We include the computation to track both sides of (2). Omit h
from Hom. For Z∈h write

    d^Z_X : D Hom(X,Z) → Hom(ℝZ,X)

for the transformation corresponding to the identity of ℝZ. Its
transpose at X has image ℐ(X,Z), by the opposite source formula.
For Z,Z'∈h and λ∈D Hom(ℝZ',Z), define b:Z→Z' as the transpose
of d^{Z'}_Z applied to λ. Thus b ranges through ℐ(Z,Z'). Then

    d^Z_{ℝZ'}(λ) = ℝ b.                                           (3)

Indeed for μ∈D Hom(X,Z') and v:X→Z,

    μ(bv) = λ(v d^{Z'}_X(μ)).

This follows from the definition of b and naturality in X.
Apply d^Z_X to this equality of functionals in v. By naturality
the right side gives d^{Z'}_X(μ) d^Z_{ℝZ'}(λ). The left side
gives the transformation corresponding to ℝ b. Representability
proves (3). In particular ℝ sends ℐ into 𝒫, and dually 𝕃 sends
𝒫 into ℐ. Composing with unit or counit gives (1).

For Z=U_i[1] the transformation of α_i is d^Z_X(−) c_{α_i}.
Write J_i(X) for its image. At X=ℝ(V[1]) we therefore have

    J_i(ℝ(V[1])) = { (ℝ b[1]) c_{α_i} : b[1]∈ℐ(U_i[1],V[1]) }.

Use the single map of formula (3) of Claim 113 with this target.
It gives a∈𝒫(Y,T_i) such that the last space composed on the
right with a is the full space 𝒫(Y,ℝ(V[1])). Naturality of the
tensor identification gives (2), with the same equality for the
unique lifts. The assertion on arrays follows by additivity.

## Containment and size

Images of lifts of tensors satisfying (1) span R/B. Indeed Claim
98 gives generation by lifts of the unrestricted tensors. Every
slice of such a lift at a vector in D U has connecting class
in 𝒫(T,B[1]). Conversely all these classes are realized by
slices, using the universal projection τT→fτT. Factor a class
as a sum of products of two maps in 𝒫 through objects of t,
using idempotence and the lower tilting generators of Claim 103.
Realize the second factors into B[1] by slices and precompose on
the first input with the first factors. The resulting tensors
satisfy (1) by the ideal property. Equal connecting classes give
equal slices since Hom_B(T,R)=0. This proves the spanning assertion.

For E choose finitely many such tensors spanning a space of images
containing E and apply (2). The F/B version follows since escape
gives R→F surjective. If the uniform version failed, choose
violations outside increasing cofinal stages. This is impossible
by the sequence assertion. In the stationary case the uniform
bound follows already from Claim 98.

Finally let Y be a finite t-submodule of L. Choose a finite
t-submodule Y' containing it by an inclusion in 𝒫, as in
[Claim 112](2026-12-16-072257-pure-extensions-between-the-countable-torsion-modules-at-escape.md).
Use the single map assertion of Claim 113 for J_i with source
Y and target Y'. The inclusion factors through T_i in 𝒫, so
the first factor is an ordinary injection. Its cokernel belongs
to t. Apply this to any finite number of copies using L to that
power. Taking a single nonzero Y and increasing the number of
copies gives the length bound by additivity. Apply the same
argument to the opposite heart. An object which is a subobject
or quotient of a fixed object in h has bounded p, as required.

## Canonical implications

These results supplement Claim 113. The containment concerns
individual tensors. No assertion that all stages arise as the
image of a single tensor is needed.
