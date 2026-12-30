Date: 2026-07-12 12:55 JST
Agent: codex
Type: computation

# The 38-root incidence test is exactly an affine-D5 Bruhat interval

## Result

For the fixed six-point campaign case

```text
P = poset_n6_01_02_03_04_05_14_15_24_34
```

the full set of 38 indecomposable dimension roots is, after an explicit
unimodular change of basis, the inversion set of one length-38 element `w` in
the affine `D_5` Weyl group.  More strikingly, exact subword enumeration gives

```text
|[e,w]| = 172800,                                               (0.1)
```

and its length histogram is the exact reverse of the quotient-closed size
profile of `I_k(P)`, coefficient by coefficient.  Therefore the already
computed profile satisfies the exact numerical identity

```text
R_Q(I_k(P);q) = sum_(u <= w) q^(38-length(u)).                   (0.2)
```

This is not merely a root-count coincidence: the complete 172,800-state graded
profile is a Bruhat interval rank polynomial with the campaign's missing-set
grading.

The paired durable certificate is:

```text
experiments/incidence-op/n6_affine_d5_inversion.py
data/incidence-op/n6_affine_d5_inversion.json
results/incidence-op/n6_affine_d5_inversion.md
```

Run at repository root:

```text
bash tools/uv-run python experiments/incidence-op/n6_affine_d5_inversion.py
```

The verifier uses only exact integer arithmetic.  It reads the independently
computed Q profile from
`data/incidence-op/canonical_matrix_transpose_battery.json` and records its
SHA-256 digest.

## 1. Tits form and unimodular affine-D5 basis

The Hasse covers are

```text
0->1, 0->2, 0->3, 1->4, 1->5, 2->4, 3->4.
```

There are three saturated paths from `0` to `4`, hence two independent
commutativity relations.  With vertex coordinates `(x0,...,x5)`, the Tits form
is

```text
q(x) = sum_i xi^2
       -(x0x1+x0x2+x0x3+x1x4+x1x5+x2x4+x3x4)
       +2x0x4.                                                  (1.1)
```

Write `e0,...,e5` for the vertex basis and define

```text
alpha0 = e0-2e1-e2-e3-3e4-e5,
alpha1 = e4,
alpha2 = e1,
alpha3 = e2,
alpha4 = e3,
alpha5 = e5.                                                    (1.2)
```

The matrix `T` with these columns has determinant `-1`.  Thus (1.2) is an
integral lattice basis, not only a rational change of coordinates.  In the
normalization `q(x)=x^T C x/2`, direct multiplication gives

```text
T^T C T =
  [ 2  0 -1  0  0  0 ]
  [ 0  2 -1 -1 -1  0 ]
  [-1 -1  2  0  0 -1 ]
  [ 0 -1  0  2  0  0 ]
  [ 0 -1  0  0  2  0 ]
  [ 0  0 -1  0  0  2 ].                                       (1.3)
```

The graph has edges

```text
0-2, 1-2, 1-3, 1-4, 2-5,
```

so (1.3) is the affine `D_5` Cartan/Gram matrix.

## 2. Exact enumeration of all 38 roots

Put `s=x0+x4`.  Formula (1.1) becomes the finite `D_5` form

```text
q_D5(s,x1,x2,x3,x5)
 = s^2+x1^2+x2^2+x3^2+x5^2
   -s(x1+x2+x3)-x1x5.                                         (2.1)
```

The verifier generates the complete 40-root finite `D_5` orbit by exact simple
reflections.  Its 20 positive roots are distributed by the coefficient `s` as

```text
s=0: 5,   s=1: 12,   s=2: 3.                                  (2.2)
```

Every split `s=x0+x4` gives a nonnegative root of (1.1), and every nonnegative
root arises this way.  Thus the exact number is

```text
5 + 2*12 + 3*3 = 38.                                           (2.3)
```

The inverse of (1.2) sends a vertex vector to

```text
(x0, x4+3x0, x1+2x0, x2+x0, x3+x0, x5+x0).                    (2.4)
```

Every one of the 38 roots has nonnegative coordinates in (2.4), so all are
positive real affine-`D_5` roots for the simple system (1.2).

## 3. The reduced word and its inversion set

Use zero-based indices `0,...,5` for the simple roots in (1.2).  Let

```text
w = s1 s2 s1 s3 s1 s2 s4 s1 s2 s3 s1 s4 s5 s2 s0
    s1 s2 s3 s1 s4 s1 s2 s0 s3 s1 s5 s2 s0 s1 s2
    s3 s1 s4 s1 s2 s0 s3 s1.                                  (3.1)
```

For a word `i1...iN`, the verifier computes the standard root sequence

```text
beta_k = s_i1 ... s_i(k-1)(alpha_ik).                           (3.2)
```

For (3.1), all 38 vectors (3.2) are positive and pairwise distinct.  This
certifies that (3.1) is reduced.  Their set agrees exactly with the 38 vectors
obtained from (2.3)--(2.4).  Hence

```text
{dimension roots of ind I_k(P)} = Inv(w).                       (3.3)
```

No matching by cardinality is used: the JSON stores the complete two 38-vector
lists and the verifier compares their sets.

## 4. Exact Bruhat interval and the Q profile

The subword property says that `[e,w]` consists exactly of the group elements
represented by subwords of the fixed reduced expression (3.1).  The verifier
performs dynamic programming through its 38 letters.  A group element is stored
as its exact integral `6 by 6` matrix in the geometric representation, so
duplicate subwords are deduplicated without hashing a numerical approximation.

Right multiplication by `s_i` is especially transparent in column storage:

```text
negate column i;
add the old column i to each column adjacent to i in (1.3);
leave every other column unchanged.                             (4.1)
```

The Coxeter length update is exact: `length(g s_i)=length(g)+1` when the column
`g(alpha_i)` is positive and is `length(g)-1` when it is negative.  The final DP
contains exactly 172,800 distinct matrices.

Its length histogram, in degrees `0,...,38`, is

```text
1, 6, 20, 51, 111, 216, 386, 646, 1025, 1553,
2258, 3160, 4264, 5553, 6984, 8486, 9962, 11298, 12376, 13090,
13361, 13152, 12475, 11390, 9997, 8421, 6794, 5236, 3842, 2673,
1754, 1078, 615, 322, 152, 63, 22, 6, 1.                        (4.2)
```

The independently computed Q profile, in **subcategory-size** degrees
`0,...,38`, is the reverse list

```text
1, 6, 22, 63, 152, 322, 615, 1078, 1754, 2673,
3842, 5236, 6794, 8421, 9997, 11390, 12475, 13152, 13361, 13090,
12376, 11298, 9962, 8486, 6984, 5553, 4264, 3160, 2258, 1553,
1025, 646, 386, 216, 111, 51, 20, 6, 1.                         (4.3)
```

Equations (4.2)--(4.3) prove the computational identity (0.2) in all 39
coefficients.  They do **not yet construct a bijection** between quotient-closed
sets and Bruhat elements; that is the new mathematical frontier.

## 5. Why representation-directedness alone is not enough

There is a precise nearby obstruction.  Let

```text
B = k(1->2->3)/(the length-two path).
```

This is representation-directed.  Its indecomposable roots in the natural
`A_3` coordinate basis are

```text
e1, e2, e3, e1+e2, e2+e3.                                     (5.1)
```

It has no sincere indecomposable: the full-support highest root
`e1+e2+e3` is missing.  Moreover, (5.1) is not an inversion set in the natural
`A_3` positive system.  It contains `e1+e2` and `e3`, while their sum is the
root `e1+e2+e3` and is absent.  Weyl inversion sets are closed under addition
when the sum is a root.

Thus a theorem cannot use representation-directedness alone.  The structural
audit isolates the plausible extra hypothesis: a representation-directed
algebra with a sincere directing indecomposable is tilted.  Every connected
finite-type incidence algebra has precisely such a canonical all-ones module.
The six-point computation is strong evidence that the tilted realization may
supply the required Weyl element and Bruhat interval.

## 6. Status and limits

The following facts are exactly certified for this one six-point algebra:

1. the change of basis is unimodular;
2. the transformed form is affine `D_5`;
3. the nonnegative Tits-root set has exactly 38 members;
4. those roots are exactly `Inv(w)` for the displayed reduced word;
5. `[e,w]` has 172,800 elements;
6. its rank histogram is exactly the reverse Q profile.

This is not yet a theorem for all representation-finite tilted or incidence
algebras.  The bounded literature audit found Bongartz's root bijection and
Happel--Ringel's tilted criterion, but no checked published theorem saying that
the full indecomposable-root set of every representation-finite tilted algebra
is an inversion set, much less that quotient-closed subcategories form the
corresponding Bruhat interval.  Those are now concrete, independently testable
statements rather than a vague root analogy.

## Proposed ledger changes

- Add `verified-computationally` for the exact six-point scope: the 38
  indecomposable roots are `Inv(w)` for the displayed affine-`D_5` reduced word;
  cite the paired script/JSON/result.
- Add `verified-computationally` for the same scope:
  `R_Q(q)=sum_(u<=w) q^(38-length(u))`; the interval and profile both have
  172,800 states and all 39 coefficients agree.
- Add to Frontier: prove that the indecomposable roots of a
  representation-finite tilted algebra with a sincere directing module form a
  Weyl inversion set, at least for the incidence subclass; then construct the
  quotient-closed/Bruhat correspondence rather than relying on rank counts.
- Add to Adversarial checklist: representation-directedness alone does not
  imply the inversion-set property; the radical-square-zero `A_3` example
  (5.1) is the minimal non-sincere obstruction.
