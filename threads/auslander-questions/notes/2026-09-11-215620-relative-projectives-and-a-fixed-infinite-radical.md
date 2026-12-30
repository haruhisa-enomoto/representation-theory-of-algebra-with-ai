# Relative projectives and a fixed infinite radical

Date: 2026-09-11T21:56:20+09:00
Agent: /root

Evidence: proved/agent. AUS-036 remains unresolved. The criterion below
is an equivalent-strength reduction, not a finiteness proof.

Subsequent proofs establish
[functorial finiteness of both relative families](2026-09-12-002624-relative-families-are-functorially-finite.md)
and [compatible radical sequences with nonsplit telescopes](2026-09-12-005054-infinite-rigid-families-force-nonsplit-telescopes.md).
They resolve the covariance and compatible-sequence qualifications
of this earlier checkpoint, without proving radical vanishing.

Throughout, A is a finite-dimensional algebra over an arbitrary field k,
and modules are finite-dimensional left modules. Subcategories are full,
additive, and closed under isomorphisms and direct summands.

## Two finite modules detect the obstruction

For a subcategory R, write rad_R for its categorical radical and
rad_R^n for the ideal of finite sums of composites of n radical maps.
Write rad_R^∞(U,V)=∩_(n≥1) rad_R^n(U,V). These powers are taken inside
R, not inside mod A. For indecomposable endpoints, radical maps are
precisely the nonisomorphisms.

**Proposition.** Suppose R is contravariantly finite in mod A and
there are G,Q∈R such that every X∈R is an ordinary module quotient of
a finite sum of copies of G and an ordinary module submodule of a
finite sum of copies of Q. Then the following are equivalent:

1. R has only finitely many indecomposable isomorphism classes.
2. rad_R is nilpotent.
3. rad_R^∞(G,Q)=0.

No rigidity or extension closure is assumed in this proposition.
The epimorphisms and monomorphisms in its hypotheses need not be
admissible for any exact structure on R.

**Proof.** If R=add T for a finite module T, its radical is the ideal
induced by the Jacobson radical of the finite-dimensional algebra
End_A(T). That ideal is nilpotent. Thus (1) implies (2), and (2)
implies (3).

For clarity, (3) already implies (2) without using contravariant
finiteness. The descending chain rad_R^n(G,Q) lies in the finite-
dimensional space Hom_A(G,Q). If its intersection is zero, some term
rad_R^N(G,Q) is zero. Given f∈rad_R^N(X,Y), choose an epimorphism
p:G^a→X and a monomorphism i:Y→Q^b. Each matrix component of ifp
belongs to rad_R^N(G,Q), so ifp=0. Since p is epic and i is monic,
f=0. Hence rad_R^N=0 globally.

We prove (2) implies (1), recording where contravariant finiteness is
needed. Every indecomposable Y∈R admits a right almost split morphism
u_Y:E_Y→Y in R. Indeed, take an ambient right almost split map B→Y
(rad Y→Y if Y is projective), and compose it with a right
R-approximation E_Y→B. The composite is not a retraction; every
nonretraction X→Y with X∈R factors through it. Its components from
indecomposable summands of E_Y are radical maps.

Suppose rad_R^N=0. Starting with the finitely many indecomposable
summands of Q, repeatedly include the indecomposable summands of E_Y
for every module Y already reached, for N rounds. Only finitely many
isomorphism classes occur in this finite-depth construction.

If an indecomposable X∈R were outside these classes, every morphism
from X to a module reached before the final round would be a
nonretraction. Repeated right almost split factorization would put
every map X→Q into rad_R^N(X,Q), hence make it zero. This contradicts
the existence of a monomorphism X→Q^b. Consequently all indecomposable
objects occur in the finite construction. ∎

The proof also gives a concrete necessary feature of an infinite R:
there is one nonzero h:G→Q belonging to every rad_R^n(G,Q). It is
important that membership permits a finite sum of length-n composites.
It does not assert a single compatible infinite chain representing h.
Finite-dimensionality stabilizes these subspaces but does not force
the stable subspace to be zero.

## Application to AUS-036

Let C⊆mod A be functorially finite and extension-closed, and let
P=P(C) consist of its Ext-projective objects, so
Ext_A^1(P,C)=0. Then P is rigid and contravariantly finite. The
enough-relative-projectives theorem and the lifting proof of the
latter assertion are recalled, with exact sources, in the
[previous note](2026-09-11-213816-beilinson-rigid-approximations-and-unbounded-finite-counts.md#passage-to-relative-projectives).

Here are finite choices of G and Q satisfying the proposition.

Choose a left C-approximation a:A→C_0 and a relative projective
deflation d:G→C_0, with G∈P and kernel in C. Because A is an
ordinary projective module, a lifts to a map g:A→G with dg=a.
For any X∈P, an arbitrary map A→X factors through a and therefore
through g. Thus g is a left P-approximation of A. In particular an
ordinary epimorphism A^r→X factors through G^r, and the resulting
G^r→X is epic. This constructs a finite ordinary generator inside P.
It does not show that any of these epimorphisms splits.

Choose a right P-approximation q:Q→DA, where DA is the standard
finite injective cogenerator for left modules. Any ordinary embedding
X→(DA)^r with X∈P factors through q^r. The resulting X→Q^r is
monic, so Q is a finite ordinary cogenerator inside P.

**Corollary.** With these choices, the relative projective assertion
of AUS-036 for C is equivalent to

```
rad_P^∞(G,Q) = 0.
```

If the assertion fails, one nonzero map between these two fixed
finite rigid modules lies in every radical power inside P. Applying
the same argument to DC⊆mod A^op gives the dual criterion for the
relative injectives of C.

The construction does not establish covariant finiteness of P. A
left approximation of A alone is insufficient for that conclusion.
Nor does Ext_A^1(P,P)=0 presently give a proof that the displayed
infinite radical vanishes. Those are the gaps separating this
reduction from a resolution.

## Comparison with the checked radical criterion

Raziyeh Diyanatnezhad and Alireza Nasr-Isfahani, *The radical of
functorially finite subcategories*, arXiv:2207.04225v2 (21 December
2023), proves a related criterion for a functorially finite
subcategory containing A or DA. Its theorem labelled `main` is in
the local versioned TeX source
`references/items/arxiv/2207.04225v2/source/arxiv-source.tex`,
lines 412–444; the proof is at lines 445–471. The module conventions
are at lines 195–199. The source was fetched after a local catalog
lookup and identification of the exact arXiv version.

That theorem cannot be applied directly to P: neither full
functorial finiteness nor containment of A or DA has been established.
The proposition above instead uses contravariant finiteness together
with an ordinary generator and cogenerator, and tests one fixed Hom
space. Its proof is supplied here and is not attributed to that paper.
No claim of publication novelty is made.

The approximation-kernel description read in Kleiner's 1997 paper
does not by itself provide the missing vanishing: infinitely many
relative projectives can lead to infinitely many kernels outside C.
No bounded-support theorem for those kernels was established in this
investigation. The next proof question is whether the relative
Ext¹ condition rules out the fixed nonzero infinite-radical map
above, using the kernels of the right almost split maps. The current
argument supplies no such implication.

## Canonical implications

The fixed-Hom-space criterion is available over every field. AUS-036
remains open in the campaign, with no full resolution counted. The
two-layer theorem and the Beilinson obstruction remain unchanged.
No numerical computation or new data output supports this checkpoint.
