# Determinant-line and stable-Lie orientation boundaries

Date: 2026-07-24T04:14:58+09:00
Agent: codex, incorporating attacks by internal agents
`cobar_determinant_invertibility` and
`stable_lie_determinant_orientation`

## Status

The Cartan determinant conjecture is not proved here.  A finite
rank-graded determinant line stores the nonsquared Cartan sign, but giving
it a unit, counit, or vacuum contraction is exactly equivalent to orienting
that sign.

Stable relative Lie homology supplies a genuine vacuum theorem in
characteristic zero.  It does not supply the missing finite determinant
contraction: stable contraction diagrams preserve cyclic-component number,
while the first unstable relations that join components simultaneously
identify the two determinant parities.  Happel's algebra gives an exact
finite calculation of this dichotomy.

## 1. The normalized generator determinant line

Let `S=k^r` and let `V` be a finite-dimensional graded `S`-bimodule.  Define
the matrix of super-vector spaces

```text
W(V)_(ij)=delta_(ij) k direct-sum Pi V_(ij),
```

where `Pi` reverses cohomological parity.  Its superdimension matrix is

```text
sdim W(V)=I-chi(V).
```

Form the signed permutation space

```text
Y_V=
 direct_sum_(sigma in S_r)
   Pi^(epsilon(sigma)) tensor_i W(V)_(i,sigma(i)).
```

The identity choices in the diagonal `k` summands give a distinguished even
vacuum `u_V`.  The permutation expansion gives

```text
sdim Y_V=det(I-chi(V)).                              (1.1)
```

For a finite super-vector space `Y=Y_even direct-sum Y_odd`, retain the
integer Euler degree in its determinant line:

```text
Det^Z(Y)
 =(det Y_even tensor (det Y_odd)^dual,
   dim Y_even-dim Y_odd).
```

The normalized generator line

```text
L_gen(V)
 =Det^Z(Y_V) tensor Det^Z(k u_V)^(-1)                (1.2)
```

is tensor-invertible and has degree

```text
deg L_gen(V)=det(I-chi(V))-1.                        (1.3)
```

In the finite-global-dimension minimal-cobar setting the determinant in
(1.3) is `+1` or `-1`.  The two possibilities give degrees zero and minus
two.  A unit from the unshifted tensor unit, or a counit to it, can exist
only in degree zero.  Thus constructing such structure on (1.2) would prove
the conjecture without squaring the sign, but its existence is already
equivalent to the desired orientation.

The equivalent finite linear-algebra target is equally sharp.  For a finite
super-vector space `Y` with a chosen even vector `u` and
`sdim Y in {+1,-1}`, the following are equivalent:

1. `sdim Y=+1`;
2. `Det^Z(Y) tensor Det^Z(ku)^(-1)` has degree zero;
3. the normalized line admits a unit or counit;
4. there is an odd square-zero map `kappa:Y->Y` with
   `H(Y,kappa)=ku`.

Indeed, if `Y_even=ku direct-sum U` and `sdim Y=1`, choose an isomorphism
`Y_odd -> U` and use it as `kappa`; the converse is Euler--Poincare.
The new content required from the cobar is therefore a canonical,
functorial version of this contraction, not its unstructured existence.

For the determinant-negative formal model in claim 12, the generator space
has parity dimensions `104|105`; (1.2) has degree `-2`, and the required
contraction is impossible.  The construction correctly stores the
obstruction but cannot remove it because it has not used finite cobar
homology.

There is an endpoint version formed from

```text
X_A=
 direct_sum_(sigma in S_r)
   Pi^(epsilon(sigma)) tensor_i e_i A e_(sigma(i)).
```

Its superdimension is `det C(A)` and its normalized determinant line has
degree `det C(A)-1`.  This is the homology-level form of the standard
two-sided determinant complex in claim 17.  It is defined only when `A` is
finite-dimensional and is again equivalent-strength.

## 2. The stable relative Lie vacuum

Now assume characteristic zero, let `A` be split basic, put `S=A/J=k^r`,
and let `C^lambda(A,J)` be the relative cyclic chain complex.  The stable
Loday--Quillen contraction diagrams identify the relative invariant
Chevalley--Eilenberg factor with

```text
F_rel(A,J)=Sym(C^lambda(A,J)[1]).                    (2.1)
```

One-cycle diagrams are the primitive cyclic chains, and disjoint union of
cycles is the differential graded Hopf product.  Symmetric powers preserve
quasi-isomorphisms in characteristic zero.  Hence

```text
HC_*(A,J)=0
  implies H(F_rel(A,J))=k,                           (2.2)
```

concentrated at the vacuum.  Finite global dimension supplies the relative
cyclic vanishing used in (2.2).

This is an exact vacuum theorem, but the full stable Fock complex has
unbounded repeated-vertex words and no Euler characteristic at tensor
weight one.  The finite squarefree determinant sector is a subcomplex, not
a homological summand.

The obstruction can be stated invariantly.  In stable tensor degree `m`,
contraction diagrams are indexed independently by permutations in `S_m`.
Their cycles are the Fock components, and the Chevalley--Eilenberg
differential preserves the number of cycles.  Thus it cannot provide a
cut-and-join differential on the finite determinant sector.

At matrix rank `N`, the first unstable degree is `m=N+1`.  The kernel of
the contraction-diagram map is generated there by the antisymmetrizer

```text
sum_(sigma in S_m) sgn(sigma) sigma=0.               (2.3)
```

If determinant parity is written as

```text
q(sigma)=m-number_of_cycles(sigma) mod 2,
```

then (2.3) mixes the two values of `q`.  Unstable trace identities can join
cyclic components only after the nonsquared determinant grading has ceased
to descend.

## 3. Exact Happel test

Write Happel's algebra using left-to-right paths as

```text
alpha1,alpha2:1->2,       beta:2->1,
beta alpha1=0,            alpha2 beta=0.
```

In its radical put

```text
x=beta alpha2,
y=alpha1 beta,
z=alpha1 beta alpha2.
```

The finite squarefree relative cyclic determinant complex has

```text
even: 1,x,y,xy,
odd:  c1=(beta,alpha1), c2=(beta,alpha2), c3=(beta,z),

b(c1)=+-y,      b(c2)=+-x,      b(c3)=0.
```

Its homology is therefore

```text
H_even=k{1,xy},       H_odd=k{c3}.                   (3.1)
```

The full stable Fock differential kills the two residual classes through
repeated-vertex chains, separately and without changing component number:

```text
b(beta,alpha1,x)=+-c3,
b(c2*y)=+-xy.                                        (3.2)
```

At rank one the first unstable trace identity instead creates

```text
d(alpha1 wedge beta wedge x)=xy-beta wedge z,
d(alpha2 wedge beta wedge y)=xy+beta wedge z.        (3.3)
```

The term `xy` is in the even two-component determinant sector, while
`beta wedge z` is in the odd one-component sector.  Thus (3.3) kills the
pair in (3.1) precisely by mixing the two determinant parities.

The complete rank-one relative Chevalley--Eilenberg calculation has

```text
chain dimensions:    1,2,4,6,3,
differential ranks:  0,0,2,2,2,
homology dimensions: 1,0,0,2,1.
```

Its Euler characteristic is zero, not the Cartan determinant one.  The
exact calculation is reproduced by

```text
uv run python \
  .research-scratch/cartan-determinant-proof/\
  stable-lie-determinant-orientation/verify_happel_relative_ce.py
```

The determinant-negative formal model passes the opposite stress test:
all positive products and higher products vanish, so its cyclic and stable
Lie differentials vanish and (2.2) fails completely.  Its completed cobar
has infinite-dimensional degree-zero homology, exactly as required.

## Canonical implications

- The normalized rank-graded determinant line retains the Cartan sign
  without squaring, but a unit, counit, or vacuum contraction on it is
  equivalent to the conjecture.
- Stable relative Lie homology has vacuum homology when relative cyclic
  homology vanishes, but only in the full repeated-word Fock complex.
- Stable diagrams preserve cyclic-component number; the first unstable
  relations that change it simultaneously destroy determinant parity.
- A successful finite determinant object needs a new component-changing
  operation that is neither the stable cyclic differential nor an unstable
  trace identity.
