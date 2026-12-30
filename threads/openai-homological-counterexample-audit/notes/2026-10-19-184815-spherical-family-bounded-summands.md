# Bounded summands in every single-parity Cherednik corner

Date: 2026-10-19T18:48:15+09:00
Agent: /root

Status: `proved/agent`. This is a constructing-agent argument, not an
independent audit or an owner-checked result. No smaller little-FDC
counterexample is established.

The Cherednik families used in the 64- and 48-dimensional corners cannot
supply unbounded finite projective dimensions, even after selecting later
subsequences or arbitrary direct summands. The reason is a decomposition
into modules of dimension at most eight. This argument does not bound the
finitistic dimensions of those algebras on other modules.

## Statement and conventions

Work over Q with right modules. Let E and its level-window algebra Gamma_l
be the graded algebra and construction in the
[base-algebra note](2026-10-19-152252-cherednik-base-and-lowering-obstruction.md),
with l >= 4. Thus E has involution sigma, odd-parity generators X,Y,
even-parity generators C,H, and normal form

```text
E = (Lambda(X,Y,C) crossed with <sigma>) direct_sum
    (Lambda(X,Y,C) crossed with <sigma>) H.
```

There are two vertices per level, and degree-one arrows decrease the level.
Let J be any finite-dimensional Gamma_l-bimodule, let A=Gamma_l semidirect J
be its square-zero extension, and let e be a sum of vertices all having one
fixed parity. An arbitrary subset of the levels is allowed. Write B=eAe.

For each m >= 0 and sign epsilon in {+1,-1}, form M_m^epsilon at the top
level from coefficient generators g_j, 0 <= j <= 2m, of parity
epsilon*(-1)^j, with the linear relations defining the Cherednik family.
Inflate along A -> Gamma_l. The positive family is the one in the
base-algebra note; the negative family reverses parity and the sign of the
central parameter. The shift-window convention reverses the sign of the
Y term in the displayed relation; this does not affect the argument below.

**Proposition.** Every indecomposable direct summand of M_m^epsilon e has
dimension at most eight. For this fixed B, the finite projective dimensions
of all modules in add{M_m^epsilon e : m >= 0, epsilon=+1,-1} are bounded.
Here add allows finite direct sums and their direct summands; it does not
allow arbitrary submodules, quotients, or extensions.

The proposition applies in particular to both spherical corners in the
[corner checkpoint](2026-10-19-183422-cherednik-spherical-corners.md), and to
every other single-parity corner of the same kind, irrespective of the
chosen return jump or the dimension of J.

## Weight decomposition

Give the dual generators a second, integer grading by

```text
wt(X)=-1,   wt(Y)=1,   wt(C)=wt(H)=wt(sigma)=0.
```

All relations of E are homogeneous for this grading. In particular, YX
has weight zero, as do H^2 and CH+HC. A normal-form monomial of E is
X^a Y^b C^c H^d, with a,b,c,d in {0,1}, together with its parity idempotent.
It preserves parity precisely when a+b is even. In that case a=b, so its
weight is zero. Consequently every element of e Gamma_l e has weight
zero, including paths through omitted vertices.

Set wt(g_j)=j. Each relation r_j in the presentation of M_m^epsilon is
homogeneous of weight j: its terms are scalar multiples of

```text
g_j H,   g_j C,   g_(j+1) X,   g_(j-1) Y.
```

The exterior normal-form argument in the base-algebra note gives a basis
of M_m^epsilon consisting of the elements

```text
g_j X^a Y^b C^c,     0 <= j <= 2m,     a,b,c in {0,1}.
```

The element lies at level l-1-a-b-c and has weight j-a+b. This use of the
normal form is valid also for l>4: the quotient has no nonzero component
in degree four or higher, so the additional bottom levels are zero.

For a fixed weight w and a fixed triple (a,b,c), at most one index j is
possible, namely j=w+a-b. There are eight triples. Thus every weight
component has dimension at most eight. Restriction to e can only remove
basis elements. Since e Gamma_l e has weight zero and eJe acts as zero,
the weight components are B-submodules, and

```text
M_m^epsilon e = direct_sum_w (M_m^epsilon e)_w,
dim (M_m^epsilon e)_w <= 8.
```

This is an actual module decomposition, not merely a splitting of its
dimension vector. Krull--Schmidt implies that any indecomposable summand
of M_m^epsilon e is isomorphic to a summand of one of these components.
It therefore also has dimension at most eight.

For the full negative-parity corner, the component dimensions can be read
off explicitly. The parity of a basis element is epsilon*(-1)^w.

- For epsilon=+1 the weights are -1,1,3,...,2m-1,2m+1. The two outer
  components have dimension two and the m interior components have
  dimension eight.
- For epsilon=-1 and m>=1 the weights are 0,2,...,2m. The two endpoint
  components have dimension six and the m-1 interior components have
  dimension eight.
- For epsilon=-1 and m=0 the only component has weight zero and dimension
  four.

The positive-parity corner interchanges these two patterns. At the last
four levels, the dimension vectors of the components of dimensions two,
six, eight, and four are respectively (0,1,1,0), (1,2,2,1), (1,3,3,1),
and (1,1,1,1). These formulas follow by counting the displayed basis;
they do not classify its further indecomposable summands.

## Why bounded summand dimension prevents an FDC witness

We include the needed bounded-dimension argument, since the numerical
projective dimensions of the individual components are not being computed.

Let B be any fixed finite-dimensional split Q-algebra and fix d. Its
d-dimensional right modules are parametrized by the affine representation
scheme Rep_d(B), of finite type over Q. Put S=B/rad B. The bar complex
computing Tor^B(M,S) has, in each degree n, a vector space

```text
M tensor_Q B^(tensor n) tensor_Q S
```

of dimension independent of the point M. Its differential matrices have
polynomial entries in the representation coordinates. Since consecutive
differentials compose to zero, vanishing of the homology in a fixed degree
is the condition that the sum of their ranks equals the dimension of the
intermediate term. This is open: ranks cannot decrease on the relevant
open minor loci, and their sum cannot exceed that dimension.

For a finite module, pd_B M <= n if and only if Tor_(n+1)^B(M,S)=0.
Indeed, in a minimal projective resolution the differentials vanish after
tensoring with S, and a projective term vanishes if its tensor with S does.
This criterion holds after every field extension here, because B is split
and the radical and semisimple quotient commute with those extensions.
Hence the loci U_n={M : pd_B M <= n} form an increasing sequence of open
subsets of Rep_d(B). The scheme is noetherian, so this sequence stabilizes.
Their union, the finite-pd locus, is therefore U_N for some N. In
particular the finite projective dimensions of d-dimensional Q-modules
are bounded. Taking the maximum for 1 <= d <= 8 gives a bound b(B,8).

Now take any finite-pd module in the additive closure in the proposition.
Each of its indecomposable summands has dimension at most eight and finite
pd, hence pd at most b(B,8). The projective dimension of a finite direct
sum is the maximum of the summands' projective dimensions.
Its projective dimension is therefore at most b(B,8), proving the assertion.
No effective value of b(B,8) is asserted.

## Canonical implications

This closes the later-subsequence and further-direct-summand possibilities
for these families on the 64- and 48-dimensional spherical corners.
In particular the finite-pd samples on B_48 cannot grow into an unbounded
finite-pd witness family. The argument does not assert that all later
samples have finite pd, or that their pd is at most five.

The same obstruction applies to any proposed ordinary return bimodule
followed by a single-parity restriction that retains this inflated family.
A successful construction on such a corner must use a different family
whose indecomposable summands grow in dimension. The full two-parity base
is not excluded: its X and Y arrows change the integer weight and can join
the components. The best established little-FDC witness remains dimension
336.
