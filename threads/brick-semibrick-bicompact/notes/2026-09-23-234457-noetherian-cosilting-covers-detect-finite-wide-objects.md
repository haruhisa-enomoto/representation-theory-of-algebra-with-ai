# Noetherian endomorphism rings of cosilting covers detect finite wide objects

Date: 2026-09-23T23:44:57+09:00
Agent: /root
Status: proved/agent

## Statement

Let A be a finite-dimensional algebra over any field k, use left modules,
and put D=Hom_k(-,k). Let F be a nonzero definable torsionfree class in
Mod A. Choose its minimal approximation of the injective cogenerator:

    0 -> C_1 -> C_0 --p--> DA.

Thus p is an F-cover; it need not be surjective. Set E=End_A(C_0), with
multiplication given by composition. It acts on C_0 on the left.
The associated large wide category is

    beta(F) = F intersect {X : Hom_A(X,C_1)=0}.

**Theorem.** If E is right noetherian, then the endomorphism socle

    B = soc_E(C_0) = {x in C_0 : rad(E)x=0}

is a nonzero finite-dimensional A-module in beta(F). Moreover, every
simple object of beta(F) embeds in B. Consequently beta(F) has only
finitely many simple isomorphism classes, all finite-dimensional.

In particular, if beta(F) has zero finite-dimensional part, then E is
not right noetherian. This applies to the F obtained from any proper
locally maximal torsion class in mod A. No all-wide approximation or
E-finiteness hypothesis is needed for this obstruction.

There is a separate consequence over an algebraically closed field in
arbitrary characteristic. If E is right noetherian and C_0 is infinite-
dimensional, then A has a generic grain, an integral weight outside its
g-vector fan, and an infinite semibrick. Hence over an E-finite algebra
every such C_0 is finite-dimensional. This consequence does not show
that a non-functorially-finite class has a cover with noetherian E.
The first part proves that this is impossible for the locally maximal
class selected in the current campaign.

## The dual of the approximation module is cyclic

The standard adjunction gives a right E-module identification

    Hom_A(C_0,DA) = D(C_0),

where E acts by precomposition. Since C_0 belongs to F and p is a
precover, every map C_0 -> DA has the form p e with e in E. Therefore

    E -> D(C_0),       e |-> p e

is surjective. Right noetherianity of E makes D(C_0) a noetherian
right E-module.

If U_1 contains U_2 contains ... is a descending chain of E-submodules
of C_0, their annihilators in D(C_0) form an ascending chain of right
E-submodules. The annihilator operation distinguishes different
k-subspaces. Thus C_0 is artinian as a left E-module.

Every pp-definable subgroup of C_0 is E-invariant. The descending chain
condition just proved therefore makes C_0 Sigma-pure-injective. It
decomposes as a direct sum of indecomposable pure-injectives. There can
be only finitely many summands, including multiplicities: otherwise
their projections would give infinitely many orthogonal nonzero
idempotents in the right noetherian ring E. Their finite partial sums
generate a strictly ascending chain of right ideals.

The endomorphism ring of each indecomposable pure-injective is local.
It follows that E is semiperfect, and R=E/rad(E) is semisimple artinian.
As C_0 is nonzero and endoartinian, its E-socle B is nonzero. The
semisimplicity of R identifies this socle with the annihilator of rad(E).
The A-action commutes with E, so B is an A-submodule.

## A dual-finiteness lemma

We use the following elementary fact. If R is a semisimple artinian
k-algebra, V is a left R-module, and D(V) is finitely generated as a
right R-module, then V is finite-dimensional over k.

First, V has finite R-length. Otherwise a decomposition of V into
simple R-modules has infinitely many nonzero summands. The dual
product contains the direct sum of infinitely many nonzero right
R-modules, contradicting the finite length of the finitely generated
semisimple module D(V).

Consider a nonzero block M_m(L) acting on V, where L is a division
k-algebra. Since V and D(V) have finite R-length, their dimensions
over k are finite multiples of dim_k L. If dim_k L is an infinite
cardinal kappa, this is impossible: the k-dual of a vector space of
infinite dimension kappa has dimension strictly greater than kappa.
Thus every block acting nontrivially on V is finite-dimensional, and
so is V.

For completeness, the vector-space assertion requires no hypothesis
on the cardinality of k. If |k|<=kappa, the dual has cardinality
|k|^kappa>kappa, whereas a k-space of dimension at most kappa has
cardinality at most kappa. If |k|>kappa, choose a countable subset of
a basis. The functionals with values 1,lambda,lambda^2,... on that
subset, and zero elsewhere, are linearly independent as lambda varies
in k, by the Vandermonde determinant. Thus the dual has dimension at
least |k|>kappa.

Apply the lemma to V=B. Restriction D(C_0) -> D(B) is a surjection of
right E-modules. Hence D(B) is cyclic over E. Since rad(E) annihilates
B, it annihilates D(B) on the right, so D(B) is finitely generated over
the semisimple artinian ring R. The lemma proves dim_k B<infinity.

## The socle belongs to the large wide category

Write J=rad(E). The map

    C_0 -> product_(j in J) C_0,       x |-> (j x)_j

has kernel B. Its image Y belongs to F, since F is closed under
products and submodules. We obtain an exact sequence inside F:

    0 -> B -> C_0 -> Y -> 0.

For a cosilting approximation, C_1 is Ext-injective in F. Thus every
map h:B -> C_1 extends to a map h':C_0 -> C_1. Compose h' with the
kernel inclusion C_1 -> C_0, obtaining e in E with p e=0.

For every r in E, p(1-e r)=p. Right minimality of p implies that
1-e r is invertible. The Jacobson-radical criterion gives e in J.
Consequently e vanishes on B, and hence h=0. We have proved
Hom_A(B,C_1)=0. As B belongs to F, the formula for beta(F) gives
B in beta(F).

## All simple objects are finite

Let S be a simple object of beta(F). Equivalently, S is torsionfree,
almost torsion for the cosilting torsion pair. In particular every
nonzero map from S to an object of F is monic, and every proper
quotient of S is torsion.

There is a nonzero map S -> DA because DA is an injective cogenerator.
Factoring through p gives a nonzero, hence monic, map a:S -> C_0.
Choose 0!=s in S. The nonzero E-submodule E a(s) of the endoartinian
module C_0 contains an E-simple submodule. Thus there is e in E with
0!=e a(s) in B. The map e a:S -> C_0 is again monic.

Its image meets B nontrivially. Since B belongs to beta(F), the
quotient C_0/B belongs to F. Therefore the quotient

    S / (e a)^(-1)(B)

belongs to F. It is a proper quotient of S, so is also torsion and
must vanish. Hence e a embeds S into B.

All these embeddings are morphisms in beta(F). The object B has
finite length in this wide category, because any strict chain of
its subobjects is a strict chain of finite-dimensional A-submodules.
Thus only finitely many simple isomorphism classes can embed in B.

## The generic-grain consequence

Under the additional algebraically closed field hypothesis, suppose
C_0 is infinite-dimensional. Its finite indecomposable decomposition
has an infinite-dimensional summand N. The module C_0 belongs to the
product class of the cosilting module, and is cogen-rigid. Thus N is
a Sigma-pure-injective grain. The
[pp-extraction theorem](2026-09-23-205335-scattered-pp-subgroups-in-a-grain-force-generic-extraction.md)
produces a generic grain, and the
[Euler-functional theorem](2026-09-23-203811-endofinite-cogen-rigidity-produces-an-integral-missing-weight.md)
gives the missing integral weight and an infinite semibrick.

If the finite torsionfree class f=F intersect mod A is not functorially
finite, then C_0 cannot be finite-dimensional. Indeed C_0 cogenerates
F: factor the components of an embedding X -> (DA)^I through p to
embed any X in F into C_0^I. For finite-dimensional C_0, its cogen-
rigidity gives finite-dimensional tau-inverse-rigidity, so
f=cogen C_0 is functorially finite. This establishes the stated
conditional test, while the locally maximal obstruction explains
why it cannot be applied at the selected boundary.

## Source locators and scope

- Angeleri Hugel--Sentieri, *Wide coreflective subcategories and torsion
  pairs*, [arXiv:2304.00845v1](https://arxiv.org/abs/2304.00845v1),
  `source/arxiv-source.tex`, lines 646--690: the minimal approximation,
  its cosilting product class, and Ext-injectivity of C_1 in F.
  Lines 864--896 identify beta(F); lines 618--622 identify its simple
  objects. Lines 1035--1048 give the locally maximal criterion.
- The general Sigma-pure-injective decomposition and pp-chain criterion
  have the checked locators in the
  [Sigma-pure-injective cosilting note](2026-09-23-221848-sigma-pure-injective-cosilting-and-noetherian-hearts.md).
  No assertion that Sigma-pure-injective modules are endofinite is used.
  Locality of the endomorphism ring of an indecomposable pure-injective
  is recalled in Angeleri Hugel--Laking--Sentieri,
  [arXiv:2403.00475v1](https://arxiv.org/abs/2403.00475v1),
  `source/ALS_part_1_final.tex`, line 757.
- The universal-localization alternative does not supply an automatic
  replacement for this failed existence test. Marks--Stovicek,
  *Universal localisations via silting*,
  [arXiv:1605.04222v2](https://arxiv.org/abs/1605.04222v2),
  `source/arxiv-source.tex`, lines 510--518, use maps between countably
  generated projectives for general silting epimorphisms and explicitly
  distinguish them from universal localizations at finite projectives.
  Claim 141 addresses the latter. No reduction between the two is proved
  here.

## Canonical implications

This gives a finite-detection theorem for beta(F) under a condition on
the endomorphism ring of its canonical approximation. It also closes
one proposed existence test: the endomorphism ring at a proper locally
maximal torsion class is necessarily non-noetherian, independently of
the all-wide hypothesis. Proving it noetherian from general cosilting
approximation theory cannot work.

Generic extraction for a differently selected boundary, or control of
the non-noetherian approximation at this one using the actual conjectural
hypotheses, remains open. None of the eight full targets is resolved.
