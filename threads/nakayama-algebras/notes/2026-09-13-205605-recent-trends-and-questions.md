# Nakayama algebras: recent trends and questions

Date: 2026-09-13T20:56:05+09:00
Agent: Codex GPT-6

## Scope and starting point

This overview assumes familiarity with finite-dimensional algebras, projective
and injective resolutions, and basic derived-category terminology. The main
scope is basic connected algebras over an algebraically closed field `k`.
Modules are finite-dimensional right modules except where a source convention
is explicitly stated. The literature screen was made on 13 September 2026;
it is a selected map, not an exhaustive bibliography.

A Nakayama algebra has uniserial indecomposable modules: each has a unique
composition series. Its quiver is linear or cyclic, and projective lengths
form its Kupisch series. This makes individual modules explicit, but conditions
involving all resolutions, all complexes, or all algebras of a given rank can
still demand substantial structure. Recent work repeatedly turns such
conditions into combinatorial criteria, then asks for classifications and
enumerations. Those are three different levels of understanding.

The summaries below identify what the selected sources report and where to
read it. Only the theorem under “Checked prerequisite” is newly entered as
`proved/literature` in this thread. Other summaries are reading pointers, not
independent proof audits or blanket certification of each paper.

## 1. Auslander regularity and Gorenstein conditions

For a minimal injective coresolution `0 -> A -> I^0 -> I^1 -> ...`, the
Auslander condition requires `pd I^j <= j` for all `j >= 0`.
An algebra is Auslander regular when this condition holds and global dimension
is finite. Auslander–Gorenstein means the Auslander condition together with
finite self-injective dimensions on both sides. Here `r`-Gorenstein means the
initial inequalities for `0 <= j < r`; it does not mean merely that
self-injective dimension is at most `r`.

Dominant dimension measures the initial number of projective terms of that
injective coresolution. The higher Auslander and minimal Auslander–Gorenstein
conditions compare this number with global and self-injective dimension,
respectively. They should not be conflated with unrestricted Auslander
regularity.

Three complementary entry points are:

- Viktória Klász and René Marczinzik, *A survey on Auslander-Gorenstein
  algebras*, [arXiv:2508.19079v1](https://arxiv.org/abs/2508.19079v1), 2025.
  Read the Nakayama discussion in `source/main.tex`, lines 1272–1396.
  It links Ringel's homological permutation to the Coxeter permutation and
  ends with the explicit-enumeration question for the linear case.
- Viktória Klász, Markus Kleinau and René Marczinzik, *Classification of
  Auslander-Gorenstein monomial algebras: The acyclic case*,
  [arXiv:2604.02146v1](https://arxiv.org/abs/2604.02146v1), 2026.
  `source/mainnew.tex`, lines 224–294, defines the matrix conventions and
  states the linear Nakayama criterion: Auslander regularity is equivalent
  to a Bruhat factorisation `C_A = P U`, with `P` a permutation matrix and
  `U` upper triangular invertible, in the prescribed vertex order.
  This is a recognition theorem; it does not automatically count the algebras.
- Dawei Shen, *A Serre-type criterion for n-Gorenstein rings and its
  application to Nakayama algebras*,
  [arXiv:2607.17497v2](https://arxiv.org/abs/2607.17497v2), July 2026,
  revised 3 August. In `source/a-serre-type-criterion-for-gorenstein-rings.tex`,
  lines 1404–1408 give the reduction
  `A is r-Gorenstein iff A is 2-Gorenstein and ε(A) is (r-2)-Gorenstein`
  for `r >= 2`; lines 1486–1495 give the Auslander–Gorenstein version.
  Here `ε(A)` is the syzygy-filtered algebra: the opposite endomorphism
  algebra of the sum of projective covers of the base modules defining the
  filtration category. See lines 914–990 for its construction. The source
  uses left modules and specifies its Artin-algebra hypotheses at lines
  825–844; our connected split scope satisfies them.

The last paper is particularly relevant to the owner's observation: a
homological condition can be checked recursively on smaller combinatorial
objects. A useful next question is how that recursion organises entire
families, especially in the cyclic case.

Two existing results must be kept in view. The repository's
[linear enumeration theorem](../../linear-nakayama-enumeration/CLAIMS.md)
already gives an explicit functional equation and coefficient recurrence
(`proved/agent`), answering the survey's Problem 1.8.2 in the recorded split
scope. Shen also resolves the odd-Ext multiplicity conjecture; the
[dedicated thread](../../odd-ext-nakayama/CLAIMS.md) records the split statement
`dim_k Ext_A^i(S,A) <= 1` for odd `i >= 1` and simple `S`.
Neither is a fresh open target here.

## 2. Constructing cyclic algebras by reversing syzygy filtration

Emre Sen, Gordana Todorov and Shijie Zhu, *Defect Invariant Nakayama
Algebras*, [arXiv:2406.00254v1](https://arxiv.org/abs/2406.00254v1), 2024,
studies inverse images of the syzygy-filtration operation. The defect counts
indecomposable injectives which are not projective. Theorem A, in
`source/arxiv-source.tex`, lines 310–320, distinguishes a unique inverse
construction when defect is preserved from countably many possibilities when
the chosen total defect increases. The paper applies the construction to
dominant-dimension conditions and cluster-tilting objects.

Dawei Shen, *The resolution quiver of Nakayama algebras which are minimal
Auslander-Gorenstein*,
[arXiv:2511.14180v2](https://arxiv.org/abs/2511.14180v2), November 2025,
revised April 2026, gives resolution-quiver criteria with different odd and
even cases. Read `source/nakayama-algebra-which-is-auslander-gorenstein-small.tex`,
lines 218–278, including Theorems A and B and the left-module conventions.
The resolution quiver has simple modules as vertices and an arrow from `S`
to `τ soc P(S)`, using the paper's cyclic extension of the translation.

These papers suggest studying the inverse construction together with
invariants such as rank, defect and homological dimension. Any counting problem
must say whether cyclic rotations are identified and whether Loewy length or
self-injective dimension is bounded. Counting all cyclic Nakayama algebras of
fixed rank is infinite; the finite-global-dimension restriction is a different
problem.

## 3. Homological dimensions as combinatorial statistics

Viktória Klász, René Marczinzik, Anton Mellit, Martin Rubey and Christian
Stump, *On the global dimension of Nakayama algebras*,
[arXiv:2503.18415v1](https://arxiv.org/abs/2503.18415v1), 2025, connects
global dimension with Dyck-path statistics. Its linear equidistribution theorem
is recorded below. It also treats sincere cyclic algebras of finite global
dimension using a Dyck-path model and a bounce statistic; see
`source/arxiv-source.tex`, lines 98–112 and 205–220 for the scope and motivation.
“Sincere” here means every nonzero projective has every simple as a composition
factor.

Viktória Klász, René Marczinzik and Judith Marquardt, *Nakayama algebras of
small homological dimension and pattern avoiding permutations*,
[arXiv:2403.11359v1](https://arxiv.org/abs/2403.11359v1), 2024,
uses the Krattenthaler bijection. The source's theorem at `source/main.tex`,
lines 544–550, describes shod Dyck paths by avoidance of 132, 4321 and 4231.
The outlook at lines 648–661 asks for a higher-dimensional extension.

### Checked prerequisite

For fixed `n`, global dimension on connected basic linear Nakayama algebras
with `n` simples has the same distribution as height on Dyck paths of
semilength `n-1`. This is equidistribution over the two finite sets; it does
not assert equality under every conventional Dyck-path correspondence.

Source check: Klász–Marczinzik–Mellit–Rubey–Stump, version above,
`source/arxiv-source.tex`, theorem `thm:equidistributed`, lines 191–203;
the algebraically closed field convention and the quotient presentation are
at lines 144–148. The objects are connected, so the semilength is `n-1`.
This exact scope supports [claim 1](../CLAIMS.md).

## 4. Derived categories and higher structures

Didrik Fosse, Steffen Oppermann and Torkil Stai, *Non-piecewise hereditary
Nakayama algebras*, [arXiv:2310.08346v1](https://arxiv.org/abs/2310.08346v1),
2023 preprint, published in *Journal of Algebra* 660 (2024), 852–881,
studies general relations beyond quotients by a power of the radical.
An algebra is piecewise hereditary if its bounded derived category is
equivalent to that of a hereditary abelian category. Read `source/main.tex`,
lines 210–231: the paper develops obstruction patterns and identifies the
general classification question. This is a concrete reason that explicit
module categories need not make the derived-category problem routine.

Endre Sørmo Rundsveen, *A note on the m-extended module categories of
Nakayama algebras*, [arXiv:2601.14843v1](https://arxiv.org/abs/2601.14843v1),
2026, studies the subcategory `D^{[-(m-1),0]}(mod A)` of complexes whose
cohomology is concentrated in those degrees. Read
`source/Sections/1-0-Introduction.tex`, lines 1–75. It explains the connection
to longer silting complexes and gives a finite-type classification for the
displayed family of linear radical-power quotients. A Nakayama module category
being representation-finite does not itself settle finite type of these
larger categories.

Wei Xing, *ndZ-Cluster tilting Subcategories of d-Nakayama Algebras*,
[arXiv:2603.28236v2](https://arxiv.org/abs/2603.28236v2), 2026,
extends the higher Nakayama direction. The abstract in
`source/ndZ_CTHighNakAlg_0412.tex`, lines 131–139, distinguishes its
non-self-injective classification from necessary divisibility conditions and
a construction in the self-injective case. These higher Nakayama algebras
must be treated as a separate family. The scope distinction matters before
extracting a residual classification problem.

## Questions worth keeping visible

| Question | Provenance and present status | Useful first step |
|---|---|---|
| Classify `(n,m)`-shod and strong `(n,m)`-shod linear Nakayama algebras. | Explicit problem in Klász–Marczinzik–Marquardt, outlook, lines 653–659. No settlement identified in the initial screen; not certified universally open. | Fix the first cases beyond `(1,1)` and translate the condition into interval modules before seeking a pattern description. |
| Explicitly enumerate cyclic Nakayama algebras of finite global dimension with a fixed number of simples. | Explicit question in Klász–Marczinzik–Mellit–Rubey–Stump, lines 205–209. Follow-up citation coverage incomplete. | Separate sincere and nonsincere cases, and fix rotation versus labelled counting. |
| Explicitly enumerate the Auslander-regular cyclic subclass. | Suggested by the 2025 survey, lines 1392–1396; follow-up status not certified here. | Combine the filtration recursion with inverse constructions; first check overlap with existing classification formulas. |
| Determine when a linear Nakayama algebra with general relations is piecewise hereditary. | Explicit question in Fosse–Oppermann–Stai, lines 221–229. General current status needs further checking. | Compare known obstruction patterns with later results and with extended-module finite-type criteria. |
| Which useful joint statistics admit structural formulas: rank, global dimension, defect, and the Auslander condition? | Agent-proposed direction, with no novelty claim. | Compare the known Dyck-path and filtration models; avoid merely duplicating the existing linear enumeration. |
| How do arbitrary relations affect finite type of m-extended module categories? | Agent-proposed follow-up to Rundsveen's radical-power families; exact uncovered scope still needs checking. | Read the full classification and cyclic results before choosing a family beyond them. |

Here `(n,m)`-shod means every indecomposable `M` satisfies `pd M <= n` or
`id M <= m`. Strong `(n,m)`-shod additionally requires `gldim A <= n+m`.
These are questions about module homology, even when a combinatorial answer
is sought. As an initial reading order, the Auslander–Gorenstein survey and
Shen's July paper address the owner's example most directly; the shod outlook
offers a more bounded classification question. This is an editorial suggestion,
not an assigned research priority.

## Search coverage and source availability

The local catalog was checked first by title and keyword. All versioned TeX
sources used above are available under `references/items/arxiv/<id>/source/`.
The missing `2403.11359v1` source was fetched with
`uv run python tools/fetch_arxiv.py 2403.11359v1 --source-only`; the helper
updated and validated its catalog entry. No PDF extraction was needed.
Public arXiv records and focused web searches supplied current-version and
follow-up checks; only versions explicitly named above were read locally.

Forward-citation commands run on this date:

```text
uv run python tools/reference_citations.py 2403.11359 --timeout 15
uv run python tools/reference_citations.py 2503.18415 --timeout 15
uv run python tools/reference_citations.py 2310.08346 --timeout 15
```

For `2403.11359`, Semantic Scholar returned two citing works and OpenAlex
returned zero; both providers completed. The leads were the global-dimension
paper above and Dai–Fu–Qiu, *Symmetric statistics on rational Dyck paths*,
arXiv:2503.20155. The latter was not audited for the shod problem, so the
screen does not certify openness. For the other two queries Semantic Scholar
returned HTTP 429. OpenAlex failed exact-title resolution for `2503.18415`
and returned zero for `2310.08346`. Both combined checks were incomplete.
Focused searches did not supply a verified settlement of the listed questions;
that absence is not evidence of universal nonexistence.

## Canonical implications

The new thread owns this overview and its future general questions. Existing
linear enumeration and odd-Ext claims remain with their dedicated threads.
Claim 1 supplies a checked prerequisite for future enumeration work. The thread
index now links this overview; no new proof campaign has been started.
