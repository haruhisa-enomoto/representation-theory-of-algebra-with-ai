# Spherical corners of the quadratic Cherednik shift windows

Date: 2026-10-19T18:34:22.687301+09:00
Agent: /root

Status: `verified-computationally` for the stated rational presentations,
resolutions and splitting maps; `proved/agent` for their consequences.
This constructing-agent result is not independently audited or owner-checked.
No algebra below dimension 336 is established as an FDC counterexample.

## Algebras and conventions

Let A_(l,j) denote the finite quadratic shift window with l levels and return
jump j from the [eighteen-window construction](2026-10-19-162349-quadratic-cherednik-shift-windows.md).
It is defined by the recorded 47-relation triangular source, quadratic
perpendicular, folding, and square-zero return ideal. Work over Q with right
modules and traversal products. The vertices at level i are i+ and i-.
The symbols p,n in the checker mean +,-, respectively.

Let e_- be the sum of all negative-parity vertex idempotents. Define

```text
B_64 = e_- A_(4,1) e_-,
B_48 = e_- A_(5,3) e_-.
```

The first ambient algebra has dimension 257. Both displayed corner dimensions
are exact. The inherited directed bases have dimensions 16 and 24,
respectively, and the square-zero return bimodules have dimensions 48 and 24.
Thus the smaller parity base is available as an ordinary finite-dimensional
algebra; it is not itself a lowering realization.

In increasing level order, their Cartan matrices are

```text
C_64 = [1  2  0  0]      C_48 = [1  0  0  2  0]
       [4  7  2  0]             [2  3  2  6  2]
       [8 10  7  2]             [2  4  3  4  2]
       [6  6  6  3]             [2  2  2  1  0]
                                [1  2  2  2  1].
```

The verifier constructs admissible presentations, each with 12 arrows.
The 64-dimensional corner has 148 returned relations and the 48-dimensional
corner has 75; these are generating lists, not claimed minimal lists.
The local certificate contains every relation and every arrow's embedding
into the ambient window.

## Modules

Use the coefficient families M_m^+ and M_m^- in the earlier shift-window
note. Their full four-level dimension vectors are

```text
M_m^+: (m+1,m, 3m+1,3m+2, 3m+1,3m+2, m+1,m),
M_m^-: (m,m+1, 3m+2,3m+1, 3m+2,3m+1, m,m+1).
```

For an unambiguous presentation, the coefficient basis has indices
0<=r<=2m, parity (-1)^r for the positive family and its reverse for the
negative family, and central scalar lambda=+/-(2m+1)/2. In the top-level
projective presentation, its linear relations are

```text
g_r h + lambda g_r c + g_(r+1) x
      + [r-(2m+1)(r mod 2)] g_(r-1) y,
```

with out-of-range terms absent. Here c is an arrow label. The plus sign on the y term matches the traversal
convention in the shift-window source.
All return arrows act by zero. The verifier constructs these modules first
over the directed base, inflates them, then restricts to the corner by actual
ambient path actions. For five levels the same presentation is placed at
the top; its Hilbert vector has an additional initial zero pair.

On B_64 their dimensions are

```text
M_m^+ e_-: (m, 3m+2, 3m+2, m),
M_m^- e_-: (m+1, 3m+1, 3m+1, m+1).
```

## An infinite-pd summand on B_64

The exact checks give

```text
pd_(B_64)(M_0^- e_-) = 3,
pd_(B_64)(M_0^+ e_-) = infinity,
pd_(B_64)(M_1^- e_-) = infinity.
```

For each of the latter two modules, the second syzygy has dimension vector
(16,20,16,8) and an 80-dimensional endomorphism space. The verifier selects
the first basis endomorphism u and checks

```text
dimvec im(u) = (0,1,0,0),
rank(u) = rank(u^2) = 1.
```

The rank equality implies im(u) intersects ker(u) trivially and hence
im(u) is a direct summand. Its Cartan coordinates are

```text
(0,1,0,0) C_64^(-1) = (-4,3,-2,4/3).
```

They are not integral. A finite projective resolution would express this
simple's dimension vector as an integral alternating sum of projective
rows, which is impossible. The simple, its containing syzygy, and the
original module therefore have infinite projective dimension. The output
records the full endomorphism matrices. This conclusion does not rely on
resolution growth or on equality of dimension vectors being an isomorphism.

## All proper vertex corners of A_(4,1)

The verifier also screens all 254 nonempty proper vertex subsets of the
eight-vertex 257-dimensional window. For each corner, let G be the directed
base Cartan matrix, K the return-bimodule Cartan matrix, and D=G^(-1)K.
For a module inflated from the base, finite pd requires its dimension row
to be killed by a sufficiently high power of D. This follows from the graded
Euler test with the return ideal assigned degree one and the base degree
zero: the Cartan matrix is G+zK and its inverse geometric series must
terminate. The n-th power suffices to test eventual vanishing for an n-vertex
corner, by stabilization of kernels.

The module dimension row is affine in m. The test checks both its slope and
its constant term, separately for the two families. Exactly these four
vertex subsets survive for an unbounded affine family:

```text
{0-},   {3+},   {0-,3+},   {0-,1-,2-,3-}.
```

The first three give directed algebras of dimensions 1,1,7, with global
dimension at most one. The fourth is B_64, where the preceding exact
certificates obstruct the complete positive and negative families.
If a slope fails the test, at most one m can pass; if the slope vanishes
but the constant term fails, none can pass. Thus the other 250 corners
cannot provide an unbounded subsequence from either specified family.

The B_64 certificates alone do not classify every later M_m, an unbounded
tail on B_64, further summands, or unrelated module families. They exclude
the complete transported families and isolate the remaining scope.

## Finite-pd samples on B_48

The 48-dimensional corner has six checked modules with the following
projective dimensions. The verifier constructs complete minimal resolutions,
checking that every preceding syzygy is nonprojective and the final one is
projective.

| Family | m=0 | m=1 | m=2 |
| --- | ---: | ---: | ---: |
| M_m^+ e_- | 5 | 5 | 5 |
| M_m^- e_- | 4 | 5 | 5 |

The five-level corner dimension vectors are the four-entry vectors displayed
above with an initial zero. These computations establish findim B_48>=5.
They do not establish its exact finitistic dimension, finite global dimension,
or an all-m projective-dimension formula. In particular, the samples do not
give unboundedness.

## Presentation certificates and canonical implications

The corner construction starts from the ambient canonical path basis whose
endpoints lie in the selected vertices. Its positive-degree part is the
radical. QPA computes the span of all products and its cokernel, selecting
arrow representatives modulo radical squared. A breadth-first span calculation
with QPA images and preimages builds a basis of words in those arrows and
relations expressing subsequent products. Every emitted relation is checked
in the ambient algebra. The resulting quotient has the exact corner dimension
and Cartan matrix; the basis words span the ambient corner. These facts
certify the presentation and its embedding. All relations have path length
at least two in the chosen generators.

The [manifest](../../../results/openai-homological-counterexample-audit/cherednik-spherical-corners.md)
gives the deterministic command and local output. The ordinary smaller-base
route now has explicit 64- and 48-dimensional algebras and module certificates.
The 64-dimensional case fails the proposed complete family; the
48-dimensional case has finite-pd samples without an unboundedness proof.
The best established FDC counterexample dimension remains 336.
