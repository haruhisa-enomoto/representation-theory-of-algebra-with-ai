Date: 2026-07-13 06:18 JST
Agent: codex
Type: proof

# A simple-labelled hammock hierarchy for the Euler principal-projection law

## 0. Outcome

The scalar `LM/ML` Euler projection identity in
`2026-07-13-0332-codex-corank-to-global-four-outsider-euler-projection.md`
has a natural matrix-valued strengthening.  It retains every simple hammock
and all their determinant overlap moments, rather than first summing them into
the module-length vector.

Let `Phi` be the split AR Euler matrix of a basic representation-finite
algebra over an algebraically closed field.  Index the simple modules by
`s=1,...,v`, and let

```text
P=[e_(P_s)]_(s=1)^v,        I=[e_(I_s)]_(s=1)^v
```

be the projective and injective wall-incidence matrices.  The common ambient
hammock matrix is

```text
W=Phi^(-T)P=Phi^(-1)I.                                     (0.1)
```

Its `(x,s)` entry is both `dim Hom(P_s,x)` and `dim Hom(x,I_s)`.

> **Hammock projection hierarchy.**  For every `v x v` matrix `S` of
> commuting indeterminates and every `d`,
>
> ```text
> sum_(|D|=d) det(Phi_D+W_D S P_D^T)
>   =
> sum_(|D|=d) det(Phi_D+I_D S W_D^T).                    (HP_d)
> ```
>
> Singular principal blocks are included literally.  On nonsingular blocks,
> the two summands are respectively
>
> ```text
> det(Phi_D) det(1+S P_D^T Phi_D^(-1) W_D),
> det(Phi_D) det(1+S W_D^T Phi_D^(-1) I_D).              (0.2)
> ```

Thus every coefficient in the simple-labelled determinant expansion agrees
rank by rank.  Taking `S=s 1 1^T` recovers the earlier scalar projection law.

This is a genuine strengthening of the linear conservation package, but it
still does not prove OP.  Restricting `(HP_d)` to Q-accepted cells on the left
and S-accepted cells on the right already fails in hereditary A3.  Hence the
additional hammock minors do not remove the need for cancellation through
rejected/auxiliary packet states.

## 1. General matrix identity

The AR statement is a specialization of a purely linear lemma.  Let `M` be
an `n x n` matrix, let `U,V` be `n x r` matrices, and put

```text
L=1+U S V^T.
```

The matrices `LM` and `ML` have the same characteristic polynomial.  One
may use the polynomial identity

```text
det(1+tLM)=det(1+tML),                                      (1.1)
```

which is the square `AB/BA` determinant identity and does not require `L` or
`M` to be invertible.

For any square matrix `X`,

```text
det(1+tX)=sum_D t^|D| det(X_D).                             (1.2)
```

Moreover the principal blocks in (1.1) are

```text
(LM)_D=M_D+U_D S (M^T V)_D^T,
(ML)_D=M_D+(M U)_D S V_D^T.                                (1.3)
```

Comparing the coefficient of `t^d` proves

```text
sum_(|D|=d) det(M_D+U_D S (M^T V)_D^T)
 =
sum_(|D|=d) det(M_D+(M U)_D S V_D^T).                      (1.4)
```

No positivity, translation-quiver hypothesis, or nonsingularity assumption
enters this lemma.

## 2. AR specialization and coefficient form

Apply (1.4) with

```text
M=Phi,                   U=V=W.
```

Equation (0.1) gives

```text
Phi^T W=P,               Phi W=I,
```

so (1.4) is exactly `(HP_d)`.

If `Phi_D` is nonsingular, the matrix determinant lemma gives (0.2).  In
particular, when `S=diag(s_1,...,s_v)`, comparison of a squarefree monomial
`prod_(j in J)s_j` gives

```text
sum_(|D|=d) det(Phi_D)
  det((P_D^T Phi_D^(-1)W_D)_(J,J))
 =
sum_(|D|=d) det(Phi_D)
  det((W_D^T Phi_D^(-1)I_D)_(J,J)),                       (2.1)
```

with the adjugate/polynomial version of `(HP_d)` covering singular cells.
Allowing off-diagonal entries of `S` retains the corresponding mixed minors,
not only principal ones.

The ambient hammock matrix satisfies

```text
W 1=h,                   P 1=alpha,             I 1=beta,  (2.2)
```

where `h_x=dim_k x`.  Taking `S=s 1 1^T`, both perturbations have rank one.
The coefficient of `s` in `(HP_d)` becomes

```text
sum_(|D|=d) alpha_D^T adj(Phi_D) h_D
 =
sum_(|D|=d) h_D^T adj(Phi_D) beta_D,                       (2.3)
```

which is precisely the scalar Euler projection identity.  Thus `(HP_d)` is
not a parallel coincidence: it is its canonical simple-labelled lift.

## 3. What the hierarchy measures

On a strict factor cell, the matrices

```text
P_D^T Phi_D^(-1),             Phi_D^(-1) I_D              (3.1)
```

are the projective-wall-to-factor and factor-to-injective-wall Green
matrices.  Q-acceptance asks that the sum of the rows in the first matrix
have full column support; S-acceptance asks that the sum of the columns in
the second have full row support.  Formula `(HP_d)` contracts these Green
matrices with the common ambient hammock `W_D` and retains every determinant
overlap among the simple labels.

This is exactly the information tier at which shared-middle packets can
appear: the scalar law sees only `h=W1`, whereas `(2.1)` sees how different
simple hammocks overlap.  Nevertheless, it still sums signed determinant
mass over every principal cell.  Boolean full support is not a determinant
moment, and rejected cells remain part of the conservation law.

## 4. Hereditary A3 blocks accepted-cell restriction

Use the A3-fork labels `(a,b,c,x,y,t)=(0,1,2,3,4,5)`.  Its matrices are

```text
Phi = [ 1  0  0  0 -1  1 ]       W = [1 1 0]
      [-1  1 -1  0  1  0 ]           [0 1 0]
      [ 0  0  1  1 -1  0 ]           [0 1 1]
      [ 0  0  0  1  0  0 ]           [1 0 0]
      [ 0  0  0 -1  1 -1 ]           [1 1 1]
      [ 0  0  0  0  0  1 ],          [0 0 1],              (4.1)
```

with paired walls `(0,3),(1,4),(2,5)`.  The accepted deleted two-sets are

```text
Q: ab,ac,bc,ay,cy,
S: ay,cy,xy,xt,yt.                                         (4.2)
```

All their principal determinants are one.  Summing the coefficient of the
three diagonal hammock variables in (0.2), but only over the corresponding
accepted cells, gives

```text
                    s_1   s_2   s_3
Q-accepted sum:       4     4     4
S-accepted sum:       3     6     3.                         (4.3)
```

The unrestricted sums in `(HP_2)` agree, as the theorem requires; the
rejected cells supply the differences in (4.3).  This is a smallest-control
obstruction to the tempting conclusion that retaining all simple-labelled
hammock minors makes the accepted locus self-dual.

The lesson is narrower and constructive.  `(HP_d)` is an exact global source
of packet flux, now refined enough to remember shared hammock intersections.
A proof of OP would still need a sign-reversing cancellation of rejected
terms and a Boolean normalization leaving one unit for each fully covered
cell.  The A3 packet

```text
abc -> acy -> axy -> xyt
```

is the first required cancellation path.  Declaring that cancellation in
general would again be target-strength.

## Proposed ledger changes

None without owner instruction.  If recorded later, add `(HP_d)` as a
`proved/agent` matrix-valued refinement of the Euler principal-projection
identity, and record (4.3) as the exact A3 obstruction to restricting the
hierarchy directly to accepted cells.  Keep the packet cancellation,
Booleanization, acyclic-AR OP, and general OP open.
