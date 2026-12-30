Date: 2026-09-09T10:25:25+09:00
Agent: Codex
Status: proved/agent; independent proof audit passed

# Simple extension detectors from the separated quiver

Let B be a split basic finite-dimensional algebra over an
algebraically closed field k, with radical J satisfying J²=0. Work with right
modules and arrows i→j acting from the i space to the j space. Its separated
quiver has vertices i⁺,i⁻ and an arrow i⁺→j⁻ for every original arrow i→j.

## General descent lemma

Let X=(T_i,R_i;f_a) be a representation of this separated quiver such that
every R_i is spanned by incoming images. Reconstruct a B-module V by putting
V_i=T_i⊕R_i, letting arrows act from T to R as in X and kill all R. Thus
VJ=⊕R_i and top V=⊕T_i. Assume End(X)=k. Fix a vertex s such that

1. R_s=0;
2. the joint outgoing map T_s→⊕_(a:s→j) R_j is injective;
3. h=Σ_(a:j→s) dim T_j ≥2, counting arrows with multiplicity.

Then U=S_s and V are indecomposable, Hom_B(U,V)=0, and
E=Ext_B¹(V,U) has dimension h and is annihilated by rad End_B(V).
End_B(U)=k, so E has an h-dimensional whole top and supplies the extension
embedding rep K_h→mod B. The conditions include T_s=0 as a vacuous
instance of condition 2.

Proof. Every endomorphism of V preserves VJ, hence induces an endomorphism
of X. This map End_B(V)→End(X) is surjective by block diagonal lifting.
Its kernel N consists exactly of arbitrary maps T_i→R_i, zero on R, so
N²=0. Since End(X)=k, End_B(V) is local with radical N, proving
indecomposability. At vertex s the socle of V equals the joint kernel in
condition 2, since R_s=0. Thus Hom_B(S_s,V)=0.

Take the projective cover P=⊕_j(e_jB)^(dim T_j)→V and kernel Ω⊂PJ.
The latter is semisimple. Its s-component has dimension
Σ_(a:j→s) dim T_j−dim R_s=h, because PJ→VJ is surjective. All maps
P→S_s kill PJ, so restriction to Ω is zero. The usual Hom exact sequence
therefore identifies Ext_B¹(V,S_s) with Hom_B(Ω,S_s), of dimension h.

For n∈N, the map nπ:P→V has image in VJ and vanishes on PJ. The map
PJ→VJ is a surjection of semisimple modules. Lift the induced map
top P→VJ through it and compose with P→top P to obtain a B-linear
lift ñ:P→PJ⊂P. It vanishes on PJ, hence on Ω. This is a projective-cover
lift of n. Pullback by n on Ext is induced by restriction of ñ to Ω,
so it is zero. Thus EN=0, as claimed. No exact separated-quiver functor
is asserted or needed.

## A uniform cycle criterion

Suppose the underlying undirected separated graph contains a simple cycle
of length 2r≥4 (the graph is bipartite, so every simple cycle is even).
Choose a negative vertex s⁻ on this cycle and delete it together with its
two cycle edges. The remaining cycle vertices form a path on 2r−1 vertices.
Put k at those vertices, identity on its edges, zero elsewhere and on all
other arrows. This defines a separated representation X. It has End(X)=k:
endomorphisms are scalars at its one-dimensional nonzero vertex spaces,
and the identity edges of the connected path force them to be the same.
All nonzero negative spaces have incoming images. Every nonzero positive
space has a nonzero outgoing edge, including the two path endpoints.

In particular R_s=0 and the joint map out of T_s, if T_s is nonzero, is
injective. The two distinct positive neighbors of the removed s⁻ each
contribute one to h, so h≥2. The preceding lemma gives a pair of lengths
1 and 2r−1, and an exact Kronecker embedding with Jordan families of
length 2rq for every q≥1. Extra graph edges do not interfere: they were
assigned zero in X and can only add to h.

For any split basic finite-dimensional algebra A, apply this to B=A/J_A².
Inflation is exact and fully faithful. The stable-subbimodule transport
theorem preserves the resulting detector in Ext_A¹(V,S_s), along with
the endpoint lengths. Hence an undirected simple cycle of length 2r≥4
in the separated Gabriel graph of A guarantees the corrected detector
and length-2rq affine families over A. Its whole Ext top is not claimed
to remain large after inflation.

For completeness, two parallel arrows j⁺→s⁻ with j≠s give the same
conclusion directly with U=S_s,V=S_j; their simple-simple Ext has dimension
at least two. Two loops at a single vertex are excluded from this statement:
there U=V and Hom vanishing fails. The cycle criterion of length at least
four has no such exception, even if positive and negative cycle vertices
with the same original name both occur.

This is a sufficient criterion, not a full detection theorem. A separated
graph may be a tree while its algebra is representation-infinite, and an
algebra may have finite-type radical-square-zero quotient but be infinite
itself. The barbell algebra of claim 53 is an instance of the latter
phenomenon. The proof uses elementary projective covers and the previously
proved extension embedding; it uses no graph classification, no-gap or
BT theorem, standardness, ray covers, or computation. It works in all
characteristics.

## Canonical implications

This supplies a bounded positive result for the active detection program.
The universal nonuniserial-extension detection assertion remains open.
The [independent audit](2026-09-09-102525-independent-audit-of-separated-cycle-extension-detector.md) checks this result in all
characteristics. Parameter families are not a consecutive-length theorem.
