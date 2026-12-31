# Durable claims: grothendieck-monoid-cancellation

### 1. Exact-category Grothendieck monoids are reduced

Status: proved/literature

Statement: For every skeletally small exact category `E`, `[X]=0` in `M(E)`
holds only for `X=0`; consequently `M(E)` is reduced.

Evidence:

- Enomoto, *The Jordan--Hölder property and Grothendieck monoids of exact
  categories*, arXiv:1908.05446v3, Proposition 3.3; local TeX
  `references/items/arxiv/1908.05446v3/source/arxiv-source.tex`, lines 903--916.
- `notes/2026-08-11-093643-initial-literature-boundary.md`

Dependencies: none

### 2. The cancellative quotient is the positive Grothendieck cone

Status: proved/literature

Statement: For every skeletally small exact category `E`, the natural map
`M(E) -> K_0(E)` induces an isomorphism from the largest cancellative quotient
`M(E)_can` onto `K_0^+(E)={ [X] : X in E }`.

Evidence:

- Enomoto, *The Jordan--Hölder property and Grothendieck monoids of exact
  categories*, arXiv:1908.05446v3; local TeX
  `references/items/arxiv/1908.05446v3/source/arxiv-source.tex`, lines 975--988
  and 3325--3338.
- `notes/2026-08-11-093643-initial-literature-boundary.md`

Dependencies: none

### 3. Dimension-vector identification in the perpendicular realization

Status: proved/literature

Statement: If an exact category `E` is exactly equivalent to `{}^perp U` for a
module `U` of finite injective dimension over an Artin algebra `Lambda`, then
the induced comparison identifies `M(E)_can` with the monoid of dimension
vectors of modules in `{}^perp U`. Functorially finite torsion classes and
torsion-free classes admit such a realization; hence this applies throughout
the representation-finite campaign scope, with the dimension-vector
coordinates interpreted through the stated realization.

Evidence:

- Enomoto, *The Jordan--Hölder property and Grothendieck monoids of exact
  categories*, arXiv:1908.05446v3; local TeX
  `references/items/arxiv/1908.05446v3/source/arxiv-source.tex`, lines 1273--1322
  and 1366--1380.
- `notes/2026-08-11-093643-initial-literature-boundary.md`

Dependencies: none

### 4. Representation-finite hereditary extension-closed subcategories are dimension-vector monoids

Status: proved/agent

Statement: Let `k` be any field, let `H` be a representation-finite
finite-dimensional hereditary `k`-algebra, and let `E` be a full additive
subcategory of `mod H` closed under direct summands and extensions. Then the
composition-dimension map induces an isomorphism
`M(E) -> { dim X : X in E }`. In particular, this holds for every torsion class
and torsion-free class, and `M(E)` is cancellative.

Evidence:

- `notes/2026-08-11-160934-hereditary-and-radical-square-zero-all-fields.md`
- `notes/2026-08-11-155607-arbitrary-field-dynkin-rigidification.md`
- `notes/2026-08-11-103346-dynkin-degeneration-proof.md`
- `notes/2026-08-11-150301-algebraically-closed-dynkin-and-component-reduction.md`
- `notes/2026-08-11-101537-type-a-cancellativity.md`
- Auslander--Reiten--Smaloe, *Representation Theory of Artin Algebras*,
  Cambridge Studies in Advanced Mathematics 36, Cambridge University Press,
  1995, Chapter VIII, Lemma 3.2, Theorem 5.5, Lemma 6.1, and Theorem 6.3(b);
  local extraction
  `references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`,
  lines 13608--13665 and 14621--14755, visually checked on PDF pages 284--285
  and 304--307.
- Bongartz, *On Degenerations and Extensions of Finite Dimensional Modules*,
  Advances in Mathematics 121 (1996), 245--287; local derivative
  `references/derived/text/bongartz-degenerations-extensions.txt`, lines 15--31,
  192--200, and 793--826.
- Cerulli Irelli--Esposito--Fang--Fourier, *Specialization map for quiver
  Grassmannians*, arXiv:2206.10281v2; local TeX
  `references/items/arxiv/2206.10281v2/source/arxiv-source.tex`, lines 176--215,
  restating Bongartz's description of minimal Dynkin degenerations.
- Igusa--Orr--Todorov--Weyman, *Modulated semi-invariants*,
  arXiv:1507.03051v2; local TeX
  `references/items/arxiv/1507.03051/source/arxiv-source.tex`, lines 500--572,
  591--621, and 629--710.

Dependencies: none

### 5. Nakayama torsion(-free) monoids are free

Status: proved/literature

Statement: Let `Lambda` be a Nakayama artin algebra. Every torsion class and
every torsion-free class in `mod Lambda` satisfies the Jordan--Hölder property.
Consequently, its Grothendieck monoid is the free commutative monoid on its
relative simple objects and, in particular, is cancellative.

Evidence:

- Enomoto, *The Jordan--Hölder property and Grothendieck monoids of exact
  categories*, arXiv:1908.05446v3; local TeX
  `references/items/arxiv/1908.05446v3/source/arxiv-source.tex`, lines 1081--1124
  and 1408--1495.

Dependencies: none

### 6. Markov bases give a finite cancellation criterion

Status: proved/agent

Statement: Let `A` be a representation-finite finite-dimensional algebra and
`F` a torsion-free class in `mod A`, with relative simples `S_1,...,S_r`.  Let
`D:N^r -> N^n` be their ambient dimension-vector map and let `B` be any Markov
basis for the nonnegative fibers of `D`.  Then `M(F)` is cancellative if and
only if `[S^(b^+)]=[S^(b^-)]` for every `b=b^+-b^-` in `B`.  Each such equality
is decidable in the finite graph of objects of that dimension whose edges are
exact replacements of a middle term by the direct sum of its ends.  The dual
criterion holds for torsion classes.

Evidence:

- `notes/2026-08-11-114009-markov-fiber-criterion-and-census.md`

Dependencies: 3

### 7. The GF(2) Markov-fiber battery is cancellative

Status: verified-computationally

Statement: For every torsion class and torsion-free class of each of the 36
named representation-finite `GF(2)` algebras in the durable Markov-fiber
battery, the ambient dimension-vector map identifies the Grothendieck monoid
with its dimension-vector monoid.  The exact scope is 65 algebra sides, 8,652
torsion-free-class/side pairs, and 2,664 Markov relations; it includes both
sides of every non-self-opposite presentation.

Evidence:

- `notes/2026-08-11-114009-markov-fiber-criterion-and-census.md`
- `../../results/grothendieck-monoid-cancellation/markov_fiber_census_f2.md`
- `../../data/grothendieck-monoid-cancellation/markov_fiber_census_f2.json`
- `../../experiments/grothendieck-monoid-cancellation/markov_fiber_census.py`

Dependencies: 6

### 8. Classified GF(2) Brauer and radical-square-zero strata are cancellative

Status: verified-computationally

Statement: The Grothendieck monoid of every torsion class and torsion-free class
is cancellative for each `GF(2)` algebra in the following closed strata: every
planar marked Brauer tree algebra with exactly four or five edges and
exceptional multiplicity at most two; every connected basic
radical-square-zero algebra with exactly three vertices and Dynkin separated
quiver; and every such four-vertex algebra for which the separated Dynkin
components have at most 20 positive roots in total.  The exact scope is 241
algebra sides, 15,680 torsion-free-class/side pairs, and 3,996 Markov relations.

Evidence:

- `notes/2026-08-11-123238-brauer-and-radical-square-zero-strata.md`
- `../../results/grothendieck-monoid-cancellation/family_strata_markov_f2.md`
- `../../data/grothendieck-monoid-cancellation/family_strata_markov_f2.json`
- `../../experiments/grothendieck-monoid-cancellation/markov_fiber_census.py`

Dependencies: 6

### 9. Representation-directed cancellation is a cross-component problem

Status: proved/agent

Statement: Let `k` be algebraically closed, let `A` be a basic
representation-directed finite-dimensional `k`-algebra, and let `E` be a full
additive subcategory of `mod A` closed under direct summands and extensions.
If `X,Y in E` have the same dimension vector and lie in the same irreducible
component of the corresponding representation variety, then `[X]=[Y]` in
`M(E)`. Consequently, noninjectivity of the dimension-vector map for `E` can
only compare objects in distinct irreducible components.

Evidence:

- `notes/2026-08-11-150301-algebraically-closed-dynkin-and-component-reduction.md`
- Bongartz, *On Degenerations and Extensions of Finite Dimensional Modules*,
  Advances in Mathematics 121 (1996), 245--287; local derivative
  `references/derived/text/bongartz-degenerations-extensions.txt`, lines 15--31,
  192--200, and 793--826.

Dependencies: none

### 10. Representation-directed monoid fibers are connected Hom-orthogonal components

Status: proved/agent

Statement: Let `k` be algebraically closed, let `A` be a basic
representation-directed finite-dimensional `k`-algebra, and let `F` be a
torsion-free class in `mod A`. For every dimension vector `d` and
`X,Y in F(d)=Rep_A(d) cap F`, equality `[X]=[Y]` in `M(F)` holds if and only
if `X` and `Y` lie in the same connected component of `F(d)`. Consequently,
`M(F)` is cancellative if and only if every nonempty `F(d)` is connected. If
`T_0` is an additive generator of the corresponding torsion class, then
`F(d)={M:Hom_A(T_0,M)=0}` is open. The dual criterion holds for torsion
classes.

Evidence:

- `notes/2026-08-11-151914-connected-orthogonal-locus-criterion.md`

Dependencies: 3, 9

### 11. One-sided arrow and node elimination; node-hereditary and node-Nakayama cancellativity

Status: proved/agent

Statement: Let `k` be any field, let `A` be a basic finite-dimensional
`k`-algebra with radical `r = rad A`, and let `F` be a torsion-free class in
`mod A`. For any vertex `v`: if `S_v notin F` and `alpha in e_v r` satisfies
`r alpha = 0`, then `A alpha A` annihilates `F`; if `S_v in F` and
`B_v <= r e_v` is a right `(e_v A e_v)`-submodule with `B_v (e_v r) = 0`, then
`F cap mod(A / A B_v A) -> F` induces a dimension-preserving surjection
`M(F cap mod(A / A B_v A)) ->> M(F)`. Consequently, if `A` is
representation-finite and its Martinez-Villa node-splitting `A^ns` at a set of
nodes (`r e_v r = 0`) is a direct product of hereditary and Nakayama blocks (in
particular, if `(rad A)^2 = 0`), then for every torsion class or torsion-free
class `E` in `mod A`, the composition-dimension map induces an isomorphism
`M(E) -> { dim X : X in E }`, and `M(E)` is cancellative.

Evidence:

- `notes/2026-11-21-091053-symmetric-socle-and-node-arrow-elimination.md`
- `notes/2026-08-11-160934-hereditary-and-radical-square-zero-all-fields.md`
- `notes/2026-08-11-155607-arbitrary-field-dynkin-rigidification.md`
- `notes/2026-08-11-152928-radical-square-zero-cancellativity.md`
- Auslander--Reiten--Smaloe, *Representation Theory of Artin Algebras*,
  Cambridge Studies in Advanced Mathematics 36, Cambridge University Press,
  1995, Chapter X, Section 2, Theorem 2.6, published page 351; local extraction
  `references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`,
  lines 17312--17336, visually checked on PDF page 361.

Dependencies: 4, 5

### 12. Symmetric socle reduction and all-length Brauer-line cancellativity

Status: proved/agent

Statement: Let `k` be any field and let `A` be a finite-dimensional symmetric
`k`-algebra without simple blocks, with `Abar = A / soc(A)`. For every
torsion-free class `F` in `mod A`, the exact inclusion `F cap mod Abar -> F`
induces a composition-dimension-preserving surjection
`M(F cap mod Abar) ->> M(F)` (and dually for torsion classes); hence
cancellativity over `Abar` implies `M(E) ~= { dim X : X in E }` over `A`. In
particular, every Brauer tree algebra and every representation-finite symmetric
special biserial algebra reduces to a representation-finite string algebra, and
every Brauer line algebra of arbitrary length `n >= 1` with multiplicity `m = 1`
(or endpoint multiplicity `m = 2`) has `M(E) ~= { dim X : X in E }` and is
cancellative over every field.

Evidence:

- `notes/2026-11-21-091053-symmetric-socle-and-node-arrow-elimination.md`

Dependencies: 11

### 13. Universal Hom-nonvanishing and relative-simple extreme rays over tau-tilting finite algebras

Status: proved/agent

Statement: Let `k` be any field and let `A` be a finite-dimensional tau-tilting
finite `k`-algebra. For any nonzero modules `X, Y in mod A` with proportional
composition-multiplicity vectors `a * dim X = b * dim Y` (`a, b > 0`),
`Hom_A(X, Y) != 0`. Consequently, for every torsion-free class `F` in `mod A`
(and dually for torsion classes): every relative simple `S in Simp(F)` is a
brick and every nonzero morphism `S -> Z` (`Z in F`) is injective; the relation
`S_1 <= S_2 <=> Hom_A(S_1, S_2) != 0` makes `Simp(F)` a finite poset; no two
nonisomorphic relative simples have equal or proportional dimension vectors; and
no relative-simple dimension vector `dim S_0` lies in the positive rational cone
of `{ dim S : S in Simp(F), S !~= S_0, length(S) <= length(S_0) }` (in
particular, no Markov relation has a single relative simple on one side).

Evidence:

- `notes/2026-11-21-091053-tau-tilting-hom-nonvanishing-and-relative-simple-extreme-rays.md`

Dependencies: none

### 14. Arbitrary additive arithmetic on a Kronecker dimension ray

Status: proved/agent

Statement: Let k be any field and Q the three-arrow Kronecker quiver with
all arrows 1 -> 2. For every nonempty finite D contained in the positive
integers, there is a torsion-free class F_D in mod kQ generated by the
modules M_n=(I_n,C_n,E_11), n in D, such that
`{r >= 0 : (r,r) in dim F_D}` is exactly the additive monoid generated by D.
Here C_n is the cyclic permutation matrix and modules use row actions.
The dimension monoid is affine with generated group Z^2, and F_D is not
functorially finite. In particular D={2,3} gives a nonnormal dimension monoid.

Evidence:

- `notes/2026-10-02-174714-dimension-monoid-holes-and-tame-boundary.md`
- `../../results/grothendieck-monoid-cancellation/kronecker_ray_witness.md`

Dependencies: none

### 15. Canonical scaling forces universal subobjects and tame saturation

Status: proved/agent

Statement: Let k be algebraically closed, Q a finite acyclic quiver, and d a
nonnegative dimension vector whose canonical decomposition has only real or
isotropic Schur summands. For every integer m>=1, every kQ-representation of
dimension m*d has a subrepresentation of dimension d. Consequently, for a
Dynkin or extended Dynkin quiver, the dimension monoid of every full additive
submodule-closed subcategory is saturated in its generated group. No
functorial-finiteness or characteristic-zero assumption is required.

Evidence:

- `notes/2026-10-02-180125-tame-saturation-is-a-standard-corollary.md`
- Derksen--Weyman, arXiv:math/0608288v2, Theorem 2.14 (Schofield's scaling
  theorem), together with the proper incidence projection in the note.

Dependencies: none

### 16. Torsion(-free) Grothendieck monoids over tau-tilting finite Artin algebras are dimension-vector monoids

Status: proved/agent

Statement: Let `A` be an Artin algebra in which every torsion class in `mod A`
is functorially finite; in particular, let `A` be any representation-finite
Artin algebra or any finite-dimensional tau-tilting finite `k`-algebra over any
field `k`. Then: (1) for every torsion pair `(T, F)` in `mod A`, every nonzero
`tau_0 in T`, and any `K, Q in F` with `dim K = dim Q + dim tau_0`, there
exists `K' in F(dim K)` with `Hom_A(K', tau_0) != 0`; (2) more generally, for
any torsion-free class `F <= mod A` such that `A / ann_A(F)` has Property (H)
(`dim U = dim V != 0 => Hom(U, V) != 0`, automatic when `A / ann_A(F)` has all
torsion classes functorially finite) and any submodules `U_1 <= X_1`,
`U_2 <= X_2` with `X_1, X_2 in F` and `dim(X_1/U_1) = dim(X_2/U_2)`, we have
`[X_1] + [U_2] = [X_2] + [U_1]` in `M(F)`; and (3) for every torsion class or
torsion-free class `E` in `mod A` with its induced exact structure (whenever
`A / ann_A(E)` has Property (H)), the ambient composition-multiplicity map
`[X] |-> dim X` induces a monoid isomorphism `M(E) -> { dim X : X in E } <= N^n`
with any equal-dimension nonzero pair connected in at most `2 * (length(X) - 1)`
elementary conflation steps. In particular, `M(E)` is cancellative.

Evidence:

- `notes/2026-11-21-095443-tau-tilting-finite-cancellation-theorem.md`
- [Independent proof audit](notes/2026-11-21-124406-cancellation-theorem-audit.md)
- `notes/2026-11-21-175148-direct-pullback-ascent-and-quotient-exchange-proofs.md`
- Demonet--Iyama--Jasso, *tau-tilting finite algebras, bricks, and g-vectors*,
  arXiv:1503.00285v6, Proposition 2.1 and Theorem 3.8
  (`\th\ref{all torsion classes are functorially finite}`); local TeX
  `references/items/arxiv/1503.00285v6/source/content.tex`, lines 3, 195--196,
  310--321, and 876--889.

Dependencies: 13

### 17. ICE/IKE-closed cancellativity and A^1-chain-connectedness of fixed-dimension loci

Status: proved/agent. The dimension-monoid argument in part (1) was independently audited in the E-finiteness audit. The geometric assertions retain their prior audit status.

Statement: Let `A` be an Artin algebra satisfying Property (H) (`dim U = dim V
!= 0 => Hom_A(U, V) != 0`; in particular, any representation-finite Artin
algebra or any finite-dimensional tau-tilting finite `k`-algebra over any field
`k`). Then: (1) for every `ICE`-closed or `IKE`-closed subcategory `C <= mod A`
with its induced exact structure, `[X] |-> dim_A X` induces a monoid
isomorphism `M(C) -> { dim_A X : X in C } <= N^n` with any equal-dimension
nonzero pair connected by at most `2(length_A(X) - 1)` conflation steps, so
`M(C)` is cancellative; and (2) when `A = kQ / I` is a basic finite-dimensional
algebra over an algebraically closed field `k`, for every torsion,
torsion-free, `ICE`-closed, or `IKE`-closed subcategory `E <= mod A` and every
dimension vector `d`, every nonempty locus `E(d) <= Rep_A(d)` is connected in
the Zariski topology (and path-connected over `C`), with any two `GL_d`-orbits
connected by at most `2(|d| - 1)` affine lines `A^1` inside `E(d)`.

Evidence:

- [Independent audit of the monoid equivalences](../brick-semibrick-bicompact/notes/2026-11-22-135751-audit-of-e-finiteness-characterizations.md)
- `notes/2026-11-21-185430-ice-closed-a1-connectedness-and-property-h.md`
- Enomoto--Sakai, *ICE-closed subcategories and wide tau-tilting modules*,
  arXiv:2010.05433v2, Theorem A / Corollary `cor:widetors`; local TeX
  `references/items/arxiv/2010.05433v2/source/arxiv-source.tex`, lines
  214--220 and 739--746.

Dependencies: 13, 16

### 18. Sharp characterization of Property (H) via numerical disjointness, semibrick rigidity, and E-finiteness

Status: proved/agent

Statement: Let `K` be any field and `A` a finite-dimensional `K`-algebra with
`n` simple modules `S_1, ..., S_n`. Then: (1) `A` satisfies Property (H)
(`dim U = dim V != 0 => Hom_A(U, V) != 0`, equivalently for proportional
dimension vectors) if and only if every torsion class `T in tors A` is
numerically disjoint (`cone(T) cap cone(T^perp) = {0}`); (2) Property (H)
implies Asai's Bicompact Conjecture for `A`, weak semistability
`T_theta <= T <= Tbar_theta` (`0 != theta in K_0(proj A)_R`) for every
nontrivial `T in tors A`, `Q`-linear independence of every Hom-orthogonal set
(size `<= n`), and uniqueness of `{S_1, ..., S_n}` as the sole semibrick of
size `n`; and (3) over algebraically closed `K`, Property (H) implies
brick-discreteness, `E`-finiteness (every rational ray in the `g`-fan),
stably-discreteness, and `g`-tameness. Consequently, `Property (H) <=>
tau-tilting finite` holds unconditionally for every algebra satisfying any of
Enomoto's Infinite Semibrick Conjecture, Mousavand's Unique-Rank-`n`-Semibrick
Conjecture, Demonet's Lattice Point Conjecture, or the Second
brick-Brauer--Thrall Conjecture.

Evidence:

- `notes/2026-11-21-185430-ice-closed-a1-connectedness-and-property-h.md`
- Asai, *Bicompact torsion classes and conjectures on brick infinite algebras*,
  arXiv:2604.04505v2, Lemma `Lem_C_F_C_S` and Theorem `Thm_bicpt_num_dis`;
  local TeX `references/items/arxiv/2604.04505v2/source/bicompact_tors4_arXiv2.tex`,
  lines 332--344 and 953--1094.
- Mousavand, *A Proof of the Second brick-Brauer--Thrall Conjecture for
  E-infinite algebras*, arXiv:2609.31417v2, Theorems A and B and Corollary C;
  local TeX `references/items/arxiv/2609.31417v2/source/Version_November2026_arXiv_v2.tex`,
  lines 140--180.

Dependencies: 13

### 19. Universal E-finite obstructions, tau-perpendicular reduction, and rank-2 collapse of Conjecture (H)

Status: proved/agent

Statement: Let `K` be a field and `A` a finite-dimensional `K`-algebra of rank
`n`. (1) Over algebraically closed `K`, if `A` is `E`-infinite then there exist
`theta in K_0(proj A)` and infinitely many `theta`-stable bricks `{B_lambda}`
of a common dimension vector such that any distinct `B_1 !~= B_2` are distinct
relative simples of `Fbar_theta` (so `[B_1] != [B_2]` in `M(Fbar_theta)` and
the dimension-vector map `M(Fbar_theta) -> dim(Fbar_theta)` is not injective)
and satisfy `B_2 in T(B_1)^perp` (so `T(B_1)` fails numerical disjointness and
`B_1` is not left-finite); thus each of `DimMon` (`M(F) ~= dim(F)` for all
`F in torf A`), `comp-tors A = ftors A`, and `fLbrick A = brick A` implies
`E`-finiteness. (2) Over any field `K`, lattice-point rigidity
(`K_0(proj A) subset |Delta(A)|`) is hereditary under `tau`-perpendicular
reduction `W_U` (`0 != U in 2-psilt A`), and whenever every proper `W_U`
satisfies Property (H) (unconditionally for `n <= 3`), every weakly semistable
torsion class is numerically disjoint and `Property (H) <=> every nontrivial
(compact) T in tors A is weakly semistable`. (3) For `n = 2` over any field
`K`, lattice-point rigidity implies Property (H), universal semistability of
torsion classes, `comp-tors A = ftors A = cocomp-tors A`, `fLbrick A =
fRbrick A = brick A`, `sbrick A = fLsbrick A = fRsbrick A`, and `DimMon` for
all torsion, torsion-free, `ICE`-closed, and `IKE`-closed subcategories.
Consequently, for every 2-point algebra over algebraically closed `K`,
Property (H), `DimMon`, `comp-tors = ftors`, `fLbrick = brick`,
`sbrick = fLsbrick`, `U-2-SB`, `No-inf-SB`, brick-discreteness,
stably-discreteness, and `E`-finiteness are all pairwise equivalent, so
Conjecture (H) is logically equivalent in rank 2 to Demonet's Lattice Point
Conjecture, the Second brick-Brauer--Thrall Conjecture, Enomoto's Infinite
Semibrick Conjecture, and Mousavand's Unique-Rank-`n`-Semibrick Conjecture.

Evidence:

- `notes/2026-11-21-192053-conjecture-h-rank-two-collapse-and-e-finite-reduction.md`
- Asai, *Semibricks*, arXiv:1610.05860v5, Propositions `comm_3`,
  `sttilt_stitilt`, `brick_eq`, `brick_label_prop`, Lemma `no_tors_between`,
  Definition `label_mod_def`, and Corollary `card_bound`; local TeX
  `references/items/arxiv/1610.05860v5/source/arxiv-source.tex`, lines
  1090--1154 and 1188--1413.
- Asai, *The wall-chamber structures of the real Grothendieck groups*,
  arXiv:1905.02180v2, Propositions `Prop_Jasso_wide`, `Prop_Jasso_silt`,
  Lemmas `Lem_N_U_open`, `Lem_p(N_U)`, and Theorem `Thm_N_U_TF_union`; local
  TeX `references/items/arxiv/1905.02180v2/source/chamber_structure_arXiv2.tex`,
  lines 2450--2692.
- Asai, *Bicompact torsion classes and conjectures on brick infinite algebras*,
  arXiv:2604.04505v2, Propositions `Prop_AIR`, `Prop_Yurikusa`,
  `Prop_rigid_func_fin`, and Theorem `Thm_sst_bicpt`; local TeX
  `references/items/arxiv/2604.04505v2/source/bicompact_tors4_arXiv2.tex`,
  lines 603--752.
- Mousavand--Paquette, *A Proof of the Second brick-Brauer--Thrall Conjecture
  for E-infinite algebras*, arXiv:2609.31417v2, Theorems A and B; local TeX
  `references/items/arxiv/2609.31417v2/source/Version_November2026_arXiv_v2.tex`,
  lines 96, 140--161, and 501--512.

Dependencies: 13, 16, 17, 18

### 20. Rank-2 quadrant decoupling and unconditional Conjecture (H) / Demonet resolution for rad^3=0, rad^2-vertex, and one-sided triangular 2-point algebras

Status: proved/agent

Statement: Let `K` be any field and `A` a basic 2-point finite-dimensional
`K`-algebra with `E_i = End_A(P_i)`, `J_i = rad(E_i)`, `M_{12} = Hom_A(P_2,
P_1)`, `M_{21} = Hom_A(P_1, P_2)`. (1) Every cone of `Delta(A)` lies in a
single closed quadrant of `R^2`, and `Delta(A) cap Q_IV = Delta(Lambda_IV) cap
Q_IV`, `Delta(A) cap Q_II = Delta(Lambda_II) cap Q_II` for the triangular
2-point algebras `Lambda_IV = [[E_1, M_{12}], [0, E_2]]` and `Lambda_II =
[[E_2, M_{21}], [0, E_1]]`; hence `A` is `tau`-tilting finite (resp.
lattice-point rigid) iff both `Lambda_IV` and `Lambda_II` are. (2) If `A` is
split (`E_i / J_i ~= K`) and `J_i^2 M_{ij} = M_{ij} J_j^2 = 0` for both
`(i, j)` (in particular, for every split 2-point algebra with `(rad A)^3 = 0`
and arbitrary non-monomial relations, and every split 2-point algebra with
`J_1^2 = J_2^2 = 0`), then `A` is `tau`-tilting finite `<=>` `A` is
lattice-point rigid `<=>` the six vectors `(+-1, -+1), (+-2, -+1), (+-1, -+2)`
are rigid `<=>` for both `(i, j)`, either `M_{ij} = 0` or `dim(M_{ij}/M_1)=1`,
`dim(M_1/M_{ij}J_j)<=1`, `dim(M_1/J_i M_{ij})<=1`, and `J_i M_{ij} J_j <=
J_i e + e J_j` (`M_1 = J_i M_{ij} + M_{ij} J_j`, `e in M_{ij} \ M_1`); when
finite, `# 2-silt A <= 14` (`<= 10` if `J_i M_{ij} J_j = 0`). (3) For a split
triangular 2-point algebra `Lambda = [[K, M], [0, E_2]]`: if `E_2` is
commutative (arbitrary nilpotency index), `Lambda` is `tau`-tilting finite
`<=>` lattice-point rigid `<=>` `(1,-1),(2,-1)` rigid `<=>` `M` is uniserial of
length `<= 3` (`# 2-silt <= 8`); if `E_2` is arbitrary non-commutative with
`M J_2^3 = 0`, `Lambda` is `tau`-tilting finite `<=>` lattice-point rigid `<=>`
`(1,-1),(2,-1),(3,-1)` rigid `<=>` `dim(M J_2^r / M J_2^{r+1}) <= 1` for
`r = 0,1,2` (`E_2 / Ann(M)` isomorphic to `K[x]/(x^d)` (`d<=3`) or
`T_3^{eq}(K)`, `# 2-silt <= 8`); whereas `Lambda_d = [[K, K^d], [0,
T_d^{eq}(K)]]` is `tau`-tilting finite for every `d >= 1` (`# 2-silt = d + 4`).
Over algebraically closed `K`, Property (H) is equivalent to `tau`-tilting
finiteness (so Conjecture (H), Demonet's Conjecture, 2nd bBT, and Enomoto's
ISC hold unconditionally) throughout (2) and (3).

Evidence:

- `notes/2026-11-21-194237-rank-two-quadrant-decoupling-and-conjecture-h-resolutions.md`
- Wang, *tau-tilting finiteness of two-point algebras II*, arXiv:2206.00239v2,
  Theorem 1.2 (monomial `rad^3 = 0` special case over `kbar`); local TeX
  `references/items/arxiv/2206.00239v2/source/arxiv-source.tex`, lines 86--115.

Dependencies: 13, 18, 19

### 21. Arbitrary-rank DimMon–E-finiteness equivalence and arbitrary-field rank-2 resolution of Conjecture (H)

Status: proved/agent. The all-rank monoid equivalence has passed independent audit; rank two uses the previously audited theorem. Owner check pending.

Statement: Let `K` be **any** field (finite or infinite, possibly imperfect) and `A` a finite-dimensional `K`-algebra of arbitrary rank `n >= 1`. (1) The following are pairwise equivalent: (a) `A` is `E`-finite (`K_0(proj A) subset |Delta(A)|`); (b) `A` satisfies Property `(H)` (`[U] = [V] != 0 => Hom_A(U, V) != 0`); (c) `(DimMon)` for every torsion-free class `F in torf A` (equivalently every torsion class `T in tors A`, or every `ICE`-closed or `IKE`-closed subcategory `E <= mod A`), `[X] |-> [X]_{K_0(mod A)}` induces a monoid isomorphism `M(E) ~= {[X] : X in E} <= K_0^+(mod A)` (and already on `Fbar_theta` or `Tbar_theta` for integral `theta in K_0(proj A)`). In particular, `E`-finiteness implies abstract cancellativity `(Can)` (`M(E)` embeds in `K_0(E)`) for every such `E` over every field `K`. Claim 22 proves the converse for the indicated classes. (2) For `n <= 2` over **every** field `K` (without algebraic closedness or splitting), `(a)--(c)` are all equivalent to `tau`-tilting finiteness (brick-finiteness), so Conjecture `(H)`, Demonet's conjecture, Enomoto's conjecture, and `(DimMon) => tau-tilting finite` hold unconditionally for all rank-two algebras over every field `K`.

Evidence:

- [Independent audit of the monoid equivalences](../brick-semibrick-bicompact/notes/2026-11-22-135751-audit-of-e-finiteness-characterizations.md)
- Claims 16, 17, and 19(1) (`notes/2026-11-21-175148-direct-pullback-ascent-and-quotient-exchange-proofs.md`, `notes/2026-11-21-185430-ice-closed-a1-connectedness-and-property-h.md`, `notes/2026-11-21-192053-conjecture-h-rank-two-collapse-and-e-finite-reduction.md`)
- [brick-semibrick-bicompact:9](../brick-semibrick-bicompact/CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction) (audited)
- [brick-semibrick-bicompact:11](../brick-semibrick-bicompact/CLAIMS.md#11-orthogonality-and-descent-to-smaller-categories) (audited)
- [brick-semibrick-bicompact:1](../brick-semibrick-bicompact/CLAIMS.md#1-rank-two-and-purely-transcendental-extension) (audited)

Dependencies: 16, 17, 19; [brick-semibrick-bicompact:9](../brick-semibrick-bicompact/CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction); [brick-semibrick-bicompact:11](../brick-semibrick-bicompact/CLAIMS.md#11-orthogonality-and-descent-to-smaller-categories); [brick-semibrick-bicompact:1](../brick-semibrick-bicompact/CLAIMS.md#1-rank-two-and-purely-transcendental-extension)

### 22. Universal K_0-injectivity, abstract cancellativity equivalence (Can <=> E-finite), and IE-closed counterexamples

Status: proved/agent. Independent audit passed for the monoid, group and IE assertions. IE examples also verified-computationally over Q. Owner check pending.

Statement: Let `K` be **any** field (finite or infinite, possibly imperfect, non-split) and `A` a finite-dimensional `K`-algebra of arbitrary rank `n >= 1`. (1) For EVERY `T in tors A` (functorially finite or not, even when `A` is `E`-infinite), the natural map `K_0(T) -> Oplus_{j in I_T} Z[S_j] <= K_0(mod A)` is an isomorphism (and dually for every `F in torf A`). (2) Consequently, abstract cancellativity `(Can)` (`M(E) -> K_0(E)` injective) coincides with `(DimMon)` on all `tors` and `torf` classes, closing the open question in Claim 21: over every field `K`, `A` is `E`-finite iff `M(E)` is cancellative for every `F in torf A` (equivalently every `T in tors A`, every `ICE`-closed or `IKE`-closed `E`, or already every `Fbar_theta`/`Tbar_theta` for `theta in K_0(proj A)`), and iff `K_0(E) -> K_0(mod A)` is injective for every wide (or 2-simple wide, `ICE`-closed, or `IKE`-closed) `E`. (3) By contrast, `IE`-closed subcategories `E = T cap F` fail `K_0`-injectivity and `DimMon` already on representation-finite `Pi(A_3)` (`dim 10`, `E = {}^perp S_2 cap S_2^perp`) and fail `(Can)` and `DimMon` already on the 8-dimensional acyclic `rad^2 = 0` gentle representation-finite algebra `K(1 -> 2 -> 4, 1 -> 3 -> 4)/J^2` (`E = {}^perp S_4 cap S_1^perp`) over every field `K`.

Evidence:

- [Independent audit of the monoid equivalences](../brick-semibrick-bicompact/notes/2026-11-22-135751-audit-of-e-finiteness-characterizations.md)
- [Primary proof note](../brick-semibrick-bicompact/notes/2026-11-22-125001-single-brick-dij-bijection-grothendieck-cancellativity-and-algebra-operations.md)

Dependencies: 2, 21; [brick-semibrick-bicompact:9](../brick-semibrick-bicompact/CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction); [brick-semibrick-bicompact:11](../brick-semibrick-bicompact/CLAIMS.md#11-orthogonality-and-descent-to-smaller-categories)

### 23. A finite-type torsion-free class with noncancellative Grothendieck monoid

Status: proved/agent; finite inputs verified-computationally over `GF(2)`, `GF(3)`, `GF(5)` and `Q`. Not independently audited; not owner-checked.

Statement: Let `k` be any field and `A = kQ/(bc, ad)`, where `Q` has vertices `t, s, u, v` and arrows `a, b : t -> s`, `c : s -> u`, `d : s -> v` (paths in traversal order; right modules). `A` is a 10-dimensional tau-tilting infinite gentle algebra. With the string modules `N_a = (s -c-> u)`, `N_b = (s -d-> v)`, `M_a = (t -a-> s -c-> u)`, `M_b = (t -b-> s -d-> v)`, the category `F = add(S_u, S_v, N_a, N_b, P_s, M_a, M_b, P_t)` is a torsion-free class in `mod A` containing `A`, equal to `{}^perp C = Sub C` for the cotilting module `C = P_s + M_a + M_b + P_t` of injective dimension one. Its Grothendieck monoid is `N^6 / (sigma_v + nu_a = sigma_u + nu_b, nu_b + mu_a = nu_a + mu_b)` on the classes of the simple objects `S_u, S_v, N_a, N_b, M_a, M_b`. For `X = S_v + M_a` and `Y = S_u + M_b` one has `dim X = dim Y`, `[X] + [N_b] = [Y] + [N_b]` and `[X] != [Y]`. Hence `M(F)` is not cancellative. This gives an exact category satisfying all three conditions of the existence question in Enomoto, arXiv:1908.05446v3, Section "Problems", second problem.

Evidence:

- [Witness and proof](notes/2026-11-25-103046-finite-type-torsion-free-class-with-noncancellative-monoid.md)
- [Computation summary](../../results/grothendieck-monoid-cancellation/finite_type_torsion_free_noncancellation.md)
- Enomoto, arXiv:1908.05446v3; local TeX `references/items/arxiv/1908.05446v3/source/arxiv-source.tex`, lines 3178--3185.

Dependencies: none

### 24. A cotilting perpendicular category over a representation-finite algebra with noncancellative Grothendieck monoid

Status: proved/agent; finite inputs verified-computationally over `GF(2)`, `GF(3)`, `GF(5)` and `Q`. Not independently audited; not owner-checked. Representation-finiteness of `Lambda` is certified by AR knitting over `GF(2)`, `GF(3)`, `GF(5)` and is otherwise used as a standard fact, not source-checked.

Statement: Let `k` be a field, `Lambda` the Auslander algebra of `k[x]/(x^3)` (vertices `1, 2, 3`; `gl.dim Lambda = 2`; 21 indecomposables), and `E = {}^perp S_2 = { Y : Ext^1(Y, S_2) = 0 = Ext^2(Y, S_2) }`. Then `E` is resolving, `E = {}^perp U` for a cotilting module `U` with `inj.dim U = 2`, and `E` is not a torsion-free class. The uniserial modules `P_1` and `I_1` are nonisomorphic simple objects of `E` with the same dimension vector `(1,1,1)`, and for `N = P_3 / P_1` there are conflations `0 -> P_1 -> P_3 -> N -> 0` and `0 -> N -> P_3 -> I_1 -> 0` in `E`. Hence `[P_1] + [N] = [I_1] + [N]` and `[P_1] != [I_1]` in `M(E)`, so `M(E)` is not cancellative. Over `GF(2)`, `GF(3)`, `GF(5)` the category `E` has nine indecomposables and `U = P_3 + I_1 + X` with `dim X = (1,2,2)`.

Evidence:

- [Witness and proof](notes/2026-11-25-105102-cotilting-perpendicular-category-over-a-representation-finite-algebra-with-noncancellative-monoid.md)
- [Computation summary](../../results/grothendieck-monoid-cancellation/cotilting_perp_noncancellation.md)

Dependencies: none

### 25. A functorially finite torsion-free class with non-normal dimension monoid

Status: proved/agent; finite inputs verified-computationally over `GF(2)`, `GF(3)` and `Q`. Not independently audited; not owner-checked.

Statement: Let `k` be any field and `A = kQ/(ac, y^2, z^2)`, where `Q` has vertices `1, 2, 3` and arrows `a: 1 -> 2`, `y: 2 -> 2`, `c: 2 -> 3`, `z: 3 -> 3` (paths in traversal order; right modules). `A` is a 13-dimensional representation-infinite gentle algebra and `P_1` is uniserial with composition factors `S_1, S_2, S_2, S_3, S_3` from the top. The functorially finite torsion class `T = Fac(P_1)` satisfies `(2,2,2) in dim T`, `(1,1,1) notin dim T`, and `dim T` generates `Z^3`. Dually, over `A^op` the functorially finite torsion-free class `F = Sub(I_1)` of modules with socle in `add S_1` has the same dimension monoid. Hence `dim F` is not normal, which answers negatively the normality question in Enomoto, arXiv:1908.05446v3, Section "Problems".

Evidence:

- [Theorem 1 and proof](notes/2026-11-25-132752-normality-of-dimension-monoids-counterexample-and-positive-cases.md)
- [Computation summary](../../results/grothendieck-monoid-cancellation/nonnormal_dimension_monoid.md)
- Enomoto, arXiv:1908.05446v3; local TeX `references/items/arxiv/1908.05446v3/source/arxiv-source.tex`, lines 3202--3210.

Dependencies: none

### 26. Dimension monoids are normal when the brick labels have projective dimension at most one

Status: proved/agent. Not independently audited; not owner-checked.

Statement: Let `A` be a finite-dimensional algebra and `mod A = F_0 > F_1 > ... > F_m = F` torsion-free classes with `{}^perp F_i cap F_{i-1} = Filt(B_i)` for bricks `B_i` (as for every chain of cover relations). Assume `pd B_i <= 1` and `Ext^1(B_i, B_i) = 0` for all `i`, and let `chi(B_i, x) = dim Hom(P^0, X) - dim Hom(P^1, X)` for the minimal projective resolution `0 -> P^1 -> P^0 -> B_i -> 0` and any `X` of dimension vector `x`. Then `dim F = { x in N^n : chi(B_i, x) <= 0 for all i }`, so `dim F` is normal. In particular, for a hereditary algebra of finite representation type over any field, `dim F` is normal for every torsion-free class `F`, with `chi` the Euler form and `B_i` the labels of any maximal chain from `mod A` to `F`.

Evidence:

- [Theorem 2 and proof](notes/2026-11-25-132752-normality-of-dimension-monoids-counterexample-and-positive-cases.md)

Dependencies: none

### 27. Normality of dimension monoids in the finite-type GF(2) census

Status: verified-computationally: all 8,587 nonzero torsion-free classes of the 65 algebra sides stored in the `GF(2)` Markov-fiber census of claim 7.

Statement: For each of these classes, the dimension vectors of its indecomposables generate the full coordinate lattice of their support, and the monoid they generate is normal.

Evidence:

- [Computation summary](../../results/grothendieck-monoid-cancellation/dimension_normality_census.md)
- [Context](notes/2026-11-25-132752-normality-of-dimension-monoids-counterexample-and-positive-cases.md)

Dependencies: 7

### 28. Saturation and integer decomposition of submodule dimensions

Status: proved/agent

Statement: For an Artin algebra suppose the classes of each finite semibrick
extend to a basis of the ambient composition lattice L. This holds for every
representation-finite Artin algebra and every τ-tilting finite algebra
over any field. In any wide subcategory W let D(X) be the ambient classes
of W-subobjects of X and P(X) their convex hull. For any finite list of
objects of W, the lattice points in the sum of their polytopes are precisely
the sums of one element of each D(X). In particular D(X) = P(X) ∩ L.
Every X of class m z with z integral and m > 0 has a W-filtration with m
successive quotients of class z.

Evidence: [Integral midpoints and the lattice of a maximizing face](notes/2026-12-31-205810-saturation-of-submodule-dimensions-by-integer-midpoints.md)

Dependencies: 13, 16

### 29. Normality of dimension monoids in finite type

Status: proved/agent

Statement: Under Claim 28, any additive subcategory C of W closed under
W-subobjects or W-quotients has d(C) = cone(d(C)) ∩ L in the ambient
composition lattice. For a representation-finite Artin algebra or
τ-tilting finite algebra over any field, all torsion, torsion-free,
ICE-closed and IKE-closed subcategories have normal affine dimension
monoids and normal exact Grothendieck monoids.

Evidence: [Filtration and cone formula](notes/2026-12-31-205810-saturation-of-submodule-dimensions-by-integer-midpoints.md#consequences)

Dependencies: 16, 17, 28
