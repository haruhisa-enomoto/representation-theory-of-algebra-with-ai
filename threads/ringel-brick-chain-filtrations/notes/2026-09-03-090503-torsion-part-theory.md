# Torsion parts of a module: structure, bounds, and the multiplicity-free factorial bound

Date: 2026-09-03T09:05:03+09:00
Agent: Claude (Fable 5.1)

Throughout, `A` is an artin algebra unless a field is named, modules are
finitely generated left modules, `tors A` is the lattice of torsion classes,
`t_T(M)` is the `T`-torsion part of `M`, and for a class `X` of modules `T(X)`
denotes the smallest torsion class containing `X` (`= Filt(Gen X)`).  A
submodule `U` of `M` is a **torsion part** if `U = t_T(M)` for some torsion
class `T`; write `Sol(M)` for the set of torsion parts ordered by inclusion.
`E(B)` is the class of modules filtered by copies of a brick `B`; a
**foundation** of `M` is a nonzero homogeneous torsion part `X ∈ E(B)`, and
`B` is then its foundation brick.  Brick chain filtrations (BCF) are as in
Ringel, arXiv:2411.18427v4, with proper inclusions.

Evidence levels are stated per item.  Claim 8 of this thread is the field
case of item 1; its proof note is
`2026-08-12-202140-brick-chain-filtration-finiteness-over-fields.md`, and the
foundation recursion is from
`2026-08-13-000838-ringel-factorial-reduction-and-search-boundary.md`.

## 1. Torsion parts are the solid submodules (proved/agent; also Pavon)

For a submodule `U` of `M`: `Hom(U, M/U) = 0` iff `U = t_T(M)` for some
torsion class `T`.  If `U = t_T(M)` then `M/U` is torsion-free, so
`Hom(U, M/U) = 0`.  Conversely, if `Hom(U, M/U) = 0` then `Hom(T(U), M/U) = 0`
because `T(U) = Filt(Gen U)`, so `U = t_{T(U)}(M)`.  The set of torsion
classes with `t_T(M) = U` is the interval `[T(U), ^perp(M/U)]`, and these
intervals partition `tors A`.  (Pavon, arXiv:2312.04384v1 Lemma
`torsion-characterisation`, and arXiv:2509.12983v2 Section 2, have the same
statements.)  Consequently a torsion part is the only submodule of `M` in its
isomorphism class, and `Sol(M^n) ≅ Sol(M)`, `Sol_A(M) = Sol_{A/ann M}(M)`.

Claim 8 therefore says: over a field, `T ↦ t_T(M)` has finite image and
partitions `tors A` into finitely many intervals.

## 2. Torsion-class finiteness is detected by one module (proved/agent)

**Theorem A.**  Let `A` be a finite-dimensional algebra over a field.  The
following are equivalent.

1. `A` is τ-tilting finite.
2. There is a module `M` such that `T ↦ t_T(M)` is injective on `tors A`.
3. There is a module `M` such that `T = T(t_T(M))` for every `T ∈ tors A`.

Proof.  (3) ⇒ (2) is clear.  (2) ⇒ (1): the image is finite by claim 8, so
`tors A` is finite, which is τ-tilting finiteness by Demonet--Iyama--Jasso,
arXiv:1503.00285v6 (τ-tilting finite iff `tors A` finite iff brick finite; Corollary at TeX lines 476--489 gives `ftors A` finite ⇒ τ-tilting finite, the Theorem at TeX lines 876--888 gives τ-tilting finite ⇒ `tors A` finite, and the brick-finiteness statement is at TeX line 113).
(1) ⇒ (3): let `M` be the direct sum of the finitely many bricks.  Then
`t_T(M) = ⊕_B t_T(B)` and `t_T(B) = B` iff `B ∈ T`, so
`T(t_T(M)) ⊇ Filt(brick T) = T` by Demonet--Iyama--Reading--Reiten--Thomas,
arXiv:1711.01785v2 (TeX line 1479, with `U = 0`), and `T(t_T(M)) ⊆ T`
because `t_T(M) ∈ T`.  ∎

This is the torsion-class analogue of Asai--Iyama, arXiv:2404.13232v3,
Proposition `M-TF brick all` (brick finite iff some `M`-TF equivalence is the
TF equivalence).  For τ-tilting infinite `A` and every `M`, some fiber
interval `[T(U), ^perp(M/U)]` is infinite.

## 3. Uniform bound independent of the algebra (proved/agent; Heintz as input)

**Theorem B.**  Let `A` be a finite-dimensional algebra over a field `k` and
`M` a module with `n = dim_k M`.  Then

    |Sol(M)| ≤ Σ_{d=0}^{n} C(n,d) · 2^{d(n-d)}.

Hence the number of brick chain filtrations of `M` is bounded by a function of
`dim_k M` alone.  For a basic algebra over an algebraically closed field,
`dim_k M` is the length.

Proof.  Base change to the algebraic closure is injective on torsion parts
(`Hom` commutes with base change) and preserves the property of being an
isolated reduced point, so assume `k` algebraically closed.  Fix `d` and a
`d`-subset of a basis of `M`; on the corresponding affine chart of the
Grassmannian, a subspace is the graph of `X ∈ Hom(k^d, k^{n-d})`, and the
condition `aU ⊆ U` for a basis element `a` of `A` reads
`a_21 + a_22 X = X(a_11 + a_12 X)`, a system of quadrics in `N = d(n-d)`
variables.  The `d`-dimensional torsion parts are isolated points of the
closed set `Z ⊆ A^N` cut out by these quadrics (claim 8, Proposition 2.2),
and the `C(n,d)` charts cover.  It remains to show that a closed subset
`Z = V(f_1, …, f_s)` of `A^N` with all `deg f_i ≤ 2` has at most `2^N`
isolated points.

Choose `g_1, …, g_N` in the linear span of the `f_i` inductively so that, with
`Y_j = V(g_1, …, g_j)`, every irreducible component of `Y_j` not contained in
`Z` has dimension at most `N - j`.  Given `Y_{j-1}`, pick one point outside
`Z` on each component not contained in `Z`; some `f_i` is nonzero at each
such point, so a generic linear combination `g_j` is nonzero at all of them.
Then `g_j` vanishes on `Z` and is not identically zero on any such component
`C`, so every component of `C ∩ V(g_j)` has dimension `dim C - 1` (Krull), and
every component of `Y_j` is a component of `C ∩ V(g_j)` for some component `C`
of `Y_{j-1}` or is contained in `Z`.  At `j = N` the components of `Y_N` not
in `Z` are points.  If `p` is an isolated point of `Z` and `C` a component of
`Y_N` through `p`, then either `C ⊆ Z`, so `C = {p}` because `p` is isolated
in `Z`, or `C` is a point; so `{p}` is a component of `Y_N`.  By the Bézout
inequality of Heintz (Theoret. Comput. Sci. 24 (1983), Theorem 1: for affine
varieties `deg(V ∩ W) ≤ deg V · deg W`, with `deg` the sum of the degrees of
the components), the number of components of `Y_N` is at most
`∏ deg V(g_j) ≤ 2^N`.  ∎

## 4. Derived-equivalence intervals (proved/agent from Pavon plus claim 8)

**Theorem C.**  Let `A` be a finite-dimensional algebra over a field with
global dimension at most two.  The set `tors^d(A)` of torsion pairs whose HRS
tilt induces a derived equivalence is a union of at most `|Sol(A ⊕ DA)|`
intervals of `tors A`, in particular of finitely many.

Proof.  Pavon, arXiv:2509.12983v2, Corollary `derived-partition` (TeX lines
936--950): for an artin algebra of global dimension at most two, each interval
`tors((A ⊕ DA)/ε)` lies inside or outside `tors^d(A)`.  These intervals are
the fibers of `T ↦ t_T(A ⊕ DA)`, which are finite in number by claim 8.  ∎

This answers Pavon's question (TeX lines 1087--1090 there) for
finite-dimensional algebras over fields and removes his hereditary hypothesis
in Proposition `hereditary-partition-finite`.

## 5. The poset `Sol(M)` (refuted lattice property; computed)

`Sol(M)` is a finite poset with least element `0` and greatest element `M`.
It is in general none of the following.

- **Not a lattice.**  `A` linearly oriented `A_3`, `M = (1/2) ⊕ (2/3)`.  Let
  `x` span the socle of `1/2` and `z` the socle of `2/3`.  Then `S_2 = ⟨x⟩`
  is a torsion part (`Hom(S_2, S_1 ⊕ 2/3) = 0`, since the socle of `2/3` is
  `S_3`), `S_3 = ⟨z⟩` is a torsion part, and both `(1/2) ⊕ S_3` and
  `S_2 ⊕ (2/3)` are minimal torsion parts containing `⟨x, z⟩`, while
  `⟨x, z⟩ = S_2 ⊕ S_3` itself is not one (`Hom(S_2, S_1 ⊕ S_2) ≠ 0`).  So
  `S_2` and `S_3` have no join.  `|Sol(M)| = 7`.
- **Not closed under sums.**  `A_2`, `M = S_1 ⊕ P_1`: `S_1` and `soc P_1` are
  torsion parts, their sum is not.
- **Not closed under intersections.**  `A = k(1 ⇄ 2)/(ab)`,
  `M = P_1 ⊕ S_1` with `P_1 = 1/2/1`: `rad P_1` and `soc P_1 ⊕ S_1` are
  torsion parts, their intersection `soc P_1` is not.
- **Not semidistributive when it is a lattice.**  Outward `D_4`, dimension
  vector `(2,1,0,1)` over `GF(2)` and `GF(3)`: lattice, `SD_∨` fails
  (census below).
- **Inclusion is not the quotient order.**  `A = k(1 ⇄ 2)/(ab)`,
  `M = P_1 = 1/2/1`, `U = soc M ⊂ V = rad M` are torsion parts with
  `Hom(U, M/V) = Hom(S_1, S_1) ≠ 0`, so no torsion classes `T ⊆ T'` have
  `t_T(M) = U` and `t_{T'}(M) = V`.  Likewise the fiber partition is not a
  lattice congruence: for `A_3` and `M = P_1`, `T = Filt S_3 ⊆ T' = Filt(S_2,
  S_3)` but the minimal fiber representatives `T(S_3) ⊄ T(2/3)`.

Census (experiments/paper-conjecture-resolutions/torsion-part-census, engine
`qpa` Python binding, QPA_rust_python commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`, left modules, prime fields):
all modules of length at most 5 over `GF(2)` for linear `A_3` (88 modules),
linear `A_4` (199), outward `D_4` (251), Kronecker (92), `k(1⇄2)/(ab)` (50),
cyclic Nakayama `(4,4,4)` (168), and `A_3` with radical square zero (76); and
all modules of length at most 4 over `GF(3)` for Kronecker (55),
`k(1⇄2)/(ab)` (27), and outward `D_4` (95).  In this scope:

- `Sol(M)` fails to be a lattice for 3, 10, 0, 0, 1, 12, 3 modules
  respectively over `GF(2)`, and for 1 module of `k(1⇄2)/(ab)` over `GF(3)`;
- no module violates any of: maximal chains of `Sol(M)` at most `length!`;
  `|Sol_d(M)| ≤ C(length, d)` for every `d`; `|Sol(M)| ≤ 2^{length}`; the
  foundation weight inequality (W) of the 2026-08-13 note.

These four inequalities are conjectures at this scope.  The first two
levels of the levelwise bound are proved: `|Sol_1(M)|` is at most the number
of isomorphism classes of simple submodules, and `|Sol_{m-1}(M)|` at most the
number of simple quotients, because two distinct torsion parts with
isomorphic quotients `S` would give `Hom(U, S) ≠ 0` via `U/(U ∩ U') ≅ S`.

## 6. Multiplicity-free modules satisfy Ringel's factorial bound (proved/agent)

**Theorem G.**  Let `A` be an artin algebra and `M` a module of length `m`
whose composition factors are pairwise non-isomorphic.  Then `M` has at most
`m!` brick chain filtrations.

Two facts about such `M`: a submodule is determined by the set `F(U)` of
isomorphism classes of its composition factors, and `F(U) ⊆ F(V)` implies
`U ⊆ V` (since `F(U + V) = F(U) ∪ F(V)` forces `length(U + V) = length(V)`).
Every homogeneous subquotient is a brick.

*Step 1 (first term).*  If `(M_i)` is a BCF of type `(B_1, …, B_r)`, then
`M_1 = t_{T(B_1)}(M)` (2026-08-13 note: `Hom(B_1, B_j) = 0` for `j > 1`
gives `Hom(T(B_1), M/M_1) = 0`), the truncation is a BCF of `M/M_1`, and
`M_1 ≅ B_1`.  So the foundations of `M` are exactly the brick submodules `B`
with `Hom(B, M/B) = 0`, and a BCF is determined by its foundation together
with a BCF of `M/B`.

*Step 2 (code).*  Fix a total order on the simple modules.  For a submodule
`X`, let `τ_X` be the word listing the factors of `X/rad X`, then of
`rad X/rad^2 X`, and so on, each layer in the fixed order.  It has length
`length(X)` and letters `F(X)`, pairwise distinct.  Claim: if `B ≠ B'` are
foundations then `τ_B` is not a prefix of `τ_{B'}`.  Suppose it is.  Then
`F(B) ⊆ F(B')`, so `B ⊊ B'`.  Either the prefix contains the whole top layer
of `B'`, so `F(B'/rad B') ⊆ F(B)`; since `F(B ∩ rad B') ⊆ F(rad B')` is
disjoint from `F(B'/rad B')`, the image of `B` in `B'/rad B'` has all its
factors, so `B + rad B' = B'` and `B = B'` by Nakayama.  Or the prefix lies
inside the top layer, so `F(B) ⊆ F(B'/rad B')`; then `B ∩ rad B' = 0`, `B` is
semisimple, hence simple, and a simple submodule not inside the radical is a
direct summand, so `B' = B` by indecomposability.  Both contradict `B ⊊ B'`.

*Step 3 (injection).*  Define `Φ(M_•) = τ_{M_1} · Φ(M_•/M_1)` recursively; it
is a permutation of the `m` factors of `M`.  If `Φ(M_•) = Φ(N_•)` then
`τ_{M_1}` and `τ_{N_1}` are prefixes of one word, so one is a prefix of the
other, so `M_1 = N_1` by Step 2, and induction on length gives `M_• = N_•`.
Hence the number of BCFs is at most `m!`.  ∎

Equality holds for semisimple multiplicity-free `M`.  Ringel's two papers do
not treat this case.  For general `M` the same recursion needs a prefix-free
assignment of injective words of length `length(X)` to the foundations `X`
(Kraft's inequality shows this is equivalent to (W)); the obstruction is
that with repeated factors, words over isomorphism classes do not separate
torsion parts (`R_λ`, `R_μ` over the Kronecker algebra), and positions in a
composition series depend on the series.  Nested foundations of distinct
types are never in prefix relation for any composition series, because
`X ⊊ X'` with `τ_X` a prefix of `τ_{X'}` forces `X' = X ⊕ Y`, and a nonzero
summand of a homogeneous module of type `B'` lies in `E(B')`, giving
`B = B'` and then `X' ⊆ X`.

## 7. Remaining questions

- Prove or refute the four census inequalities of item 5; the maximal-chain
  bound would not by itself give Ringel's bound, since maximal chains of
  `Sol(M)` need not have homogeneous factors (`1/2/1` over `k(1⇄2)/(ab)`).
- Extend Theorem G beyond multiplicity-free modules, e.g. to modules whose
  torsion parts are determined by dimension vectors.
- Non-field artin base for claim 8 (Greenberg functor).

## Canonical implications

- New claim: uniform bound on torsion parts and brick chain filtrations by
  `dim_k M` (Theorem B).
- New claim: the factorial bound for multiplicity-free modules over artin
  algebras (Theorem G).
- Theorems A and C are recorded here as consequences of claim 8.
- The lattice question for `Sol(M)` is refuted.
