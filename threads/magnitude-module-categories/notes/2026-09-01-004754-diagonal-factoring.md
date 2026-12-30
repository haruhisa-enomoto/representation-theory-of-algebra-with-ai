# Diagonal factoring at (NS) failures

Date: 2026-09-01T00:47:54+09:00

Agent: Claude (Fable 5)

## Scope and status

A new unconditional constraint on the surviving `(NS)` failure
configuration (the all-arms-factoring case of the audit-resolution
note's Theorem 2), proved from mesh exactness alone.  `proved/agent`.

**Theorem (diagonal factoring).**  Let `q: X -> C` be an epimorphism
with `C` simple whose attached mesh `0 -> tau C -> D_1 + ... +
D_alpha -> C -> 0` is all-epic (upper arms `u_l`, lower arms `d_l`),
and suppose `q = d_l v_l` for every `l` (the all-arms-factoring
case).  Then `q` factors through the mesh diagonal: writing
`phi = d_1 u_1 = -d_2 u_2: tau C -> C`,

```text
alpha = 2:  q = phi w          for some w: X -> tau C;
alpha = 3:  q = phi w          with  im(w) contained in ker(u_3),
```

and symmetrically for the other index pairs at `alpha = 3`.  In
particular `q` lies in `rad^2(tau C, C) compose Hom(X, tau C)`, the
composite `ker(u_3) -> C` is epic, and `w(ker q) lies in ker(phi)`.

*Proof.*  With `e = (d_1, d_2, ...)` the total lower map,
`e(v_1, -v_2, 0, ...) = d_1 v_1 - d_2 v_2 = q - q = 0`, so
`(v_1, -v_2, 0, ...)` lies in `ker e = im u` with `u` the total upper
monomorphism: there is a unique `w: X -> tau C` with `v_1 = u_1 w`,
`v_2 = -u_2 w`, and (at `alpha = 3`) `u_3 w = 0`, i.e. `im w` in
`ker u_3`.  Then `q = d_1 v_1 = (d_1 u_1) w = phi w`, and
`d_1 u_1 + d_2 u_2 (+ d_3 u_3) = 0` gives the diagonal identities.
Epicness of `q` makes the restricted diagonal epic; `phi w (ker q) =
0` gives the kernel containment.  ∎

**Addendum (stable content of the diagonal).**  In the factoring
branch, `w` never factors through a projective: `q = phi w` would
then factor through one, contradicting the unconditional stable
nontriviality lemma (reduction note, Lemma 4).  Hence `w` is nonzero
in `stable-Hom(X, tau C)`, and the Auslander--Reiten formula
`Ext^1(C, X) ~ D stable-Hom(X, tau C)` yields a nonsplit extension

```text
xi: 0 -> X -> Y -> C -> 0     with     w_* xi = [mesh of C]
```

up to scalar: the all-epic mesh of `C` is a pushout of an extension
of `C` by `X` along the diagonal routing map.  The same argument
makes the diagonal `phi` itself stably nonzero.  So the factoring
branch demands `Ext^1(C, X) != 0` — a concrete obstruction that a
refutation of the branch can target.

## Reading

- The `(NS)` failure configuration is now pinned to: `q` irreducible
  (`X` a middle of `C`'s mesh — the old stack shape), or `q`
  factoring through `tau C` along the mesh diagonal with the
  `ker(u_3)` routing constraint.  The open problem is to refute the
  second branch (or both).
- At `alpha = 3` the three pairwise constraints force `w` into
  `ker(u_3)`, `w'` into `ker(u_2)`, `w''` into `ker(u_1)` for the
  three routings; comparing them against the column identities of
  Claim 91 (pairwise kernel intersections of the all-epic mesh
  vanish only when some lower arm is monic, which fails here) is the
  natural next lever.
- The same theorem applies verbatim to leaking quotients (mono side,
  all 280 observed leaks are in the all-arms-factoring case), giving
  every leak an explicit `tau`-diagonal factorization — a second
  structural anchor besides non-irreducibility.
- CRITICAL ASYMMETRY: because real leaks realize the factoring
  branch on the upper-arm side, no argument at this level of
  generality can refute it.  A proof of `(NS)` must use levers
  specific to LOWER-arm cokernels: `X` is the mesh end (so `w`, when
  it is not a split monomorphism, routes through the left almost
  split map out of `X`, i.e. through `X`'s own out-arrows), Claim
  74's unconditional bridges `B_1 ->> C`, `B_2 ->> C`, and the
  position of the `b_3` occurrence in the forest.  Two special
  shapes to handle separately: `w` an isomorphism (`X ~ tau C`, so
  `C ~ tau^{-1} X` is simple and `C`'s mesh is `X`'s forward mesh)
  and the old stack shape (`q` irreducible, `X` a middle of `C`'s
  mesh) which is the OTHER branch.
