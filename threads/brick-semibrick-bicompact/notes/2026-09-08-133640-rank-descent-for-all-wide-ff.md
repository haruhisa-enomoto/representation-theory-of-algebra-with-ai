# Rank descent under the all-wide approximation hypothesis

Date: 2026-09-08T13:36:40+09:00
Agent: codex
Status: proved/agent

## Result

Let A be a finite-dimensional algebra over an algebraically closed
field, and assume P(A): every wide subcategory of mod A is
functorially finite. For a wide subcategory W, let r(W) be its number
of simple isomorphism classes. Then

    W properly contained in V  implies  r(W)<r(V).

In particular every chain of strict wide inclusions has at most
r(mod A) steps. This is a height bound, not finiteness of the wide
subcategory poset.

If the Angeleri Hügel–Sentieri converse has a counterexample, it has
one A for which both of the following hold:

1. Every proper quotient algebra is brick-finite.
2. Every proper wide subcategory is a finite module category whose
   algebra model is brick-finite.

The second minimality condition uses the number of simples. It is
unaffected by the possibility that the finite algebra model of a wide
subcategory has dimension larger than dim A.

## The full-size left-finite semibrick fact

For a finite-dimensional algebra Gamma with n simple modules, a
left-finite semibrick has at most n members. If it has n members,
it is the semibrick of all ordinary simple Gamma-modules.

Indeed, the left-finite semibrick is the positive part X^+ of a
two-term simple-minded collection X. Such a collection has n members.
If all n are positive, its negative part is empty and its associated
torsion-free class is zero. Thus its torsion class is mod Gamma and
its positive semibrick is the ordinary simple semibrick.

Checked source: Sota Asai, *Mutations of simple-minded collections
revisited*, arXiv:2606.15537v1,
`source/mutation_smc2_arXiv1.tex`, lines 1935–1983. The positive-part
bijection is Proposition `Prop_sbrick`, citing *Semibricks*, Theorem
3.3; the all-positive assertion is Lemma `Lem_X^+=X`. These facts do
not assume the conjecture subsequently stated at lines 2014–2028.

## Strict wide inclusion drops rank

By P(A), every wide V is equivalent to mod Gamma for a finite-
dimensional Gamma. The inheritance part of Claim 92 shows P(Gamma).
Given a wide subcategory W of V, Claim 97 applied to Gamma makes its
simple semibrick S left finite inside mod Gamma.

The preceding fact gives

    r(W)=|S|<=r(V).

If equality holds, S consists of all simples of V. Since W is their
extension closure inside V, W=V. This proves the strict inequality.
The zero category has rank zero, so a chain can have at most
r(mod A) strict inclusions.

This uses the global P hypothesis twice: to obtain finite module
models and to obtain left finiteness of semibricks inside them.
It does not assert that an arbitrary individual functorially finite
wide category is left finite, or that rank is strictly monotone among
all wide subcategories without P(A).

## Simultaneous quotient and wide minimality

Suppose a counterexample exists. Choose one over an algebraically
closed field with the least possible number n of simple modules.
Replace it by a basic Morita-equivalent algebra. Among basic
counterexamples of rank n choose one of least algebra dimension,
and call it A.

For a proper quotient A/I, Claim 92 gives P(A/I). If A/I were
brick-infinite, its rank is at most n. Rank minimality rules out a
smaller rank; at equal rank its smaller algebra dimension contradicts
the second choice. Hence every proper quotient is brick-finite.

For a nonzero proper wide subcategory W, choose its finite basic
algebra model Gamma. It inherits P(Gamma), and the strict-rank
result gives r(Gamma)<n. If Gamma were brick-infinite, it would be
a counterexample of smaller rank. Therefore Gamma is brick-finite.
The zero category satisfies the assertion trivially.

Equivalence and full inclusion preserve bricks and their isomorphism
classes. Thus every proper W has finitely many bricks and, consequently,
finitely many wide subcategories: each is determined by a semibrick
chosen from that finite brick set. No representation-finiteness of
Gamma is asserted.

## Canonical implications

The earlier quotient reduction did not give algebra-dimension descent
through finite wide-category models. Rank minimality supplies a descent
for those models while retaining quotient minimality. In this stronger
minimal counterexample every proper wide category is brick-finite,
and all chains of wide inclusions have bounded length.

Infinitely many distinct wide subcategories of the same rank are still
possible under the proved constraints. In particular, the height bound
does not bound the number of homogeneous categories Filt(B), and it
does not exclude infinitely many pairwise incomparable ones. Proving
that such a minimal counterexample cannot exist remains the missing
step. No conjecture has been resolved by this reduction. No computation
or data files were used.
