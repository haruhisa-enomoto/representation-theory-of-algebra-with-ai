# Rank-two sandwich orientation and singular-corner boundary

Date: 2026-07-24T05:04:30+09:00
Agent: codex

## Outcome

Let `A` be a split basic finite-dimensional algebra with two simples.  Its
Cartan determinant is the Euler characteristic of either of two canonical
two-term complexes built directly from multiplication.  This gives an exact
multiplication-level form of the unresolved sign and two unbounded
determinant-positive subclasses over every field:

1. the two Peirce modules pointing the same way are cyclic over their source
   corners (or, symmetrically, over their target corners); or
2. any one of the four one-sided Peirce modules has finite projective
   dimension over its adjacent diagonal corner.

Neither statement proves the full two-simple case.  Happel's actual
global-dimension-three algebra shows that the multiplication maps need not be
injective.  The natural singularity-category repair also stops sharply:
Peirce tensor functors descend only inside the second positive subclass,
finite global dimension need not make the two corner singularity categories
equivalent, and shift parity can collapse even when they are equivalent.

Throughout, write

```text
A = [[R,M],
     [N,S]],

R=e_1Ae_1,   M=e_1Ae_2,
N=e_2Ae_1,   S=e_2Ae_2,

a=dim R,     b=dim M,
c=dim N,     d=dim S,

C(A)=[[a,b],[c,d]],     delta=det C(A)=ad-bc.
```

The diagonal algebras `R,S` are split local with residue field `k`, and all
four modules in the off-diagonal corners lie in the radical.

## The two sandwich complexes

Define

```text
Theta_S:N tensor_k M -> Hom_k(R,S),
Theta_S(sum_i n_i tensor m_i)(r)=sum_i n_i r m_i,

Theta_R:M tensor_k N -> Hom_k(S,R),
Theta_R(sum_i m_i tensor n_i)(s)=sum_i m_i s n_i.
```

Place the tensor source in odd degree and the Hom target in even degree.
Dimension counting gives the exact identities

```text
chi(Theta_S)
 =dim coker Theta_S-dim ker Theta_S
 =ad-bc
 =delta,

chi(Theta_R)=delta.                                      (1)
```

Associativity is the only input in the differentials.  Since both outer
factors are radical,

```text
im Theta_S <= Hom_k(R,rad S),
im Theta_R <= Hom_k(S,rad R).
```

Put

```text
kappa_S=dim ker Theta_S,
epsilon_S=a(d-1)-rank Theta_S,

kappa_R=dim ker Theta_R,
epsilon_R=d(a-1)-rank Theta_R.
```

Both `epsilon` terms are nonnegative, and

```text
dim coker Theta_S=a+epsilon_S,
dim coker Theta_R=d+epsilon_R.
```

Thus

```text
delta=a+epsilon_S-kappa_S
     =d+epsilon_R-kappa_R.                              (2)
```

If `A` has finite global dimension, its Cartan matrix is unimodular.
Consequently (2) becomes the exact dichotomy

```text
delta=+1:
  kappa_S=a-1+epsilon_S,
  kappa_R=d-1+epsilon_R;

delta=-1:
  kappa_S=a+1+epsilon_S,
  kappa_R=d+1+epsilon_R.                                (3)
```

A negative realization would therefore have two excess sandwich-kernel
dimensions at both corners.  The inequality

```text
kappa_S<=a-1+epsilon_S
```

is equivalent to `delta>0`; it is a useful concrete target, but not an
independent proof.

## Happel's algebra refutes sandwich injectivity

Use left-to-right path multiplication for

```text
1 --a_1,a_2--> 2 --b--> 1,

a_1b=0=ba_2.
```

With

```text
x=a_2b,   y=ba_1,   z=a_2ba_1,
```

the Peirce spaces are

```text
R=<e_1,x>,          S=<e_2,y>,
M=<a_1,a_2,z>,      N=<b>.
```

For `Theta_S`, the only nonzero basis value is

```text
Theta_S(b tensor a_1)(e_1)=y.
```

Hence

```text
rank Theta_S=1,
dim ker Theta_S=2,
epsilon_S=1,
dim coker Theta_S=3.
```

The opposite sandwich map has the same ranks.  Happel proves that this
algebra has global dimension three, while (1) gives the correctly oriented
difference `3-2=1`.  Thus finite global dimension does not make either
sandwich map injective.  Any functorial injection from its kernel to its
cokernel would additionally have to leave a nonzero residue-functional class
outside its image; an arbitrary injection would not orient (1).

The source for Happel's family and its global dimensions is
`references/derived/text/happel-two-simple-fibonacci-1991.txt`, lines
100--135 and 194--236.

## Positive subclass I: cyclic Peirce pairs

### Theorem

Let `A` be split basic with two simples and finite global dimension over any
field.  If either

```text
_R M and _S N are cyclic
```

or

```text
M_S and N_R are cyclic,
```

then

```text
det C(A)=1.
```

### Proof

In the first case, the two cyclic modules are quotients of their regular
modules, so

```text
b<=a,     c<=d.
```

Therefore `bc<=ad` and `det C(A)>=0`.  Finite global dimension gives
`det C(A)=+-1`, so the determinant is `+1`.  In the second case one instead
has

```text
b<=d,     c<=a,
```

and the same conclusion follows.  No dimension or Loewy-length bound is
used.

The formal negative matrix

```text
[[2,3],
 [3,4]]
```

evades both alternatives, so the theorem does not dispose of the campaign's
mandatory formal stress model.

## Positive subclass II: one perfect Peirce module

### Local lemma

Let `T` be a finite-dimensional split local algebra.  If its residue simple
`k` has finite projective dimension, then `T=k`.

Indeed, composition-series induction shows that every finite `T`-module then
has finite projective dimension, so `T` has finite global dimension.  Its
one-by-one Cartan matrix is `[dim_k T]`.  Unimodularity and positivity force
`dim_k T=1`.

### Theorem

Let `A` be split basic with two simples and finite global dimension.  If any
one of

```text
_R M,   M_S,   _S N,   N_R
```

has finite projective dimension over the indicated corner, then

```text
det C(A)=1.
```

### Proof

It suffices to treat `_R M`; the other left-sided case is symmetric and the
right-sided cases follow by passing to `A^op`.

Take a finite projective `A`-resolution of the left simple `S_1`.  Applying
the exact functor `e_1(-)` gives a bounded exact `R`-complex resolving the
residue simple

```text
e_1S_1=k.
```

Every term is a finite direct sum of

```text
e_1Ae_1=R,       e_1Ae_2=M.
```

If `_R M` has finite projective dimension, all terms are perfect over `R`.
The residue simple is therefore perfect, and the local lemma gives `R=k`,
so `a=1`.

On the other hand, an assumed determinant-negative two-simple algebra of
finite global dimension has `a,d>=2`.  Here is the short reason.  The strong
no-loop theorem makes its quiver loopless.  The two-vertex quiver is
bipartite, and if `J^4=0`, every admissible relation is path-length
homogeneous; Wilson's positive-grading theorem would then force determinant
one.  Thus `J^4!=0`.  A surviving alternating path of length four contains a
nonzero diagonal length-two subpath at each vertex, so both diagonal corners
have dimension at least two.  This contradicts `a=1`.

Therefore the determinant is not negative, and unimodularity gives
`det C(A)=1`.

The strong no-loop and Wilson inputs, together with the full rank-two
Loewy argument, are recorded in
[`cartan-determinant-counterexample:14`](../../cartan-determinant-counterexample/CLAIMS.md#14-rank-two-negative-determinant-forces-long-left-and-right-simple-resolutions).

## Why singular-corner transfer does not finish the proof

For a finite-dimensional `S-R`-bimodule `X`, the ordinary derived tensor

```text
X tensor_R^L - : D^b(mod R) -> D^b(mod S)
```

is defined on all bounded complexes exactly when `X_R` has finite projective
dimension.  It sends `Perf(R)` into `Perf(S)` exactly when `_S X` is
perfect.  The first assertion follows by testing the finitely many simple
`R`-modules; the second follows by testing the perfect generator `R`.

Consequently the raw Peirce functors descend precisely under

```text
N tensor_R^L - : D_sg(R)->D_sg(S)
  iff pd(N_R),pd(_S N)<infinity,

M tensor_S^L - : D_sg(S)->D_sg(R)
  iff pd(M_S),pd(_R M)<infinity.                         (4)
```

Each condition in (4) already lies in the positive subclass just proved.
Thus a hypothetical negative case does not merely fail to supply a
singular equivalence: neither raw tensor functor is defined on the bounded
singularity categories.

Multiplication gives the expected unit/counit defects

```text
M tensor_S^L N -> R,
N tensor_R^L M -> S.
```

Their cones would implement inverse singular equivalences if they acted
trivially in the two singularity categories.  Actual examples show that
finite global dimension supplies no such theorem.

### Happel `A_4`: no abstract corner equivalence

For a split local algebra `T` of dimension `t`,

```text
K_0(D_sg(T))=Z/tZ,
```

because the Cartan map sends the regular-module generator to `t` times the
simple generator.  Happel's fourth algebra has

```text
C(A_4)=[[5,3],
        [3,2]],

gldim A_4=4.
```

Its two corner singularity categories have Grothendieck groups `Z/5` and
`Z/2`, so they are not even abstractly triangle-equivalent.

### Happel `A_3`: unbounded cones and lost parity

For the global-dimension-three algebra above,

```text
R=k[x]/(x^2),        S=k[y]/(y^2),

_R M=R direct-sum k,     M_S=S direct-sum k,
_S N=k,                  N_R=k.
```

The residue field over the dual numbers has the one-periodic resolution

```text
... --x--> R --x--> R --x--> R -> k ->0.
```

Therefore

```text
Tor_i^S(M,N)=k,
Tor_i^R(N,M)=k                         for every i>=1.
```

Both derived multiplication cones have unbounded nonzero homology and are
not perfect.  Moreover `D_sg(k[x]/(x^2))` is one-periodic, so even and odd
singular-equivalence levels are indistinguishable.

### Negative infinite-global-dimension stress test

Take `R=S=k`, `dim M=1`, `dim N=2`, and zero mixed products.  Then

```text
C=[[1,1],
   [2,1]],

det C=-1.
```

All Peirce modules and multiplication cones are perfect, while both corner
singularity categories vanish.  Hence the pair gives a singular equivalence
of every level.  The ambient algebra nevertheless has infinite global
dimension because its radical-square-zero two-cycle makes the simple
syzygies alternate forever.  Existence or level parity of a corner
singular equivalence therefore cannot encode the Cartan sign.

The standard definition and one-sided projectivity hypotheses for a
singular equivalence of Morita type with level are at
`references/items/arxiv/2007.06895v3/source/Chen-Li-Wang-2021.tex`, lines
510--552.

## Exact remaining rank-two target

Equations (1)--(3) reduce the sign to the orientation of an explicit
multiplication complex, but the missing inequality

```text
dim ker Theta_S<=dim coker Theta_S-1
```

is equivalent-strength to positivity.  A viable rank-two proof must use
how excess sandwich-kernel classes propagate through the finite ambient
resolutions.  It cannot replace that propagation by injectivity, ordinary
corner `K_0`, perfect Peirce transfer, existence of a corner singular
equivalence, or parity of its level.

## Canonical implications

- Claim 21 records the sandwich identities and the two unbounded positive
  subclasses.
- The full two-simple Cartan determinant conjecture remains open.
- Ordinary singular-corner transfer is removed from the live opportunity
  list unless it is enhanced by distinguished ambient data before quotienting
  by perfect complexes.
