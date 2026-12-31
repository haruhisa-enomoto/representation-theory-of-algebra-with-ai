# Thread: op-invariance

Status: resolved (universal finite-size equidistribution & Artin periodic sorting `proved/agent` 2026-12-27; earlier paper [`arXiv:2608.18024v2`](https://arxiv.org/abs/2608.18024v2))
Active mode: none (resolution recorded)
Last updated: 2026-12-31T18:38:14+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)

## Result

**Finite size under AR–Serre duality.** See [`relative-program`](../relative-program/LEDGER.md) for the independent extriangulated AR–Serre finite-size equidistribution proofs in arbitrary cardinality.

**Finite representation type.**

For every representation-finite Artin algebra, quotient-closed and
submodule-closed additive subcategories are in **bijection preserving
size, exact annihilator and the multiset of residue division algebras**.
This proves
[Enomoto, Conjecture 1.2](https://arxiv.org/abs/2608.18024v2) over every
field. The sorting bijection and the new refinements have no
independent audit. No owner check or manuscript change is claimed.

**Separate counting proof**

[Audit and Artin extension](notes/2026-12-15-235032-fixed-points-and-hecke-pairing-for-equidistribution.md) of the
separate field proof.
Each submodule-closed choice gives one legal fixed point. A Hecke pairing
compares the two traces without periodic sorting. The audit found no gap
in the supplied theorem or its refinement by residue dimension. Sections
6–7 of the note give the stronger residue division algebra statistic for
both methods.

**Short bijective proof**

1. [Pair roots with radical layers](notes/2026-12-15-231210-quotient-closure-by-pairing-roots-with-radical-layers.md).
   Sections 3–4 give the criterion for closure. Section 5 supplies the
   radical-layer argument from almost split maps. Section 6 illustrates
   the map on the radical-square-zero two-cycle.
2. [Sort the middle of a long word](notes/2026-12-15-225827-middle-of-a-long-word-sorting-bijection.md).
   Sort the omitted positions in a finite window and take the middle
   block. Section 4 proves the inverse and Section 5 gives the ideal
   refinement.

Original combined proof note (17-page PDF)
and [TeX source](quotient-submodule-equidistribution-proof.tex).
Theorem A is on page 1. Proposition 2.4 is the mixed matrix test.
Sections 6 and 7 give the trace calculation and the proof of reversal.
This reading copy combines the original two notes.

* [Claim 31](CLAIMS.md#31-quotientsubmodule-equidistribution).
  [Proof for Artin algebras](notes/2026-12-15-222135-quotient-submodule-equidistribution-artin-algebras.md).
  Section 7 gives the common signed formula.
* [Claim 30](CLAIMS.md#30-periodic-coxeter-sorting).
  [Periodic sorting proof](notes/2026-12-15-222135-periodic-coxeter-sorting-by-descent-cancellation.md).
  Sections 4–5 prove the two cancellations used to compare directions.

## Owner direction

Owner direction, 2026-12-15, initial request:

> Settle equidistribution conjecture over rep-fin algebra.

Owner direction, 2026-12-15, field clarification:

> Addition: if it helps, you can assume any field assumption like counterexample for F_2 or proof for C or proof for char 0 case etc.

Owner direction, 2026-12-15, scope of the write-up:

> sorry you don't need to write paper. It is out of scope. It is just okay just within usual thread.

> Dont' have to delete because if you already wrote some pdf then I also am happy to check it also.

Interpretation (agent): keep the existing reading copy inside this thread.
The live manuscript is outside the task.

Owner direction, 2026-12-15, after the first proof:

> Good. And actually great and impressive! Then try to conceptualize and simplify proofs!

Interpretation (agent): simplify the mathematical arguments in this thread.

Owner direction, 2026-11-12, campaign goal:

> settle equidistribution conjecture for quotient-closed and submodule-closed subcats of rep-fin algebra over an algebraically closed field.

Owner direction, 2026-11-12, clarification:

> You can use covering or any methods. This is separated fresh new campaign.

Interpretation (agent): the December request accepts one field regime.
The result also meets the entire November mandate. The
[earlier mandate](notes/2026-11-12-011917-graded-companions-and-cyclic-transfer-reduction.md)
authorized covering and all other mathematical methods for this goal.
Its scope left the separate paper thread
unchanged. The [July pause](notes/2026-07-29-225059-universal-op-campaign-pause-checkpoint.md)
describes an earlier campaign. Its former route restrictions did not apply
to the fresh November campaign.

## Conventions

Use finitely generated right modules. Write V = ind A for the set
of indecomposable isomorphism classes. For the polynomial and sorting
statements assume V finite. A kept set E is quotient-closed
when ind Fac(add E) = E, including quotients of finite direct sums.
The dual convention uses Sub. Size is |E|. Write R_Q(A;q) and R_S(A;q)
for their generating polynomials. Artin duality gives
R_S(A;q) = R_Q(A^op;q). Graded OP means equality of the two polynomials
for the same A. Ungraded OP is their equality at q = 1. The omitted
set D = V ∖ E has size |V|−|E|.

## Current theory map

**[Dynkin extended hearts](../relative-program/notes/2026-12-19-090811-deflation-polynomial-of-the-dynkin-extended-heart.md).**
[Relative-program:112](../relative-program/CLAIMS.md#112-deflation-polynomial-of-a-hereditary-extended-heart)
identifies deflation closure in the standard n-extended heart with
ordinary quotient closure after including all n−1 shifted layers.
This gives the shifted Weyl polynomial over every field (`proved/agent`).

**[Periodic sorting in every Coxeter system](notes/2026-12-16-190459-periodic-coxeter-sorting-without-a-finiteness-condition.md).**
The two greedy scans are adjoint on the interval of a bi-infinite
reduced gallery. The middle bijection works with arbitrary repeating
parabolic, preserving the twisted conjugacy class of the selected
product. This proves inversion symmetry of the virtual 0-Hecke
character (claims 19 and 30).

**[Individual exterior characters](notes/2026-12-16-191209-periodic-wall-signs-and-individual-exterior-characters.md).**
For finite rank the bijection preserves all recurrent cycle types on
the canonical, n-canonical and minimal automata (claim 20). Periodic
wall signs classify the recurrent states. Even after arbitrary
specialization over an algebraically closed field the signed exterior
representations and their reversal-transpose duals have the same
composition multiplicities in each degree.

**From the algebra to a periodic word.** Lift every valued AR vertex to
all integer heights, with arrows rising one step and translation lowering
two. A column of radical layers in (mod A)/[add E] pairs with a row of
root coordinates through the mesh matrix. Positive suffix roots force
every omitted module to receive a nonzero map from a projective in the
factor category. Conversely quotient closure preserves the epimorphisms
at the ends of almost split sequences, ruling out a first negative root.
Thus D passes the backward test exactly for quotient closure. The forward
test gives submodule closure. Composition lengths show that the stable
labels generate a finite parabolic subgroup.

**Window bound for the algebra.** The length m of the stable parabolic suffix on the future
letters bounds the number of blocks needed on each side. Sort 2m+1
blocks to the right and read the middle. The least possible remainder
in Bruhat order forces sorting back to recover the input. The original
alternating trace argument gives an additional signed formula.

**Consequences.** The omitted positions for mod(A/I) are sorted both
ways and therefore forced in any reduced expression for their product
inside a window. This preserves all annihilator tests pointwise.
The map commutes with isomorphisms of marked valued AR quivers.
In particular all faithful coefficients agree, including FL1. This
settles the numerical questions in [faithful-coefficient](../faithful-coefficient/LEDGER.md),
[gentle-op](../gentle-op/LEDGER.md) and [incidence-op](../incidence-op/LEDGER.md).
The [graded companion and finite transfer](CLAIMS.md#34-graded-companions-integer-covers-and-finite-period-transfer)
apply for algebraically closed fields. Each finite cover is representation-finite,
so [all transfer factors agree](CLAIMS.md#35-periodic-transfer-spectra-and-primitivity)
away from zero. The earlier boundary comparison, primitivity and
[coarse-slice structure](CLAIMS.md#37-coarse-slice-markov-transfer-kalman-core-reduction-and-adjoint-seam-structure)
remain separate results. The general core-spanning hypothesis is unnecessary.

**Additional structure.** Claims 1–6 include explicit class formulas
or permutations. Claim 7 includes the faithful triple formula and separate
small-coefficient proofs. Claim 29 parametrizes closed pairs even without
representation-finiteness. Claim 8 identifies the biclosed hull and
describes faithful strata. Claims 12–14 give the finite directed-word
theory, including a Bruhat interval and sorting bijection. The
[directed proof](representation-directed-graded-op-categorical-proof.tex)
and its [simplification record](notes/2026-08-15-124647-representation-directed-proof-simplification-resolution.md)
remain useful for the more explicit directed conclusion.

## Finite AR reconstruction

[Claims 32–33](CLAIMS.md#32-finite-valued-ar-graphs-determine-factor-hom-lengths-and-quotient-closures)
make the existing all-corank factor-ladder theorem explicit in this catalog.
For every representation-finite Artin algebra, the valued AR graph determines
all factor-Hom lengths and the Fac/Sub closures. The
[question audit](notes/2026-09-12-224139-finite-ar-reconstruction-and-enomoto-question-audit.md) also derives projective covers, syzygies,
cosyzygies and homological dimensions from those data. The
[ENO-018 proof](../enomoto-questions/notes/2026-09-14-075808-eno018-minimal-approximation-reconstruction.md)
now reconstructs arbitrary minimal approximation sources and kernels by
computing socles with reverse ladders, at full Artin scope and proved/agent.
The left-approximation statement follows by duality. Independently,
[extension-closed-subcategories:1](../extension-closed-subcategories/CLAIMS.md#1-finite-ar-meshes-determine-extension-closed-supports)
now characterizes extension-closed supports by nonnegative mesh weights,
settling ENO-011 in full Artin scope.

## Boundaries of the result

* Claims 15–21 concern push-down, full-cover sorting, more general deck
  actions and signed exterior operators. Individual exterior reversal
  uses the cycles, independently of the invalid degree-one shortcut
  in the [exterior correction](notes/2026-07-29-090036-cyclic-exterior-reduction-correction.md).
  An isomorphism before semisimplification does not follow.
* Equal profiles do not imply a universal permutation of indecomposables
  (claim 10), or the [covering power law](notes/2026-11-12-020510-split-scalar-extension-and-covering-power-counterexample.md).
  Nor does the proof repair the missing coordinate-quotient construction
  in the [earlier proposed rejective correspondence](notes/2026-08-16-231653-web-chatgpt-claimed-proof-audit.md).
* The [direct wall description](notes/2026-07-29-212235-active-atom-obstructions-and-boundary-horn-basis.md)
  and [Boolean operators](notes/2026-07-29-215210-boolean-projectors-and-flat-elimination-obstruction.md)
  are alternative descriptions. In the [two-brick problem](notes/2026-07-29-221805-two-brick-coevaluation-correction.md)
  the relevant map is coevaluation. The trace direction can fail.

### Abstract translation quivers

[Equidistribution for all finite translation quivers](../relative-program/notes/2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md)
(relative-program:101, proved/agent, no independent audit or owner
check) gives a hull-preserving bijection for TQ-OP even for infinite
ladders. Claims 22–23 give the first-hit bound 2(|D|−1) and full rank
for every mesh layer. Claims 24–25 give the core reduction and
bijection at each fixed door, solving the identities in
[Problems A, B, C](OPEN-PROBLEMS-EXACT.md). Claims 26–28 retain
individual transfer, recognition and enumeration formulas.

The algebra theorem is independent of these results.
The older `OPEN-PROBLEMS.md` used a fixed cutoff and
overstated several packages.  Its audit and cap-free replacement are
`notes/2026-07-28-205028-open-problems-handoff-audit.md` and
`notes/2026-07-28-210107-cap-free-core-door-reduction.md`.

## Other evidence and cautions

- The former five-family classification of quotient-closed three-supports is
  refuted.  For
  `A=K(1→2, x:2→2)/(x²)`, the length-three uniserial chain
  `{U,U/soc U,top U}` is not collectively quotient closed because
  `U²↠P` for an indecomposable length-four module `P`; the closed
  replacement `{P,U/soc U,top U}` was omitted.  The associated proposed
  upper-radical `Ext¹` rank-one bound is also false.  The numerical degree-three formula is now [proved via annihilator factors](../bh-campaign/notes/2026-12-31-183756-numerical-rank-three-by-annihilators.md) (bh-campaign:30, proved/agent).
- The [small-coefficient proof audit](notes/2026-08-02-130313-paper-gap-versus-primary-evidence-audit.md)
  distinguishes the corrected numerical statements from the failed
  classification. The [computer-assisted](notes/2026-08-14-223821-small-support-certificate-and-ar-diagnostic.md)
  and [conceptual](notes/2026-08-14-225233-conceptual-cosize-three-four-proof-campaign.md)
  cosize-proof work concerns separate earlier mandates.
- The [general computational survey](notes/2026-08-08-224243-computational-op-verification-status.md)
  and [cluster-tilted and Brauer-tree enumerations](notes/2026-08-09-092102-cluster-tilted-and-brauer-tree-op-censuses.md)
  retain their precise finite scopes. The proof uses no computations.
  The July 9 quotient-only gentle summary tables labelled “Mismatches”
  list completed cases and do not give counterexamples.
- `ACTIVE-universal.md` is a frozen legacy artifact retained for old links.
