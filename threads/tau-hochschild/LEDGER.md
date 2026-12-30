# Thread: tau-Hochschild Happel and Han conjectures

Status: dormant (inactive after owner pivot; universal `tauHC`/`tauHan` remain open)
Active mode: none; inactive after the owner's union-campaign pivot
Last updated: 2026-11-30T21:40:34+09:00 by Codex (Extension Conjecture audit)
Claim catalog: CLAIMS.md
Active state: none

## Owner direction

On 2026-09-06 the owner expressed little interest in further tau-Hochschild
special cases and requested a pivot to the next conjecture. The union
campaign has moved to a brick-sequence conjecture. Preserve the reductions
and partial results here; the universal tauHC question is unresolved and
is no longer the live union target.

On 2026-09-06 the owner continued the freely selectable four-source
[union campaign](../auslander-reiten-smalo-book-problems/UNION-CAMPAIGN.md),
whose twelfth selected target is tauHC for all finite-dimensional complex
algebras. The resulting Cartan-support investigation and its proofs are
recorded here. This does not resume the separately parked explicit tau-Han
calculation on the Kong--Liu--Shen algebra. The older proof-only umbrella
mandate below is historical; the union permits proofs and refutations.

The owner pivoted away from the tau-Han calculation on 2026-08-04 in order to
develop the Kong--Liu--Shen construction into a source of counterexamples to
other named homological conjectures.  Preserve the completed monomial theorem,
searched scopes, and KLS structural work, but do not resume the explicit
tau-Han mutation calculation without new owner direction.  The new campaign
is tracked in
[`phantom-counterexample`](../phantom-counterexample/LEDGER.md).

On 2026-08-07 the owner clarified that past `parked` labels do not exclude a
conjecture from the independent
[`homological-conjecture-proof-campaign`](../homological-conjecture-proof-campaign/LEDGER.md).
That umbrella now activates **only `tauHC_all` as a proof target**.  The live
route uses the equivalent simple-resolution/path statement below, not the
parked KLS tau-Han calculation and not counterexample hunting.

Later on 2026-08-07 the umbrella pivoted away after the proposed lower-term
support-survival mechanism was refuted by an existing characteristic-free
fixed-tip deformation, while direct minimal-resolution induction stopped at
a nonconvex idempotent-lifting problem.  The exact obstruction and handoff
are recorded in
[`2026-08-07-210129-support-survival-obstruction-and-pivot.md`](notes/2026-08-07-210129-support-survival-obstruction-and-pivot.md).
Claims 7--8 remain valid, but `tauHC_all` is no longer the live umbrella
target.

The owner reopened the umbrella after the then-reported Keller resolution and
excluded Keller itself from the new terminal condition.  A short resumed
tauHC stratum tested whether the claimed Keller comparison makes the
strongly-connected support theorem formal.  Claim 9 shows exactly why it
does not: eventual tau-Hochschild vanishing produces nonzero two-sided-
projective bimodule syzygies whose entire minimal tails are orthogonal to
`A`, while their tensor functors remain shifts on `D_sg(A)`.  The singular
identity is an endomorphism of the syzygy, not a map back to `A`.  This route
is closed independently of the later audit that withdrew strong split-basic
canonicality, and the umbrella pivots again.

Claims 4--6 and the KLS/phantom material are retained as
historical records but are not inputs to the current proof attempt.  The
current admissible state uses the original Cibils--Lanzilotta--Marcos--
Solotar reformulation, claims 1--3, the independent reductions in claims
7--8, and the Cartan support criterion in claim 10.

### Inactive proof-only mandate

- Exact target: prove `tauHC_all` for every finite-dimensional associative
  `k`-algebra with separable semisimple quotient.
- Split-basic core: prove that infinite global dimension of a bound-quiver
  algebra forces vertices `x,y` with `e_y Lambda e_x!=0` and
  `Ext_Lambda^n(S_x,S_y)!=0` for infinitely many `n`.
- Former proof strategy: retain the monomial support witness under the
  lower-term cancellations of a general presentation.  This strategy is now
  closed: such support need not survive minimalization, and a direct tail
  induction instead requires an unavailable homological-idempotent lifting
  theorem.
- Examples and bounded calculations may test a proof lemma only.  A
  counterexample or counterexample search does not settle this umbrella
  campaign.

### Parked campaign mandate

Attack the tau-Hochschild versions of Happel's question and Han's conjecture
(`tauHC`, `tauHan`), introduced by Cibils--Lanzilotta--Marcos--Solotar,
arXiv:2509.05135v2.  The owner approved this as a full-resolution campaign in
its own thread on 2026-07-21.

### Campaign mandate

- **Exact target.**  Resolve the universal conjectures `tauHC_all` and/or
  `tauHan_all` in the source scope: finite-dimensional associative `k`-algebras
  whose semisimple quotient is separable.  `tauHC(A)` (resp. `tauHan(A)`) says
  that eventual vanishing of the tau-Hochschild cohomology `HH_tau^n(A)`
  (resp. homology `HH_n^tau(A)`) forces finite global dimension.  A certified
  refutation of either universal conjecture, or a proof at the stated scope,
  resolves that target.
- **Scope.**  Literature search, scratch theory, and computational discovery
  are authorized.  Bound-quiver algebras over a field are the preferred
  discovery setting because the source proves the decisive reformulation
  there.  Class-restricted proofs (for example the monomial stratum) are
  valuable progress, not completion.  The campaign does not authorize work on
  other conjectures or paper editing.
- **Resolution standard.**  A counterexample requires the canonical
  computational-counterexample package: concise note, machine-checkable
  certificate, and a small verifier, with eventual-vanishing certified by
  proof (for example chain-automaton periodicity for monomial algebras), not
  by a finite-degree computation alone.  A proof requires an auditable
  argument at the exact source scope.
- **Resource and authority limits.**  Use the repository's established
  literature and computation workflows (Rust-QPA preferred, GAP/QPA oracle).
  Do not create another durable thread or broaden the target without owner
  approval.
- **Return conditions.**  Return on resolution of either universal target, a
  need for new owner authority or mathematical choice, a precise obstruction
  after credible routes are exhausted, or clearly diminishing expected value.

## Conventions

Source: Cibils--Lanzilotta--Marcos--Solotar, arXiv:2509.05135v2 (local copy
`references/items/arxiv/2509.05135v2`). The exact definitions and relations are
owned by
[`homological-implications:48`](../homological-implications/CLAIMS.md#48-tau-hochschild-versions-of-happel-and-han).
Claims 4--6 preserve historical structural work based on Marco Armenta's
papers. Claim 7 independently proves the SCC reduction needed here; its
September 6 strengthening absorbs the duplicate component claim formerly
stored in the homological implication map.

- `Lambda` is a finite-dimensional `k`-algebra with `Lambda/r` separable; for
  quiver statements `Lambda = kQ/I` is a bound quiver algebra (`I`
  admissible).  Bimodules are left `Lambda (x) Lambda^op`-modules.
- `tau_n = tau Omega^(n-1)` on bimodules (Iyama's higher AR translate; source
  TeX lines 299--302).  For `n>=1`:
  `HH_tau^n(Lambda,X) = D Hom_{L-L}(X, tau_n Lambda)` and
  `HH_n^tau(Lambda,X) = Hom_{L-L}(D X, tau_n Lambda)` (lines 320--326).
  Degreewise `HH^n embeds in HH_tau^n` and `HH_n^tau surjects onto HH_n`
  (lines 350--362).
- A graded vector space is *infinite* when it is nonzero in infinitely many
  degrees (line 251).
- `k_y` is the simple right module at vertex `y`, `_x k` the simple left
  module at `x`; `y Lambda x = e_y Lambda e_x` is the Peirce component, and
  `y Lambda x != 0` iff some path from `x` to `y` is nonzero in `Lambda`.
  Diagonal components `x Lambda x` are never zero (they contain `e_x`).
- *Infinite + global dimension*: some pair `(y,x)` has `y Lambda x != 0` and
  `Tor^Lambda_*(k_x, _y k)` infinite.  *Infinite co+ global dimension*: some
  pair `(y,x)` has `y Lambda x != 0` and `Tor^Lambda_*(k_y, _x k)` infinite
  (source Definition at lines 993--999; the orientations differ and are
  load-bearing).
- `Tor^Lambda_n(k_y, _x k) = D Ext^n_Lambda(_x k, _y k)`, so co+ tests
  Ext-infiniteness of the pair of left simples `(S_x, S_y)` against the
  Peirce component `y Lambda x`.

## Current theory map

**Reformulation (source Theorem, lines 1007--1023).**  For a bound quiver
algebra: `HH_tau^*(Lambda)` is infinite iff `Lambda` has infinite co+ global
dimension; `HH_*^tau(Lambda)` is infinite iff `Lambda` has infinite + global
dimension.  Hence, on this stratum:

- a `tauHC` counterexample = an algebra of infinite global dimension that is
  **not** of infinite co+ global dimension;
- a `tauHan` counterexample = infinite global dimension, not of infinite +
  global dimension, and (lines 1216--1223) any such algebra **refutes Han's
  conjecture** itself. Ordinary Han is now refuted independently by the
  Kong--Liu--Shen algebra (arXiv:2608.00177v1), but its tau-Hochschild
  homology is not computed. Because `HH_n^tau ->> HH_n`, its ordinary
  Hochschild vanishing does not imply tau-Hochschild vanishing. It is a
  concrete `tauHan` candidate exactly until its + global dimension is decided.

**Current admissible reduction (claim 7).** Simple Tor and Ext groups
internal to a strongly connected component agree with those over its corner.
Infinite global dimension occurs on some such corner, and both co+ and +
witnesses lift unchanged. Both questions therefore reduce to strongly
connected quivers. In particular they hold when all components have at most
two vertices, with arbitrary loops and relations. The independent proofs
use minimal resolutions or the relative bar complex and triangular gluing;
they do not use claims 4--6.

**Cartan support test (claim 10).** With right-projective Cartan rows
C_ij=dim e_i A e_j and R=C-I, a pair with infinitely many nonzero Ext groups
must have another such pair in its column along an R-successor and one in
its row along an R-predecessor. Iteratively imposing these two requirements
on the forbidden Peirce pairs gives a finite sufficient test for either
question. It proves both for strongly connected three-vertex algebras with
at most one nontrivial diagonal corner. The test does not exhaust the
positive cases: the
[24-dimensional example](notes/2026-09-06-171225-cartan-support-pruning-and-syzygy-return.md)
has a surviving forbidden pair for each test, while Omega^3(S_a)=2 S_a
direct-sum S_b proves dim HH_tau^(3m)(A)>=2^m over every field. The explicit
path proof is supported by exact QPA checks over Q and F_2. The selected
universal target remains open.

**Scope reduction (claim 8).**  Scalar extension to an algebraic closure
commutes with the source's terms

```text
Hom_{E-E}(Tor_n^Lambda(E,E),Lambda)
```

when `E=Lambda/rad(Lambda)` is separable, and faithful base change preserves
their nonvanishing.  A full basic idempotent then identifies these terms
under Morita equivalence.  Infinite global dimension is preserved as well.
Therefore the full arbitrary-field separable-quotient conjecture follows
from the algebraically closed split-basic case.  Together with claim 7, the
only unresolved core is the strongly connected split-basic bound-quiver
case.

**Current obstruction.**  Claim 11 in the Cartan determinant proof thread
gives a characteristic-free deformation in which an infinite associated-
monomial Anick cycle is removed by lower terms, so leading-term support is not
a protected invariant.  Working directly with a hypothetical bad minimal
tail places that tail over a proper corner `eAe`, but the corner is not
convex and its simple Ext groups need not lift to `A`.  See the pivot note
above.  This leaves the strongly connected theorem sharp but without a
credible active mechanism.

**Singular-identity obstruction (claim 9).**  If eventual tau-Hochschild
vanishing nevertheless occurs at infinite global dimension, every
sufficiently high bimodule syzygy is nonzero, projective on both sides, and
has a minimal projective resolution all of whose terms have zero maps to
`A`.  Tensoring by that syzygy is still a suspension autoequivalence on the
singularity category.  Keller's comparison therefore does not force a
contradiction: the categorical identity lies in the endomorphisms of the
syzygy, whereas the vanished groups concern maps from the syzygy tail to
the regular bimodule.

**Historical excluded-source material (claims 4--6; not current evidence).**
The diagonal syzygy-return criterion in claim 4 says infinite + global dimension is
equivalent to the existence of a vertex `x` such that the `x`-component of the
minimal left-simple syzygy `Omega^n(S_x)` is nonzero in infinitely many
degrees.  Thus the direct `tauHan` test is a left-`A`-simple computation.
Right-simple resolutions compute the opposite/co+ side unless a separate
Peirce argument converts them.  Infinite + and global dimension reduce to SCC
corners; SCCs of size at most two satisfy Gap A.  A nontrivial protected corner
with all external returns dead forces diagonal Ext in every degree (claim 5).

**Finite-Hochschild-dimension chi-law (claim 6).**  In characteristic zero,
eventual Hochschild-homology vanishing forces
`sum_i (-1)^i dim HH_i = dim E/[E,E]` for `E=Lambda/rad`; for an elementary algebra
this is its number of vertices.  Hence the KLS algebra, whose positive
Hochschild homology vanishes, automatically satisfies `dim HH_0(A)=26` and
lies on the Lenzing commutator boundary.  This supplies no discriminator for
its + global dimension.

**Shape of a tauHC counterexample.**  Infinite global dimension forces some
pair of simples with infinite `Ext^*(S_x,S_y)` (finitely many pairs).  A
counterexample must have every such pair Peirce-zero (`y Lambda x = 0`: every
path `x ~> y` lies in `I`), while every Peirce-nonzero pair -- including all
diagonal pairs -- is Ext-finite.

**The characteristic-zero Extension counterexample.** Tang's simple at vertex 11 has bounded self-Ext. At vertex 1 the augmentation to k[t]/(t³) splits, so that simple has nonzero self-Ext in every degree. Its diagonal Tor witnesses infinite + and co+ global dimensions. Thus this example has unbounded τ-Hochschild homology and cohomology (`proved/agent` consequence). [Proof and source criterion](../extension-conjecture-proof/notes/2026-11-30-213851-tang-extension-counterexample-audit.md#canonical-implications)

**Excluded strata (source, lines 1051--1232).**

- Nontrivial local algebras always have infinite +/co+ (line 1056); products
  with such a block inherit the witness.  So counterexamples are nonlocal and
  connected with at least 2 vertices.
- A counterexample is a new nonlocal negative answer to Happel's question
  (cohomology embeds); the source knows none (line 1042 and 1226--1232).
- Infinite-dimensional finitely generated Yoneda subcategory forces
  infinite +/co+ (lines 1137--1144); so every infinite-dimensional subalgebra
  of the counterexample's Yoneda algebra is infinitely generated.  In
  particular no (N-)Koszul counterexample (line 1146; kills the known
  nonlocal Happel-negative families Parker--Snashall, Xu--Zhang, line 1153).
- If all Peirce components are nonzero, infinite +/co+ follows (line 1162);
  a two-vertex loopless candidate has arrows both ways (else finite global
  dimension, line 1173) and is thereby excluded.
- A loop vertex verifying the extension conjecture forces infinite +/co+
  (line 1203); EC is proved for monomial and special biserial algebras
  (line 1209).  So a monomial or special biserial counterexample is loopless,
  and any counterexample with a loop also refutes EC at that vertex.
- Radical-square-zero algebras: an oriented cycle (forced by infinite global
  dimension) makes a diagonal pair Ext-infinite, so no counterexample there.

**Monomial stratum: closed (claims 1--2).**  Every monomial bound quiver
algebra of infinite global dimension has infinite co+ and + global
dimension; `tauHC` and `tauHan` hold for all monomial algebras, and the
tau-Hochschild groups detect finite global dimension exactly on that class.
Proof: interior-endpoint lemma on the antichain staircase of relation
occurrences along any ambient path; basic-cycle case via the periodic
staircase; transfer along Igusa--Zacharia overlying cycle algebras (their
Proposition 3.2 reduces infinite global dimension to a cycle algebra); Han's
monomial theorem handles the homology side.  The exact decision procedure
(chain automaton) is validated against Rust-QPA and found no counterexample
in any searched scope (claim 3).

**Benchmark example.**  Green--Zacharia two-vertex monomial algebra
(`a: x->y`, `b: y->x`, `I = <aba>`, source line 1179): unique Ext-infinite
pair, off-diagonal, non-finitely-generated Yoneda algebra; fails to be a
counterexample only because the arrow `a` makes the pair Peirce-nonzero.
Covered by claim 2 but by none of the source's own positive classes.

**Central open question of the campaign.**  Nonmonomial refutation: an
algebra of infinite global dimension whose Ext-infinite simple pairs are all
Peirce-dead.  The monomial proof pinpoints what a counterexample must break:
with relations that are linear combinations of paths, the interior-endpoint
witness (a proper subpath of a relation) can be annihilated by other
relations, and the occurrence-antichain fact fails.

**KLS checkpoint.**  An explicit valid KLS representative over `GF(41)` is now
implemented in `experiments/tau-hochschild/kls-instance/`; exact scope and
commands are in `results/tau-hochschild/kls-gf41-structural-audit.md`.  For the
minimax symmetric twist `G=-18H+5 sum E_i`, every evident projective epsilon map lies in
`rad^2`, so one-periodicity is mediated through the folded exceptional
summands.  The right `q`-simple begins through a unique
`Fold(F)->P_q` irreducible, but that is opposite-side evidence.  On the required
dual/left side, `D Fold(O)` kills the apparent `D Fold(F)->D P_q` arrow; the
three-dimensional quotient `Irr(D Fold(O),D P_q)` now has a chain-level
certificate: all thirteen minimal folded complexes have their `P_q` summands
only in degree zero, so exceptional-order null-homotopies and radical
self-maps have zero `q`-block and cannot kill any of the three classes.  Its
three-map coevaluation is explicit.  Its 1,752-dimensional cokernel is the fold
of a rank-two vector bundle with `c_1=16H-5 sum E_i` and `c_2=6`; an exact
base-point-free certificate and Chern-class argument exclude every exceptional
fold as a summand, while minimality excludes projective summands.  Thus this is
already the next non-add kernel.  The geometric properties hold on a nonempty
general characteristic-zero locus, but eventual left-simple diagonal return
and the tauHan verdict remain open.  The basic quiver is strongly connected,
so SCC reduction gives no smaller corner.  For the minimax twist, eventual
left-`q` return is now equivalent to a focused phantom-membership test: whether
`O_X(F-K_X)` lies outside Krah's exceptional subcategory.  A nonzero
right-mutated residual gives an actually one-periodic eventual syzygy with
nonzero `q` component.  Tilting twists define different valid endomorphism
algebras and their + invariants must not be conflated.

## Durable claims

See `CLAIMS.md` (claims 1--3 and 7--9 are admissible inputs to the current proof;
claims 4--6 are retained historical records excluded from load-bearing use).
Cross-thread relations
(`HC(A) => tauHC(A)`, `Han(A) => tauHan(A)`, openness of the universal tau
conjectures) are owned by `homological-implications:48`.

## Parked boundary

Do not continue the KLS left-simple mutation test, the nonmonomial hunt, or
the broader tau-Hochschild computation without new owner direction.  The
exact resumption point for the KLS candidate is the phantom-membership
reduction in
[`2026-08-04-181616`](notes/2026-08-04-181616-kls-phantom-membership-reduction.md);
the preceding folded-chain and vector-bundle certificates remain durable
inputs.  The active phantom-based campaign may cite those results, but it
must not silently turn their unfinished tau-Han conclusion into evidence.

## Adjacent resolved question

The later finite-global-dimension derived-invariance question for
tau-Hochschild theory is distinct from the parked tau-Han campaign and has now
been answered negatively. See
[`tau-hochschild-derived-invariance`](../tau-hochschild-derived-invariance/LEDGER.md).
