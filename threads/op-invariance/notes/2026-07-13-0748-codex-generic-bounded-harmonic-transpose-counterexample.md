Date: 2026-07-13 07:48 JST
Agent: codex
Type: counterexample

# The bounded-harmonic transpose polynomial is not a generic matrix invariant

## 0. Outcome

The bounded-harmonic box formulation does **not** admit a transpose theorem
for arbitrary matrices, even after imposing most of the visible linear
properties of an acyclic AR Euler matrix.  There is a four-dimensional
counterexample with

```text
Phi = [1 -1 -1  1],               h=(1,1,1,1),
      [0  1  0 -1]
      [0  0  1  0]
      [0  0  0  1]

alpha=Phi^T h=(1,0,0,1),          beta=Phi h=(0,0,1,1).
```

Thus `Phi` is integral upper unitriangular, `h` is positive integral, and
both wall vectors are `0/1` vectors with two entries equal to one.  Nevertheless
the ceiling-support polynomials of the two box systems are

```text
B_Q(q)=1+2q+2q^2+2q^3+q^4,
B_S(q)=1+q+3q^2+2q^3+q^4.                           (0.1)
```

Consequently no theorem from generic box complementarity, matrix transpose,
or oriented-matroid duality can prove OP using only

```text
Phi upper unitriangular,  h>0,  Phi^T h and Phi h in {0,1}^n. (0.2)
```

What the example violates is exactly the AR boundary identification.  Its
formal positive entry says `tau(3)=0`, but the supports of `alpha,beta` are
not the projective and injective walls of that partial translation.  The
mesh/radical boundary identities, not merely the two displayed Euler
equations, are therefore load-bearing in any global harmonic proof.

## 1. The abstract box systems and their complementary-basis form

For any integral matrix `M`, positive integral ceiling `h`, and

```text
alpha=M^T h,                    beta=M h,
```

define

```text
H_Q(M,h)={delta in [0,h] cap Z^n:
          delta_i<h_i => (M^T delta)_i=0},

H_S(M,h)={epsilon in [0,h] cap Z^n:
          epsilon_i<h_i => (M epsilon)_i=0}.                 (1.1)
```

Put `g=h-delta`, `z=h-epsilon`, and let `D` be their positive support.
Then (1.1) is equivalently

```text
M_D^T g_D=alpha_D,       0<g_D<=h_D,
M_D   z_D=beta_D,        0<z_D<=h_D.                         (1.2)
```

This explains the resemblance to a linear-complementarity or parking
configuration, but also the decisive mismatch.  On the complementary basis
of `[M|-I]`, the S condition retains positivity of only one color of primal
basic variables, while Q retains positivity of only one color of dual
multipliers.  The other primal residuals and reduced costs have no sign
condition.  Ordinary LP/LCP duality therefore does not pair the two families.
The counterexample below shows this is not a technical omission which follows
automatically from upper triangularity or the wall equations.

## 2. Direct verification of the counterexample

Since `h=1`, a below-ceiling coordinate is exactly a zero coordinate.  For
`delta=(d_0,d_1,d_2,d_3)` one has

```text
Phi^T delta=(d_0, -d_0+d_1, -d_0+d_2, d_0-d_1+d_3),          (2.1)
```

and for `epsilon=(e_0,e_1,e_2,e_3)` one has

```text
Phi epsilon=(e_0-e_1-e_2+e_3, e_1-e_3, e_2, e_3).            (2.2)
```

Let `D` denote the set of zero coordinates, i.e. the active/below-ceiling
support.  Applying the implication in (1.1) to (2.1)--(2.2) gives exactly

```text
Q active supports:
  empty, 0, 3, 01, 02, 012, 013, 0123;

S active supports:
  empty, 2, 3, 02, 13, 23, 123, 0123.                        (2.3)
```

Their active-support profiles are respectively

```text
(1,2,2,2,1),                  (1,2,3,1,1).
```

Ceiling support is the complement of `D`, so reversing the second profile
gives (0.1).  This is a literal four-bit verification and uses no experimental
claim.

## 3. The missing AR/TQ boundary data

Read the negative off-diagonal entries of `Phi` as the arrows

```text
0->1,             0->2,             1->3,
```

and its positive off-diagonal entry as the formal translation

```text
tau(3)=0.                                                   (3.1)
```

The mesh incidence at `3` is formally compatible: the predecessor `1->3`
is paired with `0->1`.  However, the projective vertices of this partial
translation should be the vertices outside the domain of `tau`, namely
`{0,1,2}`, while the injective vertices should be those outside its image,
namely `{1,2,3}`.  In contrast,

```text
supp(alpha)={0,3},                 supp(beta)={2,3}.          (3.2)
```

Equivalently, the formal nonprojective mesh at `3` is not dimension-additive:

```text
h_3+h_0-h_1=1,
```

whereas an actual almost-split mesh would give zero.  The projective radical
boundaries at `1` and `2`, and the injective boundary at `1`, also have the
wrong defects.  Hence (3.2) pinpoints the extra hypothesis excluded by this
counterexample:

```text
supp(Phi^T h)=the actual projective wall,
supp(Phi h)=the actual injective wall,                       (3.3)
```

together with the exact mesh/radical realization which makes (3.3) true.
For an AR Euler matrix these facts are automatic; for a generic matrix they
are independent of the weak assertion that both products happen to be
Boolean.

This does not refute a theorem for exact marked translation quivers or for
AR-realizable matrices.  Such a theorem contains the OP difficulty rather
than following from abstract transpose complementarity.

## 4. Relation to parking-function and oriented-matroid reversal results

There is a genuine but narrower published analogy.  Lilla Tothmeresz,
*A geometric proof for the root-independence of the greedoid polynomial of
Eulerian branching greedoids* (arXiv:2204.12419), identifies the greedoid
polynomial of an Eulerian digraph with the `h^*`-polynomial of a root polytope
of a totally unimodular representation, and deduces invariance under reversal
of all edges
(`references/items/arxiv/2204.12419/source/branching_greedoid_elsart.tex`,
lines 74--113 and 520--539).

That theorem does not apply to (1.1).  Its hypotheses supply an Eulerian
digraph, a regular oriented matroid, a fixed root polytope, and a full
greedoid activity statistic.  Here one has one-sided complementary-basis
sign conditions instead.  More decisively, the existing signed-Eulerian
audit `2026-07-12-2357-codex-signed-eulerian-activity-geometry.md` already
shows that actual AR examples have essential negative `tau` edges,
nonregular complementary minors (from D4 onward), and nonconvex accepted
cone support (already A3).  Thus the ordinary parking/root-polytope theorem
cannot be re-labelled as the desired box transpose theorem.

Its proof pattern remains suggestive only in the following precise sense:
one would need a new signed or decorated mesh complex whose two activity
expansions are the Q and S box polynomials.  Constructing that complex and
its packet cancellation is an independent task; asserting its existence is
OP-strength.

## 5. Consequence for the campaign

The bounded-harmonic theorem remains useful because it turns OP into a finite
integer automaton.  This note rules out treating transpose invariance as a
free theorem of that automaton's matrix syntax.  A viable continuation must
use at least one genuinely AR/TQ feature:

1. exact projective/injective wall compatibility with the partial
   translation;
2. mesh pairing and the `tau` subtraction, hence packet rather than
   pointwise cancellation;
3. strict-factor positivity supplied by the categorical realization.

This is consistent with the successful one-branch fan identity: its
symmetry appears only after the exact mesh arms and boundary implications
have been aggregated, and it is invisible at generic matrix level.

## Proposed ledger changes

None.  If the owner later records it, enter (0.1) as a proved abstract
counterexample to generic bounded-harmonic transpose invariance.  Do not
weaken the bounded-harmonic theorem for AR Euler matrices, and do not infer
anything against OP or exact-TQ transpose invariance.
