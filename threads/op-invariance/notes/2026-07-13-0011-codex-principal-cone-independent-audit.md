Date: 2026-07-13 00:11 JST
Agent: codex
Type: correction

# Independent adversarial audit of the ambient Euler principal-cone criterion

## 0. Verdict

**PASS WITH MINOR REPAIRS** in the stated scope: `A` basic,
representation-finite, finite-dimensional over an algebraically closed field,
with right modules.  I independently checked the categorical steps in

```text
2026-07-12-2317-codex-principal-cone-green-wall-criterion.md
2026-07-12-2321-codex-principal-cone-proof-correction.md
2026-07-12-2322-codex-ambient-euler-principal-cone-criterion.md.
```

The criterion survives:

```text
K=E-D is quotient-closed
iff Phi_D is nonsingular and alpha_D^T Phi_D^(-1)>0,             (Q)

K=E-D is submodule-closed
iff Phi_D is nonsingular and Phi_D^(-1) beta_D>0.                (S)
```

I found no counterexample and no missing hypothesis in this scope.  Two
repairs should accompany any future citation:

1. before strictness is known, the positive solution can be rational; it
   must be multiplied by a common denominator before applying Iyama's
   theorem, whose additive functions take values in positive integers;
2. the exact forward handedness is

   ```text
   right rejective -> S+ supported on old projectives
                    -> factor LEFT strict -> factor strict,
   ```

   not “factor right strict.”  The dual chain starts with left rejective.

The sentence in the 23:22 note offering `Cbar_D(A,-)` as an alternative way
to prove strictness should also be deleted or read only *after* strictness is
known.  Before strictness, evaluating a representable complex has a possible
leftmost kernel, exactly as the 23:21 correction observes.  None of these
repairs changes `(Q)` or `(S)`.

## 1. Factor mesh versus the ambient principal block

Iyama, *tau-Categories II*, Proposition 1.4(2)--(3),
`references/derived/text/iyama-tau-categories-II.txt`, lines 395--436, gives
the precise rule.  For `Cbar=C/[K]`, the surviving indecomposables are `D`,
the irreducible species is the restriction to `D`, and at a surviving `x`
the old translation `tau x` is retained exactly when

```text
tau x is in D and the restricted middle theta_D x is nonzero.
```

If the restricted middle is zero, the factor right tau-sequence is
`0 -> 0 -> x`.  Therefore the actual factor plus Euler matrix differs from
the principal block `Phi[D,D]` only when

```text
x,tau x in D and theta_D x=0.                                   (1.1)
```

In that case the ambient principal column is `e_x+e_(tau x)` while
the factor column is `e_x`.  There is no unmentioned change of irreducible
multiplicities.  Over an algebraically closed field the vertex division
rings are `k`; all arrow valuations are already represented by the integral
middle-term multiplicities.

The factor is artinian in Iyama's precise sense: its additive generator is
`M_D=direct-sum_(x in D)x`, and
`End_Cbar(M_D)` is a finite-dimensional quotient of `End_A(M_D)`.  Compare
`TAU4new.tex`, lines 830--835.  Thus nilpotence of the categorical radical
and the finite strictness theorem really are available.

## 2. Source-tight forward implication

Assume `K` is quotient-closed.  Iyama, *Rejective subcategories of artin
algebras and orders*, Proposition 1.5.2,
`references/items/arxiv/math-0311281v1/source/CHAIN.tex`, lines 519--538,
identifies this with **right rejectivity**, using the trace of the whole
additive subcategory.

The needed one-sided extraction from *tau-Categories II* is valid, but its
handedness should be recorded carefully.  Section 5.2, lines 1230--1293,
characterizes the monic right adjoint alone by projective dimension at most
one for the quotient representables.  In the proof of Theorem 6.1, lines
1497--1504, the deduction

```text
S+(Cbar) is contained in the old ambient projective wall
```

uses only that Section 5.2 right-adjoint condition; it does not use the left
adjoint.  Every surviving old projective is factor-projective.  Hence
`mu_x^+` is epic for every non-factor-projective `x`.  Since
`(x]=[tau x)` away from the factor wall, this says that every factor left
tau-sequence is strict.  The opposite of *tau-Categories I*, 7.4,
`references/derived/text/iyama-tau-categories-i.txt`, lines 1454--1479,
upgrades left strictness to strictness when `J^infinity=0`.

This establishes factor strictness from right rejectivity without the
premature Euler equality corrected in the 23:21 note.

Condition (1.1) is then impossible independently of this strictness step.
Its factor ladder is `x,0,0,...`; `x` is not an old projective because
ambient `tau x` exists.  The factor-Hom/layer criterion therefore contradicts
quotient closure.  Thus the factor Euler matrix is `Phi_D`.

In the strict factor, Iyama's Theorem 4.3(1),
`TAU4new.tex`, lines 882--896, gives the matrix identity

```text
G_D=Phi_D^(-1),
(G_D)_(p,w)=length_(Cbar(p,p)) Cbar(p,w) >=0.                    (2.1)
```

Indeed line 891 says that the row `l_p(-)` pairs with the mesh column at
`w` as `delta_(p,w)`, fixing the transpose convention.  Quotient closure is
equivalent to every `w in D` receiving a nonzero factor map from some
surviving old projective.  Hence every coordinate of
`alpha_D^T G_D` is positive.  This proves the forward half of `(Q)`.

## 3. Converse, including the rational-scaling repair

Assume `Phi_D` is nonsingular and

```text
y=Phi_D^(-T)alpha_D>0.                                          (3.1)
```

The entries of `y` are a priori positive rationals.  Choose an integer
`m>0` with `my` integral.  If (1.1) occurred, the `x` equation in
`Phi_D^T y=alpha_D` would be

```text
y_x+y_(tau x)=0
```

(or `2y_x=0` when `tau x=x`), since ambient `x` is nonprojective and
`alpha_x=0`.  This contradicts positivity.  Thus `Phi_D` is the actual
factor mesh matrix.

Now `l=my` is a positive integer-valued right additive function in the exact
sense of `TAU4new.tex`, lines 403--405: its mesh defect is zero at factor
nonprojectives and at newly created factor-projectives, and is `m>0` at
surviving old projectives.  The factor category is equivalent to `pr Gamma`
for the finite-dimensional algebra `Gamma=End_Cbar(M_D)` (up to the harmless
opposite convention).  Therefore Theorem 2.1, `TAU4new.tex`, lines 454--467
and 555--560, applies and makes the factor strict.

Theorem 4.3 then decomposes `l` as the sum of the old-projective Hom-length
functions with coefficient `m`.  Dividing by `m`,

```text
y_w=sum_(p in old P intersect D) (G_D)_(p,w).                    (3.2)
```

Since `y_w>0`, some `Cbar(p,w)` is nonzero for every `w in D`.
Evaluation at `1` gives the direct-sum-safe identity

```text
Cbar(A,w) = Hom_A(A,w)/[K](A,w) isomorphic to w/t_K(w),          (3.3)
```

where `t_K(w)` is the sum of images of **all** maps from objects of
`add K`.  Thus (3.2) says `w/t_K(w)` is nonzero for every deleted indecomposable
`w`.  Equivalently no deleted indecomposable is a quotient of a finite direct
sum of kept objects, so `K` is quotient-closed.  This explicitly passes the
direct-sum trap in the ledger's adversarial checklist.

Applying the proved Q statement to the opposite category gives `(S)`:
duality changes the plus Euler matrix to `Phi_D^T` and the old projective wall
to `beta_D`, so its row inequality transposes to
`Phi_D^(-1)beta_D>0`.  This also verifies the handedness of both displayed
criteria.

## 4. Further scope checks

- Ambient `Phi^T h=alpha` and `Phi h=beta` are correct for either
  `h_X=length_A X` or `h_X=dim_k X` in the present basic algebraically closed
  scope: almost-split sequences are exact and the projective top/injective
  socle boundary has length and dimension one.
- On an accepted cell, (2.1) is an integral inverse of an integral matrix,
  so `abs(det Phi_D)=1`.  Positivity of the determinant itself is empirical,
  not part of the categorical conclusion; the 23:22 note states this
  correctly.
- The casual weighted comments about non-split fields were not needed and
  were not certified here.  An arbitrary-field extension should separately
  track vertex division-ring weights and weighted transpose conventions.
- Possible factor isomorphisms or lost valuations cause no gap: maps through
  removed indecomposables lie in the square of the radical between surviving
  indecomposables, and Iyama's restriction theorem already identifies
  `ind Cbar` and its AR species exactly.

As a diagnostic only, I reran

```bash
bash tools/uv-run python experiments/op-invariance/ar_principal_cone_probe.py
```

and reproduced `37,664` subset-side checks, zero fixed-principal misses,
zero accepted nonunimodular blocks, and zero profile misses.  The proof above
does not use this battery.

## Proposed ledger changes

None without owner instruction.  If the principal-cone criterion is later
recorded as `proved/agent`, cite this audit together with the 23:17 original
and 23:21 correction, state the rational-scaling step, and use the exact
one-sided chain “right rejective -> factor left strict -> strict.”
