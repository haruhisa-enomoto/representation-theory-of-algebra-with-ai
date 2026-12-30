Date: 2026-12-13T18:33:06+09:00
Agent: Codex
Type: literature

# Audit of Tang’s simplification of the Gorenstein symmetry counterexample

## Verdict

**Pass for the main theorem and corollary.** I found no proof gap in the
v1 argument. For each field k it gives an ordinary finite-dimensional
unital k-algebra R with

    id(_R R) < ∞,                 id(R_R) = ∞,
    findim(_R R) ≤ id(_R R),      findim(R_R) = ∞.

Here findim takes the supremum of finite projective dimensions of finitely
generated modules on the indicated side. This is an exact match for
Enomoto’s Theorem A and Corollary B. Tang explicitly credits Enomoto,
takes the same approach and gives the argument without invoking Enomoto’s
theorems. This is a second presentation of the mechanism. It supplies
neither an independent discovery nor a check of every step of Enomoto’s
particular presentation.

The most useful change for the existing proof is §4. It corrects the
entire bimodule in one cone and applies to the original three layers.
The simplifications in §§7–9 come with different size parameters.

## Sources and scope

Line numbers below refer to the exact Hexagon TeX files.

* **T** — Qiyue Tang, *On the Gorenstein symmetry conjecture: an attempt
  to simplify the counterexample* (2026),
  [hexagon:2612.01633v1](https://hexagonmath.org/2612.01633v1),
  `GSC_simplified.tex`, especially 115–165, 1891–1965 and reference [En]
  at 1976. I checked the mathematical argument in §§2–10, including the
  intermediate constructions on which the two conclusions depend.
* **E** — Haruhisa Enomoto, *A counterexample to the Gorenstein symmetry
  conjecture* (2026),
  [hexagon:2612.01488v1](https://hexagonmath.org/2612.01488v1),
  `main.tex` 140–181, 4390–4474 and the comparisons below. The only
  differences from the repository manuscript
  at TeX blob `11404ec4e6920edeb5be5e63d2121afd02d97a41` are omission of the
  email and a blank line. The earlier manuscript audit
  has its own scope.

Both published records name the indicated contributors, declare primarily
AI-generated text, `no-human-author-claimed` and human understanding
`some`. T records starting from E. The repository helper checked each
source file and PDF against the published hashes. The originals and
declarations are under `references/items/hexagon/<versioned-id>/`.
The TeX contains all the formulas needed for this check. I used standard
dg module and triangulated category theory as background. This audit
does not cover the introductory survey, priority, or Lean verification.

| Construction | E | T |
|---|---|---|
| Correction of the lift | filtration, one factor at a time (1887–2071) | one cone over a dg endomorphism algebra (618–698) |
| Paths for the two-term comparison | two prescriptions, 16 freely chosen entries each (2640–2727) | one prescription used twice, four free entries each (1123–1141) |
| Directed algebra A = H⁰L | 12 steps, 17 vertices, two positions per tag, lengths 2 and 6 (3199–3320, 3554–3602) | 60 steps, 65 vertices, three positions per tag, lengths 2 and 9 (703–713, 1335–1394) |
| Relation coefficients | several blocks allowed per interval (3585–3598, 3736–3820) | one table per interval (1394–1423, 1450–1479) |

The vertex counts concern A. Neither count measures the final R.

## From ordinary modules to the dg substitution

**The presentation closes without circular choices** (T 1345–1488).
The five-level calculation uses one surjective contraction per level.
Over the split vertex ring each two-term complex splits down to its
kernel in degree one. Their tensor has homology only in degree five.
In the augmented bar complex the shift is one, giving the required
Hom identification and vanishing of Ext in degrees 1 through 3 between
standard diagrams. In particular extensions of such diagrams split
over the matrix category K. Once restricted to that form, incidence
fixes the constants and removes the extra blocks, and the slides
identify operators on the common spaces. Commuting with matrix units
off a slot gives precisely the identity factors there. The specified
rows, columns and scalar maps recover the old arrows. This proves the
extension assertion for the structural quotient as well as recognition
in arbitrary dimensions.

There are O(m²) equations per interval and m³ available tags. In
particular an entire family of incoming arrows occupies one row, and
one test with the complementary projection reads all unnamed tags.
Counting a separate equation per unnamed tag here would spoil the
estimate. The short lists use the names of the table and inverse
blocks. Their masks determine the long lists before any minor is
chosen. The minor entries enter the incidence equations last. The
apparently recursive path definition at 1431–1447 reads the *old*
arrow of a prescribed tag from the column of G₁. Thus the new
operator is defined from earlier operators. Taking its indicated
column proves the required formula, including the scalar term.

**Descent of relation assignments** (T 1490–1885). An assignment gives
one linear map per relation symbol. The issue is whether, up to varying
arrow maps, the new values come from old values satisfying the same
identities. Only agreement of numerical matrices would be insufficient
for this step.

* The bar calculation removes the errors on K products. Factoring
  through the two outside levels and comparing incoming and outgoing
  products, including zero products, makes the prescribed changes on
  overlapping blocks agree. The remaining variations are on common
  blocks. After normalizing slides, padding by the common identity
  permits comparison at any placement of sufficient length.
* At one position the commutation errors are a derivation δ. The
  implementer Σᵢ eᵢ₁δ(e₁ᵢ) commutes with previously treated positions
  by the two orders of commuting. Projecting a support error on both
  prescribed sides gives zero, so subtracting it preserves those
  commutations. Two splits of an interval reduce to the same three
  factors. For a diagonal mask Z its error V on each diagonal block
  satisfies V = 2εV for ε equal to 0 or 1. This kills V also in
  characteristic two. For the inverse blocks, V = R₀VP and QVQ = 0
  force V = 0 by the selected invertible minor, or by empty support.
* For each interval J the stacked table Q and inverse M give the column
  of test values V = QMV. This kills unused rows **and** every linear
  dependency among rows. Selecting the outside tags of a word on both
  sides of its subinterval gives exactly its coefficient row with
  contexts. Reading on first inputs recovers the old internal identity,
  including words containing unnamed tags. The unit triples and the
  incidence comparisons recover (I1)–(I3) entrywise. In particular
  mismatched coordinates give zero products, and the complementary
  projection handles the unnamed incidence equations.
* At the ends of a word, splitting off the first or last operator gives
  the extra-coordinate comparisons in (I4). For common columns the
  essential equality at 1841–1843 uses only a **short** table. Expand
  its two signed masks using the long mask law, sort by position and
  reduce to tensor matrix units. These rewrites have zero error and
  the units are linearly independent. The expanded word costs at most
  3 + 6 + 6 + 9 + 3 = 27 letters. Even allowing 18 for completion,
  9 for the law and 2 for its context gives 56 ≤ 60. The two incoming
  tests then give exactly 1879–1883. There is no need to expand a
  nine-step table by that procedure.

**Why this suffices for the diagonal** (T 946–1121). With X the left
regular and Y the dual right regular, Homₖ(X,Y) is the dual of the
enveloping algebra. Thus dualizing tests the whole bimodule comparison.
The first two cohomology groups are Hom and Ext¹. If a substituted
assignment is a variation, its structural part is zero, so the
extension over the structural quotient comes from the free quiver.
Changing splittings has zero effect on relations and raw injectivity
gives the old variation. Hence the comparison m on degree-two kernels
is onto. Splitting the exact cone from the right gives projective
kernel U and the stated alternating multiplicities.

For J₀ generated by the listed derivatives, descent gives
m⁻¹(J₀) ⊆ I(J₀), where I takes the image of the substituted submodule
in the new kernel. Iterating J ↦ mI(J) increases J and stabilizes with
I(J) = U ⊕ J. This uses right exactness alone. After the two-term
comparison below, a discrepancy in the degree −2 lift is a boundary
already in the algebra with generators of degrees 0 and −1. The
correcting words have two negative letters, so their reduced derivatives
vanish. The resulting comparison represents the reduced evaluation
map by the path resolution. Two-sided reduction to H⁰ preserves the
highest nonzero cohomology of its bounded-above cone. Thus evaluation
itself is invertible, which gives full faithfulness even on unbounded
modules.

## One family of paths for both coefficients

T 1123–1333 replaces [the two prescriptions in the original argument](2026-12-12-175722-one-coordinate-paths-suffice-for-the-two-extra-degrees.md).
After exchanging the extra positions, reserve five further common
positions b, 1, 2, 3, 4 at c. The same formula serves independently
for the left and right paths. The path itself occurs at b, four tuples
are free, and position 4 also accepts a scalar multiple of the identity
at p. Six common positions at c before the exchange suffice in this
step. T still uses a very large multiplicity in the actual presentation.

I checked the following possible interactions in the elimination.

1. Scalar units give a split inclusion A₁ and a surjection B₁, with
   identities at coincident endpoints still selecting a single entry
   in the chosen row or column. All physical t coordinates are common
   after the exchange. The extra pairs with both labels different
   from p therefore cancel in isolation. The alternating multiplicity
   formula identifies the excess domain with the excess target plus U.
2. In the remaining matrix let P denote the common block and L,R
   its two off-diagonal blocks attached to the surviving extra copies.
   Using source rows, the Schur complement is
   −col(A₁,L) P⁻¹ [B₁, R], with col denoting a block column.
   In the inverse permutation, column b goes to row 1 or 2, and row b
   receives column 2, 3 or 4. Putting the negative extra path at the
   matched end reproduces each self term exactly once. This leaves
   3N free matches on the last N copies, including N/3 matches 4 to 4.
3. Reserve distinct such matches for the scalar inclusions and
   projections. For each reserved match only one end is used. The
   fixed inverse entries are realized by chains with separate interior
   copies. Left path factors multiply in product order, right factors
   in reverse order. The inverse series gives the desired signs.
   No chain runs from a selected L column to a selected R row.
   Interior positions and the other endpoints are in initial copies
   where the corresponding L or R vanishes. Hence the correction
   leaves LP⁻¹R unchanged, including products along partial chains.
4. The initial copies and chain lengths are fixed before N grows.
   With h remaining common positions outside the five, the variable
   cost in outer products is N(1 + 1/2 + 1/3 + 1/h) ≤ 7N/3 since
   h ≥ 2. The slack absorbs all fixed terms and reservations for a
   large multiple of 2, 3 and h. This yields the full desired lower
   block. The retraction at 1194–1215 fixes the old kernel V and
   kills U after cancellation, as required by the lift.

## The three layers and the correction by one cone

**Tests** (T 701–935, 1893–1911). Truncating the word resolution
by weight keeps the unique last-letter reduction, and induction
recovers the whole resolution since every generator has weight at
most two. The link cone Hom calculation has both contributions in
degree i−j before shifting. Thus the shifted sum P is presilting.
For the second image the incoming and outgoing units identify each
middle space with the external sum of copies of im Jᵢ. Simultaneous
inclusion and projection at c recover the source and terminal spaces
without a finite-dimensional argument. In the completion table at
865–869 the two middle counts add to c₀+c₂. The smallest available
count is bounded below by (z−3)ν−max kᵢ, so one whole prescribed
source or target can be reserved. Disjoint supports give zero
composite and a lift of its null homotopy exists across two layers.
Middle exactness forces the prescribed test, even if an outer column
has a higher differential.

**Fractions with an extra action** (T 386–615). The tower need not
have a common upper bound. Each stage is degreewise finite and bounded
above, so it kills the specified maps by finitely many cones. In the
filtered colimit the middle column survives from the second page
onward and must vanish. On the right one dualizes the colimit module
and the unit, using exact and faithful field duality without any
double-dual identification. For degree n, truncate first to [n,a].
The localization composite preserves upper bounds, so degrees below n
do not affect the comparison in degree n. Taking the colimit in a
recovers each individual stage. This justifies the interchange in
496–514. Compact sources now give finite roofs, including maps into
bounded-above degreewise finite targets. The kernel statement follows
by killing an identity at a finite stage. Projective covers decrease
the total cohomology dimension after semisimple reduction. Together
with the split rows and the split basic hypothesis on H⁰L this yields
essential surjectivity on perfect objects with coefficients.

**Correction** (T 618–698). Write π and q for the two localizations,
j and r for their right adjoints, U and V for their bimodules, and
Φ for right tensor by V*. Start with a perfect lift X₀ of V along π.
The fibre N of ΦX₀ → U* belongs to thick(P ⊠ L). Over
E₀ = RHom_B(P,P)ᵒᵖ the object N′ = RHom_B(P,N) is perfect with its
right L-action and evaluation recovers N. The map N′ → Φ RHom_B(P,X₀)
is invertible since πP vanishes. The target before applying Φ need
only have finite total cohomology. This is why the target generality
in the roof lemma matters.

Projective duality transfers essential surjectivity to Φ with the
E₀-action. Lift N′ and represent the indicated map by a roof.
Its middle term M gives X = cone(P ⊗ᴸ_{E₀} M → X₀). Applying π
preserves V, and applying Φ gives U* since the arrow becomes the
fibre inclusion by evaluation. For G = X ⊗ᴸ_B − with right adjoint F,
we get Fj ≃ r and GFj takes values in im j. Applying π to the actual
counit and composing with πj → 1 gives the invertible composite
counit for q ⊣ r. On im j, π detects isomorphisms. Thus the required
map itself is invertible.

This correction can also be used with E 1127–1190, 1887–1909. Its
two functors have the same split images, its link generator is
presilting, and its matrix diagrams have the required units and ample
multiplicity at c. T’s tests use only these data and the three layers.
In particular §4 does not require changing the original 17 vertices.
An [earlier repository argument](2026-12-12-170003-lifting-the-graph-by-a-correction-supported-on-the-compact-kernel.md)
also uses a single cone via compact classes and a simultaneous
localization. T uses a roof with coefficients in E₀ directly.

## Strictness, sides and finitistic dimensions

T 288–384 and 1905–1911. The top cohomology of any nonzero perfect
localization maps onto a simple, so restricted simples detect the
left orthogonal needed for the kernel. The positive multiplicities
and exactness on cohomology exclude every such simple from the second
image. In the triangular gluing, precomposition by the unit for
H ⊣ G corresponds to postcomposition by the counit for G ⊣ F.
This puts the unit cone in the kernel. Dualizing the second Hom fibre
gives the map out of t(S⁻²X) with that unit as its G component.
Factoring it as in 363–367 proves stability under inverse Serre.
The triple (Y,GY,(0,1)) for an omitted Y lies in the left orthogonal.
Membership in the right orthogonal would give both locality of GY
and invertibility of Y → FGY, contradicting omission. This proves
strictness. Choosing the summand shift first and the shift of G
sufficiently negative second kills all positive Hom groups.

T 183–284. For **left** modules the resulting left Serre functor
corresponds to right perfection of the dual. The two triangular
idempotents test the two sides separately. For initial amplitude
[−d,0], the new degree −d endomorphisms are the kernel of the map
from H⁻ᵈQ to copies of the dual of H⁰Q. Evaluating at 1 recovers a
dual basis of H⁻ᵈQ, so the kernel vanishes. Thus the extension removes
degree −d, also for d = 1. The equivalence using right modules
preserves the two Serre tests separately. At amplitude zero, right
perfection of DR gives finite **left** regular injective dimension,
and failure of left perfection gives infinite **right** dimension.

T 1914–1965. Write d = id(_R R) and Cₙ for the minimal right regular
cosyzygies, C₀ = R. Nonsplitting gives nonzero Extⁿ(Cₙ,R) by shifting
the second variable. The intervening finite injectives have projective
dimension at most d. Hence n ≤ pd Cₙ ≤ n + max(d−1,0) for n ≥ 1,
and shifting the first variable gives growth by one once pd Cₙ > d.
On the left the last dual differential of a minimal projective
resolution has radical image, with degree zero handled by a projective
summand. This proves both little finitistic assertions directly. Compare
[the earlier cosyzygy argument](../../gorenstein-symmetry-proof/notes/2026-07-31-232000-cosyzygy-boundedness-and-the-finitistic-dimension-of-the-opposite-algebra.md).

## Canonical implications

* [Claim 255](../CLAIMS.md#255-gorenstein-symmetry-fails-over-every-field)
  has `proved/literature` evidence for existence over each field and
  the two little finitistic dimensions. The stronger
  [uniform construction](2026-12-12-171142-one-finite-list-of-multiplication-tables-for-all-fields.md)
  remains `proved/agent`. T 1468–1479 explicitly permits field-dependent
  minors. The audit gives no owner check.
* T §7 gives an alternative path criterion for claim 250. T §4 gives
  an alternative proof method for claim 254. The 65-vertex construction
  by itself does not certify the 17-vertex assertion of claim 251.
