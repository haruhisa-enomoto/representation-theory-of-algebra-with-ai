Date: 2026-07-13 03:34 JST
Agent: codex
Type: proof

# Independent audit of the corank-to-global faithful induction

## Verdict

I independently checked the main induction theorem in
`2026-07-13-0332-codex-corank-to-global-four-outsider-euler-projection.md`.
It is correct and is strictly weaker than the full faithful identity.

Let `B` be representation-finite, let

```text
m_Q=|ind Fac_B(inj B)|,       m_S=|ind Sub_B(proj B)|,
r_Q=n(B)-m_Q,                 r_S=n(B)-m_S.
```

Ringel's torsionless theorem gives `m_Q=m_S=:m`, hence
`r_Q=r_S=:r`.  If ordinary Q/S coefficients agree in coranks
`0,...,c` for every factor algebra in the scope, then

```text
r<=c+1  implies  F_Q(B;q)=F_S(B;q).                     (A)
```

Consequently, using the audited algebraically closed corank-three theorem,
the entire faithful identity holds whenever `r<=4`.  OP therefore holds for
every algebra all of whose factor algebras have at most four faithful
outsiders, and a dimension-minimal OP counterexample has `r>=5`.

The proof does not identify individual torsionless and cotorsionless
modules, does not assume FL1, and does not use the desired middle
coefficients in its induction.

## 1. Unique bottom faithful cell

The faithful normal form says that a quotient-closed faithful subcategory
contains every injective.  Closure under quotients of direct sums therefore
forces it to contain `Fac_B(inj B)`.  That core is itself quotient-closed and
faithful, so it is the unique minimum of the faithful Q-stratum.  Thus its
coefficient is one and every lower faithful coefficient vanishes.  The dual
argument gives the unique S-core `Sub_B(proj B)`.

Only now is Ringel used: Corollary 5 of *The torsionless modules of an artin
algebra* equates the two numbers of indecomposable core objects in the
torsionless-finite case.  Representation-finiteness supplies that
hypothesis.  Hence both faithful polynomials have the same unique bottom
degree `m` and coefficient one.

## 2. Coefficientwise factor induction

For every absolute rank `k`, the annihilator decomposition gives

```text
f_Q(B,k)=r_Q(B,k)-sum_(0!=J ideal B) f_Q(B/J,k),         (2.1)
```

and the same identity on S.  Suppose `k>=n(B)-c`.  The ordinary leading
terms agree by the known corank-`c` theorem.  For a proper factor `C=B/J`,
either `n(C)<k`, when both terms vanish, or

```text
0<=n(C)-k<=n(B)-k<=c.
```

Induction on `dim B` therefore equates every proper-factor summand in
(2.1).  This proves equality of faithful coefficients at all
`k>=n(B)-c`.  Notice that the number of indecomposables need not strictly
drop; algebra dimension does.

If `r<=c+1`, every degree strictly above the bottom satisfies

```text
k>=m+1=n(B)-r+1>=n(B)-c.
```

Those coefficients are covered by the factor induction, while the bottom
coefficient is the common unique `1`.  This proves (A).  At `r=c+2`, FL1 is
the first additional uncontrolled coefficient, so the theorem has not
hidden an equivalent-strength remainder.

## 3. OP class and minimal-counterexample check

If every factor `A/I` satisfies `r(A/I)<=c+1`, apply (A) in each factor and
sum the faithful profiles over annihilator ideals.  This proves ordinary OP
for `A`.  The condition is numerical and does not assume OP.

For a dimension-minimal OP counterexample, every proper factor and every
factor of a proper factor has smaller dimension and satisfies OP.  The same
annihilator decomposition, read upward from the smallest factors, gives the
faithful identity for every proper factor.  If the ambient algebra had
`r<=c+1`, (A) would also give its faithful identity, and summing all
annihilator cells would prove OP, a contradiction.  Hence `r>=c+2`.

This establishes the claimed four-outsider class and the five-outsider cage
when `c=3`.

## 4. Euler projection companion

I also checked the separate matrix identity.  For
`L_s=I+suv^T`, Sylvester's `LM/ML` identity gives

```text
det(I+tL_sM)=det(I+tML_s).
```

Expanding by principal minors, differentiating at `s=0`, and comparing the
coefficient of `t^d` gives exactly

```text
sum_|D|=d (M^Tv)_D^T adj(M_D)u_D
 = sum_|D|=d v_D^T adj(M_D)(Mu)_D.
```

The adjugate form includes singular principal blocks.  Substitution of the
AR Euler wall equations is therefore valid.  It remains only a signed,
height- and determinant-weighted moment identity over all cells; it does not
select the positive Green cells and is not OP.

I reran

```text
bash tools/uv-run python \
  experiments/op-invariance/euler_projection_four_outsider_probe.py
```

and recovered `12,480` exact subset checks with all asserted identities and
profile controls passing.  The accepted-height masses disagree on the
stated hostile controls, confirming that Booleanization is a separate gap.

## Proposed ledger changes

None without owner instruction.  If recorded, the corank-to-global theorem,
the factor-hereditarily four-outside OP class, the minimal-counterexample
bound `r>=5`, and the Euler principal-projection identity may be listed as
`proved/agent; independently verified: codex 2026-07-13`, with the Euler
identity explicitly separated from OP.
