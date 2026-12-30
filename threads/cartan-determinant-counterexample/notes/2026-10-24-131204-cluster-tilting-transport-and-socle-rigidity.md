# Transporting cluster tilting while changing the projective contribution

Date: 2026-10-24T13:12:04+09:00
Agent: /root/graded_realization (constructing agent); /root (recording)
Status: proved/agent for the transport and socle-rigidity statements;
conditional construction chain for the counterexample goal. No independent
audit or owner check. No computations.

## 1. A construction with an independently preserved global-dimension bound

Let R and R' be finite-dimensional self-injective algebras over k, and let

    F: stable mod(R) -> stable mod(R')

be a k-linear triangle equivalence. Suppose R direct_sum T is a d-cluster-
tilting module, d>=2, and choose an actual R'-module T' representing F(T),
with no projective direct summands. Then

    M'=R' direct_sum T'

is d-cluster tilting, and

    gldim End_(R')(M') <= d+1.                             (1)

Indeed Ext^i over a self-injective algebra is the stable Hom into the ith
suspension. F therefore carries both defining orthogonality conditions for
T to those for T'. If an R'-module is stably in add(T'), its nonprojective
summands are actually in add(T'), by Krull--Schmidt cancellation; adjoining
R' accounts for all projectives. Additive closure of a finite module is
functorially finite, since bases of the finite Hom spaces provide both
approximations. This proves the cluster-tilting statement.

For (1), successively take d-1 right add(M')-approximations of an arbitrary
module. Since M' contains R', they are epimorphisms. Dimension shifting
places the last kernel in add(M'), and Hom(M',-) remains exact throughout.
Thus Hom(M',N) has projective dimension at most d-1 over End(M'). A
projective presentation of any End(M')-module is induced by a map between
add(M')-objects; its second kernel is Hom(M',K), where K is the ordinary
kernel of that map in mod(R'). This proves (1).

The last use of an ordinary kernel is essential. One cannot replace mod(R')
by an arbitrary Frobenius exact category and retain (1). For example the
split exact category proj(S) has zero stable category and its additive
generator is cluster tilting in the vacuous exact-category sense, but its
endomorphism algebra is S, which can have infinite global dimension.

Thus the specific construction chain is

    (R, d-cluster-tilting R+T)
      -- actual triangle equivalence F --> (R', R'+T')
      --> End_(R')(R'+T').

Its global-dimension step is complete. A useful realization of F must change
the actual projective contribution, rather than just relabel a Hom lattice.

## 2. The first load-bearing maps and the sign-bearing data

For split basic R use right indecomposable projectives P_i=e_iR. Let T_j
be the nonprojective indecomposable summands. Put

    D_ij=dim_k(T_j e_i),
    S_ab=dim_k stable Hom_R(T_a,T_b),
    L_ab=rank of the composition map
      direct_sum_i Hom(T_a,P_i) tensor_k Hom(P_i,T_b)
        -> Hom(T_a,T_b).                                  (2)

The actual Hom-Cartan matrix of R+T has blocks

    H_R+T = [ C_R^T       D ]
            [ E          S+L ],                           (3)

where E_ai=dim Hom(T_a,P_i). If soc(P_i)=S_(nu(i)), self-injectivity gives

    E_ai=dim_k(T_a e_(nu(i))).                             (4)

Here C_R uses simple rows and left-projective columns, so that the top-left
right-projective Hom block is its transpose. An endomorphism-Cartan matrix
is the transpose of (3); the determinant is unchanged.

Under F, the matrix S is identified exactly. The three quantities C_R, D,
and the ranks L of the actual maps (2) are not determined by S alone. These
are the places where a different Frobenius model could alter the Cartan
sign while (1) continues to certify finite global dimension.

For an actual bimodule realization F=N tensor_R - on stable categories,
the first data to retain are: the bimodule maps certifying the stable inverse,
the decomposition of N tensor_R T into its projective and nonprojective
summands, and the composition maps (2) for the latter. No proposed matrix
is a substitute for those maps. This note supplies no such sign-changing
bimodule pair.

## 3. Socle deformation cannot provide that change

Here is a complete restriction on a natural attempted operation. Suppose R
and R' are split basic self-injective algebras with identified labelled socle
quotients

    Q=R/soc R = R'/soc R',

and with the same Nakayama permutation nu. For example the latter condition
holds when both algebras are symmetric. Let T be any finite direct sum of
nonprojective indecomposable R-modules, viewed through Q. Inflate the same
Q-module to R'. Then

    H_(R+T) = H_(R'+T)                                   (5)

after matching the labels. In particular their endomorphism Cartan
determinants are equal. If cluster tilting is separately supplied on both
sides, both endomorphism algebras have finite global dimension and the sign
still cannot change.

To prove (5), first note that every nonprojective indecomposable module over a
self-injective algebra is annihilated by its socle. Otherwise a map e_iR->T
would be nonzero on the simple essential socle of e_iR. Its kernel would
therefore be zero. The resulting embedding splits because e_iR is injective,
contradicting the absence of a projective summand in T.

Consequently Hom_R(T_a,T_b)=Hom_Q(T_a,T_b)=Hom_(R')(T_a,T_b).
The dimension vectors D are identical. The projective-to-T blocks are D,
and the T-to-projective blocks agree by (4) and the matching Nakayama
permutation. Finally C_R and C_R' agree: each projective has the common
quotient e_iQ and the same simple socle S_(nu(i)). This proves all four
blocks of (5).

No claim is made that socle-equivalent self-injective algebras are always
triangle equivalent. They need not be. The Cartan equality (5) does not
require such an equivalence, and must not be used to infer cluster tilting
on the second side without an independent construction.

## 4. Current exact hinge

The [spherical example](2026-10-24-130709-spherical-cluster-tilting-real-descent.md) supplies a genuine starting
3-cluster-tilting pair. An actual exact stable equivalence to a different
self-injective Frobenius model would transport it and preserve global
dimension at most 4 for the endomorphism algebra. To engineer a negative
sign through this chain, that operation must change (3) beyond the socle-
rigid case, and its module maps must provide the altered ranks (2).

No such operation has been constructed here. In particular the conditional
transport theorem is not a negative-Cartan source, and the stable category's
Hom matrix alone leaves the decisive projective data unspecified. The
ordinary-realization theorem for dg categories is not needed for this chain.

## Canonical implications

The current cluster-tilting route has a finite-global-dimension transport theorem, but lacks an actual stable equivalence that changes the sign-bearing projective data. Identified socle quotients with matching Nakayama permutation cannot supply that change. No negative source or CDC counterexample is asserted.
