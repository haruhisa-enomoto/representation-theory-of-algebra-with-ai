# Claim catalog curation: legacy metadata and compacted entries

Date: 2026-10-07T07:54:25+09:00
Agent: claude (refactor helper)

This note preserves text removed from `threads/cartan-determinant-proof/CLAIMS.md`
during a mechanical audit fix on 2026-10-07. No claim was renumbered,
deleted, or changed in status or meaning.

Two kinds of text were removed from the catalog:

1. Legacy `Date:`, `Last corrected:`, `Last extended:`, `Agent:` and `Type:`
   metadata lines at the end of 40 entries. They are copied verbatim below.
2. Statement detail in 15 entries that exceeded the 60-line review guard.
   Most edits only turned short displayed formulas into inline formulas or
   merged paragraphs. Three entries also lost text from the catalog:
   claim 21 (proof of the finite-projective-dimension subclass), claim 40
   (numerical Claim 12 defect witnesses and the full survivor rank tables
   with their verification list), and claim 42 (proof of the cell-flow
   matching theorem). The full original wording of every compacted entry is
   copied verbatim below, so the catalog can always be compared with it.

## Removed metadata lines

### Claim 1

```text
Date: 2026-07-23T22:35:46+09:00
Agent: codex; converse found by internal agent `counterexample_mining` and
audited by lead codex
Type: theory
```

### Claim 2

```text
Date: 2026-07-23T22:40:58+09:00
Agent: codex; source boundary found by internal agent `literature_audit` and
audited by lead codex
Type: literature
```

### Claim 3

```text
Date: 2026-07-23T22:40:58+09:00
Agent: codex; cyclic route found by internal agent `literature_audit` and
audited and sharpened by lead codex
Type: theory
```

### Claim 4

```text
Date: 2026-07-23T22:40:58+09:00
Agent: codex; example found by internal agent `sign_attack` and audited by
lead codex
Type: theory
```

### Claim 5

```text
Date: 2026-07-23T23:44:36+09:00
Agent: codex; family found by internal agent `radical_root_search`,
independently audited by `fiber_adr_audit`, and verified by lead codex
Type: computation/theory
```

### Claim 6

```text
Date: 2026-07-23T23:44:36+09:00
Agent: codex; spectral-sequence analysis supplied by internal agent
`cyclic_cancellation` and audited by lead codex
Type: theory
```

### Claim 7

```text
Date: 2026-07-23T23:44:36+09:00
Agent: codex; audited by internal agent `ainfinity_orientation` and lead
codex
Type: theory
```

### Claim 8

```text
Date: 2026-07-24T02:34:52+09:00
Agent: codex; initial construction found by internal agent
`ainfinity_orientation`, strengthened by `connective_dg_orientation` and
audited by lead codex
Type: theory
```

### Claim 9

```text
Date: 2026-07-24T02:34:52+09:00
Agent: codex; quadratic argument and rank-two sharpening supplied by
internal agent `ext_nonvanishing_attack` and audited by lead codex
Type: theory
```

### Claim 11

```text
Date: 2026-07-24T02:34:52+09:00
Agent: codex; example and calculations supplied by internal agent
`anick_overlap_orientation` and audited by lead codex
Type: theory
```

### Claim 12

```text
Date: 2026-07-24T02:34:52+09:00
Last corrected: 2026-07-24T09:34:04+09:00 by codex
Agent: codex; table found by lead codex, independently stress-tested by
internal agents `mod4_orientation` and `tau_hochschild_orientation`, and
audited by lead codex
Type: theory
```

### Claim 13

```text
Date: 2026-07-24T02:34:52+09:00
Agent: codex; exterior construction audited by internal agent
`categorical_exterior_orientation`, cyclic construction by
`ainfinity_cyclic_orientation`, and both checked by lead codex
Type: theory
```

### Claim 14

```text
Date: 2026-07-24T03:10:18+09:00
Agent: codex; route and exact verifier supplied by internal agent
`two_matrix_centralizer_route` and audited by lead codex
Type: theory
```

### Claim 15

```text
Date: 2026-07-24T03:10:18+09:00
Agent: codex; finite-model attack supplied by internal agent
`elliptic_minimal_dga_orientation` and audited by lead codex
Type: theory
```

### Claim 16

```text
Date: 2026-07-24T03:23:48+09:00
Agent: codex; theorem and factorization supplied by internal agent
`ext_interval_matrix_stability` and independently audited by lead codex
Type: theory
```

### Claim 17

```text
Date: 2026-07-24T03:23:48+09:00
Agent: codex; construction supplied by internal agent
`two_sided_determinant_complex`, independently audited by
`determinant_complex_torsion_audit` and lead codex
Type: theory
```

### Claim 18

```text
Date: 2026-07-24T03:23:48+09:00
Last extended: 2026-07-24T04:14:58+09:00 by codex; normalized determinant
line supplied by internal agent `cobar_determinant_invertibility` and audited
by lead codex
Agent: codex; torsion attack supplied by internal agent
`whitehead_torsion_orientation`, independently audited by
`determinant_complex_torsion_audit` and lead codex
Type: theory
```

### Claim 19

```text
Date: 2026-07-24T04:14:58+09:00
Agent: codex; theorem supplied by internal agent
`multigraded_hilbert_orientation`, independently audited by
`graded_cobar_audit` and lead codex
Type: theory
```

### Claim 20

```text
Date: 2026-07-24T04:14:58+09:00
Agent: codex; theorem and factorization supplied by internal agent
`paired_walk_branching`, independently audited by `graded_cobar_audit` and
lead codex
Type: theory
```

### Claim 21

```text
Date: 2026-07-24T05:04:30+09:00
Agent: codex; sandwich theorem supplied by internal agent
`rank_two_sign_theorem`, independently audited by `rank_two_morita_audit`
and lead codex; singular-transfer boundary supplied by
`rank_two_singularity_transfer` and audited by lead codex
Type: theory
```

### Claim 22

```text
Date: 2026-07-24T05:09:50+09:00
Agent: codex; odd-primary audit supplied by internal agent
`positive_characteristic_orientation`; characteristic-two audit supplied by
`characteristic_two_orientation`; both audited by lead codex
Type: theory
```

### Claim 23

```text
Date: 2026-07-24T05:23:07+09:00
Agent: codex; component audits supplied by internal agents
`nilpotent_k_tc_orientation`, `theorem_of_heart_orientation`,
`motive_duality_orientation`, `rees_torsion_orientation`, and
`minimal_cobar_fredholm_orientation`, independently audited and synthesized
by lead codex
Type: theory
```

### Claim 24

```text
Date: 2026-07-24T05:25:25+09:00
Agent: codex; algebraic obstruction and certificates supplied by internal
agent `noncommutative_monoid_k1`, independently source-checked and
computationally rerun by lead codex
Type: theory
```

### Claim 25

```text
Date: 2026-07-24T05:28:34+09:00
Agent: codex; mutation audit supplied by internal agent
`simple_minded_silting_orientation`, independently checked and synthesized
by lead codex
Type: theory
```

### Claim 26

```text
Date: 2026-07-24T05:41:21+09:00
Agent: codex; resolution-specific audit supplied by internal agent
`resolution_specific_k1_orientation`, independently checked and
computationally rerun by lead codex
Type: theory
```

### Claim 27

```text
Date: 2026-07-24T05:55:25+09:00
Agent: codex; cobar/Morse audit supplied by internal agent
`multiplicative_cobar_cancellation`, independently checked and synthesized
by lead codex
Type: theory
```

### Claim 28

```text
Date: 2026-07-24T06:02:47+09:00
Agent: codex; first-return audit supplied by internal agent
`matrix_elliptic_orientation`, independently checked and computationally
rerun by lead codex
Type: theory
```

### Claim 29

```text
Date: 2026-07-24T06:12:13+09:00
Agent: codex; finite-field audit supplied by internal agent
`finite_field_hall_orientation`, independently checked and computationally
rerun by lead codex
Type: theory
```

### Claim 30

```text
Date: 2026-07-24T06:23:57+09:00
Agent: codex; simultaneous matrix audit supplied by internal agent
`matrix_elliptic_orientation`, independently checked and computationally
rerun by lead codex
Type: theory
```

### Claim 31

```text
Date: 2026-07-24T06:35:22+09:00
Agent: codex; characteristic-two audit supplied by internal agent
`noncommutative_monoid_k1`, independently checked by internal agent
`audit_char2_report` and computationally rerun by lead codex
Type: theory
```

### Claim 32

```text
Date: 2026-07-24T06:47:14+09:00
Agent: codex; paired finite-field attack supplied by internal agent
`finite_field_hall_orientation`, independently audited by internal agent
`audit_f4_paired` and computationally rerun by lead codex
Type: theory
```

### Claim 33

```text
Date: 2026-07-24T07:18:23+09:00
Agent: codex; proof attack supplied by internal agent
`one_sided_cyclic_fock`, independently audited by internal agent
`audit_fock_relative` and computationally rerun by lead codex
Type: theory
```

### Claim 34

```text
Date: 2026-07-24T07:20:32+09:00
Agent: codex; proof attack supplied by internal agent
`smooth_connective_ainfinity`, independently audited by internal agent
`audit_smooth_ainfinity` and computationally rerun by lead codex
Type: theory
```

### Claim 35

```text
Date: 2026-07-24T07:23:06+09:00
Agent: codex; proof attack supplied by internal agent
`resolution_torsion_orientation`, independently audited by internal agent
`audit_resolution_torsion` and computationally rerun by lead codex
Type: theory
```

### Claim 36

```text
Date: 2026-07-24T07:57:26+09:00
Agent: codex; proof attack supplied by internal agent
`char2_brace_polarization`, independently audited by internal agent
`audit_char2_report` and computationally rerun by lead codex
Type: theory
```

### Claim 37

```text
Date: 2026-07-24T08:23:22+09:00
Last corrected: 2026-07-24T09:22:41+09:00 by codex
Agent: codex; proof attack supplied by internal agent
`rank_two_full_theorem`, with τ-Hochschild input supplied by
`tau_hochschild_orientation`; independently audited by internal agent
`audit_rank_tau` and computationally rerun by lead codex
Type: theory
```

### Claim 39

```text
Date: 2026-07-24T08:40:54+09:00
Agent: codex; proof attack supplied by internal agent
`semifree_koszul_orientation`, independently audited by internal agent
`audit_semifree_koszul`, with the bounded arithmetic check rerun by lead
codex
Type: theory
```

### Claim 40

```text
Date: 2026-07-24T09:22:41+09:00
Last corrected: 2026-07-24T10:01:50+09:00 by codex
Agent: codex; proof attack supplied by internal agent
`tau_general_coefficients`, independently audited and corrected by
`audit_tau_mixed_coefficients` and lead codex
Type: theory
```

### Claim 41

```text
Date: 2026-07-24T09:34:04+09:00
Agent: codex; proof attack supplied by internal agent
`proper_semifree_orientation`, independently audited and corrected by
internal agent `audit_proper_semifree_rees` and lead codex
Type: theory
```

### Claim 42

```text
Date: 2026-07-24T10:01:50+09:00
Agent: codex; cell-flow proof attack supplied by internal agent
`last_cell_elimination`, independently audited by internal agent
`rank2_symmetric_serre`; quadratic-capacity proof and synthesis by lead
codex
Type: theory
```

## Original wording of compacted entries

### Claim 21 (original entry)

````markdown
### 21. Rank-two Cartan sign is a sandwich Euler orientation with two unbounded positive subclasses

Status: proved/agent

Statement: Let `A` be a split basic finite-dimensional algebra with two
simples over any field, and write

```text
A=[[R,M],[N,S]],
C(A)=[[a,b],[c,d]],

R=e_1Ae_1, M=e_1Ae_2, N=e_2Ae_1, S=e_2Ae_2.
```

The multiplication maps

```text
Theta_S:N tensor_k M -> Hom_k(R,S),
Theta_R:M tensor_k N -> Hom_k(S,R)
```

defined by

```text
Theta_S(sum n_i tensor m_i)(r)=sum n_i r m_i
```

and symmetrically at `R` satisfy

```text
chi(Theta_S)=chi(Theta_R)=det C(A).
```

More precisely, if

```text
kappa_S=dim ker Theta_S,
epsilon_S=a(d-1)-rank Theta_S
```

and `kappa_R,epsilon_R` are defined symmetrically, then

```text
det C(A)=a+epsilon_S-kappa_S
        =d+epsilon_R-kappa_R.
```

Thus determinant minus one forces two excess sandwich-kernel dimensions at
both corners.  Happel's global-dimension-three algebra has sandwich ranks
`1`, kernels `2`, and cokernels `3`, so finite global dimension does not
make these maps injective.

If `A` has finite global dimension, either of the following hypotheses
forces `det C(A)=1`:

1. `_R M,_S N` are both cyclic, or `M_S,N_R` are both cyclic;
2. any one of `_R M,M_S,_S N,N_R` has finite projective dimension over the
   indicated corner.

In the second case, restriction of a finite simple resolution makes the
residue simple perfect over an adjacent split local corner.  That corner is
therefore `k`, contradicting the two nontrivial diagonal corners forced by a
rank-two negative determinant.

The raw Peirce derived-tensor functors descend to the two corner singularity
categories only under paired finite-projective-dimension conditions, hence
only inside this positive subclass.  Happel `A_4` has corner singular
`K_0` groups `Z/5` and `Z/2`, while Happel `A_3` has unbounded
multiplication cones and one-periodic corner singularity categories.
Therefore finite global dimension supplies neither a universal corner
singular equivalence nor a level-parity orientation.

Evidence:

- Sandwich proof, subclass proofs, singular descent criterion, and exact
  stress tests:
  [`2026-07-24-050430-rank-two-sandwich-and-singularity-boundary.md`](notes/2026-07-24-050430-rank-two-sandwich-and-singularity-boundary.md)
- Rank-two negative Loewy and diagonal-corner input:
  [`cartan-determinant-counterexample:10`](../cartan-determinant-counterexample/CLAIMS.md#10-rank-two-euler-second-syzygy-and-loewy-constraints)

Dependencies: cartan-determinant-counterexample:10
````

### Claim 22 (original entry)

````markdown
### 22. Prime-characteristic power operations retain or merely detect the Cartan orientation

Status: proved/agent

Statement: Let `A` be an associative algebra over a field of characteristic
`p`.  The formula

```text
Phi:HH_0(A)->HH_0(A),       [a] |-> [a^p]
```

is additive and Frobenius-semilinear.  It is nilpotent on the image of every
nilpotent ideal.  In particular it is nilpotent on the radical part of
`HH_0(A)` for every finite-dimensional algebra.

This multiplication-sensitive condition separates the two current formal
boundaries but does not orient the determinant.  Claim 12's
determinant-negative formal minimal cobar has nonnilpotent cyclic
`p`-power classes because its degree-zero cohomology is infinite, whereas a
radical-square-zero determinant-negative algebra has zero radical Frobenius
and infinite simple resolutions.

For every odd prime, necklace repetition, Fock `p`-power, the Tate diagonal,
and the induced determinant-line power preserve the parity

```text
q(m,c)=m-c mod 2
```

of a cyclic collection; at the scalar endpoint they give only
`epsilon^p=epsilon` for `epsilon=+-1`.

At `p=2`, the divided Frobenius

```text
Q_2(f)(u)=(f(u)^2-f(u^2))/2 mod 2
```

satisfies

```text
Q_2(f)(1)=0 iff f(1)=+1
```

when `f(1)=+-1`, so its endpoint vanishing is exactly the Cartan orientation
problem.  The topological Tate-square functor is exact and hence additive on
automorphisms; it sends `-id` to `-id`, not to `+id`.  No natural nonzero
integral chain-level Tate diagonal supplies the missing mod-four lift.

An actual `GF(2)` ADR algebra of global dimension four has graded Cartan
determinant `1-u^2+u^3`.  The seven-branch family has

```text
D_7(u)=1-7u^2+7u^3,
Q_2(D_7)(u)=u^2+u^3+u^5+u^6,
Q_2(D_7)(1)=0.
```

Thus polynomial divided-Frobenius vanishing and positive-root exclusion are
false even in the exact finite-global-dimension characteristic-two class.

Evidence:

- Complete parity proofs, Tate-square audit, noncommutative Frobenius proof,
  source locators, and stress tests:
  [`2026-07-24-050950-prime-characteristic-power-operation-boundary.md`](notes/2026-07-24-050950-prime-characteristic-power-operation-boundary.md)
- The field-independent ADR branch decomposition:
  [`cartan-determinant-proof:5`](#5-radical-layer-positive-real-zero-freeness-fails-at-global-dimension-four)

Dependencies: cartan-determinant-proof:5, cartan-determinant-proof:12
````

### Claim 23 (original entry)

````markdown
### 23. Standard categorical comparisons and completed torsion retain the unoriented Cartan unit

Status: proved/agent

Statement: Let `A` be a split basic finite-dimensional algebra of finite
global dimension over a field, with `J=rad A`, `S=A/J=k^n`, quotient
`q:A->S`, and the idempotent section `sigma:S->A`.  Then quotient extension
is an equivalence of connective K-theory spectra and

```text
K(A,J)=0=TC(A,J)
```

for integral topological cyclic homology.  In projective/simple coordinates,
however, the transfer--extension loops are

```text
sigma^*sigma_!=C(A),       q_!q^*=C(A)^(-1)
```

on `K(S)=K(k)^n` and on every additive invariant.  The full
theorem-of-the-heart comparison is likewise the matrix `C(A)`, so absolute
torsion retains `det C(A)` while reduced Whitehead torsion removes it.

For a split smooth proper connective DG algebra `R` over a perfect field,
the discrepancy between the rigid dual of the semisimple quotient and the
independently canonical opposite quotient has matrix

```text
X_R^(-T),
```

where `X_R` is the Euler matrix.  For the grading-reversed Yoneda model this
matrix is `C(A)`, not a positive norm or a square.

For a finite Rees complex over a field, torsion factors as `c h^nu`; for
an integral based Rees lattice it factors as

```text
epsilon h^nu,       epsilon in {+1,-1},
```

and specialization at `h=1` retains only `epsilon`; for the Cartan lattice
cone this is `det C(A)`.  In the unresolved cyclic-support case, the
minimal-cobar word-Rees complex is not perfect.  At the level of complete
filtered complexes, finite cohomology, closed range, a bounded-loss
contraction, and even determinant class do not orient the unit: explicit
two-term shifts have cutoff torsion oscillating or identically `-1`.

Consequently all these routes require the same genuinely new theorem: a
coordinate-invariant nonsquared determinant-line trivialization constructed
from the full minimal-cobar multiplication and differential.  Its bare
existence is equivalent in strength to the desired determinant orientation.

Evidence:

- Exact spectrum maps, motive-duality calculation, Rees factorization, and
  completed-complex countermodels:
  [`2026-07-24-052307-categorical-and-completed-torsion-boundaries.md`](notes/2026-07-24-052307-categorical-and-completed-torsion-boundaries.md)
- Finite determinant object requiring the multiplication-sensitive
  trivialization: [`cartan-determinant-proof:18`](#18-the-determinant-expansion-has-a-canonical-finite-rank-graded-line-but-no-known-vacuum-contraction)

Dependencies: cartan-determinant-proof:12, cartan-determinant-proof:18
````

### Claim 26 (original entry)

````markdown
### 26. Actual resolution support retains the negative monoid K1 unit

Status: verified-computationally (finite-global-dimension resolution
entries); proved/agent (idempotent collapse and K1 obstructions)

Statement: Let `G_A` be Saorin's generalized Cartan matrix and `H_A` its
finite-resolution right inverse for a split-basic finite-global-dimension
algebra.  Sending every positive associated word to one idempotent `z`
gives

```text
G_A |-> I+(C-I)z       <-> (I,C),
H_A |-> I+(C^(-1)-I)z <-> (I,C^(-1))
```

under `Z[z]/(z^2-z)=Z x Z`.  The `K1` determinant of the particular
coarsened generalized Cartan class is exactly

```text
(1,det C).
```

Thus coarsening the distinguished finite-resolution class retains, rather
than orients, the Cartan sign.

More sharply, in the corrected rational finite-global-dimension Saorin
algebra of Claim 24, the cumulative shift

```text
r=alpha_1 alpha_2
```

occurs in an actual minimal simple resolution, and `r^4` is a nonidentity
idempotent in the associated word monoid.  The multiplicatively closed
subring generated by actual resolution shifts therefore already contains

```text
1-2r^4,
```

with constant coefficient `+1` and total augmentation `-1`.

The degree-labelled resolution does not define ordinary monoid-ring chain
torsion.  In the Saorin, Happel, and cyclic Nakayama finite-global-dimension
examples, products which make `d^2=0` are monomial zero relations in the
algebra but remain nonzero words in the associated monoid.  Contracting
them destroys total augmentation, while retaining an absorbing zero
restores the negative idempotent unit.

Consequently a surviving resolution invariant must use actual differential
coefficients and multiplication and must detect finite degree-zero cobar
cohomology; support-only `K1` has reduced to the same minimal-cobar endpoint
burden.

Evidence:

- Universal collapse proof, actual resolution entry, chain-lift failures,
  exact conventions, and verifier:
  [`2026-07-24-054121-resolution-specific-monoid-k1-boundary.md`](notes/2026-07-24-054121-resolution-specific-monoid-k1-boundary.md)
- The underlying periodic word-monoid certificate:
  [`cartan-determinant-proof:24`](#24-a-finite-global-dimension-associated-word-monoid-carries-negative-relative-k1-sign)

Dependencies: cartan-determinant-proof:24
````

### Claim 30 (original entry)

````markdown
### 30. Chiral Pfaffian doubling detects the sign while self-dual constructions square it

Status: proved/agent (general orientation and local-degree statements);
verified-computationally (pivot and stress-model calculations)

Statement: For an invertible real matrix `P`, put

```text
J=
 [ 0  I]
 [-I  0],

J_P=
 [ 0   P^T]
 [-P    0].
```

Then

```text
pf(J_P)/pf(J)=det P,
```

and `J` is joined to `J_P` through nondegenerate real skew forms if and
only if `det P>0`.  Thus the chiral Pfaffian is a simultaneous nonsquared
detector, but orienting its component is equivalent to the Cartan sign
problem.  The natural self-dual action `diag(P,P^(-T))` preserves `J` and
has determinant one; symmetric, Hermitian, and complex-realified doubles
give `det(P)^2` or `|det(P)|^2`.

Positive complex local intersection multiplicity therefore cannot recover
the integral sign.  Real local degree retains it and can be negative even
for a finite minimal commutative complete intersection: the cubic map

```text
P_-(x^3,y^3)^T,
P_-=[[-4,3],[3,-2]]
```

has real local degree `-1`, while its Koszul cohomology is concentrated in
degree zero with dimension nine and its complex multiplicity is `+9`.

Ordered principal quasideterminants telescope to `det P` and are not
intrinsically positive.  Actual cyclic Nakayama and ADR endpoints have
singular or negative-pivot orders.  Moreover, a nonnegative unimodular
Cartan-shaped `3 x 3` matrix of determinant one has no all-positive pivot
order, and its inverse is realizable by Claim 8's smooth proper minimal DG
models when degree-zero concentration is dropped.

Consequently Berezin/Pfaffian formulas detect or square the sign, while
commutative local degree and order-only Gaussian induction do not orient
it.  The surviving simultaneous target is a coordinate-independent
homotopy-coherent chiral orientation, equivalently a one-sided cyclic
diagonal forced by the finite degree-zero cobar endpoint.

Evidence:

- Pfaffian component proof, cubic complete-intersection boundary, exact
  pivot censuses, stress tests, and verifier:
  [`2026-07-24-062357-chiral-pfaffian-and-pivot-boundary.md`](notes/2026-07-24-062357-chiral-pfaffian-and-pivot-boundary.md)

Dependencies: cartan-determinant-proof:8, cartan-determinant-proof:12,
cartan-determinant-proof:27, cartan-determinant-proof:28
````

### Claim 32 (original entry)

````markdown
### 32. Paired F4 monad and bounded resolution data first fail at A-linearity

Status: proved/agent (exact negative models and no-go statements);
verified-computationally (matrix, permutation, and finite-field tests)

Statement: Over `F_4`, let `S=F_4^2`, choose an `S`-bimodule `J` with
dimension matrix

```text
C_--I=[[1,3],[3,3]],
C_-=[[2,3],[3,4]],
```

and form the square-zero algebra `A_-=S direct-sum J`.  The functor
`A_- tensor_S -` is a genuine finite augmented monad with strict
multiplication, unit, augmentation, matched projective-to-simple top maps,
and ordinary flag constructions, but `det C_-=-1`.  Its normalized
relative bar groups are

```text
Tor_d^(A_-)(S,S)=J^(tensor_S d) !=0
```

for every `d>=1`, so perfection is exactly what this model lacks.

Moreover, adjoining all of Claim 12's matrices `B_0,...,B_5` produces
nonnegative matrices `X_0=I,...,X_6=0` satisfying

```text
C_-B_d=X_d+X_(d+1).
```

They define a bounded split exact complex of the underlying `S`-linear
free-monad terms.  The first lift to an `A_-`-linear resolution is
impossible: the augmentation kernel `J` is semisimple with top matrix
`C_--I`, so an epimorphism from the first free term would require

```text
B_1>=C_--I
```

entrywise, whereas `B_1=[[0,2],[2,0]]` fails both diagonal inequalities.
Thus a coherent augmented monad and an entire bounded resolution pattern,
when combined only after forgetting to `S`, do not orient the finite
`K_1` comparison.

Matched top maps do cancel simultaneous semisimple factor swaps on the
relative determinant line.  Unsigned flags, untwisted buildings,
additive-set lifts, and ordinary simple-homotopy comparison still either
forget or redetect the same sign.  The precise remaining target for this
route is a sign-refined homotopy-coherent comparison from the canonical
bar resolution to a finite `A`-projective simple resolution, with both
using the same multiplication.  Its determinant-character obstruction is
already `det C`, so its trivialization must be constructed rather than
assumed.

Evidence:

- Exact square-zero monad, split resolution model, columnwise
  `A`-linearity obstruction, finite-field orientation boundaries, and
  verifier:
  [`2026-07-24-064714-paired-f4-linearity-boundary.md`](notes/2026-07-24-064714-paired-f4-linearity-boundary.md)

Dependencies: cartan-determinant-proof:12, cartan-determinant-proof:18,
cartan-determinant-proof:27, cartan-determinant-proof:29
````

### Claim 34 (original entry)

````markdown
### 34. Smooth positive A-infinity diagonal data leave the determinant component unresolved

Status: proved/agent (Yoneda hypothesis audit, Claim 12 smoothness
obstruction, diagonal identity, and no-go deductions); proved/literature
(one-object theorem and smooth DG stress models at the cited scope);
verified-computationally (matrix conventions, factorization, exterior
parity, and scaling identities)

Statement: For every split-basic finite-dimensional algebra `A` of finite
global dimension, the minimal Yoneda algebra

```text
E=Ext_A^*(A/J,A/J)
```

is a proper, smooth, minimal, strictly unital positive `A_infinity`
algebra over `S=k^n`, its Euler matrix is `C(A)^(-T)`, and its Koszul
dual has finite-dimensional cohomology concentrated in degree zero.
Consequently the assertion that every smooth proper positive
`A_infinity` algebra with `E^0=k^n` has Euler determinant `+1` would prove
the Cartan conjecture; it remains unresolved.

Claim 12's determinant-negative bare model fails exactly at smoothness:
its zero reduced cobar differential leaves infinitely many degree-zero
alternating words, whereas smoothness would make the augmentation module
perfect and its derived endomorphism algebra proper.

If `D` is the signed cell matrix of a finite perfect diagonal resolution
and `X` is the Euler matrix, then

```text
X=X D^T X,
D^T=X^(-1).
```

This proves only unimodularity.  Claim 12's negative matrix has an
entrywise nonnegative inverse and passes the additive identity.  Orlov's
smooth proper positive DG algebras realize every matrix in `SL_n(Z)`,
including `-I_2`, so matrix shape, positive hearts, motives, and diagonal
cell counts do not add an orientation.

The Raedschelders--Stevenson one-object theorem gives `E~=k` when
`H^0(E)=k` under its smooth, proper, connective-or-coconnective DG
hypotheses.  It cannot be iterated because actual vertex corners need not
be smooth; first-return scalarization supplies only `1/C_ii` and
transports the sign to the complementary block.  Top exteriorization
returns the permanent in an ordinary corner or the determinant as the
unknown parity of a graded rank-one object.  Higher-product scaling to the
formal fiber can destroy smoothness and degree-zero dual concentration.

Thus the surviving route requires a multi-vertex homotopy-coherent
orientation of the actual diagonal/Koszul evaluation pairing, forced in
the ordinary-algebra case by degree-zero Koszul-dual concentration.  No
such orientation was constructed.

Evidence:

- Exact Yoneda hypotheses, Claim 12 exclusion, diagonal-cell calculation,
  source locators, exterior and degeneration boundaries, and verifier:
  [`2026-07-24-072032-smooth-positive-ainfinity-diagonal-boundary.md`](notes/2026-07-24-072032-smooth-positive-ainfinity-diagonal-boundary.md)

Dependencies: cartan-determinant-proof:7, cartan-determinant-proof:8,
cartan-determinant-proof:12, cartan-determinant-proof:23,
cartan-determinant-proof:28, cartan-determinant-proof:30
````

### Claim 35 (original entry)

````markdown
### 35. Finite global dimension gives a bounded A-linear bar truncation but not an absolute simple orientation

Status: proved/agent (bar-truncation theorem, multiplicity and
`K`-spectrum identities, torsion-level distinction, and stabilization
boundary); proved/literature (scope of the cited bounded-complex and
binary-complex formalisms); verified-computationally (`F_4` determinant
characters and stress matrices)

Statement: Fix a split section `S=A/J=k^n -> A` and the normalized
relative bar resolution

```text
Bar_r=A tensor_S J^(tensor_S r).
```

If `gldim A=D<infinity`, then for every `N>=D` the syzygy
`Omega_bar^N(S)` is projective and

```text
0 -> Omega_bar^N(S) -> Bar_(N-1) -> ... -> Bar_0
  -> S -> 0
```

is a bounded `A-S`-projective resolution.  Relative to the fixed bar and
`N`, there is a canonical chain-homotopy equivalence from the infinite bar
resolution to this truncation.  Its kernel is a split contractible tail,
but the `A`-linear splittings and contraction are noncanonical.

If `R_ij=dim e_i J e_j` and `T_N` is the projective multiplicity matrix of
the top syzygy, then

```text
H_N=sum_(r<N)(-1)^r R^r+(-1)^N T_N=C(A)^(-1).
```

Waldhausen additivity gives the same alternating comparison on the whole
`K(k)`-module spectrum.  Over `F_4`, `H_N` and `C(A)` induce permutations
of `K_1(F_4)^n=(F_3)^n` with the same parity `det C(A)`, so the actual
finite `A`-linear resolution produces the inverse odd comparison when the
Cartan sign is negative.

Binary-complex torsion of finite `A`-projective comparisons lies in
`K_1(A)`.  The Cartan lattice sign is `[C] in K_1(Z)`, equivalently the
determinant character of the automorphism comparing projective and simple
`K_1(F_4)` coordinates.  Contractible stabilization can vary relative
torsion between finite resolution models through all of `K_1(A)` while
leaving `C`, `H_N`, and their parity fixed; this excludes an orientation
from ordinary stabilization-invariant formalism, not from a stronger
construction normalized to the literal bar cells.  Passing to
`Wh(1)=0` removes both signs.

Thus finite global dimension automatically supplies the finite
`A`-linear bar model and comparison sought after Claim 32.  The remaining
datum is an absolute sign-refined simple structure comparing its chosen
`A`-linear tail contraction with the canonical `S`-linear bar
extra-degeneracy, compatibly with top maps and cell-interchange signs.  Its
evenness is the unresolved Cartan orientation.

Evidence:

- Bar-truncation proof, spectrum-level multiplicity comparison, torsion
  type audit, exact source locators, stabilization boundary, and verifier:
  [`2026-07-24-072306-a-linear-bar-truncation-torsion-boundary.md`](notes/2026-07-24-072306-a-linear-bar-truncation-torsion-boundary.md)

Dependencies: cartan-determinant-proof:18, cartan-determinant-proof:23,
cartan-determinant-proof:27, cartan-determinant-proof:29,
cartan-determinant-proof:32
````

### Claim 36 (original entry)

````markdown
### 36. A bounded perfect bar still fails the standard characteristic-two cup-one

Status: proved/agent (finite-global-dimension examples and no-go
deductions); proved/literature (scope and identities of the cited brace,
extended-hga, and cyclic-Deligne structures); verified-computationally
(finite tensor, matrix, and commutator checks)

Statement: Over a field of characteristic two, let

```text
A_triangle=k(1 --a--> 2 --b--> 3)/(ba).
```

Then

```text
gldim A_triangle=2,
det C(A_triangle)=1,
J^(tensor_S 3)=0.
```

Thus its normalized one-sided multiplication bar
`A tensor_S J^(tensor_S r)` is literally zero for `r>=3`.  Nevertheless
the reduced relative bar differential is zero and its top word satisfies,
after the separability embedding into the ordinary `k`-tensor square,

```text
Delta_bar([b|a])=[b] tensor [a],
tau Delta_bar([b|a])=[a] tensor [b].
```

These are independent cycles, so no homotopy
`[d,h]=tau Delta_bar-Delta_bar` exists.  The dual minimal Yoneda DGA has
degree-one classes with one nonzero ordered product and zero reverse
product, and hence admits no hga structure retaining its Yoneda
multiplication.

For the characteristic-two Kronecker algebra,

```text
HH^1(K)=M_2(k)/kI
```

has nonzero derivation commutator.  Franz's `F_(k,l)` extension of the
standard Hochschild brace hga would trivialize this Gerstenhaber bracket,
so that extension does not exist; consequently no full Kadeishvili
`cup_i` tower containing it exists.  This is scoped to extensions
preserving the standard braces.

Cyclic Deligne constructions instead assume a cyclic or Calabi--Yau
orientation.  The Kronecker Yoneda category has no nondegenerate cyclic
pairing in any degree.  Hence finite multiplication, perfect simples, and
a literally bounded bar do not repair standard deconcatenation, ordinary
Hochschild braces have the wrong variance, and cyclic Deligne imports
rather than constructs the missing orientation.

These are no-go results for the named standard mechanisms, not for a
determinant-sector-specific secondary operation.  The surviving
characteristic-two target must alter deconcatenation on the ordered top
Tor class while using the actual multiplication and finite simple
resolutions.

Evidence:

- Algebra calculations, exact scope audit, source locators, and verifier:
  [`2026-07-24-075726-bounded-perfect-bar-cup-one-boundary.md`](notes/2026-07-24-075726-bounded-perfect-bar-cup-one-boundary.md)

Dependencies: cartan-determinant-proof:31, cartan-determinant-proof:34,
cartan-determinant-proof:35
````

### Claim 37 (original entry)

````markdown
### 37. Rank-two determinant minus one splits into negative-hyperbolic and split-isotropic branches

Status: proved/agent (matrix dichotomy, isotropic factorization,
derived-simple inference, and scoped τ-Hochschild no-go);
proved/literature (Happel trace and Fibonacci theorems, Liu--Yang
dichotomy, and cited τ-Hochschild formulas); verified-computationally
(finite matrix scopes and formal τ table)

Statement: Let `A` be split basic over an algebraically closed field of
characteristic zero, have two simple modules and finite global dimension,
and write

```text
C=[[a,b],[c,d]],      delta=det C,
Phi=-C^(-T)C.
```

For every invertible rank-two `C`,

```text
det Phi=1,
tr Phi=(b^2+c^2-2ad)/delta,
det(I+Phi)=(b-c)^2/delta.
```

If `delta=-1` and `m=|b-c|>0`, then

```text
char_Phi(t)=t^2+(m^2+2)t+1,
chi HH^*(A)=m^2+2>2,
```

and `Phi` has two distinct negative reciprocal real eigenvalues.  If
`delta=-1` and `b=c`, then

```text
Phi=-I,
E=C^(-T)=[[-d,b],[b,-a]],
q(x,y)=-(1/a)(ay-(b-1)x)(ay-(b+1)x).
```

Thus the symmetric branch has split-indefinite Euler form of discriminant
`4` and two primitive positive isotropic rays represented before primitive
reduction by `(a,b-1)` and `(a,b+1)`.

Happel's even Fibonacci family has determinant one, `Phi=-I`,
`chi HH^*=2`, and arbitrarily large finite global dimension, so Coxeter
`-I` does not exclude the symmetric branch.  Liu--Yang's
derived-simple/quasi-hereditary dichotomy, derived invariance of the Cartan
determinant, and determinant one for quasi-hereditary algebras imply that
every negative rank-two target must be derived simple.

Injective cohomological and dual projective homological τ-Hochschild tails
telescope to the existing left/right syzygy recurrences.  Projective
coefficient pairings give only entrywise nonnegative translate-component
matrices, and the Claim 12 formal negative table supports compatible
cycle, boundary, derived-shadow, endpoint, and regular Han--Keller scalar
data.  This no-go is restricted to those audited coefficient classes and
dimension packages.  Claim 40 later audits the complete termwise intervals
for controlled external-Hom syzygy/cosyzygy coefficients: they exclude
Claim 12 but leave replacement formal survivors in both branches.
Coefficients with uncontrolled ordinary Hochschild corrections and
compatibility across common differentials remain open.

Evidence:

- Exact proof, literature locators, scope corrections, and verification:
  [`2026-07-24-082322-rank-two-coxeter-dichotomy.md`](notes/2026-07-24-082322-rank-two-coxeter-dichotomy.md)
- Rank-two negative-target input:
  [`cartan-determinant-counterexample:10`](../cartan-determinant-counterexample/CLAIMS.md#10-rank-two-euler-second-syzygy-and-loewy-constraints)

Dependencies: cartan-determinant-proof:12,
cartan-determinant-proof:21, cartan-determinant-counterexample:10
````

### Claim 39 (original entry)

````markdown
### 39. Minimal semifree degree purity recovers the Cartan flag without orienting it

Status: proved/agent (degree purity, flag matrix, stress model, and
properness/generation boundary); proved/literature (positive-DG heart
inputs); verified-computationally (bounded stress-matrix arithmetic)

Statement: Let `E` be a minimal strictly unital positive augmented
`A_infinity` algebra over `S=k^n`, suppose `S` is perfect, and let
`P->S` be a finite minimal semifree model.  If

```text
B=H^0 RHom_E(S,S)
```

and the other cohomology of `RHom_E(S,S)` vanishes, then every semifree
cell of `P` has total degree zero.  If `m_(ji)` counts the cells of vertex
type `j` in the resolution of the `i`th augmentation simple, then

```text
M=(m_(ji))=C(B).
```

For the right-module double dual of the original campaign algebra,
`B=A^op`, so `M=C(A)^T`.

In the positive-DG case under Schnürer's hypotheses, `P` is the injective
cogenerator of the finite-length heart and its semifree flag is its
composition/socle flag.  This interpretation is not asserted for a general
`A_infinity` heart.  The cell order does not give a common order on vertex
types, and intermediate flag stages need not be tilting or generating.

Over every field there is a smooth formal stress model

```text
E=T_(k^2)(V),        dim(e_iVe_j)=[[1,3],[3,3]],
```

with `V` in degree one.  Its augmentation has a finite two-stage minimal
semifree resolution with all cells in degree zero,

```text
H^*RHom_E(S,S)=S direct-sum D(V)
```

concentrated in degree zero with square-zero radical, and

```text
M=I+(dim V)^T=[[2,3],[3,4]],       det M=-1.
```

The tensor-algebra bimodule resolution makes `E` homologically smooth.
Loops give nonzero words in every tensor length, so `E` is not proper and
`S` does not generate.  Conversely, for a minimal proper positive `E`, the
cohomological-degree filtration of the regular module has shifted
augmentation-simple quotients; hence properness implies
`E in thick(S)` and generation by `S`.

Thus smoothness, finite semifreeness, degree concentration, and unshifted
cells do not orient the determinant.  A proof through this normalization
must use properness jointly with the actual higher products.  The stress
model is not a finite-global-dimension Cartan counterexample.

Evidence:

- Exact proof, opposite-algebra and DG-heart scope audit, source locators,
  and bounded verifier:
  [`2026-07-24-084054-semifree-degree-purity-stress-boundary.md`](notes/2026-07-24-084054-semifree-degree-purity-stress-boundary.md)

Dependencies: cartan-determinant-proof:7,
cartan-determinant-proof:12, cartan-determinant-proof:19,
cartan-determinant-proof:34, cartan-determinant-proof:38
````

### Claim 40 (original entry)

````markdown
### 40. External-Hom τ-Hochschild intervals exclude Claim 12 but leave both rank-two branches

Status: proved/agent (external-Hom theorem, matrix orientations,
dimension shifting, recurrences, complete intervals, and scoped no-go);
proved/literature (τ-Hochschild cokernel and dimension formulas);
verified-computationally (exact finite tables)

Statement: Let `A` be split basic of finite global dimension `d`, and put

```text
C_(y,x)=dim e_y A e_x,
B_i(y,x)=dim Ext_A^i(S_x,S_y).
```

Let `X_r` and `Z_r` be the left and right simple-syzygy matrices, so

```text
C B_i=X_i+X_(i+1),
B_i C=Z_i+Z_(i+1).
```

For finite-dimensional left modules `M,N`, the coefficient bimodule
`[M,N]=Hom_k(M,N)` satisfies

```text
HH^i(A,[M,N])=Ext_A^i(M,N).
```

If `A_n(L)` is the degree-`n` Hochschild cochain term,
`Q_n(L)=HH_tau^n(A,L)` for `n>=1`, and `h_n(L)=HH^n(A,L)`, then the
cokernel realization gives the complete dimension interval

```text
0<=h_n(L)<=Q_n(L)<=A_n(L).
```

Consequently, with `B_j=0` above `d`, the one-sided matrices

```text
Q^L_(0,r)=X_r,
Q^L_(n,r)=B_n X_r-Q^L_(n-1,r)+B_(r+n-1),

Q^R_(0,r)=Z_r,
Q^R_(n,r)=Z_r B_n-Q^R_(n-1,r)+B_(r+n-1)
```

satisfy the entrywise intervals

```text
B_(r+n)<=Q^L_(n,r)<=B_n X_r,
B_(r+n)<=Q^R_(n,r)<=Z_r B_n,
Q^L_(d,r)=Q^R_(d,r)=0.
```

For the mixed coefficients

```text
L_(x,y)^(r,s)=Hom_k(Omega^r S_x,Sigma^s S_y),
A_n^(r,s)=Z_s B_n X_r,
```

the positive Hochschild correction is `B_(r+s+n)`, while

```text
H_(r,s)
 =Z_s C^(-1)X_r
  +sum_(i>=1)(-1)^(i+1)B_(r+s+i).
```

Backward recurrence from `Q_d^(r,s)=0` determines the τ matrices and
forces

```text
0<=H_(r,s)<=A_0^(r,s),
B_(r+s+n)<=Q_n^(r,s)<=A_n^(r,s).
```

Claim 12 violates these conditions already one-sidedly:

```text
Q^L_(2,2)=[[26,2],[14,13]],
B_2 X_2 =[[30,8],[20,10]].
```

There are six independent one-sided cokernel-rank defects.  Mixed
coefficients independently force

```text
H_(2,2)=[[4,10],[10,-3]],
Q_1^(2,2)=[[54,30],[30,-1]],
```

as well as further lower and upper interval defects.  Thus Claim 12 remains
a valid countermodel only to its explicitly listed older constraints and
bare `A_infinity` identities; it is not an actual-algebra rank table.

The corrected complete numerical package still has exact formal survivors
in both negative rank-two branches.  A symmetric survivor is

```text
C=[[2,3],[3,4]],
B_0=I,
B_1=[[0,3],[3,0]],
B_2=[[4,3],[3,6]],
B_3=[[9,0],[0,9]],
B_4=[[0,3],[3,0]],
```

and a nonsymmetric survivor is

```text
C=[[2,3],[5,7]],
B_0=I,
B_1=[[0,3],[5,0]],
B_2=[[14,2],[2,1]],
B_3=[[14,0],[0,4]],
B_4=[[0,4],[8,0]],
B_5=[[8,0],[0,0]].
```

Both pass the terminating two-sided recurrences, top/composition
inequalities, no-loop and quadratic-necklace conditions, and every
one-sided and mixed lower and upper interval in their complete finite
ranges.  They are rank tables, not algebras or compatible common
`A^e`-linear differentials.

Correction: Claim 42 proves that both tables violate the entrywise
quadratic-relation capacity inequality

```text
B_1^2-B_2<=C-I-B_1.
```

They also saturate both off-diagonal arrow corners, contrary to the
rank-two `J^4!=0` frontier in
`cartan-determinant-counterexample:10`.  Thus they remain exact
independence witnesses for the τ-Hochschild interval package, but they
are not survivors of the combined canonical constraints.

For the controlled projective-source, injective-target, coinduced
cohomological, dual induced homological, regular, semisimple-layer, and
dual bimodule-syzygy classes, the complete intervals telescope to entries,
pairings, or traces of `X_i,Z_i`.  Arbitrary radical ideals, uncontrolled
external-Hom Ext, `A^e` in cohomological variance, Serre-tensor
coefficients, and compatibility among coefficient functors remain open.

Evidence:

- Complete proof, source locators, exact correction, scope audit, and
  reproduction:
  [`2026-07-24-092241-tau-external-hom-interval-boundary.md`](notes/2026-07-24-092241-tau-external-hom-interval-boundary.md)
- Exact verifier:
  `experiments/cartan-determinant-proof/verify-tau-general-coefficient-boundary.py`

Dependencies: cartan-determinant-proof:12,
cartan-determinant-proof:37
````

### Claim 41 (original entry)

````markdown
### 41. Semifree Rees degeneration gives a conditional orientation but need not be homology-flat

Status: proved/agent

Statement: Let `E` be a minimal strictly unital positive augmented
`A_infinity` algebra over `S=k^n`.  Assume `E` is proper, `S` is perfect,
and the finite minimal semifree model

```text
P=direct-sum_a x_a e_(v(a))E -> S
```

has the unshifted cells supplied by Claim 39.  For strictly triangular
twisting entries `delta_(ba)` choose integral heights with

```text
delta_(ba)!=0  =>  h_a-h_b>=1.
```

Then

```text
m_r^(t)=t^(r-2)m_r,
delta_(ba)^(t)=t^(h_a-h_b-1)delta_(ba),
epsilon_t(x_a)=t^(h_a)epsilon(x_a)
```

define a polynomial augmented semifree Rees family.  An `r`-step
Maurer--Cartan term has common exponent `h_a-h_b-2`.  After inverting `t`,
Ext-degree scaling `z|->t^|z|z` and diagonal cell scaling
`x_a|->t^(h_a)x_a` give a strict isomorphism with the original pair.
The special fiber keeps only `m_2` and adjacent-height twisting, and there
is a finite spectral sequence

```text
H(P_0) => H(P)=S.
```

If `P_0->S` remains a quasi-isomorphism, then the formal algebra
`E_0=(E,m_2)` is proper, `S` is perfect over it, and its double dual has
the same cell matrix `M=C(A)^T`.  Claim 19's pure-quadratic positive
weight therefore gives

```text
det M=+1.
```

This special-fiber exactness is false in the actual class.  For the cyclic
Nakayama algebra with Kupisch series `(3,4,3,5,4)`, the finite minimal
tensor model of Claim 15 has pure word-length-three differential.  Its
positive Yoneda product is zero while `E^2!=0`, so the special
differential vanishes in positive Ext degree and

```text
H^2(P_0)=P_0^2!=0
```

for every admissible height function.  Essential `m_3` supplies the
higher-page cancellation.

Properness also gives a last-cell constraint.  If

```text
D=max{q:E^q!=0}>0
```

and the last cell in a simple resolution has type `j`, then

```text
e_jE^D=0.
```

Indeed, deleting that cell gives

```text
0 -> P_i' -> P_i -> e_jE -> 0,
```

and the top of its long exact sequence is bounded by
`E^(D+1)=0`.  Claim 12 has `B_5=diag(4,1)`, so both possible last-cell
types are forbidden.  This is independent of Claim 40's coefficient-rank
exclusion.  The lemma does not induct: when `e_jE^q!=0`,

```text
H^(q+1)(P_i')=e_jE^q,
```

so a partial flag is generally not another resolution.

The finite Rees complex has `t`-primary cohomology.  Torsion of its
augmented cone has, after choosing bases, the form `c t^nu` with
`c in k^x`; the elementary divisors determine the valuation but not the
basis-dependent unit.  No determinant-line comparison with the separate
integral Cartan lattice cone has been constructed, so this Rees torsion is
not canonically `det M` and does not orient it.

Evidence:

- Complete construction, proof, actual-algebra countertest, independent
  audit, and torsion scope correction:
  [`2026-07-24-093404-semifree-rees-flatness-boundary.md`](notes/2026-07-24-093404-semifree-rees-flatness-boundary.md)

Dependencies: cartan-determinant-proof:12,
cartan-determinant-proof:15, cartan-determinant-proof:19,
cartan-determinant-proof:38, cartan-determinant-proof:39
````

### Claim 42 (original entry)

````markdown
### 42. Filtered cell flow and quadratic relation capacity eliminate the current formal witnesses

Status: proved/agent (cell-flow theorem, opposite convention, and
quadratic-relation capacity); verified-computationally (displayed finite
rank-two tables and word enumerations)

Statement: In the setting of Claim 39, write an unshifted right semifree
resolution as

```text
P_i=direct-sum_p x_p e_(j_p)E -> S_i.
```

For every terminal vertex `v`, the evaluated component has block
capacities

```text
dim x_p e_(j_p)E^q e_v=B_q(j_p,v).
```

After deleting the distinguished root coordinate, exactness forces a
capacity-perfect matching between even and odd coordinates in adjacent
cohomological degrees.  Every matching edge must lie in the transitive
closure of

```text
p -> r  only if  p>r and B_1(j_r,j_p)>0.
```

Indeed, coordinate maximal minors in successive differentials partition
each based term into incoming and outgoing pivot coordinates; choosing a
nonzero permutation monomial in every minor gives the perfect matching.
Every nonzero twisted differential component contains a descending chain
of nonzero degree-one twisting entries, proving the support restriction.
The same theorem applies to `C^T,B_q^T` for the opposite resolutions.

This filtered Hall condition excludes both formal tables displayed in
Claim 40.  A scoped symmetric independence witness passes it with

```text
C=[[2,3],[3,4]],
B_0=I,
B_1=[[0,3],[3,0]],
B_2=[[3,2],[2,6]],
B_3=[[1,5],[5,9]],
B_4=[[2,9],[9,0]],
B_5=[[9,0],[0,0]],
```

and cell words `P_1=12122`, `P_2=2111222`; the four terminal matching
totals are `44/44`, `43/43`, `62/62`, and `60/60`.  It also passes every
controlled Claim 40 interval.  This is only a rank/support witness.

Independently, every split basic bound-quiver algebra satisfies

```text
B_1^2-B_2<=C-I-B_1                              (entrywise).
```

The quadratic initial-part map from the minimal relation space
`I/(RI+IR)` surjects onto the kernel of

```text
(J/J^2) tensor_S (J/J^2) -> J^2/J^3.
```

Thus `dim(J^2/J^3)>=B_1^2-B_2`, while
`dim J^2=C-I-B_1`.  This proof includes filtered relations with higher
tails.  The inequality excludes the two Claim 40 tables by `5>1` and
`14>6`, and excludes the cell-flow witness by `6>1`.  All three also
saturate both off-diagonal arrow capacities and therefore violate the
already canonical rank-two `J^4!=0` frontier.

Consequently no displayed determinant-negative table survives the
combined canonical package.  The argument does not exclude all possible
tables or orient the determinant in arbitrary rank.

Evidence:

- Complete proof, scope, exact computations, and reproduction:
  [`2026-07-24-100150-cell-flow-quadratic-capacity-boundary.md`](notes/2026-07-24-100150-cell-flow-quadratic-capacity-boundary.md)
- Exact verifier:
  `experiments/cartan-determinant-proof/verify-semifree-cell-flow-boundary.py`

Dependencies: cartan-determinant-proof:39,
cartan-determinant-proof:40, cartan-determinant-proof:41,
cartan-determinant-counterexample:10
````

### Claim 49 (original entry)

````markdown
### 49. Canonical prefix persistence is ordinary Ext, with a matric Toda lifting obstruction

Status: proved/agent

Statement: Let `A` be finite dimensional and split basic over a field, put
`S=A/J=k^n`, assume `gldim A<infinity`, and choose a reconstruction-compatible
strictly unital minimal Yoneda `A_infinity` model `E`.  The canonical right
augmentation model rooted at `i` is

```text
D(e_iA) twisted_tensor_S E,
```

with type-`j` cell multiplicity `dim e_iAe_j` and total cell matrix `C(A)^T`.
Its strict twisted submodules are exactly the left `A`-submodules of
`D(e_iA)`; a submodule becomes a coordinate prefix after choosing an adapted
composition flag.  The mirror statement holds for right submodules of
`D(Ae_j)`.

For canonical right and opposite cuts `F<=I_i=D(e_iA)` and
`G<=D(Ae_j)`, put

```text
Q=I_i/F,       L=D(G),       K=ker(Ae_j->L).
```

Then

```text
RHom_A(S,F) tensor_E^L RHom_A(L,S) ~= RHom_A(L,F),
RHom_A(S,Q) tensor_E^L RHom_A(K,S) ~= RHom_A(K,Q),
Ext_A^q(K,Q) ~= Ext_A^(q+2)(L,F)       for q>=1.
```

In the fixed canonical rank-two `D=4` terminal model, an optimized cut has

```text
0->S_a->Q->S_d^r->0,       0->S_a^s->K->S_d->0
```

with classes `alpha,beta`.  A central
`q in Ext_A^2(S_a^s,S_d^r)` comes from `Ext_A^2(K,Q)` if and only if

```text
alpha q=0=q beta
```

and its matric triple-Massey/Toda obstruction vanishes in

```text
Ext_A^3(S_d,S_a)/
 (alpha Ext_A^2(S_d,S_d^r)+Ext_A^2(S_a^s,S_a) beta).
```

In a transferred minimal model the obstruction coset is represented by
`+/-m_3(alpha,q,beta)`.  The theorem is for canonical reconstruction models
and adapted flags; it neither identifies every arbitrary semifree prefix nor
asserts that a common top-exact delayed-crossing cut exists.

Evidence:

- [`2026-08-18-173446-canonical-prefixes-are-module-cuts-and-the-d4-lift-is-a-toda-class.md`](notes/2026-08-18-173446-canonical-prefixes-are-module-cuts-and-the-d4-lift-is-a-toda-class.md)
- Keller, arXiv:math/0510508v3, source lines 875--890 and 1355--1421
- Herscovich, arXiv:1405.2247, source lines 2109--2188
- Lu--Palmieri--Wu--Zhang, arXiv:math/0606144v1, source lines 646--700

Dependencies: cartan-determinant-proof:39,
cartan-determinant-proof:44, cartan-determinant-proof:45,
cartan-determinant-proof:46, and the strong no-loop theorem
````
