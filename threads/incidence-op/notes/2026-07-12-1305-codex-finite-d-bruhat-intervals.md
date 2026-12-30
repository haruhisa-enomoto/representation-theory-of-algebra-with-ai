Date: 2026-07-12 13:05 JST
Agent: codex
Type: computation

# The full nonhereditary battery has a Bruhat-interval profile

## Outcome

The Bruhat pattern found in the 38-root six-point case is already present,
exactly and exhaustively, in the commutative diamond and both mandated
five-point incidence algebras.

For each of these three finite-Dynkin cases there is an element `w` such that

```text
{dimension roots of indecomposable modules} = Inv(w),             (0.1)

R_Q(A;q) = sum_(u <= w) q^(N-length(u)),   N=|ind A|.             (0.2)
```

Equation (0.1) is certified by an explicit integral Tits-lattice basis, not
by cardinality.  Equation (0.2) is an equality of every coefficient.  The
search exhausts all 192 elements of `W(D4)` and all 1,920 elements of
`W(D5)`, so it also classifies every `w` with the required profile.

Together with the separate affine-`D5` certificate for the six-point case,
all four nonhereditary members of the fixed first-contact battery now have
the same mechanism-level signature:

| incidence algebra | Coxeter system | `N` | `|[e,w]|=|L_Q|` | exact finite-group hits |
|---|---|---:|---:|---|
| diamond | `D4` | 11 | 168 | `w0 s_i`, `i` one of the three outer nodes |
| `poset_n5_01_02_03_04_13_23` | `D5` | 18 | 1,536 | `w0 s2 s1`, `w0 s1 s2` |
| `poset_n5_01_02_03_04_13_14_23` | `D5` | 19 | 1,800 | `w0 s4`, `w0 s5` at the two fork nodes |
| `poset_n6_01_02_03_04_05_14_15_24_34` | affine `D5` | 38 | 172,800 | one explicit length-38 word; infinite group not exhausted |

For the finite rows, the `D_n` numbering is

```text
1--2--...--(n-2)
              | \
            n-1  n.
```

Thus the three diamond hits form precisely the `D4` triality orbit.  The two
19-root hits form the fork-node orbit in `D5`.  The two 18-root hits are an
inverse pair.

The new paired certificate is

```text
experiments/incidence-op/finite_d_bruhat_interval_battery.py
data/incidence-op/finite_d_bruhat_interval_battery.json
results/incidence-op/finite_d_bruhat_interval_battery.md
```

Run it at repository root with

```text
bash tools/uv-run python experiments/incidence-op/finite_d_bruhat_interval_battery.py
```

It reads the independently generated dimension vectors and exact Horn-closure
profiles in `data/incidence-op/extremal_deletion_probe.json` and records that
source file's SHA-256 digest.  All group, root, lattice, interval, and
coefficient calculations use exact integers.

## 1. Exact finite Weyl-group enumeration

The verifier realizes `W(D_n)` as the even signed permutations.  In the
standard root convention

```text
alpha_i = epsilon_i-epsilon_(i+1),     1 <= i < n,
alpha_n = epsilon_(n-1)+epsilon_n.                         (1.1)
```

Breadth-first generation gives the exact Coxeter length and a reduced word
for every group element.  The group orders and longest lengths regress to

```text
|W(D4)|=192,  length(w0)=12;
|W(D5)|=1920, length(w0)=20.                              (1.2)
```

For every element of length `N`, the verifier forms all products of subwords
of one reduced expression.  By the subword property this set is exactly
`[e,w]`.  Deduplication uses the exact signed permutation itself.  Comparing
the complete length histogram with the reverse Q profile gives precisely the
hits in the table above and no others.

One convenient reduced word for each triality/diagram orbit representative
is:

```text
diamond, w=w0 s4:
  1 2 1 3 2 1 4 2 1 3 2;

18-root D5, w=w0 s2 s1:
  1 3 2 1 4 3 2 1 5 3 2 1 4 3 2 5 3 4;

19-root D5, w=w0 s4:
  1 2 1 3 2 1 4 3 2 1 5 3 2 1 4 3 2 5 3.              (1.3)
```

In each line the omitted suffix displayed in the label extends (1.3)
reducedly to a word for `w0`.  The other hits, all their reduced words, and
their signed permutations are in the JSON.

There are also unexpectedly clean exact complements inside the full Weyl
Poincare polynomial:

```text
P_D4(q) - P_[e,w](q) = q^6 P_A3(q)                         (diamond),

P_D5(q) - P_[e,w](q) = q^7 (1+q) P_D4(q)                  (18 roots),

P_D5(q) - P_[e,w](q) = q^10 P_A4(q)                       (19 roots).  (1.4)
```

These identities are checked coefficientwise, not inferred from the total
counts.

## 2. The module roots are the inversion roots

Let `G_A` be the symmetric incidence Tits Gram matrix, normalized by

```text
q_A(x)=x^t G_A x/2.                                      (2.1)
```

For each profile hit, the verifier searches for roots `rho_1,...,rho_n` in
`Inv(w)` satisfying

```text
<rho_i,rho_j> = (G_A)_(i,j),                              (2.2)
```

and then checks all module vectors `d` at once:

```text
{sum_i d_i rho_i : d=dim M, M in ind A} = Inv(w).         (2.3)
```

The determinant of the `rho_i` columns has absolute value two in the epsilon
lattice, so they form a basis of the `D_n` root lattice rather than merely a
rational realization.  Every hit admits such a basis: four bases per `D4`
hit and two per `D5` hit.

For the representatives in (1.3), one possible basis `(rho_1,...,rho_n)` in
epsilon coordinates is:

```text
diamond:
 (0,1,-1,0), (0,0,1,-1), (1,-1,0,0), (0,1,0,1);

18-root D5:
 (0,1,0,-1,0), (0,0,0,1,-1), (0,0,0,1,1),
 (0,0,1,-1,0), (1,-1,0,0,0);

19-root D5:
 (0,0,1,-1,0), (0,1,-1,0,0), (0,0,0,1,-1),
 (0,0,1,0,1), (1,-1,0,0,0).                             (2.4)
```

The JSON records, for every module index, its original dimension vector, its
image under (2.4), and its exact position in the inversion sequence

```text
beta_k=s_i1...s_i(k-1)(alpha_ik).                         (2.5)
```

Thus (0.1) is a labeled root-set equality.  It is the concrete finite-D
counterpart of the affine-`D5` equality proved in
`2026-07-12-1255-codex-affine-d5-bruhat-certificate.md`.

## 3. What is and is not proved

There are three logically different objects here:

1. the set `Inv(w)` of roots;
2. the principal Bruhat interval `[e,w]` with its Coxeter-length statistic;
3. the quotient-closed family `L_Q(A)` with inclusion and subcategory size.

The certificates prove that (1) is the indecomposable-root set and that (2)
and (3) have the same rank numbers after reversing degree.  They do **not**
construct a bijection between individual closed sets and Bruhat elements.
In particular, they do not identify the inclusion lattice `L_Q(A)` with
Bruhat order, and they do not prove that missing sets are the supports of
leftmost/sorting subwords in a chosen reduced expression.  A root-set equality
alone is still ruled insufficient by the campaign's adversarial checklist.

This distinction matters when importing the hereditary ORT theorem.  ORT
uses a particular ordering of preprojectives inside `c^infinity` and the
leftmost reduced subword, not merely the abstract inversion set.  A tilted
heart requires a new compatibility theorem before its root window can inherit
that quotient-closure statement.

The field scope is also explicit.  The Q profiles and QPA dimension-vector
lists used here were computed over `GF(2)`.  The separate structural theorem
identifies the algebraically closed finite-type incidence roots through the
Tits form, but no field-independent class formula for `L_Q` is being inferred
from these three computations.

## 4. The precise surviving route

The finite-type audit proves that every connected representation-finite
incidence algebra is a representation-finite tilted algebra with a sincere
directing indecomposable.  The four exact certificates now isolate a precise
candidate theorem for that named ambient class.

> **Tilted-window formula (open).** For a representation-finite tilted
> algebra in the sincere-directing incidence scope, its module roots form
> `Inv(w_A)` in the Coxeter system of the hereditary source, and
>
> ```text
> R_Q(A;q)=sum_(u<=w_A) q^(|ind A|-length(u)).             (4.1)
> ```

To prove Incidence OP from (4.1), one must additionally identify the opposite
window.  The ideal outcome is

```text
w_(A^op) = w_A^(-1)                                      (4.2)
```

up to a Coxeter-diagram automorphism.  Inversion is a length-preserving
bijection

```text
[e,w_A] -> [e,w_A^(-1)],    u |-> u^(-1),                (4.3)
```

so (4.1)--(4.2) would prove graded OP immediately.

This is a genuine mechanism, but (4.1) is still target-strength until it is
proved independently.  The next proof task is not another profile search.  It
is to derive (4.1) from the tilted-heart/HRS or reflection-functor structure,
including the leftmost/sorting compatibility which turns module quotients into
Bruhat length enumeration, and then prove the opposite-window law (4.2).

## Proposed ledger changes

- Add `verified-computationally` in the exact three-case `GF(2)` scope: after
  explicit integral Tits-lattice embeddings, the complete indecomposable-root
  sets are inversion sets `Inv(w)`, and the reverse Q profiles equal the full
  principal Bruhat-interval length profiles coefficientwise.
- Record the exhaustive classifications of the finite hits and the three
  Poincare-complement identities (1.4), citing the paired certificate.
- Cross-reference the separate affine-`D5` six-point certificate: all four
  nonhereditary first-contact cases support the same tilted-window formula.
- Add to Frontier: prove the tilted-window formula (4.1) and the opposite law
  (4.2), with the sorting/quotient compatibility explicit.
- Add to the adversarial checklist: equality of module roots with `Inv(w)` and
  equality of rank polynomials do not by themselves give a statewise
  correspondence or an inclusion-poset/lattice identification.
