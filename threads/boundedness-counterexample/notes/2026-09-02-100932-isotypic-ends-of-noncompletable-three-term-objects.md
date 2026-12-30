Date: 2026-09-02T10:09:32+09:00
Agent: claude
Type: proof

# Non-completable three-term presilting objects in rank two have isotypic end terms

## Scope

`A` is a finite-dimensional algebra over a field with two simple modules
`S_0,S_1` and indecomposable projectives `P_0,P_1`; `T=K^b(proj-A)`.  A
three-term presilting object is a minimal complex of projectives

```text
X = ( P^{-2} --d^{-2}--> P^{-1} --d^{-1}--> P^0 )
```

with radical differentials, normalized so that `A>=X>=A[2]`.  Notation and
results of
[2026-09-02-100046-three-term-completion-via-two-term-minimality.md](2026-09-02-100046-three-term-completion-via-two-term-minimality.md)
(claim 53) are used: `S(X)` is the set of two-term silting objects `U` with
`H^0(X)` in `T_U=Fac H^0(U)`.

## Result

**Theorem G.**  Let `n(A)=2` and let `X` be a non-completable three-term
presilting indecomposable object of `T`.  Then

```text
P^0 in add(P_a)   and   P^{-2} in add(P_b)
```

for indecomposable projectives `P_a,P_b` (possibly equal): the first and the
last term of `X` are each isotypic.  Moreover `H^0(X)` lies in the
maximal proper torsion class `{}^{perp}S_{1-a}`, and the two-term silting
object `mu^-_{P_{1-a}}(A)`, the left mutation of `A` at `P_{1-a}`, is the
top of the infinite descending chain of Corollary E of claim 53.

**Corollary H.**  In rank two, every three-term summand of an oversized
presilting object, normalized as above, has isotypic first and last terms;
by claim 52 all its summands are non-completable, so by
Adachi--Iyama--Reiten every summand is a minimal complex of length at least
three.

## Evidence

### Proof of Theorem G

*Top term.*  By Corollary E of claim 53, `N=H^0(X)` is nonzero and `S(X)`
is a nonempty up-set of `2-silt A` without minimal element, so it contains
some `U<A`.  By Corollary B of claim 53 the order on `2-silt A` is
inclusion of the torsion classes `T_U`, and `T_U` is a proper torsion
class.  A proper torsion class is contained in `{}^{perp}S_j` for some
simple `S_j`: if `S_j` is not in `T_U` (some simple is missing, since
`T_U` is proper and closed under quotients), then no module of `T_U` maps
onto `S_j`, because torsion classes are closed under quotients.  The
classes `{}^{perp}S_j` are functorially finite, namely `T_{U^{(j)}}` for
`U^{(j)}=mu^-_{P_j}(A)` (this mutation replaces `P_j` by the cone of its
minimal left `add P_{1-j}`-approximation; its torsion class is the unique
maximal torsion class not containing `S_j`).  Hence `U<=U^{(j)}` and, `S(X)`
being an up-set, `U^{(j)}` lies in `S(X)`: `Hom(N,S_j)=0`.  Both `j` cannot
occur, since then `top N=0` and `N=0`.  So `Hom(N,S_j)=0` for exactly one
`j`; put `a=1-j`.  Because `d^{-1}` is a radical map, its image lies in
`rad P^0`, and `top N = top P^0`.  Thus `top P^0` is in `add S_a`, that is
`P^0` is in `add P_a`.

*Bottom term.*  The functor `(-)^* = Hom_A(-,A)` is an anti-equivalence from
`K^b(proj-A)` to `K^b(proj-A^{op})` with `Hom(X,Y[i])` isomorphic to
`Hom(Y^*,X^*[i])`, so it preserves presilting and silting objects, hence
partial silting objects, and `X^*` is non-completable.  The complex
`X^*[2]` has terms `(P^0)^*, (P^{-1})^*, (P^{-2})^*` in degrees `-2,-1,0`,
radical differentials, and satisfies `A^{op}>=X^*[2]>=A^{op}[2]`.  The
first part applied over `A^{op}` shows that `(P^{-2})^*` is isotypic, hence
so is `P^{-2}`.

*The chain.*  Every element of `S(X)` other than `A` lies below a co-atom
in `S(X)`, and `U^{(1-a)}` is not in `S(X)`; so the chain of Corollary E
starts `A>U^{(a')}>...` with `a'=1-a`.

### Proof of Corollary H

Claim 52 makes every summand non-completable, and a two-term presilting
object is a direct summand of a two-term silting object
(Adachi--Iyama--Reiten, arXiv:1210.1036v3, Proposition `silt2.28`(a), TeX
lines 1746--1753), so every summand normalized to `A>=Y>=A[l]` has
`l>=2`.  Theorem G applies to the summands with `l=2`.

### Consequences for the search

- In the enumeration convention of claims 48--50 (terms in degrees
  `0,1,2`), only shapes whose first and last terms consist of copies of a
  single indecomposable projective can carry a non-completable three-term
  rigid object.  This removes the mixed-end shapes from the
  non-primitive-class hunt and from any future three-term enumeration.
- The next constraint in the chain is `Hom(N,B_1)=0` for the brick label
  `B_1` of the second step, which depends on the algebra; it can be tested
  by the engine for any candidate but is not a shape condition.

## Canonical implications

- In rank two, every three-term summand of an oversized presilting object
  has isotypic first and last terms, and every summand has length at least
  three.
