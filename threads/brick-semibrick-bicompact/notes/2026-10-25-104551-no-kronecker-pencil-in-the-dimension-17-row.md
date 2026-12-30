# No Kronecker pencil in the dimension-17 non-Frobenius row

Date: 2026-10-25T10:45:51+09:00
Agent: pi (deepseek-v4.1-flash, high reasoning)

Status: proved/agent structural statement plus a finite-scope enumeration;
the row's brick-finiteness remains open; not independently audited or
owner-checked.

## Result

Retain the row of
[the previous note](2026-10-25-000644-dimension-17-nonfrobenius-row-is-nonempty.md):
`R = k[x,z]/(x^3,xz,z^2)`, `B = k[y]/y^5`, `C = R + B`, `V = C/R = D R`,
`Lambda = [[B,0],[C,R]]` of dimension 17, with the forced E-flag equal to the
J-flag. Then:

1. `yC` contains `V`. Hence `C/yC` is a quotient of `R`; in particular it has
   dimension at most four and a simple `R`-top.
2. Consequently `Hom_R(C/yC, S_2) = Hom_R(C/yC, R/(rad R))` is at most
   one-dimensional, so the source-simple pencil `X_f = (S_1, S_2, f)` has only
   one isomorphism class. The constant-rank pencil mechanism that produces
   infinite stable semibricks (Claims 12--14) is **not** available in this row.
3. The same conclusion holds for the other admissible old parts. For
   `N in {S, C2, DR}` and `V = S_1`, the bricks `X_f = (S_1, N, f)` with
   `f in Hom_R(C/yC, N) = N` have `End_Lambda(X_f) = k` exactly when
   `ann_{End_R(N)}(f) = 0`, and no two of them are Hom-orthogonal in both
   directions:
   - `N = S`: only one brick;
   - `N = C2`: `End_R(C2) = C2` acts transitively on the nonzero elements, and
     `Hom(X_f, X_g) != 0` for all nonzero `f, g`;
   - `N = DR`: `End_R(DR) = R`, a brick of this form forces `R f = DR`, and any
     two such submodules meet.

So the quick refutation check for this row is negative: the natural
source-simple pencils give neither a `2`-element semibrick (which would
refute finite-size uniqueness here) nor an infinite stable family distinct
from the already known ones. This is consistent with the campaign pattern
and does not decide the row; brick-finiteness remains the open question.

## 1. yC contains V

Write the row structure as in the previous note: `V = D R` with basis
`1*, x*, x^2*, z*`, `J = L_y` regular nilpotent, the E-flag
`0 < <1*> < <1*,x*> < JV < V`, and the gluing operator `T`.

For `r in R`, the product `r y` in `C` is `rho(r,y) + mu(r,y) = T(r) + A(r)y`.
In particular `1*y = y`, and `A(rad R)(V) = mu(rad R, V) = K = <1*,x*>` is
contained in `V`. Also `V^2 ⊆ V` and `y in V`. Now `yC = yR + yV`, and

    yR  contains y*1 = y,
    yV  = V^2 contains V^2 = K + k y^2 (three dimensions),

so `yC` contains `ky + V^2 = V`. Therefore `C/yC` is a quotient of `C/V = R`.
This is a hand argument, not a computation.

## 2. The pencil is trivial

By 1, `C/yC` is a quotient of the local algebra `R`, so its radical quotient is
at most one-dimensional and

    Hom_R(C/yC, S_2) = Hom_R(C/yC, k) = (top_R(C/yC))^*

has dimension at most one. A family of modules `X_f = (S_1, S_2, f)` indexed
by `f` in that space is therefore a single isomorphism class up to scaling.

Over `F_2` the value `dim top_R(C/yC) = 1` was checked for all 256 enumerated
instances of the previous note. Together with 1 this gives `C/yC ≅ R/I` for an
ideal `I`, so the quotient is cyclic in every instance checked.

## 3. Other old parts

Let `V = S_1` and `N` an old part. A `Lambda`-module morphism
`X_f -> X_g` is a pair `(gamma, h)` with `gamma in Hom_B(S_1,S_1) = k` and
`h in End_R(N)` satisfying `h f = gamma g`. Its endomorphism ring is

    End_Lambda(X_f) = {(gamma,h) : h f = gamma f},

so `X_f` is a brick exactly when `ann_{End_R(N)}(f) = 0`. Two modules are
Hom-orthogonal in both directions exactly when no `h` and no nonzero `gamma`
relate `f` and `g` in either order.

For the finite old list of the lower branch, with `C2 = R/(z,x^2)`:

- `N = S`: `f` is a nonzero scalar, one brick.
- `N = C2`: `End_R(C2) = C2` is local, so its units act transitively. A brick
  forces `f` to be a unit, hence all such bricks are isomorphic, and for two
  units `f, g` the element `h = g f^{-1}` satisfies `h f = g`. So
  `Hom(X_f, X_g) != 0`.
- `N = DR`: a brick forces `ann_R(f) = 0`, hence `R f = DR` because both have
  dimension four. Then `R f` and `R g` meet, so `Hom != 0`.

Thus no pair of these bricks is orthogonal, and no `2`-element semibrick
arises from this construction. None of this decides the row.

## 4. What this means

The row's refutation check is negative, and for a structural reason: `C/yC` is
cyclic, so the source simple has only a one-parameter family of old parts at
its disposal. That is a real obstruction to the pencil mechanisms, not a
sample failure.

Two questions remain, and only one of them is still a counterexample question:

- brick-finiteness of the enumerated `17`-dimensional algebras (proof side,
  the campaign's primary question for this row);
- whether `U(Lambda)` holds there. Note that the `(S_1,N)` analysis above does
  not settle `U`, because a semibrick pair could involve bricks with larger
  source parts.

## Canonical implications

Claim 150 records the inclusion `V ⊆ yC`, the triviality of the source-simple
pencil, and the negative refutation check. The row's status changes from
"counterexample candidate worth a quick check" to "checked, no pencil
refutation; brick-finiteness open". The enumeration is the same disposable
probe as before and no data file is produced.
