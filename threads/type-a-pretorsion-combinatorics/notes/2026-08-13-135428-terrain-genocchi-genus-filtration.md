# A genus filtration from median to first-kind Genocchi numbers

Date: 2026-08-13T13:54:28+09:00
Agent: codex
Type: proof, literature synthesis, and computation
Strand: QNEG

## Summary

The Froese--Renken bijection places the new terrain-tree combinatorics inside
a natural genus filtration of the Genocchi numbers.

Let `Pi(G)` be the Dumont derangement associated with a terrain graph `G` on
`[n]`, let `c(G)` be the number of cycles of `Pi(G)`, and define

```text
delta(G)={|E(G)|-n+c(G)}/2.                          (1)
```

Then `delta(G)` is a nonnegative integer, additive over connected components,
and

```text
delta(G)=0  iff  G is a forest.                      (2)
```

When `Pi(G)` is a D-cycle, `G` is connected and `c(G)=1`; in this case

```text
g(G)={|E(G)|-n+1}/2                                 (3)
```

is the actual Hurwitz genus of the transposition factorization defining
`Pi(G)`.  Thus the polynomials

```text
J_n(t)=sum_(D-cycles sigma on [2n])
          t^{(ell(sigma)-n+1)/2}                    (4)
```

form a genus refinement of the first-kind Genocchi numbers.  Here `ell` is
the Froese--Renken edge-rank statistic from Claim 4.  Their two extreme
specializations are

```text
J_n(1)=the nth first-kind Genocchi number,
J_n(0)=C(2,n-1),                                    (5)
```

where `C(2,n-1)=1,1,3,13,67,381,...` is the
generalized-Catalan terrain-tree number.  More strongly, the genus-zero
D-cycles are directly bijective with marked Dyck paths of semilength `n-1`
by Claim 29.

The genus-zero part of the full median-Genocchi terrain class is the class of
terrain forests.  If `F(z,y)` counts them by vertices and components, then

```text
F(z,y)=1+yB(zF(z,y)),
B(u)=u/{1-u Cat(2u)}.                               (6)
```

Equations (1)--(6) are `proved/agent`, except that the Froese--Renken
bijection and the first-kind enumeration of D-cycles are
`proved/literature`.

## 1. Cycle parity and graph components

Write

```text
pi_0=(1,2)(3,4)...(2n-1,2n).
```

For a graph edge `{a,b}`, Froese and Renken use the value transposition
`tau_(a,b)=(2a,2b-1)`, with one-based graph vertices, and define

```text
Pi(G)=tau_m ... tau_1 pi_0                            (7)
```

in an outer-to-inner valid edge order.  Multiplication by a transposition
changes the number of permutation cycles by one.  Starting from the `n`
cycles of `pi_0`, (7) gives

```text
c(G)=n-|E(G)| mod 2.                                 (8)
```

Let `kappa(G)` denote the number of graph components.  For a component
`K subseteq [n]`, the set

```text
Khat={2i-1,2i:i in K}
```

is invariant under `pi_0` and under every transposition in (7).  Hence every
cycle of `Pi(G)` is contained in one such set, and

```text
c(G)>=kappa(G).                                      (9)
```

Also `|E(G)|>=n-kappa(G)`.  Therefore the numerator in (1) is the sum

```text
{|E(G)|-n+kappa(G)}+{c(G)-kappa(G)},                 (10)
```

of two nonnegative integers.  It is even by (8), proving that `delta(G)` is
a nonnegative integer.

If `delta(G)=0`, both summands in (10) vanish, so `G` is a forest.  Conversely,
process the edges of a forest in the order used by (7).  Initially each graph
vertex corresponds to one cycle of `pi_0`.  Every forest edge joins two
different partial graph components, and its transposition consequently joins
their two permutation cycles.  Induction gives `c(G)=kappa(G)`, so (1)
vanishes.  This proves (2).

All terms in (1) split over the invariant component sets `Khat`; hence
`delta` is component-additive.

## 2. The Hurwitz genus on D-cycles

If `Pi(G)` is one cycle, the invariant-set argument forces `G` to be
connected.  The tuple

```text
(tau_m,...,tau_1,pi_0,Pi(G)^(-1))                   (11)
```

is a transitive factorization of the identity in `S_(2n)`.  Its cycle types
are `m=|E(G)|` simple transpositions, one fixed-point-free involution with
`n` cycles, and one `2n`-cycle.  The Riemann--Hurwitz formula gives

```text
2-2g=4n-{m+n+(2n-1)}=n-m+1,
```

which is exactly (3).  In particular, genus zero means `m=n-1`; by (2), the
terrain preimage is a tree.

Froese--Renken's edge-rank theorem gives `m=ell(Pi(G))`, so (4) is intrinsic
to D-cycles once `ell` is fixed.  Deb and Sokal record that a one-cycle
D-permutation is automatically a D-derangement and that D-cycles on `[2n]`
are counted by the first-kind Genocchi number: *Classical continued fractions
for some multivariate polynomials generalizing the Genocchi and median
Genocchi numbers*, arXiv:2212.07232v1, source lines 852--967.  This proves the
first line of (5).

The second line follows from the genus-zero/tree equivalence and Claim 27.
Composing Froese--Renken inversion with Claim 29 gives the stronger explicit
bijection

```text
{D-cycles sigma on [2n] with ell(sigma)=n-1}
  <--> {Dyck paths of semilength n-1 with any subset
        of non-ground up-steps marked}.              (12)
```

Thus the generalized-Catalan theorem is the planar term of a first-kind
Genocchi genus polynomial.

The first polynomials are

```text
J_1=1,
J_2=1,
J_3=3,
J_4=13+4t,
J_5=67+73t+14t^2+t^3,
J_6=381+902t+580t^2+187t^3+22t^4+t^5,
J_7=2307+9459t+12566t^2+9086t^3+3732t^4+951t^5+126t^6.
```

## 3. The genus-zero median-Genocchi layer

By (2), genus zero in the full terrain class means a terrain forest.  The
components of a terrain graph form a noncrossing partition: crossing edges
in different components would force an outer edge joining them.  A forest
component on `j` standardized vertices is a terrain tree and can be decorated
in `t_j=C(2,j-1)` ways.

Let

```text
B(u)=sum_(j>=1)t_j u^j=u/{1-u Cat(2u)}.
```

Decompose at the component containing vertex `1`.  A component of size `j`
leaves `j` independent noncrossing gaps, and contributes one component.  This
proves (6).

Lagrange inversion gives a positive exact component formula.  If `f_(n,c)`
is the number of terrain forests on `[n]` with `c` components, then, for
`n>=1` and `1<=c<=n`,

```text
f_(n,c)={1/(n+1)}binom(n+1,c)
          [u^(n-c)]{1/(1-u Cat(2u))}^c.              (13)
```

The first component rows and totals are

```text
n=1: 1                                      total 1
n=2: 1,1                                    total 2
n=3: 3,3,1                                  total 7
n=4: 13,14,6,1                              total 34
n=5: 67,80,40,10,1                          total 198
n=6: 381,507,290,90,15,1                    total 1284.
```

Thus the genus-zero part of the median Genocchi family is itself a new
positive noncrossing transform whose connected term recovers (5).

## 4. Exact computation and novelty boundary

The deterministic verifier checks all terrain graphs through `n=6`, all
D-cycles through `n=8`, and (13) through `n=8`.  It verifies the edge-rank
formula, integrality and nonnegativity of (1), the forest equivalence (2),
the first-kind Genocchi row sums, and the generalized-Catalan constant terms.

The command is

```text
bash tools/uv-run python \
  experiments/type-a-pretorsion-combinatorics/terrain_genocchi_genus.py \
  --terrain-through 6 --dcycle-through 8 \
  --output-json data/type-a-pretorsion-combinatorics/terrain_genocchi_genus_v1.json
```

The exact artifacts are the matching experiment, JSON data, and result
summary under `experiments/`, `data/`, and `results/`.

The D-cycle enumeration itself is classical.  The literature and targeted
web searches did not reveal the Froese--Renken edge-rank genus (4), its
terrain-tree/marked-Dyck planar term, or the forest layer (6).  This is a
novelty screen, not a definitive priority claim.  A full cycle-and-edge-rank
continued fraction is not asserted: existing permutation literature warns
that simultaneous cycle and inversion refinements can have rational rather
than polynomial continued-fraction coefficients.

## Canonical implications

- Add the terrain cycle defect and its exact forest-zero characterization.
- Add the D-cycle genus polynomials interpolating between generalized Catalan
  and first-kind Genocchi numbers.
- Add the exact genus-zero terrain-forest component formula.
