# Closed translation components have nonnegative orientation

Date: 2026-08-18T18:43:01+09:00

Agent: codex; theorem supplied by internal agent `mesh_maximum_principle` and
line-by-line audited by lead codex

## Status

The theorem and its partial-Auslander corollary are proved/agent.  The proof
uses the valued mesh identity already sourced in Claims 103--105 and the
standard stable-to-costable AR equivalence.  It is cap-free,
valuation-aware, and valid over arbitrary residue division algebras.  It does
not settle terminal restricted-translation chains or the Cartan determinant
conjecture.

## The localized maximum principle

Retain the residue-normalized setting of Claims 77, 81, and 82.  For an
omitted set `J`, write

```text
R=I+P-Q,                    RD=I+F,
D>=0, D_ii>0,              F>=0,                       (1)
```

where `P e_j=e_(tau j)` when the translate remains in `J`, and `Q>=0` is the
AR-middle-term matrix.  Let `K subset J` be any union of closed restricted
translation components, so `tau K=K`.  Then

```text
det R[K,K]>=0.                                           (2)
```

If `R[K,K]` is nonsingular, its determinant is strictly positive.  Neither
statement requires `F` to be nilpotent.

To prove this, set `y=D 1>0` and `h=(I+F)1>0`, so `Ry=h`.  Translation is
injective on its domain.  Since every object of `K` already has its unique
restricted translation preimage in `K`, no object of `J\K` translates into
`K`.  Consequently

```text
P[K,J\K]=0,                 R[K,J\K]=-Q[K,J\K]<=0,
R[K,K]y_K=h_K-R[K,J\K]y_(J\K)>0.                       (3)
```

It remains to prove a matrix lemma for the closed block.  Write
`R_K=R[K,K]`, `Q_K=Q[K,K]`, and put `W=diag(c_i)_(i in K)`, where `c_i` is the
residue-division-algebra dimension.  The AR equivalence from the stable to
the costable module category identifies the residue division rings of `X_i`
and `tau X_i`: maps factoring through projectives or injectives lie in the
radical for the indecomposables on a closed orbit.  Thus `c_(tau i)=c_i`.
Together with valued mesh symmetry, this gives

```text
W R_K=R_K^T W P,             WP=PW.                     (4)
```

For `S=W^(1/2)`, let `R~=S R_K S^(-1)`.  Then

```text
R~=R~^T P,
R~=P^T R~P,
P R~=R~P.                                                (5)
```

Thus `R~` preserves the real isotypic decomposition of the orthogonal
permutation `P`.

Put `x=S y_K`; equation (3) gives `R~x=S R_K y_K>0`.  On the fixed space
`V_+=ker(P-I)`, use normalized orbit indicators.  The
restriction `B=R~|V_+` is symmetric.  Its off-diagonal entries are
nonpositive: different translation orbits receive no off-diagonal
contribution from `I+P`, while `-S Q_K S^(-1)<=0`.  Averaging the positive vector
`x` around every orbit gives `z>0` with `Bz>0`.  Hence
`diag(z) B diag(z)` is a symmetric Z-matrix with strictly positive row sums;
it is strictly diagonally dominant with positive diagonal and therefore
positive definite.  The determinant contribution from `V_+` is strictly
positive.

On `V_-=ker(P+I)`, equation (5) makes the restriction real
skew-symmetric, so its determinant is a Pfaffian square.  Every other real
isotypic block comes from a conjugate pair of nonreal eigenvalues of `P`;
because `R~` is real and commutes with `P`, the pair contributes

```text
det(R~_lambda) det(R~_(conjugate lambda))
  =abs(det(R~_lambda))^2.                               (6)
```

The product of the strictly positive fixed-space factor and the nonnegative
factors in (6) and on `V_-` proves (2).  If the closed block is nonsingular,
all of those factors are nonzero and the determinant is positive.

## Global compiler consequence

If the whole omitted set is closed under translation, take `K=J`.  In the
terminating compiler, `F` is nilpotent, so `det(I+F)=1`; Claims 77 and 82 make
`R` and `D` integral and (1) gives

```text
det R det D=1.
```

The strict form of (2) therefore forces

```text
det R=det D=1.                                          (7)
```

Thus a determinant-negative terminating partial-Auslander complement must
contain a terminal restricted translation chain, at every omission rank.
This uniformly subsumes the six fully closed rank-five exclusions in Claim
105 and all analogous rank-specific closed-pattern calculations.

## Sharp scope boundary

The positive-vector argument does not extend by itself to a partial
translation.  For the chain `1 -> 0 -> 2 -> outside`, take the unvalued mesh
shell

```text
R=[1 1  0;
   0 1 -2;
   1 0  1].                                             (8)
```

It has `det R=-1`, while `y=(1,3,1)^T>0` and
`Ry=(4,1,2)^T>0`.  This is not a terminating partial-Auslander
factorization: Claim 103 forbids completion to matrices `D,F` satisfying all
of (1) with nilpotent `F`.  It shows precisely why the closed-orbit averaging
theorem leaves the terminal-chain problem, where several topological columns
and the positive diagonal of `D` remain essential.

## Canonical implications

- Closed restricted translation components have nonnegative principal
  orientation under the partial-Auslander factorization, and positive
  orientation when their principal block is nonsingular.
- A negative terminating complement necessarily contains a terminal
  restricted translation chain, independent of omission rank.
- The remaining rank-five work should be organized by terminal chains; fully
  closed patterns no longer need individual determinant classifications as a
  foreground method.
