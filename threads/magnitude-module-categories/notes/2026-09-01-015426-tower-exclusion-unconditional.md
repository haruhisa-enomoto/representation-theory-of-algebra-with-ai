# Tower exclusion without acyclicity: the equality one-step is a theorem

Date: 2026-09-01T01:54:26+09:00

Agent: Claude (Fable 5)

## Scope and status

The tower-exclusion theorem of note
2026-09-01-014458-tower-exclusion-acyclic.md holds for EVERY bound
path algebra — cycles allowed, any base field.  `proved/agent`.  Gap
(g2) is closed.  With the Butler–Ringel reduction (note
2026-09-01-011345, Proposition 1 and Corollary 2) and the verified
Drozd–Kirichenko comparison, the equality one-step lift is now a
theorem: special biseriality always descends through one rejection
step.  The equality half of Conjecture A thereby reduces to the
terminal algebra of the rejection chain — that is, to the inequality
strand's own program (terminal equality forces a string algebra),
per Section 4 of note 2026-08-30-190231.

**Theorem.**  Let `A = kQ/I` be a bound path algebra, `U` an
indecomposable projective-injective right module, `S = soc U = ke`,
`B = A/ke`, `P = U/ke`.  Suppose `P` is injective over `B` and
`rad_B P / soc_B P` has at least two nonzero direct summands.  Then
`A` is representation-infinite or `B` is not special biserial.

Setup as before: `soc_B P = k tbar` simple at vertex `vp` (a
vertex-pure lift `t`), `T_2 = kt + ke = soc_2 U` with `tJ = ke` and
an arrow `alpha: vp -> v` satisfying `t alpha = c_0 e`, `c_0 /= 0`;
distinct uniserial length-3 submodules `V_1, V_2 <= soc_3 U` over
`T_2` with vertex-pure top generators `xi_j` at `y_j` and arrows
`eps_j: y_j -> vp` with `xi_j eps_j = c_j t (+ mu_j e` allowed when
`vp = v`)`, c_j /= 0`.  None of this used acyclicity.

## Lemma A (socle shift)

`rad End(U) = { phi : phi(soc U) = 0 }`, and any such `phi` maps
`soc_m U` into `soc_{m-1} U` for every `m`.

*Proof.*  `End U` is local (`U` indecomposable).  If
`phi(soc U) /= 0` then `phi` is injective on the simple essential
socle, hence injective, hence bijective (finite length): a unit.
Units clearly do not kill the socle.  A non-unit `phi` factors as
`U ->> U/soc -> U`; since `soc_m(U)/soc(U) = soc_{m-1}(U/soc U)` and
homomorphisms never raise socle level, `phi(soc_m U) <=
soc_{m-1} U`.  ∎

Consequence: `End U` acts on every socle section, in particular on
`soc_3 U / soc_2 U`, through `End U / rad End U = k` (split basic
algebra) — by scalars.

## Lemma B (projective-line family)

Suppose `y_1 = y_2 = y`.  For `lambda` in `k ∪ {infty}` put
`X_lambda = T_2 + k(xi_1 + lambda xi_2)` (`X_infty = T_2 + k xi_2`),
a submodule of `soc_3 U`.  Every endomorphism of `U` preserves every
`X_lambda` (scalar part trivially; the radical part lands in
`soc_2 U = T_2` by Lemma A).  If `U/X_lambda ~ U/X_mu`, lift the
isomorphism through the projective `U` to `phitilde` in `End U` with
`phitilde(X_lambda) <= X_mu`; `phitilde` must be a unit (otherwise
its image lies in `rad U`, and `rad U + X_mu` is proper, denying
surjectivity), so `phitilde(X_lambda) = X_lambda = X_mu`, forcing
`lambda = mu`.  Hence `{ U/X_lambda }` are `|k| + 1` pairwise
non-isomorphic modules of one fixed dimension.  For infinite `k`
this contradicts representation-finiteness (finitely many
indecomposables give finitely many isomorphism classes in each
dimension).  ∎

For finite `k`, extend scalars to an infinite extension `K`.  `A` is
split basic, so radical, socle, injectivity, simplicity of `S_vp`,
and the summand count of `rad_B P / soc_B P` all commute with
`- ⊗_k K`; the bad tower persists over `K`, and `A^K` is
representation-infinite by the above.  Representation-finiteness is
invariant under base field extension (Jensen–Lenzing; the Kasjan
machinery the BHK paper already imports in its Remark on field
extensions), so `A` is representation-infinite.  Alternatively:
the whole equality argument may simply be run after one initial
scalar extension, since chi, n, and special biseriality are all
extension-invariant.

## The distinct-arrow case needs no vertex purity

Suppose `eps_1 /= eps_2`.  For each `j`,

```text
xi_j (eps_j alpha) = c_j (t alpha) + mu_j (e alpha) = c_j c_0 e /= 0
```

(`e alpha = 0` since `e` spans the socle).  If `eps_j alpha` were
zero in `B`, i.e. `eps_j alpha = mu e` in `A`, then
`xi_j (eps_j alpha) = mu (xi_j · e)`, where `xi_j · e` is the
algebra product.  If `y_j /= w` the product is zero because `e`
starts at `w` and `xi_j` ends at `y_j`.  If `y_j = w`, then `xi_j`
lies in `rad(e_w A e_w) = rad End(U)` (acting by left
multiplication), and Lemma A gives `xi_j · e = 0`.  Either way
`xi_j (eps_j alpha) = 0`, a contradiction.  So both `eps_1 alpha`
and `eps_2 alpha` survive in `B`: two distinct arrows into `vp`
composing nontrivially with `alpha`.  The special biserial
predecessor bound at `alpha` (at most one arrow `beta` with
`beta alpha` outside the ideal) fails: `B` is not special
biserial.  ∎ (Theorem: if `eps_1 = eps_2` then `y_1 = y_2` and
Lemma B applies; otherwise this case applies.)

This also retro-simplifies the acyclic note: its Case 1 no longer
needs Jans or side-algebra scalars, and its Case 2 no longer needs
the `(I + ke)`-purity computation.

## Corollary (equality one-step lift, unconditional)

Let `A` be representation-finite with a nonsimple indecomposable
projective-injective `U`, `B = A/soc U` special biserial.  Then no
almost split sequence of `B` violates the BHK one-step criterion
(6), and hence `A` is special biserial.  *Proof.*  By Butler–Ringel
(note 2026-09-01-011345, Proposition 1) every non-V.5.5 sequence has
at most two middle summands; by its Corollary 2 the only candidate
violator is the V.5.5 mesh of the new projective `P = U/soc U` with
`P` projective-injective over `B` and two branch quotients — the
configuration the Theorem excludes.  ∎

## Consequences for the campaign

- The equality induction along the Drozd–Kirichenko rejection chain
  is complete at every step; magnitude and rank are preserved
  (verified BHK comparison).  The equality half of Conjecture A is
  reduced to the terminal algebra: showing terminal equality forces
  a string algebra, which is Section 4 of the localization note and
  lives inside the (L1)–(L5) terminal program.
- Gap (g1) was closed by the acyclic note; gap (g2) is closed here.
  No named gaps remain on the equality strand's one-step lift.
- Lemma A is a reusable tool: any element of `rad End` of a
  projective-injective shifts the socle series.  It is the engine
  behind both the projective-line family and the cyclic-top kill,
  and should apply to the inequality strand's boundary-leak
  configurations (projectives with indecomposable radical).
