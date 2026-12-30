# What the faithful-tube reduction does not establish

Date: 2026-11-06T16:50:30+09:00
Agent: Codex

Status: source-scope check and an elementary constructing-agent example.
The example is not independently audited or owner-checked. Problem 12
remains unresolved. This note does not assert present-day openness of the
classification problem discussed below.

## 1. The missing classification

For a homogeneous tube T of a tame algebra A, passage to
B=A/ann_A(T) makes T faithful and preserves the tube. Inflation of a
controlled embedding into mod B supplies one into mod A. This is the
reduction in [the annihilator note](2026-11-06-131003-problem-12-annihilators.md).
It does not identify B, or make T standard.

The following sources do not supply the additional classification needed
to finish Problem 12 by applying the existing positive cases.

- Malicki and Skowroński, *Concealed generalized canonical algebras and
  standard stable tubes*, J. Math. Soc. Japan 59 (2007), 521–539,
  [DOI](https://doi.org/10.2969/jmsj/05920521), Theorem 1.1 and the paragraph
  following it, pp. 522–523: concealed generalized canonical algebras have
  the specified infinite family of faithful standard stable tubes. The
  converse is posed as a question, not proved. The reusable local text is
  `references/derived/text/malicki-skowronski-concealed-generalized-canonical.txt`,
  PDF pages 2–3. Lemmas 3.2–3.4 on p. 525 distinguish faithfulness,
  standardness, and the projective/injective dimension bounds.
- Malicki and Skowroński, *The structure and homological properties of
  generalized standard Auslander–Reiten components*,
  [arXiv:1802.02773v1](https://arxiv.org/abs/1802.02773v1), source
  `references/items/arxiv/1802.02773v1/source/arxiv-source.tex`, lines
  343–351: the structure of the faithful algebra of a generalized standard
  stable tube is explicitly still an open problem in this version. The
  multicoil statement at lines 305–311 starts with algebras possessing
  faithful families of standard tubes; it does not classify those starting
  algebras. Lines 730–731 give pd and id at most one for the modules in a
  faithful generalized standard tube, without a corresponding bound on
  the algebra's global dimension.

Even an algebra-level converse to the 2007 theorem would require care here:
our [generalized canonical construction](2026-11-06-142542-problem-12-generalized-canonical.md)
realizes the specified ordinary canonical tubes. Membership of an algebra
in that class alone would not identify an arbitrary chosen tube with one
of those tubes.

## 2. Faithfulness does not imply standardness, even in the tame case

Let k be algebraically closed and put

```text
A = k<x,y>/(x², xy, yx, y²).
```

This is a string algebra, hence tame. For λ in k× and n≥1 let
M_n(λ)=kⁿ⊕kⁿ, with row-vector actions

```text
X = [ 0  I_n ]       Y = [ 0  J_n(λ) ]
    [ 0   0  ]           [ 0     0    ].
```

Here J_n(λ) is one Jordan block. These are the primitive band modules
for the length-two cyclic word using x and the inverse of y, up to the
choice of parameter convention. They form a homogeneous stable tube.
This is a case of the standard string/band description used in
[the winding note](2026-11-06-143921-problem-12-band-control.md).

The elements 1,x,y form a basis of A. An element a+bx+cy acts as

```text
[ a I_n    b I_n + c J_n(λ) ]
[   0            a I_n     ].
```

For n≥2, the matrices I_n and J_n(λ) are linearly independent, so this
action is zero only when a=b=c=0. Thus M_2(λ) is faithful and the tube
is faithful. At n=1, in contrast, its annihilator is k(y−λx).

At the mouth M_1(λ), the actions satisfy Y=λX, and the commutant of X
consists exactly of matrices

```text
[ a  b ]
[ 0  a ].
```

Consequently End_A(M_1(λ)) is k[ε]/(ε²), not k. A standard homogeneous
stable tube has a brick at its mouth (equivalently, use the criterion in
the 2007 source, Lemma 3.3). This faithful homogeneous tube is therefore
not standard. Passing to its faithful quotient changes nothing, since
its common annihilator is already zero.

This is not a counterexample to Problem 12: the special biserial result
already supplies a controlled embedding for it. It shows why a
classification restricted to standard tubes could not by itself complete
the faithful-tube reduction.

## 3. Later-literature check and its limits

On the date above, `tools/reference_citations.py arxiv:1802.02773v1 --json`
completed both enabled provider queries: Semantic Scholar returned eight
records and OpenAlex seven; the merged output contained eight records.
One is an apparent duplicate of the 2019 cycle-finite-modules paper with
an OCR-damaged title. One record has an inconsistent 2005 year paired
with a 2020 DOI. These bibliographic fields were not treated as evidence.
Successful pagination does not establish exhaustive scholarly coverage.

The directly relevant later source read was Mousavand and Paquette,
*Hom-orthogonal modules and brick-Brauer-Thrall conjectures*,
[arXiv:2407.20877v2](https://arxiv.org/abs/2407.20877v2), source
`references/items/arxiv/2407.20877v2/source/arxiv-source.tex`, lines
709–752 and 825–852. Its proposition labelled `Prop:standard tubes`
constructs infinitely many stable bricks of one dimension from a
generalized standard stable tube. The tame-algebra corollary relates
standard stable components to families of orthogonal tubes and a rational
curve of stable modules. These are existence statements, not controlled
embeddings of L containing a prescribed whole tube. They do not close
the gap in section 1.

The other discovered papers concern cycle-finite modules, cycle-finite
algebras, or separating families of almost cyclic coherent components.
The publisher's 2026 abstract for Malicki's
[*A note on the representation dimension of cycle-finite algebras*](https://doi.org/10.1080/00927872.2026.2689542)
states torsionless-finiteness and a representation-dimension bound under
the cycle-finite hypothesis. The author's [2024 ICRA abstract](https://icra21.sjtu.edu.cn/ICRAAbstracts0706.pdf) for
*Characterizations of tame algebras with separating families of almost
cyclic coherent components* retains the separating-family setting; its
publisher full text was not accessible in this check. These leads do not
justify a universal faithful-tube classification. The other papers were
not subjected to a full theorem-by-theorem audit in this check.

## Canonical implications

The faithful-quotient reduction remains available, but neither standardness
nor an identification with the ordinary concealed generalized canonical
tubes follows from it. A universal argument still needs to construct the
controlled embedding for the remaining tubes, or to establish a reduction
that preserves the chosen tube and has the hypotheses required by an
existing construction. No new claim-catalog entry is needed: the example
is already inside the special biserial positive class, and the literature
check supplies a limitation rather than a new resolution.
