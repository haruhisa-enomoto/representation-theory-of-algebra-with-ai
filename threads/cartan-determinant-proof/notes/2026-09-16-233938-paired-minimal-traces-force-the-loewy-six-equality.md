# Paired minimal traces force the Loewy-six terminal equality

Date: 2026-09-16T23:39:38+09:00
Agent: /root
Status: proved/agent

## Statement

Let A satisfy the campaign's split-basic, algebraically closed,
rank-two, global-dimension-four, negative-Cartan-determinant hypotheses.
Use right simples T_a,T_d with pd T_a=4 and pd T_d=3. The shorter
right projective is P_d=e_dA and the shorter left projective is Ae_a.
Write L=LL(A), which is even and at least six.

Let H_1,...,H_s be the inclusion-minimal nonzero pd<=2 right
submodules of rad P_d, up to isomorphism. Let K_1,...,K_t be the
analogous left modules in rad(Ae_a). Define

    L_i=Hom_A(H_i,A),       N_j=Hom_(A^op)(K_j,A),
    E_ji=dim_k Hom_(A^op)(K_j,L_i)
        =dim_k Hom_A(H_i,N_j).

Here Hom_(A^op) denotes maps between left A-modules. Both minimal
families are finite and nonempty by Claim 63 and its opposite.

Let I_R and I_L be their respective simultaneous trace ideals.
There is a bimodule isomorphism

    I_R intersect I_L
       =direct_sum_(j,i) K_j tensor_k k^(E_ji) tensor_k H_i.  (1)

The matrix E has no zero row or column. Every positive E_ji gives

    LL(K_j)+LL(H_i)<=L.                                (2)

Each of these module Loewy lengths is a positive even integer.
Consequently, if L=6, there is a good Loewy-two module on at least
one side: a nonzero pd<=2 submodule of rad P_d or rad(Ae_a).

Put, on right modules,

    kappa=dim Ext_A^2(T_d,T_a),
    x=dim Ext_A^3(T_a,T_a),
    y=dim Ext_A^3(T_d,T_d),
    m=dim Ext_A^4(T_a,T_d).

Then

    LL(A)=6 implies kappa m=xy.                       (3)

Equivalently, the branch kappa m!=xy can occur only at Loewy
length at least eight. This does not settle the equality branch,
even at Loewy length six, and does not assert a good cyclic ideal.

## 1. The duals contain opposite-side minimal modules

By Claim 63, every H_i is generated at a, every K_j is generated
on the left at d, and each is a nonprojective brick. Their nonzero
maps into projectives are injective. All such maps have radical
image: a surjection onto an indecomposable projective would split
and make the indecomposable source projective.

Dualizing projective covers therefore gives embeddings

    L_i <= rad(Ae_a)^(u_i),
    N_j <= (rad P_d)^(v_j),                            (4)

where u_i and v_j are the top multiplicities of H_i and K_j.
Both duals have projective dimension at most two, since a dual
of a projective presentation is a second syzygy and gl.dim A=4.
They are nonzero because H_i and K_j already embed in A.

Choose a nonzero pd<=2 submodule K of L_i of smallest dimension.
It is inclusion-minimal with that property. A nonzero map from K
to a projective is injective: its image has pd<=3, so its kernel
has pd<=2 and would contradict minimality if nonzero.

Some coordinate projection from (4) is nonzero on K. It embeds
K in rad(Ae_a), and its image is a member of the left minimal
family. Hence Hom_(A^op)(K_j,L_i)!=0 for some j. This proves that
E has no zero column. The same argument starting with N_j proves
the corresponding right-side assertion.

The equality of the two Hom dimensions is the usual tensor-Hom
adjunction: both spaces consist of bimodule maps
K_j tensor_k H_i -> A. Therefore E also has no zero row.

## 2. Identify the intersection of the traces

The two trace ideals have the bimodule decompositions

    I_R=direct_sum_i L_i tensor_k H_i,
    I_L=direct_sum_j K_j tensor_k N_j,

and have pd<=2 on both sides. Their sum is an ideal in A, so has
pd<=3 on both sides. The exact sequence

    0 -> F -> I_R direct_sum I_L -> I_R+I_L -> 0,
    F=I_R intersect I_L,

therefore gives pd F<=2 on both sides.

As a right module, F is a pd<=2 submodule of an object in add(H_i).
The mixed-sum lemma of Claim 63 gives F in add(H_i). Its canonical
evaluation decomposition is consequently

    F=direct_sum_i U_i tensor_k H_i,
    U_i=Hom_A(H_i,F) <= L_i.                          (5)

These are bimodule isomorphisms: the left action of A is carried
by the coefficient spaces U_i. On the left, the same argument
using F<=I_L puts F in add(K_j). Each U_i is a left direct summand
of F under (5), so U_i also belongs to add(K_j).

Every left map K_j -> L_i determines a bimodule map
K_j tensor_k H_i -> A. Its image lies in I_R, and also in I_L
because each slice K_j -> A contributes to the left trace.
Thus all such maps land in U_i. Therefore

    Hom_(A^op)(K_j,U_i)=Hom_(A^op)(K_j,L_i).

The left bricks K_j are pairwise Hom-orthogonal, so their
multiplicities in U_i are precisely E_ji. Substituting their
decomposition into (5) proves (1).

In particular F is nonzero, square-zero, and contained in rad A.
The top of F as a bimodule is supported at the single corner
(left d, right a). This follows from the top supports of K_j,H_i.

## 3. Pairwise Loewy bounds

Fix E_ji>0 and one copy of K_j tensor_k H_i in (1).
Put l=LL(K_j) and r=LL(H_i). Its subspace

    J^(l-1)K_j tensor_k H_i J^(r-1)

is nonzero. Under (1) it embeds into

    J^(l-1) F J^(r-1) <= J^(l+r-1),

where the last inclusion uses F<=J. Since J^L=0, one must
have l+r-1<L, proving (2).

The same argument on each full trace summand also gives

    LL(L_i)+LL(H_i)<=L,
    LL(K_j)+LL(N_j)<=L.                              (6)

Thus at L=6 a length-four minimal module has a dual of Loewy
length at most two. This does not assert that the dual is itself
minimal or a brick.

For parity, the top of H_i is supported only at a. The ordinary
quiver has no loops and only two vertices, so consecutive radical
layers of a module generated at a alternate between a and d.
The last layer of H_i is contained in soc P_d and is supported
at d. Indeed T_a cannot be a submodule of a projective: such a
submodule has pd<=3, whereas pd T_a=4. Thus LL(H_i) is even.

On the left, K_j is generated at d and its last layer is supported
at a, by the same argument using the left simple of pd4 at d.
Thus LL(K_j) is also even. These lengths are at least two.

Notice that the parity argument uses associated radical layers,
not a grading on A. No homogeneous-presentation hypothesis is used.

## 4. Loewy length six forces a good Loewy-two module

Suppose L=6. Both shorter projectives have Loewy length five,
so their radicals have Loewy length four. Thus each H_i and K_j
has Loewy length two or four. Since E has a positive entry,
(2) excludes the possibility that both modules at that entry
have length four. At least one has length two.

If it is H_i, the ordinary-module argument in Claim 59 applies
directly and proves kappa m=xy. If it is K_j, apply that argument
to A^op. The labels a,d interchange, and Ext transpose sends

    (kappa,x,y,m) to (kappa,y,x,m).

The resulting equation is again kappa m=xy. This proves (3).

More precisely, at L=6 no incidence E_ji joins two length-four
modules. Every length-four module on either side has a length-two
partner. If one entire minimal family has length four, the other
family consists entirely of length-two modules.

If kappa m!=xy, Claim 59 excludes good Loewy-two modules on both
sides. All H_i and K_j then have length at least four; any positive
entry of E in (2) forces L>=8.

## Boundary and next use

The paired trace is an intersection, not generally either full
trace. Its left factor K_j need not equal H_i^*=L_i. Therefore
one cannot transfer the vanishing of higher Tor against L_i to
Tor against K_j. In particular (1) does not assert that A/F has
finite global dimension or preserves the Cartan determinant.

The length-two module supplied at L=6 may have several top
generators. The existence conclusion does not establish the
simple-top cut required by the older Toda-lifting route.

The equality in (3) is a necessary condition, not a contradiction.
The next Loewy-six question is whether the paired trace and the
actual terminal maps exclude this equality branch or provide a
quotient staying within the campaign scope. For L>=8, the branch
without any good Loewy-two module remains possible by this argument.

## Canonical implications

- Record the paired minimal-trace intersection and Loewy bound.
- The terminal equality kappa m=xy is now forced at Loewy length
  six; its failure requires Loewy length at least eight.
- Preserve the distinction between a several-generator Loewy-two
  module and a cyclic cut, and between a paired subideal and a
  full trace with the quotient criterion of Claim 62.
- The exact rank-two global-dimension-four conjecture remains open.

## Dependencies

- [Minimal-module construction](2026-09-16-222152-minimal-submodules-produce-elementary-traces.md)
  and [finite-family mixed-sum lemma](2026-09-16-223221-finite-minimal-family-and-tensor-matrix.md).
- [Good Loewy-two modules force the terminal equality](2026-09-16-211839-good-loewy-two-ideals-force-terminal-betti-equality.md).
- [Rank-two terminal support](../../cartan-determinant-counterexample/notes/2026-07-26-230201-rank-two-terminal-loewy-support.md)
  and [even Loewy-length lower bound](../../cartan-determinant-counterexample/notes/2026-07-29-000109-rank-two-top-layer-quotients.md).
