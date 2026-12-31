# Claims: pure injective lattice distributivity

### 1. Purity fixes the simple and injective-envelope grades

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra of finite global dimension
whose minimal injective coresolution of the regular right module is pure in
the sense of Gottesman--Klász--Kleinau--Marczinzik. For every simple right
`A`-module `S`, put `p = pd S`. Then `S` is perfect,
`grade S = p`; the indecomposable injective envelope `I(S)` occurs as a direct
summand of the regular coresolution term `I^p` and of no other term; and
`grade I(S) = p`.

Evidence:

- [Purity reduction and boundary audit](notes/2026-08-05-152709-purity-reduction-and-boundary-audit.md)
- Gottesman--Klász--Kleinau--Marczinzik, arXiv:2511.03385v2, TeX lines
  328--346 (minimal-resolution Ext detection and the purity definition)

Dependencies: the standard nonvanishing `Ext_A^p(S,A) != 0` for a nonzero
finite-dimensional module of finite projective dimension `p`

### 2. Pure regular injective coresolution forces lattice distributivity

Status: proved/agent

Statement: Let `L` be a finite lattice, let `K` be any field, and let `A=KL`
be its incidence algebra, with right-module conventions. If the minimal
injective coresolution of `A_A` is pure in the sense that every nonzero
submodule of its term `I^i` has grade `i`, then `L` is distributive.

Evidence:

- [Maximal outside filters force a wrong-grade interval submodule](notes/2026-08-05-161327-maximal-outside-filter-proof.md)
- [Audit of the maximal-outside-filter proof](notes/2026-08-05-200409-claim2-audit.md)
  (independent second-agent audit: citations, full argument, and a
  10-case QPA spot-check; no gap found)
- Gottesman--Klász--Kleinau--Marczinzik, arXiv:2511.03385v2, TeX lines
  338--346 and 473--477 (definition and exact conjecture)
- Iyama--Marczinzik, arXiv:2009.07170v2, TeX lines 411--415
  (diamond/pentagon criterion)

Dependencies: the canonical antichain resolution for lattice incidence
algebras, recalled in arXiv:2511.03385v2, TeX lines 300--311

### 3. Purity filtration and depth trichotomy for lattices

Status: proved/agent

Statement: Let `L` be a finite lattice, `K` any field, `A = KL` with right
modules, and `I^i` the terms of the minimal injective coresolution of
`A_A`. Then (a) `I^0` is always pure of grade `0`; (b) `I^1` is pure of
grade `1` iff `L` is distributive; (c) for distributive `L`, `I^i` is pure
of grade `i` iff every `x` with `|cov(x)| = i` satisfies
`min{|cov(c)| : c <= x} = i`; (d) the purity depth
`sup{k : I^i pure for all i <= k}` is `0`, `1`, or `infinity`, being `0`
iff `L` is nondistributive and `infinity` iff `L` is the ideal lattice of
an upward-linear poset (equivalently `KL` has a pure minimal injective
coresolution, with no Auslander-regularity hypothesis); the two-sided
pure lattices are exactly the divisor lattices.

Evidence:

- [The purity filtration of a finite lattice](notes/2026-08-05-202156-purity-filtration-of-lattices.md)
- Iyama--Marczinzik, arXiv:2009.07170v2, TeX lines 606--618 (diagonal
  structure of the coresolution, distributive case)
- Gottesman--Klász--Kleinau--Marczinzik, arXiv:2511.03385v2, TeX lines
  391--396 (Björk criterion), 599--608 (grade formula), 720--754
  (upward-linear classification and divisor lattices)

Dependencies: claim 2 for (b)'s forward direction

### 4. Degree-zero purity and reduction to bounded posets

Status: proved/agent

Statement: For a finite poset `P` and any field, `I^0` of the minimal
injective coresolution of `KP` (right modules) is pure of grade `0` iff
every connected component of `P` has a unique minimal and a unique
maximal element, in which case `I^0` is projective. Purity of the full
coresolution is decided componentwise, so the classification of pure
poset incidence algebras reduces to bounded posets. Moreover
`Hom(I(y), P(b)) != 0` iff the component of `y` is bounded with maximum
`y` and minimum `b`.

Evidence:

- [Poset purity machinery](notes/2026-08-05-202356-poset-purity-machinery.md),
  Lemma 1 and Theorem 2

Dependencies: none

### 5. Grade machinery for relative antichain modules

Status: proved/agent

Statement: Let `P` be a finite poset, `a in P`, `C` an antichain in
`U(a) \ {a}`, and `Q = P(a)/N_C` (for `C = C(a,x)` this is the interval
module `J[a,x]`). Then `Hom(Q, A) = 0` iff `C` is nonempty, and
`Ext^1(Q, A) = 0` iff the common-upper-bound graph conditions of Lemma 3
hold; for bounded `P` these collapse to: every common lower bound of `C`
lies below `a`. For bounded `P` and `z <= a`, `Ext^i(Q, P(z)) = 0` for
all `i >= 1`. For bounded `P`, `I^1 = ⊕_b ⊕_{x in Max D_b} I(x)`, and
any triple `(b, x maximal in D_b, a <= x)` whose exit set satisfies the
criterion certifies that the coresolution is impure at `I^1`. For any
`N` with `N e_M = 0`, `Hom(N, P(b)) = 0` and
`Ext^1(N, P(b)) = Hom(N, P(m)/P(b))`.

Evidence:

- [Poset purity machinery](notes/2026-08-05-202356-poset-purity-machinery.md),
  Lemmas 3, 3', 6 and Theorems 3'', 4; Lemma 3 was verified against QPA
  on all 1867 intervals of all 89 bounded posets with at most 7 elements
  over GF(2), and Theorem 3'' on 571 triples with at most 6 elements

Dependencies: none

### 6. Auslander regularity forces first-term purity (bounded posets)

Status: proved/agent

Statement: If `P` is a bounded finite poset and `KP` is Auslander
regular, then `I^1` is pure of grade `1`. Hence an Auslander regular
bounded poset algebra can first fail purity only at `I^2`.

Evidence:

- [Poset purity machinery](notes/2026-08-05-202356-poset-purity-machinery.md),
  Theorem 5

Dependencies: claims 4, 5; Björk criterion as in claim 3 evidence

### 7. First-term purity does not detect Auslander regularity

Status: proved/agent

Statement: The bounded complete bipartite poset `K(2,3)` (seven
elements) and the seven-element bounded poset `m < u_1,u_2`;
`u_1,u_2 < s,c_1`; `s < c_2`; `c_1,c_2 < M` have incidence algebras that
are not Auslander regular but whose coresolution terms `I^0` and `I^1`
are pure, over every field. Their purity depth is exactly `1`. So the
lattice equivalence `I^1 pure iff Auslander regular` fails for bounded
posets, while the implication from Auslander regularity (claim 6) is
strict.

Evidence:

- [First-term purity separation](notes/2026-08-05-210146-first-term-purity-separation.md)
- consistency: QPA found no wrong-grade submodule among 95,259
  submodules of all sums of at most three indecomposable summands of
  `I^1`, over GF(2)

Dependencies: claims 4, 5

### 8. Terminal-grade interval witnesses through eight vertices

Status: verified-computationally

Statement: Over `GF(2)`, let `P` be a bounded poset with at most eight
elements whose incidence algebra `A=KP` has all simple right modules perfect.
For every `x in P`, the indecomposable injective `I(x)` contains a principal
interval submodule `J[a,x]` satisfying
`grade J[a,x] = pd I(x)`. The exact scope contains 407 bounded posets, of
which 304 are simple-perfect; all 2,308 indecomposable injectives and 8,120
principal interval submodules over those 304 algebras were checked. There
were no failures. Consequently, over `GF(2)`, a poset with at most eight
elements whose incidence algebra has a pure minimal injective coresolution
has an Auslander regular incidence algebra.

Evidence:

- [Terminal-grade intervals reduce the poset purity conjecture](notes/2026-08-06-103019-terminal-grade-interval-bridge.md)
- [Terminal-grade interval computation](../../results/pure-injective-lattice-distributivity/terminal-grade-intervals-n8.md)
- machine-readable record
  `data/pure-injective-lattice-distributivity/terminal-grade-intervals-n8.json`

Dependencies: claims 1 and 4; Klász--Marczinzik--Thomas,
arXiv:2501.09447v1, TeX lines 398--416

### 9. Global higher-grade interval obstruction through nine vertices

Status: verified-computationally

Statement: Over `GF(2)`, let `P` be a bounded poset with at most nine
elements, `A=KP`, and assume every simple right `A`-module is perfect. If `A`
is not Auslander regular, then there exist `a <= x` such that the principal
interval submodule `J[a,x]` of `I(x)` satisfies
`grade J[a,x] > pd S(x)`. The exact scope contains 2,452 bounded posets, of
which 1,426 are simple-perfect and 1,361 are both simple-perfect and
non-Auslander-regular. All 12,406 indecomposable injectives and 47,098
principal intervals over the simple-perfect algebras were checked, and every
one of the 1,361 non-Auslander-regular algebras has such an obstruction.
Consequently, over `GF(2)`, a poset with at most nine elements whose incidence
algebra has a pure minimal injective coresolution has an Auslander regular
incidence algebra.

The stronger injective-by-injective assertion of claim 8 first fails for two
injectives over two nine-element posets. Both algebras still have higher-grade
interval witnesses in other indecomposable injectives.

Evidence:

- [The interval obstruction is global, not injective-by-injective](notes/2026-08-06-104023-global-interval-relay-n9.md)
- [Higher-grade interval computation](../../results/pure-injective-lattice-distributivity/higher-grade-interval-obstructions-n9.md)
- machine-readable record
  `data/pure-injective-lattice-distributivity/terminal-grade-intervals-n9.json`

Dependencies: claims 1 and 4; Klász--Marczinzik--Thomas,
arXiv:2501.09447v1, TeX lines 398--416

### 10. Perfect antichain modules via non-dominating complexes

Status: proved/agent

Statement: Let `L` be a finite lattice with minimum `m`, let `A=KL`, and let
`M_C=P(m)/N_C` be the nonzero right antichain module of a nonempty antichain
`C`. For `y>m`, set
`K_y(C)={S subseteq C : y is not <= join S}`. Then, for every `i>=1`,

```text
Ext_A^i(M_C,P(y)) = reduced-H^{i-2}(K_y(C);K),
```

while all Ext groups into `P(m)` and `Hom_A(M_C,A)` vanish. Consequently, if
`D_C(K)` is the set of `i>=1` for which the displayed reduced cohomology is
nonzero for some `y>m`, then
`grade M_C=min D_C(K)` and `pd M_C=max D_C(K)`. In particular, `M_C` is
perfect if and only if `D_C(K)` is a singleton. This criterion applies without
minimality of the canonical antichain resolution and over every field.

Evidence:

- [Perfect antichain modules via relative simplex cohomology](notes/2026-08-06-110234-antichain-relative-cohomology-criterion.md)
- [QPA/relative-complex checker](../../experiments/pure-injective-lattice-distributivity/verify-antichain-cohomology.py)
- Iyama--Marczinzik, arXiv:2009.07170v2, TeX lines 439--490 (canonical
  antichain resolution)
- Gottesman--Klász--Kleinau--Marczinzik, arXiv:2511.03385v2, TeX lines
  253--263 (the exact question and the previous minimal-resolution result)

Dependencies: standard top-Ext nonvanishing for finite projective dimension

### 11. Internal principal-interval certificate completeness fails

Status: refuted

Statement: There is a bounded nine-element poset whose first regular
injective-coresolution term `I^1` is impure although none of the principal
interval submodules `J[a,x]` supplied by the exit-set construction has grade
at least two. Explicitly, take the poset with covers

```text
0<1, 0<2; 1<3,4; 2<3,4; 3<5,7; 4<6,7; 5,6,7<8.
```

Then `I(7)^3` is a summand of `I^1`, and the thin submodule of `I(7)`
supported on the fork `3 -> 7 <- 4` has `grade = pd = 2` over every field,
while all 62 eligible principal interval triples fail the exit criterion.
Thus the thread's internal Conjecture C is false over every field. This was
not a conjecture stated in the source paper. In the exact `GF(2)` fixed-size
census, this is the first failure: none occurs among the 318 eight-element
bounded posets, and it is the unique failure among the 2,045 nine-element
bounded posets.

Evidence:

- [Principal-certificate counterexample](notes/2026-08-06-210201-principal-certificate-counterexample.md)
- [Computation record](../../results/pure-injective-lattice-distributivity/i1-principal-certificate-counterexample.md)
- [Compact QPA verifier](../../experiments/pure-injective-lattice-distributivity/verify-i1-principal-certificate-counterexample.py)
- machine-readable certificate
  `data/pure-injective-lattice-distributivity/i1-principal-certificate-counterexample.json`

Dependencies: claims 4 and 5

### 12. Complete component-exit characterization of `I^1` purity

Status: proved/agent

Statement: Let `P` be bounded with minimum `m`, put
`D_b=P\U(b)`, and let `T=union_b Max D_b`, so the distinct indecomposable
types in `I^1` are the `I(x)` with `x in T`. Every nonzero submodule of
`I(x)` is the thin module `K[W]` on a nonempty up-set `W` of the principal
ideal `D(x)`. For each `b`, form the undirected Hasse graph on `W intersect
D_b`; call a component closed when no cover exits upward from it to
`D_b\W`. Then, over every field,

```text
dim Hom_A(K[W],P(m)/P(b)) = number of closed components.
```

Consequently, `I^1` is impure if and only if some pair `(x,W)`, with `x in T`,
has no closed component for any `b`. Equivalently, `I^1` is pure if and only
if every such `(x,W)` has a closed component for at least one `b`. This is a
complete field-independent combinatorial characterization; multiplicities of
the injective summands do not matter. Principal intervals are exactly the
special cases with `W=U(a) intersect D(x)`.

Evidence:

- [Complete component-exit criterion](notes/2026-08-06-212353-i1-component-exit-characterization.md)
- [QPA consistency verifier](../../experiments/pure-injective-lattice-distributivity/verify-i1-component-exit-hom.py),
  with zero mismatches on 42,931 module--cosyzygy pairs over all
  certificate-free eight- and nine-element bounded posets over `GF(2)`

Dependencies: claims 4 and 5

### 13. Every finite purity depth occurs

Status: proved/agent (Conjecture B refuted, no independent audit or owner check)

Statement: Over every field, deleting one r-set from the Boolean lattice on n elements, n≥2r and r≥2, gives a bounded poset with pure terms through degree r−1 and an impure term in degree r. The possible depths for bounded posets are all nonnegative integers and infinity.

Evidence: [Punctured Boolean lattices](notes/2026-12-31-185343-punctured-boolean-lattices-realize-every-finite-purity-depth.md)

Dependencies: 3 for depth zero and infinity.

### 14. A pure incidence algebra failing Auslander regularity

Status: refuted (Conjecture A and the general implication, no independent audit or owner check)

Statement: Purity of the minimal injective coresolution of the regular right module does not imply Auslander regularity even for incidence algebras of bounded posets. A single sixteen-element poset works over every field, with global dimension four and a summand of projective dimension two in degree one. This also refutes the unrestricted global higher-grade interval assertion proposed after Claim 9.

Evidence: [The order, minimal coresolutions, purity for mixed submodules and projective dimension](notes/2026-12-31-190011-a-pure-incidence-algebra-which-is-not-auslander-regular.md)

Dependencies: none.

### 15. A relative order-complex classification of pure finite posets

Status: proved/agent (no independent audit or owner check)

Statement: Over a given field let B(W) be the degrees of nonzero Ext from the thin module of a convex set W to the incidence algebra, given by the relative order complexes in (1) of the proof. Purity holds exactly when the B({z}) are singletons {p_z}, p is order reversing, and p_z belongs to B(W_z) for each z, where W_z is ↓z with ↓r removed for all r<z of the same p-value. At most 2|P|² relative complexes suffice. The individual-term test (2) in the proof reduces in degree one on bounded posets to a common-lower-bound test for each occurring label. Under purity the grade of a nonzero module is the minimum p-value on its support.

Evidence: [Classification and termwise test](notes/2026-12-31-190148-a-classification-of-pure-finite-posets-by-order-complexes.md)

Dependencies: none.
