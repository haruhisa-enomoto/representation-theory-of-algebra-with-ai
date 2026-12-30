# The sincere syzygy and Auslander--Reiten orbit in rank one

Date: 2026-08-02T10:01:32+09:00
Agent: codex

## Scope and status

This note records module-theoretic constraints on every syzygy of the
singleton image in the symmetric local rank-one problem. It also explains
why the no-node minimal-exact-sequence theorem does not by itself recover the
number of projective types. The results are necessary conditions, not a proof
of rank preservation.

Let `k` be algebraically closed. Let `A` be a basic nonsemisimple local
symmetric finite-dimensional `k`-algebra, let `B` be a basic selfinjective
finite-dimensional `k`-algebra without semisimple direct summands, and let

`F: stmod A -> stmod B`

be a triangle equivalence. Let `S` be the unique simple `A`-module and choose
an indecomposable nonprojective representative `T` of `F(S)`. Put

`T_r=Omega_B^r(T)` for every integer `r`.

Write `L_1,...,L_n` for the simple `B`-modules, `C=C_B`, and `u_r` for the
composition vector of `T_r`.

## Proposition

For every integer `r`:

1. `{T_r}` is a Nakayama-stable singleton simple-minded system and
   `End_st(T_r)=k`.
2. Every `L_i` occurs in both `top(T_r)` and `soc(T_r)`. If `n>1`, every
   entry of `u_r` is at least two.
3. If `a_r` and `b_r` are respectively the top- and socle-multiplicity
   vectors of `T_r`, then all their entries are positive and

   `u_(r+1)=C a_r-u_r`,

   `u_(r-1)=C b_r-u_r`.                                      `(1)`

4. `Hom_st(T_r,T_(r+1))` is one-dimensional. Its nonzero morphisms are
   the almost-vanishing morphisms associated with the Auslander--Reiten
   triangle ending at `T_r`.
5. The middle term of every Auslander--Reiten sequence ending at a `T_r`
   has sincere top and sincere socle.

Consequently, if any syzygy `T_r` has nonsincere top or socle, is cyclic or
cocyclic, or has an Auslander--Reiten middle term with nonsincere top or
socle, then `n=1`.

## Proof

The syzygy functor is a triangle autoequivalence of `stmod B`. It therefore
takes the singleton simple-minded system `{T}` to the singleton
simple-minded system `{T_r}` and preserves its stable endomorphism ring.
Triangle autoequivalences commute with the Nakayama functor through the
Serre functor, so every `{T_r}` is Nakayama-stable. This proves assertion 1.

As in Claim 3, a `w=1` simple-minded system is both a left and a right
Riedtmann configuration. Hence, for every nonzero simple `L_i`,

`Hom_st(T_r,L_i) != 0 != Hom_st(L_i,T_r)`.

A nonzero ordinary map to a simple is surjective and a nonzero map from a
simple is injective. Thus every `L_i` occurs in both the top and the socle of
`T_r`. If `n>1`, no `T_r` can itself be simple: otherwise the singleton
simple-minded system `{T_r}` would be contained in the canonical
simple-minded system `{L_1,...,L_n}`, contradicting the no-proper-containment
property of simple-minded systems. The top and socle occurrences are then
distinct composition factors, so every entry of `u_r` is at least two. This
proves assertion 2.

Because the symmetric source has Nakayama functor isomorphic to the identity,
the equivalence identifies the target Nakayama functor with the identity on
`stmod B`. In particular, the Nakayama permutation of `B` is trivial; `B` is
weakly symmetric and its Cartan matrix is symmetric.

The minimal projective cover of `T_r` is

`direct-sum_i P_i^(a_(r,i))`.

Its kernel is `T_(r+1)`, giving the first identity in `(1)`. Since `B` is
weakly symmetric, the injective envelope of `L_i` is the projective `P_i`.
The injective envelope of `T_r` is therefore

`direct-sum_i P_i^(b_(r,i))`,

and its cokernel is `T_(r-1)`, giving the second identity. Assertion 2 says
that all entries of `a_r,b_r` are positive. This proves assertion 3.

The stable category of a selfinjective algebra has Serre functor
`Omega nu`. Here `nu` is isomorphic to the identity on the stable category,
so Serre duality gives

`D End_st(T_r) ~= Hom_st(T_r,Omega T_r)`.

The left side is one-dimensional. Under the Auslander--Reiten--Serre
duality, the functional dual to the identity corresponds to the connecting
morphism of the Auslander--Reiten triangle; it is almost vanishing. Since the
whole Hom-space is one-dimensional, every nonzero element has this property.
This proves assertion 4.

Let

`0 -> tau(T_r) -> E_r -> T_r -> 0`

be the Auslander--Reiten sequence ending at `T_r`. For each `i`, a nonzero
map `L_i -> T_r` is not a retraction when `n>1`, so it factors through the
right almost split map `E_r -> T_r`. The resulting nonzero map
`L_i -> E_r` shows that every `L_i` occurs in `soc(E_r)`.

The source of this sequence is
`tau(T_r) ~= Omega^2 nu(T_r) ~= T_(r+2)`. A nonzero map
`T_(r+2) -> L_i` is not a section, so it factors through the left almost
split map `T_(r+2) -> E_r`. Thus there is a nonzero map `E_r -> L_i`, and
every `L_i` occurs in `top(E_r)`. This proves assertion 5. The final
consequences are immediate.

## What the no-node theorem preserves, and what it loses

For selfinjective algebras without nodes, the Martinez--Villa theorem quoted
at
`references/items/arxiv/2207.10848v4/source/arxiv-source.tex:365-372`
takes minimal exact sequences to minimal exact sequences and gives
`Omega_B F(X) ~= F Omega_A(X)`. Applied to a projective-cover sequence of a
source syzygy, it produces the projective-cover sequence of the corresponding
`T_r`.

This does not compare projective *types*. The source cover is a sum of copies
of the unique indecomposable projective `A`, while the target cover contains
every indecomposable projective `P_i` because `a_r` is sincere. The projective
middle term becomes zero in the stable triangle, and the theorem supplies no
bijection between its indecomposable summands in the selfinjective case.
This is the exact location at which the desired rank is still lost.

## Canonical implications

- Any multi-simple rank-one counterexample has an entire two-sided syzygy
  orbit of sincere stable bricks, not merely one exceptional sincere module.
- Its Auslander--Reiten orbit is equally restrictive: consecutive syzygies
  are joined by a unique almost-vanishing map and every relevant AR middle
  term is sincere at both ends.
- Minimal-exact-sequence compatibility does not repair the missing projective
  rank, because projective decomposition is erased by passage to the stable
  category.
