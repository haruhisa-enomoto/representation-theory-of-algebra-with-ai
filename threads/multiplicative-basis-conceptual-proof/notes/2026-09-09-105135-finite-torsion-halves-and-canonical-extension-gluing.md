Date: 2026-09-09T10:51:35+09:00
Agent: Codex
Status: proved/agent; independent proof audit passed

# Two finite Hom-separated halves of a minimal infinite module category

Work with finite-dimensional right modules over an
algebraically closed field k of arbitrary characteristic. Let A be a basic
finite-dimensional minimal representation-infinite algebra with at least
two simple modules.
Distributivity is needed only for the final Nakayama assertion.

Choose a one-dimensional ideal I=ku⊂rad A, with JI=IJ=0 and u=euf for
primitive idempotents e,f. Such a line is obtained in a nonzero primitive
corner of the last nonzero radical power. Fix any nonempty proper subset
Σ of the primitive vertices containing f.

Let T_Σ be the modules supported on Σ, and put
F_Σ={N:Hom_A(T,N)=0 for all T∈T_Σ}.
Equivalently, F_Σ consists of modules whose socle has no simple constituent
at a vertex in Σ. Let t_Σ(M) be the sum of all submodules of M supported
on Σ. Then every module has a canonical exact sequence

0→t_Σ(M)→M→M/t_Σ(M)→0

whose first term lies in T_Σ and last term in F_Σ. Both T_Σ and F_Σ have
only finitely many indecomposable objects, up to isomorphism.

## The torsion sequence and finiteness

Support on Σ is preserved under submodules, quotients, extensions, and
finite sums. Thus t_Σ(M) is the largest such submodule. If its quotient
had a nonzero submodule supported on Σ, the inverse image would be a
strictly larger submodule of M supported on Σ, a contradiction. Any
nonzero map from a Σ-supported module into that quotient would have
nonzero Σ-supported image. This proves membership in F_Σ. The socle
characterization follows because every nonzero finite-length supported
module contains a simple at a vertex of Σ, and every such simple belongs
to T_Σ. The maximality construction is functorial on arbitrary A-maps.

If e_(Σc) is the sum of primitive vertices outside Σ, T_Σ is mod C for
C=A/Ae_(Σc)A. This is a proper quotient by a nonzero ideal, so is
representation-finite by minimality. Every N∈F_Σ satisfies NI=0:
NI is a submodule supported at f∈Σ, since IA=k u and u=uf, so it must
vanish. Thus F_Σ is a full subcategory of mod(A/I), which is also
representation-finite. Both subcategories are closed under direct sums
and direct summands. Hence each is the additive closure of a finite
list of indecomposable modules.

Conversely, every extension 0→T→M→F→0 with T∈T_Σ and F∈F_Σ has
T=t_Σ(M): maximality gives T⊂t_Σ(M), and the image of t_Σ(M) in F
is zero. Thus arbitrary such extensions have their displayed kernel
canonical; there is no chosen-filtration ambiguity.

## The exact matrix problem on these finite categories

Define a k-linear category E_Σ whose objects are triples (T,F,ξ) with
T∈T_Σ, F∈F_Σ, and ξ∈Ext_A¹(F,T). A morphism from (T,F,ξ) to
(T′,F′,ξ′) is a pair (a:T→T′,b:F→F′) satisfying a_*ξ=b^*ξ′.
Addition and composition are the componentwise ones. Each module M
determines its canonical extension triple. Every map of modules induces
such a pair because it preserves t_Σ.

This functor mod A→E_Σ is full and essentially surjective. Essential
surjectivity is the preceding canonical-kernel assertion. Fullness is
the Yoneda lifting criterion: equality of the pushout and pullback
classes is equivalent to existence of a middle map with those endpoint
maps. The kernel between middle terms M,M′ is naturally
Hom_A(F,T′), embedded as maps M→F→T′→M′. Composing two kernel maps
gives zero because the quotient of M′ kills its kernel T′. Therefore
the functor has a square-zero kernel ideal.

It reflects and preserves isomorphism classes and indecomposability.
For isomorphisms, lift the endpoint isomorphisms by fullness and apply
the short five lemma. Conversely, a middle isomorphism and its inverse
induce inverse endpoint maps. For direct sums, the canonical construction
is additive. If a triple has a nontrivial idempotent (a,b), split the
idempotents on T and F. The compatibility a_*ξ=b^*ξ makes the two
off-diagonal extension components vanish, so ξ is the direct sum of
its two diagonal components and its middle term decomposes accordingly.
A nonzero module cannot have zero canonical triple. Thus additivity and
detection of zero objects prove reflection of indecomposability, while
the split-idempotent argument proves preservation. No unsupported
idempotent-lifting assumption is needed.
In particular, there is an exact sequence of endomorphism algebras

0→Hom_A(F,T)→End_A(M)→End_EΣ(T,F,ξ)→0

with square-zero kernel. The word 'exact' here refers to the extension
description and this displayed sequence. No exact or abelian structure
on E_Σ is asserted.

## The singleton case for a distributive algebra

If A is distributive, the local corner fAf has a distributive ideal
lattice: the map L↦fLf preserves sums and intersections and is onto,
since an ideal K of fAf satisfies f(AKA)f=K. Every subspace of
rad(fAf)/rad(fAf)² is a bimodule, since the endpoint actions factor
through k. Two independent classes would therefore give the usual
three-line diamond. Hence dim rad(fAf)/rad(fAf)²≤1.
A finite-dimensional local split algebra with radical generated modulo
its square by one element t is generated as an algebra by t: successively
expand modulo radical powers, which terminate. It is therefore k[t]/t^d.
The singleton supported algebra C=A/A(1−f)A is a quotient of fAf,
hence k[t]/t^m for some m≥1. Thus T_{f} has precisely the indecomposables
L_1,...,L_m of lengths 1,...,m. The quotient endpoints form the finite
list of indecomposable A/I-modules with Hom_A(S_f,F)=0.

A distributive minimal infinite algebra cannot be local, since the same
corner argument would make it k[t]/t^d and representation-finite. Thus
this reduction applies to every algebra in the active goal, for every
proper Σ containing the right endpoint of the selected socle ideal.

## Scope of the remaining extraction step

This removes the Hom-vanishing defect in the earlier sequence using MI.
It leaves decomposable endpoints in two finite additive categories.
If any indecomposable cross pair already has nonuniserial Ext, the goal's
detector exists. Uniseriality of all individual cross spaces does not
imply finiteness of their matrix problem: the nine-dimensional barbell
with Σ equal to its central sink has this behavior. Suitable larger
indecomposable endpoints can arise by combining extensions. The present
reduction does not assert that such a combination always succeeds.

The proof uses only elementary torsion classes, finite-dimensional local
algebra, Yoneda extensions, and minimal representation infinity. It uses
no normalization, covering, no-gap, BT, or representation-type classification
theorem, and no computation. All characteristics are included.

## Canonical implications

This strengthens the [finite-quotient reduction](2026-09-09-092719-finite-quotients-and-the-extension-detection-boundary.md):
the entire module category is described by extensions between two finite
additive categories with Hom vanishing from every kernel to every quotient.
The remaining issue is extraction of one indecomposable detector from that
matrix problem. The [independent audit](2026-09-09-105135-independent-audit-of-finite-torsion-gluing.md)
verifies the categorical and finiteness assertions in every characteristic.
