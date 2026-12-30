# Infinite bricks as maximal directed unions of finite bricks

Date: 2026-12-22T16:37:09+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over **any** field k.
Take finite left modules up to isomorphism and allow arbitrary
modules in forming unions.

**A is brick-infinite iff some infinite brick is a directed
union of finite bricks.** One can take a union of dimension
at most max(ℵ₀,|k|), with every finite stage a relative
simple of the same torsion-free class. One can start from
every maximal non-functorially finite torsion class. In
particular there is also such a union over the opposite
algebra. The unions here are by actual embeddings. The
index set need not be a sequence.

This refines the infinite brick criterion in
[Sentieri, A brick version of a theorem of Auslander](https://arxiv.org/abs/2011.09253v1).
We use his Corollary 3.10 (source lines 779–822 for the
interval argument and the corollary) for the torsion class.

## Maximal unions for any list of relative simples

Let (t,f) be a torsion pair in finite modules. Denote by
N(t) the **negative labels**, the finite nonzero N∈f all
of whose proper quotients belong to t. Thus every nonzero
map N→Y with Hom(t,Y)=0 is monic. Write 𝒯=Gen t and
ℱ=t^⊥ on all modules. Here 𝒯 consists of the directed
unions of members of t by taking finite sums of images,
and (𝒯,ℱ) is the induced pair.

For any sublist D⊆N(t) consider the nonzero directed unions
of members of D. Each such X lies in ℱ. For every nonzero
submodule U of X,

    X/U∈𝒯.

Indeed the stages meeting U nontrivially are cofinal.
Consequently every nonzero map from X to an object of ℱ
is monic. Two maps to an object of ℱ agreeing on a nonzero
submodule coincide. If X is infinite it has zero Hom to
each finite member of f, hence lies in the core

    D(t)={Y:Hom(t,Y)=0=Hom(Y,f)}.

Every X embeds in a **maximal** such union, meaning that
all its embeddings in this class of unions are isomorphisms.
The maximal ones (one per isomorphism type) form a semibrick.
Indeed every map between them is zero or an isomorphism,
including endomorphisms. Here is the size argument needed
for maximality. Fix a nonzero element of X. A copy in any
union of a finite stage with a designated element equal
to the given element has unique embedding with that value.
There are at most max(ℵ₀,|k|) pointed finite module types.
The images cover the union using stages containing the
given element. Thus this cardinal bounds the dimension of
all the unions. An increasing chain of unions has union
of the same kind since every finite subset is already inside
one finite stage. Taking successive proper enlargements
through the successor of the bound is therefore impossible.
One can do the recursion with actual inclusions, relabelling
a basis of each complement with fresh symbols from a fixed
set of that successor cardinal.

For a fixed nonzero E∈D, there is an equivalent pointed
description. Order embeddings E→N, N∈D, up to pointed
isomorphism by further embedding over E. The further map
is unique when it exists by the quotient condition on N.
Directed nonempty lower sets are exactly the unions with
a specified embedding of E. Take the directed colimit in
one direction, and in the other use the finite pointed
submodules, which are cofinal by finite dimension. In
particular maximal directed lower sets correspond to
pointed maximal unions.

## The global application

Let A be brick-infinite. By Sentieri's corollary there is
a torsion class t maximal among those not functorially
finite, and each such t is meet-irreducible but not
completely so. The dual of [Claim 195](2026-12-22-035109-directed-sets-of-relative-simples-and-ordinary-join-irreducibility.md)
says precisely that N(t) is directed under embeddings without
a greatest element. Thus **each** member embeds properly
in another, giving infinite chains and excluding finite
maximal unions for D=N(t). The result follows. Conversely
a directed union of finite bricks that is infinite-dimensional
requires unbounded dimensions of finite bricks.

Here is additional uniformity at this t. For any finite
X∉t there is c_X>0 such that

    dimₖ Hom(X,N) ≥ c_X dimₖ N

for every sufficiently long N∈N(t). In particular every
infinite union Y of these negatives contains every type in
N(t), has finite left annihilator exactly t, and has finite
submodule list exactly Sub N(t).

In fact v=t∨tors X is strictly larger, hence functorially
finite. Write v=Fac P and v^⊥=Sub Q for finite P,Q. A
negative N is either in v or in v^⊥, since a proper nonzero
v-free quotient is impossible. In the latter case N embeds
in Q by the monicity test. In the former case evaluation
gives dim N≤(dim P) dim Hom(P,N). A filtration of P by
quotients of objects of t and sums of X bounds dim Hom(P,N)
by a fixed multiple of dim Hom(X,N). This proves the estimate.
The same test with fixed X itself negative gives embeddings
in all sufficiently long negatives. Simultaneously for each
fixed negative one even gets linearly many independent
copies by successively avoiding the preceding image sum.
To see this, for a submodule L⊆N, maps into a submodule
disjoint from L impose at most (dim X)(dim A)(dim L)
linear conditions by extending L↪Homₖ(A,L) to N and using
the kernel.

## Arbitrary image-closed categories

For a full image-closed subcategory H as in the
[composite criterion](2026-12-22-161853-descending-chains-nonzero-composites-and-filtered-colimits-of-individual-bricks.md) one can strengthen the
conclusion there in the absence of an infinite semibrick,
**without assuming E-finiteness of A**. In full generality
the following conditions are equivalent.

* L(H) has an infinite strictly descending chain.
* H has an infinite semibrick or there exists an infinite
  brick which is a directed union of bricks of H.

Indeed when there is no infinite semibrick the proof of
Claim 338 gives a chain of proper embeddings of relative
negative labels of a pair (T,F) in H. These are negative
labels of the ambient pair with torsion-free class torf F.
For if there were a nonzero nonmonic map to this latter
class, there would be one into F by taking the first nonzero
projection to a factor of a subobject filtration. Its image
in F is in H and contradicts relative negativity. Take D
to be this chain and apply maximality to its union. The
converse is immediate from Claim 338.
