Date: 2026-08-30T08:56:53+09:00
Agent: Claude
Type: theory

# Cut formula, coupling graph, and a correction to the parent's Lemma 8.3(1)

## Scope

Fix `i≥1`, `P=ray(A)` mild with the AR degree; notation of the
[live-cuts note](2026-08-29-225753-live-cuts-critical-paths-and-local-obstructions.md).
Arrow types (only for arrows with `α⟨i⟩≠0`): `F` if `αg_t≠0` and
`g_sα=0`; `L` if `g_sα≠0` and `αg_t=0`; `B` if `g_sα=αg_t≠0` (bridge in
degree `i`; loop arrows are `B`).  Attach `F` and `B` to the target,
`L` to the source.  This note records the exact shape of the degree-`i`
linear system, the two candidate proof architectures, and an error found
in the parent manuscript.

## Result

1. **Cut formula (proved).**  For a path `v` with a value ray,
   `T(v)=M(v)+Σ_{live cuts j}(c_{α_j}+[α_{j+1}∈L]c_{α_{j+1}})`, cut `0`
   contributing `[α_1∈L]c_{α_1}` and cut `n` contributing `c_{α_n}`.
   At a live cut the incoming arrow is `F` or `B` and the outgoing one is
   `L` or `B`; an `L`-arrow is followed by a dead cut, an `F`-arrow is
   preceded by a dead cut, and a `B`-arrow has both neighbouring cuts live
   or both dead.  Inner derivations `e=Σλ_yg_y` give `c_α=−λ_t` (`F`),
   `+λ_s` (`L`), `λ_s−λ_t` (`B`) and telescope to zero.
2. **Shape of the equations (proved).**  Target-type value `qg_z`: the
   equation of an essential contour over `q` is the difference of the
   in-potentials at `z` of its two terminal arrows, plus contributions of
   internal live cuts (bridge chains to `z`).  Source-type value `g_xq`:
   difference of the potentials of the first arrows at `x` plus bridge
   terms.  Critical path: the sum of all its arrows.  By Lemma 8.2 and its
   dual, a pair of terminal (initial) arrows at one object determines the
   ray of the essential contour, so at most one equation per pair and
   object, and transitivity is the only trivial syzygy left.
   Consequently **Theorem H is equivalent to: for each value ray choose a
   spanning tree of its `≤3` classes, and one equation per critical
   class; these linear forms are linearly independent.**
3. **Which equations contain a given arrow (proved).**  An `F`-arrow
   enters only target-type equations as terminal arrow and critical paths
   as first arrow; an `L`-arrow only source-type equations as initial
   arrow and critical paths as last arrow; a `B`-arrow enters both kinds
   at its ends, critical paths as interior, and bridge-chain terms.  An
   essential contour side of length one is impossible.
4. **Correction to the parent, Lemma 8.3(1).**  The lemma states that
   the last arrow `τ` of a maximal source-rooted segment occurs on
   essential contour sides only as the first arrow, for both terminal
   forms.  This is false for the second form `T=(…,ρ_n,σ_n=τ)`.
   Riedtmann's `P` (`α:p→q`, `β:q→p`, loop `γ`, `βα∼γ^2`, `αβ=0`): at root
   `q` the unique maximal segment is `(γ,α)` (height sequence `(1,1)`;
   `(β)` has `(1)`; `γ^2,γ^3,γβ` admit no continuation ending in an
   arrow), so `τ=α` is of the second form, and `α` is the *last* arrow of
   the side `βα` of the essential contour `(βα,γγ)`.  The proof's phrase
   "starting with the second terminal form exchanges these two steps
   throughout" yields the dual conclusion: **in the second form `τ`
   occurs only as the last arrow** (the extremal end is the endpoint `τ`
   shares with the preceding ray).  Lemma 8.4 Steps 3--5 use the first
   form's conclusion ("first arrow of the maximal path", "three arrows at
   the source", joins); for the second form they must be read at the
   target of `τ` with meets and the dual of Lemma 8.3(2).  In Riedtmann's
   example the step is harmless (`N=1` over both `γ^3` and `αγβ`), but the
   statement and the proof text need repair.  Not verified: whether a
   second-form `τ` with `N>1` can occur; if not, the repair is a remark.
5. **Architecture I: Roiter's induction adapted (partly worked).**  For a
   first-form `τ` with source `x`, the equations containing `c_τ` are
   exactly the source-type contours at `x` over joins `τ∨β` with
   `g_x(τ∨β)≠0` (value `g_x(τ∨β)`), and the critical paths through `τ`.
   Kill a socle value ray `μ=g_xq` through `τ` (any socle ray through `τ`
   drops `M_y`).  Joins `j>q` have `g_xj=0`, so their contours contain
   `c_τ` at a dead position: this replaces Roiter's maximality of `μ_R`.
   Joins `j<q` are handled by equal changes on `τ` and the other initial
   arrow, as in (8-8), and the third join is `μ` or absent by the
   argument of (8-7).  New in degree `i`: a critical path through `τ`
   with value `≠μ` fixes `c_τ`, and the change must move to the other
   class's initial arrow `δ` with multiplicity `n` (its number of live
   contributions on that side; `n=2` for a loop side `γ^2`), value `d/n`.
   This is where `char k≠2` and fold order two enter.  Open: the
   compensating arrow may itself be fixed by a critical path, giving an
   alternating chain `τ –(Z)– α –(C)– δ –(Z)– …`; termination and
   consistency of such chains is the remaining content.
6. **Architecture II: cover levels (sketched).**  On the grading cover
   `P_Z` process objects by increasing level.  At a cover object the
   fresh unknowns are the in-potentials (`F`,`B` arrows in) and
   out-potentials (`L` arrows out), at most three each; the equations
   attached there are potential differences (target-type at that object)
   and sums (critical pairs of length two).  Solvability level by level
   fails only at a local configuration with too many pre-fixed potentials
   (for instance two bridge arrows into one loop object each fixed by a
   source-type contour at its source and joined by a target-type
   contour).  A periodic solution then needs vanishing of the
   coinvariants, which only oriented cycles through loop objects can
   obstruct (fold recurrence `1+S^d+⋯+S^{(n-1)d}`).  So this
   architecture isolates exactly two inputs: a *local loop lemma* (which
   bridges and critical pairs can meet at one loop object) and the
   *cycle lemma* (folds have order two, and no other oriented cycle
   through a loop object carries a recurrence).  Both are residues of the
   parent's Prop. 6.2, without its normalization content.

## Evidence

**1.**  Live-cuts note items 1--3; Lemma 4.2's inclusion
`rad R_s·α⊆αγ_t^2R_t` for a target-only-controlled `α` and the degree
count exclude `g_sα≠0` for an `F`-arrow.

**2.**  Parent Lemma 8.2 (and dual): the ray of an essential contour is
the join of its initial arrows and the meet of its terminal arrows.
Syzygy duality is the linear-system note item 2.

**3.**  Item 1 and the fact that a side of length one would make an
irreducible ray equal to a product.

**4.**  Direct check of Definition `rooted-zigzag` and the height order on
Riedtmann's example, listed above; extendability of `γ` and `α` by
`γ^2≠0`, `αγ≠0`; the four nonfactorization conditions at the common
target `q` hold because `uα∈{γ^2,γ^3}` and `vγ∈{αγ,0}`.

**5.**  Roiter's Lemma 8.4 with the changes stated; the fold computation
of the reformulation note is the case `τ=β`, `δ=γ`, `n=2`.

**6.**  Cartan--Leray with product modules (live-cuts note item 7) and
the cut formula.

## Canonical implications

Ledger: stratum 2 is split into the local loop lemma and the cycle lemma;
the parent correction is recorded for the owner.  No durable claim yet.
