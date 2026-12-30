Date: 2026-09-09T09:49:22+09:00
Agent: Codex

# A nine-dimensional counterexample to whole-Ext-top detection

Status: proved/agent; independently audited for mathematical correctness and source dependencies. All modules are finite-dimensional
right modules, k is algebraically closed of arbitrary characteristic, and
products of paths are written in traversal order.

Let A have vertices 1,2,3, loops alpha at 1 and gamma at 3, arrows
beta:1->2 and delta:3->2, and relations alpha^2=gamma^2=0. Then:

A is distributive and minimal representation-infinite, but there are no
nonzero indecomposable U,V with Hom_A(U,V)=0 and

dim Ext_A^1(V,U)/(rad End(U) Ext_A^1(V,U)+Ext_A^1(V,U) rad End(V)) >= 2.

## Inputs and their exact scope

The elementary block-extension criterion is proved in
[Extension embeddings with nonscalar endpoints](2026-09-09-091934-extension-embeddings-with-nonscalar-endpoints.md).
The subbimodule refinement and the explicit A9 extension pair are proved in
[Extension subbimodules](2026-09-09-094028-extension-subbimodules-and-ambient-radical-loss.md).

The only classification input is the classical finite-dimensional string/band
classification for a specified finite-dimensional monomial string algebra:
indecomposables are its string modules and band modules. A string of l letters
has dimension l+1. A band is constructed on a primitive cyclic string all of whose positive
powers are admissible strings, with an invertible indecomposable parameter. This theorem is stated in
Butler--Ringel, Auslander-Reiten sequences with few middle terms and applications
to string algebras, Comm. Algebra 15 (1987), 145--179, Section 3, printed p.161
(PDF page17), with constructions on printed pp.160--161 and its detector-functor
proof on pp.162--163. Local derivative:
references/derived/text/butler-ringel-string-algebras.txt.
The [source-dependency audit](2026-09-09-094922-string-classification-source-dependency-audit.md) checks the general Butler--Ringel theorem and its detector-method branch
through Ringel (1975), The Indecomposable Representations of the Dihedral
2-Groups, Math. Ann.214,19--34, Sections 1--7, printed pp.19--30. It found
no excluded dependency and verified the arbitrary-field operator scope.
Ringel supplies the detailed two-square-zero-operator case; Butler--Ringel
states the general string-algebra theorem and its extension of the method.
The classical linear-relation regular-part splitting lemma remains an
external linear-algebra input. This is a proof using that classification,
not a reconstruction of the entire classification from first principles.
This does not use a classification of minimal infinite algebras, their ray
categories, or existence of a multiplicative basis for an unknown algebra.
Here the monomial presentation is part of the explicit example.

## 1. Distributivity and minimality

The diagonal corners have dimensions 2,1,2. The only other nonzero corners
are e_1Ae_2=span(beta,alpha beta) and
 e_3Ae_2=span(delta,gamma delta), each uniserial under its source loop action.
Thus dim A=9. Every corner has a chain of endpoint subbimodules. Taking
primitive corner components embeds the ideal lattice into a product of these
chains and preserves sums and intersections, proving distributivity.

Every nonzero ideal contains alpha beta or gamma delta. For a nonzero
component in either off-diagonal corner, uniseriality gives its last vector.
For a nonzero component in a loop corner, it contains the loop, whose product
with its outgoing arrow gives that last vector. A nonzero e_2 corner contains
e_2 and hence, by multiplying on the left, also the displayed last vectors.
These cases exhaust the nonzero corners.

The quotient A/(alpha beta) is representation-finite. It is still a string
algebra. In a cyclic string word, a visit from vertex 2 to vertex 1 must use
beta^(-1), then exactly one of alpha or alpha^(-1), then beta. The positive
choice contains the forbidden alpha beta, and the negative choice contains
its forbidden inverse beta^(-1) alpha^(-1). Such a cyclic word cannot visit
vertex 1. But without vertex 1, the remaining edge delta and square-zero
loop gamma do not admit any cyclic word whose positive powers are admissible. Thus there are no
bands. In fact every string has length at most seven: an occurrence of alpha
or its inverse can only be at an end of a maximal word, and between those
possible end loops the path can traverse beta, delta^(-1), one gamma letter,
delta, beta^(-1), with the direction read in either orientation.
Without a loop at an endpoint the bound only decreases. There are finitely
many such words. The classification consequently proves representation
finiteness of this quotient. The quotient by gamma delta is symmetric.
Every nonzero ideal contains one of these socle lines, so every proper
quotient of A is representation-finite.

Representation infinity is independently provided by the explicit pair in
the subbimodule refinement: U=(k^2,k^2,0) with alpha the regular square-zero
operator and beta=id, and V=(0,0,k^2) with gamma the regular square-zero
operator. Their extension bimodule is the regular module over
k[c,a]/(c^2,a^2); its radical has a two-dimensional top. The refined block
construction gives pairwise nonisomorphic indecomposables of length 6n for
every n, in particular infinitely many of length six. No minimal-algebra
classification is being used to establish infinity or minimality.

## 2. What a band middle term forces

Every band module for A has beta and delta invertible. Indeed, an admissible band word must alternate traversals between the two loop vertices,
using beta and delta with the forced changes of direction at vertex 2.
At each visit to vertex 1 or 3 it traverses exactly one loop letter: a second
would either cancel or violate the square-zero relation. Consequently every
position over vertex 1, and every position over vertex 2, is incident with
exactly one beta letter; similarly at vertices 3 and 2 for delta. In the band
construction these arrow maps are block permutations with invertible blocks.
Their three vertex dimensions therefore agree. The loop maps are direct sums
of size-two nilpotent blocks; this last observation is not needed except to
identify the explicit endpoint size in one case below.

Suppose a pair U,V as in the proposed detection criterion existed. The block
criterion would give infinitely many pairwise nonisomorphic indecomposable
middle terms of extensions 0->U->M_lambda->V->0, all of the same dimension.
There are only finitely many strings of any fixed dimension. Thus one such
middle term M is a band. Write its dimension vector as (h,h,h), h>0.

For the remainder we only need this one band middle term and Hom(U,V)=0.
The snake lemma applied to either of its invertible arrow maps shows that
both arrow maps of U are injective and both arrow maps of V are surjective.
Let u_i=dim U_i, v_i=dim V_i, so u_i+v_i=h. Put

d_1=u_2-u_1>=0,  d_3=u_2-u_3>=0.

Both d_i are at most h. For i=1,3 write b_i(W) for the number of simple
summands in the restriction of W to the dual-number algebra at vertex i.
The elementary decomposition into size-one and size-two nilpotent blocks gives

dim Hom_(k[t]/t^2)(U_i,V_i)=(u_i v_i+b_i(U)b_i(V))/2.

A morphism U->V consists of such two local morphisms and a linear map at
vertex 2, subject to the two arrow-commutation equations. Counting the
domain and the space in which these equations take values gives

2 dim Hom_A(U,V) >=
 d_1(h-d_1)+d_3(h-d_3)+b_1(U)b_1(V)+b_3(U)b_3(V).

For verification, before substitution the lower bound for dim Hom is
(u_1v_1+u_3v_3+b_1(U)b_1(V)+b_3(U)b_3(V))/2
 +u_2v_2-(u_1+u_3)v_2.
Substituting u_i=u_2-d_i, v_i=v_2+d_i, u_2+v_2=h yields the displayed formula.
It is an integer dimension estimate, not division by a field scalar, so it
holds in characteristic two.

Since Hom(U,V)=0, every term on the right vanishes. In particular each of
d_1,d_3 is either zero or h. There are only the configurations below.

## 3. The configuration d_1=d_3=0

All four endpoint arrow maps are isomorphisms. Identify each module's vertex
spaces by these arrows. This identifies the full subcategory with beta and
delta invertible with finite-dimensional modules over

T=k<a,c>/(a^2,c^2).

This subcategory is extension-closed, so its Ext^1 groups equal the ambient
Ext_A^1 groups on these objects. Put z=ac+ca; this is central because
za=aca=az and zc=cac=cz. T is spanned over k[z] by 1,a,c,ac, since ca=z-ac,
aca=za and cac=zc reduce all longer alternating words.

Every finite-dimensional indecomposable T-module has a single eigenvalue
lambda for z, by the primary decomposition for a central operator over an
algebraically closed field. For a fixed lambda, any two nonzero modules in
this primary category have a nonzero Hom between them in either direction.
Here is a direct proof, without a classification of T-modules.

If lambda=0, take N large enough to annihilate both modules by z^N.
The algebra T/(z^N) is local: its ideal generated by a,c is nilpotent, since
(ac)^(N+1)=(ca)^(N+1)=0 and every sufficiently long word is alternating;
its quotient is k. Nonzero modules have a common simple quotient/submodule,
whose composite gives a nonzero morphism.

If lambda!=0, put R=k[z]/((z-lambda)^N), so z is a unit. In T/((z-lambda)^N),

E_11=ac/z, E_22=ca/z, E_12=a, E_21=c/z

are matrix units and sum E_11+E_22=1. They give an isomorphism with M_2(R):
the generators a,c map to the indicated elementary matrices and generate,
and the four-element R-spanning statement gives the inverse. Thus this
primary algebra has a unique simple module up to isomorphism and again any
two nonzero modules have a nonzero Hom.

Therefore Hom(U,V)=0 forces distinct z-eigenvalues. Extensions between
different central primary categories split, by applying central primary
decomposition to their middle term. Hence Ext_A^1(V,U)=0 in this configuration.

## 4. The extreme configurations

Suppose d_1=h and d_3=0. Then U has dimension vector (0,h,h), its delta map
is an isomorphism, and V has dimension vector (h,0,0). Indecomposability
reduces U and V to indecomposable modules over their respective dual-number
algebras. Consequently h is one or two. Since their extension middle term
is a band and the loops on its supported endpoints are direct sums of
size-two blocks, h=2. Alternatively the case h=1 can be checked directly
and yields an Ext space of dimension one.

For h=2, this is the symmetric version of the explicit endpoint pair in the [subbimodule calculation](2026-09-09-094028-extension-subbimodules-and-ambient-radical-loss.md). The whole Ext bimodule is the regular
module over k[c,a]/(c^2,a^2). Its top has dimension one. Thus the original
detection hypothesis fails. The case d_1=0,d_3=h is symmetric.

If d_1=d_3=h, then U has vector (0,h,0) and V has vector (h,0,h).
The latter decomposes as its two nonzero source-supported modules, contrary
to indecomposability. These cases exhaust the possibilities.

We have contradicted the required two-dimensional whole-Ext top in every
case, proving the nonexistence statement with the stated classification input.

## 5. Exact failure and the broader construction

This is not an obstruction specific to characteristic two. In every
characteristic the explicit pair has a four-dimensional Ext bimodule with
one-dimensional whole top but a radical whose own top is two-dimensional.
The two parameter directions survive only in that stable subbimodule.
The subbimodule block construction supplies exact representation embeddings
and families in lengths 6n for this algebra; it does not by itself prove
consecutive lengths. A general route using Ext must therefore at least allow
stable subbimodules (or equivalent relative extension conditions), rather
than require two generators of the whole Ext space. Whether that broader
detection statement holds for every distributive minimal infinite algebra
is a separate open question, not resolved by this counterexample.

The [independent mathematical audit](2026-09-09-094922-independent-audit-of-the-whole-ext-counterexample.md) checks every algebra hypothesis and every endpoint configuration. The two notation corrections it requested are incorporated above. Together with the separate source audit, this resolves the original whole-Ext-top detection test by refutation.
