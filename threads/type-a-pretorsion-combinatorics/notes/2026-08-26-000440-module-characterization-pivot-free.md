Date: 2026-08-26T00:04:40+09:00
Agent: codex
Type: theory

# Module-theoretic characterization of pivot-free pretorsion theories

## Scope

Let `A=A_n=k(1->...->n)` over an arbitrary field.  Let `(T,F)` be a
pretorsion theory in `mod A`, put `Z=T intersect F`, and let `e(T,F)` be the
new-row-pivot statistic of `type-a-pretorsion-combinatorics:1`.  For an
additive subcategory `C`, write `simp(C)` for the set of isomorphism classes
of simple `A`-modules which belong to `C`.

The result below characterizes the already defined equioriented type-`A`
predicate.  It makes no claim about arbitrary orientations, where the
new-row-pivot statistic has not been defined.

## Result

**Theorem.**  For every pretorsion theory `(T,F)` in `mod A_n`,

```text
e(T,F)
 = #{simple S : S notin F}
 = #{simple S : S in T and S notin Z}.                (1)
```

Consequently the following conditions are equivalent.

1. `(T,F)` is pivot-free.
2. `F` contains every simple `A_n`-module.
3. `A_n/rad A_n` belongs to `F`.
4. `soc X` belongs to `F` for every `X in mod A_n`.
5. `simp(T)=simp(Z)`.

Thus pivot-freeness is intrinsic to the module-theoretic pair: it says that
passing from the first half `T` to the middle `Z` loses no simple module, or
equivalently that the second half contains the entire semisimple subcategory.
No row, column, cutoff, or recursive extension datum is needed in the
characterization.

The proof also uses the following general observation.

**Simple-coverage lemma.**  For a pretorsion theory `(T,F)` in the module
category of any finite-dimensional algebra,

```text
simp(mod A) = simp(T) union simp(F).                   (2)
```

A simple module may belong to both halves, but never to neither.

## Evidence

### 1. Every simple is in one of the two halves

Let `t=t_T` and `r=r_F`.  The trace--reject criterion for a pretorsion theory
gives

```text
r(X)=r(t(X))                                           (3)
```

for every module `X`.  If `S` is simple, then `t(S)` is either `0` or `S`,
and it is `S` exactly when `S in T`.  Likewise `r(S)` is either `0` or `S`,
and it is `0` exactly when `S in F`.

If `S notin F`, then `r(S)=S`.  Equation (3) rules out `t(S)=0`, because
`r(t(S))` would then be zero.  Hence `t(S)=S` and `S in T`.  Equivalently,
if `S notin T`, then `t(S)=0`, so (3) gives `r(S)=0` and `S in F`.  This proves
(2), without a type-`A` hypothesis.

### 2. A new row pivot is exactly an omitted simple

Write the cutoff coordinates of `(T,F)` as `(beta,alpha)`, and let
`S_d=M[d,d]`.  The column-membership rule gives

```text
S_d notin F  iff  alpha_d=d+1.                         (4)
```

Suppose `alpha_d=d+1`.  Since `(beta,alpha)` is a compatible pair, apply the
pretorsion pair criterion to the pivot row
`e=alpha_d-1=d`.  It gives automatically

```text
beta_d>=d,    beta_a!=d-1 for every a<d.               (5)
```

Equations (4)--(5) are precisely the three clauses saying that column `d`
has a new row pivot.  Conversely, the definition of a new row pivot includes
`alpha_d=d+1`, so the implication reverses.  Therefore

```text
column d has a new row pivot  iff  S_d notin F.        (6)
```

By the simple-coverage lemma, `S_d notin F` is equivalent to
`S_d in T-Z`.  Counting (6) over `d=1,...,n` proves (1).

The point is that the last two clauses in the combinatorial definition are
not independent extra conditions once the pair is known to be pretorsion:
they are exactly the compatibility consequences of the empty `d`th column.

### 3. The equivalent intrinsic forms

Formula (1) gives the equivalence of pivot-freeness, containment of every
simple in `F`, and `simp(T)=simp(Z)`.  Since `A_n` is split basic,

```text
A_n/rad A_n = direct sum_(d=1)^n S_d,
```

and `F` is additive and summand-closed, so (2) and (3) are equivalent.  If
`F` contains every simple, it contains every finite semisimple module and
hence `soc X` for every finite-dimensional `X`.  Conversely, take `X=S`
simple in condition 4.  This proves the equivalence with condition 4.

At `A_1`, the two pivot-free theories `(0,mod A_1)` and
`(mod A_1,mod A_1)` have their second half containing `S_1`; the excluded
theory `(mod A_1,0)` does not.  Thus the characterization includes the left
boundary without a special convention.

## Canonical implications

- Record the intrinsic formula (1) with the paired `q`-Gandhi enumerator.
- State the pivot-free target of the direct bijection as the pretorsion
  theories whose second half contains every simple module, equivalently whose
  first half and middle contain the same simples.
- Add the characterization to the equioriented theory map.  It is
  thread-specific and does not need promotion to the project foundations.
