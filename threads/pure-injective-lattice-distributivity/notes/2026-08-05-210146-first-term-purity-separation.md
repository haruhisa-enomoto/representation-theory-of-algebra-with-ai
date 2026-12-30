# First-term purity does not detect Auslander regularity for posets

Date: 2026-08-05T21:01:46+09:00
Agent: Claude (Fable 5)

## Result

For finite lattices, purity of the term `I^1` of the minimal injective
coresolution of the incidence algebra characterizes Auslander regularity
(= distributivity): this is the lattice `I^1`-theorem
([purity filtration note](2026-08-05-202156-purity-filtration-of-lattices.md))
together with Iyama--Marczinzik. For general bounded posets only one
direction survives. Auslander regularity still forces `I^1` purity
(Theorem 5 of the
[machinery note](2026-08-05-202356-poset-purity-machinery.md)), but:

**Theorem.** Let `P` be the bounded complete bipartite poset `K(2,3)`:
elements `m < u_1, u_2 < w_1, w_2, w_3 < M` with every `u_i` below every
`w_j`. Then `A = KP` (any field) is not Auslander regular, yet both `I^0`
and `I^1` in the minimal injective coresolution of `A` are pure of grades
`0` and `1`. The same holds for the seven-element bounded poset
`m < u_1,u_2`; `u_1,u_2 < s, c_1`; `s < c_2`; `c_1,c_2 < M`.

Both algebras fail purity at `I^2`, so their purity depth is exactly `1`.

## Proof for `K(2,3)`

`I^0` is pure since `P` is bounded (machinery Theorem 2). Non-Auslander
regularity: the exact census record (GF(2)) shows a summand of `I^i` with
projective dimension exceeding `i`; alternatively `P` is a non-lattice
whose `I(w_j)` occur in `I^1` with `pd I(w_j) = 2` (the census's
summand data), violating the Auslander condition directly.

For `I^1` purity, first note the cosyzygies `U_b = P(m)/P(b)`:

```text
U_{u_1} = thin{m, u_2} = I(u_2),      U_{u_2} = I(u_1),
U_{w_j} = thin{m, u_1, u_2, w_{j'}, w_{j''}},   U_M = thin(P \ {M}),
```

and `I^1 = I(u_1) ⊕ I(u_2) ⊕ (I(w_1) ⊕ I(w_2) ⊕ I(w_3))^3` by the
`Max D_b` structure formula. Let `N` be a nonzero submodule of `I^1` with
`grade N >= 2`; by the cosyzygy-detection lemma (machinery Lemma 6) this
means exactly `Hom(N, U_b) = 0` for every `b`.

Step 1: `N` vanishes at `u_1` and `u_2`. Since `U_{u_1} = I(u_2)` is
injective, `Hom(N, U_{u_1}) = D(N e_{u_2})`, so `N e_{u_2} = 0`, and
symmetrically `N e_{u_1} = 0`.

Step 2: `N` vanishes at `m`. Take `n in N e_m` and write its components
in the indecomposable pieces of `I^1`. Acting by the arrow `m -> u_1`
lands in `N e_{u_1} = 0` and is the identity on the `m`-coordinate of
every piece whose support contains `u_1`, namely `I(u_1)` and all
`I(w_j)` copies; hence those components of `n` vanish. Acting by
`m -> u_2` kills the `I(u_2)` component likewise. So `n = 0`.

Step 3: contradiction. Now `N` is supported on `{w_1, w_2, w_3}`, where
all arrows out of the support leave it, so `N` is a semisimple module,
a direct sum of copies of the `S(w_j)`. If a copy of `S(w_j)` occurs,
pick `j' != j`; then `w_j` is a maximal element of the support of
`U_{w_{j'}}`, so `S(w_j)` embeds in `soc U_{w_{j'}}` and
`Hom(N, U_{w_{j'}}) != 0`, a contradiction. Hence `N = 0` and `I^1` is
pure of grade `1` (grade `0` submodules are excluded by Lemma 6). ∎

## Proof for the second poset

The same skeleton with one extra turn. `U_{u_i} = I(u_{i'})` kills the
`u`-supports, and the two arrows out of `m` kill `N e_m` (every piece of
`I^1` contains `u_1` or `u_2` in its support). Here two further
cosyzygies are injective: `U_s = thin{m,u_1,u_2,c_1} = I(c_1)` and
`U_{c_1} = thin{m,u_1,u_2,s,c_2} = I(c_2)`, forcing `N e_{c_1} = 0` and
`N e_{c_2} = 0`. What remains is supported on `{s}`, semisimple, and
`S(s)` embeds in `soc U_{c_2} = S(s) ⊕ S(c_1)`, so `Hom(N, U_{c_2}) != 0`
unless `N = 0`. ∎

## Verification

Independently of the proofs, an exhaustive QPA search over GF(2) of all
submodules of every direct sum of at most three indecomposable summand
copies of `I^1` (95,259 nonzero submodules across the two posets) found
no submodule of grade different from one, consistent with purity. The
overall impurity of both algebras (failure at `I^2`) is part of the exact
bounded-poset census.

## The infinite family `K(2,n)`

The proof for `K(2,3)` uses only that there are exactly two atoms and at
least three coatoms. For the bounded complete bipartite poset `K(2,n)`
with atoms `u_1, u_2` and coatoms `w_1, ..., w_n`, `n >= 3`: the
cosyzygies at the atoms are `I(u_2)` and `I(u_1)` (two atoms), Step 2 is
unchanged, and Step 3 needs some `j' != j` (`n >= 2`). Non-Auslander
regularity: `C(m, w_j)` is the set of the other `n-1 >= 2` coatoms, the
kernel of `⊕_{j' != j} P(w_{j'}) -> P(m)` is the zero-sum space at `M`,
which is `P(M)^{n-2}`, so `pd I(w_j) = 2` while `I(w_j)` is a summand of
`I^1`. Hence every bounded `K(2,n)` with `n >= 3` has `I^0, I^1` pure and
is not Auslander regular: the separation is witnessed by an infinite
family. (For `n = 2` the same computation gives `pd I(w_j) = 1`, and
bounded `K(2,2)` is in fact Auslander regular, consistently.)

## Remarks

- The proof technique is reusable: cosyzygies `P(m)/P(b)` that happen to
  be injective convert wrong-grade hypotheses into support vanishing via
  `Hom(N, I(y)) = D(N e_y)`; arrows out of `m` then clear the bottom; and
  socle simples of what survives embed into the socles of the remaining
  cosyzygies. A combinatorial characterization of `I^1`-purity for
  bounded posets looks within reach along these lines and is now a
  program target.
- `I^1`-purity is therefore a new homological poset invariant strictly
  between Auslander regularity and degree-`<=1` purity; the `K(2,3)`
  family separates it from Auslander regularity, while for lattices the
  two coincide (distributivity).

## Canonical implications

- The lattice equivalence `I^1 pure <=> Auslander regular` fails for
  bounded posets in general: new claim-level fact.
- The purity-depth trichotomy data for bounded posets through seven
  elements is now complete: every value is `0`, `1`, or `infinity`.
