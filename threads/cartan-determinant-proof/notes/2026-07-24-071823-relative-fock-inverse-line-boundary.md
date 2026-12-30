# Relative Fock inverse-line boundary

Date: 2026-07-24T07:18:23+09:00
Agent: codex; proof attack supplied by internal agent
`one_sided_cyclic_fock`, independently audited by internal agent
`audit_fock_relative`

## Outcome

The full relative Fock vacuum pairs the finite squarefree Cartan
determinant line with its inverse; it does not orient either factor.

Let `Z` be an augmented `Z/2` complex with vacuum `u`, and let
`Y subset Z` be a finite-dimensional augmented subcomplex containing
`u`.  If

```text
H(Z)=k u
```

and `R=Z/Y`, then the connecting map gives

```text
H^q(R) ~= H^(q+1)(Y/k u),                            (1)
chi(R)=1-chi(Y).                                     (2)
```

On graded determinant lines,

```text
Det^Z H(R)
 ~= (Det^Z H(Y) tensor Det^Z(k u)^(-1))^(-1).        (3)
```

For the determinant-regraded relative cyclic Fock complex of a
finite-global-dimension algebra in characteristic zero, the squarefree
subcomplex has Euler characteristic `det C(A)`.  Hence

```text
chi(R)=1-det C(A).                                   (4)
```

Vanishing of this relative index is exactly the Cartan determinant
conjecture.  Acyclicity of `R` is stronger, and is false for Happel's
actual finite-global-dimension algebra.  The full Fock vacuum therefore
does not supply an independent sign constraint.

## The relative triangle

The general statement uses only the vacuum hypothesis.  The augmentation
splittings give

```text
Z=k u direct-sum Z_bar,
Y=k u direct-sum Y_bar.
```

Since `H(Z)=k u`, the reduced complex `Z_bar` is acyclic.  The quotient
fits into

```text
0 -> Y_bar -> Z_bar -> R -> 0.
```

The long exact sequence is therefore the canonical connecting
isomorphism (1), or equivalently

```text
R ~= Y_bar[1]
```

in `D(k)`.  Equations (2) and (3) follow.  This remains valid when `Z`
has infinitely many chain generators, since `H(R)` is identified with the
homology of the finite complex `Y_bar`.

In particular,

```text
R is acyclic  iff  H(Y)=k u.                         (5)
```

Thus a one-sided perturbation that first contracts the repeated sector
assumes the desired squarefree vacuum conclusion in the stronger form
(5).

## Application to the relative cyclic Fock complex

Let `A` be split basic over a characteristic-zero field, put

```text
S=A/J=k^n,
```

and use the normalized ordinary relative cyclic complex
`C^lambda(A,J)`.  Form the graded-commutative Fock complex `Z` using the
determinant regrading: a primitive cyclic word of length `ell` has parity
`ell-1`.  This differs by cyclic-component number from the usual
Chevalley--Eilenberg shift, but the cyclic differential preserves that
number.

Finite global dimension gives relative cyclic vanishing, and symmetric
powers preserve quasi-isomorphisms in characteristic zero.  Consequently

```text
H(Z)=k u.
```

Let `Y` be the span of squarefree collections of vertex-simple cyclic
words, including the vacuum.  Multiplication of adjacent radical letters
deletes an intermediate vertex, so `Y` is a finite subcomplex.  The
partial-permutation expansion gives

```text
chi(Y)=det C(A).
```

Applying the relative triangle proves (4).  Because finite global
dimension already gives `det C(A)=+-1`,

```text
det C(A)=+1  iff chi(R)=0,
det C(A)=-1  iff chi(R)=2.                           (6)
```

This ordinary radical-side Fock model is not being identified with the
Yoneda-side squarefree complex of Claim 13.  The result says that any
full-word cyclic Koszul-duality model with the same vacuum and squarefree
endpoint has the same inverse-line obstruction.

## Happel refutes quotient acyclicity

For Happel's two-simple algebra, use left-to-right paths

```text
alpha1,alpha2:1->2,       beta:2->1,
beta alpha1=0,            alpha2 beta=0,
```

and put

```text
x=beta alpha2,
y=alpha1 beta,
z=alpha1 beta alpha2.
```

Up to transpose,

```text
C=[[2,1],
   [3,2]],
det C=1.
```

The squarefree complex is

```text
Y_even=k{1,x,y,xy},
Y_odd =k{c1,c2,c3},

c1=(beta,alpha1),
c2=(beta,alpha2),
c3=(beta,z),

b(c1)=-y,
b(c2)=x,
b(c3)=0.
```

Therefore

```text
H_even(Y)=k{1,xy},
H_odd(Y) =k{c3}.
```

The full Fock differential kills the two reduced classes by

```text
r_c3=(beta,alpha1,x),       b(r_c3)=-c3,
r_xy=c2*y,                  b(r_xy)=xy.
```

Modulo `Y`, these sources become nonboundary cycles, and (1) gives

```text
H_even(R)=k{[r_c3]},
H_odd(R) =k{[r_xy]}.
```

Thus `chi(R)=0`, as required by `det C=1`, but `R` is not acyclic.  This
example lies inside the exact finite-global-dimension class and rules out
quotient contraction as the missing theorem.

## One-sided perturbation and collision filtrations

After choosing a complement of `Y`, the differential has triangular form

```text
d_Z=
 [a b]
 [0 e].
```

The quotient block satisfies

```text
H(R,e) ~= reduced_H(Y,a)[1].
```

Therefore `e` is contractible exactly when the squarefree complex already
has vacuum homology.  A contraction of the total complex pairs the
repeated quotient classes with the reduced squarefree classes through
`b`; it does not create a new differential internal to `Y`.

Filtering by total repeated-vertex excess gives finite-dimensional
filtration pieces.  This explains where the killing chains occur, but it
does not change the quotient homology.  Any collision spectral sequence
for which a chosen grading or completion supplies strong convergence must
abut to `reduced_H(Y)[1]`.  No unconditional convergence statement for
the unbounded `Z/2` filtration is used.

## Abstract negative Fock stress model

Take two odd primitives `y1,y2` and two even primitives `z1,z2` with

```text
d(z1)=y1,
d(z2)=y2,
d(y1)=d(y2)=0.
```

Give the `y_i` squarefree occurrence vector `(1,1)` and the `z_i`
repeated occurrence vectors `(2,1)` and `(1,2)`.  Then

```text
Z_abs=k[z1,z2] tensor Lambda(y1,y2)
```

has vacuum homology in characteristic zero, while

```text
Y_abs=k{1,y1,y2},
chi(Y_abs)=-1.
```

The squarefree basis is the partial-permutation basis of

```text
C_-=[[1,2],
     [1,1]],
det C_-=-1.
```

This is not an algebra or Yoneda realization.  In a genuine tensor
alphabet, a three-letter closed word with occurrence `(2,1)` or `(1,2)`
requires a diagonal radical letter, which would add a squarefree
singleton.  The model proves only that Fock freeness, vacuum homology,
component preservation, finite collision pieces, and one-sided
perturbation do not by themselves orient the sign.

## Exact remaining burden

The squarefree normalized determinant line

```text
L_Y=Det^Z H(Y) tensor Det^Z(k u)^(-1)
```

has degree `det C(A)-1`, while the quotient line `L_Y^(-1)` has degree
`1-det C(A)`.  Their evaluation is canonical because they are inverse
lines.  It is not a trivialization of either factor.

A successful Fock proof must therefore construct an algebra-dependent,
coordinate-independent homotopy-coherent collision return that orients
one side without importing its inverse.  It must use identities specific
to the actual relative bar complex or to the finite degree-zero
minimal-cobar endpoint.  The ordinary full Fock vacuum, quotient
acyclicity, collision filtration, one-sided HPL, and stable/unstable trace
formalism do not supply that orientation.

## Verification

The exact cyclic signs, Happel homology, endpoint indices, and the abstract
Fock model through auxiliary pair-weight eight were checked by

```text
uv run python \
  .research-scratch/cartan-determinant-proof/\
  one-sided-cyclic-fock/verify_relative_fock_boundary.py
```

The abstract Fock acyclicity in all weights is the elementary
characteristic-zero calculation

```text
H(k[z] tensor Lambda(y), d(z)=y)=k
```

and Kunneth for the two pairs.  The finite run is a sign and matrix sanity
check, not the scope of that proof.

## Canonical implications

- Add Claim 33.
- The full relative Fock vacuum supplies the inverse Cartan line, not an
  independent orientation.
- Repeated-sector acyclicity and one-sided HPL contraction are excluded by
  Happel's actual finite-global-dimension algebra.
- Any surviving cyclic route must construct an algebra-specific
  homotopy-coherent operation that orients one member of the inverse pair.
