# Small weight and large dimension in the stationary case

Date: 2026-12-16T08:06:08+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
over algebraically closed k. Write R for the original interval limit,
F for the simple target, θ for the strict separator, h=f[1]*t for
the finite tilted heart and p(X)=θ[H⁰X]−θ[H⁻¹X]. Let 𝒫 be the
ideal of projectively trivial maps of h. Use b from Claim 89 in
the original coordinates. Use left modules and write D for k-duality.

For nonzero integral g sufficiently near θ in direction let M_g
be the cokernel of the two-term presilting and N_g its translate,
as in the [small quotient calculation](2026-12-13-031517-small-quotients-of-the-endomorphism-algebras-near-a-strict-cut.md).
Thus M_g has a projective resolution and N_g an injective
coresolution of length one. Suppose g is lower, meaning M_g∈t.
Put H_g=tN_g.

## An exact bound in the tilted heart

For **every** quotient X of M_g in h with 𝒫(−,X)=0 we have

    p(X) ≤ −g·b ≤ p(H_g).                                          (1)

Indeed, with λ₁ the length of the trace in the
[dimension limit formula](2026-12-16-041548-dimension-limits-for-images-and-powers-of-the-lifting-ideal.md),
we have exactly

    p(M_g) − λ₁(M_g) = −g·b.

To see this, take integral u=sθ+e with e≤0 and ‖e‖/s→0, keeping
g fixed. Eventually M_g∈Fac M_u. Therefore Hom(M_g,H_u)=0,
and

    ext¹_B(M_g,H_u) = hom_B(H_u,N_g) = −g[H_u].

Use formulas (3) and (4) of the dimension limit calculation.
Every row of 𝒫 into M_g has image inside the kernel of the given
quotient in h, proving the first inequality. The second follows
from p(H_g)=E(g,θ) by the support formula and the tangent bound
E(g,θ)≥(θ−g)·b from
[Claim 89](2026-12-12-164738-the-limiting-weights-of-the-two-regular-modules-and-the-tangent-of-shifted-hom.md).
Here E(−,θ) is convex by the support formula, θ·b=0 and the
first-order support set contains b. No stabilization is needed
for (1).

## A quotient and a submodule when the simples stabilize

Suppose now that the original interval simples stabilize. Let
A=im(R→F), a finite stage, I=ker(R→A), and take g sufficiently
close in direction also for A. Put

    C_g = A⊗_B M_g,             W_g = Hom_B(A,N_g),
    K_g = ker(M_g→C_g),         X_g = M_g/tK_g,      V_g = fK_g.

Here K_g denotes a module kernel. By the
[stage comparison](2026-12-13-005445-the-common-limiting-weight-on-the-two-sides-of-the-simple-target.md)
the induced two-term complex resolves C_g and its Nakayama
image is W_g[1]. Thus

    Γ_A = End_A(C_g) ≅ End_A(W_g).

We have

    W_g ⊆ H_g,                X_g / I X_g ≅ C_g,
    0 → V_g → X_g → C_g → 0        in mod R,     I X_g = V_g,
    0 → X_g → C_g → V_g[1] → 0    in h.                             (2)

In particular X_g≠0 and satisfies (1). In the opposite model use
the analogous statements at upper weights. For example C_g at
an upper weight is an ordinary quotient of fM_g.

Indeed A/B is in t on the left and its right dual is in f.
Thus Hom_B(A/B,N_g)=0 and (A/B)⊗_B M_g=0 eventually, so the
counit embeds W_g in N_g and the unit onto C_g is surjective.
The object A[1] has 𝒫(−,A[1])=0 since A∈f has an R-action, by
[Claim 103](2026-12-13-024816-projectively-trivial-maps-in-the-finite-tilted-heart-and-the-interval-limit.md).
The dual formula there for 𝒫(M_g,A[1]) says exactly that
every map A→N_g has image in H_g. This gives the first inclusion.

In h the ordinary surjection M_g→C_g has kernel tK_g,
image X_g and cokernel V_g[1], by tilting its ordinary kernel.
As C_g belongs to t and admits R, it is killed by 𝒫 in the
target variable. This property passes to subquotients in h.
Thus X_g and V_g admit R, again by Claim 103. The two ordinary
maps in (2) are R-linear by the source test on X_g and the
kernel, with uniqueness of the action on V_g. More explicitly,
the surjection is R-linear since (R/B)⊗_B X_g=0, and its
kernel gets an R-action which is unique since V_g∈f.
By right exactness A⊗_B X_g=C_g, since M_g→C_g already factors
through X_g, and A⊗_B C_g=C_g by the same unit test. Also
A⊗_B X_g=A⊗_R X_g by the tensor vanishing for X_g. This proves
(2). Nonvanishing follows from the projective lattice isomorphism
and the resolution over A.

## Endomorphisms and the obstruction to lifting

Every endomorphism of X_g descends to C_g, and this gives
an inclusion. In fact

    End_B(X_g) ≅ Hom_B(M_g,X_g),      dim End_B(X_g)=g[X_g],
    D(Γ_A / End_B(X_g)) ≅ Hom_B(V_g,H_g).                         (3)

The quotient here is one of vector spaces. To see the first
isomorphism, any map M_g→X_g sends K_g into V_g, since all maps
M_g→C_g factor over C_g by adjunction. Thus it kills tK_g.
Now Hom_B(X_g,V_g)=0 and X_g∈Fac M_g, proving the inclusion
and the dimension formula. Apply Hom_B(M_g,−) to the ordinary
sequence in (2). The cokernel is Ext¹_B(M_g,V_g), dual to
Hom_B(V_g,N_g). The latter maps land in H_g, by applying the
same test as for W_g to the R-module V_g∈f. This proves (3).
The usual map End_B(M_g)→Γ_A factors through the displayed
subalgebra by functoriality of the unit and the torsion radical.

Write L_A for the matrix (dim e_i A e_j) in the old basic
coordinates and q_A=θᵀ L_A θ>0. For g=sθ+e and ‖e‖/s→0
along lower weights we obtain

    0 < p(X_g) ≤ −e·b,      |X_g| ≍ s,
    dim End_B(X_g) = O(s ‖e‖),
    p(V_g[1])/s → q_A,      hom_B(V_g,H_g)/s² → q_A.               (4)

Here |−| is ordinary dimension. Indeed [C_g]=L_A g, so
p(C_g)/s→q_A, and X_g is between M_g and C_g in ordinary
quotient order. The endomorphism estimate follows by pairing
[X_g] with g and using (1). Finally use (2), (3) and the Euler
formula dim Γ_A=gᵀ L_A g. In particular all sufficiently close
lower weights have V_g≠0. Thus the kernel K_g is **outside t**
for all these weights, even though M_g and C_g are in t.
These statements concern the finite image A of R. In particular
I X_g can be large even though the acting limit has nilpotent
radical in this case.

## Canonical implication

The estimates refine Claim 104 and give Claim 114. They do not exclude stabilization.
