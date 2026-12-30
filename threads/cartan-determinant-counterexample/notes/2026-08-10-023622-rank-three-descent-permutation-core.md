# Rank-three descent removes the forced negative self-Euler obstruction

Date: 2026-08-10T02:36:22+09:00

Agent: codex

## Status

The matrix statements and the rank-two obstruction below are proved/agent.
They produce a sharper rank-three realization target, not a counterexample.
No finite-global-dimension algebra realizing the target with the required
involution is yet known.

## 1. A forced rank-two self-Euler defect

Use the quadratic descent setup of Claim 65.  Thus

```text
C = [P Q; Q P],       F=P+Q,       D=P-Q,
```

and a counterexample target has

```text
det(F)=det(D)=-1.
```

Suppose the fixed algebra has rank two, so `P,Q,F,D` are two-by-two.
Write

```text
F=[f_11 f_12; f_21 f_22],
D=[d_11 d_12; d_21 d_22].
```

Since both determinants are `-1`,

```text
F^(-1)=[-f_22  f_12; f_21 -f_11],
D^(-1)=[-d_22  d_12; d_21 -d_11].
```

Sector diagonalization gives

```text
C^(-1) = 1/2 [F^(-1)+D^(-1)  F^(-1)-D^(-1);
               F^(-1)-D^(-1)  F^(-1)+D^(-1)].
```

Because `P=(F+D)/2`, the diagonal of the first block is therefore

```text
(-p_22,-p_11).
```

The same pair occurs on the conjugate block.  Transposition does not change
the diagonal, so the required Euler matrix `E=C^(-T)` satisfies

```text
E_11=E_33=-p_22,
E_22=E_44=-p_11
```

after the corresponding four-vertex ordering.  In particular every diagonal
entry is at most `-1`, since each `p_ii` is the diagonal Cartan multiplicity of
an indecomposable projective and is at least one.

Thus every rank-two quadratic-descent target forces negative self-Euler
characteristic at all four split simples.  If a split cover had finite global
dimension, it would have no loops, so `Ext^1(S_i,S_i)=0`; the negative diagonal
would have to be supplied by a strict surplus of higher odd self-extensions.
This does not prove nonexistence, but it explains why the rank-two descent
families naturally develop higher syzygy recurrence.  The defect is forced by
the two-by-two adjugate identity, not by the particular presentations searched.

## 2. A rank-three target with positive self-Euler diagonal

At fixed rank three the adjugate constraint disappears.  Set

```text
F = [1 2 2]       D = [1  0  0]
    [2 1 2]           [0  1  0]
    [2 2 3],          [0  0 -1].
```

Both matrices have determinant `-1`.  Their half-sum and half-difference are

```text
P = [1 1 1]       Q = [0 1 1]
    [1 1 1]           [1 0 1]
    [1 1 1],          [1 1 2].
```

Hence the six-by-six split target is

```text
C = [1 1 1 0 1 1]
    [1 1 1 1 0 1]
    [1 1 1 1 1 2]
    [0 1 1 1 1 1]
    [1 0 1 1 1 1]
    [1 1 2 1 1 1].
```

It has total dimension 34, determinant one, and is invariant under

```text
q=(0 3)(1 4)(2 5).
```

Its required Euler matrix is

```text
E=C^(-T)
 = [ 1  1 -1  0  1 -1]
   [ 1  1 -1  1  0 -1]
   [-1 -1  1 -1 -1  2]
   [ 0  1 -1  1  1 -1]
   [ 1  0 -1  1  1 -1]
   [-1 -1  2 -1 -1  1].
```

In particular every self-Euler value is `+1`.  The target therefore avoids
the universal rank-two self-extension pressure while retaining

```text
det C=1,       det F=det D=-1.
```

The cover has six split simples and the descended algebra would have three
nonsplit simples.  This is the present preferred descent rank.

## 3. The sign is a duplicated odd permutation

The target has a useful exact factorization.  Define

```text
Pi = [0 0 0 0 0 1]
     [0 1 0 0 0 0]
     [0 0 0 1 0 0]
     [0 0 1 0 0 0]
     [0 0 0 0 1 0]
     [1 0 0 0 0 0]
```

and

```text
U = [1 0 0 0 1 0]
    [0 1 0 0 0 1]
    [1 0 1 0 1 0]
    [0 1 0 1 0 0]
    [0 0 1 0 1 0]
    [0 1 0 1 0 1].
```

Direct multiplication gives

```text
C=U Pi U^T.                                           (1)
```

Both `Pi` and `U` commute with `q`.  In three-by-three sector notation,

```text
U=[A B;B A],

A=[1 0 0;0 1 0;1 0 1],
B=[0 1 0;0 0 1;0 1 0],

det(A+B)=det(A-B)=1.
```

The invariant and anti-invariant sectors of `Pi` are

```text
Pi_+ = [0 0  1]       Pi_- = [ 0 0 -1]
       [0 1  0]              [ 0 1  0]
       [1 0  0],             [-1 0  0],
```

and both have determinant `-1`.  Equation (1) consequently becomes

```text
F=(A+B) Pi_+ (A+B)^T,
D=(A-B) Pi_- (A-B)^T.
```

Thus the two negative signs are carried entirely by the same odd
three-dimensional permutation, duplicated upstairs so that
`det(Pi)=+1`.  The positive unimodular matrix `U` is a product of six
elementary shears arranged in three `q`-pairs.  This is the exact algebraic
shape one would expect from Green-type extensions surrounding a terminal
permutation or Nakayama-syzygy core.

The qualification is essential: `Pi` itself is not a Cartan matrix of a
basic algebra, since four diagonal entries vanish.  A successful construction
must realize this permutation homologically---for example as a terminal
syzygy/Nakayama permutation inside a finite-global-dimension compiler---rather
than treating it as a semisimple Cartan matrix.  It must also make the
involution genuinely non-gradable, by Claim 65.

## 4. Construction consequence

The next theoretical problem is now finite and structural:

1. construct a six-simple, `q`-equivariant finite-global-dimension algebra
   whose terminal homological permutation is `Pi`;
2. surround that core by the three `q`-paired elementary modifications encoded
   by `U`, while proving that finite global dimension and the free involution
   survive; and
3. verify that its ordinary Cartan matrix is (1), after which quadratic
   descent immediately gives the rank-three determinant-`-1` algebra.

Even Green algebras and higher-Auslander/Nakayama-permutation constructions
are the relevant model classes because finite global dimension is theoretical
there.  A useful computation should now test this one six-simple lattice and
its permutation-compatible compilers, rather than resume an unstructured
infinite rank-two presentation search.

## Canonical implications

- Rank two is intrinsically homologically hostile for quadratic descent:
  negative self-Euler values at all split simples are forced by the sector
  determinants.
- Fixed rank three admits a smaller, six-simple split target with positive
  self-Euler diagonal and the required two negative sectors.
- Its sign defect is exactly a duplicated odd permutation conjugated by a
  `q`-equivariant positive unimodular matrix.
- The live theory target is a non-gradable finite-global-dimension compiler
  for that terminal permutation, not another unrestricted rank-two hunt.
