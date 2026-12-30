# Signed exterior reversal for every complete Coxeter graph

Date: 2026-07-29T12:13:26+09:00
Agent: codex
Type: proof
Strand: cyclic covering and signed 0-Hecke transfer
Campaign: universal OP resolution

## Theorem

Let `n>=3` and let `K_n` be the simply-laced complete Coxeter graph.  On its
canonical reduced-word automaton, for every word `w` and every `k>=1`,

```text
tr B_w^(k) = tr B_(w^rev)^(k),
where B_s^(k) = Lambda^k E_s + q Lambda^k U_s.
```

Thus the signed virtual character of claim 19 is inversion-invariant on
every word for every complete graph.  In the covering scope of claims 15 and
17--19, cyclic OP follows whenever the full-orbit Coxeter graph is complete.

The case `n=3` is affine `A2` and was proved in
`2026-07-29-093853-signed-exterior-block-duality-four-graphs.md`.  The proof
below is uniform for `n>=4`.

## 1. The recurrent automaton

For `K_n`, the only small positive roots are

```text
alpha_a,  alpha_a+alpha_b  (a!=b).
```

Indeed, if a positive root has coordinate sum `T`, its pairing with
`alpha_a` is `3x_a-T`.  Starting from a simple root, the `-1` recursion adds
one different simple root and then stops.

Apart from the empty state and the `n` one-letter states, every reachable
state has one of the following forms:

```text
X_ab       = {alpha_b, alpha_a+alpha_b}                 (a!=b),
Y_ab       = {alpha_a, alpha_b, alpha_a+alpha_b}        ({a,b}),
Z_ab;c     = {alpha_c, alpha_a+alpha_c, alpha_b+alpha_c}
                                                        ({a,b}, c outside).
```

They have reduced representatives `ab`, `aba`, and `abac`.  The transition
table is

```text
X_ab --a--> Y_ab,             X_ab --s--> X_bs,
Y_ab --s--> Z_ab;s,
Z_ab;c --a/b--> Y_ac/Y_bc,    Z_ab;c --s--> X_cs,
```

where the omitted transitions are forbidden and every displayed `s` is
outside the indices already shown.  These states form the recurrent
component, of size

```text
n(n-1) + C(n,2) + C(n,2)(n-2)
  = n(n-1)(n+1)/2.                                      (1)
```

### Recurrent-subset lemma

Applying the table simultaneously to a subset and requiring every return
step to be readable and collision-free gives:

- no recurrent subset has size above three;
- in degree two, there is one large SCC with basis

  ```text
  P_ab    = X_ab wedge Y_ab,
  Q_abc   = X_ac wedge Z_ab;c                   (a,b,c distinct),
  ```

  and, for every unordered triple, two SCCs of size three;
- in degree three, every unordered triple gives two SCCs of size three.

The two 3-blocks are the two cyclic orientations of the triple.  To see
completeness directly, start with a member containing `Y_ab`.  The next
collision-free advance either forces the matching `X_ab` (the `P/Q` SCC) or
one `Z` on a three-element support.  The transition table then forces the
other two members of that oriented triangle.  Starting with only `X/Z`
states, one advance reaches the preceding alternatives.  A fourth member
duplicates one of the forced `X`, `Y`, or `Z` images at that advance, so it
cannot return.  This also proves that the listed sets are closed SCCs.

Consequently the recurrent counts are

```text
degree 1:  n(n-1)(n+1)/2,
degree 2:  n(n-1)^2 + 6 C(n,3)
         = n(n-1)(2n-3),
degree 3:  6 C(n,3).                                    (2)
```

## 2. Degree one

For a recurrent state `x`, let `R(x)` be its displayed small-root set.  The
following symmetric Laurent form satisfies
`J B_s^(1)=(B_s^(1))^T J`:

```text
J(x,y)=(-q)^e,

e =  1,  if |R(x) cap R(y)|=0;
e =  0,  if |R(x) cap R(y)|=1;
e = -2,  if x,y are both of type Y and the intersection is larger;
e = -1,  if exactly one is of type Y and the intersection is larger;
e =  0,  otherwise.
```

Substitution in the transition table proves the intertwining equation.  For
example, when exactly one state advances, the root intersection changes by
one and supplies the required factor `-q`; when both advance, the two
changes cancel.  The `Y` rows are precisely the collision cases requiring
the two exceptional negative exponents.

Fix a vertex `c`.  Give the edges of the complete graph on
`[n]\{c}` weights `z_ab=z_ba` whose total sum is zero, and put

```text
v_c(z) =
  sum_(a<b; a,b!=c) z_ab (Z_ab;c - X_ac - X_bc).        (3)
```

The transition table gives

```text
B_c v_c(z)=0,
B_s v_c(z)=v_c(z)  for s!=c.                            (4)
```

Thus `K_c={v_c(z):sum z_ab=0}` is a direct sum of copies of the
one-dimensional 0-Hecke character that vanishes only at `c`, and

```text
dim K_c = C(n-1,2)-1 = n(n-3)/2.
```

For every basis state `t`, the quantity

```text
J(Z_ab;c,t)-J(X_ac,t)-J(X_bc,t)
```

is independent of the edge `{a,b}`.  The zero-total condition therefore
gives `J(K_c,V)=0`.  The `K_c` have disjoint leading `Z` supports, so

```text
K = direct_sum_c K_c,
dim K = n^2(n-3)/2.                                    (5)
```

It remains only to show that `J` has no larger radical.  Take all `X` and
`Y` basis states and one `Z_ab;c` for each `c`.  Replacing the latter by
`Z_ab;c-X_ac-X_bc` is a determinant-preserving row and column operation.
The resulting complement is the `S_n`-module

```text
(ordered pairs) + (unordered pairs) + (vertices).
```

Using its standard decomposition

```text
M_ord = 1 + 2 S^(n-1,1) + S^(n-2,2) + S^(n-2,1,1),
M_un  = 1 +   S^(n-1,1) + S^(n-2,2),
M_vert= 1 +   S^(n-1,1),
```

the Gram operator splits into multiplicity blocks of sizes `3,4,2,1`.
Substitution of the five possible intersection values gives the determinant

```text
q^(-n(n-1))
(q+1)^(r-1)
(q^2+q+1)^(C(n,2)-1)
[ C(n-1,2)q^3 - (n-2)(q^2+q) + 1 ],                   (6)

r=n(3n-1)/2.
```

This is nonzero in `Q(q)`.  Equations (1), (5), and (6) show
`ker J=K`.  The quotient has a nondegenerate symmetric form, while `K` is a
sum of self-dual one-dimensional characters.  The symmetric kernel-chain
argument proves degree-one reversal.

## 3. The large degree-two block

Orient the `P,Q` basis so that the symmetric Laurent form has exactly these
nonzero entries:

```text
<P_ab,P_ac>       = q^2                 (a,b,c distinct),
<P_ab,P_ba>       = 1,
<P_ab,Q_cab>      = -q                  (a,b,c distinct),
<Q_abc,P_bc>      = -q,
<Q_abc,Q_dcb>     = q^2                 (d,b,c distinct).       (7)
```

The transition table verifies the intertwining equations.

For fixed `c`, let

```text
K_c^(2) = {
  sum_(a,b outside c; a!=b) z_ab Q_abc :
  sum_(a outside {b,c}) z_ab = 0 for every b
}.
```

Then

```text
dim K_c^(2)=(n-1)(n-3),
B_c K_c^(2)=0,
B_s|K_c^(2)=1 for s!=c.                                (8)
```

The column-sum conditions make (7) annihilate these spaces.  Conversely,
write a radical vector with coefficients `p_ab` and `z_abc`, and put
`R_cb=sum_d z_dcb`.  The `Q`- and `P`-rows of (7) give

```text
-q p_bc + q^2 R_cb = 0,
p_ba + q^2 sum_(c outside {a,b}) p_ac - q R_ab = 0.
```

Eliminating `R` leaves

```text
sum_(c outside {a,b}) p_ac=0  for every a!=b.
```

Over `Q(q)` and `n>=4`, these equations force every `p_ab=0`; then every
`R_cb=0`.  Hence the radical is exactly
`direct_sum_c K_c^(2)`, of dimension

```text
n(n-1)(n-3).
```

The large block has size `n(n-1)^2`, so its quotient rank is
`2n(n-1)`.  By (8), its radical is again a direct sum of self-dual
one-dimensional characters.  This closes the large degree-two block.

## 4. The oriented triangle blocks

For each unordered triple, the two orientations in degree two are paired,
and the same holds in degree three.  In cyclically ordered bases the
intertwiner is

```text
C(q) =
[ 1      q^-1   q    ]
[ q      1      q^-1 ]
[ q^-1   q      1    ].
```

Its determinant is

```text
(q-1)^2 (q^2+q+1)^2 / q^3,
```

which is nonzero in `Q(q)`.  Thus all triangle blocks are reverse-dual.
Together with the recurrent-subset lemma and Sections 2--3, this proves the
theorem in every exterior degree.

## 5. Checks and observed scopes

The formula-level regression verifier checks:

- the recurrent transition table, degree-one intertwining equations, and
  both explicit radicals for `4<=n<=8`;
- the complementary determinant formula for `4<=n<=10`.

```text
uv run python experiments/op-invariance/complete_graph_signed_exterior_family_checks.py
```

Independent closed transition-semigroup enumerations gave:

| graph | automaton states | semigroup | recurrent degrees/counts |
|---|---:|---:|---|
| `K4` | 35 | 2,358 | `30,60,24` |
| `K5` | 66 | 10,387 | `60,140,60` |
| `K6` | 112 | 34,283 | `105,270,120` |
| `K7` | 176 | 93,039 | `168,462,210` |
| `K8` | 261 | 219,250 | `252,728,336` |

The proof does not depend on these bounded checks.

## Canonical implications

- Claim 20 is strengthened from seven isolated graphs to all complete
  Coxeter graphs, while retaining C4, paw, diamond, and bull.
- The complete-graph kernel chains are uniformly explained: their radicals
  are sums of the one-zero-generator characters.
- The general cyclic problem is now to find an analogue of the
  `X/Y/Z` recurrent filtration and its character radical on an arbitrary
  simply-laced graph.
