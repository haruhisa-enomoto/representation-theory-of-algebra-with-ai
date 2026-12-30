# A sign-sensitive Euler gate for the `D=4` same-cut problem

Date: 2026-08-18T18:44:47+09:00

Agent: codex; theorem supplied by internal agent `sign_termination` and
audited algebraically by lead codex

## Status

The cut-size identity and its top-exactness consequence are proved/agent for
the canonical optimized rank-two cuts of Claim 49.  The attached scratch
verifier checks the displayed identities exactly.  This is a cap-free
necessary condition, not the missing delayed-incidence theorem and not a
proof of the Cartan determinant conjecture.

## Setup

Order the simples as `(S_a,S_d)`, with the unique top corner in
`e_a Ext_A^4(S,S)e_d`, and write

```text
             [ A  B ]
C(A)=        [ C  D ],               AD-BC=-1.          (1)
```

Put `p=dim Ext_A^1(S_d,S_a)`.  The optimized right and opposite cuts of
Claim 49 have

```text
0 -> S_a -> Q -> S_d^r -> 0,         class alpha,
0 -> S_a^s -> K -> S_d -> 0,         class beta.         (2)
```

Their component maps into `Ext_A^1(S_d,S_a)` are injective: a linear
dependence would split a simple summand from the top of `Q` or the socle of
`K`, contradicting the optimized Loewy shapes.  If their images are `U,T`,
put `h_0=dim(U intersect T)`.

In the root-edge-corner complex of Claim 50, define `kappa_1` to be the
kernel dimension of the degree-one corner differential

```text
z |-> (m_3(alpha,z,beta), z beta, alpha z).             (3)
```

The degree-zero morphism-of-extensions criterion gives
`dim Hom_A(K,Q)=h_0`.  The root part of degree-one cohomology is the quotient
of the `p`-dimensional arrow corner by `U+T`, while (3) has no incoming
corner boundary.  Hence

```text
dim Ext_A^1(K,Q)=p-r-s+h_0+kappa_1.                     (4)
```

Claim 49 gives `Ext_A^i(K,Q)=Ext_A^(i+2)(L,F)` for `i>=1`; since
`gldim A=4`, the left side vanishes for `i>=3`.

## The Euler gate

For the ledger's left-module convention,

```text
chi_A(X,Y)=(dim X)^T C(A)^(-T)(dim Y).
```

Here `dim K=(s,1)^T`, `dim Q=(1,r)^T`, and determinant `-1` gives

```text
chi_A(K,Q)=Crs-Ds-Ar+B.                                 (5)
```

Combining (4), (5), `dim Hom=h_0`, and the vanishing above yields

```text
dim Ext_A^2(K,Q)=kappa_1-Delta,                         (6)

Delta=(A+1)r+(D+1)s-Crs-(B+p).                         (7)
```

Equivalently, the determinant equation `BC=AD+1` gives the useful check

```text
C chi_A(K,Q)=(Cr-D)(Cs-A)+1.                            (8)
```

If the chosen right cut is one-sided top-exact, Claim 49 forces
`Ext_A^2(K,Q)=0` for every optimized opposite cut.  Therefore

```text
kappa_1=Delta>=0.                                      (9)
```

Every cut pair with `Delta<0` is thus excluded without a dimension or
coefficient cap.  Independently, if the terminal Betti layers are written

```text
B_3=[x h;0 y],                    B_4=[0 m;0 0],
```

the selected terminal map is an isomorphism and top exactness requires
`m=ry`.

## Sharpness and remaining obstruction

The exact Claim-48 dimension/support shell fails the terminal equality
already at `14=21r`, so it cannot have the required one-sided top-exact cut.
On the other hand, the formal determinant-negative data

```text
C=[[4,5],[5,6]],       p=2,       r=s=1
```

have `Delta=0` and enough degree-one corner capacity to absorb the Euler
defect.  They are not an algebra or `A_infinity` realization, but show that
(6)--(9) alone do not force a delayed degree-two survivor.  Actual
determinant-positive global-dimension-four algebras from the joint-prefix
stress test also have top-exact optimized cuts with `r=s=1<p=2`, so one
cannot close the gate by assuming that the cut classes span the full arrow
corner.

The exact remaining question is therefore narrower: in a genuine
determinant-negative rank-two reconstruction, either every candidate cut
must violate (9), or the forced degree-one corner kernel
`kappa_1=Delta` must produce a nonzero delayed degree-two class through the
same adapted cuts.  Claims 49--50 show that generic Loewy exactness does not
provide that conversion.

## Audit

The scratch source and exact identity verifier are:

- `.research-scratch/cartan-determinant-proof/d4-same-cut-euler/REPORT.md`
- `.research-scratch/cartan-determinant-proof/d4-same-cut-euler/verify.py`

The verifier prints `all exact same-cut Euler checks passed`.

## Canonical implications

- A one-sided top-exact canonical cut must pass the sign-sensitive integer
  gate `Delta>=0` for every optimized opposite cut.
- Claim 48's full potential-flow survivor cannot realize such a cut.
- The universal proof target remains same-cut conversion of the residual
  degree-one defect into the delayed degree-two Toda kernel; cut sizes and
  Euler characteristic alone do not force it.
