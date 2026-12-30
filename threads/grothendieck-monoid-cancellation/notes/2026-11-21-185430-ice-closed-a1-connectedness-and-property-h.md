# ICE/IKE-closed cancellativity, A^1-chain-connectedness of F(d), and sharp characterization of Property (H)

Date: 2026-11-21T18:54:30+09:00
Agent: Antigravity (Gemini 4 Neon, High)
Type: immediate corollaries of Claim 16 and structural characterization of Property (H)
Campaign: grothendieck-monoid-cancellation
Status: proved/agent (not independently audited; not owner-checked)

## Overview

Building on the Direct Pullback Ascent proof of Claim 16
(`notes/2026-11-21-175148-direct-pullback-ascent-and-quotient-exchange-proofs.md`),
which uses the ambient algebra hypothesis solely through **Property (H)**
(`dim U = dim V != 0 => Hom_A(U, V) != 0`), we establish three groups of results:

1. **ICE-closed and IKE-closed cancellativity (Theorem 1):** Over any Artin
   algebra `A` satisfying Property (H) (in particular, any `tau`-tilting finite
   or representation-finite algebra over any field), every `ICE`-closed and
   every `IKE`-closed subcategory `C <= mod A` has
   `M(C) ~= { dim_A X : X in C } <= N^n` (hence cancellative).
2. **Geometric connectedness (Theorem 2):** Over any algebraically closed field
   `k`, for any basic finite-dimensional `k`-algebra `A` satisfying Property (H)
   and any torsion, torsion-free, `ICE`-closed, or `IKE`-closed subcategory
   `E <= mod A`, every nonempty fixed-dimension locus `E(d) <= Rep_A(d)` is
   connected (with any two `GL_d`-orbits connected by at most `2(|d| - 1)`
   affine lines `A^1` inside `E(d)`).
3. **Sharp characterization of Property (H) (Theorems 3--4):** Over any field
   `K`, Property (H) is equivalent to Asai's condition that every torsion class
   `T in tors A` is *numerically disjoint*; it implies Asai's Bicompact
   Conjecture for `A`, weak semistability `T_theta <= T <= Tbar_theta` for all
   `T in tors A`, `Q`-linear independence of every Hom-orthogonal set, and
   uniqueness of `{S_1, ..., S_n}` as the sole semibrick of size `n`. Over
   algebraically closed `K`, Property (H) forces brick-discreteness,
   `E`-finiteness (every rational ray in the `g`-fan), stability-discreteness,
   and `g`-tameness; hence `Property (H) <=> tau-tilting finite` holds
   unconditionally under any of Enomoto's Infinite Semibrick Conjecture,
   Mousavand's Unique-Rank-`n`-Semibrick Conjecture, Demonet's Lattice Point
   Conjecture, or the Second brick-Brauer--Thrall Conjecture.

## Theorem 1 (Cancellativity for ICE-closed and IKE-closed subcategories)

Let `A` be an Artin algebra satisfying **Property (H)** (in particular, any
representation-finite Artin algebra or any finite-dimensional `tau`-tilting
finite `K`-algebra over any field `K`), and let `C <= mod A` be either an
`ICE`-closed subcategory (closed under images, cokernels of morphisms in `C`,
and extensions) or an `IKE`-closed subcategory (closed under images, kernels of
morphisms in `C`, and extensions), equipped with the induced exact structure.
Then the ambient composition-multiplicity vector map `[X] |-> dim_A X` induces
a monoid isomorphism

```text
M(C)  ~->  { dim_A X : X in C }  <=  N^n,
```

with any two nonzero `X, Y in C` of equal dimension connected by at most
`2(length_A(X) - 1)` elementary conflation replacements in `C`. In particular,
`M(C)` is cancellative.

### Proof

By standard duality `D : (mod A)^op -> mod A^op`—which preserves Property (H)
via `Hom_{A^op}(U, V) ~= Hom_A(D(V), D(U))`, preserves composition-multiplicity
vectors, induces `M(C) ~= M(D(C))`, and exchanges `ICE`-closed subcategories in
`mod A` with `IKE`-closed subcategories in `mod A^op`—it suffices to treat the
case where `C <= mod A` is **`IKE`-closed**.

By the dual of Enomoto--Sakai (*ICE-closed subcategories and wide tau-tilting
modules*, arXiv:2010.05433v2, Theorem A / Corollary `cor:widetors`, lines
214--220 and 739--746, valid for any abelian length category `A`—in particular
`mod A` for any Artin algebra), there exists a **wide subcategory**
`W <= mod A` (an exact full abelian subcategory closed under kernels,
cokernels, and extensions in `mod A`) such that `C` is a **torsion-free class
in `W`** (closed under finite direct sums, `W`-subobjects, and extensions).

Fix `X, Y in C` with `dim_A X = dim_A Y`. Choose `L in C` and a `W`-subobject
`R <= Y` (automatically `R in C`) satisfying `[L] + [R] = [X]` in `M(C)`
(the pair `(X, 0)` witnesses nonemptiness), minimizing `length_A(L)`. Applying
`dim_A` to `[L] + [R] = [X]` yields
`dim_A L + dim_A R = dim_A X = dim_A Y = dim_A(Y / R) + dim_A R`,
so `dim_A L = dim_A(Y / R)`.

Because `R <= Y` lie in the wide subcategory `W`, the quotient `Y / R` lies in
`W` (with quotient map `q : Y ->> Y / R` in `W`). Suppose `L != 0`. Then `L`
and `Y / R` are nonzero modules in `W <= mod A` with equal ambient dimension
vectors, so Property (H) supplies a nonzero morphism `f : L -> Y / R` (which
lies in `W` since `W` is full). Form the pullback in `mod A`:

```text
P := ker((f, -q) : L (+) Y -> Y / R) = { (l, y) in L (+) Y : f(l) = q(y) }.
```

Because `W` is closed under finite direct sums and kernels in `mod A`, we have
`P in W`, and `P <= L (+) Y` is a `W`-subobject of `L (+) Y in C`, whence
`P in C`. Likewise `L' := ker(f) <= L` and `R' := q^{-1}(im f) = im(P -> Y) <= Y`
are `W`-subobjects of objects in `C`, hence lie in `C`. The two coordinate
projections of `P` give short exact sequences in `C`:

```text
0 -> R -> P -> L -> 0,        0 -> L' -> P -> R' -> 0,
```

yielding `[X] = [L] + [R] = [P] = [L'] + [R']` in `M(C)`. Since `f != 0`,
`length_A(L') < length_A(L)`, contradicting minimality. Hence `L = 0`, which
forces `dim_A(Y / R) = 0`, `R = Y`, and `[X] = [Y]` in `M(C)`. Counting
elementary replacements along the pullback chain gives the bound
`<= 2(length_A(X) - 1)` exactly as in Claim 16. QED.

## Theorem 2 (A^1-chain-connectedness of fixed-dimension loci over algebraically closed fields)

Let `k` be an algebraically closed field, let `A = kQ / I` be a basic
finite-dimensional `k`-algebra satisfying Property (H) (in particular, any
`tau`-tilting finite `k`-algebra), and let `E <= mod A` be a torsion-free
class, torsion class, `ICE`-closed subcategory, or `IKE`-closed subcategory.
For every dimension vector `d in N^{Q_0}`:

1. Any two `GL_d`-orbits in `E(d) := Rep_A(d) cap E` are connected by a chain
   of at most `2(|d| - 1)` morphisms `gamma : A^1 -> Rep_A(d)` whose images lie
   completely inside `E(d)`.
2. In particular, every nonempty `E(d)` is connected in the Zariski topology
   (and path-connected in the Euclidean topology when `k = C`).

### Proof

By Theorem 1 and Claim 16, any two objects `X, Y in E(d)` are connected by a
chain of at most `2(|d| - 1)` elementary conflation replacements in `E`
(replacing a direct summand `M` of `M (+) W` by `U (+) V` via a short exact
sequence `0 -> U -> M -> V -> 0` in `E`, which yields a short exact sequence
`0 -> U (+) W -> M (+) W -> V -> 0` in `E` of total dimension `d`).

Given any short exact sequence `0 -> U' -> E' -> V' -> 0` in `E` with
`dim E' = d`, choose a `k`-vector space splitting `E'_i = U'_i (+) V'_i` at
each vertex `i in Q_0`. In this block basis, each arrow acts by an
upper-triangular matrix

```text
E'(alpha) = ( U'(alpha)   phi_alpha )
            (     0       V'(alpha) ).
```

For each `t in k`, define `E'_t in Rep_Q(d)` by replacing `phi_alpha` with
`t * phi_alpha`. For every path `p = alpha_m ... alpha_1`, matrix
multiplication shows that `E'_t(p)` has diagonal blocks `U'(p)`, `V'(p)` and
off-diagonal `(1, 2)`-block equal to `t` times the `(1, 2)`-block of `E'(p)`.
Consequently, for every relation `sum c_p p in I`, `E'_t(sum c_p p) = 0`
because `U'`, `V'`, and `E'` all satisfy `I`. Thus `t |-> E'_t` defines a
morphism of affine varieties `gamma : A^1 -> Rep_A(d)` with `gamma(1) = E'`
and `gamma(0) = U' (+) V'`. For every `t != 0`, conjugating by
`diag(t * id_{U'}, id_{V'})` shows `E'_t ~= E' in E`, while `E'_0 = U' (+) V'
in E`. Hence `gamma(A^1) <= E(d)`, connecting the orbit of `E'` to the orbit
of `U' (+) V'`.

Since each `GL_d`-orbit is the image of the irreducible (and over `C`,
path-connected) variety `GL_d` and each `gamma(A^1)` is irreducible (and over
`C`, path-connected), `E(d)` is connected in the Zariski topology (and
path-connected in the Euclidean topology when `k = C`). QED.

## Theorem 3 (Equivalence with numerical disjointness and semibrick rigidity over arbitrary fields)

Let `K` be an arbitrary field and `A` a finite-dimensional `K`-algebra with `n`
simple modules `S_1, ..., S_n`. First note that Property (H) (`dim U = dim V
!= 0 => Hom_A(U, V) != 0`) is equivalent to its proportional form
`a * dim U = b * dim V (a, b in Z_{>0}) => Hom_A(U, V) != 0`, because
`Hom_A(U^a, V^b) ~= Hom_A(U, V)^{ab}`.

1. **Equivalence with Asai's numerical disjointness:** `A` satisfies Property
   (H) if and only if every torsion class `T in tors A` is *numerically
   disjoint* (in the sense of Asai, *Bicompact torsion classes and conjectures
   on brick infinite algebras*, arXiv:2604.04505v2, lines 332--334 and
   953--966: no nonzero `X in T` and `Y in T^perp` satisfy `dim X = dim Y`),
   equivalently `cone(T) cap cone(T^perp) = {0}` for all `T in tors A`.
2. **Asai's Bicompact Conjecture:** If `A` satisfies Property (H), then every
   bicompact torsion class in `mod A` is functorially finite.
3. **Weak semistability of all torsion classes:** If `A` satisfies Property
   (H), then for every nontrivial torsion class `T in tors A`, there exists
   `0 != theta in K_0(proj A)_R` such that `T_theta <= T <= Tbar_theta`.
4. **Hom-orthogonal and semibrick rigidity:** If `A` satisfies Property (H),
   then:
   - every Hom-orthogonal set `{ X_i }` of nonzero modules in `mod A` has
     `Q`-linearly independent dimension vectors, hence size at most `n`; and
   - `{ S_1, ..., S_n }` is the **unique** semibrick of size `n` in `mod A`.

### Proof

**(1)** If `A` satisfies (H) and `T in tors A`, then any nonzero `X in T`,
`Y in T^perp` satisfy `Hom_A(X, Y) = 0`, hence `dim X != dim Y`. Conversely,
if `dim U = dim V != 0` and `Hom_A(U, V) = 0`, then `T := Filt(Fac U)` has
`U in T` and `V in T^perp`, so `T` is not numerically disjoint. Equivalence with
`cone(T) cap cone(T^perp) = {0}` is Asai, arXiv:2604.04505v2, Lemma
`Lem_C_F_C_S` (lines 1020--1056).

**(2)** Immediate from (1) and Asai, arXiv:2604.04505v2, Theorem
`Thm_bicpt_num_dis` (lines 982--987: `T` is functorially finite iff `T` is
bicompact and numerically disjoint, valid over any field `K`).

**(3)** By (1) and Lemma `Lem_C_F_C_S`, `C := cone(T) - cone(T^perp) <= R^n` is
a strongly convex cone (`C cap (-C) = {0}`), so `C` contains no line and hence
`0 notin int(C)`. By the supporting hyperplane theorem in `R^n`, there exists
`0 != theta in K_0(proj A)_R` with `theta(v) >= 0` for all `v in C`, i.e.
`theta(X) >= 0` for all `X in T` and `theta(Y) <= 0` for all `Y in T^perp`.
Since `T` is quotient-closed, every `X in T` has `theta(X') >= 0` on all
quotients `X'`, so `T <= Tbar_theta`. Since `T^perp` is submodule-closed, every
`Y in T^perp` has `theta(Y') <= 0` on all submodules `Y'`, so
`T^perp <= Fbar_theta = (T_theta)^perp`, hence `T_theta <= T`.

**(4)** Suppose `{ X_i }` is a Hom-orthogonal set of nonzero modules with a
nontrivial `Q`-linear dependence among their dimension vectors. Clearing
denominators and separating positive and negative terms yields disjoint finite
subsets `I_+`, `I_-` and positive integers `a_i, b_j` with
`sum_{i in I_+} a_i dim X_i = sum_{j in I_-} b_j dim X_j != 0`. Setting
`U = oplus_{i in I_+} X_i^{a_i}` and `V = oplus_{j in I_-} X_j^{b_j}` gives
`dim U = dim V != 0` with `Hom_A(U, V) = 0`, contradicting (H). Thus the
dimension vectors are `Q`-linearly independent, so the set has size at most `n`.

Now let `S = { B_1, ..., B_n }` be a semibrick of size `n`. Then
`{ dim B_1, ..., dim B_n }` is a `Q`-basis of `Q^n`. Suppose there is a nonzero
`Y in S^perp`. Writing `dim Y` in this basis and clearing denominators gives
disjoint `I_+`, `I_- <= {1, ..., n}` and positive integers `a, c_i, d_j` with

```text
a * dim Y + sum_{j in I_-} d_j dim B_j = sum_{i in I_+} c_i dim B_i.
```

Set `U := oplus_{i in I_+} B_i^{c_i}` and
`V := Y^a (+) oplus_{j in I_-} B_j^{d_j}`. Since `Y != 0`, `dim U = dim V != 0`,
while `Hom_A(U, V) = 0` because `Y in S^perp` and `S` is a semibrick
(`I_+ cap I_- = empty`), contradicting (H). Hence `S^perp = 0`, so
`Filt(Fac S) = mod A`.

Finally, suppose some `B_i in S` is not simple, and pick a proper simple
submodule `S_k < B_i`. Since `S_k in Filt(Fac S)` is simple, there exists
`B_j in S` with a surjection `B_j ->> S_k`. The composition
`B_j ->> S_k -> B_i` is nonzero: if `j != i`, this contradicts
`Hom_A(B_j, B_i) = 0`; if `j = i`, it is a nonzero non-isomorphism in
`End_A(B_i)` (as `S_k < B_i`), contradicting that `B_i` is a brick. Hence every
`B_i` is simple, so `S = { S_1, ..., S_n }`. QED.

## Theorem 4 (Algebraically closed fields: brick-discreteness, E-finiteness, and conditional equivalence)

Let `K` be an algebraically closed field and `A` a finite-dimensional
`K`-algebra satisfying **Property (H)**. Then:

1. **`A` is brick-discrete:** for every dimension vector `d`, `Rep_A(d)`
   contains only finitely many isomorphism classes of bricks.
2. **`A` is `E`-finite, stably-discrete (multiplicity-free), and `g`-tame:**
   every integral `g`-vector `theta in K_0(proj A)` lies in the `tau`-tilting
   fan `Delta(A)`, and `Delta(A)` is dense in `K_0(proj A)_R`.
3. **Conditional equivalence with `tau`-tilting finiteness:** Over `K`
   algebraically closed (resp. over an arbitrary field `K`),
   `Property (H) <=> A is tau-tilting finite` holds unconditionally for every
   algebra satisfying any of:
   - Enomoto's Infinite Semibrick Conjecture (arbitrary `K`,
     arXiv:2005.01626, Conjecture 5.12);
   - Mousavand's Unique-Rank-`n`-Semibrick Conjecture (arbitrary `K`,
     arXiv:2407.20877v2, lines 240--241);
   - Mousavand's Second brick-Brauer--Thrall Conjecture (algebraically closed
     `K`); or
   - Demonet's Lattice Point Conjecture (algebraically closed `K`).

### Proof

**(1)** Suppose for contradiction that for some dimension vector `d`, the
locally closed subset `brick(d) = { M in Rep_A(d) : dim_K End_A(M) = 1 }`
contains infinitely many `GL_d`-orbits. Among all irreducible locally closed
subvarieties `Z <= brick(d)` containing infinitely many `GL_d`-orbits, choose
one of **minimal dimension**. Then `Z` cannot contain a dense `GL_d`-orbit `O`
(otherwise `Z \ O` would be a proper closed subset of strictly smaller
dimension still containing infinitely many orbits, so one of its irreducible
components would contradict minimality of `dim Z`).

Pick any `M_0 in Z`. For `M in Z`, `Hom_A(M_0, M)` is the kernel of a regular
family of linear maps `Phi(M) : End_K(K^d) -> V_d`. By Property (H),
`dim_K ker Phi(M) >= 1` for all `M in Z`, while `dim_K ker Phi(M_0) =
dim_K End_A(M_0) = 1` (spanned by `id_{M_0}`). By upper semicontinuity of
kernel dimension, there is a nonempty Zariski-open neighborhood `U <= Z` of
`M_0` on which `dim_K ker Phi(M) = 1` identically. Thus `ker Phi|_U` is a
rank-1 algebraic vector subbundle of `U x End_K(K^d)`. Passing to a smaller
open neighborhood `V <= U` of `M_0`, there is a regular map `f : V -> End_K(K^d)`
such that `0 != f(M) in Hom_A(M_0, M)` for all `M in V` and `f(M_0) = id_{M_0}`.
Since `det f(M_0) = 1 != 0`, the open set `W := { M in V : det f(M) != 0 }` is
a nonempty Zariski-open (hence dense) subset of the irreducible variety `Z`,
and every `M in W` satisfies `M ~= M_0`, contradicting that `Z` has no dense
`GL_d`-orbit.

**(2)** Immediate from (1) and Mousavand (*A Proof of the Second
brick-Brauer--Thrall Conjecture for E-infinite algebras*, arXiv:2609.31417v2,
Theorem A, Theorem B, and Corollary C, lines 140--180): any `E`-infinite
algebra (equivalently, any algebra with a rational ray outside its
`tau`-tilting fan) admits infinitely many `theta`-stable bricks of a fixed
dimension vector `d`, contradicting (1) (and also Theorem 3(4)).

**(3)** Immediate from Theorem 3(4) and parts (1)--(2) above, together with
Claim 13 (`tau`-tilting finite => Property (H)). QED.

## Open frontier for the unconditional converse

Property (H) passes to all quotient algebras `A / I` and wide subcategories
`W <= mod A`. Hence any counterexample to `Property (H) => tau-tilting finite`
over an algebraically closed field would admit a quotient that is **minimal
brick-infinite, `E`-finite (`g`-tame), stably-discrete, and satisfies Property
(H)**—simultaneously refuting Demonet's Lattice Point Conjecture, Enomoto's
Infinite Semibrick Conjecture, Mousavand's Second bBT Conjecture, and
Mousavand's Unique-Rank-`n`-Semibrick Conjecture (matching the exact open
reduction frontier of Mousavand, arXiv:2609.31417v2, Corollary F).
Conversely, Property (H) supplies extra structure beyond `E`-finiteness and
semibrick rigidity—namely `T_theta <= T <= Tbar_theta` for every `T in tors A`,
`M(F) ~= dim F` for every (even non-functorially-finite) `F in torf A`, and
infinite ascending monobrick chains `S_1 -> S_2 -> ...` in `simp(F)` with all
cokernels `S_j / S_i in T` whenever `F` is non-compact—making
`Property (H) => tau-tilting finite` a natural intermediate target toward
Enomoto's Infinite Semibrick Conjecture.
