# Tensor products with infinitely deloopable factors

Date: 2026-09-07T08:44:14+09:00
Agent: codex
Status: proved/agent; authoring-agent audit, not owner-checked

## Source question and answer

Ruoyu Guo, *Symmetry of Derived Delooping Level*, Algebras and
Representation Theory 28 (2025), 1125–1137, arXiv:2406.00253v2, asks
in the final Question, part (3), for an extension of his tensor-product
bound, specifically when the second module T is infinitely deloopable.
The source is `Submission_v3.tex`, lines 590–596, with the tensor
proposition at lines 528–559 and the terminology at lines 151–171.
This explicitly proposed infinite-delooping-factor case is the
twenty-third union allocation. Questions are eligible under the owner's
four-source mandate.

Here is a quantitative answer, for arbitrary finite-dimensional algebras
A and B over any field k and finite right modules M and T:

**Theorem.** If T is infinitely deloopable over B, then

`q-ddell_(A⊗_k B)(M⊗_k T) ≤ q-dell_A(M)`

for every integer q≥1. In particular,

`ddell_(A⊗_k B)(M⊗_k T) ≤ dell_A(M)`.

The theorem covers the source's simple modules and removes that
restriction. It uses no finite-global-dimension, monomial, serial,
self-injective, or Gorenstein assumption on either algebra. We also prove
a two-factor bound and a conditional algebra-level additivity statement.

This resolves the explicitly specified infinitely deloopable-factor
question. It does not assert general tensor additivity of ddell, settle
the derived-delooping finiteness conjecture, or quantify an unbounded
gap from opposite big finitistic dimension. Publication novelty is not
certified.

## Conventions and definitions

All modules in the delooping arguments are finitely generated right
modules. Tensor products are over k, with the external action
`(m⊗n)(a⊗b)=ma⊗nb`. Write Ω for the syzygy from a projective cover.
All projective stabilizations below are finite.

A stable retract of Y means a direct summand of Y⊕P for some projective
P. For d≥0 let Z_d(A) be the class of stable retracts of modules Ω^d X.
Thus Z_0(A)=mod-A; Z_d(A) contains projectives, is closed under finite
sums and direct summands, and is contained in Z_e(A) when d≥e.
An exact sequence of length d starting in U and followed by d projectives
places U in Z_d(A), by Schanuel's lemma. Minimality of that sequence
is not required.

The positive-degree delooping invariant is

`q-dell_A M = inf {a≥0 : Ω^a M ∈ Z_(a+q)(A)}`.

Once this condition holds at a, applying syzygies proves it at every
larger a. A module T is infinitely deloopable precisely when
T∈Z_d(B) for every d≥1. This is Guo's definition. At each depth we
use a separate finite witness; no compatible infinite coresolution is
assumed.

The derived invariant q-ddell_A M is the smallest m admitting an exact
sequence

`0 → C_l → ... → C_0 → M → 0`,

where l≤m and `(i+q)-dell_A C_i ≤ m−i` for 0≤i≤l. An empty set of
certificates has infimum infinity. Degree one is denoted ddell.
These definitions are also in Guo–Igusa, arXiv:2311.00661v2,
`GIrevise3.tex`, lines 266–310 and 731–748.

## Tensor products of deep syzygy summands

**Lemma.** For every d≥0,

`U∈Z_d(A), V∈Z_d(B)  ⇒  U⊗V∈Z_d(A⊗B)`.

**Proof.** The case d=0 is immediate. First take actual d-th syzygies
X and Y, allowing nonminimal projective sequences. There are exact
sequences

```text
0 → X → P⁰ → ... → P^(d−1) → X' → 0,
0 → Y → Q⁰ → ... → Q^(d−1) → Y' → 0.
```

Regard the complexes `P⁰→...→P^(d−1)→X'` and
`Q⁰→...→Q^(d−1)→Y'` as cochain complexes in degrees 0,...,d.
Their only cohomology is X and Y, respectively, in degree zero.
The total tensor complex therefore has only H⁰=X⊗Y, by the
Künneth formula over a field. In each degree j<d its term is

`⊕_(a+b=j) P^a⊗Q^b`,

which is projective over A⊗B. Taking the initial exact segment through
degree d−1, and its cokernel, gives a length-d projective sequence
starting in X⊗Y. Hence X⊗Y lies in Z_d(A⊗B).

Now let U be a direct summand of Ω^d X'⊕P and V a direct summand of
Ω^d Y'⊕Q. Each of these larger modules admits a sequence of the
displayed form: add a trivial projective sequence to the usual syzygy
sequence. Their tensor product lies in Z_d(A⊗B), by the preceding
argument. Tensoring the two split inclusions and retractions exhibits
U⊗V as a direct summand of that tensor product. This proves the lemma.
QED.

In particular, the external tensor product of two infinitely deloopable
modules is infinitely deloopable. The lemma does not claim that a tensor
product of syzygies is a direct summand of a syzygy of the tensor product
of their particular endpoints; its witnessing endpoint comes from the
total complex.

## A bound with two nonprojective factors

**Theorem.** Let q≥1 and m,n≥0. Suppose

```text
(n+q)-dell_A M ≤ m,
(m+q)-dell_B N ≤ n.
```

Then

`q-ddell_(A⊗B)(M⊗N) ≤ m+n`.

**Proof.** Put d=m+n+q. Propagate the two given witnesses to syzygy
stages m and n. They give

`Ω^m M∈Z_d(A)` and `Ω^n N∈Z_d(B)`.

Take truncated projective resolutions of M and N, placing Ω^m M
and Ω^n N in homological degrees m and n. When one of these integers
is zero, use the corresponding module alone in degree zero. Their
total tensor complex is an exact augmented sequence

`0 → C_(m+n) → ... → C_0 → M⊗N → 0`.

Every tensor summand of each C_i has, in each factor, either a
projective or the indicated terminal syzygy. Every such factor belongs
to Z_d. The lemma and closure under finite sums therefore give
C_i∈Z_d(A⊗B) for all i. Since i+q≤m+n+q=d, this implies

`(i+q)-dell C_i = 0 ≤ m+n−i`.

The total sequence is consequently a derived certificate of value m+n.
All terms are finite modules, and its length is exactly the permitted
m+n, including the length-zero boundary. QED.

The same proof works for any finite number of factors. If nonnegative
m_j are chosen and d=q+Σ_j m_j, it suffices that

`(d−m_j)-dell_(A_j) M_j ≤ m_j`

for every j. Then `q-ddell_(⊗ A_j)(⊗ M_j) ≤ Σ_j m_j`.

## The infinitely deloopable-factor answer

If q-dell_A M=m<∞ and T is infinitely deloopable, apply the theorem
with n=0. Its second hypothesis is `(m+q)-dell_B T=0`, which is
part of infinite deloopability. Thus

`q-ddell_(A⊗B)(M⊗T) ≤ m`.

When q-dell_A M is infinite the asserted inequality is automatic.
This proves the stated theorem in its full module and field scope.
For any one fixed finite m, only the single depth m+q of T is needed.

For comparison, Guo's earlier proposition assumes pd_B T=n and a
sufficiently deep delooping of Ω^m M. Our two-factor theorem also
recovers that case: the terminal syzygy of T is then projective and
belongs to every Z_d.

## Conditional additivity for algebras

Suppose now that A_1,...,A_t are split finite-dimensional k-algebras and
that finite integers m_j satisfy

`q-dell A_j = Findim A_j^op = m_j` for every q≥1.

Here the algebra-level delooping invariant is the supremum over finite
right simple modules, and Findim A_j^op measures arbitrary left
A_j-modules of finite projective dimension. Then for every q≥1,

`q-ddell(⊗_j A_j) = Findim((⊗_j A_j)^op) = Σ_j m_j`.

The upper bound follows by applying the finite-factor theorem to each
tuple of simples, since every simple of the tensor-product algebra is
an external tensor product of simples in the split scope.

For completeness the opposite big finitistic dimension has the required
lower bound even for arbitrary modules. For each j choose a left module
X_j of projective dimension m_j. Such a value is attained because the
finite supremum is an integer. Its minimal projective resolution gives

`Tor_(m_j)^(A_j)(A_j/rad A_j, X_j) ≠ 0`.

Projective covers and minimal resolutions exist for arbitrary modules
over an Artinian algebra. Tensoring the finitely long resolutions over
k, and applying the Künneth formula to Tor, gives a nonzero Tor group
in degree Σ_j m_j for ⊗_j X_j over ⊗_j A_j. Thus its projective
dimension is at least that sum (and the total projective resolution
also gives the reverse bound). Consequently the opposite Findim is at
least Σ_j m_j. The standard inequality

`Findim Γ^op ≤ ddell Γ ≤ q-ddell Γ`

completes the equalities. The first inequality is the source-checked
input in homological-implications Claim 41.

This extends Guo's tensor additivity corollary, whose second algebra
has finite global dimension, to any finite list satisfying the stated
uniform positive-degree hypothesis. That hypothesis is retained in
full: equality for degree one alone is not asserted to suffice.
This conditional corollary is not an additional campaign resolution.

## Literature and proof audit

The local source catalog and the owning ledgers, claims and settled-target
index were checked before allocation. Both versioned arXiv sources above
were already available through the repository helper. Public arXiv records
checked on this date retain v2 as current for each paper. Guo's
[author research page](https://sites.google.com/view/tony-guo/research)
confirms the publication identity. No matching resolution of the tensor
question was located in the scoped search.

The forward-citation query

```bash
uv run python tools/reference_citations.py 2406.00253v2 --json
```

completed OpenAlex with one record: Guo, *Homological invariants of left
and right serial quiver algebras*, DOI 10.1090/conm/845/16955. Its local
arXiv:2506.02307v2 source was screened for tensor and infinite-delooping
results; it contains no tensor-product result answering this question.
Semantic Scholar returned HTTP 500. Hence the overall forward-citation
audit is incomplete. Focused public searches found no matching result;
they do not certify publication novelty.

The authoring-agent proof audit checks finite witnesses at each depth,
stable versus actual retracts, the trivial projective sequences,
the first d projective terms of the cochain tensor complex, both
length-zero cases, and every degree inequality in the derived certificate.
The algebra corollary separately checks the split-simple hypothesis and
the arbitrary-module scope of opposite Findim. No independent or owner
proof check is claimed. The proof uses no numerical computation.

## Canonical implications

- The explicitly specified infinitely deloopable-factor part of Guo's
  final tensor question is answered over every field and for arbitrary
  finite modules by the stronger positive-degree bound above.
- The two-factor inequality is a reusable homological bound; the
  algebra additivity consequence retains its uniform degree hypothesis.
- General tensor additivity, an unbounded ddell–Findim gap, and the
  derived-delooping finiteness conjecture remain open here. An upper
  bound for tensor powers of the previous gap-one example supplies no
  matching lower bound for ddell.
- The union has twenty-three allocations and eighteen resolutions at
  their explicitly selected scopes: eleven positive and seven negative.
  Kalck's FDA23-045 remains open at its recorded boundary.
