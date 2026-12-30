# The dominion at a stage and the kernels at covers

Date: 2026-12-16T13:52:48+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
over algebraically closed k with simple target F and base B. Letters
A,C,S denote genuine finite stages in F, allowing B. All relative
signs are for the induced cuts (t_A,f_A). Write

    J(A,S) = ker(S⊗_A −),       G(A,S) = ker Hom_A(S,−)
    O_A = {X∈t_A : τ_A X∈t_A},

for A⊆S, using finite left modules. We have J(A,S)⊆t_A.
Indeed any module outside t_A maps nontrivially onto a negative
label, which embeds into F. Thus it has a nonzero map into an
S-module. There is the dual inclusion G(A,S)⊆f_A. For fixed A
these classes exhaust the two sides, by the growing minimum
simple size and relative simplicity as in
[the tilting calculation](2026-12-16-133602-the-two-tilting-faces-detected-by-induction-at-a-stage.md).

## Results

For S strictly larger than B, write

    H(S) = Dom(B,S) = {s∈S : s⊗1=1⊗s in S⊗_B S}.

There are largest stages A₀,A_l,A_r inside S with the respective
properties

    A₀⊆H(S),     A_l/B∈J(B,S),     D(A_r/B)∈G(B,S).               (1)

Then A_l+A_r⊆A₀⊊S. Each of the three operations on stages is
order preserving and eventually contains any prescribed stage.
At A=A₀ or A_l we have

    J(A,S) ⊆ O_A.                                                (2)

At A=A₀ or A_r we have the opposite result, i.e. τ_A⁻V∈f_A
for every V∈G(A,S). We do not assume that H(S) itself is a
genuine stage or that the three maxima coincide.

Consequently (2) and its opposite hold for **every cover** A⊊S
in the stage order, meaning that no stage is strictly between
the two. They also hold at every elementary step of Claim 92,
without requiring it to be a cover. In particular any positive
A-label lost in such a step has translate in t_A, and any
negative one lost has inverse translate in f_A. If O_A=0
there is no loss on the positive side in such a step, and the
positive ordinary simples stay exactly the same.

For fixed A the sum of all the covers of A is contained in one
finite stage. The same single bound holds after including all
S above A for which (2) holds.

## Properness and maxima

The [dominion calculation](2026-12-13-043804-pair-generation-at-a-cut-and-the-iterated-dominion-of-a-kronecker-algebra.md)
shows H(S) is the algebra of elements acting naturally on all
S-modules and all B-maps between them. If H(S)=S then restriction
is full. Its essential image is closed under kernels, cokernels,
sums and summands, and contains one fixed nonzero module and all
sufficiently long labels. By pair generation in the same note
it must be mod B. In particular B has an S-action, and the map
S→B given by evaluation at 1 has composite with the inclusion
equal to the identity on S by fullness. This contradicts S≠B.
This argument over any base stage uses the
[transfer of the minimum hypotheses](2026-12-13-035704-the-minimum-rank-hypotheses-at-finite-stages-and-on-images-of-tilting-modules.md)
and the stage tests.

Each property in (1) persists under sums of stages by the
stage sum rule, using quotient closure of J and submodule
closure of G. The maxima exist by finite dimension. The
universal derivation

    δ:S→Ω=ker(S⊗_B S→S),      δ(s)=1⊗s−s⊗1

vanishes on B and takes values in an S-bimodule. It therefore
kills A_l and A_r by adjunction, yielding the inclusions. If
S increases then H(S) increases by the tensor test, and J and G
increase by restriction of modules. The exhaustion statement
for J and G applies to the two signs of any fixed stage quotient
by B. This proves the cofinality assertions.

## Detecting the translate

If A⊆H(S) then the natural map S⊗_B S→S⊗_A S is an isomorphism.
Indeed all required balancing relations follow from the tensor
equalities defining H(S). In particular Dom(A,S)=H(S).

Let A=A₀ or A_l and X∈J(A,S). If V=f_A τ_A X is nonzero,
projection onto V gives a nonzero bimodule map

    X⊗ₖD V → F/A

by the [tensor description](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md#obtaining-a-tensor-at-any-stage).
Its image is C/A for a stage C strictly containing A, by the two
signs and the tensor square test. The image lies in S/A, because
the composite to F/S vanishes by J(A,S). The map induced on
S/A by δ also kills this image by the same argument, since δ
factors through the quotient as an A-bimodule map. Thus C⊆H(S).
This contradicts maximality for A=A₀.

For A=A_l we also have S⊗_B A=S by right exactness, multiplication
and (1). Consequently S⊗_B X=S⊗_A X=0. Now C/A belongs to
J(B,S) by generation, so C/B belongs to it by extension closure.
This contradicts maximality for A=A_l. Hence V=0 in both cases.
The other sign follows over the opposite algebra.

## Two applications

With base A and A⊊S a cover, properness forces the first maximum
to be A. For an elementary step the dominion is A by the
[product rule](2026-12-16-124514-the-product-rule-for-opposite-lifts-of-multiplication.md)
and [the generation on both sides](2026-12-16-125348-restriction-of-the-commutant-along-an-elementary-exhaustion.md).
This includes the step after passage to the radical quotient.
Loss of a positive label is exactly membership in J(A,S) by the
[unit test](2026-12-15-235429-the-largest-stage-acting-on-one-label-and-a-quadratic-bound.md).
If no positive label is lost, every positive A-simple remains
simple. Every positive S-simple restricts to a positive A-label,
so it has a positive A-simple quotient and the quotient map is
S-linear by the source sign. This gives the simple assertion.

Finally choose the positive A-label T in an elementary pair of
Claim 92. Its translate maps nontrivially to a negative label,
so T∉O_A. Thus every S with (2) admits T. The largest stage
admitting T gives the common finite bound. Covers exist since
proper enlargements exist and their dimensions are integers.

## Canonical implications

The restriction at a cover involves **all** modules killed by
induction and its dual. It does not assert that these kernels
are nonzero. Iterating any maximum of (1) downwards terminates
at B, and the number of iterations is unbounded as S grows
by order preservation and cofinality.
