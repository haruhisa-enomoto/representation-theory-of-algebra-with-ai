# Gradings and zeroth Hochschild homology for square-zero extensions

Date: 2026-11-19T12:48:38+09:00
Agent: /root
Status: proved/agent, not independently audited or owner-checked.

Work over any field with finite-dimensional split basic algebras. Write
A for an extension of Gamma by a square-zero bimodule J, and choose lifts
of the vertex idempotents. Write E for their split semisimple span. An
external tensor is X tensor_k Y with the ordinary separate actions of
Gamma on the left module X and the right module Y.

## Two gradings

For a directed Gamma, number the vertices so e_i Gamma e_j vanishes for
i > j and each diagonal block is k. Suppose rad(Gamma) annihilates J on
both sides. Give each strictly upper block e_i A e_j weight j-i. In each
diagonal block put the idempotent in degree zero and the kernel in
degree one. Put all strictly lower blocks in degree one. Products within
the strictly upper part add their endpoint differences. Every radical
factor in a diagonal or lower block lies in J and annihilates the radical
on both sides. These assignments give a positive grading with A_0 = E,
for any extension class. Finite global dimension implies det C(A) = 1.

Now suppose rad(Gamma)^2 = 0, with no directedness hypothesis, and
J = direct sum_a X_a tensor_k Y_a. Give Gamma its radical grading in
degrees 0 and 1. For each X and Y put the socle in degree 1 and choose
an E-linear complement in degree 0. This is a module grading because
the radical sends each module into its socle and kills that socle.

For one summand, the natural graded isomorphism

    HH^2(Gamma, X tensor_k Y) = Ext^2_Gamma(DY, X)

uses left modules and the dual grading (DY)_j = D(Y_(-j)).
Indeed X tensor Y = Hom_k(DY,X), and evaluating a bimodule bar
cochain on DY is the ordinary module bar cochain isomorphism, preserving
internal degree. The top of DY is D(soc Y) in degree -1. A minimal graded
projective cover of DY is generated in degree -1 and its radical lies
in degree 0. Consequently the first syzygy is semisimple in degree 0,
and the second is semisimple in degree 1. Every map from that second
syzygy to X lands in soc X, in degree 1. Thus Ext^2 is concentrated in
internal degree zero, including when either syzygy vanishes. This works
for the direct sum by additivity. As E is separable, extension classes
have normalized E-relative cocycle representatives, and taking their
degree-zero parts preserves the class. The resulting isomorphic algebra
A has a nonnegative grading, with

    A_0 = E plus J_0,     J_0^2 = 0.

Here J_0 is the sum of the tensors of the chosen socle complements.

For completeness, in either grading, if A has finite global dimension
then A_0 does too. The maps A_0 -> A -> A_0 split the relative reduced
bar complex for Tor^{A_0}(E,E) into the one for A as a chain retract
(the augmentations to E agree). Bounded Tor of the simples is equivalent
to finite global dimension. The degree-zero square-zero algebra therefore
has acyclic arrow quiver: its simple resolutions follow successive
paths with multiplicities. Its Cartan determinant is one. Minimal graded
resolutions of the simples over A have nonnegative internal shifts and
terminate, since they remain minimal on forgetting the grading. Taking
their graded composition multiplicities gives a polynomial right inverse
over Z[t] to the graded Cartan matrix C_A(t). Hence det C_A(t) is constant
and det C_A(1) = det C_A(0) = det C(A_0) = 1. The same argument for the
first grading uses just A_0 = E.

## Trace test over directed quotients

For arbitrary J over directed Gamma, there is a vector-space identity

    HH_0(A) = E direct sum (J / [Gamma,J]).

To see this, off-diagonal Peirce blocks are commutators with idempotents.
Choose an E-bimodule section of A -> Gamma equal to the identity on E.
Its lifted radical has strictly upper support. Commutators of two such
lifts are strictly upper, and commutators involving J are just the given
Gamma-actions because J^2 = 0. The diagonal projection of [Gamma,J]
lies in [Gamma,J] by Peirce decomposition. This proves the identity,
independently of the cocycle. Claim 42 now shows finite global dimension
requires J / [Gamma,J] = 0. For an external summand this quotient is
Y tensor_Gamma X by the balancing relations. In particular repeated
copies built using a nonzero module M and its dual on opposite sides
always give infinite global dimension: D(M tensor_Gamma DM) = End(M)
for right M (as vector spaces). Reciprocal pairs of distinct modules
with zero mutual Hom can pass this test.

## Canonical implications

Over directed bases, increasing the number of vertices, the base global
dimension or the number of semisimple summands cannot produce the target
from semisimple kernel bimodules. Radical-square-zero bases are excluded
for all finite sums of external tensors, including nonsemisimple factors.
Over the remaining directed bases the trace test applies separately to
each summand.
