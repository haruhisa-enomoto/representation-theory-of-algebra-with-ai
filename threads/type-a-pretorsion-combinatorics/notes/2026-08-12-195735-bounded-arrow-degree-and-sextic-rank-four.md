# Bounded arrow degree and the first sextic rank-four interaction

Date: 2026-08-12T19:57:35+09:00
Agent: codex
Type: theorem and exact computation
Strand: BIP-I

## Summary

Let `Q` be an orientation of `A_n`, write its arrow signs as
`x_1,...,x_(n-1) in {+1,-1}`, and put

```text
F_r(Q)=binom(n(n+1)/2,r)-[q^r]R_I(Q;q).
```

Thus `F_r(Q)` is the number of `r`-element sets of interval modules which
are not image-closed.  This note proves the exact finite structural bound

```text
F_r(x_1,...,x_(n-1)) is an even multilinear polynomial
of Fourier degree at most 2r.                         (1)
```

More precisely, for a fixed `r`-set
`C={[a_i,b_i]:1<=i<=r}`, whether `C` is image-closed depends on the
orientation only through the boundary-arrow set

```text
B(C)={a_i-1:a_i>1} union {b_i:b_i<n}.               (2)
```

This has size at most `2r`.  Global arrow reversal is exact duality and
forces all odd Fourier terms to vanish.

The bound explains the quadratic and quartic energies in Claims 58--59, but
the quartic mechanism does not persist at rank four.  An exact census of all
orientations of `A_4,...,A_7` gives, for `A_7`,

```text
[x_1x_2x_3x_4x_5x_6]F_4=3/32.                      (3)
```

Equivalently, the integral Walsh numerator is `6`.  Hence the rank-four
defect has a genuine sextic arrow interaction and cannot be represented by
any quartic polynomial on the Boolean arrow cube.  This is a rigorous route
discriminator: a proof of degree-four bipartite extremality must organize
higher circuit-overlap interactions rather than merely repeat Claim 59's
quartic local energy.

The theorem is `proved/agent` and field-independent.  Equation (3) and the
complete orientation extrema through `A_7` are `verified-computationally` by
the exact source/sink-cover certificate cited below.

## 1. Root endpoints come from circuit premises

Fix a rooted image circuit `(S,J)`, where `J=[a,b]` and `S` is its premise
set.  By Claim 60, `S` is the disjoint union of a nonempty q-stem and a
nonempty s-stem at `J`.

At the left boundary, the first q-premise may extend its image strictly to
the left of `a` only when `w_(a-1)=L`.  The first s-premise may do so only
when `w_(a-1)=R`.  These permissions are opposite, so at least one of the
two actual premise intervals has left endpoint exactly `a`.  If `a=1`,
neither extension exists and the same conclusion is automatic.  Dually,
the right q-extension is permitted only by `w_b=R`, while the right
s-extension is permitted only by `w_b=L`.  Thus at least one premise has
right endpoint exactly `b`.

Consequently

```text
a and b are endpoints of intervals belonging to S.  (4)
```

This endpoint fact is stronger than the mere numerical factorization of
Claim 60 and is what localizes the arrow dependence.

## 2. Localization to `B(C)`

Claim 60 describes a q-stem by an irredundant connected submodule cover

```text
[a,j_1], [i_1+1,j_2], ..., [i_(k-1)+1,b],
```

whose orientation tests are

```text
w_(i_t)=R,   w_(j_t)=L.
```

Except for the first image interval, each left image endpoint `i_t+1` is
strictly larger than `a`; it is therefore the actual left endpoint of its
premise.  Hence `i_t` has the form `a_i-1`.  Except for the last image
interval, each right image endpoint `j_t` is strictly smaller than `b` and
is the actual right endpoint `b_i` of its premise.  The q-boundary lift tests
use `w_(a-1)` and `w_b`; by (4), these also have the forms `w_(a_i-1)` and
`w_(b_i)` for premises in `S`.  The dual s-stem has the same localization.

It follows that, once the interval endpoints and their ordinary order and
adjacency relations are fixed, the predicate

```text
"S is a rooted circuit at J"
```

inspects only arrows in `B(S)`.  If a fixed set `C` is nonclosed, it contains
the premise set of some rooted circuit.  Conversely, the presence of such a
circuit makes it nonclosed.  Taking the finite disjunction over all
`S subseteq C` and all candidate roots, whose endpoints lie among premise
endpoints by (4), shows that the nonclosure indicator of `C` depends only on
`B(C)`.  This proves (2).

Every Boolean function depending on at most `2r` variables has multilinear
Fourier degree at most `2r`.  Summing these indicators over all `r`-sets `C`
proves the degree bound in (1).

## 3. Evenness under global arrow reversal

Reversing every arrow replaces `Q` by `Q^op`.  Vector-space duality is an
exact contravariant equivalence

```text
D: mod kQ -> mod kQ^op
```

and satisfies `D(im f) isomorphic to im D(f)`.  It therefore bijects
image-closed subcategories, preserving their number of indecomposable
objects.  Thus

```text
F_r(-x_1,...,-x_(n-1))=F_r(x_1,...,x_(n-1)).      (5)
```

In the unique multilinear Fourier expansion, (5) kills every odd-degree
character and completes the proof of (1).

## 4. Exact rank-four census and the sextic witness

For every orientation of `A_n`, `4<=n<=7`, the certificate enumerates all
four-element interval sets and applies Claim 49's source/sink-cover test
directly.  It then takes the exact rational Walsh transform with sign
convention `x_i=+1` for `L`, `x_i=-1` for `R`.  The nonzero degree profiles
are

```text
n=4: degree 0:1, 2:3;
n=5: degree 0:1, 2:6, 4:1;
n=6: degree 0:1, 2:10, 4:5;
n=7: degree 0:1, 2:15, 4:15, 6:1.                (6)
```

For `A_7`, the unique sextic support is the full arrow set and its coefficient
is `3/32`, proving (3).  The complete finite census also finds the two
alternating orientations to be the unique defect minimizers and the two
linear orientations to be the defect maximizers throughout this scope.  The
respective defect ranges are

```text
A_4: 21 ... 78,
A_5: 248 ... 648,
A_6: 1488 ... 3255,
A_7: 6120 ... 12145.                              (7)
```

These finite extrema support `BIP-I` but do not prove its rank-four case in
arbitrary `n`.

## 5. Consequence for the next proof

The rank-three defect could be reorganized into a polynomial of arrow degree
four and minimized by a local balanced-subword inequality.  Equation (3)
rules out a literal extension of that mechanism.  The natural exact finite
replacement is to group the inclusion--exclusion terms for binary, ternary,
and quaternary rooted circuits into packets whose total Fourier support may
have degree six or eight but whose gap from the alternating word is
nonnegative.  The bounded-degree theorem ensures that, at rank four, no
interaction beyond eight boundary arrows can occur.

## Computational evidence

- Script:
  [`experiments/type-a-pretorsion-combinatorics/rank_four_orientation_fourier.py`](../../../experiments/type-a-pretorsion-combinatorics/rank_four_orientation_fourier.py)
- Machine-readable data:
  `data/type-a-pretorsion-combinatorics/rank_four_orientation_fourier_v1.json`
- Human-readable summary:
  [`results/type-a-pretorsion-combinatorics/rank_four_orientation_fourier_v1.md`](../../../results/type-a-pretorsion-combinatorics/rank_four_orientation_fourier_v1.md)
- Exact command:

  ```text
  bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/rank_four_orientation_fourier.py
  ```

## Canonical implications

- Add the even Fourier-degree bound `deg F_r<=2r` as Claim 62.
- Record the exact sextic coefficient `3/32` at rank four as the first
  obstruction to continuing Claim 59's quartic-energy proof verbatim.
- Replace the degree-four opportunity's proposed quartic local-energy search
  by bounded-degree circuit-overlap packets, allowing degrees six and eight.
