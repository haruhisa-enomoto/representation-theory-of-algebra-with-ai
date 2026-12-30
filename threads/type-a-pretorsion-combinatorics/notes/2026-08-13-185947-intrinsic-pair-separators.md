# Pair separators give the intrinsic primitive D-cycles

Date: 2026-08-13T18:59:47+09:00
Agent: codex
Type: intrinsic bijection and unique factorization
Strand: QNEG

## Summary

Claim 38's primitive factorization is visible directly on D-cycles.  Let
`sigma` be a D-cycle on `[2n]`.  For `1<=p<=n-2`, call `p` a **pair
separator** when no arrow of `sigma` joins

```text
L_p=[1,2p]       to       R_p=[2p+3,2n].             (1)
```

Equivalently, deleting the paired labels `{2p+1,2p+2}` from the undirected
cycle of `sigma` leaves one path on `L_p` and one path on `R_p`.

Under the Froese--Renken bijection, the pair separators are exactly the
internal boundaries in the maximum-neighbor factorization of the terrain
preimage.  Hence a D-cycle is primitive if and only if it has no pair
separator.  Cutting at all pair separators gives Claim 38's unique
factorization without first reconstructing the terrain graph.

## 1. The cycle splice

It is useful to describe the product intrinsically.  Suppose a left D-cycle
uses the labels `[1,2p+2]` and a right D-cycle uses
`[2p+1,2n]`, so their supports overlap in the pair

```text
o=2p+1,       e=2p+2.                                (2)
```

Strictness forces the arrows

```text
o -> e       in the left cycle,
e -> o       in the right cycle.                     (3)
```

Delete the two arrows in (3) and exchange their heads: join `o` to the old
successor of `o` in the right cycle, and join `e` to the old successor of
`e` in the left cycle.  The result is again a strict D-cycle.  Call this the
**pair splice**.

If `sigma_L,sigma_R` denote the two cycles, extended by fixed points off
their supports, and `s=(o,e)`, then the splice is

```text
sigma=sigma_L s sigma_R.                              (4)
```

The arrows of (4), after deleting `o,e`, are precisely the left and right
paths.  Thus the splice boundary is a pair separator.

## 2. Compatibility with the terrain product

Let `G=G_L vee_p G_R` be the ordered one-point gluing at the common endpoint
`p`.  Write `lambda` and `rho` for the products of the Froese--Renken edge
transpositions in the left and right graphs.  The two products have disjoint
supports: left edges can move `o` but not `e`, while right edges can move `e`
but not `o`.

Let `pi_0^L,pi_0^R` be the two base fixed-point-free involutions, each
containing `s=(o,e)`.  Their product cancels the duplicated `s`, so the base
involution on the glued support is

```text
pi_0=pi_0^L pi_0^R s.
```

Commuting the factors with disjoint strict-side supports gives

```text
Pi(G)=lambda rho pi_0
     =(lambda pi_0^L) s (rho pi_0^R)
     =Pi(G_L) s Pi(G_R).                              (5)
```

Thus ordered one-point gluing of terrain D-cycles is transported exactly to
the pair splice (4).

## 3. Converse and unique factorization

Now suppose `p` is a pair separator of a D-cycle `sigma`.  Since `sigma` is
one cycle and both strict sides in (1) are nonempty, deleting `o,e` produces
exactly two paths.  The D-inequalities force their orientations to be

```text
e -> (a path on L_p) -> o,
o -> (a path on R_p) -> e.                            (6)
```

Close the first path by adding `o->e`, and close the second by adding
`e->o`.  These added arrows satisfy the strict D-inequalities, so (6) gives
two smaller D-cycles whose pair splice is `sigma`.

Apply the inverse Froese--Renken bijection separately to these cycles and
glue their terrain preimages.  Equation (5) maps that gluing back to
`sigma`.  Bijectivity therefore shows that the original terrain preimage is
this ordered one-point gluing.  Hence `p` is a terrain factor boundary.

The forward implication follows directly from (5), so pair separators and
terrain factor boundaries coincide.  They are linearly ordered by their
labels.  Cutting at all of them gives the unique factorization into cycles
with no pair separator.  Genus additivity is Claim 38.

## 4. Two exact numerical shadows

Let `p_k` count primitive D-cycles of size `k=half-size-1`.  Pair
factorization refines the first-kind Genocchi numbers by the number of
primitive factors:

```text
[x^k u^r] 1/{1-uP(x,1)}.
```

The first nontrivial rows, indexed by `r=1,...,k`, are

```text
k=1: 1
k=2: 2,1
k=3: 12,4,1
k=4: 120,28,6,1
k=5: 1728,288,48,8,1
k=6: 33552,4080,512,72,10,1
k=7: 844560,76896,7200,800,100,12,1.               (7)
```

At `u=1` these sum to the first-kind Genocchi numbers.  Thus (7) is an
exact finite factor-length refinement, not just reciprocal positivity.

There is also a closed determinant law.  Deb--Sokal's D-cycle S-fraction has
coefficients `alpha_(2k-1)=k^2` and `alpha_(2k)=k(k+1)`.  Removing its first
numerator gives

```text
P(x,1)/x=
  1/{1-2x/{1-4x/{1-6x/{1-9x/{1-...}}}}}.           (8)
```

Hence, for `mu_m=p_(m+1)`, the standard S-fraction determinant evaluation
gives

```text
det(mu_(i+j))_(0<=i,j<n)
 =product_(k=1)^(n-1){k(k+1)^3}^(n-k).              (9)
```

The first determinants are `1,8,3456,...`.  Formula (9) is algebraic once
the classical S-fraction is known; the new content here is that its moments
count pair-indecomposable D-cycles.

## 5. Exact audit

The maintained terrain/Genocchi verifier checks the equality of the two
separator sets objectwise for every D-cycle terrain graph through `n=6`.
The closed scope contains `2250` D-cycles.  The total numbers of internal
factor boundaries, equivalently pair separators, are

```text
n=1,...,6: 0,0,1,6,43,412.
```

The command and artifacts are those of the terrain genus certificate:

```text
bash tools/uv-run python \
  experiments/type-a-pretorsion-combinatorics/terrain_genocchi_genus.py \
  --terrain-through 6 --dcycle-through 8 \
  --output-json data/type-a-pretorsion-combinatorics/terrain_genocchi_genus_v1.json
```

## Canonical implications

- Strengthen Claim 38: primitive means pair-indecomposable intrinsically on
  D-cycles.
- Use the pair splice, rather than graph reconstruction, for the native
  Genocchi free-monoid structure.
- The remaining genus-one problem is now local to pair-indecomposable
  D-cycles satisfying `ucross+lcross=cpeak+1`.
