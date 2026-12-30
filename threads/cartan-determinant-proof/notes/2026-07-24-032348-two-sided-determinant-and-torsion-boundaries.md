# Two-sided determinant and torsion orientation boundaries

Date: 2026-07-24T03:23:48+09:00
Agent: codex, incorporating bounded attacks by internal agents
`two_sided_determinant_complex` and `whitehead_torsion_orientation`, audited
by `determinant_complex_torsion_audit`

## Status

The Cartan determinant conjecture is not proved here.  The standard finite
two-sided determinant complex has the correct Euler characteristic but
homology carrying the original signed determinant expansion.  Classical
Whitehead torsion forgets exactly the remaining sign, while absolute
integral torsion restates the conjecture.

## 1. The standard two-sided determinant complex

Let `A` be split basic, let `S=A/J` be separable over the base field, and
assume that `A` has finite global dimension.  Put

```text
C_(ij)=dim_k e_i A e_j,
B_d(i,j)=dim_k e_i Tor_d^A(S,S)e_j,
P=sum_d(-1)^dB_d=C^(-1).
```

Happel's bounded minimal bimodule resolution has terms

```text
K_d=A tensor_S Tor_d^A(S,S) tensor_S A.
```

Its corner-dimension matrix is

```text
dim_k(e_i K_d e_j)=C B_d C,                           (1.1)
```

so its entrywise Euler matrix is

```text
chi(K)=C P C=C.                                       (1.2)
```

For a bounded matrix of finite complexes `X=(X_ij)`, form the
parity-shifted permutation complex

```text
Det_bi(X)
 =direct_sum_(sigma in S_n)
    Pi^(epsilon(sigma)) tensor_i X_(i,sigma(i)).
```

Then

```text
chi Det_bi(K)=det(CPC)=det C=det P.                   (1.3)
```

This retains the full two-sided twisting differential.  It still supplies
no homological orientation.  The augmentation `K->A`, cornerwise Kunneth
over the field, and finite direct sums give an isomorphism of
super-vector spaces

```text
H(Det_bi(K))
 ~=direct_sum_(sigma in S_n)
     Pi^(epsilon(sigma)) tensor_i e_i A e_(sigma(i)).
                                                               (1.4)
```

Thus

```text
dim H_even
 =sum_(sigma even) product_i C_(i,sigma(i)),

dim H_odd
 =sum_(sigma odd) product_i C_(i,sigma(i)).            (1.5)
```

Equations (1.4)--(1.5) are the signed Cartan expansion itself, moved into
homology.

For Happel's two-simple global-dimension-three algebra,

```text
C=[[2,1],[3,2]],
P(u)=[[1+u^2,-u],[-(2u+u^3),1+u^2]].
```

Formula (1.5) gives exactly four even and three odd homology dimensions.
This actual algebra rules out universal even concentration of the standard
two-sided determinant complex.

For the determinant-negative formal table in claim 12, the two-sided term
matrices `C B_d C` admit a componentwise finite complex with degree-zero
homology matrix `C=[[2,3],[3,4]]`; its determinant homology has eight even
and nine odd dimensions.  This is a formal stress test, not an algebra
counterexample.  The standard construction using the dual determinant
factor instead squares the determinant and erases the sign.

The exact matrix and parity checks are reproduced by

```text
uv run python \
  .research-scratch/cartan-determinant-proof/\
  two-sided-determinant-complex/verify_models.py
```

## 2. Absolute and classical Whitehead torsion

Let

```text
L_P=direct_sum_i Z[P_i],
L_S=direct_sum_i Z[S_i].
```

The Cartan map `c_A:L_P->L_S` has matrix `C(A)`.  Its two-term cone is an
acyclic based integral complex.  With the normalization for which the cone
of the identity has torsion `+1`, its absolute algebraic torsion is

```text
tau_abs(Cone(c_A))
 =[C(A)] in K_1(Z) ~= {+1,-1},

tau_abs(Cone(c_A))=det C(A).                          (2.1)
```

Indeed,

```text
K_1(Z)=GL_infinity(Z)/E_infinity(Z)
       --det--> {+1,-1}
```

is an isomorphism.  Hence `det C(A)=1` is equivalent to the statement that,
after stabilization, elementary integral basis changes reduce `C(A)` to
the identity, after which the identity summands collapse.  This is an exact
equivalent-strength reformulation, not a proof.

Classical Whitehead torsion makes the further quotient

```text
Wh(1)=K_1(Z)/{+1,-1}=0.                               (2.2)
```

It therefore identifies the two possible Cartan orientations.  Any proof
that produces only ordinary simple homotopy or torsion modulo trivial units
has discarded exactly the desired sign.

There is a precise determinant-object target behind this boundary.  Every
tensor-invertible object of `Perf(k)` is `k[m]`.  If such an object has a
unital algebra structure, a unit `k->k[m]` forces `m=0`; dually, a counital
coalgebra structure has the same consequence.  Its Euler characteristic is
then `+1`.  Thus a functorial tensor-invertible determinant object with a
unit or counit would orient the Cartan sign.  The standard object in
(1.3) is not invertible already for Happel's algebra, by its `4|3`
homology.

## Canonical implications

- Retaining both flanks of the standard minimal bimodule resolution
  activates its differential but moves the unresolved signed Cartan
  expansion into homology.
- Classical Whitehead torsion is blind to the Cartan sign; absolute
  integral torsion equals that sign and is therefore equivalent-strength.
- A surviving determinant-object proof must construct extra structure
  forcing tensor invertibility and an unshifted unit or counit.  Neither the
  standard two-sided determinant complex nor classical torsion supplies it.
