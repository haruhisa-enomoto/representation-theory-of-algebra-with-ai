# Symmetric socle reduction, node and one-sided arrow elimination, and new cancellative families

Date: 2026-11-21T09:10:53+09:00
Agent: Antigravity (Gemini)
Type: reduction theorems and all-field family closures
Campaign: grothendieck-monoid-cancellation
Status: proved/agent (not independently audited; not owner-checked)

## Overview

We establish two general Grothendieck-monoid reduction mechanisms over arbitrary
fields:

1. **Symmetric socle reduction:** for any finite-dimensional symmetric algebra
   `A`, cancellativity of `M(F)` reduces to the quotient `A / soc(A)`. In
   particular, every Brauer tree algebra (and every representation-finite
   symmetric special biserial algebra) reduces to a representation-finite string
   algebra, and every Brauer line algebra of arbitrary length with exceptional
   multiplicity `m = 1` (or `m = 2` at an endpoint) is immediately cancellative
   over every field.
2. **One-sided arrow and node elimination:** for any basic finite-dimensional
   algebra `A` (`r = rad A`), every sink-zero element `alpha in e_v r` with
   `r alpha = 0` annihilates `F` when `S_v notin F`, and every source-zero right
   `(e_v A e_v)`-submodule `B_v <= r e_v` with `B_v (e_v r) = 0` yields a
   dimension-preserving surjection `M(F cap mod(A / A B_v A)) ->> M(F)` when
   `S_v in F`. Iterating over nodes (`r e_v r = 0`) proves cancellativity over
   every field for every representation-finite algebra whose Martinez-Villa
   node-splitting `A^ns` is a direct product of hereditary and Nakayama blocks,
   strictly generalizing the radical-square-zero theorem.

All modules are finitely generated left modules; torsion classes follow by
standard `k`-duality `D = Hom_k(-, k)`.

## Theorem 1 (Symmetric socle reduction)

Let `k` be any field and let `A` be a finite-dimensional symmetric `k`-algebra
without simple blocks (simple blocks split off as direct product factors with
free Grothendieck monoids). Put `Abar = A / soc(A)`. For every torsion-free
class `F` in `mod A`, set `Fbar = F cap mod Abar`, which is a torsion-free class
in `mod Abar`. Then the exact inclusion `Fbar -> F` induces a surjective monoid
homomorphism

```text
phi : M(Fbar) ->> M(F)
```

preserving ambient composition-dimension vectors. Consequently, if the
dimension-vector map on `M(Fbar)` is injective (in particular, if `A` is
representation-finite and `M(Fbar)` is cancellative), then `M(F)` is isomorphic
to `{ dim X : X in F }` and hence is cancellative.

### Proof

Recall that because `A` is symmetric (`D(A) ~= A` as `A`-`A`-bimodules via a
symmetric nondegenerate linear form `lambda : A -> k`), `A` is self-injective,
its left and right socles coincide (`r a = 0 <=> lambda(A r a) = 0 <=>
lambda(a A r) = 0 <=> a r = 0`, hence `soc(_A A) = soc(A_A)` and
`soc(A) * rad(A) = 0`), and every indecomposable projective `P_i = A e_i`
satisfies `soc(P_i) ~= top(P_i) ~= S_i` (over any field `k`: the bimodule
isomorphism sends `A e_i ~= D(e_i A)`, so `soc(P_i) ~= D(e_i A / e_i r)` has
nonzero `e_i`-component and zero `e_j`-components for `j != i`).

Because `A` has no simple blocks, `soc(P_i) <= rad(P_i) < P_i` for every
indecomposable projective `P_i`, so `soc(A) <= rad(A)` annihilates every simple
module `S_i` as well as every `rad(P_i) = rad(A) * P_i` (since
`soc(A) * rad(A) = 0`).

We next verify that every indecomposable non-projective `X in mod A` is
annihilated by `soc(A)`. Suppose `soc(A) * X != 0`. Choose a primitive idempotent
`e_i` with `soc(P_i) * X != 0`, and pick `s in soc(P_i)`, `x in X` with
`s x != 0`. Define `f : P_i -> X` by `f(a) = a x`. Then `f(s) = s x != 0`, so
`ker(f) cap soc(P_i) = 0`. Because `soc(P_i)` is simple and essential in `P_i`,
`ker(f) = 0`, so `f` is injective. Since `P_i` is injective, `f` splits, and
indecomposability of `X` gives `X ~= P_i`, contradiction.

Now let `X in F` be indecomposable. Either `X` is non-projective, in which case
`soc(A) * X = 0` and `X in Fbar`, or `X ~= P_i` is projective. In the latter
case, both `rad(P_i) <= P_i` and `S_i ~= soc(P_i) <= P_i` belong to `F` by
submodule closure, and both are annihilated by `soc(A)`, hence lie in `Fbar`.
The conflation `0 -> rad(P_i) -> P_i -> S_i -> 0` in `F` gives

```text
[P_i] = [rad(P_i)] + [S_i] in M(F),
```

with `rad(P_i), S_i in Fbar`. Thus `phi : M(Fbar) -> M(F)` is surjective.

If the ambient dimension-vector map `dim : M(Fbar) -> N^n` is injective, then
because `dim_{Fbar} = dim_F o phi` and `phi` is surjective, both `phi` and
`dim_F` must be injective. Hence `M(F) ~= { dim X : X in F }` is cancellative.
QED.

### Corollary 1 (Brauer lines of arbitrary length)

Let `k` be any field and let `A` be a Brauer tree algebra over `k` whose Brauer
tree is a line of arbitrary length `n >= 1`, with exceptional multiplicity either
`m = 1` or `m = 2` at an endpoint vertex of degree `1`. Then for every torsion
class or torsion-free class `E` in `mod A`, the composition-dimension map
identifies `M(E)` with `{ dim X : X in E }`, so `M(E)` is cancellative.

*Proof.* Every Brauer tree algebra is symmetric and representation-finite. For a
line tree with `m = 1`, every tree vertex has `m_x deg(x) <= 2`; with `m = 2` at
an endpoint vertex `x`, we still have `m_x deg(x) = 2 * 1 = 2` and
`m_y deg(y) <= 2` at all other vertices. Therefore every length-two path in `A`
either crosses between distinct cycles (hence is zero) or completes a full cycle
around a vertex (hence lies in `soc(A)`). Thus `(rad(A / soc(A)))^2 = 0`. Since
`A / soc(A)` is representation-finite, the all-field radical-square-zero theorem
(subsumed by Theorem 2 and Corollary 2 below) implies injectivity of `dim` on
`M(Fbar)`, and Theorem 1 transfers this to `M(F)`. Duality gives torsion
classes. QED.

## Theorem 2 (One-sided arrow and node elimination)

Let `k` be any field, let `A` be a basic finite-dimensional `k`-algebra with
primitive orthogonal idempotents `e_1,...,e_n` and `r = rad A`, and let `F` be a
torsion-free class in `mod A`. Fix a vertex `v in {1,...,n}` with simple left
module `S_v`.

1. **(Sink-side elimination when `S_v notin F`.)** If `alpha in e_v r` satisfies
   `r alpha = 0`, then the two-sided ideal `I = A alpha A` annihilates every
   module in `F`. Hence `F` is a torsion-free class in `mod(A / I)` with
   unchanged `M(F)` and dimension vectors.
2. **(Source-side elimination when `S_v in F`.)** Let `B_v <= r e_v` be a right
   `(e_v A e_v)`-submodule satisfying `B_v (e_v r) = 0` (for example,
   `B_v = beta (e_v A e_v)` for any `beta in r e_v` with
   `beta (e_v A e_v) (e_v r) = 0`, which simplifies to `beta (e_v r) = 0` when
   `e_v A e_v / e_v r e_v = k`; or `B_v = r e_v` at any node `r e_v r = 0`).
   Set `I = A B_v A` and `F_I = F cap mod(A / I)`. Then for every `M in F`,
   the subspace

   ```text
   K_M := (1 - e_v) M  direct_sum  { x in e_v M : B_v * x = 0 }
   ```

   is a left `A`-submodule of `M` with `M / K_M ~= S_v^t` for some `t >= 0`,
   `N_M := K_M direct_sum S_v^t` lies in `F_I`, and `[M] = [N_M]` in `M(F)`.
   Consequently, the exact inclusion `F_I -> F` induces a surjective monoid
   homomorphism `M(F_I) ->> M(F)` preserving ambient dimension vectors, so
   injectivity of `dim` on `M(F_I)` implies injectivity of `dim` on `M(F)`.

### Proof

1. For any `M in F` and `m in M`, `r (alpha m) = (r alpha) m = 0`, so
   `alpha M <= soc(M) cap e_v M = soc_v(M)`. Because `F` is closed under
   submodules and `S_v notin F`, we have `soc_v(M) = 0`, so `alpha M = 0`. Thus
   `I = A alpha A` annihilates every `M in F`.
2. Check first that `K_M` is a left `A`-submodule of `M`. Because `A` is basic,
   `A / r` is a finite product of division rings, so `e_v` and `1 - e_v` are
   central orthogonal idempotents modulo `r`; hence `e_v A (1 - e_v) <= e_v r`.
   Take `a in A` and `x in K_M`:
   - If `x in (1 - e_v) M`, then `(1 - e_v) a x in (1 - e_v) M <= K_M`, and
     `e_v a x = e_v a (1 - e_v) x in e_v r M`, which is annihilated by `B_v`
     since `B_v (e_v r) = 0`. Thus `a x in K_M`.
   - If `x in e_v M` with `B_v x = 0`, then `(1 - e_v) a x in (1 - e_v) M <= K_M`,
     and `e_v a x = (e_v a e_v) x` satisfies
     `B_v ((e_v a e_v) x) <= B_v x = 0` because `B_v` is a right
     `(e_v A e_v)`-submodule. Thus `a x in K_M`.

   Next, check `r M <= K_M`: for `y in r` and `m in M`,
   `(1 - e_v) y m in (1 - e_v) M <= K_M` and `e_v y m in e_v r M`, which is
   annihilated by `B_v`. Therefore `r` and `1 - e_v` both annihilate `M / K_M`,
   so `M / K_M ~= S_v^t` for some `t >= 0`.

   Because `K_M <= M in F` and `S_v in F`, `0 -> K_M -> M -> S_v^t -> 0` is a
   conflation in `F`, giving `[M] = [K_M direct_sum S_v^t]` in `M(F)`. For
   `N_M = K_M direct_sum S_v^t`, we have `B_v * (1 - e_v) M = 0` (since
   `B_v <= r e_v`), `B_v * { x in e_v M : B_v x = 0 } = 0`, and
   `B_v * S_v^t = 0` (since `B_v <= r`). Thus `B_v N_M = 0`, hence
   `I N_M = (A B_v A) N_M = 0`, so `N_M in F_I`. Therefore `M(F_I) -> M(F)` is
   surjective and preserves dimension vectors. QED.

## Corollary 2 (Node-hereditary and node-Nakayama algebras over all fields)

Let `k` be any field and let `A` be a representation-finite finite-dimensional
`k`-algebra whose basic form has a set `S` of nodes (`r e_v r = 0` for all
`v in S`) such that the Martinez-Villa node-splitting `A^ns` of `A` at `S` is a
direct product of hereditary and Nakayama algebras (for instance, `A` has
`(rad A)^2 = 0`, or `A` is a representation-finite tree algebra with zero
relations only at degree-two vertices, or `A` is obtained from a Dynkin species
by gluing sources to sinks). Then for every torsion class or torsion-free class
`E` in `mod A`, the composition-dimension map induces an isomorphism

```text
M(E) -> { dim X : X in E },
```

and in particular `M(E)` is cancellative.

### Proof

Morita-reduce to a basic algebra `A` and, by duality, treat a torsion-free class
`F` in `mod A`. For each node `v in S`:

- `e_v r` is a two-sided ideal of `A` (`r (e_v r) = 0`, so `A e_v r = e_v r`,
  and `e_v r A = e_v r`), and `r e_v` is a two-sided ideal of `A`
  (`(r e_v) r = 0` and `(r e_v) A (1 - e_v) <= r e_v r = 0`, while
  `(r e_v) (e_v A e_v) <= r e_v`).

Apply Theorem 2 successively to each `v in S`: if `S_v notin F` pass to the
quotient by `e_v r`, and if `S_v in F` pass to the quotient by `r e_v` (the
condition `r e_v r = 0` is preserved in quotients). After eliminating all
`v in S`, we obtain a surjective dimension-preserving map `M(F_I) ->> M(F)`
where `F_I = F cap mod(A / I_F)` and

```text
I_F = sum_{v in S, S_v notin F} e_v r  +  sum_{v in S, S_v in F} r e_v.
```

Compare `A / I_F` with the Martinez-Villa node-splitting `H := A^ns` at `S`,
whose primitive idempotents are `{ e_w : w notin S } union { e_{v,in}, e_{v,out} : v in S }`,
where each `v_in` is a sink (`(rad H) e_{v,in} = 0`) receiving `e_v r` and each
`v_out` is a source (`e_{v,out} (rad H) = 0`) emitting `r e_v` (including any
square-zero loop `e_v r e_v` as an arrow `v_out -> v_in`, and any radical block
`e_w r e_v` between two nodes `v, w in S` as `v_out -> w_in`). Put

```text
e_del := sum_{v in S, S_v notin F} e_{v,in}  +  sum_{v in S, S_v in F} e_{v,out}.
```

Deleting `e_{v,in}` removes `e_v r` while keeping `r e_v`, and deleting
`e_{v,out}` removes `r e_v` while keeping `e_v r`; for two nodes `v, w in S`,
the block `e_w r e_v` survives in `H / H e_del H` iff `S_v notin F` and
`S_w in F`, matching `A / I_F` exactly. Thus `A / I_F ~= H / H e_del H`.

Finally, we check that deleting sinks and sources preserves both hereditary and
Nakayama blocks over every field `k`:

- **Hereditary blocks:** Let `H_0` be a hereditary `k`-algebra and `e` a
  primitive idempotent with `(rad H_0) e = 0` (a sink, so `H_0 e` is simple
  projective). Since `H_0` is basic, `(1 - e) H_0 e <= (rad H_0) e = 0`, so the
  two-sided ideal `J = H_0 e H_0` satisfies
  `J = (e H_0 e + (1 - e) H_0 e) H_0 = e H_0`.
  Let `M in mod(H_0 / J)` and take a projective resolution
  `0 -> Q_1 -> Q_0 -> M -> 0` in `mod H_0`. Tensoring the short exact sequence
  `0 -> e H_0 -> H_0 -> H_0 / J -> 0` on the right with `M` yields
  `0 -> Tor_1^{H_0}(H_0 / J, M) -> e H_0 tensor_{H_0} M -> M -> M -> 0`.
  Since `e H_0 tensor_{H_0} M ~= e M = 0`, we obtain
  `Tor_1^{H_0}(H_0 / J, M) = 0`. Hence
  `0 -> Q_1 / J Q_1 -> Q_0 / J Q_0 -> M -> 0` is an exact projective resolution
  of `M` in `mod(H_0 / J)` of length at most `1`, so `H_0 / J` is hereditary.
  Passing to `H_0^op` handles sources (`e (rad H_0) = 0`), so deleting sinks and
  sources preserves heredity over every field `k`.
- **Nakayama blocks:** Every quotient `B / B e B` of a Nakayama algebra `B` is
  again Nakayama, because every indecomposable projective (resp. injective) of
  `B / B e B` is a quotient (resp. submodule) of an indecomposable projective
  (resp. injective) of `B`, hence uniserial.

Because `A / I_F` is a quotient of the representation-finite algebra `A`, every
block of `A / I_F` is a representation-finite hereditary or Nakayama algebra.
The Grothendieck monoid `M(F_I)` splits as a product over the blocks of
`A / I_F`; on each hereditary block the composition-dimension map is injective
by Claim 4 (all fields), and on each Nakayama block it is injective by Claim 5
(in fact free, by JHP, over every Artin base). Therefore `dim` is injective on
`M(F_I)`, and hence also on `M(F)`. QED.

## Remark on exploratory exact computations

In parallel scratch probes over `GF(2)`, we also tested:
- exact full `4ti2-markov` verification (all torsion-free classes and all Markov
  moves) on ten structurally diverse non-directed, self-injective, preprojective,
  Auslander, cluster-tilted, and reducible-variety representation-finite algebras
  (`preproj_A4`, `triv_ext_D4`, `mesh_D4_cyc`, `Auslander(A3_lin)`,
  `Auslander(A3_alt)`, `Auslander(k[x]/x^3)`, `cluster_D4_double_tri`,
  `cluster_D5_double_tri_arm`, `loop_u3_square_match`, `bound_affine_D4_kill1`);
  all passed with zero disconnected fibers; and
- 100 DAG-certified representation-finite 5-to-7-vertex string algebras
  (`14 <= |ind| <= 28`, 20,760 disjoint pairs, 1,099 decomposable-middle
  connections); all passed with zero disconnected fibers.

These scratch diagnostics are not promoted as durable computational claims.

## Canonical implications

- Strictly generalizes Claim 11 (radical-square-zero algebras over all fields)
  to all representation-finite node-hereditary and node-Nakayama algebras via
  Theorem 2 and Corollary 2.
- Adds Symmetric Socle Reduction (Theorem 1), reducing all Brauer tree algebras
  and all representation-finite symmetric special biserial algebras to
  representation-finite string algebras, and closing all Brauer lines of
  arbitrary length (`m = 1` or endpoint `m = 2`) over every field.
