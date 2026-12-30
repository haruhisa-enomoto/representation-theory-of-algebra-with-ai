# Full embeddings for cycle-finite homogeneous tubes

Date: 2026-11-06T18:05:29+09:00
Agent: Codex

Status: proved/agent, using the precise literature inputs in section 6.
Not independently audited or owner-checked; no historical novelty claim.
This extends the positive scope of Problem 12 and isolates external short
cycles in its remaining cases. It does not resolve the general problem.

## 1. Statements and conventions

Let A be finite dimensional over an algebraically closed field k, let T
be a homogeneous stable tube, let M_n denote its quasi-length-n module,
and put I=ann_A(T), B=A/I. Use right modules. The tube is also a faithful
homogeneous tube in mod B.

Either of the following hypotheses suffices for a k-linear fully faithful
exact embedding F:mod K(2)→mod A containing the whole tube:

1. T is generalized standard in mod B, and B is derived equivalent to
   a canonical algebra, equivalently Dᵇ(mod B)≃Dᵇ(coh X) for a weighted
   projective line X.
2. T has no external short cycle in mod B.

An external short cycle means two nonzero maps M→Y→M, where M belongs
to T, Y is indecomposable outside T, and both maps are nonisomorphisms.
There is no requirement that their composite be nonzero. Generalized
standardness means rad_B^∞(U,V)=0 for all U,V in T.

In either case,

```text
ann_A(M_n) = I                     for every n≥2.
```

The restriction F|L has zero control class. Tameness of A is unnecessary
for these assertions.

In particular, these conclusions hold if T is cycle-finite: every cycle
of nonzero nonisomorphisms between indecomposables which passes through
a module of T has all its maps outside the infinite radical. Hence
Problem 12 holds for every homogeneous tube of every cycle-finite algebra.

The two criteria above apply to the faithful quotient B. Absence of
external short cycles already in mod A is sufficient, but is not required.

## 2. Passage to the faithful quotient

Section 4 of the [annihilator note](2026-11-06-131003-problem-12-annihilators.md)
proves that the tube and its almost split sequences persist in mod B,
that B is connected, and that full exact embeddings into mod B inflate
to full exact embeddings into mod A. Thus it is enough to prove the
claims when I=0.

We can pass to a basic algebra throughout. Morita equivalences preserve
the categorical hypotheses, full exact embeddings, and faithfulness of
modules and families. Returning from the quotient, faithfulness of M_2
over B is exactly the asserted annihilator equality over A.

## 3. Faithful generalized standard tubes in a derived canonical algebra

Assume now that T is faithful and generalized standard over B and that
Dᵇ(mod B)≃Dᵇ(coh X). In particular B has finite global dimension.
We first show that the modules in T are periodic for derived
Auslander–Reiten translation, not just for module translation.

For any M in T,

```text
Hom_B(M,B)=0.
```

Indeed, faithfulness of the family gives a finite direct sum N of tube
modules with ann_B(N)=0: the intersections of their annihilators stabilize
in the finite-dimensional vector space B. If n_1,…,n_d is a k-basis of N,
the map b↦(n_1b,…,n_db) embeds the right regular module B into N^d.
Every map M→P to an indecomposable projective belongs to rad_B^∞,
because M and P are in distinct Auslander–Reiten components. The latter
fact follows from the usual generation of rad^r/rad^(r+1) by composites
of r irreducible maps: a nonzero such class would give a path connecting
the components. Consequently the composite of a map M→B with B→N^d
has every component in rad_B^∞ between tube modules. These components
are zero by generalized standardness. The embedding B→N^d then gives
the desired vanishing.

A faithful generalized standard stable tube has pd_B M≤1 for every
M in it, by the source specified in section 6. Apply derived Nakayama
ν=D_k RHom_B(−,B) to a length-one projective resolution of M. Its only
possible cohomology is D_k Ext¹_B(M,B) in degree −1 and
D_k Hom_B(M,B) in degree zero. The latter vanishes. Hence

```text
τ_D M = νM[−1] ≅ D_k Ext¹_B(M,B) ≅ τ_B M ≅ M.
```

The middle identification is the usual transpose calculation from a
minimal projective presentation. This explains why derived translation
agrees with module translation here; no such agreement is assumed for
arbitrary modules.

Let E be the image of the mouth M_1 under a derived equivalence to
Dᵇ(coh X). Since coh X is hereditary, E is an indecomposable sheaf
shift. It satisfies τE≅E, and End(E)=k: the mouth of a generalized
standard homogeneous tube is a brick.

If deg(ω_X)≠0, an indecomposable vector bundle cannot satisfy τE≅E,
because τ changes its slope by deg(ω_X). Thus E is a shifted finite-length
sheaf. Its support must be an ordinary point: in a tube of rank p>1,
τ changes the simple top of every indecomposable, so none is τ-fixed.
An indecomposable at an ordinary point has endomorphism dimension equal
to its length, so End(E)=k forces length one.

If deg(ω_X)=0, X is tubular. The two derived autoequivalences σ and ρ
from the cited tubular-mutation construction act on slopes by

```text
σ: q ↦ q+1,                  ρ: q ↦ q/(1+q).
```

Their matrices generate SL₂(Z), so a word in σ,ρ and their inverses
can send the rational slope of E to infinity. More explicitly, their
elementary matrices send its nonzero degree-rank pair to one with rank
zero. The resulting indecomposable is a shifted finite-length sheaf.
Derived autoequivalences commute with the Serre functor and therefore
with τ; τ-periodicity and the endomorphism ring are unchanged. As above,
the resulting sheaf is an ordinary simple. A final common shift removes
the remaining degree.

We have obtained a k-linear derived equivalence

```text
G: Dᵇ(mod B) → Dᵇ(coh X),       G(M_1)=S_x
```

for an ordinary point x. Let U=G(B). It is a tilting complex with
End(U)≅B. Its tilting equivalence Φ=RHom(U,−) takes S_x to M_1,
concentrated in degree zero. Claim 9, in its
[tilting-complex form](2026-11-06-175016-problem-12-tilting-complexes.md),
now gives a full exact Kronecker embedding containing the ordinary
tube through S_x. Its image is the whole tube T through M_1, and it
preserves quasi-length.

The same claim writes U=V⊕Z, with V an unshifted bundle and Z a sum
of shifted finite-length sheaves, and gives ann_B(M_n)=BeB for n≥2,
where e projects onto Z. Since M_1 embeds into M_2 and the tube is
faithful, its common annihilator is BeB=0. Thus Z=0 and every M_n
with n≥2 is faithful.

This proves criterion 1. It also shows that a derived canonical algebra
with a faithful generalized standard homogeneous tube is the endomorphism
algebra of a tilting bundle for a presentation in which that particular
tube is ordinary. The construction does not merely identify some other
separating family of tubes.

## 4. External short cycles and cycle-finite tubes

Suppose T has no external short cycle in mod B. Faithfulness makes T
sincere. In fact its mouth is sincere: the almost split sequences give
dim M_n=n·dim M_1, so all its modules have the same support, and a
missing primitive idempotent would annihilate the whole tube.

Skowroński's Corollary 1.7, checked in section 6, now says that T is
a faithful standard stable tube and B is concealed canonical. Such an
algebra is the endomorphism algebra of a tilting bundle on a weighted
projective line, so criterion 1 applies. This proves criterion 2.

If T is cycle-finite in mod A, it has no external short cycle there.
Indeed both maps in an external short cycle join distinct components
and hence lie in the infinite radical. This contradicts cycle-finiteness.
An external short cycle in mod B would inflate to exactly such a cycle
in mod A: inflation is full, preserves indecomposability, and the tube
remains a whole component in both categories. Therefore criterion 2
applies. This proves the cycle-finite assertion without requiring the
ambient algebra to be cycle-finite.

## 5. Consequence for the remaining Problem 12 search

A counterexample to Problem 12 must have an external short cycle in
the module category of its faithful quotient B. If that tube is generalized
standard, B must also lie outside the derived canonical class.

This is a restriction on possible counterexamples, not a proof that the
remaining cases fail. External short cycles occur in positive cases
already constructed. For example, in the faithful tubes of
k⟨x,y⟩/(x,y)², the simple module is both a quotient and a submodule of
the mouth, giving an external short cycle; claim 14 nevertheless supplies
a controlled embedding. Generalized standard tubes with external cycles
also require their own treatment. The present theorem does not remove
the distinction between standard and nonstandard tubes.

## 6. Sources and exact uses

- A. Skowroński, *Generalized canonical algebras and standard stable
  tubes*, Colloquium Mathematicum 90 (2001), 77–93,
  [DOI 10.4064/cm90-1-7](https://doi.org/10.4064/cm90-1-7).
  Printed p. 80 defines external paths and cycles. Printed p. 82,
  Corollary 1.7, states that a sincere stable tube without external short
  cycles is faithful and standard and its connected algebra is concealed
  canonical. This exact corollary, rather than a converse about arbitrary
  faithful standard tubes, is used in section 4. Local derivative:
  `references/derived/text/skowronski-generalized-canonical-short-cycles.txt`.
  Corollary 1.7 was visually checked on PDF page 6; the source's basic,
  algebraically closed hypotheses were checked on page 1.
- P. Malicki and A. Skowroński, *The structure and homological properties
  of generalized standard Auslander–Reiten components*,
  [arXiv:1802.02773v1](https://arxiv.org/abs/1802.02773v1), local
  `source/arxiv-source.tex`, lines 660–669: generalized standard stable
  tubes have pairwise orthogonal brick mouths. Lines 730–732 state the
  projective- and injective-dimension bounds for every module in a
  faithful generalized standard stable tube, citing Skowroński's 1994
  *Generalized standard Auslander–Reiten components*, Lemma 5.9.
  The argument here uses only the projective-dimension bound.
- M. Barot, D. Kussin and H. Lenzing, *Extremal properties for
  concealed-canonical algebras*,
  [arXiv:1208.3761v2](https://arxiv.org/abs/1208.3761v2), local
  `source/arxiv-source.tex`, line 269 and lines 655–662: concealed canonical
  algebras as endomorphism algebras of tilting bundles; lines 577–584 and
  617–631: translation, rank, degree and its effect on slope;
  lines 822–847: tubular derived autoequivalences and their elementary
  matrices. Transitivity on rational slopes is the elementary matrix
  consequence used above, not an additional quoted classification theorem.
- The derived-category and ordinary-torsion facts, together with the
  actual full Kronecker construction, are the inputs and arguments
  recorded in claim 9's two proof notes. Passage to the faithful quotient
  is claim 4's annihilator note.

As an independent description of the ambient cycle-finite case, the
source check also read A. Skowroński, *Cycle-finite algebras*, J. Pure
Appl. Algebra 103 (1995), 105–116, Theorem 4.1 on printed p. 110 and
Corollary 4.2 on p. 113. They identify algebras with sincere stable tubes
in that class, and their tube supports, as tame concealed or tubular.
Theorem 4.1 was visually checked. This narrower classification motivated
the route but is not needed for the stronger tube-local criterion above.
The Happel–Ringel tubular derived-equivalence reduction was also read
in the local derivative `happel-ringel-derived-tubular.txt`, section 1;
the final argument does not need this separate reduction.

No computational certificate or new data output is used.

## Canonical implications

The catalogue gains a criterion for full exact Kronecker realization
covering every cycle-finite homogeneous tube, and therefore every
homogeneous tube of every cycle-finite algebra. The annihilator is
detected at quasi-length two in this class. The general search can now
be restricted to external short cycles in faithful quotients; the
existing controlled constructions show that this condition alone is
not an obstruction. Problem 12 remains unresolved at its full scope.
