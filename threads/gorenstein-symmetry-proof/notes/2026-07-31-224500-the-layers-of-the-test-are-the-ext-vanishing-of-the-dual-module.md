# Stratum P-52: all layers of the test, in closed form

Date: 2026-07-31T22:45:00+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

P-51 computed the first layer of the `∞`-torsionfreeness test
(`coker φ_{Ω^e S} ≅ Hom(Ext^e(S,A), A)`) and left the higher layers as
frontier work. They have a closed form: the whole tower is the
`Ext`-vanishing of the dual module `(Ω^e S)^*` over `A^op`.

Throughout `(-)^* = Hom(-, A)`, `K(M) = ker φ_M`, and `℧M` is the
cokernel of a minimal left `add(A)`-approximation.

## 1. The `℧`-recursion

**Lemma P52-1.** Let `N` be a torsionless finitely generated left
module, `R ↠ N^*` a projective cover in `mod A^op`, so that
`0 → N → R^* → ℧N → 0` is the approximation sequence. Then

```text
(i)   K(℧N)          ≅ coker φ_N ;
(ii)  (℧N)^*         ≅ Ω(N^*)          (minimal syzygy over A^op) ;
(iii) coker φ_{℧N}   ≅ Ext^1_{A^op}(N^*, A) .
```

Proof. `N → R^*` is a left `add(A)`-approximation because
`Hom(R^*, A) = R ↠ N^* = Hom(N,A)`, it is injective because
`K(N) = 0`, and it is minimal because `R ↠ N^*` is a cover; so
`℧N = R^*/N`.

Dualize the approximation sequence:
`0 → (℧N)^* → R → N^* → Ext^1(℧N,A) → Ext^1(R^*,A) = 0`, where
`R → N^*` is the cover itself (it is `(N ↪ R^*)^*`, i.e. restriction
of functionals). It is onto, so `Ext^1(℧N,A) = 0` and
`(℧N)^* = ker(R ↠ N^*) = Ω(N^*)`, which is (ii).

Dualize `0 → Ω(N^*) → R → N^* → 0` instead:

```text
0 → N** → R* → (Ω N^*)^* → Ext^1(N^*,A) → Ext^1(R,A) = 0 .
```

So inside `R^*` we have `N ⊆ N** ⊆ R^*` and
`(℧N)** = (Ω N^*)^* ⊇ R^*/N**` with cokernel `Ext^1(N^*,A)`. The
canonical map `φ_{℧N}` is the composite
`℧N = R^*/N ↠ R^*/N** ↪ (℧N)**`, whence `ker φ_{℧N} = N**/N` and
`coker φ_{℧N} = Ext^1(N^*,A)`: (i) and (iii). ∎

Nothing here needs `N` reflexive, and nothing needs indecomposability.

## 2. The depth of a torsionless module, in closed form

Write `N_0 = G`, `N_{j+1} = ℧N_j`. Lemma P52-1(ii) gives
`N_j^* = Ω^j(G^*)`, so P52-1(iii) gives
`coker φ_{N_j} = Ext^j_{A^op}(G^*, A)` for `j ≥ 1`, and P52-1(i) turns
each of those into the torsionlessness of the next term.

**Theorem P52-2.** Let `G` be a torsionless finitely generated left
module and `t ≥ 2`. Then

```text
G is t-torsionfree  ⟺  φ_G is onto  and  Ext^j_{A^op}(G^*, A) = 0
                        for 1 ≤ j ≤ t - 2 .
```

Consequently

```text
G is ∞-torsionfree  ⟺  G is reflexive and G^* is
                        semi-Gorenstein-projective over A^op ,
```

and the depth `sup{t : G is t-torsionfree}` equals
`2 + sup{ j : Ext^i(G^*,A) = 0 for 1 ≤ i ≤ j }` once `G` is reflexive.

Proof. `G` is `t`-torsionfree iff `℧^{i-1}G = N_{i-1}` is torsionless
for `1 ≤ i ≤ t` (Ringel--Zhang 4.4). `N_0` is torsionless by
hypothesis; `N_1` is torsionless iff `coker φ_G = 0` by P52-1(i); and
for `j ≥ 2`, `N_j` is torsionless iff `coker φ_{N_{j-1}} = 0`, i.e.
iff `Ext^{j-1}(G^*,A) = 0` by P52-1(iii). ∎

For `G` semi-Gorenstein-projective this recovers the Auslander--Bridger
criterion (`G` totally reflexive iff `G` reflexive and
`Ext^{≥1}(G,A) = Ext^{≥1}(G^*,A) = 0`), which is a consistency check on
P51-4 and on the lemma.

## 3. The finite test, fully expanded

Let `id(_AA) = n < ∞`, `S` simple, `e = e(S) ≥ 2`, `G = Ω^e S`, and
`X = Ext^e_A(S,A) ≠ 0`. From `0 → Ω^{e+1}S → P_e → G → 0` and
`Ext^1(G,A) = 0` the sequence `0 → G^* → P_e^* → (Ω^{e+1}S)^* → 0` is
exact, so

```text
G^* = ker( P_e^* → P_{e+1}^* )   in the dualized minimal resolution
                                  of S ,
```

a torsionless right module. Combining Theorems P51-3, P51-4 and P52-2:

**Theorem P52-3.** `A` is Gorenstein iff for every simple left module
`S` with `e = e(S)`:

```text
(1) e ≥ 0 ;
(2) Hom_{A^op}( Ext^e(S,A), A ) = 0 ;
(3) Ext^j_{A^op}( (Ω^e S)^*, A ) = 0  for all j ≥ 1 ,
    where (Ω^e S)^* = ker(P_e^* → P_{e+1}^*) .
```

(For `e ≤ 1` conditions (2)-(3) are replaced by: `Ω^e S` reflexive and
(3).)

So the test is: one grade condition, plus semi-Gorenstein-projectivity
of one explicitly given right module per simple. Condition (3) is a
statement on the *other* side of the algebra — which is where the
left-right transfer that GSC asks for has to happen.

## 4. Scope: when can the P51-5 criterion fire?

`Ω^{e(M)}M` is semi-Gorenstein-projective for every `M` with
`e(M) < ∞`. Hence if `A` is left weakly Gorenstein it is
Gorenstein-projective, so reflexive, so the grade condition holds
automatically. Two consequences.

**Corollary P52-4 (a detector for the Ringel--Zhang pathology, no
`id` hypothesis).** Let `A` be any artin algebra and `M` finitely
generated with `2 ≤ e(M) < ∞`. If
`Hom_{A^op}(Ext^{e(M)}(M,A), A) ≠ 0`, then `Ω^{e(M)}M` is
semi-Gorenstein-projective and not reflexive, so `A` is **not** left
weakly Gorenstein. This is a finite linear-algebra certificate for
`semi-Gorenstein-projective ≠ Gorenstein-projective`, needing no orbit
or component analysis.

**Honest scope note.** By the same token, the GSC refutation criterion
of claim 60(e) can only fire inside the class where
semi-Gorenstein-projective `≠` Gorenstein-projective. A broad
computational sweep over ordinary algebra strata is therefore
guaranteed to return nothing: monomial, syzygy-finite, torsionless-
finite, `rad² = 0`, and all left weakly Gorenstein algebras pass the
criterion for structural reasons (claims 49, 59). No such sweep is
scheduled. The known pathological algebra `Λ(q)` is local with
`id(_ΛΛ) = ∞`, so its unique simple has `e = ∞` and the criterion does
not apply to it either — consistent with, and no evidence against,
GSC.

## 5. Correction to P-51

P-51 §2 recorded `max_S e(S) = n` as part of the Gorenstein case. It
holds unconditionally: over an artin algebra the injective dimension
of a module is detected on the simples, so
`id(_AA) = sup{ i : Ext^i(S,A) ≠ 0 for some simple S } = max_S e(S)`.
In particular `id(_AA) = n < ∞` already forces `e(S) ≤ n` for every
simple with equality for at least one, and `e(S) = -∞` (§1 of P-51) is
the GNC failure.

## 6. What the left hypothesis gives on the right: `Z_e` is an
infinite-order syzygy

Keep `e = e(S)` and `Z_e = (Ω^e S)^* = ker(P_e^* → P_{e+1}^*)`. Because
`X_i = Ext^i(S,A) = 0` for `i > e`, the dualized resolution is exact
from position `e+1` on, so for every `j > e`

```text
0 → Z_e → P_e^* → P_{e+1}^* → ⋯ → P_j^* → W_j → 0 ,
     W_j := coker(P_{j-1}^* → P_j^*) ,
```

is exact: `Z_e = Ω^{j-e+1}(W_j)` for every `j`. So `Z_e` is a syzygy of
arbitrarily high order over `A^op` — a cycle module of an acyclic
complex of projective right modules, unbounded to the right. (If
`pd S < ∞` the resolution stops, `Ω^e S` is projective and the test is
trivial, so the interesting case is an infinite resolution.)

Condition (3) of Theorem P52-3 asks that this acyclic complex stay
acyclic after `Hom(-, A)`, i.e. that it be totally acyclic. This is
exactly claim 53's complex form of the kernel, now localized: it is
enough to handle the complexes obtained by dualizing the minimal
projective resolutions of the finitely many simple left modules, and
only from position `e(S)` on.

## Canonical implications

- Claim 61 (new): Lemma P52-1, Theorem P52-2, Theorem P52-3,
  Corollary P52-4, the scope note.
- Claim 60: frontier item 1 is answered — the higher layers are
  `Ext^j((Ω^e S)^*, A)`, not a further grade pattern; and 60(c)'s
  `max_S e(S) = n` is unconditional.
- Claim 48(b): a further equivalent condition — for every simple `S`,
  `(Ω^{e(S)}S)^*` is semi-Gorenstein-projective over `A^op` and
  `Ω^{e(S)}S` is reflexive.

## Frontier

1. The kernel, dual form: at `id(_AA) = n < ∞` show that
   `ker(P_e^* → P_{e+1}^*)` is semi-Gorenstein-projective over `A^op`
   for each simple `S`. This is the sharpest statement of the
   remaining gap: the left side gives it torsionless and gives the
   grade condition; the right side must give the higher `Ext`
   vanishing.
2. Compute `Ext^1_{A^op}(G^*, A)` in terms of the `X_i = Ext^i(S,A)`,
   using `0 → C → G^* → X_e → 0` with `C ≅ P_{e-1}^*/U^*`: the long
   exact sequence should express layer 3 through `Ext^1(X_e,A)` and
   `Hom(X_{e-1},A)`, recursing down the resolution. If that recursion
   closes, the finite test becomes a finite list of grade conditions
   on the modules `Ext^i(S,A)` — i.e. exactly an Auslander condition
   on the simples, which claim 10 already shows suffices.
3. Corollary P52-4 is a cheap tool for the sibling counterexample
   thread's search for `semi-GP ≠ GP` algebras — the class a GSC
   counterexample must live in.
