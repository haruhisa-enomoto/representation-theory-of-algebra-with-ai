# A connected counterexample to the Strong Rickard conjecture

Date: 2026-09-27T11:02:05+09:00
Agent: /root
Status: proved/agent; independently audited by /root/homological_candidates
and /root/fresh_candidates; not owner-checked

## Statement and source

Fix any field k. There are connected, essentially small, Hom-finite,
idempotent-complete k-linear additive categories X and Y such that

```text
D(Mod-X) ≃ D(Mod-Y),
D^-(Mod-X) is not triangle equivalent to D^-(Mod-Y).
```

Here Mod-X denotes all contravariant additive functors from X to abelian
groups. The scalar endomorphisms give their values compatible k-vector-space
structures. Superscript minus means cohomologically bounded above. There are
no finite-support or finite-dimensionality restrictions on these modules.

This refutes the implication (0)=>(1) in Julia Sauter's formally labelled
Strong Rickard conjecture, Conjecture 6.21 of *Tilting Theory in exact
categories*, [arXiv:2208.06381v1](https://arxiv.org/abs/2208.06381v1).
The exact statement is in `source/Sauter-TiltExact.tex`, lines 1711--1725;
the all-module convention is at lines 690--704. The categories in the
conjecture are essentially small and idempotent complete; no finite additive
generator or uniform homological bound is assumed.

The example satisfies these hypotheses and, additionally, connectedness and
Hom-finiteness. It has countably many indecomposable isomorphism classes and
works over F_2 as well as every other field. It does not concern a pair of
individual finite-dimensional algebras and does not contradict Rickard's
theorem for rings. No refutation of Sauter's separate Rickard-Lemma conjecture
at lines 1728--1730 is asserted.

## The two categories

Let E be the k-linear category with objects the nonnegative integers, with

```text
E(i,i)=k,
E(i,i+1)=k alpha_i,
E(i,j)=0 otherwise,
alpha_(i+1) alpha_i=0.
```

Thus E is the ascending ray with every length-two path zero. Let C be the
free k-linear path category of the descending ray:

```text
0 <- 1 <- 2 <- 3 <- ... .
```

Explicitly, C(i,j)=k when j<=i and is zero otherwise; the distinguished
path basis elements compose to path basis elements.

Take Y to be the additive idempotent completion of E and X to be the
additive idempotent completion of C. Passing to either completion does not
change the corresponding category of all modules: an additive functor
extends over finite direct sums and sends a split idempotent to its image.
We therefore compute with E and C.

Both completions are essentially small and Hom-finite. The original vertex
objects have endomorphism ring k, are pairwise nonisomorphic, and form a
connected ray of nonzero morphisms. They remain a complete set of
indecomposable types after completion. Indeed, the endomorphism algebra of
any finite sum is finite-dimensional and triangular with diagonal matrix
blocks over k; its primitive projective types are those vertex summands.
In particular neither X nor Y has a finite additive generator.

## Finite resolutions of unbounded length over E

Write P_i=E(-,i) for the right representable and S_i for the module which is
k at i and zero at every other object. Then P_0=S_0. For i>0, P_i has values
k at i and i-1, with the identity as its contravariant arrow map, and zero
elsewhere. Consequently there is a nonsplit exact sequence

```text
0 -> S_(i-1) -> P_i -> S_i -> 0.
```

Splicing these sequences gives an exact projective resolution

```text
0 -> P_0 -> P_1 -> ... -> P_i -> S_i -> 0.        (1)
```

For example, the map P_(l-1)->P_l induced by alpha_(l-1) has image
S_(l-1) and kernel S_(l-2), with the evident boundary at l=1. This
checks exactness of (1) objectwise.

Yoneda gives Hom(P_l,S_j)=S_j(l). Applying Hom(-,S_j) to (1) therefore
yields, for every p>=0,

```text
Ext_E^p(S_i,S_j) = k   if 0<=j<=i and p=i-j,
                  0   otherwise.                         (2)
```

In particular pd S_i=i, certified by Ext_E^i(S_i,S_0)=k. Thus Mod-E
has infinite global dimension, witnessed by modules of arbitrarily large
finite projective dimension. This is an all-degree symbolic calculation,
not an extrapolation from finite computations.

## A compact tilting set identifies the unbounded derived categories

Use the cohomological convention H^q(Z[r])=H^(q+r)(Z). Put
T_i=S_i[-i] in D(Mod-E). Formula (2), including the vanishing of negative
Ext between modules, gives

```text
Hom(T_i,T_j[m]) = Ext_E^(i-j+m)(S_i,S_j)
               = k   if j<=i and m=0,
                 0   otherwise.                          (3)
```

These Hom dimensions identify the endomorphism category only after its
composition is checked. The connecting morphism
S_i->S_(i-1)[1] of the displayed short exact sequence gives
T_i->T_(i-1). Successive composites are nonzero: for i>j, dimension shifting
along (1) identifies their Yoneda product with the generator of
Ext_E^(i-j)(S_i,S_j). At the final degree-one step the connecting map from
Hom(S_j,S_j) is an isomorphism because Hom(P_(j+1),S_j)=0. Thus the unique
path from i to j represents a nonzero basis element for every j<=i.
The full k-linear category on the T_i is exactly C, including composition.

Each T_i is compact, since (1) is a finite resolution by finitely generated
representables. The set {T_i} generates D(Mod-E). Its thick closure contains
all S_i up to shifts and then all P_i by the short exact sequences above.
The P_i compactly generate the unbounded derived category, because

```text
Hom(P_i,Z[m]) = H^m(Z)(i)
```

detects every nonzero cohomology object.

Apply the tilting-set form of derived Morita theory: compact generators
with mutual derived Hom concentrated in degree zero identify the unbounded
derived category with the derived module category of their ordinary
endomorphism category. The precise literature input is Keller,
*On differential graded categories*,
[arXiv:math/0601185v5](https://arxiv.org/abs/math/0601185v5),
`source/arxiv-source.tex`, lines 1047--1062, theorem `thm:Rickard`.
Condition (3) of that theorem is exactly the compact-generation,
orthogonality and endomorphism-category package checked here.
Keller attributes this formulation to the 1994 derived Morita theorem at
lines 1064--1065. No uniform degree bound on the set of generators is
required for this unbounded equivalence.

We obtain

```text
D(Mod-X) ≃ D(Mod-C) ≃ D(Mod-E) ≃ D(Mod-Y).        (4)
```

The module side is correct: the associated representable functors are
Hom(T_i,-), contravariant in T_i. No unexplained passage to an opposite
category is used.

## All C-modules have projective dimension at most one

A right C-module V is an ascending-ray representation

```text
V_0 --f_0--> V_1 --f_1--> V_2 --> ...,
```

with arbitrary vector spaces. Write Q_i=C(-,i); its value at n is k for
n>=i and zero for n<i. There is an exact sequence

```text
0 -> direct_sum_(i>=0) Q_(i+1) tensor_k V_i
  -> direct_sum_(i>=0) Q_i tensor_k V_i -> V -> 0.           (5)
```

On the i-th source summand, the first map is the natural inclusion
Q_(i+1)->Q_i tensored with the identity on V_i, minus the map induced by
f_i into the (i+1)-st target summand. At vertex n the augmentation sends
x in V_i, i<=n, to f_(n-1)...f_i(x), using the identity for i=n.

At vertex n the left and middle terms are respectively
V_0 direct_sum ... direct_sum V_(n-1) and
V_0 direct_sum ... direct_sum V_n. The first map is injective: its
successive coordinates force the source coordinates to vanish in order.
Successive elimination identifies its cokernel with V_n via the displayed
augmentation. This proves exactness without any finite-dimensionality or
finite-support hypothesis on V.

Both terms in (5) are projective. Tensoring a representable over k with a
vector space gives a direct sum of copies of that representable, and
arbitrary direct sums of projectives are projective in this module category.
It follows that Mod-C, and hence Mod-X, is hereditary.

## Bounded-above equivalences have uniform cohomological bounds

Here is the obstruction to any bounded-above equivalence, independently
of the particular equivalence in (4).

**Lemma.** Let A and B be module categories over small additive categories.
Every triangle equivalence F:D^-(A)->D^-(B), with inverse G, admits
nonnegative integers a,b such that

```text
F(D_A^(<=0)) ⊆ D_B^(<=a),
G(D_B^(<=0)) ⊆ D_A^(<=b),
G(B)         ⊆ D_A^[−a,b].                               (6)
```

Indeed, if the first uniform bound failed, choose Z_j in D_A^(<=0) with
H^(q_j)(FZ_j) nonzero for q_j>j. Exactness of module coproducts ensures
that Z=direct_sum_j Z_j exists in D^-(A) and still has no positive
cohomology. Each Z_j is a retract of Z, so each FZ_j is a retract of FZ.
The object FZ would then have nonzero cohomology in unbounded positive
degrees, contradicting FZ in D^-(B). This proves the first bound. Applying
the same argument to G proves the second. Enlarging the bounds makes them
nonnegative.

For a B-module M, the second bound gives GM in D_A^(<=b). If
Z is in D_A^(<=-a-1), the first bound gives FZ in D_B^(<=-1), whence

```text
Hom(Z,GM)=Hom(FZ,M)=0.
```

Orthogonality in the standard t-structure on D^-(A) implies
GM in D_A^(>=-a). This proves (6).

**Consequence.** Finiteness of global dimension is invariant under such a
bounded-above equivalence. If A has global dimension d<infinity, finite
cohomology filtrations applied to the common window in (6) give

```text
Hom(GM,GN[q])=0 for q>d+a+b
```

for all B-modules M,N. To check the bound, the cohomology terms occur as
H^r(GM)[-r] and H^s(GN)[-s], with -a<=r,s<=b. Their shifted Hom is
an Ext group in degree q+r-s>=q-a-b>d. Repeated finite triangles yield
the asserted vanishing for the complexes themselves. Therefore
Ext_B^q(M,N)=0 uniformly above d+a+b, so B has finite global dimension.
The converse follows by exchanging A and B.

Apply this to A=Mod-X and B=Mod-Y. The first is hereditary by (5), whereas
Ext_Y^i(S_i,S_0)=k for every i by (2). If a bounded-above equivalence
existed, (6) would force all these groups to vanish for i>1+a+b.
This contradiction proves that no such equivalence exists. Together with
(4), it refutes Sauter's Strong Rickard conjecture.

## Source comparison and eligibility audit

The uniformity obstruction is consistent with the existing positive theorem
cited by Sauter. Asadollahi--Hafezi--Vahed,
*Derived equivalences of functor categories*,
[arXiv:1505.04522v1](https://arxiv.org/abs/1505.04522v1),
`source/arxiv-source.tex`, lines 467--472, impose condition (P3): the whole
set of tilting complexes is supported in one fixed finite degree interval.
Their unbounded/bounded-above comparison at lines 744--758 retains that
setup. Our T_i=S_i[-i] have nonzero cohomology in degree i, so no choice
of representatives can satisfy that uniform bound. The Strong Rickard
statement itself does not impose it.

Before allocating this target, the paper-conjecture settled index and
selection exclusions were checked, followed by repository searches for
Sauter, the arXiv identifier, Strong Rickard and Rickard-Lemma. Only
background citations to Sauter's exact-category definitions were found;
there was no prior resolution or exclusion of this target.

The official arXiv entry checked on September 27, 2026 lists v1 as the sole
version. The author's later online chapter,
[Tilting theory in exact categories](https://www.math.uni-bielefeld.de/~jsauter/Ch7-TiltingTheoryExactCats.pdf),
still prints the same Strong Rickard conjecture, renumbered 7.21.

The repository forward-citation command
`uv run python tools/reference_citations.py arxiv:2208.06381v1 --json`
completed on both Semantic Scholar and OpenAlex and returned five
deduplicated citing works. The following sources were screened:

- Zhu--Wei, *Wakamatsu-tilting subcategories in extriangulated categories*,
  arXiv:2503.00010v1: definition/background use of Sauter, no settlement.
- Hafezi--Nasr-Isfahani--Wei, *rICE-closed subcategories induced by the
  morphism category of projective modules*, arXiv:2410.17965v2:
  definition/background use, no settlement.
- Zhu--Wei, *A bijection between support tau-tilting subcategories and
  tau-cotorsion pairs in extriangulated categories*, arXiv:2403.03546v4:
  `source/arxiv-source.tex`, line 127 and bibliography at line 620,
  cite tilting definitions; no Strong Rickard discussion.
- Pan--Zhu, *Silting interval reduction and 0-Auslander extriangulated
  categories*, arXiv:2401.13513v3: `source/arxiv-source.tex`, lines
  370--403, concern definitions and reductions using Sauter's sections
  4--5, not the conjecture.
- Grevstad, *Higher Auslander--Solberg correspondence for exact categories*,
  DOI 10.1016/j.jpaa.2023.107603; arXiv:2207.05547v2:
  `source/exact_n-auslander-gorenstein.tex` contains no Sauter/Rickard
  discussion or corresponding settlement. The journal site returned HTTP
  403, so its exact published artifact was not inspected.

Focused current searches for the named conjecture and Sauter/Rickard found
no earlier settlement. This is a bounded literature audit, not a certificate
of publication novelty or universal coverage of all sources.

## Proof provenance and independent checks

The discovery agent /root/paper_candidates proposed the obstruction using
disjoint families of derived-equivalent finite Dynkin algebras. The lead
independently rederived the uniform-bound mechanism, simplified it by
applying the coproduct argument directly to the nonpositive aisle, and
constructed the connected E-based example above.

/root/homological_candidates independently checked the conjecture's exact
scope, both the original and connected constructions, module sides,
projective resolutions, Yoneda products, compact generation, and the
nonexistence of every bounded-above equivalence. Its verdict was that no
mathematical gap remained. /root/fresh_candidates independently checked the
connected construction with direct category conventions and supplied the
explicit arbitrary-module resolution (5). Both also checked the uniform
t-structure bounds. The lead read and reconciled both audits and directly
checked the Keller and Asadollahi--Hafezi--Vahed source passages.

The mathematical certificate is the explicit categories and all-degree proof
in this note. No finite QPA computation or data file is a dependency.
The result remains proved/agent, not proved/owner-checked.

## Canonical implications

- Homological-implications Claim 184 records the connected refutation and
  the uniform-bound obstruction.
- The Strong Rickard conjecture becomes ineligible for future resolution
  selection and is added to the settled-conjecture index.
- The September 27 free-pivot campaign has produced an exact refutation
  of a formally stated conjecture. Its mathematical objective is achieved.
- The classical conjecture equivalences and the finite-generator exact
  comparisons in Claims 178--180 are unchanged. This example has no finite
  additive generator, and no ordinary finite-dimensional-algebra homological
  conjecture is claimed resolved by it.
