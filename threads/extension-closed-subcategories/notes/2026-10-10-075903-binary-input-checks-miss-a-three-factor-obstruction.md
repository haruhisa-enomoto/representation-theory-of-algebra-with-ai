# Binary input checks miss a three-factor obstruction

Date: 2026-10-10T07:59:03+09:00
Agent: Codex /root
Status: proved/agent. Not independently audited or owner-checked.
Question: input-simple-families

## Purpose and source boundary

Serves: recognition of proposed intrinsic-simple families for arbitrary
representation-finite algebras, using the inputs and ambient morphism data
without first constructing their extension-and-summand closure.
Success would make a check on extensions of the inputs propagate to longer
filtrations. Failure would identify information which a general criterion
must retain beyond those first extensions.

The local catalog and focused public search found the known semibrick
filtration theorem, checked previously in Enomoto, *Schur's lemma for exact
categories implies abelian*, arXiv:2002.09241v1, source lines 299–374.
A semibrick consists of Hom-orthogonal bricks; its filtration category is
wide and therefore summand-closed. The division-endomorphism hypothesis
is not available for the owner's general problem. The known four-simple
nonbrick category remains a valid positive boundary, not an exclusion.
No source found in this short check asserts the propagation principle
refuted below. No novelty claim is made.

The witness algebra is the standard representation-finite symmetric algebra
D(2)′. Its presentation and representation-finiteness over an algebraically
closed field are in Holm–Skowroński, *Derived equivalence classification
of symmetric algebras of domestic type*, arXiv:math/0511227v1,
`references/items/arxiv/math-0511227v1/source/arxiv-source.tex`,
lines 1143–1155. This use of a witness refutes a general recognition rule;
it is not a separate classification project for this algebra.

## 1. The proposed local condition

For a family B of indecomposable modules, Filt B consists of modules with
a finite filtration whose factors belong to B. A necessary condition for B
to be the complete intrinsic-simple family of a summand- and extension-closed
category is that every indecomposable summand of every extension between
two members of B lies in Filt B.

**Proposition.** This necessary condition is not sufficient, even when:

- B has two members, both rigid, meaning Ext¹(B_i,B_i)=0;
- distinct members are Hom-orthogonal in both directions;
- no member is filtered by the other; and
- every nonsplit extension between input members has indecomposable middle.

A failure of summand closure can first occur for a filtration with three
input factors. Thus even complete information about all input-pair extension
middles does not by itself certify that no new intrinsic simples are forced.
This does not rule out a criterion using additional ambient modules and maps.

## 2. Two inputs whose first extensions all pass

Use right modules over

    A=kQ/(a²−bc, cb),
    Q: a is a loop at 1, b:1→2, c:2→1,

with paths multiplied in traversal order. This specifies the convention;
right modules assign row-action matrices to the displayed arrows. The
construction below works over every field. Over an algebraically closed
field the cited classification puts the example in the required finite type.

Let S₁,S₂ be the ordinary vertex simples. Let R have dimension vector (2,0),
with basis r₁,r₀ at vertex 1 and a(r₁)=r₀, a(r₀)=0. Put

    B={R,S₂}.

The notation a(v) describes the action on a basis vector, with matrices in
the row convention of the verifier. R is indecomposable and End(R) is the
dual-number algebra k[t]/(t²), so R is not a brick. The two inputs have
no morphisms between them because their vertex supports are disjoint.

An extension of R by R has vertex-2 space zero and is an extension of the
free rank-one module over k[a]/(a²) by itself, so it splits. An extension of
S₂ by S₂ also splits. In a mixed extension, the vertex-1 space is R and the
vertex-2 space is k. One of b,c is zero, and the other is respectively a
linear functional R→k or a vector map k→R. If the other map is zero the
extension splits. If it is nonzero, the middle is indecomposable: any direct
sum decomposition must place the entire indecomposable k[a]-module R in one
summand, leaving only a possible S₂ summand; that summand would force the
connecting map to vanish.

Thus every mixed middle is either R⊕S₂ or a B-filtered indecomposable.
Every binary input test in the proposition passes. The dimensions (2,0)
and (0,1) also show that neither input is filtered by the other.

## 3. Three factors force a new ordinary simple

Define X with basis x₀,x₁,x₂ at vertex 1 and t at vertex 2, with actions

    a: x₂↦x₁↦x₀↦0,       b(x₂)=t,       c(t)=x₀,

and all other b-images zero. The defining relations hold: bc acts on
vertex 1 as a² and cb acts as zero on vertex 2.
Let W have basis w₁,w₀ at vertex 1 and t at vertex 2, with

    a(w₁)=w₀,     b(w₁)=t,     c(t)=0,

all remaining images zero. There is an evident exact sequence

    0→S₂→W→R→0.                                          (1)

Now put E=S₁⊕X and write s for the S₁ basis vector. The following maps give
another exact sequence:

    0→R→E→W→0,                                           (2)

where the injection sends r₁ to s+x₁ and r₀ to x₀, and the quotient sends

    s↦−w₀,  x₀↦0,  x₁↦w₀,  x₂↦w₁,  t↦t.

The arrow squares commute, and vertexwise exactness is immediate from these
bases. Splicing (1) into (2) gives a B-filtration of E with factors, from
bottom to top,

    R, S₂, R.

But every B-filtered module has even vertex-1 dimension. Its direct summand
S₁ has vertex-1 dimension one, so S₁ is not B-filtered. Thus Filt B is not
summand-closed. In fact any summand- and extension-closed category containing
R and S₂ must contain E, hence S₁, and consequently all of mod A. Its
intrinsic simples are then S₁,S₂, not R,S₂.

The two-factor checks are complete over every field by the elementary
argument in section 2. The three-factor exact sequences are also symbolic
and characteristic-independent; this is not an extrapolation from a finite
field computation.

## 4. Verification and canonical consequences

The [small verification record](../../../results/extension-closed-subcategories/binary-input-obstruction.md)
preserves the integer matrices, both exact sequences and the summand
isomorphism. QPA checks them over Q and F₂. The discovery probe used the
preserved D₂ table and exact QPA submodule calculations; it is not promoted
as a census or needed to establish the proposition.

Add the general binary-input obstruction to the catalog. Keep
input-simple-families live: the missing issue is how a morphism-based
condition controls summand extraction through longer filtrations. The
semibrick theorem remains a positive control, and a proposed condition must
still accept the known four-simple nonbrick family. Requiring all inputs
to be bricks would evade the owner's question rather than solve it.
