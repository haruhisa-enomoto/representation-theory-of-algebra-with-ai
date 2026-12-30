# Boolean decompositions for quadratic string algebras of rank four

Date: 2026-09-11T14:23:29+09:00
Agent: /root
Status: proved/agent, using a complete finite certificate over F5

## Statement and campaign boundary

For every field k and every representation-finite quadratic string algebra
kQ/I with four simple modules, the wide-subcategory lattice has a symmetric
Boolean decomposition. In particular it is strongly Sperner. Loops, oriented
two-cycles, disconnected presentations and nongentle quadratic string
presentations are included. Morita-equivalent algebras inherit the assertion.

This is progress on the already recorded Enomoto question, union allocation
54. The owner now selects Auslander + ARS + previously recorded brick-related
questions, with free pivots and the recorded exclusions. A proper algebra
class does not complete the general resolution goal. No new target or
resolution is counted here.

## Field independence of finite string wide lattices

Fix any representation-finite string presentation (Q,I), allowing higher
monomial relations in this paragraph. The string/band classification gives
finitely many strings modulo inversion and no bands. The same words give
all indecomposables over every field. This statement and its arbitrary-field
scope were checked in Butler–Ringel, *Auslander–Reiten sequences with few
middle terms and applications to string algebras*, Communications in Algebra
15 (1987), 145–179, printed pages 157–161. The existing
[field-transfer proof](../../g-fan-classification/notes/2026-09-06-091746-field-independence-of-finite-string-g-fans.md)
preserves the source locators and visual checks. We reuse that classification,
not a general claim that integral matrices have characteristic-independent rank.

In the standard bases each arrow matrix of a string module has entries zero
or one, with at most one nonzero in each row and column. For two string
modules, every scalar equation defining a module homomorphism therefore
identifies two unknowns or sets an unknown to zero. Its solution-space
dimension is independent of the field. In particular the zero/nonzero Hom
matrix on the complete indecomposable catalog is independent of the field.

Here is why this also determines the wide lattice, rather than only its
tau-tilting fan. On subsets of the complete indecomposable list, the closure
X -> left-perpendicular(right-perpendicular(X)) is precisely torsion
closure. Thus its fixed subsets are the torsion classes, and their inclusion
poset is determined by the Hom-zero matrix. For a torsion class T, let U
be the intersection of its lower covers, taking U=T if T has no lower cover.
The finite wide-heart reconstruction identifies the corresponding wide
subcategory with T intersect U-perpendicular. Its indecomposable set is
again computed just by Hom vanishing. Every wide subcategory occurs once,
and its intrinsic rank is the number of lower covers of T.

These are the Asai–Pfeifer and finite wide-reconstruction inputs already
checked for [Claim 33's proof](2026-09-11-111914-finite-wide-lattices-need-not-have-realizable-duals.md).
No transport of ordinary Ext spaces between fields is used. Consequently
the wide lattices of the fixed representation-finite string presentation
are isomorphic as ranked posets over all fields. Any symmetric Boolean
decomposition over one field transfers to all of them. Passage to the
opposite algebra also preserves the ranked wide lattice by module duality;
this is an inclusion-preserving correspondence of subcategories.

## The finite certificate

The existing complete enumeration has 2,971 representation-finite quadratic
string presentations of rank four, up to vertex permutation and opposite.
Parallel arrows cannot occur in this finite-type string family, since their
alternating direct/inverse word gives arbitrarily long strings. The
[original family manifest](../../../results/g-fan-classification/rank-four-finite-quadratic-string.md)
records the exact exhaustive presentation boundary and signed-arrow automaton.

The 268 gentle cases already have verified Boolean certificates. The present
package supplies the remaining 2,703 presentations. In each case it extends
the full Boolean block of Serre subcategories supported on subsets of the
four ambient simples. The remaining blocks are diamonds on ranks 1,2,3 and
singletons on rank 2. A solver searches for disjoint diamonds; its return is
checked without invoking a solver.

The new verifier strengthens the input check needed here. It constructs every
saved module with QPA, which checks the relations, verifies indecomposability
and pairwise nonisomorphism, and compares the list size with the exact string
automaton count. This certifies the complete module list independently of the
saved AR-knitting exhaustion flag. It then recomputes all Hom spaces with
QPA, reconstructs torsion classes and wide hearts, and checks every block.
The checks verify the partition, the rank shifts, all Boolean covers, and
strict rank increase under proper inclusion. Thus the Boolean edges are
actual covers in the wide lattice. Exact commands and software information
are in the [new manifest](../../../results/brick-conjectures/quadratic-string-rank-four-boolean.md).

The proof audit checked that using opposites preserves inclusion rather than
reversing it, that the module-count argument requires indecomposability and
nonisomorphism, that field transport uses standard string bases, and that
failure to extend the chosen Serre block would not refute all Boolean
embeddings. All 2,703 cases passed; no such failure was found. The new
mathematical audit is by the authoring agent, not an independent agent or
the owner. No publication-priority assertion is made.

## Exploratory comparison and next boundary

Twelve cyclic Nakayama examples on four, five and six vertices passed a
necessary gamma-nonnegativity check. This supplies no new general theorem.
The radical-square-zero bidirected odd cycles on 3,5,7,9,11 vertices also
passed exact real-root counts. Their observed coefficients are binomial(2n,2r);
that polynomial already occurs in Aoki–Higashitani–Iyama–Kase–Mizuno,
arXiv:2203.15213v4, source lines 5849–5857, for Brauer odd-cycle algebras.
No new polynomial theorem is claimed here.

For the bidirected five-cycle, a scratch calculation using its complete
45-brick catalog produced 512 wide hearts and a symmetric Boolean
partition. Its completeness uses the radical-square-zero top/socle sign
reduction: every nonsimple brick is a thin module on an alternating path
of length at most four. This scratch use of a brick-only catalog has not
been promoted through a separate verification package and is not part of
Claim 34. The three-source goal does not depend on it.

The scratch files are in `.research-scratch/brick-conjectures/boolean/`:
`nakayama.py`, `nakayama-results.json`, `quadratic_string.py`,
`quadratic-string-results.json`, `odd_cycle.py`, `odd-cycle-results.json`,
`odd_five_wide.py`, `odd-five-wide.json`, `odd_five_boolean.py`, and
`odd-five-boolean-results.json`. An attempted crossing-chord dictionary
failed Hom-compatibility checks for n>=5 and is discarded; the similar rank
counts do not justify identifying those complexes.

The present search stratum is closed. More rank-four quadratic string
examples cannot supply a counterexample. The general decomposition still
needs either an obstruction outside this class or a structural way to
partition arbitrary finite wide lattices. No further Boolean search is
running. Free selection across the three recorded pools remains active.

## Canonical implications

Strengthen Claim 34 from the 268 gentle cases over F5 to every
representation-finite quadratic string algebra of rank four over every
field. Preserve the old gentle certificate as part of the proof package.
Allocation 54 and the free goal remain open. The qualified historical
allocation/resolution tallies are unchanged.
