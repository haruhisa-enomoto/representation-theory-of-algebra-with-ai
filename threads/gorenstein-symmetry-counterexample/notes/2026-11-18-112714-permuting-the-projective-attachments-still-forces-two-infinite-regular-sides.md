# Permuting the projective attachments still forces two infinite regular sides

Date: 2026-11-18T11:27:14+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Let Γ and J be the characteristic-zero five-vertex construction over
ℚ. At a finite list of new vertices choose the old attaching modules
L_{s_i} and a permutation π of the indices. Write B for the triangular
algebra with new semisimple corner k^r, P_i=Bf_i, S_i for the new
left simple, and e for the old idempotent. Use D for field duality.

For each column j choose an old short exact sequence
0→U_{0j}→V_{0j}→T_j→0 and a map θ_j:L_{s_j+1}→T_j. Put i=π⁻¹(j).
The left modules U_j,V_j have new component k at i and zero at all
other new vertices. Their added-arrow actions come from
β_i:L_{s_i}→U_{0j} and its composite into V_{0j}. In J' put
J'e=Be⊗_Γ J, J'f_j=i_old T_j, and give the added right arrows the
actions θ_j. Here i_old denotes old left inflation. Pull back the
evaluation J'→⊕_j i_old T_j⊗DP_j along ⊕_j V_j⊗DP_j. The ordinary
bimodule X obtained this way satisfies

    0 → ⊕_j U_j⊗DP_j → X → J' → 0,
    Xf_j=V_j,                  f_i X=DP_{π(i)}.

Then R=B⋉X has both regular injective dimensions infinite. The
[connected cyclic examples](2026-11-18-112714-connected-algebras-with-arbitrarily-many-right-projectives-of-injective-dimension-five.md) have finite injective dimension
at every new right projective. The proof below also covers mixtures
of zero and nonzero β_i, including several cycles with different
attaching weights.

## The consequences of a zero arrow

If β_i=0, with j=π(i), the bimodule Z_i=S_i⊗DP_j splits off X
because it splits from the pullback column V_j⊗DP_j. Write X_i'
for its complement. Finite right regular injective dimension
would imply FⁿS_i=0 for large n, where F=X⊗_B^L−.

In fact an old right projective aR has a mixed summand
Z_i⊗_B^L D(aX_i') in its evaluation source, mapped to zero.
It is S_i tensored with the dual of RHom_{Bᵒᵖ}(DP_j,aX_i').
For some old a this field complex is nonzero. If U_{0j}≠0, use the
injection aU_{0j}⊗DP_j→aX_i' at an occupied vertex. If U_{0j}=0,
the remaining kernels use DP_b with b≠j, which are right injective
and have Hom(DP_j,DP_b)=0. It is enough to compute right Hom
from DP_j into J'.

For completeness, the counit H_{s_j}⊗_Γ^L eB→DP_j, with
H_t=D L_t, is an isomorphism on old components. Its cone at f_j
is the cone of H_{s_j}⊗^L L_{s_j}→k. At other vertices of the same
weight the cone is (H_{s_j}⊗^L L_{s_j})[1]. All these components have
nonzero degree −2 from the central self-extension of L_{s_j}.
The components at different weights vanish. Under right Hom into J'
the induced old term is (J⊗_Γ^L L_{s_j})[−4], whose only cohomology
degrees are three and four. Thus the degree-two term from the new
cone injects if any T_b at weight s_j is nonzero. If all those T_b
are zero, the old term itself remains. These identifications use the
[old projective dual](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md).
Since f_b J'=0 for all b, some old a detects the result. The mixed
summand contributes a shift of S_i to the regular cone, proving the
necessary vanishing.

## Following the new components around a cycle

Assume for contradiction that id(R_R)<∞. The regular evaluation
at f_i is V_{π(i)}→S_i, so Fⁿ(i_old V_{0j})=0 for every j and large
n. Fix b, put Q=−⊗_B^L X and Z_n=Qⁿ(DP_b). For every n write

    E_n=Z_n e,     z_i^n=Z_n f_i,     q_i^n=Z_n⊗_B^L S_i.

For large n, E_n⊗_Γ^L V_{0j}=0 for every j by associativity.
The exact sequence i_old V_{0j}→V_j→S_i at j=π(i) then gives

    z_{π(i)}^{n+1} = Z_n⊗_B^L V_{π(i)} ≅ q_i^n.

The old restrictions E_n belong to the orthogonal sum of
thick(H_0),…,thick(H_m) with m=max s_i. This follows from the
initial H_{s_b}, the lowering action of J and the right factors of
the kernel of X→J'. If β_i≠0, the nonzero map L_{s_i}→V_{0,π(i)}
[detects the entire weight component](2026-11-18-112501-regular-finiteness-detects-the-reflected-weights-in-every-diagonal-pullback.md) at s_i. Hence it
is absent from E_n for all large n, and E_n⊗^L L_{s_i}=0. The
sequence i_old L_{s_i}→P_i→S_i gives q_i^n≅z_i^n in that case.
If β_i=0 the mixed summand above gives q_i^n=0 for all large n.

On a permutation cycle containing a zero β_i, the component at
π(i) is thus zero for every sufficiently large index. Each subsequent
nonzero arrow copies the previous zero component to its successor.
Each subsequent zero arrow gives vanishing there directly. Going
once around the cycle proves z_i^n=0 for every vertex on it and all
large n. At any of its zero arrows both z_i^n and q_i^n vanish,
so E_n⊗^L L_{s_i}=0 as well. Taking V=L_{s_i} in the weight test
removes this weight from E_n. A cycle with only nonzero arrows
already has all its attaching weights removed by their V_{0j}.

Thus every attached weight is eventually absent. The comparison

    ⊕_j (Z_n⊗_B^L U_j)⊗ₖ H_{s_j} → E_{n+1} → E_n⊗_Γ^L J →

decreases all the remaining weights until E_n=0. An old-zero
right B-complex is a sum of shifts of f_i B, and applying Q sends
each such summand to DP_{π(i)}, with nonzero old restriction.
Therefore E_n=E_{n+1}=0 for all sufficiently large n forces
Z_n=0. This proves finite pd for each inflated DP_b under the
assumption of finite right regular dimension.

The [finite-orbit comparison](2026-11-18-112501-regular-finiteness-detects-the-reflected-weights-in-every-diagonal-pullback.md) now gives finite right pd
for all the reflected modules rH_l, at least l−m−1 for l>m+1.
In that comparison Q(f_i B)=DP_{π(i)}, so every new right projective
is still killed by a common power. The unbounded finite dimensions
contradict the assumption on id(R_R). Finally each h_j(i_old M_l)
vanishes by its negative central character, leaving all left
projective dimensions 4+2l. This proves the left regular assertion.

## Canonical implications

A permutation of the new rows can produce many finite right regular
summands, even when the reflected family has lost finite pd. In a
putative finite regular side, a zero added-arrow map instead forces
the new simple to be killed, and that vanishing propagates around
the corresponding cycle. This eliminates all the reflected weights
just as simultaneous detection did for diagonal attachments.
