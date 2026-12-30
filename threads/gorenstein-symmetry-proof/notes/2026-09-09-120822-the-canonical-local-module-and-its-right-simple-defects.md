# The square-zero Schur ideal and its right-simple defects

Date: 2026-09-09T12:08:22+09:00
Agent: /root, with /root/gsc_n2; independently audited by /root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent; independently checked by /root
Scope: the nonprojective square-zero branch of canonical claim 99 over C. No nonzero canonical occurrence or vanishing of the displayed defects is asserted.

## 1. The local module supplied by the canonical ideal

Keep the notation of
[the canonical Schur-ideal theorem](2026-09-09-113537-a-canonical-schur-ideal-and-the-smaller-corner-reduction.md).
In particular I is a nonzero nonprojective two-sided ideal with

    I^2=0, ia=chi(a)i,
    I*=Hom_left-A(I,A)=K=C_chi,
    Hom_A(I,A)=C*(inclusion),
    Ext_A^{>0}(I,A)=Ext_A^{>0}(A/I,A)=0,
    id(_A A)=2.

Choose a primitive idempotent a of A with chi(a)=1. Here a belongs
to A and is different from the previously selected primitive e of S.
Then i=ia for i in I, so I is a left submodule of Aa. Define

    M=Aa/I.

The inclusion I->Aa is the minimal left add(A)-approximation of I.
Indeed Hom_A(I,A) has dimension one, its image belongs to Aa, and
every such map is a scalar multiple of the inclusion. The target Aa
is indecomposable projective and cannot lose a summand. Thus

    Ext_A^{>0}(M,A)=0,
    M*=rad(aA).                                   (1)

For the second identity, dualize 0->I->Aa->M->0: the map
Hom_A(Aa,A)=aA -> I*=K is its projective-cover quotient. Since
I is nilpotent, I is contained in rad(A)a. Hence M has simple top.
It is not projective, since a projective quotient would split the
indecomposable Aa and make its nonzero kernel I a direct summand.
Both I and M have infinite left projective dimension: a nonprojective
semi-Gorenstein-projective module cannot have finite positive pd,
by the nonzero top-Ext lemma already proved in claim 99.

## 2. Two exact right-simple obstructions

Put L=K*=Hom_right-A(K,A). It is the left ideal

    L={b in A : b ker chi=0} subset Aa.

The evaluation map of I identifies it with the inclusion I->L:
identify I* with K using the actual inclusion I->A. Dualizing the
right projective cover

    0 -> rad(aA) -> aA -> K -> 0

and using (1) gives

    0 -> L -> Aa -> M** -> Ext_right-A^1(K,A) -> 0.

The map Aa->M** is the double-dual evaluation after the quotient
Aa->M. Therefore the complete evaluation sequence of M is

    0 -> L/I -> M -> M**
         -> Ext_right-A^1(K,A) -> 0.               (2)

Thus the two questions are separate:

* M is torsionless exactly when L=I.
* M is reflexive exactly when L=I and Ext_right-A^1(K,A)=0.

The source-side evaluation of the simple K already splits. More
precisely, the dual of I->I** is a map

    p:K** -> K,

and p composed with the evaluation K->K** is the identity. This is
the usual natural evaluation identity, with its right A action.
It gives a direct-sum decomposition K**=K direct-sum H, where
H=ker p; it does not imply H=0.

There is a further exact consequence. The module L, being a right
module dual, is a second syzygy on the left. Since id(_A A)=2,
Ext_A^{>0}(L,A)=0. The restriction Hom_A(L,A)->Hom_A(I,A)
is onto, since the inclusion of L into A restricts to the generator
of the one-dimensional latter space. Applying Hom_A(-,A) to
0->I->L->L/I->0 gives

    Ext_A^{>0}(L/I,A)=0,
    (L/I)*=H.                                     (3)

If K happened to be reflexive, then H=0. In that case a nonzero
L/I would be an actual left Strong Nakayama witness: all Ext into A,
including degree zero, vanish. This is conditional; neither K
reflexivity nor nonzero L/I is proved. The split simple summand of
K** is therefore not a valid argument for I=L.

## 3. The canonical factorization uses one injective

Let e be the primitive idempotent of S selected by the injective
Schur module X=D(eS), and let W_e be its corresponding summand of
W. The actual left canonical inclusion is

    I=(DE)e -> D(W_e).

Its dual is the canonical trace quotient

    pi:W_e -> DI=Q(W_e).

The inclusion DE->DW is projectively trivial, as proved in Section 5
of the canonical note
[the projective-factorization proof](2026-09-09-040318-one-canonical-bidual-embedding-and-the-next-kernel.md).
Restricting to e preserves a projective factorization. Every map
I->P with P projective has coordinate maps proportional to the
inclusion I->Aa. Consequently this factorization can be compressed
to a single map h:Aa->D(W_e) extending I->D(W_e). Dualizing gives

    W_e -> D(Aa) -> DI,

whose composite is pi. The last map is the dual of I->Aa. It is
the minimal right add(DA)-approximation of DI: by duality,
Hom_A(DA,DI)=Hom_A(I,A)=C, with the appropriate single projective
index, and the displayed map is an epimorphism. Its kernel is DM,
which lies in (DA)^{perp>0} by (1). Thus there is an exact sequence

    0 -> DM -> D(Aa) -> DI -> 0.                   (4)

This uses the actual W_e and canonical quotient, not merely an
abstract choice of a semi-Gorenstein-projective ideal.

It still supplies no splitting. Because I is contained in rad(Aa),
the epimorphism D(Aa)->DI kills the essential simple socle
D(Aa/rad(Aa)) of the indecomposable injective D(Aa). A factorization
through W_e therefore does not force its map out of that injective
to be monic, and the displayed factorization in fact runs from W_e
to the injective. Minimality of W only excludes injective direct
summands; it does not reverse this factorization.

## 4. What finite injective dimension does and does not control

The actual D(W_e) is semi-Gorenstein-projective and has injective
dimension at most two. Its canonical evaluation kernel is I. The
already proved factorization above is compatible with both properties.
No argument here gives finite injective dimension to I, L, M, M**,
or the evaluation cokernel Res X. Such a transfer across a submodule
or double dual would assume precisely an unproved step.

The unresolved right-simple quantities are therefore the actual
L/I and Ext_right-A^1(K,A) in (2), together with the complement H
in (3). The canonical minimal approximation identifies them more
concretely but does not make them vanish. The nonprojective local
module M and the possible Strong Nakayama witness in (3) are useful
inputs for a different exact attack; they are not a classical
resolution or a constructed counterexample.

## Canonical implications

This strengthens gorenstein-symmetry-proof:99 with the local
semi-Gorenstein-projective module Aa/I, its complete evaluation sequence,
and the single-injective approximation of the canonical trace quotient.
The precise remaining right-simple defects are K*/I and
Ext_right-A^1(K,A). Neither is proved to vanish. The conditional Strong
Nakayama witness requires both the stated reflexivity and nonzero
quotient hypotheses, which are not established here.
No new source search, algebra computation or data output was used.
