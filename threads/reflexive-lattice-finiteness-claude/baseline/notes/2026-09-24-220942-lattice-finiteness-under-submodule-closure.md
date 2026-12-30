# Lattice finiteness under submodule closure

Date: 2026-09-24T22:09:42+09:00
Agent: /root
Status: proved/agent for the deductions; classical inputs checked below

## Scope and result

The owner authorizes investigating whether a finite-dimensional algebra A
can have infinitely many indecomposable reflexive modules while the full
categorical representative poset is a lattice. This note extends the
[module-category result](2026-09-24-210132-global-lattice-property.md)
and identifies a remaining obstruction in the dualizing case. It does
not resolve the unrestricted existence question or claim publication novelty.

Modules are finite-dimensional right modules over a finite-dimensional
k-algebra, with k an arbitrary field. Write E=ref A. As before, P(E)
consists of compatible full replete additive summand-closed representatives
inside E, ordered by inclusion, and includes infinite representatives.
Its least member L has finite additive type. Reflexivity and ref_fp use
the regular-module dual, with finite presentation on both sides.

**Theorem.** Suppose every torsionless right A-module is reflexive. Then

    P(ref A) is a lattice
      ⇔ ref A has finitely many indecomposable isomorphism classes.

The hypothesis is equivalently that ref A is closed under submodules,
or equivalently that it is closed under images of its morphisms. Here
L=proj A. In the finite case P(ref A) is the finite Boolean lattice on
the nonprojective indecomposable reflexive modules. In the infinite case
there are two categorical representatives with no meet and a directed
family of finite representatives with no join.

A sufficient homological condition is inj.dim(_A A)≤1. In particular,
this applies to every two-sided 1-Iwanaga–Gorenstein algebra. Finiteness
of ref A, rather than finiteness of mod A, is the conclusion.

## Classical inputs and source checks

Maurice Auslander and Sverre O. Smalø, *Preprojective modules over Artin
algebras*, Journal of Algebra 66 (1980), 61–122,
[DOI](https://doi.org/10.1016/0021-8693(80)90113-1).
The local published source is
`references/items/papers/benson-auslander-smalo-preprojective-modules-over-artin-algebras/original/preprojective-modules-over-Artin-algebras.pdf`.
The reusable text derivative is
`references/derived/text/auslander-smalo-preprojective-modules-over-artin-algebras.txt`.
The following statements and their hypotheses were checked against
rendered source pages, not only the extracted text:

1. Theorem 3.3, printed page 76, physical PDF page 16: a covariantly
   finite module subcategory has a preprojective partition; a
   contravariantly finite one has a preinjective partition.
2. Theorem 4.5, printed page 86, physical page 26: an additive
   subcategory closed under images is functorially finite in mod A
   exactly when it has both a finite cover and a finite cocover.
3. Proposition 5.11, printed page 97, physical page 37: if a module
   subcategory has a preprojective partition and infinitely many
   indecomposables, its preprojective indecomposables have unbounded
   composition length. Its proof uses the Harada–Sai lemma, displayed
   as Lemma 5.12 on the same page. No closure under images is assumed
   in Proposition 5.11.
4. Theorem 6.1, printed page 98, physical page 38, and Proposition 7.1,
   printed pages 100–101, physical pages 40–41: if a subcategory is
   closed under images and has both partitions, then in infinite type
   the subcategory add P_∞ is nonzero and has no minimal cover.
   In particular it has no finite cover.

A finite cover of X here is a finite collection of objects of X whose
finite sums surject onto every object of X; a finite cocover uses
embeddings into finite sums. Any finite cover contains an inclusion-minimal
cover after deleting redundant indecomposable labels. The terminology
“mod A is covariantly finite over X” in the source means that X is
covariantly finite in mod A in modern usage. The preprojective partitions
are relative to the subcategory, not merely the usual preprojective
component of mod A.

We also use Auslander–Reiten, *Homologically finite subcategories*,
Proposition 2.7 and its dual: deleting finitely many indecomposable
labels from a functorially finite module subcategory preserves functorial
finiteness. This was checked in the
[preceding note](2026-09-24-210132-global-lattice-property.md#classical-inputs-and-source-checks),
using preprint page 15; the text is
`references/derived/text/benson-auslander-reiten-homologically-finite-subcategories.txt`,
lines 491–499. The proof below only applies this deletion result in a
module category, where its hypotheses are exactly satisfied.

## Reduction for a dualizing reflexive completion

**Proposition.** Suppose E=ref A is a dualizing k-variety, equivalently
E is functorially finite in mod A. Then the following are equivalent:

1. P(E) is a lattice.
2. Every full replete additive summand-closed subcategory X⊆E is
   functorially finite in E.
3. Every such X is functorially finite in mod A.

When these hold, P(E) is the complete Boolean interval of all additive
summand-closed categories between its finite least representative L and E.

**Proof.** Dualizing supplies weak kernels, weak cokernels and both
kinds of almost split morphisms. The
[Booleanity theorem](2026-09-24-210132-global-lattice-property.md#consequence-for-coherent-completions-with-a-least-representative)
therefore says that (1) is equivalent to every U with L⊆U⊆E being
functorially finite in E.

Assume (1), and fix X⊆E. Set U=add(X∪L). The theorem makes U
functorially finite in E. Composition with E-approximations in mod A
shows U is functorially finite in mod A. Since L has finite additive
type, deleting finitely many indecomposable labels from U recovers X.
The classical deletion result gives (3). Restricting approximations to
objects of E gives (3)⇒(2). Conversely, (2) applies in particular to
all U containing L, so the Booleanity theorem gives (1). ∎

The equivalence between dualizing and ambient functorial finiteness is
the already proved
[module-subcategory criterion](2026-09-13-205415-dualizing-varieties-and-finite-presentation-recognition.md#when-a-module-subcategory-is-dualizing).
No extension-closure hypothesis is used in this reduction.

## Proof of the submodule-closure theorem

First observe the equivalence of its hypotheses. Every reflexive module
is torsionless. If all torsionless modules are reflexive, every submodule
of a reflexive module is reflexive, so images also remain reflexive.
Conversely, any torsionless M is the image of a map A^r→A^s: choose a
finite free surjection onto M and a torsionless embedding of M into a
finite free module. Thus closure under images already implies that M
is reflexive.

Under these hypotheses E is closed under images and A is both a finite
cover and a finite cocover of E. Every module is a quotient of a finite
free module, and every object of E embeds into one. Theorem 4.5 therefore
makes E functorially finite in mod A, hence dualizing. The
[submodule-closure minimum theorem](2026-09-24-103113-positive-minimum-classes-over-rings.md#submodule-closure-forces-a-least-representative)
identifies L=proj A.

If E has finite additive type, every subcategory between L and E is a
finite adjoining of L, hence is a representative. This gives the asserted
finite Boolean lattice.

Suppose instead E is infinite. By Theorem 3.3 it has preprojective and
preinjective partitions. By Theorem 6.1 and Proposition 7.1, the full
additive subcategory X=add P_∞⊆E is nonzero and has no finite cover.
It cannot be covariantly finite in mod A. Indeed, a left X-approximation
f:A→X₀ would make X₀ a finite cover: any surjection A^n→X with X∈X
would factor through f^n:A^n→X₀^n, forcing the resulting map X₀^n→X
to be surjective. This contradicts the absence of a finite cover.

Consequently condition (3) in the dualizing reduction fails, so P(E)
is not a lattice. This proves the equivalence. ∎

For the homological sufficient condition, the Auslander–Bridger
evaluation sequence gives

    0 → Ext¹_{Aᵒᵖ}(Tr M,A) → M → M**
      → Ext²_{Aᵒᵖ}(Tr M,A) → 0.

Torsionlessness kills the first term, and inj.dim(_A A)≤1 kills the
last. Thus M is reflexive. This is the same evaluation argument already
checked in the minimum theorem; no self-injective-dimension symmetry
is needed for this sufficient condition.

### Representatives witnessing the failure

Put U=add(X∪{A}), using the subcategory X above. If U were functorially
finite in E, transitivity and finite deletion would make X functorially
finite in mod A, a contradiction. Colouring the locally finite
irreducible-morphism graph of E as in the previous note produces
functorially finite C,D⊆E with

    L⊆U⊆C,D,          C∩D=U.

Both C and D are representatives, whereas U is not. Any meet would
equal their intersection, so the meet does not exist. The finite
representatives add(L∪F), where F ranges over finite sets of labels
in ind U, form a directed family with union U. A join would have to
lie between U and C∩D=U, and so cannot exist either.

This argument also constructs a missing-meet pair from any failure of
condition (3) in the dualizing reduction, without submodule closure.

## A further obstruction in the general dualizing case

**Corollary.** Suppose ref A is dualizing and P(ref A) is a lattice.
For every integer n there are only finitely many indecomposable
reflexive modules of composition length at most n.

**Proof.** Let X_n be the additive closure of all such indecomposables.
The reduction makes X_n covariantly finite in mod A. Theorem 3.3 supplies
a preprojective partition of X_n. If it had infinitely many indecomposables,
Proposition 5.11 would give indecomposables of unbounded length in X_n,
a contradiction. ∎

Therefore any infinite family of pairwise nonisomorphic reflexive
modules of a fixed bounded dimension obstructs the lattice property
whenever ref A is dualizing. No algebraically closed field assumption
is required. Over a finite field the resulting finiteness for each
dimension is automatic and supplies no additional obstruction.

## What remains unresolved

The exact remaining question in the dualizing case is whether an infinite
ref A can have every full additive summand-closed subcategory functorially
finite in mod A. The reduction is an equivalent-strength reformulation,
not a resolution. The bounded-length corollary only restricts possible
examples to finitely many indecomposables at each length.

The Auslander–Smalø infinite-type obstruction used above requires closure
under images. Dualizing alone does not supply that hypothesis. The
relative preprojective and preinjective partitions still exist, but the
nonempty P_∞ and no-finite-cover conclusions have not been established
here without image closure. They must not be transferred from mod A
to an arbitrary ref A without an additional argument.

Outside the dualizing setting there is an earlier obstruction to this
route: coherence and almost split morphisms are not automatic. The
recorded six-dimensional algebra
`k[x,y,z]/(x²,y²,yz,z²)` has a reflexive category without weak kernels.
Its representative poset is not determined in this investigation.

No finite-dimensional example with infinite ref A and a lattice P(ref A)
has been produced here. The earlier infinite bounded-complex example
remains valid for general Hom-finite categories, but its class has no
finite-dimensional algebra representative.

## Canonical implications

The global finite-type criterion extends from module-category completions
to finite-dimensional algebra classes admitting a realization with every
torsionless module reflexive. The dualizing reduction and bounded-length
obstruction narrow the remaining finite-dimensional question. The
unrestricted necessity of finite reflexive type remains unproved.
