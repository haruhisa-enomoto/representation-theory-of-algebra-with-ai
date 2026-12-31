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
