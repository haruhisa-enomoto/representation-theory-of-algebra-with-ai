# Terminal translation chains compress to a boundary Green matrix

Date: 2026-08-18T19:50:05+09:00

Agent: codex; endpoint theorem and selfinjective dual factor supplied by
internal agent `terminal_chain_theorem`, independently audited by codex and
internal agent `pure_chain_toeplitz`; pure-chain splitting supplied by
`pure_chain_toeplitz` and independently audited by codex and
`terminal_chain_theorem`

## Status

The endpoint theorem, selfinjective dual factor, and pure-chain determinant
splitting below are proved/agent. The finite coefficient boxes are
verified-computationally only in their displayed scope. No universal
terminal-chain sign theorem is claimed.

## 1. Partial mesh and normalization

Retain the residue-normalized partial-Auslander factorization

```text
R_0 D_0=I+F_0,
D_0>=0,  (D_0)_ii>0,  F_0>=0 nilpotent.               (1)
```

Write `R_0=I+P-Q`, where `P e_j=e_(tau j)` when the restricted
translate remains among the omitted objects, and put

```text
E=P^T P.
```

If `W` is the diagonal matrix of residue-division-algebra dimensions, the
valued mesh identity is

```text
P^T W R_0=E R_0^T W.                                  (2)
```

Residue weights are constant along every restricted translation component.
Thus `S=W^(1/2)` commutes with `P` and `E`. After conjugating all matrices in
(1) by `S`, and writing the conjugates as `R,D,F`, equations (1)--(2) become

```text
R D=I+F,                 P^T R=E R^T.                 (3)
```

This positive diagonal conjugation preserves determinants, signs, diagonal
entries, nilpotence, and support acyclicity. The endpoint argument below is
made in this symmetrized normalization. Its boundary matrix need not have
integral entries when different terminal chains have different residue
weights.

## 2. Exact endpoint compression

Assume that the restricted translation graph has `c` terminal chains, in
addition to any closed components. Let `U` and `V` be the coordinate
embeddings whose columns are respectively the initial and terminal vertices
of those chains, aligned chain by chain. Complete the partial translation to
a permutation by

```text
Pbar=P+U V^T.                                          (4)
```

Let `A=R^(-1)` and define

```text
L=R^T A,                 H=V^T L U.                    (5)
```

Then

```text
L U=V H,
A U=A^T V H,
det H=det Pbar in {+1,-1}.                             (6)
```

Thus every inverse column at an initial chain endpoint is an `H`-linear
combination of the transposed inverse rows at terminal endpoints. All mesh
freedom relevant to these endpoint Green vectors is concentrated in the
`c x c` matrix `H`, whose determinant is fixed up to the parity of the
completed translation permutation.

To prove (6), right-multiply the second equation of (3) by `A`:

```text
P^T=E R^T A=E L.                                       (7)
```

Every nonterminal row `j` of `L` is therefore exactly
`e_(tau j)^T`; only terminal rows are free. Since no restricted translate
maps into an initial vertex, `P^T U=0`. Equation (7) gives `LU=VH`.
Moreover `A^T L=A`, which gives the second identity in (6). Expanding
`det L` along the forced nonterminal rows leaves precisely the minor `H` and
the sign of `Pbar`:

```text
det L=det(Pbar) det H.
```

But `det L=det(R^T)det(R^(-1))=1`, proving the determinant assertion.

The conclusion is `det H=+-1`; the word *unimodular* is justified only in
the unvalued case, or when integrality of `H` is established separately.

### Even one-chain obstruction

If the whole restricted graph is one terminal chain of length `ell`, then
`H=(-1)^(ell-1)`. If `s,t` are its initial and terminal vertices,

```text
A e_s=(-1)^(ell-1) A^T e_t.                           (8)
```

Suppose `ell` is even and `F e_s=0`. The first column equation in (3) gives

```text
A e_s=D e_s>=0.
```

Equation (8) makes the terminal row of `A` entrywise nonpositive. Since
`D=A(I+F)` and `I+F>=0`, the terminal row of `D` is then entrywise
nonpositive, contradicting `D_tt>0`. Hence the initial vertex of one even
terminal chain cannot be a topological source of a terminating transition.

For an odd chain the sign in (8) is positive. With several chains, `H` can
mix terminal rows, so neither case is finished by (6) alone.

## 3. The opposite factor for selfinjective hosts

Suppose now that the representation-finite host algebra is selfinjective,
`N=A direct_sum T`, and `B=End_A(N)^op` has finite global dimension. The
vector-space dual `D_kN` is a generator over `A^op`: a finite-dimensional
selfinjective algebra is quasi-Frobenius, so `D_kA` is a projective generator
over `A^op`. Applying the partial-Auslander factorization to `D_kN` gives,
in the original integral normalization,

```text
R_op=W^(-1) R_0^T W,
D_op=W^(-1) D_0^T W,
R_op D_op=I+F_op,
```

where `F_op>=0` is nilpotent. Transposing yields

```text
D_0 R_0=I+G_0,
G_0=(W F_op W^(-1))^T>=0 nilpotent.                   (9)
```

Conjugating (9) by `S` gives the same statement for the matrices in (3):

```text
D R=I+G,                    D F=G D.                  (10)
```

The second equality follows from associativity, not from commuting `R` and
`D`.

For a nonnegative nilpotent matrix `K`, let `h_K(j)` be one plus the maximum
length of a directed path starting at `j` in its column-oriented support.
From `D F^m=G^mD`,

```text
D_ij>0  implies  h_G(i)<=h_F(j),                      (11)
```

with a dual incoming-height inequality after transposition. In particular,
a zero column `j` of `F` is also a zero column of `G`, because `D_jj>0`.
The Green column `D e_j=A e_j` is supported only on zero columns of `G`.
Dually, a zero row `i` of `G` makes row `i` of `D` and of `A` nonnegative.

These are genuine two-sided restrictions, but they do not force an identity
Green column. The unresolved datum is still the interaction between the two
acyclic filtrations on the boundary matrix `H`.

## 4. Pure chains split into adjacent integral forms

For a pure chain `L_n`, the symmetrized relation block is already integral
and Toeplitz. With nonnegative integers `a_1,...,a_(n-1)`, write

```text
(R_n)_ij=r_(j-i),
r_0=r_1=1,
r_(-k)=r_(k+1)=-a_k.                                  (12)
```

Let `J_n` be reversal and `H_n=J_nR_n`. Then `H_n` is a symmetric Hankel
matrix. Identify `x=(x_0,...,x_(n-1))` with
`p_x(t)=sum x_i t^i`. The Hankel form is

```text
x^T H_n y=L_n(p_xp_y),
L_n(t^s)=r_(s-(n-1)).                                 (13)
```

There is a universal unimodular integral basis obtained from reciprocal and
shifted antireciprocal polynomials. For odd `n=2m+1`, use

```text
e_0+e_(2m), ..., e_(m-1)+e_(m+1), e_m;
e_1-e_(2m), ..., e_m-e_(m+1).                         (14)
```

For even `n=2m`, use

```text
e_0-e_(2m-1), ..., e_(m-1)-e_m;
e_1+e_(2m-1), ..., e_(m-1)+e_(m+1), e_m.              (15)
```

Endpoint recursion shows that these are integer bases. Products from the
two different summands are antireciprocal of formal degree `2n-1`; pairing
their coefficients and using `r_d=r_(1-d)` makes the summands orthogonal.
The second restriction is the first restriction for rank `n-1`. Therefore

```text
B_n^T H_n B_n=K_n direct_sum K_(n-1),
det R_n=(-1)^(n(n-1)/2) det(K_n)det(K_(n-1)).          (16)
```

Both restricted forms are integral. Consequently `det R_n=-1` forces both
adjacent determinants to be units `+-1`. This is an all-rank divisor
reduction, not yet a Green-column sign theorem.

The mesh displacement identity also gives

```text
R_n E=R_n^T P,
R_n^(-T)R_n=[c,e_0,...,e_(n-2)],
c_(n-1)=(-1)^(n-1).                                   (17)
```

When `det R_n=+-1`, this is an integral companion matrix. Its characteristic
polynomial is reciprocal in even rank and antireciprocal in odd rank.

## 5. Exact computational boundary

An exact integer stream found no column satisfying

```text
R_n^(-1)e_j>=0,       (R_n^(-1))_jj>=1
```

among determinant-`-1` pure chains in the following complete boxes:

| rank | coefficient cap | assignments | determinant `-1` | eligible columns |
|---:|---:|---:|---:|---:|
| 5 | 6 | 2,401 | 10 | 0 |
| 6 | 6 | 16,807 | 13 | 0 |
| 7 | 4 | 15,625 | 51 | 0 |
| 8 | 3 | 16,384 | 43 | 0 |
| 9 | 2 | 6,561 | 84 | 0 |
| 10 | 2 | 19,683 | 112 | 0 |

These boxes are evidence only within their displayed bounds. The structural
part of the verifier is likewise a finite regression probe; the written
reciprocal/antireciprocal argument, not that probe, proves (16) for arbitrary
rank.

## 6. Exact remaining theorem

The terminal-chain route has reduced to two related sign questions.

1. For a pure chain with the unit orientation in (16), prove that no standard
   Green column is nonnegative with diagonal at least one. Determinant sign
   and inertia alone do not suffice: negative determinants of magnitude
   greater than one admit such columns.
2. For several chains, combine `AS=A^TTH`, the two terminating factors, and
   their primal/dual acyclic filtrations to force a sign-compatible pivot in
   `H`. Such a pivot should either delete categorically to a smaller block or
   force a directed transition cycle.

This is a small boundary-lattice problem. It replaces the previous
arbitrary-rank classification of full mesh blocks, but it remains open.

## Verification

The exact pure-chain verifier is

```text
experiments/cartan-determinant-counterexample/
  verify-pure-terminal-chain-toeplitz.py
```

It checks the displayed bases and block splitting through rank twelve, the
cosquare identities, and the six complete boxes above. Its structural checks
are regression evidence rather than a symbolic proof of the arbitrary-rank
statement.

## Canonical implications

- Every terminal-chain attack may be organized around the endpoint matrix
  `H`; closed components are already positive by Claim 106.
- In selfinjective hosts, use both terminating factors and `DF=GD`; a
  one-sided first-column cone discards genuine categorical information.
- Pure-chain determinant enumeration should stop. The open step is an
  integer-lattice sign lemma, not a larger coefficient box.
