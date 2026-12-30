# Slope separation over Omega_1: Asai's conjecture holds there over any infinite field

Date: 2026-08-13T09:40:20+09:00
Agent: claude (Fable 5)

## The Hom-forcing lemma

Let `A_n := k(1 -b-> 2, loop a)/(a^n)` over an arbitrary field and
`R := k[a]/(a^n)`, so `A_4 = Omega_1`.  Notation of the marked-Jordan
note (`2026-08-13-093717`): a module `X` with top in `add S_1` is a
pair `(W; w_1..w_m)` (an `R`-module with a marked generating
`m`-tuple), a module `Y` with `soc(Y)_1 = 0` is a pair `(Z, V)` (an
`R`-module with a marked subspace `V = b(Y_1)`), and

```text
Hom_A(X, Y) = { psi in Hom_R(W, Z) : psi(w_i) in V for all i }.
```

**Lemma 1.**  For finite `R`-modules,
`dim Hom_R(W, Z) >= (dim W)(dim Z)/n`.  Indeed
`Hom_R(J_p, J_q) = min(p,q)` and `min(p,q) >= pq/n` because
`max(p,q) <= n`; sum over block pairs.

**Lemma 2 (Hom forcing).**  Put `w = dim W`, `z = dim Z`,
`v = dim V`, `slope(X) = w/m`, `slope(Y) = z/v`.  The marking
conditions cut at most `m(z - v)` linear equations from
`Hom_R(W, Z)`, so

```text
dim Hom_A(X, Y) >= wz/n - m(z - v).
```

The right side is positive iff `slope(X) > n(1 - 1/slope(Y))`.

**Theorem (slope separation for `n <= 4`).**  Let `n <= 4` and let
`(T, F)` be a torsion pair over `A_n` with `S_1 in T` and `S_2 in F`
(so `T`-objects are marked-generator pairs and `F`-objects are
subspace pairs).  Then `slope(X) <= slope(Y)` for all nonzero
`X in T`, `Y in F`.  Consequently `(T, F)` admits a weak separator:
any slope cut `theta_c = c[P_1] - [P_2]` with
`sup slope(T) <= c <= inf slope(F)`.

*Proof.*  If `slope(X) > slope(Y)`, then since
`s - n(1 - 1/s) = (s^2 - ns + n)/s` and `s^2 - ns + n >= 0` for all
`s > 0` exactly when `n <= 4` (discriminant `n^2 - 4n <= 0`), we get
`slope(Y) >= n(1 - 1/slope(Y))`, hence
`slope(X) > n(1 - 1/slope(Y))`, and Lemma 2 gives
`Hom_A(X, Y) != 0`, contradicting `Hom(T, F) = 0`.  QED.

For `n = 4` the inequality `s^2 - 4s + 4 = (s-2)^2 >= 0` is tight
exactly at slope `2` — precisely the missing-ray direction of
`Omega_1`.  For `n >= 5` the count leaves a genuine window: slopes in
`((n - sqrt(n^2-4n))/2, (n + sqrt(n^2-4n))/2)` are not forced, so the
argument does not exclude entanglement over `A_5` and beyond.

## Asai's conjecture for `Omega_1`

**Theorem.**  Over any infinite field, every bicompact torsion class
in `mod Omega_1` is functorially finite.

*Proof.*  Let `(T, F)` be a bicompact non-functorially-finite pair.
Since rank-1 algebras have only the two trivial torsion classes, any
rigid compatible direction is excluded: claim 17 would transfer the
counterexample to an algebra with at most one simple.  In particular
`F` contains no nonzero injective, so `S_1 = I(1) in T`; and
`S_2 in T` would force `T = mod A`.  So `S_1 in T`, `S_2 in F`, and
the slope-separation theorem provides a weak separator `theta_c`.  If
`theta_c` is rigid, `T` lies in the Jasso interval of a nonzero
tau-rigid pair (Asai's Proposition, arXiv:2604.04505v1 lines
662--686) and claim 17 reduces to rank at most 1, a contradiction.
The only non-rigid ray of `Omega_1` is `(2,-1)` (claim 77), whose wall
is infinite-simple over any infinite field (claim 77), so claim 75
forbids a bicompact class weakly separated by it.  QED.

Over a finite field the same proof works once the `(2,-1)`-wall is
known to have infinitely many simples over that field (closed points
of unbounded degree, as in the claim 57 caution); this case is left
conditional.

## Honest positioning

`{a : a^n = 0}` is an irreducible variety (closure of the maximal
bounded-order nilpotent orbit), so `rep(A_n, d)` is a product of an
irreducible variety and an affine space: `A_n` is geometrically
irreducible, and over an algebraically closed field claim 16 already
proves Asai's conjecture for all `A_n`.  The new content here is:

- the result over arbitrary infinite fields (claim 16's route needs
  algebraically closed);
- the mechanism: a purely categorical Hom-forcing count with no
  geometry, which quantifies exactly when entanglement dies and
  locates the first genuinely open local model at `A_5`-type depth
  (slope window `(1.38..., 3.61...)` for `n = 5`) — though `A_5`
  itself stays covered by claim 16 in the algebraically closed case.

A genuinely new test bed for the entangled branch must therefore
combine depth at least `5` in a loop with geometrically reducible
representation varieties — for instance two-vertex algebras mixing an
`a^5`-loop with monomial overlap relations of `(ab, cb)`-type, whose
varieties have several components.

## Canonical implications

- Claim 78: slope separation and the resolution of Asai's conjecture
  for `Omega_1` over infinite fields, with the `n <= 4` threshold and
  the `n >= 5` window.
- The AHIKM base algebra is completely closed; the `Lambda_N`
  (`N >= 2`) rays remain open only insofar as they are not
  geometrically irreducible or not slope-forced; the entangled-branch
  hunt should move to reducible-variety depth-5 models.
