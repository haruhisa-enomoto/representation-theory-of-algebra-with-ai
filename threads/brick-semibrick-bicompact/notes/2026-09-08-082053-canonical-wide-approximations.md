# Canonical wide approximations are monic or epic

Date: 2026-09-08T08:20:53+09:00
Agent: codex
Status: proved/agent

## Statement

Let A be a finite-dimensional algebra over an algebraically closed field,
(T,F) a torsion pair in mod A, and D(T), U(T) its lower and upper cover
brick labels. Put W=alpha(T), where

```
alpha(T) = {X in T : ker(g) in T for every g:Y -> X with Y in T}.
```

Let V be a Serre subcategory of W, and U an upper label in U(T).
If a minimal left V-approximation f:U -> E exists, then f is monic or epic.
Its cone is a nonzero brick module or a shift of one; more precisely,
End(cone(f)) is k. The dual assertion holds for minimal right approximations
of lower labels by Serre subcategories of beta(F).

In particular V=Filt(S) is permitted for any subset S of D(T). If every
wide subcategory of mod A is functorially finite, all these ordinary-module
approximations exist and satisfy the stated alternative. No compactness
assumption on T is needed.

This is a local approximation result. It does not establish termination of
mutations, generation by mutated labels, or any of the campaign's four
conjectures.

## Canonical facts used

The simple objects of alpha(T) are its lower cover labels; equivalently
alpha(T)=Filt(D(T)). Upper labels U are minimal extending modules: U lies
in F and every proper quotient of U lies in T. The dual minimal-coextending
property characterizes the lower labels D. These statements use ordinary
covers in the torsion lattice, not kappa-order covers.

Source locators:

- Barnard–Hanson, *Pairwise compatibility for 2-simple minded collections*,
  arXiv:2010.08645v3, `source/final_version.tex`, lines 465–529, for the
  minimal extending/coextending definitions and label interpretation.
- Marks–Šťovíček, *Torsion classes, wide subcategories and localisations*,
  arXiv:1503.04639v2, `source/arxiv-source.tex`, lines 183–205, for alpha(T)
  and its closure under subobjects which belong to T.
- The alpha/label identification also follows directly from the definition:
  a W-simple D has every proper ambient submodule in F (otherwise its
  nonzero torsion part is a proper W-subobject), and the converse is the
  minimal-coextending characterization. Standard wide/semibrick
  correspondence then gives Filt(D(T)).

The source's global tau-tilting-finite hypotheses on semibrick mutation
are not imported to conclude a mutation theorem in the present setting.
The argument below proves exactly the asserted local statement.

## Proof of the monic-or-epic alternative

First, W is closed under ambient subobjects that lie in T. Indeed, if
I is such a subobject of X in W, any map Y -> I with Y in T has the same
kernel as its composite into X, so that kernel belongs to T.

If f is not monic, I=im(f) is a proper quotient of U, hence lies in T.
As I is a subobject of E in W, the preceding observation puts I in W.
Since V is Serre in W and E lies in V, I lies in V as well.
Factor f as U ->> I -> E. The approximation property supplies a map
r:E -> I with r f equal to U ->> I. Thus the composite E -> I -> E fixes
f. Minimality of f makes this endomorphism invertible. Consequently
I -> E is an isomorphism, so f is epic. This includes E=0.

## Universality and the brick assertion

A minimal left approximation to a wide subcategory is universal. To check
uniqueness, let h:E -> V' with V' in V and h f=0. Its kernel belongs to V,
and the same minimality argument applied to the factorization of f through
ker(h) gives ker(h)=E. Thus h=0, proving

```
Hom(E,V') -> Hom(U,V')
```

is bijective for every V' in V.

For any lower label D and upper label U, Hom(D,U)=0 and Ext^1(D,U)=0.
The Hom vanishing is the torsion-pair condition. A nonsplit extension
0 -> U -> X -> D -> 0 would put X both in T and in F by the two canonical
minimality conditions, an impossibility. Induction on filtrations yields
Hom(E,U)=Ext^1(E,U)=0 for every E in W, in particular our target E.

Suppose f is monic and let C=coker(f). For any endomorphism a of C,
Ext^1(E,U)=0 lifts a composed with E ->> C to an endomorphism g of E.
Then g preserves f(U), hence induces an endomorphism lambda of U.
As U is a brick over an algebraically closed field, lambda is scalar.
The universality just proved forces g=lambda id_E, so a=lambda id_C.
Also C is nonzero: otherwise U would belong to W subset T, whereas U
is nonzero and belongs to F. Thus End(C)=k.

Suppose f is epic and let K=ker(f). Given an endomorphism a of K,
Ext^1(E,U)=0 extends its composite K -> U to an endomorphism of U.
That endomorphism is scalar, hence a is scalar. The kernel K is nonzero
by the same T/F disjointness argument, and End(K)=k. Here cone(f)=K[1].

The right approximation statement follows by k-duality, which exchanges
the algebra with its opposite and the two torsion-pair conventions.

## What remains

The earlier canonical-pair note controlled only maps U -> D between two
individual labels and left the approximation alternative unresolved.
The lemma now controls targets filtered by any chosen subset of lower
labels whenever the approximations exist. Under the global all-wide-ff
hypothesis, existence is automatic in mod A.

It remains necessary to justify every further mutation step at its exact
scope. The finite-torsion-lattice termination argument in Barnard–Hanson,
arXiv:2010.08645v3, lines 635–657, cannot be reused: finiteness of that
lattice is precisely what the Angeleri Hügel–Sentieri target asks us to
prove. Neither arbitrary approximation growth nor the preservation of
canonical generation has been established here.

## Canonical implications

The local monic-or-epic approximation condition is no longer an additional
obstruction once the relevant canonical wide subcategories are functorially
finite. The current campaign should test preservation of generation and
termination separately, rather than infer either from this lemma.
