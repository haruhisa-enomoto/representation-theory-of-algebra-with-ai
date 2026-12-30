# A conditional obstruction to almost split sequences in higher regular modules

Constructing author: `/root/homological_candidates`, 2026-09-28.
Status: conditional theorem proved/agent; not independently audited or
owner-checked. HIO's full conjecture is not resolved.

## Exact recorded target and conventions

The pre-existing ninth-campaign formal inventory includes Herschend–Iyama–
Oppermann, *n-representation infinite algebras*, arXiv:1205.1272v1.
The formal conjecture in `source/arxiv-source.tex:1281–1283` says that, for
n >= 2, no indecomposable n-regular module has a sink or source morphism
in C0. This is different from the paper's later Conjecture 6.9 asserting
that the regular category is nonzero, and from its representation-dimension
conjecture. The latter targets' previous investigations do not settle this
one.

We use the source's finite-dimensional left modules over the field K.
Lambda is n-representation infinite and has global dimension n. Put
S = D Lambda tensor^L_Lambda -, the derived Serre functor, and
T = S[-n]. The regular category is

    R = {X in mod Lambda : T^i X is a module for every integer i}.

HIO prove that R is extension-closed and T restricts to an exact
autoequivalence of R (source 969–1003, 1076–1105). Give R the inherited
exact structure. Write Ext_R^j for Yoneda extensions in this exact
category, and Ext_Lambda^j for ambient module extensions. The inclusion
induces comparison maps between them. In degree one these maps are
isomorphisms by extension closure. No higher-degree surjectivity is
assumed without being stated.

HIO's observation immediately after the conjecture, source 1287–1305,
shows that a sink or source at a regular indecomposable would give an
ordinary almost split short exact sequence with all terms in R. This is
a relative almost split sequence, not an almost split sequence in the
entire category mod Lambda. It is also not an n-almost split sequence.

## Conditional theorem

Suppose that for all U,V in R the comparison maps

    Ext_R^j(U,V) -> Ext_Lambda^j(U,V)

are surjective for j = n-1 and j = n. Then R has no almost split short
exact sequence. Consequently HIO's no-sink/no-source conjecture holds
under these additional hypotheses.

For n=2, the degree-one hypothesis is automatic; only surjectivity in
degree two is additional. The theorem does not assert that either
hypothesis holds for every n-representation-infinite algebra.

## Proof

### 1. Injectively trivial morphisms vanish

Call a morphism f:U -> V in R injectively trivial if

    Ext_R^1(W,f) = 0 for every W in R.

Such a morphism also kills Ext_R^j(W,-) for every positive j. Indeed,
represent a Yoneda j-extension by a composition of j conflations; its
pushout along f pushes out the conflation adjacent to U. That first
one-extension becomes zero, and therefore the whole Yoneda product is
zero.

Surjectivity in degree n now gives

    Ext_Lambda^n(W,f) = 0 for every W in R.

Derived Serre duality restricts to a natural perfect pairing

    Ext_Lambda^n(W,U) x Hom_Lambda(U,TW) -> K.

Take W = T^{-1}V, which belongs to R. The dual of
Ext_Lambda^n(W,f) is precomposition by f:

    Hom_Lambda(V,V) -> Hom_Lambda(U,V).

This map sends id_V to f. Hence f=0. Thus the ideal of injectively
trivial morphisms in R is zero.

### 2. An almost split sequence would represent a positive Ext functor

Suppose there were an almost split conflation

    xi: 0 -> Y -> B -> X -> 0

in R. In particular xi is nonsplit and Y is nonzero. Choose a K-linear
functional lambda on Ext_R^1(X,Y) with lambda(xi)=1. For Z in R use
pushout to define

    Ext_R^1(X,Z) x Hom_R(Z,Y) -> K,
    (eta,g) |-> lambda(g_* eta).

For completeness, this induces a perfect pairing after quotienting the
second argument by injectively trivial maps:

* If eta is nonzero, its deflation onto X factors through the right
  almost split deflation B -> X. The resulting diagram of conflations
  gives g:Z -> Y with g_*eta=xi.
* If g is not injectively trivial, choose a conflation eta ending at
  some W such that g_*eta is nonsplit. The inflation of that pushout
  starts at Y and factors through the left almost split inflation
  Y -> B. The induced map h:X -> W satisfies h^*(g_*eta)=xi.
  Thus the element h^*eta in Ext_R^1(X,Z) pairs nontrivially with g.

The spaces involved are finite-dimensional: Hom spaces are ambient
module Hom spaces, and Ext_R^1 equals ambient Ext^1. The pairing is
natural in Z. Step 1 therefore removes the quotient and gives a natural
isomorphism

    Hom_R(-,Y) ~= D Ext_R^1(X,-)
               ~= D Ext_Lambda^1(X,-)
               ~= Ext_Lambda^{n-1}(-,TX).

The last isomorphism is Serre duality, using S X = TX[n].

### 3. Positive Yoneda extensions cannot represent Hom(-,Y)

Let eta in Ext_Lambda^{n-1}(Y,TX) correspond to id_Y under the natural
isomorphism in Step 2. It is nonzero. By the degree-(n-1) surjectivity
hypothesis, lift eta to an (n-1)-fold Yoneda extension in R. Since n-1
is positive, the last conflation of this extension has a deflation
q:E -> Y in R. Pullback along q annihilates the lifted Yoneda extension
and hence annihilates eta in ambient Ext.

Naturality of the isomorphism from Step 2 sends q in Hom_R(E,Y) to
q^*eta=0. Its injectivity implies q=0. But q is an epimorphism onto the
nonzero module Y. This is a contradiction.

Thus no almost split conflation exists in R. HIO's supplied relative
almost-split observation then excludes both sink and source morphisms
at regular indecomposables in C0. This proves the conditional theorem.

## Precise missing step

There is no proof here that the comparison maps in degrees n-1 and n
are surjective in full HIO scope. Extension closure supplies degree one
only. The description R = qgr_0(Pi) in HIO's later section itself needs
the higher preprojective algebra Pi to be left graded coherent. It
cannot silently be used for arbitrary n-representation-infinite Lambda,
nor does the description by itself prove the required higher Yoneda
comparison.

The initial shorter argument by pairing an almost split Ext^1 class with
Ext^{n-1} also did not close the proof: the resulting extension need not
provide a morphism in the variance annihilated by the almost split
property. Steps 1–3 give a valid conditional replacement and isolate the
extra realization hypotheses explicitly.

No finite computation, QPA run, data output, canonical change or source
fetch was made for this construction. Root owns current-version and
forward-citation screening. No literature priority claim is made for the
conditional theorem.
