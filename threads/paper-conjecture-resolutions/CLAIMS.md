# Claims: paper-conjecture resolution umbrella

### 1. Vertebral echelonmotion need not equal independence-poset rowmotion

Status: proved/agent

Statement: Let `G` be the acyclic directed path
`4 -> 3 -> 2 -> 1`, let `R=TOP(G)` be its independence poset, and use the
maximum chain obtained by flipping `1,2,3,4` in that order.  Label every cover
by its flipped graph vertex, identify the four labels along this chain with
`1,2,3,4`, and order the elements lexicographically by the increasing word of
their upward-cover labels followed by `5`.  This is the direct independence-
poset analogue of the vertebral construction in arXiv:2507.18230v1.  For the
resulting vertebral linear extension `sigma`, `Ech_sigma` is not rowmotion on
`R`.  Hence the question at source lines 743--748 of that paper has a negative
answer under its advertised direct-mimic definition.

Evidence:

- [`2026-08-06-222201-directed-path-independence-echelon-counterexample.md`](notes/2026-08-06-222201-directed-path-independence-echelon-counterexample.md)
- [`independence-echelon-counterexample.md`](../../results/paper-conjecture-resolutions/independence-echelon-counterexample.md)
- [`verifier`](../../experiments/paper-conjecture-resolutions/verify-independence-echelon-counterexample.py)

Dependencies: none

### 2. Gélinas's higher double-Ext map is a section

Status: proved/agent (independently audited)

Statement: Let `Lambda` be a two-sided Noetherian semiperfect ring, let `M`
be a finitely presented right `Lambda`-module of grade `n`, and put
`N=Ext_Lambda^n(M,Lambda)`.  If the left-module grade of `N` is at least
`n`, then the higher evaluation maps `sigma_n` of Gélinas satisfy

```text
Ext_Lambda^n(sigma_n(M),Lambda) sigma_n(N) = id_N.
```

This proves the unnumbered conjecture in Gélinas,
arXiv:2004.04828v1, TeX lines 1143--1150, at its full stated scope.

Evidence:

- [`2026-08-07-001904-gelinas-higher-double-ext-triangle-identity.md`](notes/2026-08-07-001904-gelinas-higher-double-ext-triangle-identity.md)
- [`2026-08-07-074255-gelinas-conjecture-audit.md`](notes/2026-08-07-074255-gelinas-conjecture-audit.md) (independent audit)

Dependencies: none

### 3. Ingalls--Paquette Conjecture 4.7 is false

Status: proved/agent; verified computationally over `Q`, `GF(2)`, and `GF(5)`

Statement: Over every field `k`, let `A=kQ/(a1 a2,a2 a3 a4)`, where `Q` is
the oriented cycle `1-a1->2-a2->3-a3->4-a4->1`, and let `e=e1+e3+e4`.  Then
`e` is acyclic, `gldim A=3`, and `(1-e)A(1-e)` is isomorphic to `k`, while
the Yoneda algebra `Ext_A^*(eA/e rad A,eA/e rad A)` has infinite global
dimension.  Hence Conjecture 4.7 of Ingalls--Paquette, arXiv:1703.08725v2,
source lines 253--261, is false over every field.

Evidence:

- [`2026-08-09-231058-ingalls-paquette-conjecture-4-7-counterexample.md`](notes/2026-08-09-231058-ingalls-paquette-conjecture-4-7-counterexample.md)
- [`ingalls-paquette-conjecture-4-7-counterexample.md`](../../results/paper-conjecture-resolutions/ingalls-paquette-conjecture-4-7-counterexample.md)
- [`verifier`](../../experiments/paper-conjecture-resolutions/verify-ingalls-paquette-conjecture-4-7-counterexample.py)

Dependencies: none

### 4. Exact maximal entries in type B and D Dynkin friezes

Status: proved/agent

Statement: Let `F_0=0`, `F_1=1` be the Fibonacci sequence.  For `n>=4`,
the largest entry in a positive integral Dynkin frieze of type `D_n` is
`F_n F_{n+1}-1`; for `n>=2`, the largest entry in type `B_n` is
`F_{n+1} F_{n+2}-1`.  More strongly, among friezes on a once-punctured
`n`-gon whose underlying unitary triangulation has puncture valence `m`, put
`L=n-m+1`.  The exact largest tagged-arc value is `m` for `L=1`, `2m` for
`L=2`, and `m F_L F_{L+1}-1` for `L>=3`.  This proves Conjecture 3 of Robin
Zhang, *On maximal Dynkin friezes*, arXiv:2606.02870v1, TeX lines 591--599.

Evidence:

- [`2026-08-10-053756-zhang-maximal-dynkin-frieze-conjecture.md`](notes/2026-08-10-053756-zhang-maximal-dynkin-frieze-conjecture.md)

Dependencies: none

<a id="5-the-v1-1-gorenstein-coxeter-bruhat-converse-is-false"></a>

### 5. The Coxeter-Bruhat converse fails in both versions

Status: refuted by proved/agent examples. The v1 example was also verified computationally over `Q`, `GF(2)`, and `GF(5)`.

Statement: Over every field `k`, let `A` be the cyclic Nakayama algebra with
Kupisch series `(4,4,5,6,5,5)`.  For right modules, `A` has global dimension
`7` and is 1-Gorenstein but not Auslander regular.  In the admissible
non-increasing-grade order `(S2,S6,S1,S3,S4,S5)`, its Coxeter matrix in the
convention of Klász--Marczinzik--Thomas factors as `C=P U`, with `P` a
permutation matrix and `U` upper triangular.  Thus the first open question in
arXiv:2501.09447v1, TeX lines 775--819, has a negative answer under the
operative admissible-order convention used in the paper's theorem and proof.
This is version-specific: arXiv:2501.09447v2, TeX lines 907--912, replaces the
question by a `2`-Gorenstein acyclic-quiver version.  The witness is cyclic and
has `pd I^1=6`, so it does not address the v2 question.

For v2, for each positive multiple m of four and every field there
is a connected split basic acyclic example with 3m simples, dimension
6(2m−1), global dimension 3m−1 and dominant dimension at least m−1.
The factorization holds in every non-increasing grade order, but
pd I^(3m−3)=3m−1 for the regular module's injective resolution.

Evidence:

- [Acyclic v2 examples](notes/2026-12-31-202442-acyclic-counterexamples-to-kmt-v2-in-unbounded-dominant-dimension.md) (constructing subagent coxeter, no independent audit or owner check)
- [`2026-08-11-001621-kmt-bruhat-counterexample.md`](notes/2026-08-11-001621-kmt-bruhat-counterexample.md)
- [`2026-08-11-155106-kmt-v2-scope-correction.md`](notes/2026-08-11-155106-kmt-v2-scope-correction.md)
- [`kmt-bruhat-counterexample.md`](../../results/paper-conjecture-resolutions/kmt-bruhat-counterexample.md)
- [`verifier`](../../experiments/paper-conjecture-resolutions/verify-kmt-bruhat-counterexample.py)

Dependencies: none

### 6. Gorsky--Williams Conjecture 4.11 is false

Status: proved/agent; verified computationally over `Q` and over `GF(q)` for
`q in {2,3,4,5,7,8,9,11,101,1009}`; the `Fac`-membership step was
independently audited over `GF(2)` and `GF(3)`

Statement: Let `k` be `Q` or `GF(q)` for
`q in {2,3,4,5,7,8,9,11,101,1009}`, and let `A=kQ/(a d)`, where `Q` has
arrows `a:0->1`, `b:0->2`, `c:0->3`, and
`d:1->2`.  There are maximal green sequences `G,G'` of `A` such that the set
of indecomposable two-term-silting summands occurring along `G` contains the
corresponding set for `G'`, but the square-equivalence class of `G'` is not
reachable from that of `G` by increasing elementary polygonal deformations.
Moreover, the unique length-four class is the Harder--Narasimhan maximum, but
one of the 70 classes does not reach it in the deformation order.  Thus the
deformation order coincides with neither the summand nor the HN order, and
Conjecture 4.11 of Gorsky--Williams, arXiv:2301.08681v3, TeX lines 1341--1354,
is false as stated.  The complete finite verification has 19 indecomposable
modules, 64 support-`tau`-tilting states, 698 maximal green sequences, 83
rank-two polygons, and 70 square-equivalence classes.

For every finite-dimensional algebra over every field, the summand
and Harder–Narasimhan orders coincide. The stable factors for G′
refine those for G in the source's multiset sense exactly when the
support τ-tilting summands along G′ are contained among those along G.
The stable multiplicities and the Hom dimensions from the summands
are two bases of the same rational space of functions on modules.

Evidence:

- [Coincidence of the two global orders](notes/2026-12-31-202626-gorsky-williams-summand-and-hn-orders-coincide.md) (constructing subagent coxeter, no independent audit or owner check)
- [`2026-08-12-043127-gorsky-williams-counterexample.md`](notes/2026-08-12-043127-gorsky-williams-counterexample.md)
- [`2026-08-12-100846-gorsky-williams-counterexample-audit.md`](notes/2026-08-12-100846-gorsky-williams-counterexample-audit.md) (`Fac`-membership audit over `GF(2)` and `GF(3)`)
- [`2026-08-12-103141-additional-field-and-gap-verification.md`](notes/2026-08-12-103141-additional-field-and-gap-verification.md)
- [`2026-08-12-112343-further-coefficient-field-checks.md`](notes/2026-08-12-112343-further-coefficient-field-checks.md)
- [`2026-08-12-131436-gorsky-williams-deformation-hn-separation.md`](notes/2026-08-12-131436-gorsky-williams-deformation-hn-separation.md)
- [`gorsky-williams-counterexample.md`](../../results/paper-conjecture-resolutions/gorsky-williams-counterexample.md)
- [`Python/QPA verifier`](../../experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample.py)
- [`standalone GAP/QPA verifier`](../../experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample-gap.g)
- [`membership audit`](../../experiments/paper-conjecture-resolutions/audit-gorsky-williams-fac-membership.py)

Dependencies: the torsion-class, brick-label and filtration results in arXiv:2301.08681v3 as located in the proof.

### 7. Left-serial delooping gaps are at most one

Status: proved/agent

Statement: Let `Lambda=kQ/I` be a left serial quiver algebra in the
right-module conventions of Guo, arXiv:2506.02307v2.  Then

```text
Findim Lambda
    <= ddell Lambda^op
    <= dell Lambda^op
    <= Findim Lambda+1.
```

Thus neither `dell Lambda^op-Findim Lambda` nor
`ddell Lambda^op-Findim Lambda` can become arbitrarily large, answering the
final question at source lines 621--623 negatively.  The upper bound for the
ordinary delooping gap is sharp by the paper's Example 4.7.

Evidence:

- [`2026-08-12-171126-left-serial-delooping-gap-bound.md`](notes/2026-08-12-171126-left-serial-delooping-gap-bound.md)

Dependencies: none

### 8. The gendo-symmetric bimodule-injective-dimension equality is false

Status: proved/agent; verified computationally over `Q`, `GF(2)`, and `GF(5)`

Statement: Let `k=Qbar`, let
`C=k(1->2->3)/(the length-two path)`, let `B=T(C)` be its symmetric trivial
extension, regard `C` as a right `B`-module through `B->C`, and put
`A=End_B(B direct-sum C)`. Then `A` is a 25-dimensional gendo-symmetric
algebra with

```text
gldim A = 4,
idim_(A^e) A = pdim_(A^e) D(A) = 6.
```

Hence `idim_(A^e) A` need not equal `2*gldim A`, refuting the final question
of Cruz--Marczinzik, arXiv:2508.18398v1, TeX lines 1034--1037, over an
algebraically closed field.

Evidence:

- [`2026-08-13-013303-cruz-marczinzik-gendo-symmetric-counterexample.md`](notes/2026-08-13-013303-cruz-marczinzik-gendo-symmetric-counterexample.md)
- [`cruz-marczinzik-gendo-symmetric-counterexample.md`](../../results/paper-conjecture-resolutions/cruz-marczinzik-gendo-symmetric-counterexample.md)
- [`verifier`](../../experiments/paper-conjecture-resolutions/verify-cruz-marczinzik-gendo-symmetric-counterexample.py)

Dependencies: none

### 9. Derived delooping is bounded by sub-derived delooping

Status: proved/agent

Statement: For every Artin algebra `Lambda` and every finitely generated
`Lambda`-module `M`,

```text
ddell M <= sub-ddell M.
```

Consequently,

```text
Findim Lambda^op <= ddell Lambda <= sub-ddell Lambda <= dell Lambda.
```

This answers the ordinary (`k=1`) inequality in Guo--Igusa, *Derived
Delooping Levels and Finitistic Dimension*, arXiv:2311.00661v2, Question
5.1(1), TeX lines 1144--1153. The paper's general-`k` comparison is not
claimed.

Evidence:

- [`2026-08-13-042003-derived-versus-sub-derived-delooping.md`](notes/2026-08-13-042003-derived-versus-sub-derived-delooping.md)
- [Paper attribution, 1 October 2026](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#delooping): Chen ordinary-comparison statement match; no proof audit in this update.

Dependencies: none

### 10. The general-k delooping comparison is false

Status: proved/agent; verified computationally over `GF(2)`, `GF(3)`, and
`GF(5)`

Statement: Let `k` be any of `GF(2)`, `GF(3)`, and `GF(5)`, and let
`Lambda=k<x,y>/(x^2,y^2,yxy)`.  Then `Lambda` is a six-dimensional local
monomial algebra and

```text
2-sub-ddell Lambda = 0 < 2-ddell Lambda.
```

Thus the general-`k` comparison in Guo--Igusa, arXiv:2311.00661v2, Question
5.1(1), is false already for `k=2`.  The inequality fails on the unique simple
module, so the modulewise strengthening is false as well.

Evidence:

- [`2026-08-17-005135-guo-igusa-general-k-counterexample.md`](notes/2026-08-17-005135-guo-igusa-general-k-counterexample.md)
- [`guo-igusa-general-k-counterexample.md`](../../results/paper-conjecture-resolutions/guo-igusa-general-k-counterexample.md)
- [`verifier`](../../experiments/paper-conjecture-resolutions/verify-guo-igusa-general-k-counterexample.py)
- [Paper attribution, 1 October 2026](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#delooping): Chen answers the same higher-k question with a different witness; the finite computations here retain their scope; no proof audit in this update.

Dependencies: none

### 11. No-gap holds through rank five for Dynkin multiple-edge-free reductions

Status: proved/agent; verified computationally

Statement: Let `Q` be a connected acyclic ordinary quiver on at most five
vertices. If deleting every pair of parallel arrows from `Q` produces a Dynkin
quiver, possibly disconnected, then the lengths of the maximal green sequences
of `Q` form an integer interval. Arrow multiplicities are arbitrary. This is an
exact finite family of wild hereditary cases of the
Brüstle--Dupont--Pérotin no-gap conjecture.

Evidence:

- [`2026-08-13-084405-no-gap-wild-hereditary-obstruction.md`](notes/2026-08-13-084405-no-gap-wild-hereditary-obstruction.md)
- [`no-gap-wild-hereditary-screen.md`](../../results/paper-conjecture-resolutions/no-gap-wild-hereditary-screen.md)
- [`verifier`](../../experiments/paper-conjecture-resolutions/no-gap-wild-hereditary-screen.py)

Dependencies: none

### 12. Hanson--Igusa's 0-Hall picture-group conjecture

Status: proved/agent

Statement: Let `Lambda` be any tau-tilting finite algebra in the power-series
0-Hall setup of Hanson--Igusa, arXiv:1904.03166v5, Definition at TeX lines
1368--1380.  The assignment

```text
X_S |-> (1-[S])^(-1)
```

extends to a group homomorphism from the picture group `G(Lambda)` to the
units of the power-series 0-Hall algebra.  More precisely, if
`h_T=sum_[M in T] [M]` is the characteristic series of a torsion class, the
homomorphism sends the torsion-class generator `g_T` to `h_T`.  This proves
the formal conjecture at source lines 1434--1438.

Evidence:

- [`2026-08-17-194950-hanson-igusa-zero-hall-conjecture.md`](notes/2026-08-17-194950-hanson-igusa-zero-hall-conjecture.md)

Dependencies: none

### 13. Barnard--Hanson's full-rank semibrick-pair conjecture is false

Status: proved/agent; verified computationally over `Q`, `GF(2)`, and `GF(5)`

Statement: Over every field `k`, let
`A=k(0->1,0->2,1->3,2->3)/(all length-two paths)`.  If `D` consists of the
arrow modules `[0->1],[0->2]` and `U` consists of `[1->3],[2->3]`, then `A`
is representation finite and `D disjoint-union U[1]` is a semibrick pair of
size `rank(A)=4`.  Its smallest containing wide subcategory is `mod A`, but
the pair is not completable.  Thus the formal conjecture in Barnard--Hanson,
arXiv:2010.08645v3, TeX lines 2408--2415, and the stronger full-rank
expectation immediately preceding it are false.

Evidence:

- [`2026-08-17-202449-barnard-hanson-full-rank-counterexample.md`](notes/2026-08-17-202449-barnard-hanson-full-rank-counterexample.md)
- [`barnard-hanson-full-rank-counterexample.md`](../../results/paper-conjecture-resolutions/barnard-hanson-full-rank-counterexample.md)
- [`verifier`](../../experiments/paper-conjecture-resolutions/verify-barnard-hanson-full-rank-counterexample.py)

Dependencies: none

### 14. McMahon's resonant-total-order conjecture is false

Status: proved/agent

Statement: Over every field, in the unique `2`-cluster-tilting subcategory of
the `2`-Auslander algebra of linearly oriented type `A_3`, the two wide
subcategories in McMahon's worked example form a resonant collection but are
incomparable under the paper's relation `prec`.  They are distinct and
nonnested, yet both contain the nonzero indecomposable module `[1;2;3]`.
Since wide subcategories are additive, the nonzero projection
`[1;2;3] direct-sum [1;2;3] -> [1;2;3]` violates the required Hom vanishing
in both directions.  Even if the definition is repaired to quantify only
over indecomposables, the arrow-induced maps `[1] -> [1;2;3]` and
`[1;2] -> [1;2;3]` still violate the two opposite vanishings.  Thus the
formal conjecture in arXiv:1808.05184v1, TeX lines 642--646, is false already
for `d=2,n=3`.  Independently of the worked example, the nested resonant pair
`(add(P_1),C)` gives the same literal contradiction, where `C` is the full
`2`-cluster-tilting subcategory; the worked example shows that removing
redundant nested members does not repair the conjecture as advertised.

Evidence:

- [`2026-08-17-205718-mcmahon-resonant-total-order-counterexample.md`](notes/2026-08-17-205718-mcmahon-resonant-total-order-counterexample.md)

Dependencies: none

### 15. McMahon's strong-torsion/maximal-pre-tilting conjecture is false

Status: proved/agent; verified computationally over `GF(2)`

Statement: Over `GF(2)`, the `2`-cluster-tilting subcategory in McMahon's
`2`-Auslander algebra of linearly oriented type `A_3` has at least `64`
distinct `2`-strong torsion classes but at most `59` maximal support
pre-`2`-tilting modules, even when pre-tilting is computed over each support
quotient.  The lower bound consists of quotient-closed exposed faces of the
dimension-vector cone.  Hence the formal conjecture in arXiv:1808.05184v1,
TeX lines 535--537, is false already for `d=2`.

Evidence:

- [`2026-08-17-215852-mcmahon-strong-torsion-counterexample.md`](notes/2026-08-17-215852-mcmahon-strong-torsion-counterexample.md)
- [`mcmahon-strong-torsion-counterexample.md`](../../results/paper-conjecture-resolutions/mcmahon-strong-torsion-counterexample.md)
- [`verifier`](../../experiments/paper-conjecture-resolutions/verify-mcmahon-strong-torsion-counterexample.py)

Dependencies: none

### 17. Caldero--Chapoton--Schiffler's winding-number conjecture is true

Status: proved/agent

Statement: Let `k` be algebraically closed, let `H=kQ_alt` for an alternating
simply-laced Dynkin quiver, put `D=D^b(mod H)`, `F=tau^(-1)[1]`, and
`C=D/F`, and let `T=direct-sum_i T_i` be the cluster-tilting object associated
to a cluster of type `A`, `D`, or `E`.  For a nonconstant closed path

```text
p: T_1 -> T_2 -> ... -> T_k=T_1
```

in the quiver of `End_C(T)^op`, let `p_21` be the subpath from `T_2` back to
`T_1`, and let `a` be the winding number determined by lifting `p` to `D`.
If `p_21` is a shortest path, then `a=1`.  This proves the complete formal
conjecture in Caldero--Chapoton--Schiffler, arXiv:math/0411238v1, TeX lines
743--747.  The proof identifies `a` with the total natural orbit degree,
uses graded quiver-with-potential mutation to make the potential homogeneous
of degree one, and uses the shortest-relation theorem to show that every
oriented chordless cycle occurs in that potential with nonzero coefficient.

Evidence:

- [`2026-08-18-004242-caldero-chapoton-schiffler-winding-conjecture.md`](notes/2026-08-18-004242-caldero-chapoton-schiffler-winding-conjecture.md)

Dependencies: none

### 18. Ardizzoni--Galluzzi--Vaccarino's obstruction-image conjecture is true

Status: proved/agent

Statement: Let `k` be algebraically closed, let `A` be a finitely generated
associative `k`-algebra, put `B=V_n(A)`, and let `f:B->k` correspond to the
representation `rho:A->M_n(k)` and module `M=k^n`.  For the paper's injection

```text
alpha: Harr^2(B,_f k) -> H^2(A,_rho M_n(k)_rho) = Ext_A^2(M,M),
```

the linear span of the obstruction classes to integrating infinitesimal
deformations of `M` is contained in `im(alpha)`.  More strongly, for every
small extension `0->I->R'->R->0` of commutative local deformation bases and
every deformation `g:B->R`, the obstruction to lifting the corresponding
representation `M_n(g) eta:A->M_n(R)` is

```text
(alpha tensor id_I)(o_B(g,R'/R)).
```

This proves the complete formal conjecture in Ardizzoni--Galluzzi--Vaccarino,
arXiv:1307.4304v3, TeX lines 178--184, at its full stated scope.

Evidence:

- [`2026-08-18-090306-ardizzoni-galluzzi-vaccarino-obstruction-image-conjecture.md`](notes/2026-08-18-090306-ardizzoni-galluzzi-vaccarino-obstruction-image-conjecture.md)

Dependencies: none

### 19. Booth's universal framed prodeformation conjecture is true

Status: proved/agent

Statement: Work over the characteristic-zero field of Booth's deformation
theory section.  Let `A` be a connective dga, let `S` be a one-dimensional
`A`-module, put `E=REnd_A(S)`, and let `E!=(BE)^*` be the limit of the
pro-Artinian dga `B^sharp E`.  Then the image of the framed deformation `E!`
under

```text
Def_A^fr(S)(E!) -> proDef_A^fr(S)(B^sharp E)
```

is the universal framed prodeformation of `S`.  Equivalently, under
`proDef_A^fr(S)(B^sharp E) ~= Hom_Ho(proArt)(B^sharp E,B^sharp E)`, its class
is the identity.  This proves Conjecture `ufpdconj` in Booth,
arXiv:2009.01590v2, TeX lines 1783--1786, at its full stated scope.

Evidence:

- [`2026-08-18-095447-booth-universal-framed-prodeformation-conjecture.md`](notes/2026-08-18-095447-booth-universal-framed-prodeformation-conjecture.md)

Dependencies: none

### 20. Kuznetsov's Nonvanishing Conjecture is false

Status: proved/literature

Statement: Let `S_t` be a generic determinantal Barlow surface in a small
neighbourhood of the distinguished Barlow surface, and let

```text
D^b(S_t)=<A_t,L_{1,t},...,L_{11,t}>
```

be the semiorthogonal decomposition of Böhning--Graf von Bothmer--Katzarkov--
Sosna, arXiv:1210.0343v1.  The component `A_t` is nonzero and admissible, but
`HH_*(A_t)=0` (indeed, also `K_0(A_t)=0`).  Hence it refutes Kuznetsov's
formal Nonvanishing Conjecture in arXiv:0904.4330v1, TeX lines 3344--3351:
if `A` is an admissible subcategory of `D^b(X)` for a smooth projective
variety `X` and `HH_*(A)=0`, then `A=0`.

Evidence:

- [`2026-08-18-113816-kuznetsov-nonvanishing-conjecture-phantom-counterexample.md`](notes/2026-08-18-113816-kuznetsov-nonvanishing-conjecture-phantom-counterexample.md)

Dependencies: none

### 21. The tame maximal-green Finiteness Conjecture is true

Status: proved/literature

Statement: If the valued quiver `Q` is mutation equivalent to an acyclic
quiver of tame type, then `Q` has only finitely many maximal green sequences.
More strongly, for every `r>=0`, any valued quiver mutation equivalent to an
acyclic valued quiver of tame representation type admits only finitely many
`r`-reddening sequences.  This proves the formally named Finiteness Conjecture
of Brüstle--Hermes--Igusa--Todorov, arXiv:1503.07945v2, TeX lines 298--300,
at its full stated scope.

Evidence:

- [`2026-08-18-202532-tame-maximal-green-finiteness-conjecture.md`](notes/2026-08-18-202532-tame-maximal-green-finiteness-conjecture.md)

Dependencies: none

### 22. Fontaine--Plamondon's exceptional unitary-frieze bound is true

Status: proved/agent; exact finite computation

Statement: For each exceptional Dynkin type
`Delta in {E6,E7,E8,F4}`, every positive integral `Delta`-frieze, and every
fixed Dynkin node, the frieze value is at most the maximum value at that node
among unitary friezes.  In fact the nodewise maxima over all friezes and over
unitary friezes are equal.  This proves the intended non-strict upper-bound
reading of the complete formal conjecture in Fontaine--Plamondon,
arXiv:1409.3698v2, TeX lines 386--392, throughout the exceptional-type scope
set by its immediately preceding sentence.

Evidence:

- [`2026-08-19-005204-fontaine-plamondon-exceptional-unitary-bound.md`](notes/2026-08-19-005204-fontaine-plamondon-exceptional-unitary-bound.md)
- [`fontaine-plamondon-exceptional-frieze-bound.md`](../../results/paper-conjecture-resolutions/fontaine-plamondon-exceptional-frieze-bound.md)
- [`verifier`](../../experiments/paper-conjecture-resolutions/verify-fontaine-plamondon-exceptional-frieze-bound.py)

Dependencies: none

### 23. Krause's almost-split finite-presentation conjecture is true

Status: proved/literature

Statement: Let `R` be an associative ring with enough idempotents and let
`Mod-R` be the category of unitary right `R`-modules.  If

```text
0 -> X -> Y -> Z -> 0
```

is an almost split sequence in `Mod-R`, then `Z` is finitely presented.  This
proves Krause's formal conjecture in *Morphisms determined by objects and flat
covers*, arXiv:1403.6039v2, TeX lines 829--835, at its full arbitrary-module-
category scope.  More strongly, Šaroch proves that an `R`-module `C` is the
codomain of a right almost split map if and only if `C` is finitely presented
and `End_R(C)` is local.

Evidence:

- [`2026-08-19-214716-saroch-proves-krause-almost-split-conjecture.md`](notes/2026-08-19-214716-saroch-proves-krause-almost-split-conjecture.md)

Dependencies: none

### 24. Gorsky--Williams's Coxeter inversion-inclusion order can be larger

Status: proved/agent; exact finite computation independently audited

Statement: In the finite Coxeter system of type `D4`, number the simple
generators so that `2` is central and put `c=s1 s2 s3 s4`.  For the two
commutation classes of reduced words for `w0`

```text
u = 1 2 1 4 2 3 2 1 4 2 3 4,
v = 3 2 4 2 1 3 2 3 4 2 1 2,
```

the rank-two inversion set of `[u]`, relative to the `c`-sorting word
`1234 1234 1234`, is properly contained in that of `[v]`, but `[u]` is not
below `[v]` in the increasing-polygon-move order.  Therefore Problem 8.4(ii)
of Gorsky--Williams, arXiv:2506.08858v1, TeX lines 2337--2341, has a negative
answer.  This `D4` order has a unique source and sink, so the witness does not
answer Problem 8.4(i).

Evidence:

- [`2026-08-19-231521-gorsky-williams-coxeter-inclusion-counterexample.md`](notes/2026-08-19-231521-gorsky-williams-coxeter-inclusion-counterexample.md)
- [`gorsky-williams-coxeter-inclusion-counterexample.md`](../../results/paper-conjecture-resolutions/gorsky-williams-coxeter-inclusion-counterexample.md)
- [`verifier`](../../experiments/paper-conjecture-resolutions/verify-gorsky-williams-coxeter-inclusion-counterexample.py)
- [`independent Sage audit`](../../experiments/paper-conjecture-resolutions/audit-gorsky-williams-coxeter-inclusion-counterexample.sage)

Dependencies: none

### 25. Darpö--Iyama Conjecture 6.2 is false

Status: refuted

Statement: For every field `k`, the finite-dimensional `k`-algebra `A=k` is
`d`-representation-finite for every positive integer `d`.  Indeed,
`mod(k)=add(k)` is semisimple and functorially finite in itself, so both
Ext-orthogonals in the definition of a `d`-cluster-tilting subcategory equal
`mod(k)`.  Thus there are infinitely many such `d`, refuting Conjecture 6.2 of
Darpö--Iyama, *d-Representation-finite self-injective algebras*,
arXiv:1702.01866v3, TeX lines 2878--2881, at its full stated scope.

Evidence:

- [`2026-08-20-093837-darpo-iyama-finite-d-counterexample.md`](notes/2026-08-20-093837-darpo-iyama-finite-d-counterexample.md)

Dependencies: none

### 26. Miller's solvable-subgroup detection conjecture is true

Status: proved/agent

Statement: Let `G` be a finite group, let `V` be a real `G`-representation,
and define `pi_V(H)=dim_R(V^H) mod 2`. If the representation sphere `S^V` is
non-orientable, then `pi_V` is nonconstant on the solvable subgroups of `G`.
This proves the formally labelled conjecture `q:solv_cond` in Sam K. Miller,
*Non-orientable representation spheres*, arXiv:2608.18015v1, TeX lines
514--516. The proof applies Solomon induction inside each subgroup of `G`:
fixed-space dimensions are integral linear combinations of those for
quasi-elementary, hence solvable, subgroups, and the coefficients sum to one.

Evidence:

- [`2026-08-20-095149-miller-solvable-detection-solomon-induction.md`](notes/2026-08-20-095149-miller-solvable-detection-solomon-induction.md)

Dependencies: none

### 27. Treffinger's connected bounded-length torsion-lattice conjecture is false

Status: refuted

Statement: Let `A=CQ` for the Kronecker quiver `Q: 1 ==>> 2` and let `l=2`.
The Hasse quiver of `tors_2 A` is disconnected. Indeed, Treffinger's own
Example 3.20 identifies a full block of this quiver with the power-set Hasse
graph of `P^1(C)`, attached to the remaining vertices only at the empty and
full subsets. A vertex indexed by an infinite coinfinite subset cannot reach
either attachment by a finite edge path, since each power-set cover changes
one element. This refutes Conjecture 3.18 of *Scattering diagrams for Artin
algebras*, arXiv:2608.04233v1, TeX lines 1142--1144, at its full stated scope.

Evidence:

- [`2026-08-20-101122-treffinger-connected-torsion-lattice-counterexample.md`](notes/2026-08-20-101122-treffinger-connected-torsion-lattice-counterexample.md)

Dependencies: none

### 28. Fontaine--Plamondon's exceptional frieze-count conjecture is false

Status: refuted

Statement: The exact positive-integral-frieze census in type `E8` contains
`26,952` distinct friezes: `25,080` unitary friezes, `1,596` extensions of
`D4` cores, `272` extensions of `D6` cores, and four interior `E8` friezes.
This contradicts the asserted `E8` count `26,592` in Fontaine--Plamondon,
*Counting friezes in type D_n*, arXiv:1409.3698v2, Conjecture
`conj::other`, TeX lines 394--396 (also lines 84--89), and therefore refutes
that four-type count conjecture.  The same exact census confirms its `E6`,
`E7`, and `F4` numbers.

Evidence:

- [`2026-08-20-125440-fontaine-plamondon-e8-count-counterexample.md`](notes/2026-08-20-125440-fontaine-plamondon-e8-count-counterexample.md)
- [`fontaine-plamondon-exceptional-frieze-bound.md`](../../results/paper-conjecture-resolutions/fontaine-plamondon-exceptional-frieze-bound.md)
- [`verifier`](../../experiments/paper-conjecture-resolutions/verify-fontaine-plamondon-exceptional-frieze-bound.py)

Dependencies: Claim [22](CLAIMS.md#22-fontaine--plamondons-exceptional-unitary-frieze-bound-is-true)'s exhaustive exceptional-frieze certificate

### 29. Reineke's `q-1` positivity conjecture is false

Status: refuted; independently verified computationally over `GF(2)` and
`GF(3)`

Statement: Let `Q` be the quiver on vertices `0,1,2` with one arrow in each
direction between `0` and `2` and between `1` and `2`, and let
`d=(2,2,2)`. The polynomial counting absolutely simple `F_q`-representations
of `Q` of dimension vector `d` is

```text
P_{M_d^simp(Q)}(q)
  = q^5-3q^4+3q^3-2q^2+2q-1
  = (q-1)^5+2(q-1)^4+(q-1)^3-(q-1)^2.
```

Thus its `(q-1)^2` coefficient is negative, refuting the formally labelled
Conjecture `conjpos` in Reineke, *Moduli of Representations of Quivers*,
arXiv:0802.2147v1, TeX lines 867--870, at its full stated scope.

Evidence:

- [`2026-08-20-152342-reineke-qminus1-positivity-counterexample.md`](notes/2026-08-20-152342-reineke-qminus1-positivity-counterexample.md)
- [`reineke-qminus1-counterexample.md`](../../results/paper-conjecture-resolutions/reineke-qminus1-counterexample.md)
- [`Sage verifier`](../../experiments/paper-conjecture-resolutions/verify-reineke-qminus1-counterexample.sage)

Dependencies: none

### 30. Dequêne--Roy's diamond-mutation quotient is Boolean

Status: proved/agent

Statement: Let `Q` be any orientation of the Dynkin quiver `A_n`.  The
equivalence relation `≈_{E_diamond}` of Dequêne--Roy on the lattice
`Tilt(Q)` of basic tilting representations is a lattice congruence, and

```text
Tilt(Q) / ≈_{E_diamond} is isomorphic to B_{n-1}.
```

This proves Conjecture `conj:latticequotient` in Dequêne--Roy, *Exact
structures and maximal canonically Jordan recoverable subcategories for
modules over type A algebras*, arXiv:2509.25012v3, TeX line 185, at its full
stated scope and over the paper's standing field convention.

Evidence:

- [`2026-08-20-164555-dequene-roy-tilting-congruence-proof.md`](notes/2026-08-20-164555-dequene-roy-tilting-congruence-proof.md)

Dependencies: none

### 31. Minimal-dimensional principal quiver Grassmannians are equidimensional

Status: proved/agent

Statement: Let `Q` be a Dynkin quiver, let `P` and `I` be respectively a
projective and an injective representation, and let `M` have dimension vector
`dim P+dim I`. If

```text
dim Gr_{dim P}(M) = <dim P,dim I>,
```

then `Gr_{dim P}(M)` is equidimensional. This proves Fedotov--Feigin,
*PrIncipal quiver Grassmannians: conjectures*, arXiv:2512.09731v1,
Conjecture 5.3 (source TeX lines 644--648), at its full stated scope. More
generally, for any finite quiver, every nonempty `Gr_e(M)` whose dimension is
the Euler expected dimension `<e,dim M-e>` is equidimensional.

Evidence:

- [`2026-08-20-192907-fedotov-feigin-equidimensionality-proof.md`](notes/2026-08-20-192907-fedotov-feigin-equidimensionality-proof.md)

Dependencies: none

### 32. Self-injective algebras are non-counital Frobenius

Status: proved/literature

Statement: Let `A` be a finite-dimensional self-injective algebra over a
field of characteristic zero.  There is a nonzero coassociative `A`-bimodule
map

```text
Delta:A -> A tensor A.
```

Moreover, such a map can be chosen counital if and only if `A` is Frobenius.
This is Hernandez--Walton--Yadav, *On non-counital Frobenius algebras*,
arXiv:2204.14182v3, Conjecture 1.8 (`main-conj`, source TeX lines 269--271),
at its full stated scope.  Chirvasitu, *Coassociative structures on
self-injective algebras*, arXiv:2509.21435v1, Theorem 1.1 (source TeX lines
533--537; proof lines 740--820), proves the stronger existence of an
injective such map over an arbitrary field.  The repository also contains an
independent agent proof via self-injectivity of the enveloping algebra.

Evidence:

- [`2026-08-20-211723-chirvasitu-settles-noncounital-frobenius.md`](notes/2026-08-20-211723-chirvasitu-settles-noncounital-frobenius.md)
- [`2026-08-20-195124-self-injective-noncounital-frobenius-proof.md`](notes/2026-08-20-195124-self-injective-noncounital-frobenius-proof.md)

Dependencies: none

### 33. A minimal CK-generator need not be tilting

Status: refuted

Statement: Let `k` be any field, let `Q` be the quiver `1 -> 2 -> 3`, let
`A=rep_k(Q)`, and equip `A` with its maximal exact structure `E_max`.  With
interval notation, put

```text
T = [1,3] direct-sum [1,1] direct-sum [2,2].
```

Then `CK_E_max(T)=A`, and no indecomposable summand can be removed from the
basic object `T` while retaining a maximally `E_max`-adapted,
extension-closed CK-closure.  Nevertheless the nonsplit sequence

```text
0 -> [2,2] -> [1,2] -> [1,1] -> 0
```

shows that `T` is not rigid and hence is not tilting.  This refutes
Dequêne--Roy, *Exact structures and maximal canonically Jordan recoverable
subcategories for modules over type A algebras*, arXiv:2509.25012v3,
Conjecture `conj:TiltasmingenCK` (`Further.tex:173--175`), at its full stated
scope.

Evidence:

- [`2026-08-20-214146-dequene-roy-ck-minimality-counterexample.md`](notes/2026-08-20-214146-dequene-roy-ck-minimality-counterexample.md)

Dependencies: none

### 34. Incoming semibricks determine bounded torsion classes

Status: proved/agent

Statement: Let `A` be an Artin algebra and `l` a nonnegative integer.  For
`l>=1` and every `U in tors_{l-1} A`, the fiber of the restriction map
`tors_l A -> tors_{l-1} A` over `U` is a power-set lattice, with coordinates
the length-`l` bricks lying in the fiber maximum but not its minimum.  It
follows (including the trivial case `l=0`) that `tors_l A` is strongly
coatomic and that the map

```text
T_l |-> S^-_{T_l}
```

from a bounded torsion class to the semibrick labelling its incoming Hasse
arrows is injective.  Hence the pair `(S^-_{T_l},S^+_{T_l})` determines
`T_l`, proving Treffinger, *Scattering diagrams for Artin algebras*,
arXiv:2608.04233v1, Conjecture 3.19 (`main.tex:1146-1148`), at its full stated
scope.

Evidence:

- [`2026-08-22-151246-treffinger-semibrick-determination-proof.md`](notes/2026-08-22-151246-treffinger-semibrick-determination-proof.md)

Dependencies: none

### 35. Zig-zag principal quiver Grassmannians have the conjectured deepest fiber

Status: proved/agent

Statement: Let `Q` be either alternating orientation of the Dynkin quiver
`A_n` over an algebraically closed field of characteristic zero. Put

```text
P = direct_sum_i P_i,
I = direct_sum_i I_i,
Z = (direct_sum_{i=1}^{n-1} U(i,i+1))
    direct_sum (direct_sum_{i=1}^n S_i^2).
```

For every representation `M` of dimension `dim(P direct_sum I)`,

```text
dim Gr_{dim P}(M)=2n-1
    iff M degenerates to Z.
```

Thus `Z` is the unique deepest expected-dimensional representation `M^2`.
Moreover, `Gr_{dim P}(Z)` is the reduced squarefree-monomial complete
intersection with one equation `x_a y_a=0` for each edge `a`. It has exactly
`2^(n-1)` irreducible components, each of dimension `2n-1`. This proves
Fedotov--Feigin, *PrIncipal quiver Grassmannians: conjectures*,
arXiv:2512.09731v1, Conjecture 5.6 (source TeX lines 694--698), at its full
stated scope.

Evidence:

- [`2026-08-22-172713-fedotov-feigin-zigzag-components-proof.md`](notes/2026-08-22-172713-fedotov-feigin-zigzag-components-proof.md)

Dependencies: none

<a id="36-finite-dimensional-complexified-gentle-real-algebras-have-the-listed-forms"></a>

### 36. Algebraic real descent for locally gentle algebras

Status: proved/agent

Statement: If the complexification of a unital real algebra A is Morita
equivalent over ℂ to a locally gentle algebra on a finite quiver, every connected component of A is locally complexified-gentle
of uniform type over ℝ or ℍ, or of special type, in the sense of
Li–Zhang, arXiv:2512.08194v2, Definition 3.11. There are finitely
many components. No finite-dimensionality hypothesis is needed.
This proves the necessity in Conjecture 3.16 with connectedness
meaning absence of a nontrivial central idempotent. The converse
is the source’s Theorem A. If connectedness instead only requires
some connected quiver presentation with arbitrary ideal, as a
literal reading of source line 366 permits, the assertion for a
single type fails for a disconnected product, even in finite
dimension.

Evidence:

- [Algebraic descent and the two connectedness conventions](notes/2026-12-31-201734-algebraic-real-descent-for-locally-gentle-algebras.md). Constructing subagent coxeter, no independent audit or owner check.
- [Original finite-dimensional descent](notes/2026-09-13-095117-li-zhang-finite-dimensional-descent.md).

Dependencies: none from the claim catalog.

### 37. Symplectic cell intersections need not be coordinate group orbits

Status: `proved/agent`.

Statement: In Feigin--Lanini--Micheli--Pütz's X(2,6) over C, there is a
symplectic juggling pattern K for which C_K∩X(2,6)^sp is an affine plane
and G^sp p_K is an affine line. There is a symplectic coordinate point p_J
in the closure of that intersection which is not in the closure of G^sp p_K.
Thus the cell/orbit identification in arXiv:2407.00654v2, proposition
`goodcells`, and its induced coordinate-orbit closure formulation are false.
This does not refute the literal cell-intersection Conjecture 4.9.

Evidence:

- [Explicit witness, proof, and certificate](notes/2026-09-13-104404-symplectic-cell-orbit-obstruction.md).

Dependencies: none from the claim catalog.

### 38. Derived closure of biserial fractional Brauer graph algebras

Status: proved/agent

Statement: Over every algebraically closed field, every basic
finite-dimensional algebra derived equivalent to a biserial fractional
Brauer graph algebra is again a biserial fractional Brauer graph algebra.
This includes non-admissible sources and characteristics dividing the
Nakayama order. For an admissible source the cyclic Nakayama cover
descends to a Brauer graph orbit algebra derived equivalent to the
source orbit algebra. A free cyclic action and Brauer graph orbit
algebra alone need not give stable biseriality, as shown by the
earlier example in characteristic different from two.

Evidence: [Derived closure](notes/2026-12-31-193011-derived-closure-of-biserial-fractional-brauer-graph-algebras.md), constructing agent
Codex /root/coxeter. No independent audit or owner check. The
[admissible descent theorem](notes/2026-09-13-105917-xing-cyclic-cover-reduction.md)
and its example excluding unrestricted ascent remain valid.

Dependencies: Xing, arXiv:2605.27738v1, Conjecture 1.3. Xi–Zhang,
arXiv:2310.04012v3. Antipov–Zvonareva, arXiv:1908.09645v3. Rouquier,
arXiv:1008.1971v1. Exact locators are in the evidence.

### 39. Signed combinatorial Serre formality need not imply Serre formality

Status: `proved/agent`; author-checked fixed integer certificate; not
independently audited or owner-checked.

Statement: For every field k of characteristic two there is a finite lattice
L with 33 elements such that A=kL satisfies the signed combinatorial
Serre-formality criterion but is not Serre formal. Thus A is not periodic
Serre formal, understood to include the stalk condition for injective
Serre orbits. This refutes the signed interpretation of Marczinzik’s
appendix conjecture in arXiv:2603.23354v1 already adopted in this repository.
The witness fails the source’s literal unsigned premise; failure of bare
fractional Calabi–Yau periodicity is not asserted.

Evidence:

- [Complete proof, exact source boundary and finite certificate](notes/2026-09-28-074706-signed-serre-formality-counterexample.md).

Dependencies: none from the claim catalog.

### 40. A connected counterexample to the Strong Rickard conjecture

Status: proved/agent; independently audited; conjecture refuted

Statement: Over every field k, let E be the k-linear category on the
nonnegative integers with arrows i->i+1 and every length-two path zero,
and let C be the free k-linear path category of the descending ray
i->i-1. Let Y and X be their respective additive idempotent completions.
These are connected, essentially small, Hom-finite categories and satisfy
D(Mod-X)≃D(Mod-Y), but D^-(Mod-X) and D^-(Mod-Y) are not triangle
equivalent. Mod denotes all contravariant additive functors to abelian
groups. This refutes (0)=>(1) of Sauter's Strong Rickard conjecture,
arXiv:2208.06381v1, without asserting a counterexample for individual
finite-dimensional algebras. The separate Rickard-Lemma conjecture is
addressed by 41 using the opposite categories.
More generally, any bounded-above derived equivalence between module
categories over small additive categories has uniform cohomological bounds
in both directions and preserves finiteness of global dimension.

Evidence:
- [Explicit categories, all-degree proof, independent audits and source comparison](../homological-implications/notes/2026-09-27-110205-connected-counterexample-to-strong-rickard.md)

Dependencies: none in this catalog; the note checks Keller's tilting-set derived Morita theorem.

### 41. A connected counterexample to the Rickard-Lemma conjecture

Status: proved/agent; independently audited; conjecture refuted

Statement: Over every field k, let H be the free k-linear ascending ray
and R the descending ray with all length-two paths zero. Let X,Y be
small skeletons of their respective additive idempotent completions.
Then K^b(X)≃K^b(Y), but no equivalence
D^b(mod_infinity-X)≃D^b(mod_infinity-Y) restricts to an equivalence of
these perfect subcategories. Here mod_infinity consists of contravariant
modules with a projective resolution whose terms are finitely generated;
the resolution need not be finite. This refutes Sauter's separately labelled
Rickard-Lemma conjecture, arXiv:2208.06381v1, Conjecture 6.22. The categories
are connected and Hom-finite, with finite-dimensional representables.
No assertion of intrinsic inequivalence of the bounded derived categories
or a counterexample for individual finite-dimensional algebras is made.

Evidence:
- [Opposite-ray construction, perfect-subcategory obstruction and independent audit](../homological-implications/notes/2026-09-27-111230-connected-counterexample-to-rickard-lemma.md)

Dependencies: none in this catalog; Keller's tilting-set theorem is checked in the note.

### 42. A connected nonsplit counterexample to the ideq-tilting conjecture

Status: proved/agent; independently audited; conjecture refuted

Statement: Over every field k there is an essentially small, connected,
Hom-finite, idempotent-complete exact k-category E with enough projectives
and intrinsic global dimension 1, and an idempotent-complete additive
category C, such that D^b(E)≃D^b(mod_infinity-C) by an equivalence
restricting to Thick_D(P_E^{<infinity})≃K^b(C), but the projective
0-tilting subcategory of E is not ideq. Here ideq means that the canonical
derived tilting functor is essentially surjective, and mod_infinity
allows infinite resolutions with finitely generated projective terms.
This refutes (c)=>(b) in Sauter's Conjecture 6.25, arXiv:2208.06381v1,
even for a connected non-split exact structure. It is a distinct conjecture
consequence of the ray construction in 41, not a counterexample for an
individual finite-dimensional algebra.

Evidence:
- [Morphism-category construction, tensor tilting set, infinite Ext witness and independent audits](../homological-implications/notes/2026-09-27-112427-connected-nonsplit-counterexample-to-ideq-tilting.md)

Dependencies: 41 (underlying ray tilting construction, repeated explicitly in the note).

### 43. Jacobian mutation is one flip of a finite torsion lattice

Status: proved/agent (/root/fresh_candidates); not independently audited

Statement: Over C, let (Q,W) be a quiver with potential, with Q having
no loops or 2-cycles, whose Jacobian algebra J(Q,W) is finite-dimensional
and whose lattice L of torsion classes of finite left modules is finite.
For any vertex i, partition L into the classes excluding the vertex simple
S_i and the classes containing S_i. Reversing precisely the Hasse covers
crossing this partition and taking transitive closure gives a lattice
isomorphic to tors J(mu_i(Q,W)); the latter is finite. No nondegeneracy
assumption on W is needed. This proves Nagano's QP-mutation conjecture,
arXiv:2605.09601v2, under its standing finite-poset convention over C.
No assertion for infinite torsion lattices is made.

Evidence:
- [Constructing-agent proof, exact finite scope and source provenance](../homological-implications/notes/2026-09-27-113949-jacobian-mutation-as-a-torsion-lattice-flip.md)

Dependencies: none in this catalog; the note identifies the derived-heart,
spherical-twist and torsion-lattice literature ingredients.

### 44. Higher tau-tilting modules are tilting over their annihilator quotients

Status: proved/literature

Statement: Let Lambda be an Artin algebra and n a positive integer.
Every tau_n-tilting finite left Lambda-module M in the sense of
Martínez--Mendoza is an n-tilting module over B=Lambda/ann(M), and is
tau_n-rigid over B. Its tau_n-perpendicular subcategory is preenveloping
in mod Lambda. Thus Conjectures 1 and 2 of arXiv:2206.11755v2 follow from
Cao--Wei's generalized two-term silting theorem, arXiv:2402.17477v1,
without any rank-question assumption. This is a literature consequence,
not a new campaign proof.

Evidence:
- [Exact theorem match, handedness and source locators](../homological-implications/notes/2026-09-27-115808-martinez-mendoza-conjectures-already-follow-from-cao-wei.md)

Dependencies: none in this catalog; the note matches Cao--Wei's two
propositions with Martínez--Mendoza's quotient-tilting equivalence.

### 45. The even-global-dimension QF-1 criterion is false

Status: proved/agent (/root/fresh_candidates); conjecture refuted; not independently audited

Statement: Over every field k there is a connected, basic, 21-dimensional
k-algebra A with five simple modules such that gl.dim A=dom.dim A=4 and
pd tau_4(DA)=3, but A is not QF-1. Modules are finite-dimensional right
modules, D is k-duality and tau_4=tau Omega^3. This refutes
Cruz--Marczinzik Conjecture 4.8, equivalently (3)=>(1) in Conjecture 4.1
of arXiv:2502.08422v2, for the required even global dimension.
The all-field scope is a symbolic constructing-agent proof; the attached
exact computational certificate has the single-field scope F_3.

Evidence:
- [Explicit presentation, resolutions, higher translate and QF-1 obstruction](../homological-implications/notes/2026-09-27-122035-counterexample-to-even-dimensional-qf1-conjecture.md)
- [Finite certificate and reproduction manifest](../../results/homological-implications/cruz-marczinzik-qf1-counterexample.md)

Dependencies: none in this catalog; the note cites Morita's QF-1 criterion
as stated in Cruz--Marczinzik Theorem 2.2.

### 46. Cartan entries do not bound support tau-tilting counts

Status: proved/agent (/root/fresh_candidates); conjecture refuted; not independently audited

Statement: Over every field k there are connected basic nine-dimensional
k-algebras A and B with the same quiver and the same Cartan matrix such
that B is representation-finite, but a_3(A)=18>16=a_3(B). Here a_s counts
isomorphism classes of basic support tau-tilting finite right modules with
s indecomposable summands. In particular, this refutes Wang's Conjecture
4.13 in arXiv:2010.05206v3 over its required algebraically closed fields
of positive characteristic. The all-field scope is a constructing-agent
proof; the accompanying computational certificate is over F_3.

Evidence:
- [Diamond algebras, symbolic proof and source eligibility](../homological-implications/notes/2026-09-27-135001-counterexample-to-wang-cartan-monotonicity.md)
- [Finite certificate and reproduction manifest](../../results/homological-implications/wang-cartan-tau-tilting-counterexample.md)

Dependencies: none in this catalog.

### 47. Nested tau-perpendicular inheritance is false

Status: proved/agent (/root/paper_candidates); conjecture refuted; not independently audited

Statement: Over every field k there is a connected basic 12-dimensional
gentle algebra A and wide subcategories V⊂W⊂mod A such that V and W
are tau-perpendicular in mod A, but V is not tau-perpendicular in W.
Modules are finite-dimensional right modules; taking Lambda=A^op gives
the source's left-module convention. This refutes Buan–Hanson's formal
conjecture `conj:iteratedReduction` in arXiv:2107.01141v3. The all-field
scope is symbolic; the accompanying computational certificate is over F_2.

Evidence:
- [Explicit algebra, reductions, elementary obstruction and source eligibility](../homological-implications/notes/2026-09-27-140645-counterexample-to-nested-tau-perpendicular-inheritance.md)
- [Fixed-witness certificate and reproduction manifest](../../results/homological-implications/buan-hanson-nested-tau-perpendicular.md)

Dependencies: none in this catalog; the proof uses the established
composition direction of Buan–Hanson and AIR's presentation criterion.

### 48. An indecomposable syzygy orbit need not be tau-rigid

Status: proved/agent (/root/fresh_candidates); conjecture refuted; not independently audited

Statement: Over every algebraically closed field k of characteristic
other than two there is a 46-dimensional dimer tree algebra A with an
admissible order-two automorphism sigma and an indecomposable syzygy
finite right module M such that dim Hom_A(M,tau(sigma M))=1. Hence
M⊕sigma M is not tau-rigid. This refutes Schiffler–Serhiyenko Conjecture
6.9 in arXiv:2211.14580v2. The field scope is established symbolically;
the computational certificate is over F_3. The separate individual-syzygy
conjecture is refuted by the distinct example in Claim 49.

Evidence:
- [Explicit projectives, syzygy, cross Hom and source eligibility](../homological-implications/notes/2026-09-27-140645-counterexample-to-syzygy-orbit-tau-rigidity.md)
- [Fixed-witness certificate and reproduction manifest](../../results/homological-implications/dimer-syzygy-orbit-counterexample.md)

Dependencies: none in this catalog.

### 49. An individual indecomposable syzygy need not be tau-rigid

Status: proved/agent (/root/fresh_candidates); conjecture refuted; not independently audited

Statement: Over C there is a connected 37-dimensional dimer tree algebra
B with eight simple modules, all chordless cycles triangular, and boundary
arrows forming a simple unoriented cycle, with an indecomposable finite
right module M=Omega^3(S_2) such that End_B(M)=C and
dim Hom_B(M,tau_B M)=1. This refutes Schiffler–Serhiyenko Conjecture 8.3
in arXiv:2106.06496v3, including its newly added quiver condition (Q3).
The proof over C is symbolic; the fixed computational certificate is over F_3.

Evidence:
- [Explicit algebra, syzygy, minimal presentation and source eligibility](../homological-implications/notes/2026-09-27-142406-counterexample-to-individual-syzygy-tau-rigidity.md)
- [Fixed certificate and reproduction manifest](../../results/homological-implications/dimer-individual-syzygy-counterexample.md)

Dependencies: none in this catalog; the source's Jacobian realization
and projective presentation criterion identify the required hypotheses.

### 50. Iterated SGC extensions preserve homological dimensions

Status: proved/agent (/root/homological_candidates); not independently audited

Statement: Let A_0 be a finite-dimensional gendo-symmetric algebra over
any field, D its vector-space duality, and recursively set
A_{i+1}=End_{A_i}(basic(A_i⊕DA_i)), using finite right modules.
For every i≥0, domdim(A_i)=domdim(A_0),
id((A_i)_{A_i})=id((A_0)_{A_0}), and
id(_{A_i}A_i)=id(_{A_0}A_0), with infinity allowed separately in all
three equalities. Thus the Gorenstein property and Gorenstein dimension
are preserved, resolving the unnumbered conjecture on printed p.56 of
Marczinzik's 2017 thesis, DOI 10.18419/opus-9106.

Evidence:
- [Constructing-agent resolution-transport proof and exact source scope](../homological-implications/notes/2026-09-27-142406-invariance-under-iterated-sgc-extensions.md)

Dependencies: none in this catalog; the note supplies the transport
argument and identifies the gendo-symmetric literature ingredients.

### 51. Finite homological dimension does not characterize signed tilting classes

Status: proved/agent (/root/fresh_candidates); conjecture refuted; not independently audited

Statement: Over C, let R be the category of finite right modules over
the six-dimensional path algebra of 1→2→3, stratified by {1,2}<{3}.
Then R is finite fully stratified. For epsilon=(−,+), its indecomposable
epsilon-tilting object T_epsilon(1)=S_1 has projective dimension one
but does not belong to Tilt_+(R). Also T_+(2)=S_2 has injective dimension
one but does not belong to Tilt_−(R). Here Tilt_+ and Tilt_− are the
source's positive and negative standard/costandard filtration classes.
This refutes both finite-dimension implications in Brundan–Stroppel
Conjecture 4.15 of arXiv:1808.08022v4. The proof over C is symbolic;
the fixed computational certificate is over F_3.

Evidence:
- [Two-stratum construction, full proof and source eligibility](../homological-implications/notes/2026-09-27-143600-counterexample-to-the-epsilon-tilting-conjecture.md)
- [Fixed certificate and reproduction manifest](../../results/homological-implications/epsilon-tilting-counterexample.md)

Dependencies: none in this catalog; only the source's definitions and
indecomposable tilting-object labels enter the elementary construction.

### 52. Three-dimensional cohomology need not give discrete compact dg modules

Status: proved/agent (/root/paper_candidates); conjecture refuted; not independently audited

Statement: Let A=C[x]/(x³), with |x|=2 and zero differential, and
f(M)=dim_C H*RHom_A(M,C) for compact right dg modules. There is an
integer 1≤n≤64 with uncountably many indecomposable objects of per(A)
having f=n, even modulo suspension. The Auslander–Reiten quiver of
per(A) has uncountably many components. Since A is simply connected,
Gorenstein and has one-dimensional cohomology in precisely degrees
0,2,4, this refutes Schmidt Conjecture 6.1 of arXiv:0801.0651v1,
including its intended finiteness modulo shifts and its explicit
countability consequence.

Evidence:
- [Constructing-agent parameter-space proof and source eligibility](../homological-implications/notes/2026-09-27-144943-counterexample-to-schmidt-compact-dg-finiteness.md)
- [Integer certificate and reproduction manifest](../../results/homological-implications/schmidt-dg-parameter-family.md)

Dependencies: none in this catalog; the note identifies the source's
compact-category and Auslander–Reiten results used in the construction.

### 53. Euler forms and spherelike Serre orbits do not determine gentle derived categories

Status: proved/agent (/root/homological_candidates); conjecture refuted; not independently audited

Statement: Over k=overline(F_2), there exist connected finite-dimensional
gentle algebras A_0,A_1, each with ten simple modules and global dimension
two, whose integral Euler forms are equivalent and whose isomorphism
classes of d-spherelike objects admit Serre-equivariant bijections for
every integer d, although D^b(mod A_0) and D^b(mod A_1) are not equivalent.
Here d-spherelike means Hom*(X,X)=k⊕k[−d]; the statement holds both
with HKP's nilpotent convention and with disconnected degree-zero objects
included. This refutes the formal recognition conjecture in
Hochenegger–Kalck–Ploog arXiv:1502.06838v4, TeX222–240.
The fixed computational certificate is over F_2; the categorical proof
is over its algebraic closure.

Evidence:
- [Explicit pair, constructing-agent surface proof and source eligibility](../homological-implications/notes/2026-09-27-150836-counterexample-to-spherelike-derived-recognition.md)
- [Fixed certificate and reproduction manifest](../../results/homological-implications/hkp-spherelike-counterexample.md)

Dependencies: none in this catalog; the note identifies the gentle
surface model and line-field classification used in the proof.

### 54. An unmarked derived quotient does not determine marked periodicity

Status: proved/agent (/root/paper_candidates); conjecture refuted; not independently audited

Statement: Over C there exist a complete local isolated hypersurface R,
a maximal Cohen–Macaulay R-module M and A=End_R(R⊕M), with e=id_R and
A/AeA≅C[ε]/(ε²), for which two allowed identity-shift periodic models
of the derived stable endomorphism algebra of M are isomorphic as
unmarked C-dg algebras but are not quasi-isomorphic over
C[θ,θ⁻¹], |θ|=2. Both have the identical input derived quotient A/^L AeA.
Thus Booth's marked-periodicity recovery Conjecture `perconj` in
arXiv:2003.05439v3, TeX1303–1305, is false.

Evidence:
- [Fixed hypersurface, full constructing argument and source eligibility](../homological-implications/notes/2026-09-27-161503-counterexample-to-marked-periodicity-recovery.md)
- [Author-run rational certificate and reproduction manifest](../../results/homological-implications/booth-marked-periodicity.md)

Dependencies: none in this catalog; the note identifies Booth's dg
comparison and Dyckerhoff's generator and relative Hochschild results.

### 56. DHKK complexity can remain nonzero at negative parameters

Status: proved/agent (/root/homological_candidates); conjecture refuted; not independently audited

Statement: For every field k, let R=k[x,y]/(x,y)^2 and S=R/(x,y).
Then S is a thick generator of Dsg(R), and its DHKK complexity satisfies
δ_t(S,S)=1 for −log(2)≤t≤0 and δ_t(S,S)=0 otherwise. The set of real
parameters admitting nonzero complexity for some thick generator and
some object is exactly [−log(2),0]. In particular this refutes Takahashi's
published Conjecture 1 (Comptes Rendus Mathématique 361 (2023), p.1611,
DOI10.5802/crmath.482), restated as Araya–Iima–Takahashi Conjecture 1.1
in arXiv:2310.15475v1. The fixed computational certificate covers only
the algebra and first syzygy over F_2; the categorical result is symbolic.

Evidence:
- [Full constructing proof and exact source eligibility](../homological-implications/notes/2026-09-27-165333-counterexample-to-dhkk-vanishing.md)
- [Author-run finite certificate and reproduction manifest](../../results/homological-implications/takahashi-dhkk.md)

Dependencies: none in this catalog; the note identifies Chen's
radical-square-zero singularity model and the DHKK definitions used.

### 57. Functorially finite binuclear intervals admit covers toward every larger interval

Status: proved/agent (/root); not independently audited

Statement: Let A be a finite-dimensional algebra over any field, and order
binuclear intervals in tors(mod A) coordinatewise by inclusion of their
endpoints. If J=[T,U] has functorially finite endpoints and J<I, then
there is a binuclear interval K with J covered by K≤I, both endpoints
functorially finite, and either K^−=T or K^+=U. This proves the intended
strict-comparison form of Hanson Conjecture 5.9, arXiv:2305.06031v2,
`conj:cover`; the printed weak comparison includes an impossible equality
case, explicitly corrected in the evidence note.

Evidence:
- [Constructing proof and exact source eligibility](../homological-implications/notes/2026-09-27-171205-hanson-facial-cover-conjecture.md)
- [Source manifest](../../results/homological-implications/hanson-facial-cover.md)

Dependencies: none in this catalog; HRS tilting, Koenig–Yang's silting-heart
theorem, and the Asai–Pfeifer/Hanson interval results are identified in the note.

### 58. A transcendental field extension need not preserve finite Ext-index

Status: proved/agent (/root/homological_candidates); conjecture refuted; not independently audited

Statement: There exists a one-dimensional commutative noetherian local
Q-algebra R with Ext-index(R)≤1 and Ext-index(R⊗_Q Q(t))=∞, where t is
transcendental. This refutes Nasseh–Yoshino Conjecture (E),
arXiv:0712.2866v1, lines 215–217, in its stated noetherian scope.
Ext-index is the supremum of finite eventual Ext cutoffs over pairs of
finitely generated modules. No finite-dimensional base-algebra assertion
is made.

Evidence:
- [Full constructing proof and source eligibility, including access limits](../homological-implications/notes/2026-09-27-171436-ext-index-field-extension-counterexample.md)
- [Author-run bounded QPA certificate and reproduction manifest](../../results/homological-implications/ext-index-field-extension.md)

Dependencies: none in this catalog; the Jørgensen–Şega and
Nasseh–Sather-Wagstaff–Takahashi–VandeBogert inputs are identified in the note.

### 59. Dimension vectors and AR intervals do not characterize extension middle terms

Status: proved/agent (/root/paper_candidates); preprint conjecture refuted; not independently audited

Statement: Over every field k, a connected hereditary path algebra kQ of
Dynkin type E7 has indecomposables U,V and a module X with
dim X=dim U+dim V and U≺Y≺V for every indecomposable summand Y of X,
where ≺ is strict Auslander–Reiten path order, but no short exact sequence
0→U→X→V→0 exists. This refutes Fang–Fourier–Reineke Conjecture 2 in
arXiv:1911.11828v2, §4.3, TeX526–528. The journal version omits this
conjecture without a located explanation.

Evidence:
- [Explicit modules, constructing proof and source comparison](../homological-implications/notes/2026-09-27-173605-counterexample-to-the-dynkin-extension-criterion.md)
- [Author-run finite QPA certificate and reproduction manifest](../../results/homological-implications/ffr-extension-counterexample.md)

Dependencies: none in this catalog; standard Dynkin representation-directedness
and radical generation by irreducible maps are identified in the note.

### 60. The uniserial radical-embedding criterion holds for triangular algebras

Status: proved/agent (/root/paper_candidates); not independently audited

Statement: For every field k and finite-dimensional split basic triangular
algebra A=kQ/I, Boldt–Mojiri Conjecture 3.2 (arXiv:0711.3464v1,
TeX336–359) holds in full. For a finite-dimensional left uniserial module U
with mast p, the radical embedding JU→U is irreducible if and only if U is
nonsimple and the source's conditions (a) and (b) hold: the outward-arrow
and bypass conditions, together with the simultaneous incoming-arrow
identities and bypass identities for a basis {rp+J²p} of Jp/J²p.
Here J=rad A and paths compose right to left. The exact arrow sets,
identities and quantifiers are reproduced in the evidence note.

Evidence:
- [Full constructing proof and exact source eligibility](../homological-implications/notes/2026-09-27-181428-boldt-mojiri-radical-embedding-criterion.md)
- [Source and citation manifest](../../results/homological-implications/boldt-mojiri-radical-embedding.md)

Dependencies: none in this catalog; Boldt–Mojiri's sufficiency and
Theorem 3.5 are identified source inputs in the note.

### 61. J-equivalent symmetric algebras can have arbitrarily different Loewy lengths

Status: proved/agent (/root/fresh_candidates); conjecture refuted; not independently audited

Statement: Over every algebraically closed field k and for every n≥3,
there are connected basic symmetric representation-finite k-algebras
L_n and S_n with L_n∼_J S_n, LL(L_n)=3 and LL(S_n)=n+1. Here LL is
Loewy length and A≥_J B means that the regular A-bimodule is a direct
summand of M⊗_B N for finite-dimensional A-B and B-A bimodules M,N;
∼_J means comparison in both directions. Thus Loewy-length differences
among J-equivalent pairs are unbounded. In particular, this refutes
Jonsson Conjecture 43, DOI 10.1007/s13366-024-00757-8, §8, also recorded
in arXiv:2306.07589v2, TeX lines 1802–1805.

Evidence:
- [Explicit algebras, constructing proof and source eligibility](../homological-implications/notes/2026-09-27-183416-jonsson-loewy-length-counterexample.md)
- [Author-run F_3 certificate and reproduction manifest](../../results/homological-implications/jonsson-loewy-length-counterexample.md)

Dependencies: none in this catalog; Rickard's Brauer-tree derived-equivalence
theorem and derived-to-stable-Morita-type theorem are identified in the note.

### 62. A finite heart need not force all bounded hearts to be finite

Status: proved/agent (/root/homological_candidates); conjecture refuted; not independently audited

Statement: Over every finite field k, there is a connected eight-dimensional
k-algebra A of global dimension 2 such that D=Db(mod A), for finite-dimensional
right modules, is discrete with respect to its standard bounded heart H=mod A,
H has exactly ten indecomposable isomorphism classes, and D has another
bounded heart with infinitely many indecomposable isomorphism classes.
Here H-discreteness means that for every function v:Z→K₀(D), only finitely
many objects X up to isomorphism satisfy [Hⁱ(X)]=v(i) for every i. Consequently
Broomhead–Pauksztello–Ploog Conjecture 2.7(iii), arXiv:1512.01482v3,
TeX lines 364–372, is false in its stated arbitrary-field scope.

Evidence:
- [Complete constructing proof and source eligibility](../homological-implications/notes/2026-09-27-191947-bpp-finite-heart-counterexample.md)
- [Author-run F₂ certificate and reproduction manifest](../../results/homological-implications/bpp-finite-heart-counterexample.md)

Dependencies: none in this catalog; Rickard’s tilting-derived-equivalence
theorem is identified in the proof.

### 63. Discreteness can depend on the bounded heart

Status: proved/agent (/root/paper_candidates); conjectures refuted; not independently audited

Statement: Over every finite field k, let H be the category of finite-dimensional
representations of the Kronecker quiver 1⇉2 and D=Db(H). Then D is Hom-finite,
Krull–Schmidt, cone finite and H-discrete, but has a bounded heart B that is not
abelian discrete and for which D is not B-discrete. Here abelian discreteness
means finite fibres of Obj(B)→K₀(B), and H-discreteness means finite fibres
for every prescribed sequence of H-cohomology classes in K₀(D). This refutes
Broomhead–Pauksztello–Ploog Conjecture 2.7(i), (ii), and the cone-finite ⇒
H-discrete direction of (iv), arXiv:1512.01482v3, TeX364–372, in the stated
arbitrary-field scope.

Evidence:
- [Complete constructing proof and exact source eligibility](../homological-implications/notes/2026-09-27-194728-bpp-heart-discreteness-counterexample.md)
- [Source and provenance manifest](../../results/homological-implications/bpp-heart-discreteness.md)

Dependencies: none in this catalog; the HRS bounded-heart construction is
identified in the proof.

### 64. Fixed-presentation minimality does not bound the number of vertices

Status: proved/agent (/root/fresh_candidates); literal preprint conjecture refuted; not independently audited

Statement: Over every algebraically closed field k there is a connected basic
15-dimensional algebra A=kQ/I with three vertices and I≠0, such that every
fixed-dimension-vector representation variety is irreducible and, for every
set of relations generating I, some relation involves every arrow of Q.
Thus this presentation is minimal in the literal sense of Bobiński–Schröer,
arXiv:1709.05841v1, §2.3 (TeX 658–676), and refutes its Conjecture 2.1
(TeX 723–727). The same algebra has a nonminimal gluing presentation.
The 2019 published definition requires every presentation; its conjecture
and the later intrinsic gluing conjecture are not refuted by this example.

Evidence:
- [Complete constructing proof and published-source comparison](../homological-implications/notes/2026-09-27-200548-bs-presentation-minimality.md)
- [Author-run GF(3) certificate and reproduction manifest](../../results/homological-implications/bs-presentation-minimality.md)

Dependencies: none in this catalog; Bobiński–Zwara Theorem 1.1 supplies the
named two-vertex irreducibility input in the proof.

### 65. Non-wildness over the base field does not imply generic tameness

Status: proved/literature

Statement: For finite-dimensional algebras over any field k, generic tameness implies nonwildness with the source field fixed. If the center of A contains a nontrivial finite separable extension L/k, no exact k-linear functor from finite-dimensional two-arrow Kronecker modules to finite-dimensional A-modules preserves all nonzero indecomposables. In particular A is nonwild over k. Both LQ₃ (three parallel arrows) and L[x,y,z]/(x,y,z)², viewed over k, nevertheless have infinitely many generic modules of endolength two.

Evidence: [00517 III–IV, both directions of FDA23-008](../fd-atlas-problem-resolution/notes/2026-12-06-105454-four-hexagon-preprints.md) · [Earlier constructing proof for F₄/F₂](../homological-implications/notes/2026-09-27-225326-non-wild-does-not-imply-generically-tame.md).

Dependencies: none within this catalog.

### 66. A and zero can share a component of a disconnected support tau-tilting graph

Status: proved/agent (/root/fresh_candidates and /root/homological_candidates); conjecture refuted; not independently audited

Statement: There is a connected basic 15-dimensional C-algebra A whose
support τ-tilting graph, for finite-dimensional right modules, is
disconnected although A and 0 are joined by a path of length two. Thus the
folklore endpoint-connectivity conjecture recorded by Fu–Geng–Liu–Zhou,
arXiv:2108.01925v4, Introduction, formal label `c:conj-reach`
(TeX314–318), is false in its algebraically closed field scope.

Evidence:
- [Complete constructing proof, source scope and provenance](../homological-implications/notes/2026-09-28-063827-fglz-endpoint-connectivity-counterexample.md)
- [Frozen complementary proofs and artifact manifest](../../results/homological-implications/fglz-connectivity/README.md)

Dependencies: none in this catalog; the two-complement and presilting-completion
theorems of Adachi–Iyama–Reiten are identified in the authored proof.

### 67. A unique submodule can have a nonvertex dimension vector over a Jacobian algebra

Status: proved/agent (/root/paper_candidates); arXiv v3 variety conjecture refuted; not independently audited

Statement: There is a connected basic 24-dimensional Jacobian C-algebra
and an eight-dimensional projective right module P, a cokernel of a general
projective presentation, whose submodule variety of dimension (1,1,1) is
a point although (1,1,1) is not a vertex of the convex hull of P's submodule
dimension vectors. This refutes Fei, arXiv:1909.10151v3, Conjecture 4.5
(`conj:onept`, TeX790–792), with the source's variety convention. The
potential is degenerate and the natural Grassmannian scheme is nonreduced;
no nondegenerate-potential or scheme-point variant is refuted. The journal
final formulation has not been verified.

Evidence:
- [Construction, exact scope and source comparison](../homological-implications/notes/2026-09-28-065845-fei-one-point-submodule-counterexample.md)
- [Frozen complete author proof and manifest](../../results/homological-implications/fei-one-point/README.md)

Dependencies: none in this catalog; the symbolic construction is self-contained.

### 68. Hom-orthogonality need not give a vertex submodule of a projective-injective

Status: proved/agent (/root/paper_candidates); recorded conjecture refuted; not independently audited

Statement: Over every field k there is a connected basic 15-dimensional
k-algebra A with four simple modules, an indecomposable six-dimensional
projective-injective left module P, and L⊂P such that Hom_A(L,P/L)=0
but dim L is not an extreme point of the convex hull of all submodule
dimension vectors of P. In particular this refutes Fei's E-birigid vertex
Conjecture 4.9, arXiv:1909.10151v3 (`conj:vertex`, TeX825–827), in its
standing general finite-dimensional basic C-algebra scope. The journal
final formulation has not been verified.

Evidence:
- [Construction, source scope and provenance](../homological-implications/notes/2026-09-28-072452-fei-birigid-vertex-counterexample.md)
- [Frozen complete author proof and manifest](../../results/homological-implications/fei-birigid-vertex/README.md)

Dependencies: none in this catalog; the symbolic construction is self-contained.

### 69. Nakayama automorphisms have homological determinant one

Status: proved/agent (/root/fresh_candidates); full recorded conjecture proved; not independently audited or owner-checked

Statement: For every algebraically closed field k, of arbitrary characteristic,
and every noetherian connected locally finite N-graded AS-Gorenstein k-algebra
A, the Nakayama automorphism satisfies hdet(μ_A)=1. This proves
Reyes–Rogalski–Zhang Conjecture 5.5, arXiv:1408.0536v3, at its full stated
scope; no finite-global-dimension or epsilon-condition hypothesis is added.

Evidence:
- [Exact theorem, source scope and provenance](../homological-implications/notes/2026-09-28-094149-nakayama-homological-determinant.md)
- [Complete frozen constructing proof and manifest](../../results/homological-implications/nakayama-hdet/README.md)

Dependencies: none in this catalog; scalar reduction and graded local-duality
ingredients from Reyes–Rogalski–Zhang, Yekutieli and Vyas are located in the
authored proof.

### 70. Almost Koszul complexes are mapping cones without acyclicity

Status: proved/agent (/root/homological_candidates); full recorded conjecture proved; not independently audited or owner-checked

Statement: Let k be a perfect field, d≥1, and Λ a finite-dimensional
d-representation-finite Koszul k-algebra. For its higher preprojective
algebra Π=T_Λ Ext^d_Λ(DΛ,Λ), graded by tensor length, every graded simple
left Π-module has an almost Koszul complex that is the graded cone of a
chain map of tensor degree one between complexes supported in homological
degrees 0 through d. The map induces homology isomorphisms in degrees
1,...,d−1, a monomorphism in degree zero and an epimorphism in degree d.
No acyclicity assumption is required. This proves Söderberg's formal
conjecture, arXiv:2109.15187v3, TeX2269–2271, at its full perfect-field scope.

Evidence:
- [Exact statement, provenance and source coverage](../homological-implications/notes/2026-09-28-100510-soderberg-mapping-cone.md)
- [Complete frozen constructing proof and manifest](../../results/homological-implications/soderberg-mapping-cone/README.md)

Dependencies: none in this catalog; Grant–Iyama Proposition4.18 and
Theorems4.19/4.21, arXiv:1902.07878v3, supply the primary complexes.

### 71. Silting generation lifts across square-zero quotients

Status: proved/agent (/root/fresh_candidates for the lifting theorem, /root/coxeter for the full Conjecture 3). Neither independently audited nor owner-checked.

Statement: Let A be an Artin algebra, I a two-sided ideal with I²=0, and
R a bounded complex of finitely generated projective left A-modules. If
R is presilting, (A/I)⊗_A R is silting, and reduction induces a surjection
of their homotopy-category endomorphism rings, then R is silting. No
splitting A/I→A is required.

For n≥m≥1, a sincere finite left module M, τₙ-rigid in the sense of
Martínez–Mendoza and m-tilting over A/ann_A M, is τₙ-tilting.
This proves their Conjecture 3 (arXiv:2206.11755v2) for every Artin
algebra. Given τₙ-rigidity, it suffices that some quotient by a
nilpotent ideal have an add M coresolution of length ≤n.

Evidence:
- [Conjecture 3 by orthogonal projection](notes/2026-12-31-201951-martinez-mendoza-conjecture-three-over-every-artin-algebra.md)
- [Theorem, exact scope and provenance](../homological-implications/notes/2026-09-28-103814-nonsplit-square-zero-silting-lifting.md)
- [Complete unchanged constructing proof](../../results/homological-implications/mm3-square-zero/README.md)

Dependencies: none in this catalog; the source-specific base-change reduction
and its prior provenance are identified in the authored proof.

### 72. Red punctures need none of Xin–Zhang's three configurations

Status: refuted (symbolic constructing proof by /root); not independently audited or owner-checked

Statement: Over every algebraically closed field, there exists a connected
18-dimensional radical-cube-zero string algebra such that every reduced
saturated geometric model contains a red puncture, but its bound quiver
contains no essential cycle, shuttle cycle or multi-coupled cycle in the
definitions of arXiv:2608.14360v1. Thus Xin–Zhang Question4.17 has a negative
answer as stated. The configurations use literal arrows; the assertion
with subdivisions allowed is not addressed.

Evidence:
- [Exact target, witness, provenance and source coverage](../homological-implications/notes/2026-09-28-105830-xin-zhang-red-puncture-counterexample.md)
- [Complete symbolic proof and manifest](../../results/homological-implications/xin-zhang-red-punctures/README.md)

Dependencies: none in this catalog; the source's saturated-cover and
permitted-cycle geometric correspondences are identified in the proof.

### 73. A Noetherian domain outside the generic tame–wild dichotomy

Status: proved/literature

Statement: Over every field there is a one-dimensional commutative Noetherian domain with infinitely many nonisomorphic generic modules of endolength two. For every generic of endolength d the product of d commutators vanishes in its endomorphism ring.

Evidence: [00517 I, nodes and generic endomorphism rings](../fd-atlas-problem-resolution/notes/2026-12-06-105454-four-hexagon-preprints.md#00517-i-crawleyboeveys-generic-dichotomy).

Dependencies: none within this catalog.

### 74. Arbitrarily large simple socles with only finite-type Prüfer ladders

Status: proved/literature

Statement: For any finite extension K/k of degree d≥7, the hereditary triangular algebra with diagonal K,k and lower-left bimodule K has an indecomposable projective U in every take-off subcategory, with socle Sᵈ for the simple projective S. Every ordered pair of embeddings S→U yields the countable direct sum of copies of U/S with its left shift. Such d are unbounded over ℚ.

Evidence: [00519 I, membership and every ladder](../fd-atlas-problem-resolution/notes/2026-12-06-105454-four-hexagon-preprints.md#00519-i-ringels-prüfer-ladders).

Dependencies: none within this catalog.

### 75. One-sided path-algebra isomorphisms for undeformed preprojective algebras

Status: proved/literature

Statement: For every finite quiver Q over a commutative ring k with identity and every order of the vertex factors, the additive and undeformed multiplicative preprojective algebras are isomorphic as left kQ-modules and as right kQ-modules by maps fixing kQ. For finite acyclic Q over an algebraically closed field each side decomposes into one representative of each indecomposable preprojective on that side.

Evidence: [00521 I, normal forms and inverse maps](../fd-atlas-problem-resolution/notes/2026-12-06-105454-four-hexagon-preprints.md#00521-i-shaws-preprojective-property).

Dependencies: none within this catalog.

### 76. Fahr’s Fibonacci Gabriel–Roiter measure cannot occur

Status: proved/literature

Statement: For the r-arrow Kronecker quiver over any field, r≥3, set α=(r−√(r²−4))/2 and F={1}∪{j+⌈αj⌉ : j≥1}. No chain of finite indecomposable subrepresentations has length set F∩[1,2r²+r−1]. No finite- or infinite-dimensional representation has set-valued measure F, or numerical measure equal to the sum of 2⁻ⁱ over i∈F. For r=3 this refutes both of Fahr’s conjectures.

Evidence: [Finite prefix and extension splitting](../brick-conjectures/notes/2026-12-06-173257-six-negative-results-proof-audit.md#ii-fahrs-two-conjectures).

Dependencies: none within this catalog.

### 77. Three middle summands do not detect Gabriel–Roiter maximality

Status: proved/literature

Statement: Over any algebraically closed field, every n≥6 admits an orientation of Dₙ with a length-three indecomposable projective T whose starting almost split sequence has three pairwise nonisomorphic indecomposable middle summands. T is a Gabriel–Roiter submodule of none of the three and is a Gabriel–Roiter submodule of a length-four indecomposable.

Evidence: [Chen’s Appendix 2, Question 3 and the almost split sequence](../brick-conjectures/notes/2026-12-06-173257-six-negative-results-proof-audit.md#iii-chens-question-on-gr-maximality).

Dependencies: none within this catalog.

### 78. A length-three Gabriel–Roiter factor with two middle summands

Status: proved/literature

Statement: Over every algebraically closed field a 15-dimensional representation-directed incidence algebra with only commutativity relations has a length-four indecomposable with a simple Gabriel–Roiter submodule whose quotient is noninjective of length three. The almost split sequence ending at the quotient has exactly two nonisomorphic indecomposable middle summands.

Evidence: [Chen’s Appendix 2, Questions 4 and 7](../brick-conjectures/notes/2026-12-06-173257-six-negative-results-proof-audit.md#iv-chens-questions-on-gr-factors).

Dependencies: none within this catalog.

### 79. Two integral quartic functors in one genus

Status: proved/literature

Statement: In the category of reduced polynomial functors of degree ≤4 from finite-rank free abelian groups to finitely generated abelian groups, there are two nonisomorphic indecomposable projectives of exact degree four which become naturally isomorphic after localization at every prime. Both take ℤʳ to free abelian groups of rank binom(r+4,4)−1.

Evidence: [Endomorphism order and locally principal module](../brick-conjectures/notes/2026-12-06-173257-six-negative-results-proof-audit.md#v-drozds-quartic-expectation).

Dependencies: none within this catalog.

### 80. A crown-free poset without a meet of quasi-hereditary structures

Status: refuted by a proved/agent counterexample

Statement: For the transitive closure of 0<1<2<5, 2<6, 0<3<5 and
0<4<6, the comparability graph is chordal and the poset has no
induced crown. Over every field two quasi-hereditary structures on
its incidence algebra have no meet. This refutes the sufficiency
direction of Flores–Kimura–Rognerud, arXiv:2004.04726v3, TeX
3157–3159.

Evidence: [Four standard filtrations and the forced weight cycle](notes/2026-12-31-203953-a-crown-free-poset-without-a-meet-of-quasi-hereditary-structures.md) (constructing subagent coxeter, no independent audit or owner check).

Dependencies: none.

### 81. Unbounded discrepancy for TF equivalence and canonical decompositions

Status: refuted in the literature for Asai–Iyama Conjectures 1.2 and 5.5. The extensions below are proved/agent.

Statement: Yan–Zhu refute both conjectures on four simples. For each
t≥2 over every algebraically closed field there are connected algebras
with 2t simples of global dimension two with a TF class equal to a
t-dimensional positive orthant. At each integral weight there, every
positive multiple has a generically indecomposable presentation.
The semistable span has dimension t, versus the predicted 2t−1.
For the three-arrow Kronecker algebra tensored with a basic algebra B
the indicated weights have one canonical summand per component of B.

Evidence: [Literature and the unbounded families](notes/2026-12-31-204917-tf-equivalence-and-indecomposable-presentations-in-arbitrary-rank.md) (constructing subagent coxeter, no independent audit or owner check). Yan–Zhu arXiv:2610.14814v2 Theorem A and arXiv:2612.19547v1 lines 2019–2091.

Dependencies: none in this catalog. The two questions are at arXiv:2112.14908v3 lines 317–322 and 2019–2024.

### 82. Exact Frobenius periods of indecomposable representations

Status: proved/literature

Statement: For a finite acyclic quiver with admissible automorphism σ,
each positive root of σ-period s admits an indecomposable with that
dimension and exact twisted Frobenius period s over the algebraic
closure of every finite field. For imaginary roots every positive
multiple of s occurs. This settles Deng–Du's final conjecture,
published as Conjecture 10.5.

Evidence: [Fei's Theorem E and matching conventions](notes/2026-12-31-205313-deng-du-exact-frobenius-periods.md),
arXiv:2611.07549v2. Source comparison by subagent coxeter.

Dependencies: none.

### 83. Regular sink and source maps in every higher dimension

Status: refuted

Statement: Herschend–Iyama–Oppermann Conjecture 4.29
(arXiv:1205.1272v1) fails for each n≥2 over every characteristic-zero
field. The regular category of an n-representation-infinite algebra
has a direct factor equivalent to finite-dimensional modules over a
radical-square-zero two-cycle in even dimensions or k[t] in odd
dimensions. Its ordinary almost split sequences give sink and source
maps in C⁰. Nine simples suffice at n=2.

Evidence: [Filtered graded algebras and the regular direct factor](notes/2026-12-31-205822-regular-sink-and-source-maps-in-every-higher-dimension.md).
Constructing subagent coxeter, no independent audit or owner check.

Dependencies: HIO Definition 4.13, Observation 4.14 and Theorem 4.17.

### 84. A rigid brick outside both real Schur constructions

Status: refuted

Statement: Fei Conjecture 7.10 (arXiv:1911.10513v6) fails over every
algebraically closed field of characteristic zero. A five-vertex
finite-dimensional Jacobian algebra with rigid nondegenerate potential
has a real Schur representation of primitive dimension (1,2,2,1,1)
outside the constructions of both Lemma 7.2 and Lemma 7.4. A proper
submodule and a nonzero quotient have the same dimension vector.

Evidence: [Explicit potential, rigidity and obstruction](notes/2026-12-31-210552-a-rigid-brick-outside-both-real-schur-constructions.md).
Constructing subagent coxeter, without independent audit or owner check.

Dependencies: none for the refutation. Nondegeneracy also uses
Derksen–Weyman–Zelevinsky arXiv:0704.0649v4.

### 85. Mixed weakly simple-minded systems generate by extensions

Status: proved/agent

Statement: Over every finite-dimensional selfinjective algebra and
every field, a finite weakly simple-minded system of the form
D ∪ Ω⁻¹U generates and has the nonprojective simple count if D and U
are ordinary semibricks and Hom(D,U)=0. In particular this holds in
T(B) for every finite-dimensional B when each member is inflated or
the first cosyzygy of an inflated module. Stable division endomorphism
algebras are allowed.

Evidence: [Bicompactness and the tilted heart](notes/2026-12-31-211541-mixed-weakly-simple-minded-systems-and-bicompactness.md).
Constructing subagent coxeter, no independent audit or owner check.

Dependencies: asai-bicompact:1, Chen–Xing–Zhang arXiv:2612.34085v1
lines 345–385, Koenig–Yang arXiv:1203.5657v4 lines 1076–1126 and
1368–1392, Buchweitz equivalence for selfinjectives.
