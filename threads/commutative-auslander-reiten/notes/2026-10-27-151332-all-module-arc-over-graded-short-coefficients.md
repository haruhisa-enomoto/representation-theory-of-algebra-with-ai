# ARC for all modules over graded extensions of short coefficient rings

Date: 2026-10-27 15:13:32 JST
Agent: /root; the Huneke--Şega--Vraciu source check was made by
/root/structural_route. Status: proved/agent, using the identified
proved/literature input below; not independently audited or owner-checked.

## The all-module reduction

Let B be a finite-dimensional commutative local k-algebra with residue
field k and m_B^3=0. Let R be a finite B-free nonnegatively graded
commutative algebra with R_0=B. Suppose its fiber G=R/m_B R is
Gorenstein. Then

    R satisfies ARC if and only if G satisfies ARC.          (1)

This concerns every finite R-module, without a B-freeness assumption.
There is no Gorenstein assumption on B or R. In particular R may be
non-Gorenstein. The dimension of B and the size of a module are
unrestricted.

More generally, the proof works for any such B satisfying the following
eventual freeness property after extension to an algebraic closure K:

    Ext_(B_K)^{>>0}(X,X)=0 and Ext_(B_K)^{>0}(X,B_K)=0
       imply X is B_K-free.                               (2)

The short-ring hypothesis gives (2) without additional assumptions.
We do not replace it silently by ARC for B: ordinary ARC only assumes
vanishing in every positive self-Ext degree and is not the eventual
vanishing property needed in this proof.

## Relative Frobenius comparison

The Gorenstein fiber is a Frobenius k-algebra. Choose a functional
lambda_0:G->k for which the pairing (a,b)->lambda_0(ab) is
nondegenerate, and lift it to a B-linear functional lambda:R->B
using a B-basis of R. The map

    R -> Hom_B(R,B),    r |-> (s |-> lambda(rs))

is R-linear and reduces to the Frobenius isomorphism over k. Both
sides are finite free B-modules of the same rank, so Nakayama's
lemma, or the unit determinant of the representing matrix, makes
it an isomorphism. Thus R/B is relative Frobenius.

For every finite R-module M, including modules not free over B,

    Ext_R^i(M,R)=Ext_B^i(M,B) for all i>=0.                 (3)

Indeed an R-free resolution is also a B-free resolution, and
coinduction adjunction identifies its Hom complex into
Hom_B(R,B) with its B-Hom complex into B. The isomorphism need not
preserve the chosen internal degree without a shift; only ordinary
Ext is used in (3).

## Forcing coefficient freeness

Suppose Ext_R^i(M,M direct_sum R)=0 for every i>0. Extend scalars to
an algebraic closure K. The resulting module M_K is rigid and so
admits a grading compatible with R_K, by the already checked
Amiot--Oppermann theorem. Apply
[eventual Ext descent](2026-10-27-151045-eventual-ext-descent-without-coefficient-freeness.md)
to obtain

    Ext_(B_K)^{>>0}(M_K,M_K)=0.

Equation (3) also gives Ext_(B_K)^{>0}(M_K,B_K)=0. Since
m_(B_K)^3=0, the primary theorem verified below forces M_K to be
B_K-free. Freeness descends here by an elementary finite local
argument: lift a basis of M/m_B M to a surjection B^t->M. After
tensoring with K it is a surjection between free B_K-modules of
the same rank and is an isomorphism. Faithfulness of K/k kills
the original kernel. Thus M is B-free.

Now apply the established
[graded flat fiber descent](2026-10-27-144638-graded-flat-descent-of-arc.md)
for ordinary B-free rigid modules. The fiber V=M/m_B M satisfies
Ext_G^{>0}(V,V direct_sum G)=0. If G satisfies ARC, it is free,
and Nakayama plus the equality of B-ranks makes M free over R.
This proves the forward implication from ARC_G to ARC_R in (1).

Conversely every ARC witness over G lifts through the successive
small coefficient extensions to a B-free R-module: Ext_G^2(V,V)=0
removes the action-lifting obstruction, and the finite coefficient
filtration preserves both positive Ext vanishings. This is the
converse already proved in the cited fiber-descent note. Its
lift cannot be free if its fiber is nonfree. Hence ARC_R implies
ARC_G, proving (1).

No assertion that ARC ascends along k->K is used. K serves only
to obtain a grading and coefficient freeness; the fiber ARC
assumption is applied over the original field k.

## Exact literature input

Craig Huneke, Liana M. Şega and Adela N. Vraciu, *Vanishing of Ext
and Tor over some Cohen--Macaulay local rings*, Illinois Journal
of Mathematics 48 (2004), no. 1, 295--317, Theorem 4.1(1), prove:
if (B,m) is commutative Artinian local with m^3=0, and X is finite,
vanishing of Ext_B^i(X,X direct_sum B) for any four consecutive
integers i>=2 implies that X is free. Thus eventual vanishing of
both types of Ext suffices, and in particular implies (2).

This theorem has no coefficient-field, grading or Gorenstein
hypothesis; it includes mixed characteristic. The Gorenstein
assumption belongs to its separate part (2), which is not used.
The present extension theorem still assumes split finite-dimensional
k-algebras because its grading and field-descent argument does.

The primary source checked by /root/structural_route is
[arXiv:1409.1141v1](https://arxiv.org/abs/1409.1141v1), whose title
omits the word “some”; the 2014 arXiv date is not the publication
date. The published DOI is
[10.1215/ijm/1258136185](https://doi.org/10.1215/ijm/1258136185).
In `references/items/arxiv/1409.1141v1/source/arxiv-source.tex`,
lines 145--151 repeat the precise theorem in the introduction,
281--283 give the commutative local and finite-module conventions,
1112--1119 state Theorem 4.1, and 1225--1229 prove part (1).
The TeX fixes the formula and hypotheses without dependence on
PDF extraction glyphs. This is source verification, not an
independent audit of the published proof.

The local catalog first located the published PDF and its existing
derivative `references/derived/text/huneke-sega-vraciu-vanishing-ext-tor.txt`.
The versioned source was then acquired using

    uv run python tools/fetch_arxiv.py 1409.1141v1 --source-only

The original `original/source.tex.gz` has 19196 bytes and SHA256
`e3451573378e9fec746ff16678ca8145699d9f009f901a1648a36542780d776c`.
Acquisition metadata and originals remain in the ignored reference
collection. No computation data file is needed for this theorem.

## Canonical implications

Take B to be the eight-dimensional Jørgensen--Şega coefficient
ring and G=G_12. The existing project theorem for split commutative
Artinian Gorenstein rings with fourth radical power zero gives
ARC_G, at its inherited proved/agent status:
[classical-conjecture-campaign:85](../../classical-conjecture-campaign/CLAIMS.md).
Consequently B tensor_k G_12 satisfies ARC for every finite
module, including arbitrary nonfree coefficient restrictions and
all mixtures of free and nonfree coefficient summands.

More generally every R with the stated grading, coefficient
radical cube zero and a Gorenstein fiber satisfying ARC is closed
as a counterexample construction. This is stronger than the
earlier exclusion restricted to B-free modules. It does not
exclude arbitrary nongraded flat ring couplings, larger coefficient
Loewy length without property (2), or non-Frobenius fibers. No
counterexample or universal proof of commutative Artinian ARC follows.
