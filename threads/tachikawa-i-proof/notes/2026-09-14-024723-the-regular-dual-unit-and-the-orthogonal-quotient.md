# The regular-dual unit and the orthogonal quotient

Date: 2026-09-14T02:47:23+09:00
Agent: /root
Status: proved/agent; the dominant-dimension consequence is also known in the literature

Let A be finite-dimensional over any field, W=DA, and
E=Hom_A(W,A) with (a h b)(w)=h(w a)b. Assume

    Ext_A^i(W,A)=0 for every i>0,
    E ~= A as A-bimodules.                                  (1)

The second assumption is additional, not a consequence established
from the first. This note gives an all-degree quotient argument under
(1), and identifies exactly why the resulting derived tensor
idempotents do not split the regular module. It does not prove
universal Tachikawa I.

The extra bimodule condition is the known gendo-symmetric condition;
the precise source comparison is in section 5. The proof below does
not require a finiteness assumption on the trace quotient or its
finitistic dimension.

## 1. A quotient-amplitude lemma

Let Q be a quotient algebra of A, let K be a finite left Q-module,
and suppose there is a triangle in D(A)

    K[1] -> Z -> Q -> K[2]

with RHom_A(Z,A)=0. Then

    RHom_A(Q,A)=0,
    Ext_A^i(X,A)=0 for every i>=0 and every left Q-module X.  (2)

To prove this, set B=RHom_A(Q,A), a bounded-below complex of
left Q-modules using precomposition by the right action on Q.
Derived adjunction for restriction gives

    RHom_A(K,A) ~= RHom_Q(K,B).

No homological-epimorphism assumption is needed: if J_A is a
bounded-below injective resolution of A, Hom_A(Q,J_A) consists
of injective Q-modules and computes B, and the assertion is
ordinary Hom adjunction on this complex.

Applying regular duality to the triangle gives

    B ~= RHom_Q(K,B)[-2].                                   (3)

If B were nonzero and g its first cohomology degree, then
RHom_Q(K,B) would have no cohomology below g, since K is an
ordinary module. Its shift by -2 has no cohomology below g+2,
contradicting (3). Thus B=0. Applying the same derived adjunction
to any left Q-module X proves (2), including Hom and including
modules not assumed finite.

The argument also works with Q in the triangle replaced by any
finite projective generator P of mod Q. Indeed
RHom_Q(P,B) has the same first nonzero degree as B, whereas
RHom_Q(K,B)[-2] begins at least two degrees later. The generator
condition is necessary for this comparison of first degrees.

## 2. The map supplied by the regular-dual unit

Fix the bimodule isomorphism A->E and let lambda:W->A be the
image of 1. Then lambda is a bimodule map, and the isomorphism is

    a |-> [w |-> lambda(w)a].                               (4)

Put I=tr_(Aop)(W,A) and J=tr_A(W,A). The unconditional
Morita-context identity I E=E J from
[Claim 4's two-sided trace calculation](2026-09-14-012244-the-two-sided-trace-tensor-and-its-first-tor.md)
and E=A give I=J. Equation (4) shows im lambda=I, and its
kernel is the common kernel of all regular maps from W. Thus,
by the canonical trace-kernel identity,

    Q=A/I,        K=ker lambda=DQ.

In particular K is a Q-module on either side. For
Z=Cone(lambda), in degrees -1 and 0, there are triangles

    W -> A -> Z -> W[1],
    K[1] -> Z -> Q -> K[2].                                 (5)

Applying RHom_A(-,A) to the first triangle gives an isomorphism
RHom_A(A,A)->RHom_A(W,A): in degree zero it is (4), and (1)
removes all other degrees. Hence RHom_A(Z,A)=0. Section 1
applies to the second triangle and proves (2) for this actual
trace quotient.

Finite duality gives the same hypotheses on the opposite side.
Explicitly, Dlambda is a bimodule map, and dualizing (4) expresses
every right-linear map W->A uniquely as a left multiple of
Dlambda. The full Ext hypothesis also passes to the opposite
side. Repeating the argument proves

    Ext_(Aop)^i(Y,A)=0 for every i>=0 and every right Q-module Y.
                                                               (6)

## 3. Infinite dominant dimension, without a quotient finiteness bound

Every indecomposable injective D(pA) which is not projective
has its simple socle among the simple Q-modules. Indeed p
belongs to I exactly when pA is injective: a surjection from
a finite sum of right copies of W onto pA splits, and the
converse follows directly from the trace definition.

Let J_A be a minimal injective resolution of A. For a simple
left module S, every differential of Hom_A(S,J_A) is zero,
because the relevant cosyzygy is essential in each injective
term. If a nonprojective injective D(pA) occurred in J_A^i,
its simple socle S would therefore give Ext_A^i(S,A)!=0.
But S is a Q-module, contradicting (2). Consequently every
term of J_A is projective-injective:

    domdim(_A A)=infinity.

The opposite argument gives the same conclusion on the right.
This does not use finite fin.dim(Q), unlike Claim 6's criterion
starting only from orthogonality of K. Here the whole quotient
category, not just its injective cogenerator, has regular
orthogonality. Neither argument makes Q zero.

## 4. Derived tensor idempotence retains the nonzero connecting class

The unit condition gives W tensor_A W=DE~=W as bimodules.
Moreover the left and right annihilators of I are zero. For
example I a=0 would imply E a=0 by the trace definition,
contradicting the faithful right regular module in (4).
Use the opposite-side unit condition for a I=0. Finite duality
therefore gives IW=WI=W.

It follows that lambda tensor W and W tensor lambda are
surjections W tensor_A W->W, hence isomorphisms by dimensions.
The full hypothesis identifies the derived square with this
ordinary square. Tensoring (5) now gives, in D(A^e),

    W tensor_A^L W ~= W,
    W tensor_A^L Z = Z tensor_A^L W = 0,
    Z tensor_A^L Z ~= Z.                                   (7)

These tensor relations are not an additive splitting of (5).
To see the actual connecting map, first observe that
RHom_A(W,Z)=0. Applying RHom_A(W,-) to (5), the map
End_A(W)->Hom_A(W,A) sends right multiplication by a to
lambda(-)a, so is an isomorphism by (4); all positive groups
on both sides vanish by injectivity of W and (1).

Apply RHom_A(-,Z) and RHom_A(Z,-) to the first triangle in
(5). The two orthogonalities give

    RHom_A(Z,Z) ~= Z ~= DZ[1]                              (8)

as derived bimodule objects, not an asserted identification
of their dg multiplications. In particular

    End_D(A)(Z) ~= Q^op,
    Hom_D(A)(Z,Z[-1]) ~= DQ as vector spaces,
    Hom_D(A)(Z,Z[r])=0 for r notin {-1,0}.                  (9)

For the ring assertion, precomposition with A->Z identifies
End_D(A)(Z) with H^0(Z)=Q as vector spaces. Right multiplication
by a on Z maps to a+I, so it induces the ring isomorphism
Q^op->End_D(A)(Z).

The connecting map delta:Z->W[1] in (5) is the image of
id_Z under the isomorphism

    End_D(A)(Z) -> Hom_D(A)(Z,W[1]).                         (10)

Thus delta is nonzero whenever Q!=0. The triangle splits
exactly when Q=0, equivalently when A is self-injective.
In particular the derived tensor orthogonality in (7) does
not remove the very extension which carries the obstruction.

## 5. Source comparison and the remaining scope

The local source catalog was checked before consulting the source.
Tiago Cruz and Rene Marczinzik, *A new formula for the classical
dominant dimension using bimodules*, arXiv:2508.18398v2, source
`Bimodules_and_dominant_dimension.tex`, lines 863--870, records:

- E~=A as bimodules characterizes gendo-symmetric algebras,
  with the characterization attributed to Fang--Koenig.
- For such A, domdim A is one plus the first positive degree
  with Ext_A^i(DA,A)!=0, including infinity.

The official [arXiv page](https://arxiv.org/abs/2508.18398v2)
was checked on this date and still lists v2 as current. Its
lines 1145--1163 and 1230--1244 also identify the corresponding
diagonal Gorenstein-projective condition. Consequently the
dominant-dimension implication in section 3 is known; it is
not a missing literature implication or a new resolution.

The quotient-amplitude proof and the explicit cone calculation
are direct agent arguments here, without a novelty claim.
For a general Tachikawa candidate E need not be the regular
bimodule. Even assuming it is projective does not supply the
projective-generator and common-quotient support conditions
needed for the variant of section 1. Those conditions must be
proved before applying that argument outside (1).

## Canonical implications

Claim 11 records the entire orthogonal quotient and its
two-term derived cone under the explicit regular-dual unit
assumption. This is a useful all-degree calculation, not a
universal consequence obtained from Tachikawa vanishing alone.
Even in this extra-assumption case, removing Q would require
a further argument: infinite dominant dimension is not a
proof of self-injectivity, and (10) prevents simply declaring
the canonical triangle split.

No computation engine, data file, manuscript edit, or change
of research target is involved. Universal Tachikawa I remains
open in this campaign.
