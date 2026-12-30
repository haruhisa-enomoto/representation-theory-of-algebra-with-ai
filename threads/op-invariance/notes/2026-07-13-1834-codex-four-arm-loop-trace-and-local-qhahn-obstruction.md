Date: 2026-07-13 18:34 JST
Agent: codex
Type: correction

# The exact four-arm loop trace and an obstruction to naive local q-Hahn diagonalization

## 0. Outcome

The valued-nerve factor in the four-arm conjecture has an intrinsic and
exact meaning: it is the clique/separator normalization of the four ORT
line partition functions around the square.  Consequently the normalized
profile is exactly a cycle graphical-model trace of four normalized
parabolic push-forward kernels.  The matrix order and all normalization
constants are written explicitly below.

There is also a decisive scope correction.  The most direct way to invoke
a q-Hahn canonical-correlation theorem does **not** work.  Already at
`q=1` with all arms zero, one mixed corner has squared canonical-correlation
spectrum

```text
1       with multiplicity 6,
1/36    with multiplicity 2,
0       with multiplicity 16.                         (0.1)
```

The proposed one-arm factor would instead require
`F_0(1)F_0(1)=1/25` in the first nonconstant two-arm channel.  Thus the
`F_x(k)` factors cannot be read off from the ordinary singular channels of
an individual ORT corner.  They must arise after the four corners and the
six common states have been aggregated, or from a genuinely different
transform.

## 1. Boundary spaces and kernels

Put

```text
x_0=a, x_1=b,       y_0=d, y_1=c.                     (1.1)
```

For a fixed quotient-closed state `gamma` on the common `A_2`, let
`R_i^gamma` and `C_j^gamma` denote the row and column boundary states
restricting to `gamma`.  Write the same symbols for their finite state
spaces.  The four ORT overlap kernels have matrix shapes

```text
K_ij^gamma : R_i^gamma x C_j^gamma.                    (1.2)
```

Thus rows of `K_ij` are row-boundary states and columns are column-boundary
states.  Its entry is

```text
K_ij^gamma(r,c)
 = sum_T q^(|T-(r union c)|),                           (1.3)
```

where `T` runs over full-line states restricting to `(r,c)`.  Define the
diagonal boundary-weight matrices

```text
D_Ri^gamma(r,r)=q^(|r|-|gamma|),
D_Cj^gamma(c,c)=q^(|c|-|gamma|).                        (1.4)
```

The type-`A` ORT partition functions are

```text
r_i=[x_i+4]!,       c_j=[y_j+4]!,
z_ij=[x_i+y_j+5]!, g=[3]!.                             (1.5)
```

Here `r_i,c_j` are the four boundary-line partition functions, `z_ij` are
the four full-line partition functions, and `g` is the common-`A_2`
partition function.  Therefore the prefactor of the four-arm conjecture is
exactly

```text
P=(product_(i,j) z_ij) g / (r_0 r_1 c_0 c_1).          (1.6)
```

This is the product of clique partition functions divided by the four
boundary separator partition functions, with the common intersection put
back once.

## 2. Exact cycle trace

For each `gamma`, the product

```text
D_R0 K_00 D_C0 (K_10)^T D_R1 K_11 D_C1 (K_01)^T       (2.1)
```

is a square matrix on `R_0^gamma`.  Indeed its successive spaces are

```text
R_0 -> C_0 -> R_1 -> C_1 -> R_0.                       (2.2)
```

Direct expansion of the trace gives the exact ORT contraction

```text
R_Q(A_(a,b,c,d);q)
 = sum_gamma q^|gamma| Tr(
      D_R0 K_00 D_C0 (K_10)^T
      D_R1 K_11 D_C1 (K_01)^T).                        (2.3)
```

To check the grading, a summand indexed by
`(r_0,r_1,c_0,c_1)` receives

```text
q^|gamma| product_X q^(|X|-|gamma|)
 =q^|r_0 union r_1 union c_0 union c_1|,                (2.4)
```

and `(1.3)` supplies exactly the four sets of full-line intervals outside
that boundary union.  Every interval is therefore counted once.

Dividing `(2.3)` by `(1.6)` gives the root-free normalized identity

```text
R_Q/P
 = (r_0 r_1 c_0 c_1)/(g product_(i,j)z_ij)
   sum_gamma q^|gamma| Tr(
      D_R0 K_00 D_C0 (K_10)^T
      D_R1 K_11 D_C1 (K_01)^T).                        (2.5)
```

There is a symmetric operator form.  For positive real `q`, or formally
after adjoining the displayed square roots, set

```text
M_ij^gamma
 =sqrt(r_i c_j)/z_ij
    (D_Ri^gamma)^(1/2) K_ij^gamma (D_Cj^gamma)^(1/2).  (2.6)
```

Then

```text
boxed{
R_Q/P
 =1/g sum_gamma q^|gamma|
   Tr(M_00 (M_10)^T M_11 (M_01)^T).}                   (2.7)
```

The scalar product of the four factors in `(2.6)` is
`r_0 r_1 c_0 c_1/product z_ij`, and the two half-boundary weights at each
vertex of the cycle multiply to the corresponding matrix in `(1.4)`.
Thus `(2.7)` is exactly `(2.5)`, not a spectral ansatz.

## 3. Exact minimal canonical-correlation audit

It remains tempting to regard an individual corner as a parabolic
restriction operator and apply a standard q-Hahn canonical-correlation
theorem.  The following exact `q=1` calculation rules out that direct
identification.

Take `(a,b,c,d)=(0,0,0,0)` and the corner `K_10`.  Both complete boundary
spaces have `24` states.  The kernel is block diagonal over the six common
`A_2` states.  Four blocks have rank one.  For the common state

```text
gamma={ [v], [v,w] },                                   (3.1)
```

one of the two rank-two blocks is, after listing its actual row and column
states,

```text
K = [ 2 2 1 1
      1 1 1 1
      1 1 1 1
      2 2 1 1
      1 1 1 1
      1 1 1 1 ].                                       (3.2)
```

Its row- and column-marginal matrices are

```text
D_r=diag(6,4,4,6,4,4),
D_c=diag(8,8,6,6).                                     (3.3)
```

For the ordinary canonical-correlation matrix

```text
C=D_r^(-1/2) K D_c^(-1/2),                             (3.4)
```

the squared singular values are the eigenvalues of

```text
D_r^(-1) K D_c^(-1) K^T.
```

Substitution of `(3.2)--(3.3)` gives exactly

```text
{1,1/36,0,0,0,0}.                                      (3.5)
```

The full common state gives the other rank-two block and the same
nontrivial value `1/36`; the other four blocks contribute only one `1`
each.  This proves the global spectrum `(0.1)` by a small exact
calculation, without relying on floating-point spectral output.

On the other hand,

```text
F_0(1)=1!/0! * 4!/5! =1/5.                             (3.6)
```

If an individual two-arm canonical-correlation channel carried the
conjectured arm multipliers, its squared singular value would be
`F_0(1)F_0(1)=1/25`, contradicting `(3.5)`.  Even the multiplicity-six
trivial singular value shows that the common `A_2` blocks have not yet
been aggregated into the proposed scalar harmonic channels.

## 4. What remains viable

Equations `(2.5)--(2.7)` give the precise non-naive target.  A successful
q-Hahn, Hecke, or harmonic transform must evaluate the **whole weighted
cycle trace**, including all four orientation types and the sum over the
six common states.  It cannot replace each `K_ij` separately by an
ordinary canonical-correlation spectrum.

Equivalently, after the already proved rank-one collapse of `K_00`, one
may transform the cap--`K_11`--cap scalar from the 18:11 note.  This is
genuinely smaller than simultaneous diagonalization of the four corners,
but identifying that aggregate scalar with the `_8W_7` harmonic trace
remains open.

## Proposed ledger changes

- None without owner instruction.
- Preserve `(2.5)--(2.7)` as an exact operator formulation of the
  normalized four-arm ORT square.
- Do not claim that a standard local q-Hahn/canonical-correlation theorem
  yields the factors `F_x(k)`: the exact `1/36` versus `1/25` test in
  `(3.5)--(3.6)` disproves that naive route.
- Keep aggregate cycle/cap transforms open.
