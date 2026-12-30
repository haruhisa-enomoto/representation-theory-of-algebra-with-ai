# Ext semisimplicity, socles, and representation type

Date: 2026-09-07T12:20:15+09:00
Agent: codex

Status: proved/agent. The results below give a finite test and substantial
restrictions for AUS-055; a structural classification of its algebras is
not claimed. Publication novelty is not certified.

## Source and conventions

Auslander–Reiten, *Representation theory of Artin algebras III. Almost split
sequences*, Communications in Algebra 3 (1975), 239–294,
[DOI](https://doi.org/10.1080/00927877508822046), ends with the question when
Ext¹_A(C,S) is semisimple under the contravariant endomorphism action, for
indecomposable C and simple S. The local AUS-F040 retyped copy has the
question on PDF p. 26. Its introduction, PDF p. 1, defines the underlined
endomorphism ring by quotienting out maps through projectives. Those maps
act trivially on Ext¹, so semisimplicity over that quotient and over
End_A(C)^op are equivalent. The source supplies hereditary finite-type and
radical-square-zero finite-type examples. Its question is an unnumbered
classification request, not a labelled conjecture.

Until a field is specified, A is an Artin algebra, modules are finite left
modules, J=rad A, and L is the least positive integer with J^L=0. Write
R_N=End_A(N) and r_N=rad R_N. Loewy length over an Artinian ring R is the
least n≥0 such that (rad R)^n kills the module; the zero module has length
zero. Write τ=DTr. Bars on Hom mean quotienting by maps through injectives.

## 1. Removing the injective quotient for a simple source

If S is simple and N is indecomposable noninjective, no nonzero map S→N
factors through an injective module. To prove this, decompose the finite
injective factor into indecomposable injectives I_i. A nonzero map S→I_i
identifies S with the simple essential socle of I_i. If I_i→N is nonzero
on this socle, its kernel is zero. This monomorphism splits because I_i
is injective, contradicting the assumptions on N. Each component of the
factorization is therefore zero.

Consequently overline Hom_A(S,N)=Hom_A(S,N). The same argument shows that
every endomorphism of N factoring through injectives kills soc N.

For an indecomposable injective I, every radical endomorphism kills soc I:
an endomorphism nonzero on its simple essential socle is a monomorphism
and therefore an automorphism. This includes nonsplit Artin algebras.

## 2. The exact socle criterion

For every integer b≥1, the following are equivalent:

1. (rad End_A(C)^op)^b Ext¹_A(C,S)=0 for all indecomposable C and simple S.
2. r_N^b soc N=0 for all indecomposable N.

For nonprojective C, Auslander–Reiten duality gives a natural isomorphism

`D Ext¹_A(C,S) ≅ overline Hom_A(S,τC) = Hom_A(S,τC)`.

The equivalence induced by τ identifies the projectively stable End(C)
with the injectively stable End(τC). Both are quotients of local Artin
rings by proper ideals. Such quotient maps carry radicals, and every
power of a radical, onto the corresponding quotient radicals. The
factorization ideals act trivially on the displayed modules. Duality
preserves the condition of annihilation by a given radical power.
Thus condition 1 for C is exactly that r_(τC)^b kill all Hom(S,τC).
The images of these maps generate soc(τC). Finally τ bijects nonprojective
indecomposables with noninjective indecomposables; projective C contribute
zero Ext and injective N satisfy condition 2 by §1.

Taking b=1 proves the useful reformulation:

`all Ext¹(C,S) are semisimple ⇔ r_N soc N=0 for every indecomposable N`.

No representation-type or field assumption was used.

## 3. Quantitative comparison with endomorphism Loewy lengths

Any endomorphism h killing soc N lowers the socle filtration by one step.
Indeed, if x∈soc^i N and a∈J^(i−1), then ax∈soc N, so ah(x)=h(ax)=0.
Hence h(x)∈soc^(i−1) N. Since soc^L N=N, any product of L such maps is zero.

If r_N^b soc N=0, apply this observation to elements of the ideal r_N^b:

`r_N^(bL)=0`.

Define extended-integer suprema

`e(A)=sup_N LL(End_A(N))`,

`b(A)=sup_(C,S) LL_(End_A(C)^op) Ext¹_A(C,S)`.

The first supremum ranges over indecomposable N; the second over
indecomposable C and simple S. Then, for every nonzero Artin algebra,

`b(A) ≤ e(A) ≤ L max(1,b(A))`.

The first inequality is immediate from the acting ring. The second follows
from §2 and the preceding bound when b(A) is finite; if it is infinite the
inequality is interpreted in the extended integers. The max handles the
semisimple case b(A)=0 and the indecomposable injectives.

In particular AUS-055's condition forces e(A)≤L. This is a bound on
Loewy length, not on the composition length of End(N) as a module over
itself; conflating those two invariants would not justify finite type
for arbitrary Artin algebras.

## 4. Consequence over algebraically closed fields

Let A be finite-dimensional over an algebraically closed field k. Then

`A is representation-finite ⇔ b(A)<∞`.

The forward implication uses the finite list of indecomposables and
simples. For the reverse implication, §3 gives uniformly bounded
endomorphism Loewy lengths. Here is the exact external ingredient which
rules this out in infinite type.

Bongartz, *Representation embeddings and the second Brauer–Thrall
conjecture*, [arXiv:1611.02017v5](https://arxiv.org/abs/1611.02017v5),
`arxiv-source.tex`, lines 754–769, gives a representation embedding
H=V⊗_(k[t])− into mod A, with V free of positive finite rank as a right
k[t]-module. Apply it to k[t]/(t^n). The image is indecomposable and the
endomorphism induced by multiplication by t has nilpotency index exactly
n, because V is free. This nilpotent endomorphism belongs to the radical
of the local endomorphism ring. Thus these ring Loewy lengths are
unbounded. The field convention is at source lines 54–66. This is also
the argument recorded in [bounded-endomorphism-rings:3](../../bounded-endomorphism-rings/CLAIMS.md#3-split-infinite-type-forces-radical-endomorphisms-of-unbounded-nilpotency-index).

Therefore, in infinite representation type, there is a *fixed simple S*
for which the End(C)^op-module Loewy lengths of Ext¹_A(C,S) are unbounded
as C ranges over the indecomposables. Otherwise the finitely many simple
isomorphism classes would each give a finite bound, contradicting b(A)=∞.
In particular AUS-055's semisimplicity condition forces finite type.

The same proof works for finite-dimensional k-split algebras over any
field, by Bongartz's explicit extension at lines 765–769. No statement
about arbitrary nonseparable Artin algebras is inferred here.

## 5. Finite type alone is insufficient

For every field k, take the five-dimensional bound quiver algebra

```text
       x
       ↺
       1 ──b──▶ 2,       x²=0.
```

Here paths are written in traversal order and modules are right modules,
so the representation arrows act in the displayed direction. Equivalently
use the opposite algebra for the left-module convention above. This
side choice does not weaken an algebra-existence counterexample.

Let R=k[x]/(x²), P=e_1A and C=(R,0), with x acting regularly at vertex 1.
The projective cover has kernel supported at vertex 2:

`0 → S_2² → P → C → 0`.

There are no maps P→S_2, so

`Ext¹_A(C,S_2) ≅ Hom_A(S_2²,S_2) ≅ k²`.

End_A(C)≅R, and multiplication by x lifts to P. On the kernel it is one
nonzero nilpotent Jordan block of size two (on the path basis b,xb).
The induced action on Ext is its dual, again nonzero and square-zero.
Thus Ext¹_A(C,S_2) has endomorphism-module Loewy length two. In particular
it is not semisimple. C is indecomposable and nonprojective.

For completeness, this algebra has exactly seven indecomposables over
every field. It is a string algebra. Up to inversion its strings are

`1_1, 1_2, x, b, xb, x^(-1)b, b^(-1)xb`.

There are no others: a visit to vertex 2 must terminate a string, since
its only incident arrow would otherwise cancel; at vertex 1 two loop
letters either cancel or violate x²=0. All strings have length at most
three, so there is no band. The string/band classification in
Butler–Ringel, *Auslander–Reiten sequences with few middle terms and
applications to string algebras*, Communications in Algebra 15 (1987),
145–179, [DOI](https://doi.org/10.1080/00927878708823416), unnumbered theorem
on p. 161 (Benson PDF p. 17), proves the assertion. The source theorem was
read in the existing derivative and checked against its page image.

The [QPA record](../../../results/auslander-questions/ext-semisimplicity-counterexample.md)
independently certifies the complete seven-module census over F_2,
τC≅P, dim Ext¹(C,S_2)=2, and a radical endomorphism of P acting nontrivially
on its socle. The all-field proof above does not depend on that finite run.

## 6. A finite criterion and a terminating membership procedure

Once A is representation-finite, let G=⊕N_i be a basic additive generator,
E=End_A(G), and e_i the idempotent for N_i. Let e be the sum of those e_i
whose corresponding N_i are simple. Then AUS-055 holds exactly when

`(e_i rad(E) e_i)(e_i E e)=0 for every i`.

Indeed e_i rad(E)e_i=rad End(N_i), while e_iEe is the direct sum of
Hom(S,N_i) over the simple summands S of G. Thus this is precisely §2's
socle test, using composition as multiplication in E.

Over an effectively presented algebraically closed field, membership can
also be decided without assuming finite type in advance. The effectiveness
assumption means arithmetic and polynomial solving/quantifier elimination
with the input coefficients are available; no algorithm on arbitrary
unencoded complex numbers is intended. Dovetail these two searches:

* Starting from the indecomposable projectives, construct irreducible
  successors by almost split sequences (for an indecomposable injective I,
  use the left almost split map I→I/soc I). Decompose and deduplicate all
  middle terms. If the finite queue closes, test every listed socle.
* For dimensions d=1,2,... decide existence of a representation ρ of A,
  a commuting matrix f and a vector v with f^d=0, Jv=0 and fv≠0, with ρ
  indecomposable. Indecomposability is the polynomial first-order condition
  that every commuting idempotent is 0 or 1. These are finite formulas over
  an algebraically closed field. A solution gives a negative witness by §2.

Queue closure in the first search is a completeness certificate. If M
were an indecomposable omitted from a closed finite list F containing the
projectives, every map N_i→M would factor through the chosen left almost
split map with middle term in add F. Iteration expresses maps P→M through
arbitrarily long products of radical morphisms between members of F.
The radical of End(⊕F) is nilpotent, so Hom(P,M)=0 for every projective P,
a contradiction. In finite type the queue necessarily closes.

If AUS-055 holds, §4 supplies finite type, so the first search terminates.
If it fails, §2 supplies an indecomposable N and a radical endomorphism
nonzero on soc N; such an endomorphism is nilpotent and gives a witness
in the second search. Hence the dovetailed procedure always terminates.
This is a proved algorithm, not an implemented general classifier or an
explicit list of bound quivers. The wider structural question remains.

## Literature boundary and audit

Internal ledger, claim and distinctive-text searches located no prior
AUS-055 resolution. The original question, stable-ring convention and
Bongartz input were read exactly. Focused web searches for semisimple
Ext/endomorphism actions and for Ext Loewy-length bounds found no
matching answer. The DOI-based forward-citation lookup for AR III
completed OpenAlex (463 retrieved rows, 454 merged records); Semantic
Scholar returned HTTP 429. Relevant titles were screened, not all 454
papers read. An earlier abbreviated-title query failed exact matching.
These limitations do not establish publication novelty or current openness.

Preserved citation commands:

```text
uv run python tools/reference_citations.py 'Representation theory of Artin algebras III' --json > data/auslander-questions/ext-semisimplicity/ar-iii-citations.json
uv run python tools/reference_citations.py doi:10.1080/00927877508822046 --json > data/auslander-questions/ext-semisimplicity/ar-iii-doi-citations.json
```

The authoring-agent audit checked the injective-factorization lemma,
radical powers under stable quotients, the zero-Ext and injective boundary
cases, the distinction between ring Loewy length and self-module length,
the fixed-simple quantifier, and the module side in the counterexample.
No independent or owner checking is asserted.

## Canonical implications

AUS-055 gains the exact Artin socle criterion, the representation-type
obstruction in split field scope, the finite criterion/decision procedure,
and the finite-type counterexample. Its structural classification stays
unresolved. The union records allocation 27 as partial progress, with no
additional full-resolution count. The semiprimary question AUS-067 was
released before allocation after the separate Zaks literature correction.
