Date: 2026-09-09T12:10:30+09:00
Agent: Codex /root

# Every detector has a pure endpoint in the commuting-loop family

Proved/agent; independently audited. Let A(p,q,m) be the split two-vertex algebra with loops
a,c, arrow b:1→2, and relations a^p=c^q=0, ab=bc, a^m b=0,
where p,q≥m≥1. Use finite-dimensional right modules over an algebraically
closed field of arbitrary characteristic. A module is a map f:X→Y of
modules over R_N=k[t]/t^N, N=max(p,q), with t^pX=t^qY=0 and f t^m=0.
Call a module pure if exactly one vertex space is nonzero. Its nonzero
indecomposable pure modules are (L_i,0), i≤p, and (0,L_j), j≤q,
where L_r=k[t]/t^r. A detector means an indecomposable pair U,V with
Hom_A(U,V)=0 and nonuniserial Ext_A¹(V,U) under its endpoint actions.

Every detector has exactly one pure endpoint and has one of these forms:

(i) U=(L_i,0) with i<p, and V=(X→Y) an indecomposable injective map,
    with X,Y both nonzero. Its Ext is naturally Ext_Rp¹(X,L_i).
(ii) U=(X→Y) an indecomposable surjective map with both spaces nonzero,
     and V=(0,L_j) with j<q. Its Ext is naturally Ext_Rq¹(L_j,Y).

The actions in these formulas are the actual restrictions of endpoint
endomorphisms to X or Y, not the entire endomorphism rings of those spaces.
The forms are necessary, not a claim that their displayed Ext spaces are
always nonuniserial.

## Two modules supported at both vertices cannot be Hom-separated

Every two nonzero R_N-modules admit a nonzero homomorphism: compose a
simple quotient of the first with a simple submodule of the second.
Let U=(X→Y,f) and V=(X′→Y′,g), with all four spaces nonzero.
If coker f≠0, a nonzero map coker f→Y′ gives an A-map U→V with
zero source component. If ker g≠0, a nonzero map X→ker g gives an
A-map with zero target component. These use the preceding local-module
fact and satisfy arrow compatibility automatically.

In the remaining situation, f is onto and g is one-to-one. A nonzero
R_N-map h:Y→X′ gives the A-map (h f,g h):U→V. It is nonzero since
f is onto and g is one-to-one. Thus Hom_A(U,V)≠0 in every case.

## Pure supports and the surviving forms

For U=(L_i,0), one has Hom_A(U,V)=Hom_RN(L_i,ker g), which is zero
exactly when g is injective. For V=(0,L_j), one has
Hom_A(U,V)=Hom_RN(coker f,L_j), which is zero exactly when f is
surjective. By contrast a full-support U maps nontrivially to every
source-pure V, and every sink-pure U maps nontrivially to a full-support V.
Two pure modules on the same vertex also have nonzero Hom.

For pure modules on opposite vertices, the source-kernel/sink-quotient
order has zero Ext. In the other order, put U=(0,L_i), V=(L_j,0).
The projective cover of V has source R_p and target L_m, with kernel
source t^j R_p and target L_m. Its bridge image is t^j L_m. Maps from
the projective to U vanish, so

Ext_A¹(V,U)≅Hom_RN(L_m/t^j L_m,L_i).

Its dimension is min(i,j,m), and it is uniserial under multiplication by
t. The left and right radical actions are both that multiplication:
postcomposition by t and pullback of a source lift multiplying by t agree
on an R_N-linear map. Hence this bimodule cannot be a detector.
This proves that a detector must have exactly one pure endpoint, in the
two orientations stated above.

For form (i), evaluation at vertex 1 is exact, sends A-projectives to
R_p-projectives or zero, and identifies Hom_A(M,(L_i,0)) with
Hom_Rp(M_1,L_i). Evaluating a projective resolution gives the stated
natural Ext formula. If i=p, it vanishes: R_p is self-injective, as seen
from the nondegenerate associative pairing taking the coefficient of
t^(p−1) in a product, which identifies R_p with D R_p.

For form (ii), a projective R_q-resolution of L_j inflates at the sink
to an A-projective resolution of (0,L_j). Applying Hom_A(−,U) gives
the displayed Ext_Rq formula. It vanishes if j=q. This proves both
strict inequalities and all assertions about the actual actions.

## A common socle annihilator when both loops are longer than the bridge

Suppose p>m and q>m. In form (i), injectivity and f t^m=0 imply
t^m X=0. Also i<p. Consequently both endpoints are annihilated by
I_1=k a^(p−1), a nonzero one-dimensional socle ideal: multiplication
by a kills it, multiplication by b kills it because p−1≥m, and all
remaining radical products vanish by their vertices. In form (ii),
surjectivity and f t^m=0 imply t^m Y=0; j<q then shows that both
endpoints are annihilated by I_2=k c^(q−1), again a socle ideal.

Thus every detector in this range belongs to the module category of one
of the two specific proper quotients A/I_1 or A/I_2. If A is additionally
minimal representation-infinite, these quotients are representation-finite,
and the search for a detector is reduced to their finite indecomposable
lists with the actual A-extension actions. This is an exhaustive endpoint
reduction for this family, not a proof of existence in its entire range.
The independently checked positive pair for A(4,4,3) is of form (i) and
is annihilated by I_1, exactly as this theorem predicts.

## The full triangular ring also has a common annihilator

For A(n,n,n)=T_2(R_n), let P=(R_n→R_n,id). This is both projective
and injective. Projectivity is P=e_1A. For injectivity, the symmetric
pairing of R_n identifies P with D(Ae_2), whose two vertex components
are R_n and whose arrow is the identity.

Its simple essential socle is I=k a^(n−1)b⊂P. This is a two-sided
socle ideal of A. If an indecomposable module M has MI≠0, choose m∈Me_1
with m a^(n−1)b≠0. The map P→M sending e_1 to m is nonzero on the
simple socle, so is injective, because that socle is essential in P.
It splits because P is injective. Thus M≅P. Every other indecomposable
is annihilated by I.

P cannot be an endpoint of a detector: Ext_A¹(P,−)=Ext_A¹(−,P)=0.
Hence every detector of the full triangular ring has both endpoints
annihilated by I as well. Moreover A and A/I differ by just this one
indecomposable isomorphism class, so A is representation-infinite if and
only if A/I is. In particular this full triangular ring is never minimal
representation-infinite. No classification is used in this argument.

## Scope

This exhausts Hom-separated detector orientations for all A(p,q,m), and
proves the common-annihilator assertion when p,q>m or p=q=m. It does not
assert that assertion in the other boundary ranges p=m<q or q=m<p,
nor for general distributive minimal infinite algebras. It uses elementary
local modules, projective resolutions, and the displayed projective-injective
module only. There is no computation, ray-cover theorem, classification,
no-gap or BT theorem, or characteristic restriction.
