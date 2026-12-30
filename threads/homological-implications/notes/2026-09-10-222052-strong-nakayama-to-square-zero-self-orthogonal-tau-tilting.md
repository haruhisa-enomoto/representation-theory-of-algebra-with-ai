# Strong Nakayama witnesses give square-zero self-orthogonal tau-tilting witnesses

Date: 2026-09-10T22:20:52+09:00
Agent: /root
Status: proved/agent; independent full proof audits recorded in the linked audit note.
Scope: arbitrary field k; finite RIGHT modules

## 1. Construction and assertion

Let R be any nonzero finite-dimensional k-algebra and N any finite right
R-module. Let H=k(1->2), with right indecomposable projectives P_1=(k->k)
and P_2=S_2=(0->k), and S_1=(k->0). Put U=P_1 direct_sum S_1. Let W_2
be the LEFT simple H-module supported at vertex 2. Define

    B=H tensor_k R,           T=U tensor_k R,
    L=W_2 tensor_k R,         V=S_1 tensor_k N,
    J=L tensor_k V,           A=B semidirect J.

Here L is a left B-module, V a right B-module, and J is their external
B-bimodule tensor product: b(l tensor v)b'=(bl) tensor(vb'). Multiplication
in A=B direct_sum J is (b,j)(b',j')=(bb', bj'+jb'). Thus J²=0, B is a
unital subalgebra, and pi:A->B is an algebra retraction. Inflate T along pi.

The claims are:

(a) T is tau-tilting over A for EVERY N.
(b) T is self-orthogonal over A iff Ext_R^i(N,R)=0 for every i>=0.
(c) Ann_A(T)=J, so if N!=0 then T is not 1-tilting over A.

Consequently, for each fixed field k, universal validity of the
self-orthogonal tau-tilting conjecture implies universal Strong Nakayama
for finite-dimensional k-algebras. The latter conjecture is already
equivalent to the conclusion of the former for every displayed pair (A,T). This is a
counterexample transport and equivalent-strength restricted formulation,
not a construction of a Strong Nakayama witness or a conjecture resolution.

If d=dim_k R and n=dim_k N, then dim B=3d, dim J=dn,
dim A=3d+dn, and dim T=3d. No field extension is used.

## 2. The fixed ordinary tilting module

The exact H-projective sequence

    0 -> P_2 -> P_1 -> S_1 -> 0

gives pd U<=1. Direct Hom computations give Ext_H¹(U,U)=0: the only
nonprojective source is S_1, and the restriction Hom(P_1,P_1)->Hom(P_2,P_1)
is an isomorphism, while Hom(P_2,S_1)=0. There are two indecomposable
summands. More explicitly, adding the identity of P_1 gives

    0 -> H=P_1 direct_sum P_2 -> P_1 direct_sum P_1 -> S_1 -> 0.

Tensoring over k with R proves that T is a classical 1-tilting B-module,
with pd_B T<=1, Ext_B^{>0}(T,T)=0, and an exact sequence

    0 -> B -> T_0 -> T_1 -> 0,     T_i in add(T).          (1)

T is faithful over B since P_1 is faithful over H: in the ordinary arrow
representation, each diagonal idempotent and the arrow acts nontrivially.
Equivalently T contains P_1 tensor R and its action detects each entry
of the upper triangular algebra B. Tensoring a faithful finite-dimensional
representation with the right regular representation of R is faithful.

The simple types of H tensor R come in two copies of those of R. After
removing repetitions, P_1 tensor R and S_1 tensor R give exactly these
two sets of indecomposable summands, by their triangular representation
forms (P->P) and (P->0) for indecomposable right R-projectives P. Thus
T has the correct rank for tau-tilting even if R is not basic or split.

Ordinary tensor gives U tensor_H W_2=0: e_1H tensor W_2=e_1W_2=0,
and S_1 tensor W_2=0 by the idempotent supports. Consequently

    T tensor_B L=0,       T tensor_B J=0,
    T tensor_B A=T                                      (2)

as RIGHT A-modules in the last isomorphism, with J acting by zero.

Take the B-projective presentation of T from above and tensor it with A
over the inclusion B->A. This gives an ordinary A-projective presentation
of T by right exactness and (2); left exactness is not needed. Adjunction
identifies its Hom(-,T) map with the corresponding surjection over B.
The projective-presentation criterion therefore gives tau-rigidity over A.
Since J²=0, A and B have the same simple types, and inflation preserves
endomorphism rings and direct-sum decompositions. This proves (a).
Faithfulness over B and (2) give Ann_A T=J. If J!=0, T cannot be
1-tilting, since every 1-tilting module is faithful. This proves (c).

## 3. Coinduction preserves every target Ext under the exact hypothesis

First prove a general statement for the displayed split extension.
Suppose RHom_B(J,T)=0, including degree zero. Let T->I^bullet be a
bounded-below injective resolution in right B-modules. Each
Hom_B(A,I^q) is an injective right A-module, since coinduction is right
adjoint to exact restriction along B->A. Its right action is

    (f a)(x)=f(ax),    f:A_B->I^q, a,x in A.

There is an A-linear map from inflated T to Hom_B(A,I^bullet): an element
t maps to the function a |-> image(t pi(a)) in I^0. Associativity and
pi(ab)=pi(a)pi(b) verify A-linearity. On restriction to B, the coinduced
complex decomposes as

    Hom_B(B,I^bullet) direct_sum Hom_B(J,I^bullet).

The first summand resolves T and the second is acyclic by the hypothesis.
Thus this canonical map is a quasi-isomorphism, and coinduction supplies
an actual A-injective resolution of T. For every finite right A-module X,
adjunction of complexes gives

    Ext_A^i(X,T)=Ext_B^i(Res_B X,T),       i>=0.           (3)

In particular the inflated T is self-orthogonal because the original
B-module T is self-orthogonal. No homological-epimorphism condition,
flatness of J, tensor-acyclicity, or bounded totalization claim is used.

In the construction, J as a right B-module is a direct sum of dim_k L=d
copies of V=S_1 tensor N. The ordinary tensor-product projective resolutions
and Kunneth over k give

    RHom_B(V,T)
      = RHom_H(S_1,U) tensor_k RHom_R(N,R)
      = RHom_R(N,R),                                    (4)

as complexes of k-vector spaces. Indeed RHom_H(S_1,P_1)=0 and
RHom_H(S_1,S_1)=k in degree zero, by the computations in Section 2.
The H-projective resolution has length one, so this tensor totalization
has only finitely many terms on each diagonal. Therefore the forward
direction of (b) follows from (3)–(4).

## 4. The converse uses the square-zero annihilator itself

Suppose the inflated T is self-orthogonal over A. Applying Hom_A(-,T)
to (1), which stays an exact sequence of inflated A-modules, gives
Ext_A^{>0}(B,T)=0. The degree-zero identification Hom_A(B,T)=T retains
the ordinary right B-action by precomposition. Derived coinduction along
the quotient A->B therefore gives, for every finite RIGHT B-module X,

    Ext_B^i(X,T)=Ext_A^i(X,T),      i>=0.                 (5)

This is the established all-source, fixed-target comparison of the
self-orthogonal tau-tilting argument. Its proof uses a bounded-below
A-injective resolution of T and Hom_A(B,-), whose cohomology is just T.

The sequence 0->J->A->B->0 now gives RHom_A(J,T)=0. In degree zero,
Hom_A(B,T)->Hom_A(A,T) is an isomorphism because TJ=0; the rest follows
from the long exact sequence and Ext_A^{>0}(B,T)=0. Since J²=0, J is
an ordinary B-module and (5) applies to it. Hence RHom_B(J,T)=0, and
(4), together with d>0, forces Ext_R^i(N,R)=0 for every i>=0. This proves
the reverse direction of (b).

The two coinductions in Sections 3 and 4 concern DIFFERENT algebra maps:
B->A in the forward construction, and A->B in the converse. Their
projective/injective adjunctions and actual target actions are retained.

## 5. Scope and dependency checks

The square-zero SNC obstruction is already proved in
self-orthogonal-tau-tilting claim 5 (left convention there). The forward
construction supplies the reverse universal transport; it does not upgrade
that existing fixed-algebra implication to a same-algebra equivalence.
The algebra changes from R to A and doubles the number of simple types.

No actual nonzero N satisfying all the Ext vanishings is supplied. No
counterexample or resolution is counted. The tau-rigidity criterion and
faithful tau-tilting equivalence are the source-matched inputs of HI54/69;
the construction, maps and coinduced resolution are proved explicitly above.
Publication novelty is not certified. No numerical computation is used.

## Canonical implications

For each fixed field k, S-tau_all,k implies SNC_all,k. Combining the
construction with [self-orthogonal-tau-tilting claim 5](../../self-orthogonal-tau-tilting/CLAIMS.md#5-square-zero-counterexamples-violate-strong-nakayama-for-the-quotient) also gives
SNC_all,k equivalent to the S-tau assertion restricted to modules whose
annihilator is square-zero. The latter direction uses the quotient algebra,
not a same-algebra implication. The cited proof was rechecked, including
its quotient coinduction and ordinary module actions. No unrestricted
reverse implication is asserted.

The [grade refinement](2026-09-10-222052-the-first-self-extension-detects-the-regular-grade.md) gives the exact first positive self-Ext degree for every finite N.
[Two independent audits](2026-09-10-222052-square-zero-grade-and-diagonal-proof-audits.md) passed Sections 1–5; the only final wording adjustment specifies the displayed pairs.

The formal source statement is Xiao-Wu Chen, Zhi-Wei Li, Xiaojin Zhang
and Zhibing Zhao, *Comparing tau-tilting modules and 1-tilting modules*,
arXiv:2501.02466v1, `source/arxiv-source.tex`, lines 390–425. The
primary tau-tilting inputs are catalogued in HI54 and HI69. This source
identification does not assert publication novelty of the present construction.
