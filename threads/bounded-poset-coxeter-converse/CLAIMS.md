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
