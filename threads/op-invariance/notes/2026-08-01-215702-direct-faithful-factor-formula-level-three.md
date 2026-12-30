Date: 2026-08-01T21:57:02+09:00
Agent: Codex
Type: proof and correction

# Direct faithful-factor formula for bottom level three

## Scope

Let `A` be a finite-dimensional representation-finite algebra over an
algebraically closed field `k`.  Modules are right modules.  For a factor
algebra `B`, write

```text
K_Q(B)=ind Fac(DB),             K_S(B)=ind Sub(B),
d(B)=|K_Q(B)|=|K_S(B)|,
```

where the equality is Ringel's torsionless--cotorsionless cardinality
theorem.  Let `f_Q^3(B)` and `f_S^3(B)` denote the numbers of faithful
quotient-closed and submodule-closed three-element supports.

This note gives a direct proof of the numerical bottom-level-three equality.
It sharpens the faithful-core repair in
`2026-08-01-004049-level-three-structural-counterexample-and-faithful-core-repair.md`
at degree three only.  It does not address the refuted five-family
classification or prove the manuscript's displayed formula in terms of
vertices, arrows, and length-three uniserial modules.

## Result

For every such `B`,

```text
f_Q^3(B)=f_S^3(B)
        = 1  if d(B)=3,
        = 1  if B is Morita equivalent to kA_2,
        = 0  otherwise.                                  (1)
```

The two nonzero cases are disjoint because the faithful cores of `kA_2`
have size two.  Consequently annihilator localization gives the exact
symmetric factor formula

```text
|L_Q^3(A)|=|L_S^3(A)|
 = #{I two-sided ideal of A : d(A/I)=3}
   + #{I two-sided ideal of A : A/I is Morita equivalent to kA_2}.   (2)
```

Only finitely many ideals contribute: each contributing ideal is the
annihilator of a closed three-element support.  Equivalently, (2) may be
read as a sum over the finite set of annihilators realized by the two
closed-set lattices.

## Proof

### 1. Minimal faithful cores

The faithful-normal-form theorem says that `K_Q(B)` and `K_S(B)` are the
unique minimal faithful closed supports on their respective sides.  Hence:

- if `d(B)>3`, both faithful degree-three counts vanish;
- if `d(B)=3`, the appropriate core is the unique faithful three-element
  closed support, so both counts equal one.

It remains to treat `d(B)<3`.  The zero algebra contributes zero, so assume
that `B` is nonzero.  Let `v(B)` be the number of simple modules.  The `v(B)`
indecomposable projectives belong to `K_S(B)`, and therefore

```text
1 <= v(B) <= d(B) < 3.                                  (3)
```

No connectedness hypothesis is imposed in (3).

### 2. The equality branch `v(B)=d(B)`

If `v(B)=d(B)`, the torsionless core `K_S(B)` consists exactly of the
indecomposable projectives.  Every right ideal of `B` is a finite direct sum
of indecomposable torsionless modules, hence is projective.  Thus `B` is
hereditary.

After Morita basicization, a hereditary algebra over an algebraically closed
field is the path algebra of an acyclic quiver.  Here the quiver has at most
two vertices.  With two vertices it has `r` parallel arrows in one direction;
`r>=2` gives a representation-infinite Kronecker factor.  Representation-
finiteness therefore leaves only

```text
k,                    k x k,                    kA_2       (4)
```

up to Morita equivalence.  These algebras have respectively one, two, and
three indecomposable modules.  The first two have no three-element support.
For `kA_2`, the full set of its three indecomposables is the unique
three-element support; it is faithful and closed under both quotients and
submodules.  Thus the faithful degree-three counts in (4) are respectively
`0,0,1` on both sides.

This argument treats the disconnected algebra `k x k` inside the same
small-core classification.  No separate block-product step and no full
Dynkin profile theorem are needed.

### 3. The strict branch `v(B)<d(B)<3`

The only possibility in (3) is

```text
v(B)=1,                    d(B)=2.                       (5)
```

After Morita basicization, `B` is a local basic representation-finite
algebra.  Its one-vertex Gabriel quiver has at most one loop: if it had two
or more, the factor by the square of the radical would have the
representation-infinite two-loop radical-square-zero algebra as a factor.
Thus

```text
B is isomorphic to k[x]/(x^ell)
```

for some positive integer `ell`.  The indecomposable modules of lengths
`1,...,ell` all embed in the regular module, so they are precisely the
indecomposable torsionless modules.  Hence `d(B)=ell`.  Equation (5) forces
`ell=2`.

The algebra `k[x]/(x^2)` has only two indecomposable modules.  Its faithful
degree-three counts are therefore zero on both sides.  This proves (1).

### 4. Annihilator summation

Every closed support `C` has a unique annihilator `I`.  Inflation identifies
the annihilator-`I` stratum with the faithful closed supports of `A/I`,
without changing cardinality.  Therefore

```text
|L_*^3(A)| = sum_(I two-sided ideal of A) f_*^3(A/I),
                                                    *=Q,S.   (6)
```

Substituting (1) into (6) gives (2), and in particular
`|L_Q^3(A)|=|L_S^3(A)|`.

## Relation to the previous repair and to other field regimes

The previous repaired proof was organized simultaneously for degrees three
and four.  Its induction and disconnected-product machinery are needed for
the degree-four convolution.  They are unnecessary at degree three after
the sharper classification above.

The algebraically closed hypothesis enters exactly in the collapse of the
hereditary two-simple branch to `k x k` and `kA_2`, and in the elementary
one-vertex presentation.  Over a non-algebraically-closed field, a hereditary
algebra with two simples and core size two may instead have valued type
`B_2` or `G_2`; those rank-two species are the genuine remaining boundary
for extending this particular proof.

## Canonical implications

- The bottom-degree-three part of `op-invariance:7` has the direct factor
  formula (2).  Its proof needs neither a connected/disconnected split,
  induction, the full Dynkin theorem, nor the full Nakayama profile theorem.
- The degree-four repair and its block-product argument are unchanged.
- The manuscript's five-family classification remains `refuted`, and its
  displayed local degree-three formula remains `unverified`; formula (2) is
  a different, correct factor enumeration.
