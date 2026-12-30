Date: 2026-07-13 03:32 JST
Agent: codex
Type: proof

# Corank-to-global rejection induction, the four-outsider OP class, and an Euler principal-projection conservation law

## 0. Outcome

This note gives the requested genuinely weaker Iyama/rejection induction.  It
does not restate the full faithful identity.

Let `B` be representation-finite, put `n(B)=|ind B|`, and define the two
faithful outsider numbers

```text
r_Q(B)=n(B)-|ind Fac_B(inj B)|,
r_S(B)=n(B)-|ind Sub_B(proj B)|.                         (0.1)
```

Ringel's torsionless duality gives `r_Q(B)=r_S(B)`; write the common value as
`r(B)`.  Suppose ordinary OP has already been proved in top coranks
`0,...,c` for every algebra in a quotient-closed representation-finite
scope.  Then:

> **Corank-to-global faithful theorem.**  Every `B` in that scope with
>
> ```text
> r(B)<=c+1
> ```
>
> has its **entire faithful profile** balanced:
>
> ```text
> F_Q(B;q)=F_S(B;q).                                      (CGF)
> ```

The extra `+1` is real.  The ordinary corank theorem controls every faithful
rank strictly above the minimum; the remaining bottom coefficient is one on
each side because the injective-generated and projective-cogenerated cores
are the unique minimal faithful closed subcategories.

Consequently, over an algebraically closed field, the audited corank-`0,1,2,3`
theorems imply:

1. `F_Q(B;q)=F_S(B;q)` for every `B` with `r(B)<=4`;
2. OP holds for every `A` such that `r(A/I)<=4` for every two-sided ideal
   `I`;
3. a dimension-minimal counterexample to OP must satisfy

   ```text
   r_Q(A)=r_S(A)>=5.                                      (0.2)
   ```

Thus the faithful/no-rejectable-seed residue really starts with five
outsiders.  This is a structural class theorem and a minimal-counterexample
cage, not a bounded census and not an equivalent form of OP.

The second result is a separate Eulerian conservation law.  For any square
matrix `M` and vectors `u,v`, the principal adjugates satisfy, in every size
`d`,

```text
sum_|D|=d (M^T v)_D^T adj(M_D) u_D
  =
sum_|D|=d v_D^T adj(M_D) (M u)_D.                         (EP)
```

For the ambient AR Euler matrix `Phi`, put

```text
Phi^T h=alpha,             Phi h=beta.
```

Then `(EP)` is an exact rankwise equality between the determinant-weighted
Q and S Green **moments**.  It follows from the `LM/ML` characteristic-
polynomial identity and is strictly weaker than OP.  On A3, D4, and the
lollipop, restricting `(EP)` to accepted principal cells already destroys
the equality.  Thus the missing Boolean positivity step cannot be smuggled
out of this linear conservation law.

Permanent controls:

```text
experiments/op-invariance/euler_projection_four_outsider_probe.py
data/op-invariance/euler_projection_four_outsider_probe.json
results/op-invariance/euler_projection_four_outsider_probe.md
```

## 1. Faithful cores and the two outsider numbers

Use right modules.  Write

```text
K_Q(B)=ind Fac_B(inj B),       K_S(B)=ind Sub_B(proj B),
m_Q(B)=|K_Q(B)|,               m_S(B)=|K_S(B)|.            (1.1)
```

The faithful normal form, independently audited in
`threads/result-audit/notes/2026-07-11-1408-q3-localization-faithful-audit.md`,
says:

```text
C in L_Q(B) is faithful iff C contains every indecomposable injective;
C in L_S(B) is faithful iff C contains every indecomposable projective.
                                                               (1.2)
```

Because a quotient-closed category containing the injectives contains their
whole quotient closure, every faithful Q-state contains `K_Q(B)`.  The core
itself is quotient-closed and faithful.  Thus it is the unique minimum of the
faithful Q-stratum.  Dually, `K_S(B)` is the unique minimum of the faithful
S-stratum.  In particular,

```text
[q^k]F_Q(B;q)=0 for k<m_Q,       [q^m_Q]F_Q(B;q)=1,
[q^k]F_S(B;q)=0 for k<m_S,       [q^m_S]F_S(B;q)=1.       (1.3)
```

The two sizes are not equal for a formal reason and should be kept distinct
until Ringel is invoked.  The modules in `K_S(B)` are precisely the
indecomposable torsionless modules, while those in `K_Q(B)` are the
indecomposable co-torsionless modules (factor modules of injectives).
Ringel, *The torsionless modules of an artin algebra*, Corollary 5, states
that their numbers agree in the torsionless-finite case, automatic here;
see the exact audit in
`threads/result-audit/notes/2026-07-11-1415-q4-hereditary-schubert-audit.md`,
lines 176--186, and the local source
`references/items/papers/ringel-torsionless-modules/source/torsionless.txt`,
lines 238--258.  Hence

```text
m_Q(B)=m_S(B)=:m(B),             r_Q(B)=r_S(B)=n(B)-m(B). (1.4)
```

This use of Ringel is only numerical.  No pointwise torsionless/co-torsionless
matching is asserted; the existing lollipop and D4 obstructions remain.

## 2. Coefficientwise annihilator induction

For an algebra `B`, let

```text
r_Q(B,k)=[q^k]R_Q(B;q),         f_Q(B,k)=[q^k]F_Q(B;q),
```

and similarly on the S side.  The annihilator decomposition is

```text
R_Q(B;q)=sum_(J ideal B) F_Q(B/J;q),
R_S(B;q)=sum_(J ideal B) F_S(B/J;q).                       (2.1)
```

It is the polynomial form of Iyama's two-sided rejective/factor-algebra
stratification.  Every closed subcategory occurs exactly once, at its
annihilator.  This is the audited localization identity cited in Section 1.

Assume the following ordinary top-corank input in a scope closed under factor
algebras:

```text
r_Q(C,n(C)-j)=r_S(C,n(C)-j)
for every C in the scope and 0<=j<=c.                       (TC_c)
```

### Lemma 2.1 (top ordinary coefficients give top faithful coefficients)

For every `B` in the scope,

```text
f_Q(B,k)=f_S(B,k)                whenever k>=n(B)-c.       (2.2)
```

### Proof

Induct upward in the ideal lattice, equivalently downward on `dim B`.  Taking
the coefficient of `q^k` in (2.1) gives

```text
f_Q(B,k)=r_Q(B,k)-sum_(0!=J ideal B) f_Q(B/J,k).          (2.3)
```

The same formula holds on S.  The first terms agree by `(TC_c)`.  For every
proper factor `C=B/J`, either `n(C)<k`, in which case its two faithful
coefficients vanish, or

```text
n(C)-k <= n(B)-k <= c.
```

Moreover `k>=n(B)-c>=n(C)-c`, so the induction hypothesis applies to `C`
at exactly this absolute rank.  Every term in the proper-factor sums agrees,
and (2.3) proves (2.2).  The strict decrease of algebra dimension (or strict
increase of the annihilator ideal) makes the induction well-founded even if
two successive factors happen to have the same number of indecomposables.
QED.

This is coefficientwise and uses only `(TC_c)`.  It does not assume OP in the
unknown middle ranks.

## 3. Proof of the corank-to-global faithful theorem

Let `r(B)<=c+1`, so `m(B)=n(B)-r(B)`.  By (1.3)--(1.4), both faithful
polynomials have no terms below `m(B)` and have coefficient one at `m(B)`.

Every larger possible faithful rank satisfies

```text
k>=m(B)+1=n(B)-r(B)+1>=n(B)-c.                            (3.1)
```

Lemma 2.1 therefore gives equality at every `k>m(B)`, while (1.3) gives the
one remaining equality at `k=m(B)`.  This proves `(CGF)`.

Notice why this is genuinely weaker than the target.  For `r=c+2`, two
faithful coefficients lie below the controlled top range: the unique minimal
term and FL1.  Only the first is automatic.  For the current `c=3`, the first
new case `r=5` is exactly the unrestricted faithful level-one problem at
absolute rank `n-4`; the theorem does not rename it or solve it.

## 4. OP extension and the noncircular minimal-counterexample cage

Call `A` **factor-hereditarily `(c+1)`-outside** when

```text
r(A/I)<=c+1                       for every two-sided ideal I. (4.1)
```

This is a checkable structural condition, not an OP hypothesis.  The core is
computed as `Fac(inj)` (or dually `Sub(proj)`) in each factor category.
Iyama's Section 5.5 reconstruction makes the test AR-recursive: after a
two-sided rejectable packet is removed, reconstruct `AR(A/I)` by principal
compression and common-summand cancellation, including the exceptional loop
case, and then compute the new faithful core by the trace/ladder oracle.

If `(TC_c)` holds, the theorem gives

```text
F_Q(A/I;q)=F_S(A/I;q)             for every I.             (4.2)
```

Summing (4.2) over the annihilator identity (2.1) proves OP for `A`.  There
is no induction on the desired middle coefficients here: the only input is
the already-established top-corank range plus the numerical condition (4.1).

There is also a useful one-step form.

> **`(c+1)`-outsider extension principle.**  Suppose `r(A)<=c+1` and the
> faithful Q/S profiles agree for every proper factor of `A` (in particular,
> this holds if OP is known for every factor of every proper factor).  Then
> OP holds for `A`.

Indeed `(CGF)` handles the annihilator-zero cell of `A`, the hypothesis
handles all nonzero-annihilator cells, and (2.1) adds them.

Now take a dimension-minimal OP counterexample.  Every proper factor and all
of its factors are smaller and satisfy OP.  Starting at the smallest factors
and using (2.1) shows, without circularity, that every proper factor has its
faithful identity.  If `r(A)<=c+1`, the extension principle would prove OP
for `A`, a contradiction.  Hence

```text
r(A)>=c+2.                                                   (4.3)
```

For the audited algebraically closed `c=3` theorem, (4.3) is (0.2).

A simpler sufficient numerical test for (4.1) is

```text
|ind(A/I)| - #(simple A/I-modules) <= c+1 for every I,        (4.4)
```

because the faithful core contains all pairwise nonisomorphic injectives.
Condition (4.4) is stronger than necessary but can be checked before any
trace computation.

## 5. Mandatory controls and exact scope boundary

The permanent probe reconstructs `Phi`, the two wall vectors, and all
principal Green systems from
`data/op-invariance/ladder_law_full_verification_v1.json`.  It checks every
subset of the four required controls:

| control | `n` | common core size `m` | outsider `r` | four-outsider theorem? | faithful profile |
|---|---:|---:|---:|:---:|---|
| hereditary A3 fork | 6 | 3 | 3 | yes | `q^3+3q^4+3q^5+q^6` |
| hereditary D4 star | 12 | 4 | 8 | no | exact match, but outside theorem |
| `x^3` lollipop | 7 | 4 | 3 | yes | `q^4+2q^5+2q^6+q^7` |
| crossing | 13 | 7 | 6 | no | exact match, but outside theorem |

The total is `12,480` exact subset checks.  Profile equality on D4 and the
crossing is only a diagnostic; it is not inferred from the four-outsider
theorem.  Conversely A3 and the lollipop test the theorem on a hereditary
direct-sum trap and a folded cyclic control.

The class hypothesis (4.1) must still be checked on proper factors before it
is used to deduce full OP for a named algebra.  It is deliberately not
silently replaced by the weaker ambient condition `r(A)<=4`.

## 6. Euler principal-projection identity

The fixed Euler matrix admits a second, independent conservation law.

> **Theorem 6.1 (principal `LM/ML` projection identity).**  Let `M` be an
> `n x n` matrix over a commutative field, let `u,v` be column vectors, and
> let `D` range over coordinate subsets.  For every `d`,
>
> ```text
> sum_(|D|=d) (M^T v)_D^T adj(M_D) u_D
>   =
> sum_(|D|=d) v_D^T adj(M_D) (M u)_D.                       (6.1)
> ```
>
> Singular principal blocks are included through their adjugates.

### Proof

Put `L_s=I+s u v^T`.  The standard `AB/BA` identity gives

```text
det(I+t L_s M)=det(I+t M L_s).                              (6.2)
```

For any square matrix `X`,

```text
det(I+tX)=sum_D t^|D| det X_D.                              (6.3)
```

The principal blocks on the two sides of (6.2) are

```text
(L_s M)_D=M_D+s u_D (M^T v)_D^T,
(M L_s)_D=M_D+s (M u)_D v_D^T.                             (6.4)
```

Differentiate (6.2)--(6.4) at `s=0`, use

```text
d/ds det(N+sab^T)|_(s=0)=b^T adj(N)a,
```

and compare the coefficient of `t^d`.  This is exactly (6.1).  QED.

For `M=Phi` and `u=v=h`, the ambient wall equations give

```text
M^T v=alpha,                  M u=beta.
```

Thus (6.1) becomes

```text
sum_(|D|=d) alpha_D^T adj(Phi_D) h_D
 =
sum_(|D|=d) h_D^T adj(Phi_D) beta_D.                       (6.5)
```

On nonsingular cells this is

```text
sum_(|D|=d) det(Phi_D) (alpha_D^T Phi_D^-1) h_D
 =
sum_(|D|=d) det(Phi_D) h_D^T (Phi_D^-1 beta_D).           (6.6)
```

For an acyclic AR quiver every principal Euler block is unitriangular, so
the determinant weights are one.  Equation (6.6) is then a literal equality
of signed Q/S Green masses in every support size.  For cyclic factors the
adjugate/determinant form (6.5) is the correct statement.

The theorem is a genuine Eulerian `LM/ML` conservation law: it uses one fixed
ambient matrix, includes the exterior-scattering terms automatically, and
does not enumerate accepted supports.

## 7. Why the Euler identity is not Boolean OP

OP keeps only cells on which the appropriate principal solution is strictly
positive and assigns each such cell mass one.  Equation (6.5) instead:

1. sums over **all** principal cells, including rejected ones;
2. retains signed Green magnitudes;
3. uses the additive height vector and adjugate determinant weights.

The fixed exact controls show that none of these features may simply be
discarded.  The determinant-weighted Euler identity passes at every deleted
size on all four controls.  But the Q-minus-S accepted height-mass vectors
are nonzero on A3, D4, and the lollipop; for example the A3 differences by
deleted size are

```text
(0,0,-2,-11,-6,3,0).
```

On the lollipop, even the determinant-weighted **unweighted** first moments
differ.  The common crossing control happens to have stronger cancellations,
but cannot repair the other three.

Therefore (6.5) supplies an exact linear flux law, not a proof of the
positivity-indicator identity.  A viable continuation must construct a
separate sign-reversing/packet cancellation of the rejected Green masses and
a Boolean normalization of the surviving positive masses.  Those are real
new statements; together they would approach OP, while (6.5) alone is
strictly weaker.

## 8. Campaign consequence

The Iyama route now has a rigorous induction gate:

```text
known corank c
  => full faithful OP through c+1 outsiders
  => every minimal counterexample has at least c+2 outsiders.           (8.1)
```

At the current `c=3`, all faithful states with at most four outsiders are
finished.  The first unhandled no-rejectable-seed configuration has five
outsiders, and its sole new coefficient is FL1/corank four.  This pinpoints
where additional Nakayama-characteristic scattering is genuinely needed.

The Euler projection law (6.5) is a possible linear backbone for that
scattering, but the hostile controls prove that its Booleanization is an
independent problem.

## Proposed ledger changes

None without owner instruction.  If the owner asks to record this progress:

1. add the general corank-to-global faithful theorem `(CGF)` as
   `proved/agent`;
2. add its algebraically closed `c=3` consequences: full faithful identity
   for `r<=4`, OP for the factor-hereditarily four-outside class, and the
   minimal-counterexample bound `r>=5`;
3. record (6.1)/(6.5) as a separate `proved/agent` Euler principal-projection
   identity, explicitly not as OP or faithful OP;
4. cite the paired experiment only for its exact four-control scope and the
   accepted-mass obstruction.
