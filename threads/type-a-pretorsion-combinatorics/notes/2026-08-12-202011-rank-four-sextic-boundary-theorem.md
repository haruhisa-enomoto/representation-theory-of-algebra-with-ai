# The rank-four sextic boundary theorem

Date: 2026-08-12T20:20:11+09:00
Agent: codex
Type: theorem with finite exact lemma
Strand: BIP-I

## Summary

For an orientation word with signs `x_1,...,x_(n-1)`, put

```text
F_4(x)=binom(n(n+1)/2,4)-[q^4]R_I(Q;q).
```

Claim 62 gives the generic bound `deg F_4<=8`.  This note proves the sharper
all-rank theorem

```text
deg F_4<=6.                                         (1)
```

It also determines the complete homogeneous sextic part.  If
`e_6(y_1,...,y_l)` is the sixth elementary symmetric polynomial, then

```text
F_4^[6](x)
 =3/32 sum_(1<=a<d<=n)e_6(x_a,...,x_(d-1)).        (2)
```

Equivalently, for every six-arrow support
`S={i_1<...<i_6}`,

```text
hat F_4(S)=3/32 i_1(n-i_6).                        (3)
```

Thus the sextic interaction first seen in `A_7` is not an isolated finite
artifact: it is a universal positive boundary-weighted term, independent of
the four internal gaps.  The rank-four problem now has the exact form

```text
F_4=constant + quadratic part + quartic part
    +3/32 sum_(a<d)e_6(x_a,...,x_(d-1)).           (4)
```

The remaining work for degree-four bipartite extremality is therefore to
determine and control the quadratic and quartic parts; no octic interaction
exists.

The reduction is a `proved/agent`, field-independent argument.  Its closed
finite boundary-type lemma is `verified-computationally`: all 1,695 types in
the only relevant strata, with every orientation of their boundary arrows,
are checked exactly by Claim 49 and integral Walsh transforms.

## 1. Boundary cuts and exact order compression

For an interval `I=[a,b]` in `A_n`, define its set of internal boundary cuts

```text
beta(I)=({a-1} if a>1) union ({b} if b<n).          (5)
```

For a four-set `C`, put `B(C)=union_(I in C)beta(I)`.  Claim 62 proves that
the nonclosure indicator `f_C` depends on the orientation only through the
arrows in `B(C)`.

There is a stronger exact compression.  Write

```text
B(C)={t_1<...<t_m}.
```

Replace every premise `I=[a,b]` by an interval `bar I` of `A_(m+1)` as
follows:

```text
bar a=1       if a=1,
bar a=p+1     if a-1=t_p;

bar b=m+1     if b=n,
bar b=q       if b=t_q.                            (6)
```

This sends `C` to a four-set `bar C` whose boundary-cut union is all of
`[m]`.  The assignment `w_(t_j) -> bar w_j` gives

```text
f_C((w_t)_(t in B(C)))=f_(bar C)(bar w_1,...,bar w_m).  (7)
```

To prove (7), use the specific circuit factorization in Claim 60.  At the
left boundary of a rooted circuit, q-extension and s-extension require
opposite arrow directions, so some premise has actual left endpoint equal
to the root's left endpoint.  Hence the root's left cut is a premise left
cut.  Dually, the root's right cut is a premise right cut.  Every internal
q- or s-stem test is likewise made at a premise left cut or right cut.
The stem conditions use only the order of these cuts and their `L/R` labels:
they are precisely the alternating-subsequence inequalities and boundary
lift tests of Claim 60.  Formula (6) preserves all of them.  It therefore
bijections the rooted circuits contained in `C` and `bar C`, proving (7).

This cut-coordinate lemma is why numerical gaps and endpoint adjacency do
not create additional boundary types.  Compressing ordinary module
endpoints without first passing to cuts would obscure this fact.

## 2. Why degree eight vanishes

The function `f_C` is invariant under simultaneous reversal of all arrows:
vector-space duality fixes the interval supports and preserves image closure.
Its Fourier expansion therefore has only even degrees.

If `|B(C)|<=7`, equation (7) immediately gives

```text
deg f_C<=6.                                         (8)
```

It remains only to consider `|B(C)|=8`.  After compression, the four
intervals use all eight cuts.  Each interval has at most two internal cuts,
so every interval has exactly two, all eight are distinct, and the four
intervals form a perfect matching of eight ordered cuts.  There are

```text
(8-1)!!=105                                         (9)
```

such types.

The exact finite lemma evaluates `f_C` for all `2^8` arrow assignments for
each of the 105 matchings and takes its integral Walsh transform.  The local
maximum-degree distribution is

```text
identically zero: 14 types,
degree 2:          34 types,
degree 4:          38 types,
degree 6:          19 types.                       (10)
```

In particular, every local octic coefficient is zero.  Together with (8),
this proves `deg f_C<=6` for every four-set.  Since `F_4=sum_C f_C`, equation
(1) follows.

## 3. Classification of the sextic residue

Fix `S={i_1<...<i_6}`.  A four-set can contribute to `hat F_4(S)` only if
`S subseteq B(C)`.  By Claim 62, `|B(C)|<=8`, so only the compressed strata
`m=6,7,8` occur.

The exact finite classification gives the following aggregate coefficients.
Here an extra position means a cut of `B(C)` not belonging to `S`.

| `m` | number of four-set types | nonzero placement of extras | aggregate coefficient |
|---:|---:|:---|:---|
| 6 | 1,065 | none | `3/32` |
| 7 | 525 | the extra is first or last | `3/32` in either case |
| 8 | 105 | one extra is first and one is last | `3/32` |

Every internal-extra placement has aggregate coefficient zero.  Each of the
four nonzero residues is the same signed collection of 19 local types:

```text
1(1/8)+2(1/16)-3(1/16)+7(1/32)-6(1/32)=3/32.      (11)
```

Return now to the uncompressed path.  There are

```text
A=i_1-1
```

possible extra cuts strictly to the left of `S`, and

```text
B=(n-1)-i_6
```

possible extra cuts strictly to the right.  The four nonzero cases are:
no extra, one left extra, one right extra, and one of each.  Therefore

```text
hat F_4(S)
 =3/32 {1+A+B+AB}
 =3/32 i_1(n-i_6),                                (12)
```

which proves (3).

Finally, `i_1(n-i_6)` is exactly the number of contiguous arrow subwords
`x_a,...,x_(d-1)` containing `S`.  Summing (12) over all six-subsets gives
(2).

## 4. Exact finite certificate

For each `m=6,7,8`, the verifier enumerates every four-set in `A_(m+1)` whose
boundary-cut union is `[m]`, evaluates its nonclosure truth table using Claim
49's source/sink-cover criterion, and takes the exact Walsh transform.  The
closed strata are:

```text
m=6: 1065 four-sets, each on 2^6 orientations;
m=7:  525 four-sets, each on 2^7 orientations;
m=8:  105 four-sets, each on 2^8 orientations.     (13)
```

The verifier asserts the complete maximum-degree histograms, the vanishing
of every unwanted sextic placement, and the identical 19-type residue (11).

- Script:
  [`experiments/type-a-pretorsion-combinatorics/rank_four_boundary_fourier_types.py`](../../../experiments/type-a-pretorsion-combinatorics/rank_four_boundary_fourier_types.py)
- Machine-readable data:
  `data/type-a-pretorsion-combinatorics/rank_four_boundary_fourier_types_v1.json`
- Human-readable summary:
  [`results/type-a-pretorsion-combinatorics/rank_four_boundary_fourier_types_v1.md`](../../../results/type-a-pretorsion-combinatorics/rank_four_boundary_fourier_types_v1.md)
- Exact command:

  ```text
  bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/rank_four_boundary_fourier_types.py
  ```

## Canonical implications

- Add the sharper all-rank bound `deg F_4<=6` and the exact sextic formula
  (2)--(3) as Claim 63.
- Replace Claim 62's provisional allowance for octic rank-four packets by the
  exact statement that only quadratic, quartic, and sextic interactions
  occur.
- Refocus `BIP-I` degree four on deriving the quadratic and quartic Fourier
  coefficients and combining them with the universal local `e_6` term.
