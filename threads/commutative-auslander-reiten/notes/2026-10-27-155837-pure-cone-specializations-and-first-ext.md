# Ordinary specialization of the pure-cone polynomial family

Date: 2026-10-27 15:58:37 JST
Agent: /root/canonical_engineering; recorded by /root.
The [polynomial integration and all-degree filtered exactness](2026-10-27-154123-signed-cone-cancellation-and-polynomial-deformation.md) are
constructing results of `/root/dg_realization` and `/root`. This agent
translated their signed formulas to ordinary matrices, constructed the
s=1 specialization natively, and computed its retained-summand rejection.
No independent audit or owner check was undertaken.

Let R=R_A tensor_D B8, identifying eps in the certified A-direction ring
with v_B. Both source parameters equal2 over Q. Thus dim R=96. The
initial module is U_A tensor_D (B plus L), of dimension192.

The tensor resolution has

    F_n=direct_sum_(j=0)^n P_A^(n-j) tensor Q_B^j,
    rank F_n=6+4n.

The blocks are ordered by increasing j, with the A basis outer and
the B basis inner. Q_B^0 has the free generator first, followed by the
two L generators; Q_B^j has rank2 for j>=1.

Put i=n-j. The matrix d_n(s) has two kinds of blocks. To target j,
when i>=1, it is

    D_A(2^(i-1)) tensor I + s*tau_(i-1) tensor S_j.

To target j-1, when j>=1, it is

    (-1)^i*(I tensor d_Bj+s*H_i tensor eta_(j-1)
             +(s^2/2)*H_i^2 tensor eta_(j-1)).

Here

    H_i=[[-w_A,2^i*t_A],[0,0]],
    tau_i=[[0,2^i*w_A],[0,0]],
    d_Bj=[[v_B,y_B],[2^j*x_B,z_B]],
    eta_(j-1)=[[0,0],[2^(j-1)*x_B,0]],
    S_j=diag(v_B+z_B,0).

At j=1 the coefficient maps have a zero free row added to their targets;
S_0=diag(0,v_B+z_B,0). These signs are exactly the supplied tensor
endomorphism convention. The theoretical family is d+sZ+s^2W, with
Z=H tensor eta+tau tensor S and W=H^2 tensor eta/2.

## Native realization and rejection

The native program constructs R from its nine commuting generators and
quadratic relations, constructs the three polynomial matrices d1,d2,d3,
and checks every coefficient of d1*d2 and d2*d3, in parameter degrees
zero through four, is zero. Thus the finite matrix identities hold
polynomially, not merely at the chosen scalar.

At s=1, the free coefficient summand occupies generator indices0,3
in each free term. Both off-diagonal parts to its complement are zero.
Its presentation is exactly D_A(1). The native specialization is
therefore constructed as the direct sum of the cokernels of these two
ordinary presentation blocks. The output is

    unchanged summand: dimension96, layers(2,16,40,32,6);
    changed summand: dimension96, layers(4,28,52,12);
    whole module: dimension192, layers(6,44,92,44,6).

For the unchanged summand, native Hom differentials from its explicit
rank-two resolution have Q-ranks60 and64. Since each Hom term has
dimension192, this gives

    dim Ext_R^1(U_A tensor_D B,U_A tensor_D B)=192-60-64=68.

It follows that the constructed whole module has first self-Ext
dimension at least68. No full192-module Ext calculation was run.

This is also a uniform rejection for every scalar s when a free
coefficient summand is present: eta and S vanish on that summand, so it
remains unchanged throughout the polynomial family. With p free
coefficient summands, the retained contribution gives the stronger
lower bound68p^2. The separate computation below settles the changed
summand too; the original192-dimensional program and certificate remain
unchanged.

The exact dual-filtered construction provides positive regular-target
Ext vanishing; that all-degree statement retains the constructing
provenance of the integration proof. The finite computation here does
not pretend to certify an infinite resolution by checking only d1,d2,d3.

## Finite evidence

`js_pure_cone_family.py` uses native qpa-rust0.2.1 over Q, parameters2 and s=1. It
imports no experiment and reads no source paper. The certificate saves
the three polynomial differential matrices, the preserved block indices,
the native cokernel dimensions and layers, and the two Hom ranks.

One complete construction and all embedded checks succeeded in47.342
seconds with exit status zero and empty stderr. A corrupted differential
coefficient is rejected by the verifier before module reconstruction.
The full replay command is available; it was not run as a duplicate
47-second construction after the successful checked generation.

The [native manifest](../../../results/commutative-auslander-reiten/js-pure-cone-family.md) gives exact commands, certificate hashes, verification scope and negative controls.

## The changed96 module has first self-Ext267

`js_pure_cone_changed.py` removes the two unchanged free generators in each
resolution degree and constructs only the changed cokernel. Its explicit
resolution starts with free ranks4,8,12. Native Hom maps therefore have
dimensions

    384 -> 768 -> 1152.

Their ranks are166 and335. Consequently the changed specialization N1
satisfies

    dim_Q Ext_R^1(N1,N1)=768-166-335=267.                  (1)

The program also computes the actions of v_B*x_B, v_B*y_B and v_B*z_B;
all three ranks are zero. Thus m_B^2*N1=0. These are native finite
results, not deductions from its ordinary radical layers alone.

There is an elementary uniform explanation for that annihilation.
Write the four module generators as two columns E1,E2 according to the
L generator, with the A index inside each column. Their coefficient
relations are

    v_B E1+x_B K_s E2=0, y_B E1+z_B E2=0,
    K_s=[[2-s*w_A+(s^2/2)*w_A^2,0],[s*t_A,2]].

Both K_s and K_s-I are invertible over the local ring R. Multiplying
these relations by the four coefficient generators gives, with
p=v_B*x_B,q=v_B*y_B,r=v_B*z_B,

    pE2=qE1=rE1=rE2=0,
    pE1+qK_sE2=pE1+qE2=0.

Hence qE2=0 and then pE1=0. All three coefficient-socle elements
annihilate the changed module for every scalar s.

Equation (1) rejects every nonzero specialization, not only s=1.
All variables of R have degree one, and the defining relations are
homogeneous. Its degree dilation phi_lambda sends an element of degree d
to lambda^d times that element. Since the three differential components
have degrees1,2,3,

    phi_lambda(d_n(s))=lambda*d_n(lambda*s).

Thus N_s and N_(lambda*s) differ by restriction along this ring
automorphism. This is a grading twist, not a claim that they are
isomorphic as ordinary modules over the fixed identified ring. It
preserves Ext dimensions. Taking lambda=s^(-1) proves that every
nonzero specialization has first self-Ext dimension267. The same
conclusion holds after any characteristic-zero field extension.

At s=0, root derived the exact value269 from the already proved tensor
decomposition. The coefficient module L has End dimension13, first
Ext dimension9, and v_B acts on End with rank1 and on positive Ext
as zero. Therefore

    dim Ext_R^1(N0,N0)=16*9+8*13+(13-1+9)=269.             (2)

This is root's theoretical calculation, not finite extrapolation.
The actual polynomial family decreases first self-Ext by two at its
nonzero specializations but never makes the module rigid.

The perturbation is diagonal in the coefficient copies. For arbitrary
p,q it therefore retains U_B^p and gives q copies of the same changed
module. In particular for nonzero s the first-self-Ext lower bound is
68p^2+267q^2. No case of this pure-cone family supplies an ARC witness.

## Canonical implications

Every scalar specialization of the pure-cone family fails first self-Ext vanishing. The construction does lower the changed summand's first self-Ext from 269 to 267, but repeating it alone cannot produce a witness. Cross-block perturbations with higher compatibility remain the construction frontier. The finite matrix identities, native Ext ranks, all-degree exactness proof and grading-twist argument have the distinct scopes stated above.
