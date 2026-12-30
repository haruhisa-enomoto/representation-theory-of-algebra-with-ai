Date: 2026-07-13 06:24 JST
Agent: codex
Type: proof

# Independent audit of the hammock-matrix Euler projection hierarchy

## 0. Verdict

**PASS** for

```text
2026-07-13-0618-codex-hammock-matrix-euler-projection-hierarchy.md.
```

I independently checked the hammock handedness, the `LM/ML` principal-block
order, the rank-one specialization, and the hereditary A3 accepted-cell
table.  I found no correction to the theorem or its stated scope.

The audited identity is

```text
sum_(|D|=d) det(Phi_D+W_D S P_D^T)
 =
sum_(|D|=d) det(Phi_D+I_D S W_D^T),                          (HP_d)
```

where singular principal cells are included literally.  The note also
correctly leaves accepted-cell cancellation and OP open.

## 1. Hammock matrix and handedness

Put `G=Phi^(-1)`.  With columns of `P` and `I` indexed by the same simple
modules,

```text
W=G^T P=G I.                                                  (1.1)
```

Indeed,

```text
(G^T P)_(X,s)=G_(P_s,X)=dim_k Hom(P_s,X),
(G I)_(X,s)  =G_(X,I_s)=dim_k Hom(X,I_s).                     (1.2)
```

For a basic algebra over an algebraically closed field both dimensions are
`dim_k Xe_s`; the second is its dual realization through
`I_s=D(Ae_s)`.  Hence the two matrices agree and

```text
Phi^T W=P,                      Phi W=I.                       (1.3)
```

This confirms that the left perturbation in `(HP_d)` ends at the
projective wall `P`, while the right perturbation begins at the injective
wall `I`.  No transpose has been lost.

## 2. The `LM/ML` block order

For arbitrary square `M` and rectangular `U,V`, put

```text
L=1+U S V^T.
```

Then

```text
LM=M+U S V^T M=M+U S (M^T V)^T,
ML=M+M U S V^T.                                               (2.1)
```

Consequently the literal principal blocks are

```text
(LM)_D=M_D+U_D S (M^T V)_D^T,
(ML)_D=M_D+(M U)_D S V_D^T.                                  (2.2)
```

Here `(M^T V)_D` and `(M U)_D` are restrictions **after the full ambient
products**.  They are not in general `M_D^T V_D` or `M_D U_D`.  The 06:18
note uses the correct ambient products.

Sylvester's square `AB/BA` identity gives

```text
det(1+tLM)=det(1+tML).                                        (2.3)
```

Since the coefficient of `t^d` is the sum of the size-`d` principal
minors, `(2.2)` proves the stated general hierarchy.  Substituting

```text
M=Phi,                 U=V=W,
M^T V=P,               M U=I
```

gives exactly `(HP_d)` with the displayed left/right order.

## 3. Nonsingular and rank-one specializations

On a nonsingular principal cell the determinant lemma gives

```text
det(Phi_D+W_D S P_D^T)
 =det(Phi_D) det(1+S P_D^T Phi_D^(-1)W_D),

det(Phi_D+I_D S W_D^T)
 =det(Phi_D) det(1+S W_D^T Phi_D^(-1)I_D).                    (3.1)
```

This is the order stated in the source note.  For diagonal `S`, the
squarefree coefficient indexed by `J` is the corresponding principal minor
of the second factor, so its equation `(2.1)` is also correct.

Now take `S=s 1 1^T`.  Since

```text
W1=h,                    P1=alpha,                    I1=beta,
```

the perturbations become

```text
Phi_D+s h_D alpha_D^T,             Phi_D+s beta_D h_D^T.      (3.2)
```

The rank-one adjugate formula, valid whether or not `Phi_D` is singular,
therefore gives coefficients

```text
alpha_D^T adj(Phi_D)h_D,
h_D^T adj(Phi_D)beta_D.                                      (3.3)
```

Thus the claimed scalar Euler projection law is recovered with the correct
handedness and without an unstated nonsingularity assumption.

## 4. Independent A3 calculation

For the A3-fork matrix and simple ordering of the 06:18 note, I independently
recovered

```text
W=[1 1 0]
  [0 1 0]
  [0 1 1]
  [1 0 0]
  [1 1 1]
  [0 0 1].                                                    (4.1)
```

The accepted active two-sets are exactly

```text
Q: {0,1},{0,2},{1,2},{0,4},{2,4},
S: {0,4},{2,4},{3,4},{3,5},{4,5}.                            (4.2)
```

All ten principal determinants are one.  For diagonal
`S=diag(s_1,s_2,s_3)`, summing only the corresponding accepted-cell linear
coefficients gives

```text
Q: 4s_1+4s_2+4s_3,
S: 3s_1+6s_2+3s_3.                                           (4.3)
```

For an additional check, the unrestricted size-two sum on **each** side is

```text
15+6(s_1+s_2+s_3)+(s_1s_2+s_1s_3+s_2s_3).                   (4.4)
```

Thus `(HP_2)` holds exactly, while rejected cells supply precisely the flux
missing from the unequal accepted restrictions `(4.3)`.  This confirms both
the `4/4/4` versus `3/6/3` table and the note's conclusion that hammock
determinant moments do not Booleanize the accepted locus.

## 5. Scope verdict

The proof is a global characteristic-polynomial identity.  It requires no
positivity, AR acyclicity, or principal nonsingularity after the AR
specialization has supplied `(1.3)`.  Conversely, it sums over all principal
cells, and the A3 computation proves that restricting it directly to Q/S
accepted cells is false.  Therefore the hierarchy is a valid refined flux
law, not an OP proof and not a rank-preserving accepted-cell bijection.

## Proposed ledger changes

None without owner instruction.  If the hierarchy is later recorded, this
audit supports status `proved/agent`; retain the unrestricted-cell scope and
the A3 accepted-restriction obstruction.
