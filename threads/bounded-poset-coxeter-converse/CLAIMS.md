# Claims: bounded-poset Coxeter converse

### 1. Terminal coverage characterizes Auslander--Gorenstein algebras

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over an arbitrary field,
using finitely generated right modules. Then `A` is Auslander--Gorenstein if
and only if both of the following hold:

1. every indecomposable injective right `A`-module has finite projective
   dimension;
2. every indecomposable projective right `A`-module occurs as a direct summand
   of the terminal nonzero term in the minimal projective resolution of at
   least one indecomposable injective right `A`-module.

Equivalently, after reversing sides, every indecomposable projective has finite
injective dimension and every indecomposable injective occurs as a direct
summand of the terminal nonzero term in the minimal injective coresolution of
at least one indecomposable projective. In particular, for a finite-dimensional
algebra of finite global dimension, either terminal-coverage condition alone
is equivalent to Auslander regularity.

Evidence:

- [Terminal-coverage proof](notes/2026-08-05-133830-terminal-coverage-criterion.md)
- Klász--Kleinau--Marczinzik--Marquardt, arXiv:2608.03856v1, TeX lines
  451--520 (the radical-image lemma and simultaneous induction being
  weakened)
- [Independent audit of the paper's two classical final inputs](../ar-map-characterization-paper-review/notes/2026-08-05-121233-v1-proof-audit.md)

Dependencies: the left-right symmetry of the Auslander condition and the
finite-self-injective-dimension criterion audited in the linked paper-review
note

### 2. Upper-link formula for incidence-projective Bass multiplicities

Status: proved/agent

Statement: Let `P` be a finite bounded poset over an arbitrary field `K`, let
`A=KP`, and use right modules. For `x in P` put
`D_x=P minus {z:x<=z}`. In positive coresolution degree `i`, the multiplicity
of `I(y)` in the minimal injective coresolution of `P(x)` is zero unless
`y in D_x`, and for `y in D_x` it equals
`dim_K H_tilde^(i-2)(Delta((D_x)_(>y));K)`. The degree-zero term is `I(1)`,
where `1` is the maximum of `P`. Consequently, for `y in D_x`, the Coxeter
entry is `C_(x,y)=-chi_tilde(Delta((D_x)_(>y)))`; also `C_(x,1)=-1` and
`C_(x,y)=0` when `x<=y<1`. The injective dimension and terminal injective
support of every `P(x)` are therefore the maximum cohomological degree and
the maximizing labels in these upper links, with the degree shift stated
above.

Evidence:

- [Upper-link Bass formula](notes/2026-08-06-002037-upper-link-bass-formula.md)
- Klász--Kleinau--Marczinzik, arXiv:2604.02146v1, TeX lines
  1215--1221 and 1285--1295 (Euler and Coxeter-entry formulas)

Dependencies: none

### 3. Intrinsic Coxeter support and prime cuts

Status: proved/agent

Statement: For any finite bounded poset, suppose the Coxeter row pivots
form a permutation `p` in one linear extension. Then
`C[x,t]≠0 ⇒ p(x)≤t and p^{-1}(t)≤x`, with dual support for the inverse
matrix. All linear extensions give the same pivots and the opposite poset
gives inverse pivots. Every maximal element `m` outside a principal
up-set satisfies `P ∖ ↓m = ↑p^{-1}(m)`. The MacNeille completion is
distributive and the incidence algebra is 2-Gorenstein over any field.

Evidence: [Projection and prime cuts](notes/2026-12-31-181114-coxeter-support-and-the-converse-in-order-dimension-two.md)

Dependencies: none

### 4. The bounded-poset converse in order dimension at most two

Status: proved/agent

Statement: Over any field, for a finite bounded poset admitting an order
embedding in a product of two chains, the incidence algebra is Auslander
regular if and only if the Coxeter row pivots are a permutation in a
linear extension. In that case the terminal label in each row is unique
and equals the row pivot.

Evidence: [Two-chain coordinates and the coresolution](notes/2026-12-31-181114-coxeter-support-and-the-converse-in-order-dimension-two.md)

Dependencies: Claims 1 and 3, forward direction arXiv:2604.02146v1,
TeX lines 1319–1369

### 5. The converse for Boolean completions through rank six

Status: proved/agent (no independent audit or owner check)

Statement: Over any field the Coxeter pivot condition implies Auslander regularity for bounded posets with Boolean MacNeille completion of rank at most six. In any Boolean rank, under the pivot condition, Auslander regularity is equivalent to perfection of every simple right module. Monotone self-dual Boolean functions on disjoint blocks give examples in unbounded order dimension.

Evidence: [Boolean completions, perfection and the small ranks](notes/2026-12-31-191828-boolean-completions-and-the-coxeter-converse.md)

Dependencies: Claims 1–3.

### 6. Actual triangular support and the filter criterion

Status: proved/agent

Statement: For a split basic acyclic algebra, actual occurrence of I_t
in the coresolution of P_x only when p⁻¹(t)≤x, for a permutation p
and reachability order, is equivalent to the reverse actual support
on projective resolutions of injectives and to Auslander regularity
with these pivots. For bounded posets with p(0)=1 and x≰p(x) for x≠0 put F_x={p(a):0<a≤x}. On
the filters F_x∩↑z with z outside ↑x and F_x, Euler characteristic
one is exactly the Coxeter condition with pivots p, while acyclicity
over the field is exactly Auslander regularity with those pivots.

Evidence: [Matched filters and triangular support](notes/2026-12-31-214643-testing-coxeter-pivots-on-filters-of-matched-labels.md)

Dependencies: Claims 1–3 and arXiv:2604.02146v1 lines 1321–1352.

### 7. Gluing along a binary chain

Status: proved/agent

Statement: On bounded posets with specified permutations p_i and
monotone binary maps f_i such that f_i(p_i(x))=1−f_i(x), the
induced subposet where both colors agree, with the componentwise
permutation, preserves and reflects both the Coxeter pivot test and
Auslander regularity with those pivots. For Boolean completions the
two tests reduce respectively to Euler characteristic one and
acyclicity on the same nonempty intersections of two label sets,
restricted to nonempty members of the poset.

Evidence: [Gluing and reflection](notes/2026-12-31-214832-gluing-along-two-monotone-maps.md)

Dependencies: Claims 5 and 6.

### 8. Disjoint minimal missing subsets and rank seven

Status: proved/agent

Statement: For a finite bounded poset with Boolean MacNeille completion
in any rank, if no three inclusion-minimal missing subsets are pairwise
disjoint, the Coxeter condition forces the whole Boolean lattice or
exactly the two-block construction of Claim 5. Hence the converse
holds in this class over every field. In rank seven the disjointness
hypothesis is automatic under the Coxeter condition.

Evidence: [Boolean polynomial and pair counts](notes/2026-12-31-215642-minimal-missing-subsets-and-the-boolean-converse-through-rank-seven.md)

Dependencies: Claim 5.

### 9. Deleted joins and the Boolean converse through eight atoms

Status: proved/agent

Statement: For a simplicial complex K with all singletons and no
two faces covering the ground set, let P be the inclusion poset
consisting of the faces and their complements. Its Coxeter condition
is equivalent to a constant signed coface sum on every face of the
deleted join of K with itself. It is also equivalent to the signed
disjointness matrix of K cubing to a signed identity. Auslander
regularity over a field is equivalent to that deleted join and
every face link having the homology of spheres in their respective
dimensions. With no restriction on the type of P, the bounded-poset
Coxeter converse holds for Boolean MacNeille completions through
eight atoms over every field.

Evidence: [Deleted joins](notes/2026-12-31-220617-deleted-joins-in-the-boolean-coxeter-converse.md)
and [eight atoms](notes/2026-12-31-220801-the-boolean-coxeter-converse-on-eight-atoms.md).

Dependencies: Claims 5, 7 and 8.

### 10. The bounded-poset Coxeter converse through height four

Status: proved/agent

Statement: Over every field the Coxeter condition implies Auslander
regularity for the incidence algebra of any finite bounded poset of
height at most four, counting strict steps. There is no restriction on
order dimension or the MacNeille completion.

Evidence: [Resolutions and connectedness of the graphs at height three](notes/2026-12-31-221659-the-bounded-poset-coxeter-converse-through-height-four.md)

Dependencies: Claims 3 and 6.
