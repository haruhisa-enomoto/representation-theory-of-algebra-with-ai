# Thread: the Periodicity Conjecture

Status: resolved; published as [`arXiv:2609.09732v1`](https://arxiv.org/abs/2609.09732v1) (2026-09-09; general conjecture refuted)
Active mode: none
Last updated: 2026-10-01T23:03:15+09:00 by /root (paper attribution only)
Claim catalog: CLAIMS.md

## Paper attribution — 1 October 2026

Enomoto’s arXiv:2609.09732v1 reports the recorded 36-dimensional periodicity counterexample over algebraically closed fields containing an infinite-order element. Claim 7 keeps its original agent-proof and audit provenance.

Statement and version comparisons: [periodicity](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#periodicity). Proofs were not audited in this update.

## Owner direction

The September 8 classical campaign authorizes a complete proof or certified
counterexample to at least one major homological conjecture, with substantive
field assumptions and free pivots. Under that mandate the lead selected
Periodicity over an algebraic closure of F_2(t), union allocation 40.
[Claim 7](CLAIMS.md#7-twisted-periodicity-need-not-imply-periodicity) now
refutes that exact assertion and also gives a complex counterexample.
The evidence is proved/agent, independently audited, and not owner-checked.

The newer classical mandate permits refutation, unlike the earlier
proof-only allocation of the separate
[homological-conjecture-proof-campaign](../homological-conjecture-proof-campaign/LEDGER.md).
The earlier locally finite field theorem remains valid but was explicitly
excluded by the owner as a terminal result. The historical allocations and
proof-route boundaries remain in the linked notes and Git history.
The source exclusion in standing research conventions persists. No paper editing or author
contact is authorized by this research checkpoint.

## Conventions and exact result

Algebras are finite-dimensional over the stated field. A is periodic if
Ω_(A^e)^p(A)≅A as actual bimodules for some p>0, and twisted periodic if
Ω_(A^e)^n(A)≅_1 A_φ for an automorphism φ and n>0. Modules in the new
construction are right modules, with paths multiplied in traversal order.

For every algebraically closed field k containing an infinite-order element
q, the [36-dimensional construction](notes/2026-09-08-222812-twisted-periodic-algebra-with-a-nonperiodic-module.md)
has all three simple modules of least period four. Green–Snashall–Solberg's
exact theorem therefore supplies an actual twisted fourth bimodule syzygy.
Its two-dimensional modules satisfy Ω²U_λ≅U_(qλ), and distinct parameters
have zero Hom. This excludes every stable module period for U_λ and every
bimodule period for the algebra. One may take q=2 over C or q=t over an
algebraic closure of F_2(t).

The proof is symbolic over every field for the path basis, resolutions and
recurrence. Algebraic closedness is used for the cited twisted-periodicity
theorem. The algebra is weakly symmetric and nonsymmetric for q≠1; a
symmetry-restricted question is not resolved by this counterexample.

## Evidence and source position

The proof's basis and simple-resolution ranks and its two-step kernel table
were independently audited.
A later [independent audit](notes/2026-09-08-232619-audit-of-the-twisted-periodic-counterexample.md) re-derived every load-bearing
step symbolically over all fields, re-read Green–Snashall–Solberg in full,
and found no error. Its novelty check found no prior twisted periodic
nonperiodic algebra in the literature searched; priority is not certified. The
[Rust QPA certificate](../../results/periodicity-conjecture-proof/skew-markov.md)
verifies the exact rational specialization, including the first four simple
syzygies and the first four even two-dimensional syzygies. The all-degree
nonperiodicity conclusion comes from the proved recurrence.

The general question is stated explicitly in Chan–Darpö–Iyama–Marczinzik,
arXiv:2012.11927v4, and remains open in the June 2026 Chan–Iyama–Marczinzik
survey. A complete provider-level forward-citation query and focused
comparisons found no prior matching counterexample. Publication novelty
is not certified. The host surface relations and scalar-drift method are
known; the claimed advance is their coexistence with all simple modules
four-periodic. Exact source locators and limitations are in the proof note.

## Other reusable claims

The [consequence audit](notes/2026-09-08-230056-ext-and-classical-consequences.md)
gives Ext¹(U_λ,U_λ)=k and Ext^i(U_λ,U_λ)=0 for i≥2. Thus Λ(q)
also violates generalized Auslander–Reiten, AC and UAC, assertions already
known to fail universally. Its finitistic extension degree is infinite,
even using only four-dimensional modules. Its finitistic projective
dimension is zero.

[Claim 8](CLAIMS.md#8-self-orthogonal-modules-over-twisted-periodic-algebras-are-projective)
shows that every self-orthogonal module over a twisted periodic
self-injective algebra is projective. In particular Λ(q) satisfies
Auslander–Reiten, self-injective Tachikawa II, Boundedness and Proj=Inj.
Fg fails, but Green–Snashall–Solberg's Theorem 1.6 gives
HH*(Λ(q))/N=k. Finite generation modulo nilpotence therefore holds.
No Hochschild homology vanishing or counterexample to the
finite-global-dimension Herschend–Iyama question follows.

Claim 1 proves periodicity over fields algebraic over finite fields. Claim 2
reduces positive-characteristic automorphism torsion to the semisimple
quotient and first radical layer. Claims 3 and 4 give higher-product
constraints imposed by finite ordinary Koszul duals. Claim 5 constructs
higher coherence from actual twisted periodicity, and Claim 6 describes
the nilpotent Tate ideal of a periodic stable brick. These remain valid
structural results; they do not imply torsion of every actual syzygy twist,
as Claim 7 now demonstrates.

The conditional implication Fg⇒PerC remains valid at
[homological-implications:49](../homological-implications/CLAIMS.md#49-fg-implies-the-periodicity-conjecture).
Refuting the unrestricted consequent does not refute that implication or
its positive subclasses. The shared classical campaign records one
resolution; no second still-open classical conjecture is refuted by these
consequences.
