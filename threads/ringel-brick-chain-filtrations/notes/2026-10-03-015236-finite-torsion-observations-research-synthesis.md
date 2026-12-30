# Finite observations of torsion classes: what has been learned

Date: 2026-10-03T01:52:36+09:00
Agent: Codex (Astra, high), with read-only editorial consolidation by narrative subagent
Status: synthesis of proved/agent records, not an independent audit or a manuscript.

Assumed background: finite-dimensional modules, torsion pairs, and the lattice
of torsion classes. All modules below are finite-dimensional right modules.

Fix a module M. A torsion class T selects an actual submodule t_T(M).
There are finitely many such submodules by the owner's existing finiteness
theorem, but their inclusion poset need not be a lattice. This is the useful
starting mismatch: finite observable data do not automatically preserve the
lattice operations of the ambient category.

The main positive development is adaptive finite completion. Adding finitely
many brick summands to M produces a module N for which T -> t_T(N) is a
finite complete lattice quotient with its actual inclusion order. The short
proof closes a finite collection under solid submodules and their quotients;
torsion and torsion-free membership in that collection detect the same
observation. Finite quotients separating torsion classes, an inverse-limit
description and finite forcing predecessors are consequences of that one
mechanism, not separate discoveries of equal weight.
[Core theorem and short proof](2026-10-02-202154-finite-completion-focused-self-check.md).

This must be distinguished from the known constructions: solid finiteness,
Ringel's filtration theory, DIRRT brick labelling and forcing, finite torsion
shadows, and the brick-finite all-bricks evaluation. The proposed contribution
is a finite adaptive completion inside a potentially brick-infinite ambient
category. Publication novelty has not been certified.

The converse realization question has a genuine obstruction. Some finite
complete quotients of tors A cannot be obtained from any finite module
evaluation, even at the kernel level. The explicit eight-dimensional
algebra forces every compatible module to annihilate an arrow that a retained
brick needs. Trimness does not remove this obstruction.
[Global nonrealizability proof](2026-10-02-212458-nonrealizable-finite-torsion-quotient.md).

To isolate the quotients naturally attached to modules, take the greatest
lattice congruence preserving all actual parts of M. This is the standard
syntactic congruence construction, not a new universal-algebra definition.
The completion theorem makes its quotient Q(M) finite and complete.
Its retained labels are the forcing predecessors of M's filtration labels,
and direct sums intersect these congruences. What remains open is whether
Q(M) itself always has an exact realization by M plus finitely many
compatible summands. The completion theorem may give a strictly finer quotient.
[Canonical construction](2026-10-02-234127-canonical-minimal-torsion-observations.md).

The examples now explain why several attractive shortcuts cannot settle
that question. A canonical quotient can retain a brick whose own torsion
parts are incompatible with it; non-brick test modules can be essential.
Compatibility does not pass to solid subquotients or arbitrary extensions.
Neither the original all-retained-brick prescription nor standard torsion
approximations supplies a general solution. The positive realization theorem
for summands of length at most four remains proved/agent, but raising the
length cutoff would not address these mechanisms.

The latest symmetric example draws the final boundary of the substitute
route: even an exactly realized canonical quotient can contain a retained
brick with no compatible generator of its torsion class AND no compatible
generator of its torsion-free class. The realization detects its cover through
an intermediate part of a non-brick module. Thus full/zero membership tests
are sufficient when available, but cannot be a necessary account of exact
realization. This is a structural obstruction, not evidence that canonical
realization itself is false.
[Two-sided obstruction and exact realization](2026-10-03-015236-two-sided-compatible-generators-can-fail.md).

The present distinctions are therefore:
brick-sum realization is strictly stronger than module realization;
module realization implies being canonical;
canonical implies finite complete, with strictness of the last implication.
The middle converse remains open.

If review is requested, prioritize the short finite-completion argument
(including its passage to brick summands), then the global impossibility
argument for arbitrary finite quotients, and then the canonical forcing
description. These support the broadest conclusions. The new counterexamples
have explicit bounded certificates, but their all-dimension implications
still require reading the proofs. No independent review was commissioned.
The substitute-generator cycle is now complete; retain its obstruction and
pivot to a genuinely different mechanism or topic rather than inventing
another sufficient condition.
