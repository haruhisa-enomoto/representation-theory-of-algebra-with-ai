# Exact exclusion of the 171- and 245-dimensional triangular candidates

Date: 2026-10-09T21:41:20+09:00
Agent: /root/cotilting_construction; /root

Constructing agents: /root/cotilting_construction (split extensions and
mutation) and /root (the one-sided asid criterion applied to dimension171).
Status: proved/agent, not independently audited or
owner-checked. Both algebras have both regular injective dimensions infinite.

Work over k=Q. Let E be the 200-dimensional weakly symmetric algebra
of the [rational source construction](../../auslander-reiten-counterexample/notes/2026-10-09-160349-arc-below-ten-thousand.md).
Write p=ff, X for its simple at p, J=Ep, and j:X->J for the socle
inclusion. Let W be the explicit left E-module in
`data/gorenstein-symmetry-counterexample/socle-free-rational-bridge.json`.
Its dimension vector is (48,32,32,19), and its matrices satisfy

    Hom_E(X,W)=0.                                    (1)

The finite module calculation and regeneration command are recorded in
[the computation manifest](../../../results/gorenstein-symmetry-counterexample/socle-free-rational-bridge.md).
The certificate verifies these actual module data, independently of any
identification with the larger source's evaluated bimodule. The following
endomorphism and mutation arguments retain proved/agent status.

Put FX=W direct_sum X and define the 333-dimensional one-point extension

    Lambda=[[k,0],[FX,E]].

It has the left module Z=(k,W direct_sum J,u), where u=id_W direct_sum j,
of dimension164. These data also give the relevant endomorphism corner
of the larger rational source. The upper component is the one-dimensional k-module; X always denotes
the lower E-simple.

All these formulas are actual module isomorphisms and maps. They are not
just dimension identities. Let P=(0,Eef)⊕(0,Efe), and suppress the lower
embedding (0,−) when convenient. Define the usual-composition rings

    R_171=End_Lambda(P⊕Z),
    R_245=End_Lambda(P⊕J⊕Z).

The opposites have the same two-infinite-side conclusion.

## The 171-dimensional split square-zero extension

Set A=End_E(Eef⊕Efe⊕J) and K=Hom_E(Eef⊕Efe⊕J,W).
Every map J→Eef or Efe kills j(X), since their simple socles are not X.
Every map J→W also kills j(X), by (1). Consequently source endomorphisms
of P⊕Z have the following description: their P⊕J block is an arbitrary
endomorphism a in A, while their components with target W form an arbitrary
k in K. On the W summand of Z, the map acts by the scalar residue at the
J diagonal block of a. Hence

    R_171≅A⋉K,

where K is a right A-module by precomposition and the left A-action factors
through the one-dimensional simple quotient at J. Products of two elements
of K are zero. Setting the W-target components to zero gives an algebra
section A→R_171, so this is a split square-zero extension.

The E Nakayama automorphism fixes the three selected vertex idempotents.
The corner A is therefore Frobenius, in particular selfinjective. Its
Cartan matrix is

    [[16,8,8],[8,16,8],[8,8,8]],

of total dimension88. Its indecomposable projectives on either side have
dimensions32,32,24. The module K has dimension83, with input components
32,32,19. It cannot be projective as a right A-module, since the dimension
of every projective is divisible by eight. A module of finite injective
dimension over a selfinjective finite-dimensional algebra is injective
and projective. Therefore id(K_A)=infinity.

On the left, K is a direct sum of83 copies of the nonprojective simple
at J. This simple is not projective, since its indecomposable projective
has dimension24. Hence id(_A K)=infinity as well.

Root applied the right asid theorem of Minamoto--Yamaura,
arXiv:1710.01469v1, local source arxiv-source.tex lines3136--3151, and its
opposite analogue. The necessary condition is

    id((A⋉K)_(A⋉K))<infinity  ⇒  id(K_A)<infinity,

with the left version obtained by taking opposites. Both necessary
conditions fail here. Thus R_171 has both regular injective dimensions
infinite. This source application and the dimensional discriminator have
root's constructing provenance.

## The 245-dimensional algebra mutates to a triangular cap of R_171

Define the actual quotient

    Y=(k,W,projection FX=W⊕X→W).

The inclusion of the J summand gives a short exact sequence of Lambda
modules

    0→J --a→ Z --b→ Y→0.                              (2)

Let G_0=P⊕Z. Sequence (2) is add(G_0)-split.

First, a is a left add(G_0)-approximation. A map J→P kills j(X), so it
extends to Z by acting as that map on J and zero on W and the upper component. For a map
J→Z, its lower components are an arbitrary h:J→W and f:J→J. By (1),
h kills j(X). Let lambda be the scalar by which f acts on the simple
socle j(X). The module endomorphism of Z with upper scalar lambda and
lower matrix

    [[lambda id_W,h],[0,f]]

extends the given map J→Z and respects u=id_W⊕j. Thus every map from J
to a summand of G_0 factors through a.

Second, b is a right add(G_0)-approximation. A map P→Y is a lower map
P→W, and lifts using the W summand of Z. A map Z→Y consists of an upper
scalar lambda and a lower map

    (lambda id_W,h): W⊕J→W,

where h:J→W kills j(X), automatically by (1). It lifts to the Z
endomorphism with lower matrix

    [[lambda id_W,h],[0,lambda id_J]].

Hence every map from a summand of G_0 to Y factors through b. The middle
term Z is itself in add(G_0), proving the add-split assertion.

The Hu--Xi add-split-sequence theorem (arXiv:0810.4757v1, the same source
used in [the IG-cap argument](2026-10-09-205300-ig-caps-and-regular-orthogonal-syzygy-mixtures.md)) now gives a derived equivalence

    End_Lambda(G_0⊕J) ≃_D End_Lambda(G_0⊕Y).           (3)

The second endomorphism ring is triangular. Indeed Hom(Y,P)=0 because
the map FX→W in Y is onto. A map Y→Z with upper scalar lambda must
satisfy the condition on the second X summand of FX:

    0=j lambda.

Thus lambda=0, and the condition on W then forces its lower map to vanish.
Therefore Hom(Y,Z)=0. Finally End(Y)=Q, since its lower map is forced
to be the same scalar as its upper map. Consequently the ring on the
right of (3), after ordering its summands, is

    [[R_171,0],[U,Q]],       U=Hom_Lambda(G_0,Y).

Here dim U=32+32+20=84: Hom(P,Y) has dimension64, and Hom(Z,Y) has
dimension1+dim Hom(J,W)=20. This triangular ring has dimension256.

Reordering the two blocks writes it as [[Q,U],[0,R_171]]. Its Q corner
is Iwanaga--Gorenstein. The IG-cap descent theorem proved in
 [the IG-cap argument](2026-10-09-205300-ig-caps-and-regular-orthogonal-syzygy-mixtures.md) says that such a cap cannot repair either
infinite regular injective dimension of its other corner. Since R_171 has
both dimensions infinite, so does this triangular ring. Finite regular
injective dimension on each specified side is preserved under derived
equivalence of finite-dimensional algebras. Applying (3) proves that
R_245 also has both regular injective dimensions infinite.

## The computational attempt and its exact scope

Root constructed the333-dimensional one-point extension A_small and its
actual Z and projective modules using QPA over Q. The dimension171
endomorphism conversion later attempted an allocation of74,433,698,560
bytes and aborted; it produced no endomorphism presentation or regular
resolution.

The parallel dimension245 script is
cotilting/build_small245.py. It reconstructed the source bridge successfully
and saved cotilting/small245_bridge_and_witness.json. At root's resource
instruction its process was terminated before an endomorphism presentation
or regular-resolution result was produced. Neither failed/stopped conversion
is evidence about an injective dimension. The two exclusions above are
mathematical arguments, independent of those incomplete End conversions.

## Canonical implications

Both small direct candidates are excluded. The failed End conversions
are not homological evidence; the exclusion uses the displayed split
extension and derived mutation, with the saved finite module as input.
