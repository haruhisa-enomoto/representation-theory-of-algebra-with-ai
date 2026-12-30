# Directions from the torsion-part reformulation of claim 8

Date: 2026-09-03T08:34:02+09:00
Agent: Claude (Fable 5.1)

Status of everything below: proposed directions with small hand-checked
examples.  Nothing here is a claim-catalog entry.  Items marked
`proved/agent (short)` have complete short arguments in this note; items
marked `unverified` depend on a source not yet checked.

## 1. Torsion-part reformulation (proved/agent, short)

For a submodule `U` of `M`, the following are equivalent: `Hom(U, M/U) = 0`;
`U = t_T(M)` for some torsion class `T`.  (If `Hom(U, M/U) = 0`, take
`T = Filt(Gen U)`; then `Hom(T, M/U) = 0`, so `U = t_T(M)`.)  The fiber of
`T -> t_T(M)` over `U` is the interval `[Filt(Gen U), ^perp(M/U)]` of
`tors A`.  Hence claim 8's Proposition 2.2 says: for every finite-dimensional
`M`, the map `tors A -> Sub(M)`, `T -> t_T(M)`, has finite image and its
fibers partition `tors A` into finitely many intervals.  Pavon
(arXiv:2509.12983v2) already defines this partition and asks whether the
image is finite; see the literature note of the same date.

Illustration for the paper: Kronecker `P_1` (dimension vector (1,2)) has
infinitely many pairwise nonisomorphic brick quotients `P_1/L = R_mu`, but
only three torsion parts `0`, `S_2^2`, `P_1`.

## 2. Uniform bound (unverified: depends on Heintz's Bezout inequality)

On the affine chart of `Gr(d,n)` where `U` is the graph of
`X: k^d -> k^{n-d}`, invariance under `a` reads
`a_21 + a_22 X = X(a_11 + a_12 X)`, a system of quadrics in `A^{d(n-d)}`.
Heintz (Theoret. Comput. Sci. 24 (1983), Theorem 1, as recalled from
memory, not yet checked against the source) bounds the sum of degrees of
the components of a variety cut out by degree-at-most-2 equations in
`A^N` by `2^N`, independently of the number of equations.  Isolated points
have degree 1.  This would give

    #(torsion parts of M) <= sum_d C(n,d) 2^{d(n-d)},   n = dim_k M,

and hence a bound on the number of brick chain filtrations depending only
on `dim_k M`.  For basic algebras over an algebraically closed field,
`dim_k M` equals the length.  This would be the first uniform bound
toward Ringel's `m!` question, though far weaker than `m!`.

## 3. The finite poset of torsion parts (open; hand-checked examples)

Write `Sol(M)` for the set of torsion parts ordered by inclusion.

- Semisimple multiplicity-free of length `m`: Boolean lattice `2^m`,
  `m!` maximal chains (Ringel's extremal case).
- `A_2`, `M = S_1 + P_1`: `Sol(M) = {0, S_1, S_2, M}`; `S_1 + S_2` is
  not a torsion part, so `Sol(M)` is not a sublattice of `Sub(M)`.
- Kronecker `M = R_a + R_b + R_c` (distinct parameters): `Sol(M)` is the
  Boolean lattice on the three summands plus `S_2^3` adjoined between
  `0` and `M`.  It contains a pentagon `N_5`, so `Sol(M)` is neither
  modular nor distributive; it is semidistributive.

Questions: is `Sol(M)` always a lattice; always semidistributive; are
covers labelled by bricks; is the number of maximal chains at most
`length(M)!` (which would prove Ringel's bound); is `|Sol(M)| <= 2^{length}`.
Brick chain filtrations are exactly the chains in `Sol(M)` with homogeneous
factors, since `M_i = t_{T(B_1..B_i)}(M)` (note of 2026-08-13).  The
finite-field QPA probe from the factorial note already enumerates
submodules and tests `Hom(U, M/U) = 0`, so exact censuses are cheap.

## 4. Comparison with stability (proved/agent, short)

Stability torsion parts `t_theta(M)` are torsion parts, so Fei's
Newton-polytope vertices lie in `Sol(M)`.  The converse fails: for
Kronecker `R_a + R_b`, the torsion part `R_a` is not `t_theta(M)` for any
`theta`, because `R_a` and `R_b` have equal dimension vectors.  So
`Sol(M)` strictly refines the Asai--Iyama `M`-TF fan.

## 5. Cheap generalizations (proved/agent, short)

Finite-dimensional modules over any `k`-algebra reduce to `Lambda/Ann(M)`.
Finite-length objects of any Hom-finite `k`-linear abelian category reduce
by Takeuchi to comodules over a finite-dimensional coefficient coalgebra,
whose dual is a finite-dimensional algebra; subobjects and Hom spaces are
computed there.  The non-field Artin base is still open (possible route:
Greenberg functor).

## 6. Degeneration (open; one checked example)

The number of brick chain filtrations is not monotone under degeneration:
the `D_4` module with dimension vector (2,1,1,1) has 31, its
semisimplification has `4! = 24`.  Whether `|Sol(M)|` is monotone is open.
Torsion parts do not specialize to torsion parts (Kronecker
`R_a + R_b -> R_a + S_1 + S_2` sends `R_a` to a non-torsion-part), so any
proof would not be by specialization.

## Canonical implications

None yet.  A paper rewrite around item 1 with items 2 and 5 needs owner
authorization; item 3 is a candidate bounded computation.
