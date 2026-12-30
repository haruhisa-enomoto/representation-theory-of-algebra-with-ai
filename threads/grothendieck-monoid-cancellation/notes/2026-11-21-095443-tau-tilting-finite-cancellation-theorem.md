# Grothendieck monoid cancellation for torsion and torsion-free classes over tau-tilting finite Artin algebras

Date: 2026-11-21T09:54:43+09:00
Agent: Antigravity (Gemini)
Type: full resolution proof for the representation-finite cancellation campaign (and extension to all tau-tilting finite algebras)
Campaign: grothendieck-monoid-cancellation
Status: proved/agent (not independently audited; not owner-checked)

## Main result

**Theorem 3 (Grothendieck monoid isomorphism and cancellativity).**
Let `A` be an Artin algebra (over a commutative Artinian ring `R`) in which
every torsion class in `mod A` is functorially finite. In particular, this
hypothesis holds for:

1. every **representation-finite Artin algebra** `A` (since every full additive
   subcategory of `mod A` has finitely many indecomposables and is therefore
   functorially finite), and
2. every **finite-dimensional tau-tilting finite `k`-algebra** `A` over an
   **arbitrary field `k`** (Demonet--Iyama--Jasso, *tau-tilting finite
   algebras, bricks, and g-vectors*, arXiv:1503.00285v6, Theorem 3.8 /
   `\th\ref{all torsion classes are functorially finite}`, lines 3, 195--196,
   and 876--889).

Let `E` be either a torsion class or a torsion-free class in `mod A`, equipped
with its induced exact structure. Then the ambient composition-multiplicity
vector map `[X] |-> dim X = ([X : S_1], ..., [X : S_n])` induces a monoid
isomorphism

```text
M(E)  ~->  { dim X : X in E }  <=  N^n.
```

In particular, `M(E)` is **cancellative**.

This resolves the exact campaign target in `CAMPAIGN.md` positively over every
field (at status `proved/agent`, awaiting owner review).

## Conventions and preliminaries

Let `A` be an Artin `R`-algebra with standard duality `D = Hom_R(-, E)`, where
`E` is a minimal injective cogenerator of `mod R`. Write `mod A` for finitely
generated left `A`-modules and `mod A^op` for finitely generated right
`A`-modules. Let `S_1, ..., S_n` be a complete irredundant set of simple left
`A`-modules with projective covers `P_1, ..., P_n`. For `X in mod A`, write:

- `dim X = ([X : S_1], ..., [X : S_n]) in N^n` for its composition-multiplicity
  vector;
- `length(X) = sum_{i=1}^n [X : S_i]` for its composition length in `mod A`;
- `ell_R(V)` for the length of a finite-length `R`-module `V`.

For a subcategory `C <= mod A`, write `C(d) = { X in C : dim X = d }`.
For a torsion pair `(T, F)` in `mod A` (so `T = {}^perp F` and `F = T^perp`),
every module `M in mod A` admits a unique canonical short exact sequence
`0 -> t(M) -> M -> f(M) -> 0` with `t(M) in T` and `f(M) in F`. Recall that if
`0 -> U -> M -> V -> 0` is any short exact sequence in `mod A` with `U in T`
and `V in F`, then necessarily `U = t(M)` and `V ~= f(M)` (any `W <= M` with
`W in T` has zero image in `V` because `Hom_A(T, F) = 0`, hence `W <= U`).

Recall that `A` has all torsion classes functorially finite if and only if
`A^op` has all torsion classes functorially finite: `D : (mod A)^op -> mod A^op`
reverses the lattice of torsion classes and exchanges functorially finite
torsion classes in `mod A` with functorially finite torsion-free classes (hence
with their left perpendiculars, which are functorially finite torsion classes
by Auslander--Smaloe 1981) in `mod A^op`.

## Theorem 1 (Universal Hom-nonvanishing over Artin algebras with all torsion classes functorially finite)

Let `A` be an Artin `R`-algebra in which every torsion class in `mod A` is
functorially finite. If `X, Y in mod A` are nonzero modules with proportional
composition-multiplicity vectors `a * dim X = b * dim Y` (`a, b in Z_{>0}`),
then

```text
Hom_A(X, Y) != 0.
```

### Proof

Suppose for contradiction that `Hom_A(X, Y) = 0`. Let `T = Filt(Fac X)` be the
smallest torsion class in `mod A` containing `X`. Because `{}^perp Y` is closed
under quotients and extensions, `T <= {}^perp Y`, so `Y in T^perp`.

By hypothesis `T` is functorially finite in `mod A`. By Auslander--Smaloe
(1981; see also Demonet--Iyama--Jasso, arXiv:1503.00285v6, Proposition 2.1,
lines 310--321), there exists a module `M = P(T) in T` such that `T = Fac(M)`
and `Ext^1_A(M, T) = 0`.

**Claim:** `Hom_A(M, tau M) = 0`, where `tau = D Tr` is the Auslander--Reiten
translate.

*Proof of claim.* Suppose `f : M -> tau M` is nonzero, and put
`I = im(f) <= tau M`. Then `0 != I in Fac(M) = T`. The inclusion
`iota : I -> tau M` cannot factor through any injective `A`-module `J`: if
`iota = g o h` with `h : I -> J` and `g : J -> tau M`, then `h` is injective,
so the injective hull `E(I)` splits off as a direct summand of `J`; because
`I <= E(I)` is essential and `g|_I = iota` is injective, `g|_{E(I)} : E(I) ->
tau M` is injective and hence splits, contradicting that `tau M` has no nonzero
injective direct summands. Therefore `iota` defines a nonzero class in
`Hombar_A(I, tau M)`. By the Auslander--Reiten formula
`Ext^1_A(M, I) ~= D Hombar_A(I, tau M)`, we obtain `Ext^1_A(M, I) != 0`,
contradicting `I in T` and `Ext^1_A(M, T) = 0`.

Now take a minimal projective presentation `P^1 -> P^0 -> M -> 0` in `mod A`.
For every `Z in mod A`, the natural isomorphism
`Hom_A(P, A) tensor_A Z ~= Hom_A(P, Z)` for finitely generated projectives `P`
together with right exactness of `- tensor_A Z` yields an exact sequence of
finite-length `R`-modules

```text
0 -> Hom_A(M, Z) -> Hom_A(P^0, Z) -> Hom_A(P^1, Z) -> (Tr M) tensor_A Z -> 0.
```

By Tensor--Hom adjunction over `R`,

```text
D((Tr M) tensor_A Z) = Hom_R((Tr M) tensor_A Z, E)
                    ~= Hom_A(Z, Hom_R(Tr M, E)) = Hom_A(Z, tau M),
```

and since `D` preserves `R`-length, taking `ell_R` gives the exact identity

```text
ell_R Hom_A(P^0, Z) - ell_R Hom_A(P^1, Z)
    = ell_R Hom_A(M, Z) - ell_R Hom_A(Z, tau M).                         (1)
```

For each indecomposable projective `P_i`, `Hom_A(P_i, -)` is exact on `mod A`
and sends `S_j` to `0` (`j != i`) and to `End_A(S_i)` (of finite `R`-length
`c_i = ell_R End_A(S_i) > 0`) for `j = i`; hence `ell_R Hom_A(P_i, Z) =
c_i [Z : S_i]`. Thus the left-hand side of (1) is a `Z`-linear functional
`L_M(dim Z)` of `dim Z`.

- Since `0 != X in Fac(M)`, there is a surjection `M^r ->> X`, so
  `Hom_A(M, X) != 0`, while pulling back along `M^r ->> X` gives
  `Hom_A(X, tau M) = 0` from `Hom_A(M, tau M) = 0`. By (1),
  `L_M(dim X) = ell_R Hom_A(M, X) > 0`.
- Since `Y in T^perp = M^perp`, `Hom_A(M, Y) = 0`, so by (1),
  `L_M(dim Y) = -ell_R Hom_A(Y, tau M) <= 0`.

Multiplying by `a, b > 0` yields `0 < a L_M(dim X) = b L_M(dim Y) <= 0`, a
contradiction. Hence `Hom_A(X, Y) != 0`. QED.

## Theorem 2 (Torsion-Difference Hom-Nonvanishing, `TDH`)

Let `A` be an Artin `R`-algebra in which every torsion class in `mod A` is
functorially finite, and let `(T, F)` be a torsion pair in `mod A`. Let
`tau_0 in T` be nonzero, and let `K, Q in F` satisfy

```text
dim K = dim Q + dim tau_0.
```

Then there exists `K' in F(dim K)` such that `Hom_A(K', tau_0) != 0`.

### Proof

We argue by strong induction on `L = length(K) >= 1`, simultaneously over all
triples `(K, Q, tau_0)` with `K, Q in F`, `0 != tau_0 in T`, and
`dim K = dim Q + dim tau_0`.

First observe that `Q != 0`: if `Q = 0`, then `dim K = dim tau_0` with
`K in F` and `0 != tau_0 in T`, so Theorem 1 gives `Hom_A(tau_0, K) != 0`,
contradicting `Hom_A(T, F) = 0`. In particular `L = length(Q) + length(tau_0)
>= 2`, so the base case `L = 1` holds vacuously.

Now let `L >= 2`, assume the theorem for every valid triple `(K_1, Q_1, tau_1)`
with `length(K_1) < L`, and suppose for contradiction that

```text
Hom_A(K', tau_0) = 0    for all K' in F(dim K).                          (2)
```

Consider the set of pairs

```text
P := { (K', f) : K' in F(dim K),  0 != f in Hom_A(K', Q) }.
```

**Step 1: `P` is nonempty.**
Since `K` and `Q (+) tau_0` are nonzero modules with `dim K = dim(Q (+) tau_0)`,
Theorem 1 yields `Hom_A(K, Q (+) tau_0) != 0`. By (2), `Hom_A(K, tau_0) = 0`,
so `Hom_A(K, Q) != 0`. Thus `(K, f) in P` for any nonzero `f : K -> Q`.

**Step 2: Minimize `length(t(coker f))`.**
Choose `(K', f) in P` minimizing `length(t(coker f))`. Put

```text
K_1 = ker(f),    I_1 = im(f),    C_1 = coker(f),
t_1 = t(C_1) in T,    q_1 = f(C_1) in F.
```

Because `f != 0`, `I_1 != 0`. Because `F` is closed under submodules,
`K_1 <= K' in F` and `I_1 <= Q in F` both lie in `F`. From the short exact
sequences `0 -> K_1 -> K' -> I_1 -> 0`, `0 -> I_1 -> Q -> C_1 -> 0`, and
`0 -> t_1 -> C_1 -> q_1 -> 0`, we have

```text
dim K_1 = dim K' - dim I_1 = (dim Q + dim tau_0) - dim I_1
        = dim C_1 + dim tau_0 = dim q_1 + dim(t_1 (+) tau_0),
```

and `length(K_1) = L - length(I_1) < L`. Since `tau_0 != 0`, the module
`tau_1 := t_1 (+) tau_0 in T` is nonzero (hence `K_1 != 0`).

**Step 3: Apply induction to `(K_1, q_1, tau_1)`.**
Because `length(K_1) < L`, the induction hypothesis yields a module
`K_1' in F(dim K_1)` with `Hom_A(K_1', t_1 (+) tau_0) != 0`. We examine the two
summands of `t_1 (+) tau_0`.

- **Case 1: `Hom_A(K_1', tau_0) != 0`.**
  Set `K'' := K_1' (+) I_1`. Then `K'' in F` and
  `dim K'' = dim K_1' + dim I_1 = dim K_1 + dim I_1 = dim K' = dim K`,
  so `K'' in F(dim K)` with `Hom_A(K'', tau_0) != 0`, contradicting (2).

- **Case 2: `Hom_A(K_1', t_1) != 0`.**
  In particular `t_1 != 0`. Pick a nonzero morphism `psi : K_1' -> t_1`.
  Pull back `0 -> I_1 -> Q -> C_1 -> 0` along the inclusion `t_1 -> C_1` to
  obtain the intermediate submodule `I_1 <= Itilde_1 <= Q` fitting into short
  exact sequences

  ```text
  0 -> I_1 --iota--> Itilde_1 --pi--> t_1 -> 0,
  0 -> Itilde_1 -> Q -> q_1 -> 0.
  ```

  Form the pullback `E = { (y, x) in Itilde_1 (+) K_1' : pi(y) = psi(x) }` of
  `pi : Itilde_1 ->> t_1` along `psi : K_1' -> t_1`, with projection
  `phi : E -> Itilde_1`, `(y, x) |-> y`:

  ```text
  0 -> I_1 -> E        -> K_1' -> 0
        ||    | phi       | psi
  0 -> I_1 -> Itilde_1 -> t_1  -> 0.
  ```

  Directly from the pullback definition:
  1. Because `pi` is surjective, `E -> K_1'` is surjective with kernel
     `{ (iota(a), 0) : a in I_1 } ~= I_1`, so `0 -> I_1 -> E -> K_1' -> 0` is
     exact. Since `I_1, K_1' in F` and `F` is extension-closed, `E in F` and
     `dim E = dim I_1 + dim K_1' = dim I_1 + dim K_1 = dim K`, i.e.
     `E in F(dim K)`.
  2. `im(phi) = pi^{-1}(im psi) <= Itilde_1`, so `I_1 <= im(phi)` (hence
     `im(phi) != 0`) and `pi` induces an isomorphism
     `Itilde_1 / im(phi) ~= t_1 / im(psi)`.
  3. Define `f_new : E -> Q` as the composition `E --phi--> Itilde_1 -> Q`.
     Then `im(f_new) = im(phi) != 0`, so `(E, f_new) in P`.
  4. By the Third Isomorphism Theorem applied to `im(phi) <= Itilde_1 <= Q`,
     there is a short exact sequence

     ```text
     0 -> Itilde_1 / im(phi) -> Q / im(phi) -> Q / Itilde_1 -> 0,
     ```

     where `Q / im(phi) = coker(f_new)`, `Q / Itilde_1 ~= q_1 in F`, and
     `Itilde_1 / im(phi) ~= t_1 / im(psi)` is a quotient of `t_1 in T`, hence
     lies in `T`. By uniqueness of the canonical torsion-pair decomposition,
     `t(coker f_new) ~= t_1 / im(psi)`. Since `psi != 0`, `im(psi) != 0`, and
     therefore

     ```text
     length(t(coker f_new)) = length(t_1) - length(im psi)
                            < length(t_1) = length(t(coker f)),
     ```

     contradicting the minimality of `(K', f) in P`.

Both cases give a contradiction, so (2) is false. QED.

## Proof of Theorem 3 (Grothendieck monoid isomorphism and cancellativity)

Every conflation in `E` is a short exact sequence in `mod A`, so `dim` is
additive on conflations and induces a surjective monoid homomorphism

```text
Phi : M(E) ->> { dim X : X in E } <= N^n.
```

Because `E` is closed under finite direct sums and contains `0`, every element
of `M(E)` has the form `[X]` for some `X in E`. Thus injectivity of `Phi` (and
hence cancellativity of `M(E)`, since `N^n` is cancellative) is equivalent to:
for all `X, Y in E` with `dim X = dim Y`, `[X] = [Y]` in `M(E)`.

**Reduction to torsion-free classes.** If `E = T` is a torsion class in
`mod A`, standard duality `D : (mod A)^op -> mod A^op` restricts to an exact
anti-equivalence `T^op -> D(T)` onto a torsion-free class `D(T)` in `mod A^op`,
where `A^op` also has all torsion classes functorially finite. Under `D`,
`[D(X) : D(S_i)] = [X : S_i]` for all `i`, and `D` induces an isomorphism
`M(T) ~= M(D(T))`. Hence it suffices to prove the statement when `E = F` is a
torsion-free class in `mod A`, with torsion partner `T = {}^perp F`.

**Induction on `L = length(X) = length(Y)`.** The base case `L = 0` is trivial
(`X = Y = 0`). Now let `L >= 1` and assume that whenever `U, V in F` satisfy
`dim U = dim V` and `length(U) < L`, we have `[U] = [V]` in `M(F)`.

Suppose for contradiction that there exist `d in N^n` with `sum_i d_i = L` and
modules `X_0, Y_0 in F(d)` with `[X_0] != [Y_0]` in `M(F)`. Set

```text
C_1 := { X in F(d) : [X] = [X_0] in M(F) },
C_2 := { Y in F(d) : [Y] = [Y_0] in M(F) }.
```

Then `C_1` and `C_2` are nonempty and disjoint. Consider the set of triples

```text
S := { (X, Y, f) : X in C_1,  Y in C_2,  0 != f in Hom_A(X, Y) }.
```

By Theorem 1, `Hom_A(X_0, Y_0) != 0`, so `S` is nonempty. Choose
`(X, Y, f) in S` minimizing `length(t(coker f))`. Put

```text
K = ker(f),    I = im(f),    C = coker(f),
tau_0 = t(C) in T,    Q = f(C) in F.
```

Pull back `0 -> I -> Y -> C -> 0` along `tau_0 -> C` to obtain an intermediate
submodule `I <= Itilde <= Y` fitting into three short exact sequences:

```text
0 -> K -> X -> I -> 0,            (a)
0 -> I -> Itilde -> tau_0 -> 0,   (b)
0 -> Itilde -> Y -> Q -> 0.       (c)
```

Because `F` is submodule-closed, `K, I, Itilde in F`, and `Q = f(C) in F`.
Hence (a) and (c) are conflations in `F`, giving in `M(F)`:

```text
[X] = [K] + [I],        [Y] = [Itilde] + [Q].
```

Note the following properties:

- `I != 0` because `f != 0`.
- `K != 0`: if `K = 0`, then `f : X -> Y` is injective between modules of the
  same finite length `L`, hence an isomorphism, contradicting `C_1 cap C_2 =
  empty`.
- `length(K) = L - length(I) < L`.
- `dim K = d - dim I = dim C = dim Q + dim tau_0`.
- `tau_0 != 0`: if `tau_0 = 0`, then `Itilde = I` from (b) and `dim K = dim Q`
  with `length(K) < L`; the induction hypothesis gives `[K] = [Q]` in `M(F)`,
  whence `[X] = [K] + [I] = [Q] + [Itilde] = [Y]`, contradicting
  `C_1 cap C_2 = empty`.

Now apply **Theorem 2 (`TDH`)** to `(K, Q, tau_0)`: there exist
`K' in F(dim K)` and a nonzero morphism `psi : K' -> tau_0`. Since
`length(K') = length(K) < L`, the induction hypothesis gives `[K'] = [K]` in
`M(F)`.

Form the pullback of (b) along `psi : K' -> tau_0`:

```text
0 -> I -> E      -> K'    -> 0
     ||   | phi     | psi
0 -> I -> Itilde -> tau_0 -> 0.
```

Then:

1. `E in F` (as an extension of `K' in F` by `I in F`), and in `M(F)`:
   `[E] = [I] + [K'] = [I] + [K] = [X] = [X_0]`, so `E in C_1`.
2. Set `Y' := Itilde (+) Q in F`. In `M(F)`:
   `[Y'] = [Itilde] + [Q] = [Y] = [Y_0]`, so `Y' in C_2`.
3. Define `f' := (phi, 0) : E -> Itilde (+) Q = Y'`. Because `I <= im(phi)`
   and `I != 0`, we have `f' != 0`, so `(E, Y', f') in S`.
4. As in Case 2 of Theorem 2, `coker(phi) ~= tau_0 / im(psi) in T`, so
   `coker(f') = coker(phi) (+) Q ~= (tau_0 / im(psi)) (+) Q` has torsion part
   `t(coker f') ~= tau_0 / im(psi)`. Since `psi != 0`,

   ```text
   length(t(coker f')) = length(tau_0) - length(im psi)
                       < length(tau_0) = length(t(coker f)),
   ```

   contradicting the minimality of `(X, Y, f) in S`.

Therefore `Phi : M(E) -> { dim X : X in E }` is injective, hence an
isomorphism, and `M(E)` is cancellative. QED.

## Sharpness boundaries and out-of-scope questions

1. **Why all torsion classes functorially finite (`tau`-tilting finiteness) is
   sharp for `TDH`:** Even if `F` itself has only finitely many indecomposables
   (`|ind F| < infinity`) over a `tau`-tilting infinite algebra `A`, `TDH` can
   fail. Explicit counterexample over any field `k`: let `A = k(1 -a-> 2,
   1 -b-> 2, 2 -c-> 3) / (c b)` (paths written right-to-left: `c` follows `b`,
   so `c b = 0` while `c a != 0`). Let `K` be the uniserial module of dimension
   `(1, 1, 1)` with `a = 1, b = 0, c = 1`. Since `0 -> S_2 -> P_1 -> K -> 0`
   and `Hom_A(S_2, K) = Hom_A(S_2, 2/3) = Hom_A(S_2, S_3) = 0`, the subcategory
   `F = Filt(Sub K) = add(S_3, 2/3, K)` is a 3-indecomposable torsion-free
   class in `mod A`. Take `Q = S_3 in F` and `tau_0 = R_1(1)` (`a = 1, b = 1,
   c = 0`, dim `(1, 1, 0)`). Any map `tau_0 -> K` kills `im(b) = e_2 tau_0`,
   hence kills `e_1 tau_0` since `a` is an isomorphism in `K`, so
   `tau_0 in T = {}^perp F`. We have `dim K = dim Q + dim tau_0`, `K` is the
   unique module in `F(1, 1, 1)`, yet `Hom_A(K, tau_0) = Hom_{k(1=>2)}(R_0(1),
   R_1(1)) = 0`. (Here `Filt(Fac K)` contains the infinite regular tube
   `R_0(n)` and is not functorially finite, so Step 1 of `TDH` loses Theorem 1
   on `K` vs `Q (+) tau_0`.)
2. **Enomoto's broader Problem 2 (arXiv:1908.05446v3, Section 8):** Theorem 3
   settles Problem 2 negatively for every torsion class and every torsion-free
   class over every `tau`-tilting finite (in particular, every
   representation-finite) Artin algebra. Two adjacent regimes outside the
   campaign target `CAMPAIGN.md` remain open:
   - finite-type torsion-free classes `F` (`|ind F| < infinity`) inside
     `mod A` for a `tau`-tilting **infinite** Artin algebra `A`; and
   - finite-type cotilting perpendicular categories `{}^perp U` with
     `inj.dim U >= 2`.
3. **Exploratory sanity checks (scratch only):** Before finalizing the proof,
   the `TDH` statement was stress-tested across 83,000+ triples `(tau_0, dim Q,
   dim K)` on 11 representation-finite `GF(2)` bound algebras (preprojective
   `A_3`/`A_4`, `Brauer Y_4` with `m=1,2`, `Brauer double-Y_5`, `TrivExt(D_4)`,
   `Auslander(A_3)`, `Auslander(k[x]/x^3)`, `Cluster(D_4)`/`Cluster(D_5)`,
   `Loop_u3`, `Bound_affD4`, `CommSq_back`) with 0 violations, and the
   constructive pullback loop of Theorem 3 was executed directly in `qpa` on
   600 disjoint equal-dimension pairs across `Preproj_A3`, `Brauer_Y4_mod_soc`,
   and `Cluster_D4_double_tri`, with every explicit QPA pullback satisfying all
   invariants and terminating cleanly. These scratch scripts live under
   `.research-scratch/grothendieck-monoid-cancellation/session1/` and are not
   promoted to durable computational claims.
