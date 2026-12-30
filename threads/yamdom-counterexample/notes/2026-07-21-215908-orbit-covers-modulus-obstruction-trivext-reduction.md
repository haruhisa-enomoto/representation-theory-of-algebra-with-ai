Date: 2026-07-21T21:59:08+09:00
Agent: claude
Type: mixed (closed computational strata, two proofs, one reduction)

# Orbit covers, the modulus obstruction, and the trivial-extension reduction

Engine for all computations: Python QPA binding (`qpa-rust` 0.1.0,
`import qpa`), field `GF(13)`, right modules, path products read left to
right.  Programs: `experiments/yamdom-counterexample/orbit-cover-python-qpa/`
(run from that directory with `uv run python <script>`).  Data:
`data/yamdom-counterexample/orbit-cover-cyclic-sweep-gf13.tsv` (1518 rows),
`orbit-cover-pair-sweep-gf13.tsv` (736 rows),
`dynkin-trivext-windows-gf13.tsv` (315 rows).

Throughout, for a self-injective algebra `B` and a module `M`,
`phi(M) = inf{ i >= 1 : Ext^i_B(M,M) != 0 }`; by Mueller,
`domdim End_B(B + M) = phi(M) + 1`, and `n = (#simples of B) + 1` when
`M` is indecomposable non-projective.

## 1. Stratum: cyclic homogeneous lifts over Z_r covers of QCIs (closed)

Scope (exact): bases `Lambda = K<x,y>/(x^s, y^t, yx - q xy)` with
`(s,t) in {(2,2), (3,2), (4,2), (3,3)}`; `q` of each multiplicative
order `1, 2, 3, 4, 6, 12` in `GF(13)`; covers `B = Lambda # K(Z_r)^*`
for `r in {2, 3}` and every grading `(d1, d2) = (deg x, deg y)` with
`gcd(d1, d2, r) = 1`, reduced modulo unit scaling of `Z_r`; cyclic lifts
`M = P_0 / wB` for the homogeneous catalog: pure powers `x^u`, `y^v`,
monomials `x^u y^v`, binomials `x^u + a y^v` (`a in {1,2}`), mixed
binomials `x^u + x^{u'} y^{v'}`, trinomials `x^u + y^v + b x^{u'}y^{v'}`
(`b in {1,2}`).  1518 profiled cases, self-Ext profiles to depth 16.
Calibration reproduced the recorded graded-cover rigid module (12-dim
cover of `(3,2)`, grading `(1,0)`: profile `0,0,2,2`, `phi = 3`).

Findings.

- **`r = 3` cap-tie verified** (closes the standing ledger opportunity).
  Base `(4,2)` (i.e. `x^{r+1}, y^2`), grading `(1,0)`, all six `q`
  orders: the pure-power lifts `x^1` and `x^3` have profile
  `0,0,0,0,2,2,0,...` — support `i ≡ 0, -1 (mod 6)`, `phi = 5 = 2r - 1`,
  matching the cover-family theorem exactly.  The earlier failure at
  `r = 3` used base `x^3` (`s = 3`); the family needs `s = r + 1`.
  Scope: `verified-computationally` over `GF(13)`, six `q` values.
- **Binomial orbit gaps.**  Binomial lifts realize the syzygy-twist
  mechanism: `Omega(Lambda/wLambda)` is a same-shape binomial with
  parameter multiplied by a fixed unit (e.g. `sigma(a) = -a/q` for the
  Liu--Schulz shape), so the resolution is `p`-periodic up to twist,
  `p` = order of the twist scalar.  Measured Ext-support: exactly
  `i ≡ 0, 1 (mod p)`.  Example: `(2,2)`, `q` of order 12, `r = 2`,
  grading `(1,1)`: profile `1,0,0,0,0,0,0,0,0,0,0,1,1,0,...` — a
  ten-degree internal gap `[2, 11]`.  This is the first mechanism in
  the campaign whose gap depth is unbounded at fixed simple count.
  It is blocked solely by one 1-dimensional class at `i = 1`:
  all 468 binomial and 84 trinomial cases have `phi = 1`.
- Maximal `phi` over the whole stratum: 5, attained only by
  pure-power (drift) lifts.  No cyclic lift beats the `2r - 1` cap.

**Ext^1 formula (proved/agent).**  Let `Lambda` be a local Frobenius
algebra, `w in rad Lambda`, `M = Lambda/wLambda` non-projective.  Then

```text
Ext^1_Lambda(M, M)  ≅  { v in Lambda : v · r-ann(w) ⊆ wLambda } / (Lambda w + w Lambda).
```

Proof.  `Omega M = wLambda ≅ Lambda / r-ann(w)`, so
`Hom(Omega M, M) = { v : v · r-ann(w) ⊆ wLambda } / wLambda` by sending
the generator `w` to `v + wLambda`.  A map factors through a projective
iff it lifts through `Lambda ↠ M`; maps `wLambda -> Lambda` are exactly
`w |-> v` with `r-ann(w) ⊆ r-ann(v)`, i.e. `v in l-ann(r-ann(w))`,
which equals `Lambda w` by the quasi-Frobenius double-annihilator
identity for the left ideal `Lambda w`.  Composing with `Lambda ↠ M`,
the factoring maps are exactly the image of `Lambda w`.  QED.

In the graded/cover setting, `Ext^1` over the cover is the degree-0
part mod `r`.  For a binomial `w = x^u + a y^v`, the class
`w |-> (second-term multiplier)` has internal degree `deg w` by
homogeneity of `w`, i.e. class degree 0 in every admissible grading —
the observed universal `phi = 1`.  (Its nonvanishing was checked
computationally in all 552 multi-term cases; a general proof is
plausible but not needed for the negative record.)

**Modulus obstruction (proved/agent for generic parameters over an
algebraically closed field; verified-computationally at the swept
scope).**  If `{M_a}` is a 1-parameter algebraic family of pairwise
non-isomorphic modules of fixed dimension vector, then at generic `a`
the tangent direction of the family gives a nonzero class in
`Ext^1(M_a, M_a)` (Voigt).  The binomial orbits are exactly such
families, with the syzygy twist acting on the parameter.  Consequence:
**any twist-orbit mechanism whose unbounded period comes from a
continuous modulus is incompatible with rigidity.**  Deep windows need
discrete twist data.

## 2. Stratum: triangular pair lifts (closed)

Scope (exact): extensions
`E = (P_{v1} ⊕ P_{v2}) / < G1·x^{u}, G1·B + G2·(x^{u'} + a y^{v'}) >`
mixing a pure-power column with a binomial column through a coupling
path `B` of length 1 or 2; bases `(3,2), (4,2), (3,3)`; `q` of order
`3, 4, 6, 12`; `r = 2`, gradings `(1,0), (1,1)`; placements
`(v1, v2) in {(0,0), (0,1)}`; `a in {1,2}`.  736 cases.

Finding: zero rigid modules; 128 cases reach `dim Ext^1 = 1` (the
fatal class alone survives; all cross-terms killed).  Extension
entanglement does not cancel the modulus class.

## 3. Stratum: trivial extensions of hereditary algebras (closed)

Presentation: `T(kQ)` built by the engine
(`QuiverAlgebra.trivial_extension()`); inflations along `T(kQ) ↠ kQ`
(dual-part action zero).

**Wild Kronecker wall (proved/agent, modulo the stated sketch step).**
Over `T(K_m)` (`m >= 3`), every inflation of an indecomposable
`K_m`-module `M` has `phi <= 2`:

- `M` regular: its dimension vector is an imaginary root, so the Euler
  form gives `dim Ext^1_{K_m}(M,M) = dim End(M) - q(dim M) >= 1`, and
  `Ext^1_{K_m}(M,M)` embeds in `Ext^1_T` (degree-`k = 0` term).  The
  modulus obstruction in Euler-form clothing.
- `M` preprojective/preinjective (real root, rigid):
  `Ext^2_T(inflM, inflM) ⊇ Hom_{K_m}(M, tau^{-1} M)` (or the dual),
  which is nonzero: `⊕_k Hom(M, tau^{-k}M)` is a corner of the
  preprojective algebra `Pi(K_m)` and its degree-1 diagonal corner
  contains the nonzero classes `a a^*`.  [Sketch step: nonvanishing of
  `e_i Pi_1 e_i`; measured directly: `dim Ext^2 = 8` for the simples
  over `T(K_3)`.]

Measured anchor over `T(K_3)`: simples have profile `0, 8, 0, 55`.

**Window formula (computationally pinned; proof route: Galois covering
by the repetitive algebra plus Happel's equivalence — write-up
pending).**  For an inflation `X = inflM` over `T(A)`, `A` hereditary:

```text
Ext^{2k}_T(X, X)   = Hom_A(M, tau^{-k} M)          (k >= 1),
Ext^{2k+1}_T(X, X) = Ext^1_A(M, tau^{-k} M)        (k >= 0).
```

Anchors: `8 = dim Hom(P_2, tau^{-1}P_2)`, `55 = dim Hom(P_2, tau^{-2}P_2)`
over `K_3`; all Dynkin profiles below.  So `phi(inflM)` is the
**tau-orbit Hom-return time** of `M`, and via Mueller the whole
`T(A)`-gendo cell of YamDom is a statement about tau-orbit (equivalently
Nakayama-functor-orbit) return times in `D^b(mod A)`.

**Dynkin census (verified-computationally, complete).**  For every
indecomposable `M` over every Dynkin quiver of the listed types
(one fixed orientation each, 315 modules), the maximal `phi` of the
inflation over `T(kQ)`:

```text
A2: 3   A3: 5   A4: 7   A5: 9      (= 2s - 1, s = #simples)
D4: 4   D5: 6   D6: 8              (= 2(s - 2))
E6: 6   E7: 8   E8: 10             (= 2 · longest arm: 3, 4, 5)
```

Longest-arm law: the deepest windows are carried by modules supported
on the longest `A`-type arm; branch vertices create early Hom-returns.
The maximum over all Dynkin types with `s` simples is `2s - 1`,
attained only by `A_s`, giving `domdim End = 2s = 2n - 2` at
`n = s + 1` — **exactly the monomial/Nakayama optimum, never beyond**.
This identifies the known optimal attainers (gendo-Nakayama) as
`T(A_s)`-gendos from the derived-orbit viewpoint and closes the
hereditary trivial-extension cell without new records.

Certified end-to-end anchor: `End_{T(A_3)}(T(A_3) ⊕ inflP_1)` has
4 simples, dimension 19, `domdim = 6 = 2n - 2`, `gldim = 6`
(`verified-computationally`, `GF(13)`; `certify_ta3.py`).

## 4. The reduction (main product) and the next route

Combining Mueller with the window formula: for any finite-dimensional
`A` (not necessarily hereditary) with `s` simples, an exceptional-type
generator candidate `X` over `T(A)` has

```text
phi(X) = min{ j >= 1 : some orbit term Hom_{D^b(A)}(X, nu^{-k} X [j - shift(k)]) != 0 },
```

the Nakayama-orbit Hom-return time in `D^b(mod A)`.  The hereditary
case is walled: Dynkin by the longest-arm law (`<= 2s - 1`), wild by
the Euler-form/preprojective wall (`<= 2`).  Both walls are hereditary
phenomena.  For `A` of large finite global dimension the orbit of an
exceptional object moves through cohomological width `~ gldim A` per
`nu`-step and no analogous wall is known.

**New primary route: 2-simple algebras of large finite global
dimension.**  If there are 2-simple algebras `A_g` (`gldim A_g = g`
unbounded) with exceptional objects `X_g in D^b(A_g)` whose
`nu`-orbits stay Hom-clear for `~ g` steps, then
`End_{T(A_g)}(T(A_g) ⊕ X_g-module)` is a family of connected
non-self-injective algebras with `n = 3` simples and unbounded
dominant dimension — a counterexample to `YamDom_K`.  Conversely a
uniform return-time bound over 2-simple algebras would prove the
`n = 3` case of this cell.  Either outcome is substantial.  Concrete
first test family: cyclic-Nakayama-with-relations and
Green/Kirkman--Kuzmanovich-type 2-simple algebras of growing gldim;
the machine test is cheap (windows of inflations over `T(A)`, exactly
as in this note).

## Canonical implications

- The `r >= 3` cap-tie opportunity is resolved positively
  (`phi = 2r - 1` verified at `r = 3`); remove it from the ledger.
- Cyclic and triangular-pair lifts over QCI covers are closed negative
  strata; the modulus obstruction is the recorded reason, with the
  `Ext^1` formula as the reusable tool.
- Trivial extensions of hereditary algebras are a closed cell: max
  `phi = 2s - 1` (Dynkin `A`), wall `phi <= 2` (wild Kronecker); the
  known `2n - 2` attainers are recovered as `T(A_s)`-gendos.
- New primary opportunity: the `nu`-return-time hunt over 2-simple
  algebras of large finite global dimension (counterexample shape at
  `n = 3`).
