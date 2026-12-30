# Selected triple generation and optimal prefix flags

Date: 2026-08-18T13:37:01+09:00

Agent: codex; the two-sided top-generation argument, flag counterexample,
optimal-prefix reduction, and monomial synthesis were supplied by internal
agent `minimal_cobar`, independently audited by internal agent
`sign_termination` and lead codex

## Status

The selected triple-generation theorem, the fixed-model optimal-prefix
reduction, the explicit flag-dependence example, and the monomial
maximal-prefix theorem below are proved/agent.  The monomial proof uses the
proved/literature Anick-chain basis and product formulas of Tamaroff and the
left/right associated-path identity of Bardzell.  The Cartan determinant
conjecture remains open.

## 1. Claim 44 gives selected triple generation

Retain the rank-two setting and notation of Claim 44.  The two terminal
stars give an exact sequence

```text
W --(rho,lambda)--> U direct_sum V --(L-R)--> T -> 0,       (1)
```

where `T=e_aE^De_d` is the unique nonzero top Ext corner.  Claim 43 says
that the two top product maps

```text
L:U->T,                         R:V->T                     (2)
```

are separately surjective.  Define the selected triple-product map

```text
tau=L rho=R lambda:W->T.                                 (3)
```

The equality in (3), with the fixed Koszul signs absorbed into one of the
coordinates, is exactly `(L-R)(rho,lambda)=0`.

The map `tau` is surjective.  Given `t in T`, choose `u in U` and `v in V`
with `L(u)=t=R(v)`.  Then `(u,v)` belongs to `ker(L-R)`, so exactness of
(1) supplies `z in W` with

```text
rho(z)=u,                         lambda(z)=v.
```

Consequently `tau(z)=t`.  In terms of the actual terminal twists, every
term of `tau` is an ordinary Yoneda triple product

```text
m_2(alpha_p,m_2(z_(p,l),beta_l))
 =m_2(m_2(alpha_p,z_(p,l)),beta_l).
```

A possible direct `m_3` root component in the two-sided twisted tensor has
no edge projection and does not affect this argument.  Thus, over every
field,

```text
E^D=E^1 E^(D-2) E^1,
B_D<=B_1 B_(D-2) B_1                              (entrywise).   (4)
```

This uses only the selected terminal coefficients.  It does not assume that
they span the full degree-one corners; Happel's algebra shows that such a
spanning assertion is false.

### Global dimension four

Suppose `D=4` and `det C(A)=-1`.  The rank-two terminal-projective theorem
puts `E^4` in one off-diagonal corner.  Strong no-loop makes both outer
factors in (4) off-diagonal, so the middle factor must occupy the opposite
off-diagonal corner:

```text
e_aE^4e_d!=0, a!=d  =>  e_dE^2e_a!=0.                    (5)
```

In particular, the determinant-negative branch is impossible for a
homogeneous quadratic presentation.  A loopless two-vertex quiver has only
diagonal length-two paths, so its quadratic minimal relations, and hence
`E^2`, are diagonal; then `B_1B_2B_1` is diagonal, contrary to (4) and the
off-diagonal top.

More generally, (5) says that any rank-two determinant-negative algebra of
global dimension four, presented as `A=kQ/I`, must have a nonzero
off-diagonal class in `I/(JI+IJ)`.  It is represented by a relation all of
whose path terms have odd length at least three.  This is a necessary
condition, not yet a contradiction.

## 2. The next obstruction is flag-dependent

Claim 44 stops one degree lower at

```text
H^(D-2)(Q) ~= H^D(R^- twisted_tensor_E L^-).             (6)
```

The right side is not an invariant of the algebra or even of the two
unflagged resolutions.

Work over an arbitrary field and multiply paths from left to right.  Let
`A` have arrows

```text
a_1,a_2:1->2,                     b_1,b_2:2->1
```

and monomial quadratic relations

```text
a_2b_2,          b_1a_1,          b_1a_2,          b_2a_1.       (7)
```

The allowed-transition graph is acyclic and has unique longest word
`a_1b_2a_2b_1`.  Direct path counting and quadratic duality give

```text
C(A)=[[5,3],[3,2]],                dim A=13,
det C(A)=1,                        gldim(A)=4,                  (8)

B_1=[[0,2],[2,0]],
B_2=[[1,0],[0,3]],
B_3=[[0,1],[1,0]],
B_4=[[0,0],[0,1]].                                      (9)
```

The top dual word is

```text
t=b_1a_2b_2a_1 in e_2E^4e_2.                           (10)
```

In the standard right resolution rooted at vertex `2`, the normal-path
cells are

```text
e_2, b_1, b_2, b_2a_2, b_2a_2b_1,
```

and the left cells are

```text
e_2, a_1, a_2, b_2a_2, a_1b_2a_2.
```

Postpone the incomparable cells `b_1` and `a_1`, and cut before the last
type-`2` cell `b_2a_2`.  The two prefixes are then

```text
R^-=(e_2,b_2),                     L^-=(e_2,a_2).       (11)
```

Their double-prefix top term is `kt`, and its only possible edge products
vanish:

```text
b_2(a_2b_2a_1)=0,                 (b_1a_2b_2)a_2=0.    (12)
```

There are no higher products in this Koszul model.  Hence

```text
H^4(R^- twisted_tensor_E L^-)=k.                       (13)
```

Move `b_1` and `a_1` before their respective cuts.  The new prefixes contain
sources satisfying

```text
b_1(a_2b_2a_1)=t,                 (b_1a_2b_2)a_1=t,    (14)
```

so the same resolutions now have zero double-prefix top cohomology.  Thus
universal vanishing for every flag is refuted by an actual finite-global-
dimension algebra, but the example admits good flags and has positive Cartan
determinant.

## 3. Optimal prefixes for a fixed cell model

Let `P` be the dependency poset of cells in a full right resolution: write
`r<p` when a nonzero twisting entry points from `p` toward `r`, and take
transitive closure.  Let `P_a` be the cells of the unique top-row type `a`.

A cell `x in P_a` can be the last type-`a` cell in a compatible strict flag
if and only if it is maximal in the induced poset `P_a`.  For such an `x`,
the unique largest legal prefix is

```text
P_x^-=P minus upset(x).                                (15)
```

Indeed, every cell above `x` must occur after it, while every cell
incomparable with `x` can occur before it.  The same construction gives
`Q_z^-` on the left.

For fixed `x,z`, enlarging a legal prefix pair to
`P_x^- twisted_tensor_E Q_z^-` adds no degree-`D` target: all added cells
have a non-top type.  It can only add degree-`D-1` boundary sources.
Therefore maximal prefixes minimize the top cohomology, and a fixed pair of
cell models has a good flag pair exactly when at least one finite matrix

```text
Phi_(x,z):(P_x^- twisted_tensor_E Q_z^-)^(D-1)
              ->(P_x^- twisted_tensor_E Q_z^-)^D       (16)
```

has full row rank, with `x,z` ranging over maximal top-type cells.

There is a useful one-sided criterion.  If

```text
(P_x^-)^(D-1)e_d -> (P_x^-)^D e_d                     (17)
```

is surjective, then (16) is surjective for every left maximal cell `z`.
Filter the double prefix by the left cell order.  At every left cell of top
column type, (17) is the diagonal block of the top differential; mixed
higher operations strictly lower the left coordinate.  Block-triangular
back-substitution proves the assertion.

This reduction is invariant only after optimizing over the allowed models,
bases, and maximal cells.  A single prefix group is not an algebra invariant.

## 4. Every canonical monomial maximal prefix is top-exact

Let `A=kQ/(R)` be a finite-dimensional split-basic monomial algebra with two
vertices and finite global dimension `D>=4`.  Put `S=A/J`,

```text
C=Tor_A(S,S),                       E=C^vee.
```

Use the canonical Anick-chain `A_infinity` coalgebra on `C` and its dual
minimal Yoneda `A_infinity` algebra `E`.  Then every maximal right top prefix
in the canonical normal-path `E`-resolution satisfies (17).  Consequently

```text
H^D(P_x^- twisted_tensor_E Q_z^-)=0                  (18)
```

for every pair of maximal right and left top cells `x,z`.

### The canonical normal-path resolution

Tamaroff identifies `Tor_A(S,S)` with the Anick-chain basis and gives the
canonical higher coproducts and, dually, the higher products on `E`.
Because finite global dimension makes `C` finite and `A` is finite
dimensional, dualizing over the field the exact Green--Happel--Zacharia
complex

```text
C twisted_tensor A -> S
```

gives, after the standard cohomological reversal and regrading,

```text
P=(C twisted_tensor A)^vee ~= A^vee tensor_S E -> S^vee~=S.
```

The raw dual is a left `E`-resolution; applying the same construction to
`A^op` and `E^op` gives the displayed right-module convention.  Its cell
space is `A^vee`, so its cells are dual to the normal paths of `A`.  On the
displayed side they have a fixed initial root vertex, a path `r` has cell
type `t(r)`, and a normal extension `r alpha` gives the direct last-arrow
deletion twist

```text
x_(r alpha) -> x_r                  [alpha^vee].       (19)
```

The other differential blocks are the dual higher coproducts, equivalently
the products

```text
m_(l+1)(alpha_1^vee,...,alpha_l^vee,z).               (20)
```

They follow chains of successive prefix deletions.  Hence the dependency
poset is the prefix tree and every prefix downset is an honest twisted
submodule.  The opposite side has a fixed terminal root vertex and uses
first-arrow deletion.  This explicit finite dualization, rather than
Bardzell's bimodule resolution, is the source of the simple `E`-resolution
used here.

### The extension lemma

Let `w` be a top Anick path representing a basis vector of `E^D`, let
`alpha` be its first arrow, and let `r` be a normal path such that
`r alpha` is composable.  Then

```text
r alpha is normal.                                      (21)
```

Suppose not.  Since `r` is normal, a minimal monomial relation `sigma` in
`r alpha` must be a suffix ending in `alpha`.  Bardzell's left/right
associated-path identity, Lemma 3.1, allows us to reverse the
`(D-1)`-chain `w` and its associated presentation.  The reversed relation
`sigma^op` then appends to the terminal relation of `w^op` by a proper
overlap at `alpha^op`.

Let `t` be the unique terminal Anick tail of `w^op`.  It contains no
obstruction.  In the nonoverlapping remainder of `sigma^op`, choose the
shortest appended prefix `u` for which `tu` contains an obstruction.  This
completion lies genuinely beyond the old endpoint.  Retaining the old
`(D-1)`-chain endpoints and adjoining this shortest completion is exactly
the recursive minimality condition for the `D`-chain `w^op u`.  Tamaroff's
quiver chain basis therefore gives

```text
Tor_(D+1)^(A^op)(S,S)!=0.
```

This contradicts

```text
gldim(A^op)=gldim(A)=D.
```

Thus (21) holds.  The indexing is essential: a degree-`D` Ext basis word is
a `(D-1)`-chain, and the appended obstruction produces a `D`-chain and
degree-`D+1` Tor.

### The signed-unitriangular top matrix

Claim 43 gives `E^D=E^1E^(D-1)`.  Tamaroff's chain-concatenation formula is
basiswise: every binary product of chain duals is zero or a signed chain
dual.  Hence, for each top basis word `w`, there is a degree-`D-1` chain `z`
such that

```text
w=+/-m_2(alpha^vee,z),                                (22)
```

and concatenation forces `alpha` to be the first arrow of `w`.

Fix a maximal top-type normal-path cell `x` and a retained top row `r!=x`.
For every basis word `w`, (21) supplies the child cell `r alpha`, and (22)
supplies the degree-`D-1` source coordinate

```text
(r alpha,z).                                          (23)
```

It lies in `P_x^-`.  If `x` prefixed `r alpha`, strong no-loop and rank two
would prevent equality of these opposite-type cells, so `x` would already
prefix `r`.  That would make the retained top cell `r` a strict successor of
the maximal top cell `x`, a contradiction.

The direct component from (23) to row `(r,w)` is the unit `+/-1`.  Any
higher-product component from the same source reaches only a proper-prefix
top row.  Distinct pairs `(r,w)` give distinct sources.  Order the rows by
prefix length and order the selected columns by their parent `r` in the
same order.  The diagonal blocks are signed identity matrices on the top
Anick basis, and every other entry lands in a strictly shorter parent row.
This is a literal square signed-unitriangular submatrix of (17).  It is
invertible over every field, proving (17), and the one-sided criterion proves
(18).

### Literature inputs and locators

- Pedro Tamaroff, *Minimal models for monomial algebras*, arXiv:1804.01435v3:
  Anick prechains, chains, and the minimal monomial simple resolution at
  source lines 696--722; the quiver extension at lines 2006--2012; the
  Green--Happel--Zacharia comparison at lines 2039--2054; and the canonical
  chain-concatenation `A_infinity` products in Theorem `ExtQ`, lines
  2056--2065 (with the general formula at 1959--1968).
- Michael J. Bardzell, *The Alternating Syzygy Behavior of Monomial
  Algebras*, Journal of Algebra 188 (1997), 69--89: the equality of the left
  and right associated-path constructions is Lemma 3.1, verified in the
  page-delimited derivative
  `references/derived/text/bardzell-alternating-syzygy.txt`, lines
  1239--1257, with the statement at lines 1254--1257.

The literature supplies the stated chain bases, products, and left/right
identity.  The extension lemma, the signed-unitriangular synthesis, and its
combination with Claims 43--44 are new agent proofs.

## 5. Exact scope and next obstruction

The results remove two tempting but false formulations:

1. the terminal twists do not generally span all degree-one corners; and
2. the next double-prefix group does not vanish for every compatible flag.

They also establish a substantial positive class: canonical maximal prefixes
are good for every finite-dimensional split-basic two-vertex monomial algebra
of finite global dimension `D>=4`, including nonquadratic examples whose
Yoneda algebras have genuine higher products.  This does not separately prove
Cartan positivity for monomial algebras, which is already known from grading
methods; its value is that it identifies a global mechanism that survives
mixed higher arity.

The universal proof-side target is now one of the following equivalent-in-
purpose, but not yet proved, upgrades:

- find a minimal model, cell basis, and maximal prefix pair for every
  rank-two algebra for which the matrix (16) has full row rank; or
- construct a flag-independent determinant-line invariant from the whole
  bivariate persistence system of double-prefix top groups.

At global dimension four, the first discriminator is sharper: combine such
optimized prefix control with (5) and the required off-diagonal relation
class represented by odd path terms.  A merely local Stasheff exchange
cannot suffice; sparse formal higher products can create through-chain top
entries without moving
them between prefixes, although such a sparse shell does not satisfy all the
global resolution consequences above.

## Canonical implications

- Claim 44 implies the new rank-two identity
  `E^D=E^1E^(D-2)E^1`.
- A determinant-negative rank-two algebra of global dimension four must have
  a nonzero off-diagonal minimal-relation class represented by odd-length
  path terms of length at least three; its homogeneous-quadratic branch is
  closed.
- Individual double-prefix top groups are flag-dependent, so universal
  all-flags vanishing is false.
- Fixed-model flag optimization reduces to finitely many maximal top-cell
  pairs, and every canonical monomial maximal prefix is top-exact.
- The live proof target is optimized model/flag existence or a
  flag-independent persistence orientation, first tested against the
  nonquadratic global-dimension-four branch.
