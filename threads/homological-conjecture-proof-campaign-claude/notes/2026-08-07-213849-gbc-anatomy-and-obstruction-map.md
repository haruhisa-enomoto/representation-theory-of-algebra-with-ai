# GBC anatomy: corner descent, the two walls, and the split-gap audit

Date: 2026-08-07T21:38:49+09:00
Agent: claude

## Corner descent (proved/agent, elementary)

Let `A` satisfy `(H1)` (`domdim A = infinity`), `e` its QF-3 idempotent,
`B = eAe`, and `M = eA` the generator-cogenerator over `B` with
`A ≅ End_B(M)` (double centralizer, `domdim >= 2`).  Mueller's theorem
turns `(H1)` into `Ext_B^{>=1}(M, M) = 0`.  Since `B` and `D(B)` are both
summands of `M`, this contains

```text
Ext_B^i(D(B), B) = 0 for all i >= 1,
```

the first Tachikawa hypothesis at the corner.  Symmetrically, `A` itself
is the QF-3 corner of `C = End_A(A + D(A))`, and `(H2)` is exactly the
corner-descended Tachikawa hypothesis of `domdim C = infinity`.  So GBC
is precisely `TC1` relativized to algebras of infinite dominant
dimension, matching the census disjunction `GBC <=> NC or TC1` — a
two-level Mueller ladder `B -> A -> C` with hypotheses at levels `A`
(via `B`-Ext) and `C`.  The ladder does not self-propagate: `(H2)_C`
(level three) is a strictly stronger unavailable hypothesis.

## The two walls

A complete proof of `GBC_all` must close both complementary strata:

1. Gendo-symmetric stratum (`B` symmetric, corner already self-injective):
   exactly symmetric `TC2_all` (previous note).  Wall: exclude a
   nonprojective `N` over symmetric `B` whose stable self-extension
   algebra is concentrated in Tate degrees `{-1, 0}`.
2. Non-self-injective-corner stratum: show `(H1)+(H2)` are impossible
   over a non-self-injective corner `B`.  A quantitative form — a uniform
   bound on `domdim End_B(M)` over generator-cogenerators of a fixed
   non-self-injective `B` — is precisely Yamagata's uniform
   dominant-dimension conjecture (`YamDom`, census claim 65, itself
   implying NC).  The corner lemma is the relativized version with the
   extra `(H2)` input; `(H2)` is genuine extra information only on this
   stratum, since it is automatic on stratum 1.

Both walls are named open problems (1973 and 1990s).  This is the
definitive difficulty map of the target.

## Split-gap audit of the bimodule shortcut

Under `(H1)+(H2)`, `A` is Gorenstein projective over `A^e` and
`domdim_{A^e} A = domdim A = infinity` (Mueller), so the minimal
injective `A^e`-resolution `0 -> A -> Q_0 -> Q_1 -> ...` has
projective-injective bimodule terms, and each `Q_j` restricts to a
projective-and-injective one-sided module.  Tensoring this coresolution
with any module `M` would exhibit `M` as an infinity-cosyzygy in
projectives, and with `(H1)` (`Omega^m = TF_m` for all `m`) every module
would be infinity-torsion-free, forcing `D(A)` torsionless and `A`
self-injective.  The single failing step: exactness of the tensored
complex needs the bimodule cosyzygies `Omega^{-j}_{A^e}(A)` to restrict
to flat one-sided modules, i.e. the copresentation `0 -> A -> Q_0|` to
split — which is equivalent to the conclusion.  The route is exactly
circular at this point; the gap object is `Tor_1^A(Omega^{-1}_{A^e}(A), -)`.

## New constraint worth testing at wall 1

On the gendo-symmetric stratum with `A = End_B(B + N)`,
`Lambda := A/AeA ≅ \underline{End}_B(N)` (stable endomorphism algebra),
and rounds 2–3 give: under `(H1)`, the `A`-module `D(Lambda)` is totally
`A`-orthogonal (`Ext_A^i(D(Lambda), A) = 0` for all `i >= 0`).  So a
symmetric-TC2 counterexample would force the dual of the stable
endomorphism algebra of `N` to be invisible to `RHom_A(-, A)` over the
gendo-symmetric cover.  Whether this constraint has independent force
beyond the Tate `{-1,0}` wall is untested; it is the campaign's next
lever on stratum 1.

## Canonical implications

- Ledger updated with the two-wall obstruction map and pivot assessment.
