# October literature comparisons and citation updates

Date: 2026-10-23T07:57:49+09:00
Agent: Codex (GPT-6)
Type: literature

This comparison integrates the October reading selection into existing research
records. It checks statements, hypotheses, conventions and explicit presentations,
not the full proofs. External theorems remain **unverified** in this checkpoint;
existing agent proofs retain their own provenance and status. The four Hexagon
records declare mixed human/AI authorship and partial human understanding.
Their reported automated reviews do not constitute an independent audit here.

The main overlaps are concrete: Tang's gendo-symmetric construction is already
used in homological-implications:92; the prime-field reduction overlaps with
gorenstein-symmetry-counterexample:92; and the rational 29-dimensional
weak-Gorenstein example is the opposite of the example in this repository.
These sources should be cited alongside the existing work. They do not replace
its supporting proofs or certify publication novelty.

All source paths below are relative to `references/items/`; locators refer to
unmodified versioned TeX. The original
[reading selection](2026-10-23-003957-recent-arxiv-hexagon-reading-selection.md)
contains download locations and bibliographic details for the newly acquired
papers. No new source files or computations were produced in this update.

## Gorenstein symmetry reductions

**Qiyue Tang, A reduction of the Gorenstein symmetry conjecture to gendo-symmetric
algebras**, [hexagon:2610.00396v1](https://hexagonmath.org/2610.00396v1),
20 October 2026. Source: `hexagon/2610.00396v1/source/main.tex`, lines 50–95,
Theorem `thm:main` and Corollary `cor:reduction`.

For a finite-dimensional algebra A over any field k, let T(A)=A⋉D(A) be
its trivial extension, regard A as a right T(A)-module via the quotient,
and use composition multiplication in E(A)=End_T(A)(T(A)⊕A).
The source states dim E(A)=5 dim A,

```text
id(_A A)=d<∞  ⇒  id(_E E)≤2d+2,
id(A_A)≤id(E_E).
```

These are the same construction, orientations and inequalities as the GSC
part of [homological-implications:92](../CLAIMS.md#92-gendo-symmetric-restriction-with-dominant-and-left-finitistic-dimensions-two)
and its [September 18 proof](2026-09-18-215655-gendo-symmetric-hosts-for-finitistic-wakamatsu-and-symmetry.md).
The source supplies a direct external citation for this part. It does not
replace the catalog's further FDC/Wakamatsu transports or the sharper H(A)
construction. In particular it does not preserve the active finite-side
value two: the displayed estimate gives an upper bound six when d=2.
**Verdict:** exact statement overlap for the displayed GSC reduction;
external proof unverified; retain the broader original claim and evidence.

**Qiyue Tang, Reduction of the Gorenstein symmetry conjecture to finite prime
fields**, [hexagon:2610.00397v1](https://hexagonmath.org/2610.00397v1),
20 October 2026. Source: `hexagon/2610.00397v1/source/main2.tex`, lines 50–122,
Theorems `thm:main`, `thm:charzero`, and `thm:model` at lines 390 onward.

The main theorem equates GSC over all fields with GSC over all finite prime
fields, and gives the fixed-positive-characteristic counterpart. This overlaps
with [gorenstein-symmetry-counterexample:92](../../gorenstein-symmetry-counterexample/CLAIMS.md#92-gsc-failure-has-a-finite-certificate-and-specializes-to-prime-fields)
and its [finite-certificate argument](../../gorenstein-symmetry-counterexample/notes/2026-10-13-213906-finite-certificates-and-prime-field-specialization.md),
which strengthens the older finite-field reduction in
[gorenstein-symmetry-proof:41](../../gorenstein-symmetry-proof/CLAIMS.md#41-gsc-reduces-to-finite-base-fields).
Both arguments encode a finite projective resolution and nonzero Ext by
finite matrix identities, specialize, and then restrict scalars.

Distinguish two steps. Specialization to a finite extension field preserves
algebra dimension. Restriction to its prime field can increase that dimension.
The repository proof retains a finite-side upper bound; Tang additionally
states preservation of its exact value in the coefficient model. That extra
assertion is recorded as reported, not added to the existing claim.
Neither source constructs a counterexample or justifies selecting F₂ alone.
**Verdict:** overlapping reduction with a reported exact injective-dimension refinement;
external proof unverified; cite without upgrading or replacing the agent proof.

## Weak Gorenstein symmetry and an explicit presentation match

**Qiyue Tang, Counterexamples to the weakly Gorenstein symmetry conjecture**,
[hexagon:2610.00436v1](https://hexagonmath.org/2610.00436v1), 21 October 2026.
Source: `hexagon/2610.00436v1/source/WGSC_counterexamples_v2.tex`, lines 43–63,
123–183, 309–318 and 444–604.

The reported examples have dimensions 29 and 145 over fields with an element
α of infinite multiplicative order. The former is left weakly Gorenstein
and not right weakly Gorenstein; the latter has the same asymmetry and is
gendo-symmetric. Both regular injective dimensions are reported infinite.
This does not resolve ordinary Gorenstein symmetry.

The 29-dimensional presentation can be compared exactly with
[weak-gorenstein-symmetry-counterexample:12](../../weak-gorenstein-symmetry-counterexample/CLAIMS.md#12-a-twenty-nine-dimensional-rational-counterexample-to-weak-gorenstein-symmetry)
and its [September 25 construction](../../weak-gorenstein-symmetry-counterexample/notes/2026-09-25-154736-jorgensen-sega-twenty-nine-dimensional-counterexample.md),
Sections 1–2. At k=Q and α=2, Tang's multiplication table is the same
Jorgensen–Şega commutative core R, and his attachment
M=coker[[v,αx],[y,z]] is the repository's N, in column convention.
The repository uses A=[[Q,N],[0,R]], while Tang uses T₂=[[R,N],[0,Q]].
The map sending the triple (q,n,r) to (r,n,q) reverses multiplication:
commutativity of R identifies the right and left actions on N. It therefore
gives T₂≅A^op. This is an elementary presentation identification, not a
fresh audit of either all-degree Ext argument.

Both texts use eventual Ext vanishing into the attachment to detect
projectivity; compare also the repository's general attachment theorem,
claim 13. Tang's broader parameter field and 145-dimensional construction
are additional reported results, not consequences certified by this comparison.
**Verdict:** exact opposite-algebra match at the rational specialization;
retain the September proof and its evidence status, add the external citation,
and remove any suggestion that the matching construction has no external account.
No conclusion about dependence, priority or independent discovery is drawn.

The older GSC-proof ledger's assertion that all known such witnesses are
local is obsolete. Moreover its claim 40(c) grouped self-injective
Jorgensen–Şega cores with local algebras admitting semi-Gorenstein-projective
non-Gorenstein-projective modules. The core in the present construction is
Frobenius; it is the triangular attachment that produces weak asymmetry.
Claim 40(c) is narrowed to the already cited Ringel–Zhang Λ(q) example.
The local/Kasch prune itself is unchanged. Historical August notes are
preserved, with this correction governing their present use.

## Two conditional tools for finitistic dimension

**Kevin Coulembier and Edmund Heng, A subcategory with remarkable homological
properties via actions of tensor categories**,
[arXiv:2610.17646v1](https://arxiv.org/abs/2610.17646v1), 13 October 2026.
Source: `arxiv/2610.17646v1/source/results.tex`, lines 325–365, 538–550,
652–690 and 1236–1280 (`thm:PM-computes-findim`).

The standing field is algebraically closed, in arbitrary characteristic.
For a specified exact action of a finite tensor category C on M=mod A, put
PM=add{P acting on X : P projective in C, X in M}. The source states
fin.pd(M)=fin.pd(PM), where dimensions on both sides are computed in M.
Finite representation type of PM therefore gives finite little finitistic
dimension. The action is extra structure; neither its existence with finite
PM nor such finiteness for arbitrary A is asserted. This is related to the
homological-implications map as a conditional tool, not a replacement for
its counterexamples or a universal finiteness theorem. Its key input is
preservation of finite projective dimension by nonzero projective actions.
**Verdict:** related method; no existing canonical claim is replaced.

**Leonardo Alarcon, María Andrea Gatica and Marcelo Lanzilotta, Locally
Gorenstein algebras, a generalization of Gorenstein algebras**,
[arXiv:2610.23592v1](https://arxiv.org/abs/2610.23592v1), 16 October 2026.
Source: `arxiv/2610.23592v1/source/Locally_Gorenstein_algebras,_a_generalization_of_Gorenstein_algebras.tex`,
lines 133, 308–365 and 649–709.

The paper uses finitely generated left modules over Artin algebras. Its
locally Gorenstein condition for X tests positive Ext into precisely the
projectives occurring in a minimal resolution of X. If every n-th syzygy
satisfies this condition, it reports findim≤n and φdim=ψdim≤n. The finite-pd
argument uses the earlier proposition that a locally Gorenstein module of
finite projective dimension is projective; the φ/ψ bounds have additional
syzygy-faithfulness dependencies. Direct sums need not preserve the module
condition. Thus this terminology is distinct from both weak Gorensteinness
and a resolving subcategory. **Verdict:** conditional positive class;
no universal GSC or finite-φ-dimension conclusion is imported.

## Dg truncation and presentations

**Norihiro Hanihara, Truncation of dg categories and connective resolutions**,
[arXiv:2610.08218v1](https://arxiv.org/abs/2610.08218v1), 6 October 2026.
Source: `arxiv/2610.08218v1/source/ncr.tex`, lines 148–197 and 210–225,
particularly `intro-conn` and `intro-repdim`.

For a pretriangulated dg category C and full dg subcategory M, the
resolution theorem assumes every object of H⁰C has a right H⁰M-resolution
of uniformly bounded length n. It then gives a connective resolution
of global dimension at most n+2 and identifies a thick kernel. This is
relevant background for extended-module-categories, but a finite extended
window is not itself automatically a pretriangulated category satisfying
that resolution hypothesis. The statement does not establish the window's
mesh truncation or its ordinary/dg standardness equivalence. Those remain
supported by their original proofs. **Verdict:** related only.

**Christof Geiss, Carolin Hartung, Daniel Labardini-Fragoso and Jan Schröer,
Minimal presentations of finite-dimensional representations of pseudocompact
algebras**, [arXiv:2610.18805v1](https://arxiv.org/abs/2610.18805v1),
13 October 2026. Source: `arxiv/2610.18805v1/source/g-vectors-V2.tex`,
lines 222–245 and 344–408 (`thm:main1`).

Over any field K, the theorem treats finite left modules over K⟨⟨Q⟩⟩/J,
for finite Q and J contained in the square of the arrow ideal, and its
closed-ideal quotient. It distinguishes ordinary module, pseudocompact and
discrete categories; its projective objects can be infinite-dimensional.
It provides minimal-presentation formulas and a g-vector comparison, not
a dg-standardness theorem or an automatic ordinary/completed equivalence
on all modules. **Verdict:** related method for presentation and g-vector
work; add the citation with its completion and handedness qualifications.

## Hall polynomials and nonstandard forms

**Qiyue Tang, Hall polynomials for representation-finite algebras**,
[hexagon:2610.00403v1](https://hexagonmath.org/2610.00403v1),
20 October 2026. Source: `hexagon/2610.00403v1/source/main.tex`, lines 49–73,
79–87 and Sections 2, 4 and the final characteristic-two reduction.

The theorem concerns finite-dimensional right modules over
representation-finite algebras over finite fields. Its polynomials count
submodules with prescribed quotient and submodule, evaluated on conservative
extensions, meaning that all indecomposables remain indecomposable.
The proof route explicitly uses mesh-standard forms and the classical
classification of the additional characteristic-two configurations.
It is therefore relevant to the multiplicative-basis thread as an application
and comparison of standard and nonstandard forms. It is not a replacement
for that thread's proof which avoids importing the classical classification
of the unknown algebra. **Verdict:** reported general theorem, unverified;
no Hall-polynomial resolution is promoted to canonical state here.

## Brick geometry and HRS realization

**Bobiński–Schröer, E-symmetric algebras I**,
[arXiv:2610.17070v1](https://arxiv.org/abs/2610.17070v1), 12 October 2026:
`arxiv/2610.17070v1/source/ARSymmetries_2026.tex`, lines 330–335, 478–508
and 614–668. E-symmetry means equality of the two module E-invariants;
its monomial classification is formulated with hyperpotentials over an
algebraically closed field. It is not E-finiteness, the integral-point
condition in the brick conjecture network.

**Yan–Zhu, A Counterexample To The TF-cone Conjecture**,
[arXiv:2610.14814v2](https://arxiv.org/abs/2610.14814v2), revised
14 October 2026: `arxiv/2610.14814v2/source/TF_Cone_Counterexample.tex`,
lines 115–145 and 225–267 (`thm:counterexample`). It reports a
2-dimensional TF class while the canonical summands of positive multiples
span only one ray. This invalidates the stated TF-cone equality if the proof
is accepted; it is not the assertion that a brick-infinite algebra is E-finite.
The eight brick-network targets keep their recorded statuses.

**Han–He, Ideal filtrations and stabilization in alternating HRS tilting**,
[arXiv:2610.14914v1](https://arxiv.org/abs/2610.14914v1), 10 October 2026:
`arxiv/2610.14914v1/source/HRS-final.tex`, lines 149–190
(`thm:intro-main`). Each successive heart is formed in the bounded derived
category of the preceding heart. Writing d_A=Σ_i(length(P_i)−1) for the
indecomposable projective covers, the theorem gives some 0≤N≤d_A such
that every realization functor from step 2N+1 onward is an equivalence.
The theorem and square-zero ideal filtration concern this changing sequence of hearts;
they do not give silting realization of prescribed CE/KE cuts over the
original algebra. Add this to the CE/KE realization context without
replacing claim 48's non-realizability examples.

**Verdict for these three sources:** related results with distinct targets;
no automatic replacement of the existing brick or CE/KE conclusions.

## Canonical implications

- Add external comparison citations to the existing GSC reduction and
  weak-Gorenstein example entries, retaining their original evidence statuses.
- Make the stronger prime-field reduction visible from the GSC-proof ledger;
  correct its obsolete locality statement and narrow claim 40(c).
- Add scoped literature pointers to the homological, extended-module,
  multiplicative-basis, brick and CE/KE records.
- Preserve all owner directions, campaign statuses, historical proof notes and
  manuscript files. No new theorem status or publication-priority claim follows.
