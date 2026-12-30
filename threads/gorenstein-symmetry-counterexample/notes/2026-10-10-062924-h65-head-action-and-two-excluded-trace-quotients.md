# The H65 head action and two excluded ordinary trace quotients

Date: 2026-10-10T06:29:24+09:00
Agent: /root; constructing proof by /root/adjoint_construction.
Field: Q.
Constructing agent for the head/action derivation: /root/adjoint_construction.
Exact determinant calculation: /root, received during this construction.
Status: proved/agent, with the explicitly identified incoming arithmetic;
not independently audited or owner-checked. No large module was assembled.

## 1. Fixed coefficient and the ordinary quotient

Write A0=A25 and C0=k(1→2→3)^⊗4. The existing ordinary coefficient is

    Gamma=A0⊗C0,
    L0=H65=M⊕(A0⊗P65),
    A=End_Gamma(L0)^op.

Here dim L0=39301, dim A=40950, and L0 has198 indecomposable
summands. Its ordinary selforthogonality and finite-global-dimension
endomorphism algebra are the constructing inputs of the compatible
65-word note, not rechecked here. The three staircase summands of
M encode T_E,T_F,Z=G[2]. The other195 summands are P_l⊗w, with
l=1,2,3 and w in P65.

The first new inclusion is M0=rad_Gamma(L0)⊆L0, with quotient
Q0=top_Gamma(L0). This is a (Gamma,A)-bimodule inclusion because
every Gamma-endomorphism of L0 preserves its radical. The right
A-action is opposite composition as in the non-product coefficient
note. In particular the ordinary head is not assumed semisimple
as a right A-module.

## 2. A434-dimensional exact head model

Put s=S3, i=P2, p=P1, j=I2, u=S2 for the one-factor algebra H.
Their simple heads are respectively3,2,1,1,2. Hence

    top_Gamma(P_l⊗w)=S_l⊗S_(h(w)),
    h(s)=3, h(i)=2, h(p)=h(j)=1, h(u)=2.             (1)

Every one of these195 head summands is one-dimensional.

For the staircase put r_i=(3^i,1^(4-i)), i=0,...,4. Its support
at layer i is (3^i,tail), tail in{1,2}^(4-i), and its component
there is T^(-4+i). The internal1→2 arrows act by identities;
the cross2→3 arrows act by the actual minimal differential of T.
All entries of that differential are radical A0-projective maps.
It follows that

    top_Gamma(M_j)
       =⊕_(i,l) (S_l⊗S_(r_i))^(R_i[l,j]),             (2)

where columns are M_E,M_F,M_Z and

    R0=[[0,0,0],[0,0,0],[35,7,1]],
    R1=[[0,0,0],[70,14,2],[15,3,0]],
    R2=[[35,7,1],[15,3,0],[12,0,0]],
    R3=[[5,1,0],[10,0,0],[0,0,0]],
    R4=[[3,0,0],[0,0,0],[0,0,0]].

Indeed an internal arrow removes every head component with a2
in its tail. At r_i, the only additional incoming arrow is the
preceding differential; its radical A0-image is already zero on
the projective head. Thus no extra head quotient is omitted.
The three staircase head dimensions are200,35,4. Consequently

    dim Q0=239+195=434.                              (3)

Equations(1)--(2) specify the full243×198 head dimension matrix T
in any documented ordering of the Gamma vertices and L0 summands.
They require no39301-dimensional matrix allocation.

## 3. The actual right endomorphism action

For a Gamma-linear map between L0 summands, the right A-action on
Q0 is its induced map on the indicated A0-projective tops. More
explicitly:

* Between kernel words, a map can affect the head only when its
  source and target have the same h(w) and the same A0-simple
  label l. The scalar interval-word map is then tensored with
  the corresponding scalar identity coefficient on P_l.
* On the staircase, use the degreewise maps of the actual chain
  map, reduced modulo rad(A0) on each projective type. A null-
  homotopic chain map hd+dh acts zero on these heads, because
  each term contains a radical differential.
* A map P_l⊗w→M can act nontrivially on heads only for the15
  words w=s^i p v, v in{p,j}^(3-i), 0≤i≤3. It then induces
  the degree-i evaluation into the P_l multiplicity space in
  R_i. In particular the four disk words give every coordinate
  inclusion into the first four staircase head layers.
* Every map M→P_l⊗w acts zero on the Gamma-head. For matching
  head support, the outgoing evaluation must extend backwards
  across at least one minimal differential. Its induced map on
  the A0-head is therefore zero. For nonmatching support it is
  zero already by the vertex decomposition.

These assertions use the known incoming/outgoing first-P-word
evaluation formulas. For example an incoming head-preserving
word must have only s before its first p and only p or j after
it. For an outgoing word, its evaluation index is at or after
the first p, while its possible matching head is just before it;
the required differential proves the last assertion.

This describes the ordinary action, not just its dimension vector.
Equivalently it is the image of End_Gamma(L0) acting on the spaces
in(1)--(2), with every map taken modulo the ambient radical.
Its kernel consists of maps L0→rad_Gamma(L0) and is nilpotent.
No generation assertion is inferred from that fact.

## 4. A specific simple direct summand of the dual seed

The terminal Gamma-head type is (old vertex1;3,3,3,3). It occurs
only in M_E, with multiplicity3. Its right A-action is exactly
three copies of the simple at the M_E vertex; write this simple
on the left as X. Thus DkQ0 contains X³ as a direct summand.

To see the scalar action, a radical endomorphism of M_E induces
zero on H0(T_E)=E, since End(E)=k and the chain endomorphism ring
is local. Its terminal P1³ component therefore has image inside
rad(P1³). A matrix over End(P1)=k with that property is zero.
All maps to or from the other summands have zero terminal head
component. This proves the simple action rather than merely a
three-dimensional vector-space count.

Under f=L0⊗_A−, this A-simple has the actual image

    f(X)=E⊗s^4.                                     (4)

The P65 derived Homs into this object vanish at the p factor.
The quotient comparison gives RHom(T_E,E)=k and zero from T_F
and G[2], with no higher degrees. The object belongs to the
known admissible preimage category, so full faithfulness gives(4).

## 5. Exact Euler convention and incoming arithmetic

Let C be the Gamma-projective dimension Cartan, G the243×198
dimension matrix of L0, and E_A the A-projective dimension Cartan.
Selforthogonality and the fixed convention give

    E_A=G^t C^(-t)G,
    U_*=G^t C^-1,
    K_*=G^t C^-1(G−T)E_A^-1,
    [DkQ0]=T^t.                                     (5)

The consistency check is U_*G=E_A^t, the dimension matrix of
DkA, as required by UL0=DkA. The external shift[2] in K does
not change(5).

/root reconstructed(1)--(2) and performed exact integer arithmetic
in the standalone program

    experiments/gorenstein-symmetry-counterexample/h65_head_attachment_euler.py

with saved output

    data/gorenstein-symmetry-counterexample/h65-head-attachment-euler.json.

The reported exact determinant is det(K_*)=-5. This incoming
calculation has not been independently audited here. Since the
nonzero complete seed T^t cannot be killed by an invertible
rational matrix, its actual K-orbit is nonzero at every power.
Thus this radical inclusion has infinite right regular injective
dimension. No claim that DkQ0 generates Perf(A) is needed.

## 6. The selected terminal trace is excluded too

Let e be the Gamma idempotent at (old1;3^4), and take

    M0=Gamma(1−e)Gamma L0.

Its ordinary quotient is S_e⊗(right A-simple X)^3, with exactly
the action in Section4. Hence the dual quotient seed is X³.
The incoming exact calculation in the same program/output gives
det(K_*)=-5 for this selected trace as well, so it also has an
infinite right regular dimension.

The actual first orbit can still be identified. Since X is
exceptional by(4), q(X)=S_e³ has no higher Tor. Applying the
augmentation E→S1³ and nu_H(s)=p gives

    K(X)=f^R(nu_A0(rad E)⊗p^4)[2],                   (6)

which is nonzero and lies in the ordinary kernel-word block.
The determinant excludes all later mortality, so no further
orbit calculation is required. Formula(6) is a retained map-level
description, not an open candidate.

The next viable change must use a different quotient and its
actual action. Neither sincerity of the434-dimensional head nor
faithfulness modulo its nilpotent annihilator was used as a
substitute for generation or mortality.

## Canonical implications

Both specified ordinary inclusions fail the complete finite-right test of
claim63. The conclusion uses the actual head/right-action description above
and the [separately checked exact arithmetic](../../../results/gorenstein-symmetry-counterexample/h65-head-attachment-euler.md).
General non-product submodule inclusions remain open. This is neither a
finite/infinite asymmetry nor a generation result for the head module.
