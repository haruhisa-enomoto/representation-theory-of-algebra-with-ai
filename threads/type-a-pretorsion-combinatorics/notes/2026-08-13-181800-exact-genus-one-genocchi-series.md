# Exact genus-one Genocchi series from theta pattern languages

Date: 2026-08-13T18:18:00+09:00
Agent: codex
Type: proof, exact enumeration, and correction
Strand: QNEG
Campaign: rational genus-one terrain series

## Summary

The genus-one series in Claim 37 has an exact all-rank evaluation.  The proof
encodes every bridge decoration of an ordered theta core by a tuple of words
whose letters are outer-edge terrain trees.  Terrain closure becomes avoidance
of forbidden subsequences of size at most two.  Applying the resulting finite
automaton to Claim 32's theta path templates gives twelve positive normalized
core types.

Let

```text
B=x/(1-2B),       a=1-B,       p=1-2B.
```

If `C(x)` counts genus-one outer pieces whose ambient outer edge belongs to
the theta core, and

```text
A_1(x)=sum_(n>=1)[t]J_n(t)x^(n-1),
```

then

```text
C=B^3(4-15B+26B^2-26B^3+12B^4)/(a^4p^4),          (1)

A_1=B^3(4-15B+26B^2-26B^3+12B^4)
       /{a^6p^3(1-4B)}.                             (2)
```

Equations (1)--(2) are `proved/agent`.

They correct the earlier finite-data conjecture.  The corrected and old
theta-outer formulas differ by

```text
B^11(2-B)/(a^4p^4).                                 (3)
```

Thus the old formula agrees throughout its complete verification range but
fails at the very next coefficient.  In particular

```text
[x^11]A_1(x)=529371964,
```

two more than the former prediction.

## 1. Canonical gap-word encoding

Fix an ordered terrain theta core `H` on roots
`r_0<...<r_(s-1)`, with `r_0,r_(s-1)` retained as the ambient endpoints.
Let `G` be a terrain graph obtained from `H` by attaching only bridges.
Deleting the core edges leaves a forest in which every component meets `H`
in one root.  Color its vertices by that root.

### Run-separation lemma

In every open core gap, each maximal constant-color run together with its
root induces a terrain tree.  No off-root edge joins distinct runs or
straddles a core root.

Indeed, suppose an off-root edge `e` encloses a vertex of another rooted
component or a core root.  Follow a path from the enclosed vertex to its root
and then, if necessary, through the two-connected core until it first exits
the open interval spanned by `e`.  The exiting edge crosses `e`.  The terrain
implication forces an edge from an endpoint of `e` to the exiting component.
This either joins two differently rooted forest components or makes a bridge
edge lie on a cycle, both impossible.  The same argument applies when the
enclosed root is the root of `e`: continue through the core to an extreme core
vertex outside the interval.  Since the ambient endpoints belong to `H`, such
an extreme vertex always exists.

It follows that a vertex's path to its root cannot leave its own run except at
the root, proving connectivity of the induced run tree.  Acyclicity follows
because every noncore edge is a bridge.

Apply Claim 29's unique maximum-neighbor decomposition

```text
T=Seq(B)                                               (4)
```

to each run tree, reflected when its root lies on the right.  Replace the
successive outer-edge pieces by letters carrying the root color.  This gives
one color word in every open core gap, with an independent `B`-object on each
letter.

### Outer-piece substitution lemma

The construction is reversible, and a decorated word tuple is terrain if and
only if the atomic skeleton obtained by contracting every `B`-object to its
outer edge is terrain.

To check the only nontrivial direction, the off-root vertices of one
`B`-object form a consecutive block inside a monochromatic run.  An internal
edge not incident with the distant root has no external skeleton vertex
between its endpoints, so no external edge can cross it.  If an internal edge
is incident with the distant root, any external edge crossing it also crosses
the outer edge of the `B`-object: an external endpoint cannot lie inside the
consecutive off-root block.  The atomic terrain implication therefore already
supplies the required outer completion.  Crossings internal to the object are
completed because it is itself terrain.

Thus bridge decorations of `H` are canonically equivalent to terrain atomic
word skeletons with one arbitrary `B`-object on each letter.

## 2. Why every obstruction has size at most two

In an atomic skeleton, edges between consecutive equal letters are ambient
path edges and cross nothing.  Every other noncore edge attaches one maximal
run to its root.  A failed terrain implication therefore consists of either

```text
one attachment edge crossing a core edge, or
two attachment edges crossing one another.             (5)
```

The first case forbids one color in one gap.  The second forbids an ordered
pair of colors, either in one gap or in two different gaps.  Two attachment
edges with the same root share an endpoint and cannot cross, so contraction
of a repeated-color subsequence causes no exception.  Consequently the
complete obstruction basis consists of subsequences of length at most two.

For one gap, let `E` be the allowed colors and let `F(c)` be the colors
forbidden after `c`.  A state `S` records the colors already forbidden by the
prefix.  If

```text
m(S)=#{c in E-S:F(c) is contained in S},
```

the generating series `L_S` of valid continuations satisfies the finite
triangular recurrence

```text
L_S={1+B sum_c L_(S union F(c))}/{1-Bm(S)},           (6)
```

where the sum retains the colors for which `F(c)` strictly enlarges `S`.
Thus every gap language is rational.  If one forbidden pair couples two
gaps, subtract the product of the two series in which the specified letters
occur.  This is the only coupled correction needed for a one-cycle theta
template.

Claim 36's three minimal-core languages are the smallest instances of
(5)--(6), so their formulas remain immediate special cases.

## 3. The twelve normalized theta types

Let `D_H(B)` be the bridge-decoration series of a fixed one-cycle theta core
`H` on `r` vertices and put

```text
R_H=a^2p^(r+3)D_H,       h=a^2+B^2.                  (7)
```

Apply (5)--(6) to the explicit paths in Claim 32.  Write the branch vertices
as `u<v` and put

```text
L=u,       M=v-u-1,       R=r-1-v.
```

For `r>=7`, the sum of `R_H` over each path-template class is as follows.
The one-boundary rows include both reflected sides, and `E` denotes the
nonzero exterior size.

| core class | sum of normalized weights |
|---|---|
| `L=R=0` | `a^2+a^4` |
| `L,R>0`, `M=1` | `(r-4)(a^4+a^6)` |
| `L,R>0`, `M>=2` | `binom(r-5,2)a^2+(r-5)a^2h+(r-5)h+(r-5)^2a^4+binom(r-4,2)a^6` |
| one boundary, `M=0` | `2ap+2a^4p` |
| one boundary, `M=1` | `2aph+2a^6+2a^2p+2a^4p` |
| one boundary, `M>=2,E=1` | `2a^4+2a^6` |
| one boundary, `M>=2,E=2` | `2a^3p+2a^4+2a^6+2a^2ph` |
| one boundary, `M>=2,E>=3` | `2a^2h+2(r-6)a^3p+2(r-7)a^4+2(r-6)a^6+2ph+2(r-7)a^2p+2(r-6)a^4p` |

Here is the finite check behind the table.  For every gap of a displayed path
triple, cross each possible root-attachment edge first with the core edges,
grouped by their local path type, and then with a second root-attachment edge.
Record the unsupported outer
edge as a forbidden letter or pair and apply (6).  Along a monotone path all
interior gaps have the same transition; only the first and last gap, an empty
middle interval, and exterior sizes `1,2,>=3` change it.  These are exactly the
eight rows above.  The only cross-gap forbidden pair occurs in the final
`M=0` boundary template and its reflection.  Simplifying the products gives
the displayed weights.  Hence the check is uniform in `r`, rather than a
finite interpolation.

Collecting equal terms gives the positive twelve-type table

| weight | multiplicity |
|---|---:|
| `ap` | `2` |
| `aph` | `2` |
| `a^2` | `1+binom(r-5,2)` |
| `a^2h` | `r-3` |
| `a^3p` | `2(r-5)` |
| `a^4` | `(r-4)(r-3)` |
| `a^6` | `r(r-3)/2` |
| `ph` | `2` |
| `a^2p` | `2(r-6)` |
| `a^2ph` | `2` |
| `a^4p` | `2(r-4)` |
| `h` | `r-5` |

The multiplicities sum to `2r^2-6r-2`, the number of one-cycle theta cores
from Claim 32.  Summing their weights gives

```text
S_r(B)=sum_H D_H(B)=P_r(B)/{a^2p^(r+3)},             (8)
```

where

```text
P_r=
 r(r-3)B^6/2+(-3r^2+5r+8)B^5
 +(17r^2-11r-100)B^4/2+(-14r^2+2r+124)B^3
 +(14r^2-5r-139)B^2+(-8r^2+12r+52)B
 +2r^2-6r-2.                                         (9)
```

Equations (8)--(9) hold for every `r>=7`.

## 4. The exceptional small cores and the infinite sum

The same finite languages give

```text
S_4=2(B^4-8B^3+12B^2-8B+2)/p^7,

S_5=(-5B^7+47B^6-177B^5+351B^4-405B^3
     +273B^2-103B+17)/(a^3p^8),

S_6=(9B^4-52B^3+110B^2-96B+34)/p^9.                (10)
```

For example, Claim 36 gives the positive first identity equivalently as

```text
S_4=2p^(-5){2+4B^2/p+B^4/p^2}.
```

Every theta-outer graph has a unique theta core, so

```text
C(x)=sum_(r>=4)x^(r-1)S_r(B(x)).                    (11)
```

Since `x=Bp`, equations (8)--(9) turn every stable summand into

```text
x^(r-1)S_r=B^(r-1)P_r/(a^2p^4).                    (12)
```

The coefficients of `P_r` are quadratic in `r`.  Summing (12) with the three
standard tails `sum B^(r-1)`, `sum rB^(r-1)`, and
`sum r^2B^(r-1)`, starting at `r=7`, and adding (10), simplifies to (1).

The outer-piece reduction proved in the earlier genus-one note gives

```text
A_1=Cp/{a^2(1-4B)}.                                 (13)
```

Substitution of (1) into (13) proves (2).

## 5. The hidden late sector

Let `C_old` denote the previous conjectural theta-outer formula.  Direct
subtraction gives (3), and hence the corrected reduced series has the positive
form

```text
p^4C/B^3
 =4+B+6B^2+8B^3+8B^4+7B^5+6B^6/a
  +B^8/a^3+B^8/a^4.                                 (14)
```

Its coefficients begin

```text
4,1,6,8,8,7,6,6,8,13,22,36,56,... .                (15)
```

The first eight coefficients explain why the finite data strongly suggested
an eventual constant six.  Formula (14) shows the concealed mechanism: two
additional positive reduced states, with three and four unary `B`-word slots,
cannot contribute before reduced degree eight.  Whether these two states admit
a more intrinsic description directly on D-cycles remains an interesting
bijection problem; their existence and enumerator are exact.

## 6. Verification and evidence boundary

The symbolic certificate constructs every path template for `7<=r<=14`,
derives its forbidden letters and pairs directly, and verifies the twelve-type
table as an exact rational identity in `B`.  Exactly two reflected cores at
each size have one cross-gap pair.  The same formulas agree with every
core-size stratum in the independent canonical-growth certificate through
total vertex count `11`.

These computations audit the derivation and locate the correction.  The
all-rank proof is Sections 1--4: run separation, outer-piece substitution, the
size-two obstruction lemma, and the uniform scan of Claim 32's path templates.

Evidence:

- [`Theta pattern-series certificate`](../../../results/type-a-pretorsion-combinatorics/terrain_theta_pattern_series_v1.md)
- [`Canonical genus-one growth certificate`](../../../results/type-a-pretorsion-combinatorics/terrain_genus_one_series_v1.md)

## Canonical implications

- Replace the former open rational conjecture by the exact formulas (1)--(2).
- Generalize the minimal-core claim to the all-core gap-word theorem and
  twelve-type table.
- Record the former constant-tail conjecture as refuted at its first
  unverified coefficient, with correction (3).
- Make an intrinsic D-cycle interpretation of the two late states in (14) the
  next bijective target; the generating-function problem itself is resolved.
