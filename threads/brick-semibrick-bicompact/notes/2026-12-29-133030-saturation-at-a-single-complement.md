# One-step saturation by an open complement

Date: 2026-12-29T13:30:30+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Let Γ act on E=D⊕W preserving D, with matrices [a_z,c_z;0,b_z]. Assume c:Γ→Hom(W,D) onto. In particular one may take any open complement from [marked duality](2026-12-29-121842-removing-semistable-quotients-of-a-generic-brick-and-open-orbits-at-a-mark.md) after any projective amplification. For any invariant K⊂E⊗V define

    C(U)=U+support_W {x∈K : pr_D x ∈ D⊗U},

where support_W means the coefficient span of all contractions of the W-projections. Then C is an increasing, monotone, idempotent operation on subspaces U⊂V. This applies in infinite dimensions as well.

To see idempotence first take U=0. Put H=C(0), so H consists of the coefficient support of K∩(W⊗V). For each relation y=Σ w_i⊗v_i there with independent w_i, the vectors z y belong to K∩(E⊗H), and their D-projections range through D⊗span(v_i) by surjectivity. Thus

    pr_D(K∩(E⊗H))=D⊗H.

For an element of K projecting into D⊗H we can subtract a lift in K∩(E⊗H) to leave a W-only relation. This proves C(H)=H. The argument at arbitrary U is the same in V/U with the projected configuration. All other assertions follow directly from the definition.

For finite V, H is the least maximizer over all subspaces V' of

    dim(K∩(E⊗V')) − (dim D) dim V'.

The maximum is dim(K∩(W⊗V)), since this always bounds the expression from above and the surjection at H attains it. Every maximizer must contain the entire support H. The same statement over U holds for the least maximizer subject to V'⊃U, namely C(U): pass to the quotient, where the expression differs by an additive constant. In particular this operator actually depends only on K and the numerical weight, independently of the choice of open complement.

## Bounded positive subconfigurations

Use positive integral multiplicities m and an open complement W(m) at that amplification. Suppose K⊂E⊗V is admissible. Each nonzero relation y∈K(m)∩(W(m)⊗V) supports an admissible subconfiguration of coefficient rank at most dim W(m). Indeed its coefficient span V' supports y in K(m)∩(E(m)⊗V'), and projection of y modulo D(m) still spans V' since the complement projects injectively. Thus K∩(E⊗V') has full projected support, and the no-pure condition descends from K. The rank bound follows from ordinary tensor rank. The least maximizing H is the sum of these bounded subconfigurations on coefficients, with positive numerical value if H≠0. Dually the quotient associated to the largest maximizer is detected by bounded admissible quotients.

Consequently an admissible K that contains no proper nonzero admissible subconfiguration must have dim K_i ≤ (dim D_i) dim V at every primitive label i whenever dim V > dim(E/D). Indeed a strict reverse inequality supplies a nonzero relation at the one-label amplification and a proper admissible subconfiguration as above. No rank or Loewy bound on Γ is used.

## Comparing the individual labels

Use a primitive decomposition and choose a local open complement W_i at each label. If the projection e_i Γ e_j→Hom(W_j,D_i) is onto, then for any coefficient subspace U

    C_i(C_j(U)) = C_i(U)+C_j(U).

Here C_i denotes the operation above using only label i. In the quotient by U, the same argument as in the first part applied to the W_j-only relations gives a lift of every element of D_i⊗(C_j(U)/U) supported in C_j(U)/U. Subtract those lifts. The same proof works for the sum of any collection of C_j(U)'s with these surjections. This controls propagation of successive relations when there are no defects in the indicated directions.
