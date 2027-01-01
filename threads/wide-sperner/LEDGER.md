# Thread: wide-sperner

Status: active
Active mode: full-resolution campaign
Last updated: 2026-12-31T22:14:02+09:00 by Codex
Claim catalog: CLAIMS.md
Active state: none

Question concordance: [ENO-033–036](../enomoto-questions/notes/2026-09-12-222509-sibling-remap-and-representation-finite-ar-scope.md).

## Owner direction

The owner renewed the wide-Sperner conjecture as a positive full-resolution
campaign on 2026-09-26:
prove wide-Sperner for every representation-finite algebra over one coherent
field, initially `C`. The existing field flexibility remains. SBD is an
optional stronger route, not the target. Representation-infinite
tau-tilting-finite algebras are outside scope. The Exchange-Rule Problem and
the archived three-simple/P27 residues remain excluded as committed campaign
routes. Narrow class theorems and bounded verification do not complete the
campaign. The current mandate is
[`2026-09-26-094418-positive-campaign-mandate.md`](notes/2026-09-26-094418-positive-campaign-mandate.md);
the three July 11 mandate notes preserve the earlier scope corrections.

The owner's current requested direction is to seek a reduction to a
representation-theoretic conjecture about bricks or related module structure,
so that the target has meaning beyond its Sperner formulation. Claim 50
supplies a concrete sufficient Hom-counting nondegeneracy assertion; proving
that assertion, or connecting it to an established categorical theorem,
remains part of the existing target rather than a new campaign.

## Conventions

- In the active target, `A` is representation-finite and `n=#simples`; wider tau-tilting-finite or Coxeter examples are stress tests only.
- `wide(A)` is ordered by inclusion and identified with semibricks by `W=Filt(S(W))`; `rk(W)=|S(W)|` and its Whitney numbers are `w_i`.
- `wide(A)` is the core label order of `tors A`; it is `Psi(W)` for preprojective Coxeter examples and `NC(W)` for hereditary Dynkin examples.
- SBD means a symmetric Boolean decomposition as a subposet.  `SBD => SCD => Peck => strongly Sperner`; failure of SBD is not failure of ID 29.
- A P1 core has no free ambient-simple member; its fiber is the induced Boolean lattice obtained by adjoining simples outside its support.  `delta(C)=rk(C)-|supp(C)|/2`.
- Claim 44 uses a larger Boolean family: fix the entire non-simple part `C`, let `H(C)` be its top-and-socle support, and adjoin any ambient simples outside `H(C)`. Its center is `n/2+|C|-|H(C)|/2`; this is distinct from the P1 center.
- In the archived `n=3` language, full bricks have no simple partner; hermits have no brick partner; coatoms are Serre, mixed, or deep.
- Algebra data may come only from the owner's Kotlin FD-applet or QPA under the recorded idioms.  The FDB-Applet fork and its suspect 231-case dataset are banned; no hand-rolled algebra arithmetic.

## Current theory map

Rank symmetry and unimodality are now exact-source checked in AHIKM.
The main conjecture is equivalent to perfect endpoint matchings between
symmetric ranks. The intervening routing is proved without a demand bound:
in every finite graded 2-thick lattice, a comparability matching can be
replaced by vertex-disjoint saturated chains after target re-pairing.
Wide lattices satisfy the hypotheses, so larger locks, outside-path
occupation, and termination no longer constitute a separate gap.

The remaining theorem is Hall's inequality for the symmetric-rank
comparability graph, using structure specific to wide subcategories.
Three previously open operator and subgraph routes are now refuted over
every field `k` within the representation-finite scope:

- **Automorphism-invariant matrix no-go (Claim 51, refuting Claims 41 and 50).**
  On the 5-vertex 3-diamond poset incidence algebra `A_(3d)` (representation-directed,
  22 bricks, `W=(1,22,77,77,22,1)`), the `8` splits of `P_1` form `4` `S_3`-orbits
  of maximal semibricks whose entire rank-3 neighborhood consists of `12` octahedron
  edges forming `3` `S_3`-orbits. Consequently, NO `S_3`-equivariant linear map
  `F^(wide_2) -> F^(wide_3)` supported on `U subset V` can be invertible over any
  field `F`. This explicitly refutes universal strong Lefschetz for Claim 41's
  raising operator `L_c = U_G + c U_S` (`rank 76/77` over `Q(c)`), universal
  `Q(t)`-invertibility for Claim 50's Hom-counting matrix `H_p(t)` (`rank 76/77`
  over `Q(t)`), and even symmetry-breaking separable vertex-weighted operators
  `sum_M x_M U_(G,M) + sum_B y_B U_(S,B)`. In contrast, an `Aut(A)`-invariant
  **fractional matching** (`w(U,V) >= 0`) encounters no orbit-count obstruction.
- **Refutation of `O5` (`U_G union U_S`) and survival of the three-shadow union
  `U_G union U_(G*) union U_S` (Claim 52).** Over every field `k`, the monomial
  gentle algebra `A_n^(gentle) = k(1 <-> ... <-> n)/(a_i b_i, b_i a_i)` is
  representation-finite with `2^(n+1)-n-2` thin bricks and `wide(A_n^(gentle)) cong Psi(A_n)`.
  For all `n >= 7` (and already at `n = 6` with `116/120`, Hall cut `40 > 36`),
  `U_G union U_S` fails Hall at `p = 1` (non-uniserial bricks have `deg_(U_S)=0`,
  while `2^(n-1)-n` coatoms have `deg_(U_G)^- = 0`). Every proper two-shadow
  sub-union of `{U_G, U_(G*), U_S}` fails on representation-finite algebras,
  whereas the symmetric three-shadow union `U_G union U_(G*) union U_S` (adding
  the dual cogen-minimal `tau^(-1)`-rigid shadow `G*`) passes 100% of all tested
  representation-finite algebras and Coxeter shard intersection orders (up to
  `Psi(A_10)`, `Psi(B_7)`, `Psi(D_8)` with `|L|=5528`).

Claim 40 now gives two-sided Kruskal--Katona bounds for entire families,
using globally injective encodings by simple objects and by gen-minimal
tau-rigid perpendicular generators. Put
`H(n,i)=sum_(r=0)^i C(n-2r,i-r)`. Families of at most `H(n,i)` members
satisfy endpoint Hall on both sides, and `w_i<=2H(n,i)` suffices for the
whole rank pair. These bounds do not cover unrestricted rank sizes.

Claim 42 connects the encodings through brick Newton-polytope classes.
Their semibrick products and the perpendicular-generator monomials are
integral bases with a unitriangular pairing. It proves Hall without a
family-size bound for families closed under matched subquotients of their
simple bricks. The unresolved families need not have this closure property.
Replacing arbitrary families by closed ones of the same size without
enlarging their neighborhoods is already impossible in hereditary A4.
Claim 43 makes restriction to each wide a strict filtered surjection,
with the expected projection on leading semibrick monomials. Simultaneous
restriction kernels fail that compatibility even on the outfork, where
the restriction maps also cannot be made functorial by choosing cones.
Multiplication in the Newton-product basis also fails: every supported
linear class on the outfork has singular opposite-rank maps. Its product
with the field excludes even separate endpoint multipliers in that basis.

Claim 41's specified raising operator `L_c = U_G + c U_S` retains its
proved support and product-closure formula, but its universal Lefschetz
property is now refuted over every field by Claim 51 (`A_(3d)`, rank `76/77`).

The sincere semibrick formula of brick-semibrick-bicompact:140 settles
the Möbius questions W1 and W3 in Claim 22. [Claim 53](notes/2026-12-22-231109-counting-overcategories-by-the-semibrick-link.md)
counts coatoms over each wide, including joins of families, using support
and Hom-orthogonality. It also counts flags with Serre steps weighted twice.
Control of the union of the coatom neighborhoods remains open.

Claim 44 coarsens the P1 Boolean partition by using all ambient simple
partners. The [local h-polynomial](notes/2026-12-22-225335-top-and-socle-supports-as-local-h-vectors.md)
of each triangulated corner orthant counts non-simple parts by size
with top and socle supports fixed separately. These counts are symmetric
and unimodal. Every source family whose
Boolean families have centers at or above `n/2` satisfies endpoint Hall,
without a size bound. If every nonsimple brick has at most two distinct
simple classes in its top and socle, the partition itself is symmetric
Boolean. In general, containments between its different families are
still needed; their numerical data and the SMC mirror do not supply them.
The natural face-ring multiplication
route fails even with separate higher-degree multipliers: adding an
isolated simple to the out-fork gives a middle-degree obstruction.
Claim 45 gives an induction step by deleting a nonsimple
projective-injective module. A nonbrick deletion preserves the wide
poset; a brick deletion partitions it into the wide posets of a
socle quotient and a two-vertex deletion, with compatible rank centers.
Strong Sperner transfers from the smaller algebras. This also proves
strong Sperner for the commutative square over every field.
Claim 46 extends transfer to every radical quotient for which each
affected brick has a greatest wide in which it is simple. This includes
pairwise Hom-orthogonal affected sets and also allows nonzero Hom and
Ext between affected bricks. Partitioning by the entire affected simple
set `E` gives corner-quotient pieces with `n-2|E|` simples and rank
shift `|E|`; all centers agree. Thus a counterexample minimal in
`(#simples, basic-algebra dimension)` is connected, has no
projective-injectives, and has every nonzero radical ideal affecting
a brick with several maximal wides in which it is simple. Such a brick
admits a nonsplit extension with a Hom-orthogonal brick whose middle
term is a longer affected brick.

For an arbitrary radical quotient removing `m` bricks, claim 46 gives
Boolean families of new wides from any new rank up to one of the `m`
new coatoms, and down to a new atom. In a minimal counterexample,
claim 47 localizes any deficient cut to the new layer of every smaller
radical quotient. The nonambient simple bricks on each side of the cut
and on each complement must be jointly faithful. The outer rank-pair
matching transfers when the ideal affects at most two bricks.

Claim 48 supplies another smaller module category: choose a longest
brick `S` within a component of the affected-brick graph, with edges
given by nonzero Hom in either direction. Its two-sided Hom-orthogonal
category is wide, of rank at most `n-2`; the same holds for the common
orthogonal of any nonempty union of components. Under the smaller-rank
induction hypothesis, all target families having `S` as a simple object
satisfy downward Hall within that factor. Claim 46 now uses Serre
corners and their induced radical ideals to combine the stars whenever
each has a greatest member; the orthogonal categories need not be wide.
Multiple maximal members in an affected brick's star remain the
obstruction to this partition argument. Transfer for general radical
quotients and the campaign conjecture remain open.

Claim 49 describes this obstruction when exactly two bricks are affected,
over `C`. If the shorter brick `S` has no greatest star member, its two
maxima are the two new coatoms. Exactly one contains the longer brick
`T`, and their intersection has rank `n-2`. Up to duality, a unique
Hom-orthogonal brick `X` gives a nonsplit extension of `S` by `X`
with middle term `T`. Two smaller module categories
`B,E`, each of rank `n-2`, describe the two shorter-brick stars. Their
overlap and the longer-brick star are copies of the same smaller
wide poset `wide(D)`, giving `w_A=w_(A/I)+t w_B+t w_E`.
The cross-family containments are determined, and the longer-brick
star pairs with the common `S,X`-star in a centered product
`wide(D) times {0<1}`. Pure new-layer matching inside `P_new` is now
refuted over every field `k` on a 7-vertex `rad^2 = 0` algebra (`87/88`
at `p = 3`; its `B`-remainder `R_B` also fails `21/22` on a 5-vertex
`rad^2 = 0` algebra), so any valid proof of two-brick transfer must use
cross-boundary containments from `P_new` into `wide(A/I)`.

[Claim 54](notes/2026-12-22-233601-attaching-a-type-a-path-at-a-sink-or-source.md)
provides such containments for the fork in that example. It transfers
strong Sperner when attaching any hereditary path at a source or sink
with the paths through the junction killed. This gives SBD for
radical-square-zero algebras on oriented forests of indegree and
outdegree at most two. The marked-vertex decomposition uses the path
side of the attachment. The five-vertex remainder shows why the same
decomposition on an arbitrary side would need a separate argument.
[Claim 55](notes/2026-12-22-235013-two-marked-vertices-and-a-sign-choice.md)
permits two marks of opposite signs on a hereditary path and gives
a sign criterion for a union of separated paths, allowing cycles
in the original quiver. [Claim 56](notes/2026-12-23-001229-quotients-of-a-doubled-line-and-successive-sign-choices.md)
allows defaults depending on earlier choices, covering underlying
pseudoforests with all single-copy induced quivers unions of paths.
It also gives compatible SBDs for all quotients of the gentle doubled
line in Claim 52 preserving the full directed path in one direction.

[Claim 57](notes/2026-12-31-215833-a-boolean-decomposition-preserving-every-path-in-one-direction.md) gives an SBD for every orientation
of a hereditary path preserving all path uses in a chosen direction.
It covers quotients killing paths in that direction and endpoint
attachments with relations on the marked side. Exact use of both
directions cannot always be preserved, already for a fork.

[Claim 58](notes/2026-12-31-220633-one-marked-vertex-for-every-hereditary-algebra-of-type-d.md) extends the marked decomposition
and both transfers of Claim 54 to type D. The oriented forest
case includes radical-square-zero algebras whose groups of arrows
under sharing a head or a tail all have type A or D.

[Claim 59](notes/2026-12-31-221402-symmetric-chains-at-a-marked-dynkin-vertex-and-on-pseudoforests.md) gives symmetric chains at every
hereditary Dynkin source or sink, using [19 finite exceptional
cases](../../results/wide-sperner/marked_exceptional_chains.md).
Thus for strong Sperner and symmetric chains the pseudoforest
result needs no separated path condition. It suffices that the
algebra be representation-finite and kill all length-two paths
with distinct endpoints.

## Durable claims

Exact statements, statuses, and evidence for 59 current claim IDs are in
[`CLAIMS.md`](CLAIMS.md). Historical notes and ledger-row references retain
the claim numbering of their own checkpoint.

## Current opportunities

| ID | Question | Current leverage | Exact obstruction | Best next discriminator |
|---|---|---|---|---|
| O1 | Prove symmetric-rank endpoint Hall for every representation-finite `A`. | IDs 32--33 remove routing; IDs 40, 42 and 44 give family inequalities. IDs 45--48 give quotient reductions and faithful-cut restrictions. ID 49 classifies the two-brick coatom overlap. | Pure new-layer matching inside `P_new` fails (`87/88` on the 7-vertex `rad^2 = 0` witness in ID 49); `R_B` alone fails (`21/22`). Any two-brick transfer proof must cross the quotient boundary into `wide(A/I)` (e.g., via `(T2)` brick-splitting). | Incorporate cross-boundary `P_new -> wide(A/I)` edges into the Claim 49 cut analysis, or bypass radical-quotient induction via global shadow/lattice methods. |
| O3 | Search a structurally new representation-finite family for failure of Hall. | Endpoint maximum matching decides each linkage size exactly; ID 32 gives an antichain certificate. New high-brick gentle (`A_n^(gentle)`), non-SB `rad^2 = 0`, poset, and hybrid families all pass full Hall. | Existing string, Dynkin-quotient, gentle, non-SB `rad^2 = 0`, poset, trivial-extension, and Coxeter families all pass; another bounded positive census does not resolve the target. | Target non-SB algebras combining high maximal-semibrick density with asymmetric `g`-fan / `g*`-fan overlap. |
| O4 | Control the remaining deficit using top and socle support. | ID 44 gives larger Boolean families, an explicit unmatched-count bound, and palindromicity at each fixed top-and-socle support. | Numerical agreement between opposite-center families does not provide containments between them. Intermediate extension from a corner preserves Hom spaces but need not preserve wide inclusion. | Find categorical containment moves between these families and prove they provide extra expansion (e.g., for all representation-finite `rad^2 = 0` algebras). |
| O7 | Prove matching in the symmetric three-shadow union `U_G union U_(G*) union U_S`. | ID 52 refutes every proper two-shadow sub-union (`U_G union U_S`, `U_(G*) union U_S`, `U_G union U_(G*)`) on representation-finite algebras, while `U_G union U_(G*) union U_S` passes 100% of all tested rep-finite algebras and Coxeter groups up to `Psi(A_10)`, `Psi(B_7)`, `Psi(D_8)` (`5528/5528`). | No universal three-complex Hall proof yet; requires relating the `g`-fan `G`, dual `g*`-fan `G*`, and semibrick complex `S`. | Either prove a universal Hall bound for `U_G union U_(G*) union U_S` (starting with `n = 3` or `A_n^(gentle)`), or find a high-rank non-self-dual witness where it fails. |
| O8 | Construct an `Aut(A)`-invariant fractional matching `w(U,V) >= 0` or a classification-free `n = 3` proof via `Hasse(tors A)` / `(T1)+(T2)`. | ID 51 kills all `Aut(A)`-invariant linear maps supported on `U subset V`, whereas `Aut(A)`-invariant fractional matchings have zero symmetry obstruction. Both `(T1)+(T2)` reachability matching and `n = 3` `U_G union U_(G*)` / `U_G union U_S` pass 100% (including all 52 3-regular congruence quotients of `Weak(B_3), Weak(H_3)`). | At `n = 3`, `H_G` is planar and `H_S` has at most one triangle (`{S_1, S_2, S_3}`), yet a direct Hall proof coupling them (or a canonical fractional flow on `wide(A)`) is not yet proved. | Prove classification-free `wide-Sperner` for all `n = 3` tau-tilting finite algebras via `Hasse(tors A)` / `U_G union U_(G*)`, or construct a canonical nonnegative fractional matching `w(U,V) >= 0`. |

(Closed routes: `O2` [Claim 41 `L_c`], `O5` [`U_G union U_S`], and `O6` [Claim 50 `H_p(t)`] are refuted over every field `k` within the representation-finite scope; see Claims 41, 50, 51, 52.)

## Corrections and durable obstructions

- **Automorphism-invariant matrices, `L_c` (`O2`), `H_p(t)` (`O6`), and separable
  `(x_M, y_B)` operators are refuted over every field `k`** on the 5-vertex
  representation-directed 3-diamond poset incidence algebra `A_(3d)` (Claims 41, 50, 51):
  the `8` splits of `P_1` form `4` `S_3`-orbits whose entire rank-3 neighborhood
  consists of `12` octahedron edges forming `3` `S_3`-orbits (`4 > 3`). Any valid
  proof of wide-Sperner must therefore either break `Aut(A)` symmetry in a
  non-coboundary way, use combinatorial/matching/fractional-matching methods (where
  `Aut(A)`-invariant nonnegative weights have no orbit-count obstruction), or use
  linear maps not supported strictly on `U subset V`.
- **`O5` (`U_G union U_S`) and every proper two-shadow sub-union of
  `{U_G, U_(G*), U_S}` are refuted over every field `k` within the
  representation-finite scope** (Claim 52): `A_n^(gentle)` realizes `Psi(A_n)` as
  a representation-finite monomial gentle algebra and breaks `U_G union U_S` for
  all `n >= 6` (`116/120` at `n = 6`, Hall cut `40 > 36`; direct bound
  `|N_(O5)(X_0)| <= (3/2) 2^n - 2 < 2^(n+1) - n^2 - n - 2 = |X_0|` for all `n >= 7`).
  The symmetric three-shadow union `U_G union U_(G*) union U_S` repairs all tested
  failures and remains open.
- **Pure new-layer gluing inside `P_new` fails for Claim 49's two-brick radical
  quotients over every field `k`**: a 7-vertex representation-finite `rad^2 = 0`
  algebra has a two-brick ideal `I = (6->7)` whose `P_new` has maximum internal
  matching `87/88` at `p = 3` (inheriting `21/22` from `R_B` on `rad2_5_nonSB`).
  Cross-boundary containments from `P_new` into `wide(A/I)` (e.g. `(T2)`
  brick-splitting) are necessary even for two-brick quotients.
- NMP, SBD, and SCD are sufficient or stronger structures, not the campaign
  target.  Their failure is not a counterexample to claim 29; a genuine
  failure needs a deficient symmetric linkage/min-cut and the paired
  antichain and algebra certificates.
- Pure layer-Hall, end peeling, and direct SMC/P2 mirror-fiber routing
  are refuted. P1/P2 numerical or core-fiber
  data alone do not force Sperner; a global `Delta_k` assertion merely
  renames the target without an independent local theorem.
  The archived purported refutation of quotient-partition SBD used
  the wrong old/new partition and a full-interval-only search.
  Claim 20 gives an all-field outfork SBD respecting the correct
  quotient partition. This correction does not reverse the separate
  pure layer-Hall failures: partition-preserving matching is not
  universal. Claims 45--46
  prove it for projective-injective deletion and radical quotients
  whose affected simple-object stars each have a greatest member. The
  partition uses a wide's simple objects, not all its member modules;
  the quotient part can contain the whole category.
- Claim 48 takes maximality within an affected-brick Hom component
  in the original module category. Repeatedly deleting the longest
  remaining brick does not
  preserve its hypothesis; the next Hom-orthogonal category can fail
  to be wide, already on the outfork.
- Abstract local and topological substitutes are insufficient: Boolean
  proper lower intervals, rank-one linkage, EL-shellability,
  Cohen--Macaulayness, balanced coloring, and chamber connectivity all admit
  models with deficient higher cuts.
- The Serre upper intervals in claim 44 are wide lattices of corner
  algebras, but arbitrary upper intervals need not be rank-symmetric.
  Claim 22 now has an analytic commutative-square witness with relative
  rank vector `(1,6,5,1)`, excluding even an abstract tau-tilting finite
  wide-lattice model for every upper interval.
- The fixed natural face-ring construction fails even when only symmetric
  endpoints must be supported and each rank pair may use its own
  homogeneous multiplier. The five-simple product obstruction in claim 37
  is not a counterexample to wide-Sperner. Arbitrary graded basis freedom
  remains circular.
- The specific Poincare-dual gen-minimal basis labelled by perpendicular
  categories also fails as a uniform multiplication construction. A
  supported non-nef class works on the outfork, but no nonzero supported
  linear class exists on the recorded preprojective A4 fan. Its product
  with the field excludes separate degreewise multipliers in that dual
  basis. This does not invalidate claim 41's independently defined operator.
- In the Newton-product basis, every supported linear multiplier on the
  outfork has square rank at most six between the eight-dimensional
  degrees one and three, and fourth power zero. The outfork times the
  field excludes separate endpoint multipliers in this basis as well.
  The analytic field-independence check and rational coefficient
  certificate are separate evidence in claim 37.
- Claim 42's positive intersection matrix only forces a rank-`p` wide
  inside the target whose simples are matched subquotients of the source
  simples. It need not force containment of the source itself. Neither
  the Newton basis nor its quadratic degeneration automatically transfers
  hard Lefschetz to the wide-inclusion order.
- Individual Newton restrictions are strict for the length filtration,
  but their kernel intersections need not commute with associated grading.
  Claim 43's outfork witness also excludes selecting toric restrictions
  that compose across all wide inclusions. These are obstructions to
  geometric gluing, not failures of endpoint Hall.
- Fixed endpoint routing and free target-set routing are different. The
  frozen six-pair statement is false; free target-set routing is proved for
  any number of feasible demands by claim 33. Further local lock
  classifications concern stronger prescribed-pair algorithms.
- Claim 1 is now `proved/literature`. Apply the recorded runtime,
  active-fiber, mutation-connectivity and packet corrections literally.
- Do not use the Exchange-Rule/old three-simple package, the banned
  FDB-Applet fork, or its suspect 231-case dataset.  New counterexamples
  require owner-applet/QPA algebra data and independently checkable linkage
  or antichain certificates.
