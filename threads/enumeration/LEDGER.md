# Thread: enumeration

Status: dormant (owner status audit 2026-12-30; last work 2026-09-13)
Active mode: none (dormant)
Last updated: 2026-09-13T14:06:13+09:00 by codex
Claim catalog: CLAIMS.md
Active state: none

## Owner direction

Develop exact counting formulas, recurrences, generating functions, bijections,
and graded refinements for the subcategory-lattice objects of this repository
over natural classes of algebras.  The central families are all orientations of
Dynkin types, linear and cyclic Nakayama families with general admissible
relations, and comparably broad structured classes.  This thread owns counting;
structural theory stays in its originating thread.

The owner excludes rad-squared-zero-only enumeration programs, a quiver-free
CFY-distributivity route, and isolated single-algebra targets.  Known linear
type-A formulas are calibration anchors, not targets to rederive.  The approved
mandate is `2026-07-12-1945-claude-program-mandate.md`.

On 2026-08-11 the owner created `type-a-pretorsion-combinatorics` for the
publication-oriented type-`A_n` synthesis: graded pretorsion enumerators,
orientation-spectrum mechanisms, the coefficientwise bipartite-extremality
problem, and the now-proved minimum-middle `n!` theorem there.  This thread retains
the enumeration infrastructure, its existing primary claims and data, and
counting problems outside that focused type-A program.

## Conventions

- Algebras are basic, finite-dimensional, and representation-finite unless a
  row says otherwise.  `L_Q(A)`, `L_S(A)`, and `L_I(A)` are respectively the
  quotient-, submodule-, and image-closed additive subcategories; `PT(A)` is
  the set of pretorsion theories.  Rank polynomials are graded by the number of
  indecomposable isoclasses.
- Linear type-A interval coordinates use row-prefix vectors `beta`, column
  vectors `alpha`, and intervals `M[a,b]` as in pretorsion-partner note
  `2026-07-11-1810`.  Cyclic Nakayama modules are uniserial arcs `M(a,j)`.
- “Conditional on PT-row-1” means conditional on pretorsion-partner durable
  claim 2 (claim 1 before 2026-10-07), the exact pretorsion criterion.
- Membership in `L_Q(A)` uses the full condition
  `ind Fac(add C)=C`; checking quotients of individual indecomposables is not
  sufficient.
- `|G_{2m}|` denotes unsigned Genocchi numbers (OEIS A110501), median
  Genocchi numbers use A005439, and `Cat(W)` denotes the generalized Catalan
  number.

## Current theory map

The linear and constant-Loewy Nakayama region now has exact product,
box-realizability, and finite-state transfer descriptions.  The cyclic trace
law and gap-capped Bell law turn several former numerical patterns into
structural counting theorems.  For `L_I` of cyclic Nakayama algebras, a uniform
column-residue-maxima model is proved; the advertised closed formulas for two
and three vertices remain finite exact computations, not yet all-parameter
proofs.

The other organizing mechanism is the extreme-corank theory of `R_I`.
Coranks one and two are controlled by projective/injective boundary modules and
boundary AR arrows.  Corank three is a blocking-forest census with a
second-moment compensation formula; for type `D` this gives a uniform law once
the relevant AR-orbit hypothesis is available.  Corank four is the first
orientation-sensitive layer: third moments of partner degrees and depth-three
chains survive the earlier compensation.  This is presently the sharpest
structural frontier.

The existing type-A orientation spectra are therefore inputs to
`type-a-pretorsion-combinatorics`, rather than an independent census target
here.  New type-A computation belongs here only when it improves reusable
enumeration infrastructure or supplies a controlled cross-family
discriminator requested by that program.

## Durable claims

Exact statements, statuses, and evidence for 27 stable claim IDs are in
[`CLAIMS.md`](CLAIMS.md). Historical references to a ledger row mean the
claim with that ID in the catalog.

## Current opportunities

| ID | Question | Current leverage | Exact obstruction | Best next discriminator |
|---|---|---|---|---|
| O1 | Corank four of `R_I` for type `D` and hereditary trees | IDs 22--27 give boundary pairs, blocking forests, compensation, and the third-moment signal. | No depth-three tail lemma or complete quadruple collapse; third moments survive orientation changes. | Derive the T3/T2 inherited terms symbolically and prove the depth-three chain rule on one orientation pair with equal second moments but different third moments. |
| O2 | Remove the conditionality from the general `D_n` corank-two/three law | ID 26 isolates the only external input and certifies every computed instance. | The AR-orbit lower bound and no-boundary-coincidence refinement have no exact checked source or independent general proof. | Locate and convention-check the Dynkin AR-orbit theorem, or prove the two boundary consequences directly from the `D_n` translation quiver. |
| O4 | Extend Nakayama counting beyond constant Loewy length | IDs 5--13 provide capped boxes and finite-state scans; ID 15 handles `R_Q` for arbitrary Kupisch series. | Varying Kupisch windows destroy the stationary transfer used for `#PT`, `|im phi|`, and `|L_I|`. | Formulate the nonstationary age-set automaton for one natural Kupisch family and prove its local-state completeness. |
| O5 | Natural type `D/E` formulas for `#PT` and `|L_I|` | The generic reflection/census engine is calibrated; IDs 16 and 26 reveal stable extreme coefficients. For `L_I`, [image-closed claim 56](../image-closed/CLAIMS.md#56-theorem-ort-i-image-closure-is-the-join-of-two-sorting-antimatroids) gives an exact two-sorting Coxeter model for every ordinary Dynkin orientation. | Full lattice counts grow rapidly; extracting a family-level recurrence or generating function from the two-sorting model remains open here. | Compute a connected `E_6`/small `D_n` package only if it distinguishes a proposed recurrence or representation-theoretic decomposition. |
| O7 | Prove the cyclic-Nakayama `L_I` formulas and explain A087035 | ID 18 gives a correct finite-dimensional maxima model and long exact sequences. | Finite interpolation supplies no stabilization bound or symbolic chamber summation; equality of numbers gives no bijection. | Perform the residue-wise polyhedral/chamber sum for `n=2`; only then pursue a statistic-preserving permutation bijection. |

## Corrections and durable obstructions

- ID 8 corrects the former “C1 resolved as literature” wording: the
  recurrence is checked literature, but the AIR convention bridge remains
  unverified.  Do not transfer `proved/literature` across that bridge without
  an exact source audit.
- ID 18 corrects the former theorem-level formula claim.  Fixed-piece Ehrhart
  language plus 18 or 24 fitted values does not by itself provide a
  stabilization threshold or prove an all-`k` quasipolynomial.  The early
  quadratic guess already failed at `k=6`; do not repeat finite interpolation
  as proof.
- For ID 14, born-dead-free representatives, size vectors, and prefix-branching
  parameterizations were tested and refuted.  Full join closure still has one
  residual configuration, but it is no longer a dependency: the exact
  parent/last-column crossing-code recursion proves the factorial theorem and
  its Stirling refinement directly.
- `Lambda`-defect orientation invariance is refuted by mixed versus bipartite
  `D_4`.  Likewise, “one depth-two chain per partner edge” is false: hub edges
  can spawn two and other edges none.  The weighted degree-square identity is
  the correct type-D mechanism.
- T2 chains in the corank-three taxonomy are possible in principle (a
  projective-to-injective boundary seed); their absence in the initial six
  datasets was not a theorem.
- The cyclic trace conjecture C2 and the constant-Loewy torsion recurrence C1
  are no longer frontier items: ID 9 proves the former, while ID 8 identifies
  the latter as literature subject to its explicit bridge caveat.
- The linear type-A Genocchi, Bell, and median-Genocchi formulas are closed
  calibration targets.  Do not start a new derivation of them.
- Owner exclusions are durable: no rad-squared-zero-only program, no
  quiver-free CFY distributivity route, and no isolated algebra as the target.
