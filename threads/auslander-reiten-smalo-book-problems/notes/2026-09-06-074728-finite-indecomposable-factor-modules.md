# Finite indecomposable factor-module sets

Date: 2026-09-06T07:47:28+09:00
Agent: codex
Status: proved/agent

Publication assessment: the [subsequent audit](2026-09-06-075748-p8-publication-novelty-audit.md)
identifies the complete construction as a direct consequence of prior work.
No substantive standalone publication novelty is supported.

## Statement and scope

Let k be an infinite field and A a finite-dimensional k-split algebra:
A/rad A is a product of full matrix algebras over k. All modules below
are finite-dimensional left modules. Then the following are equivalent:

1. A has finite representation type.
2. Every indecomposable A-module has only finitely many isomorphism
   classes of indecomposable factor modules.

More precisely, if A has infinite representation type, there are nonzero
indecomposable modules K,M and linearly independent maps f,g: K -> M
such that, for every nonzero (s,t) in k², the map sf+tg is injective and
its cokernel Q_[s:t] is indecomposable. Two such cokernels are isomorphic
if and only if their parameters agree in P¹(k). Thus all these quotients
of the single module M have dimension dim M - dim K and have kernels
isomorphic to the same indecomposable K.

In particular, this answers ARS P8 for every finite-dimensional algebra
over an algebraically closed field, in every characteristic. There is
no representation-infinite example in this scope. This is a structural
characterization, with a uniform family witnessing failure in infinite
type.

The book, printed p. 412, literally asks for the “infinite artin
algebras” having property 2. It does not say “representation-infinite”
there. The equivalence above characterizes the requested algebras over
the selected infinite fields regardless of that distinction: they are
exactly the representation-finite ones. The wording was rechecked in
the existing scan image for PDF p. 422.

## Literature ingredient

Klaus Bongartz, *Representation embeddings and the second Brauer--Thrall
conjecture*, [arXiv:1611.02017v5](https://arxiv.org/abs/1611.02017v5),
revised 27 May 2023. The exact local source is
`references/items/arxiv/1611.02017v5/source/arxiv-source.tex`.

- Lines 54--66 specify covariant quiver representations, left modules,
  and representation embeddings: exact k-linear functors preserving
  indecomposables and reflecting isomorphism classes.
- Lines 89--94 explain the inherited exact structures on the full
  subcategories used in the paper.
- Lines 754--763 give a representation embedding
  F: rep' K₂ -> mod A for every representation-infinite A. Here K₂ has
  two arrows a -> b, and rep' K₂ consists of representations without
  the simple injective S_a as a direct summand.
- Lines 765--769 explicitly extend the theorem and its proof to k-split
  algebras. Thus algebraic closedness is sufficient but not necessary.

This theorem is the deep input. Only its exact functor F is needed;
the polynomial tensor functor on the regular subcategory alone would
not supply the fixed indecomposable source of the quotients.

## Proof

Write S_b=(0,k), and let P be the Kronecker representation with spaces
P(a)=k and P(b)=k², whose two arrow maps send 1 to e₁ and e₂.
It is the indecomposable projective at a. Directly, an endomorphism has
scalar c at a and a matrix T at b satisfying Te₁=ce₁ and Te₂=ce₂;
hence End(P)=k. Also End(S_b)=k.

Let u,v: S_b -> P send the generator at b to e₁,e₂ respectively.
For (s,t) != (0,0), the map su+tv is injective. Its cokernel is

R_[s:t] = (k,k; -t,s),

where the quotient map at b is the row (-t,s). Its kernel is exactly
k(s,t), so the sequence

`0 -> S_b --su+tv--> P -> R_[s:t] -> 0`

is exact at both vertices. Since at least one arrow of R_[s:t] is
nonzero, an endomorphism must have the same scalar at both vertices.
Therefore End(R_[s:t])=k and R_[s:t] is indecomposable. An isomorphism
between two such representations consists of nonzero scalars at the
two vertices. It exists exactly when the arrow rows (-t,s) and
(-t',s') are proportional, equivalently [s:t]=[s':t'].

Crucially, S_b, P and every R_[s:t] all belong to rep' K₂. Indeed,
Hom(S_a,X) is the common kernel of the two arrow maps of X; that
kernel is zero for each of these representations. A direct summand
S_a would supply a nonzero map S_a -> X. Thus each displayed short
exact sequence lies wholly inside the inherited exact category.

Assume now that A is representation-infinite, and take Bongartz's F.
Set K=F(S_b), M=F(P), f=F(u), and g=F(v). Exactness and k-linearity
give, for every nonzero (s,t),

`0 -> K --sf+tg--> M -> F(R_[s:t]) -> 0`.

The modules K, M and F(R_[s:t]) are nonzero indecomposables, and
reflection of isomorphism classes makes the last modules pairwise
nonisomorphic as [s:t] varies. The exact sequences give their common
dimension and the asserted kernel type. Every nonzero linear
combination of f and g is injective from nonzero K, so f and g are
linearly independent. Scalar multiples give the same image, making
the quotient parameter well-defined on P¹(k).

Since k is infinite, this one indecomposable M violates property 2.
Conversely, if A is representation-finite, its finite list of all
indecomposable isomorphism classes contains every indecomposable
factor module of every M. This proves the equivalence.

## Checks and boundaries

The argument checks exactness, indecomposability and parameter
separation directly; no finite computation is used as proof evidence.
It never applies F to a sequence whose cokernel is the excluded S_a.
In particular, it does not assume an embedding of the entire Kronecker
module category, which can fail in characteristic zero.

For a concrete local example take A=k[x,y]/(x,y)² and M=A. The
regular module is indecomposable because A is local. Its submodules
k(sx+ty), indexed by P¹(k), are all the same simple-module type, and
the quotients A/(sx+ty) are indecomposable cyclic modules of dimension
two. Their distinct annihilator ideals prove that they are pairwise
nonisomorphic. This checks the common-kernel conclusion in the local
case where the full Kronecker embedding is unavailable in characteristic
zero.

The infinite-field hypothesis matters: over a finite field every fixed
finite-dimensional module has finitely many submodules, so property 2
holds for every algebra, including representation-infinite Kronecker
algebras. This automatic finite-field case is not used as the campaign
target. No classification of arbitrary infinite Artin rings or of
nonsplit algebras over infinite fields is asserted.

By applying the theorem to A^op and taking k-duals, finite
representation type is also equivalent, in the same scope, to every
indecomposable left module having finitely many indecomposable
submodule isomorphism classes. In infinite type a single indecomposable
contains a P¹(k)-indexed family of pairwise nonisomorphic indecomposable
submodules, all with the same indecomposable quotient type.

## Source audit and provenance

The proof was developed in the union campaign after the owner returned
from the waist thread and requested the next target. Searches of the
internal settled index, catalogs and notes found no P8 resolution.
The local source catalog was checked before public discovery.

On 2026-09-06, the command
`uv run python tools/reference_citations.py arxiv:1611.02017v5 --json`
exhausted both enabled providers: Semantic Scholar returned 8 records,
OpenAlex 3, and the helper merged them into 8 records. These include
preprint and publication records of the same Pfeifer work. The more
plausible follow-ups were checked in local primary sources:

- Bautista--Pérez--Salmerón, arXiv:2406.03370v2, source lines 204--207
  and 280--300: a bounded-PID embedding and fixed-endolength families;
- Bongartz, arXiv:1705.10858v5, source lines 1415--1457: quotients in
  a covering-theoretic classification of minimal infinite algebras;
- Chang--Tang, arXiv:2607.24466v1, source lines 121--128: infinitely
  many Auslander--Reiten components over perfect fields.

Exact-statement public searches also led to Ringel's
[*Free Submodules of Indecomposable Modules*](https://www.math.uni-bielefeld.de/~ringel/opus/free.pdf),
section 3, pp. 4--5. It concerns infinitely many subfactors of every
sufficiently large indecomposable and gives the elementary Kronecker
factor-module example, rather than the classification in P8. Bongartz's
embedding paper itself uses the same Kronecker quotient mechanism for
embeddings into the Kronecker algebra, at source lines 1139--1143,
and into the local two-loop algebra at lines 1247--1249.

No exact general P8 characterization was located in this bounded
audit. This is an agent-proved corollary of a known deep theorem;
neither publication novelty nor an independent-agent or owner proof
check is claimed.

## Canonical implications

- ARS P8 is resolved at proved/agent for infinite k-split
  finite-dimensional algebras, including every algebraically closed
  field. The general Artin-ring classification remains separate.
- The fixed-source, fixed-kernel projective-line construction is
  retained with the equivalence in the owning ARS claim catalog.
- During target selection, Atlas FDA23-003 was found already settled
  in the split scope by bounded-endomorphism-rings:3. The proof there
  explicitly gives unbounded Loewy lengths. Its Atlas dossier and
  status are corrected by a cross-reference; this inherited result
  does not count as a new campaign resolution.
