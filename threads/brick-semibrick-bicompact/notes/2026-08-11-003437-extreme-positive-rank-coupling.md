# Extreme strata require positive-rank control from both sides

Date: 2026-08-11T00:34:37+09:00
Agent: codex

## Result

Continue with a minimum-rank survivor in weighted-projective-line type whose
t-structure `(U,V)` has the finite preaisle and copreaisle presentations
supplied by a transported bicompact HRS t-structure. Write its heart as `B`,
and let

```text
a = min {i | vect(X)[i] intersect B != 0},
b = max {i | vect(X)[i] intersect B != 0}.
```

Split a finite copreaisle generator and a finite preaisle generator into
shifted sheaves:

```text
C = direct-sum C_s[d_s],
G = direct-sum G_t[e_t].
```

Then

```text
some C_s has positive rank and d_s >= a+1,
some G_t has positive rank and e_t <= b-1.
```

Thus the lowest vector-bundle stratum is necessarily controlled by
positive-rank data from the coaisle, and the highest stratum by
positive-rank data from the aisle. A residual counterexample cannot be a
higher-width heart whose extreme strata are coupled to the opposite side
only through torsion sheaves.

## Lower extreme

Use the finite-perpendicular formula of claim 27:

```text
H_a(U) = {E in coh X |
          Hom(E,C_{>=a+1})=0,
          Ext^1(E,C_{>=a+2})=0}.
```

Suppose every sheaf summand of `C_{>=a+1}` were torsion. Let `c_x` be the
twist at any closed point `x`. Elagin proves that `c_x` acts as the identity
on every torsion sheaf and is an exact autoequivalence of `coh X`; see
arXiv:2407.01207v3, source lines 1149--1167. Therefore both perpendicular
conditions above are invariant under `c_x`, so

```text
c_x(H_a(U)) = H_a(U).
```

Its wide closure `W_a` is invariant as well. By definition of `a`, it
contains a nonzero vector bundle. Elagin's big-subcategory criterion says
that a thick abelian subcategory containing a vector bundle and invariant
under one twist is big; see source lines 1322--1358. Hence `W_a` and
`thick(W_a)` are big. Every big triangulated subcategory is admissible
(source lines 1282--1306), contradicting claim 26. Consequently
`C_{>=a+1}` has a positive-rank summand.

## Upper extreme

The dual finite-perpendicular formula is

```text
H_b(V) = {E in coh X |
          Hom(G_{<=b-1},E)=0,
          Ext^1(G_{<=b-2},E)=0}.
```

If all summands of `G_{<=b-1}` were torsion, the same twist argument would
make `H_b(V)` and its wide closure twist-invariant. The latter contains a
vector bundle because `vect(X)[b] intersect B` is nonzero. It would again be
big and admissible, contradicting the dual part of claim 26. Thus
`G_{<=b-1}` has a positive-rank summand.

## Closure under the minimum-rank reduction

The finite preaisle/copreaisle condition used here survives every compatible
admissible recollement. If a projection functor `p` gives an induced factor
aisle and `U=Susp(G)`, applying `p` to finite constructions shows that the
factor aisle is `Susp(pG)`; the reverse inclusion holds because the induced
aisle is a preaisle containing `pG`. The copreaisle argument is dual.
Together with claim 20's descent of the finite two-sided boundary, this
justifies choosing the minimum-rank survivor inside the finitely controlled
class originating from a bicompact HRS pair.

## Scope

The positive-rank summands need not themselves be exceptional, and their
presence does not yet make the extreme homology cores admissible. The result
does rule out the torsion-only control mechanism that produces ordinary
tube obstructions. The next local question is whether the adjacent
positive-rank controllers can be used, through their Hom/Ext perpendiculars,
to produce an exceptional Ext-projective or a finite vector-bundle cycle.

## Canonical implications

- Both extreme homology cores of a minimum-rank transported bicompact
  survivor are genuinely coupled to positive-rank data on the opposite side
  of the t-structure.
- If the lower copreaisle controller or upper preaisle controller were
  torsion-only, the corresponding core would be big and admissible, which is
  impossible.
- The remaining weighted-line obstruction is therefore two-sided at the
  vector-bundle level, not merely at the abstract simple-boundary level.
