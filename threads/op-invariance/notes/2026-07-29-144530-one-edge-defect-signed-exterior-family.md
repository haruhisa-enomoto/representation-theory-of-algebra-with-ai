# Signed exterior reversal for every one-edge defect

Date: 2026-07-29T14:45:30+09:00
Agent: Codex
Type: proof and exact computation
Strand: cyclic covering and signed 0-Hecke transfer
Campaign: universal OP resolution

## Theorem

Let `n>=4`, and let `G_n=K_n-e`, where the missing edge is `{0,1}`.
On the canonical reduced-word automaton of `G_n`, for every word `w` and
every positive exterior degree `k`,

```text
tr B_w^(k) = tr B_(w^rev)^(k),
where B_s^(k) = Lambda^k E_s + q Lambda^k U_s.          (1)
```

Consequently the signed virtual character of claim 19 is
inversion-invariant on every word for `G_n`.  In the covering scope of
claims 15 and 17--19, cyclic OP follows whenever the full-orbit Coxeter
graph is a complete graph with one edge removed.

Ranks `n=4,5` were already proved by the exact finite certificates in
`2026-07-29-093853-signed-exterior-block-duality-four-graphs.md` and
`2026-07-29-131121-one-edge-defect-signed-exterior-checkpoint.md`.  The
uniform argument below treats `n>=6`.  Put `r=n-2`, so `r>=4`.

## 1. The 19-state-family automaton

Write

```text
v_i    = alpha_i,
e_ij   = alpha_i + alpha_j,
t_c    = alpha_0 + alpha_1 + alpha_c.
```

The small positive roots are exactly

```text
v_i,
e_ij  ({i,j}!={0,1}),
t_c   (c>=2).                                           (2)
```

Indeed the small-root recursion adds one adjacent simple root to a simple
root; the only second addition that remains small crosses the commuting
pair `0,1` and gives `t_c`.  A direct reflection then leaves the list (2).

Apart from the empty state, the `n` simple states, and `{v_0,v_1}`, every
reachable state belongs to one recurrent component.  With `p in {0,1}` and
ordinary labels `a,b,c>=2`, its 19 uniform families are

```text
F0_c       {v0,v1,e0c,e1c,tc}
F1_c       {v0,v1,vc,e0c,e1c,tc}
F2_c       {vc,e0c,e1c,tc}
F3_c       {vc,e0c,e1c}
F4_ab;c    {vc,eac,ebc}                    (a<b; a,b!=c)
F5_ab      {va,vb,eab}                     (a<b)
F6_ab      {v0,v1,ta,tb}                   (a<b)
F7_c       {v0,v1,tc}
F8_p;ab    {vp,epa,epb}                    (a<b)
F9_a;c     {vc,e0c,e1c,eac}                (a!=c)
F10_p;c    {vp,vc,e0c,e1c,tc}
F11_p;c    {vp,epc,tc}
F12_p;c    {v0,v1,epc,tc}
F13_p;c    {vp,vc,epc,tc}
F14_p;c    {vp,epc}
F15_p;c    {vp,vc,epc}
F16_p;c    {vc,epc}
F17_a;c    {vc,eac}                        (a!=c)
F18_p,a;c  {vc,eac,epc}                    (a!=c).       (3)
```

Counting (3) gives

```text
a_r = r(r^2+9r+28)/2.                                  (4)
```

The reflection formula checks all transitions in 70
`S_r x S_2`-orbits.  It also proves that (3) is closed and strongly
connected.  This finite table is reconstructed independently by
`op_one_edge_automaton.py` and checked against the canonical root
automaton by `test_op_one_edge_automaton.py`.

## 2. Complete classification of recurrent exterior subsets

### 2.1 Pair projection

If a finite subset `S` of automaton states is recurrent, some word acts
collision-freely as a permutation of `S`.  The same word permutes the
two-subsets of `S`.  Therefore

```text
every pair in a recurrent exterior subset is recurrent. (5)
```

Thus every recurrent subset is a clique in the graph whose vertices are
the states (3) and whose edges are the recurrent pairs.

### 2.2 The recurrent-pair list

The recurrent pairs split into:

1. one bulk block `C_r`, with the 22 uniform pair families `X1,...,X22`
   defined in `cyclic_one_edge_defect_c_module.py`;
2. two `D_r` blocks, consisting of opposite edges in the four-point fibers
   displayed in Section 5;
3. three-state blocks of two kinds:

   ```text
   2r(r-1) endpoint/ordered-pair blocks,
   2 C(r,3) ordinary oriented-triple blocks.
   ```

Put

```text
d_r = r(r+3),
c_r = 2r(r-1) + 2 C(r,3)
    = r(r-1)(r+4)/3.
```

The resulting pair count is

```text
dim C_r + 2d_r + 3c_r,
dim C_r = r(r^2+8r+17).                                (6)
```

Here completeness is a finite symbolic calculation, not a rank
extrapolation.  Each pair of states in (3) contains at most six ordinary
labels.  Its transition type depends only on the equality pattern of those
labels and on whether the generator is one of them or fresh.  With seven
ordinary labels, every pair orbit and every fresh-letter transition is
present.  The rank-nine power automaton has exactly

```text
119,805 pair states,
1,456 recurrent pairs,
157 cyclic SCCs,
```

and its recurrent set is exactly the list above.  Repetition of an orbit
cycle lifts to a labelled cycle because the labelled graph is finite.
Hence this proves the list for every `r>=7`.  The same exact calculation at
`n=4,5,6,7,8` checks `2<=r<=6`.

### 2.3 Cliques and the exterior-degree bound

A set of five states uses at most fifteen ordinary labels.  Hence rank
seventeen realizes every orbit of cliques of size at most five in the
explicit pair graph.  Exact clique classification gives:

- no five-clique;
- the four-cliques are the `d_r` fibers in Section 5 and the sets

  ```text
  E_(a,b) =
  {F17_(a;b), F5_ab, F18_(0,a;b), F18_(1,a;b)}
  (a!=b);
  ```

- every triangle is a listed recurrent triple except

  ```text
  T_(a,b) =
  {F5_ab, F18_(0,a;b), F18_(1,a;b)}.                   (7)
  ```

The exceptional sets are not recurrent.  The only injective advances from
`T_(a,b)` or `E_(a,b)` use an endpoint `p`; their images contain

```text
{F8_(p;ab), F11_(p;b)},
```

which is not on the complete recurrent-pair list.  The letters `a,b` are
unreadable, and every fresh ordinary letter causes a collision.  Thus (5)
rules out a return.

All remaining triangles and four-cliques are visibly in the blocks below,
and their uniform transition tables are strongly connected.  Therefore the
complete nontrivial recurrent-SCC decomposition is

```text
degree 1:  A_r,

degree 2:  c_r three-blocks, two D_r blocks, one C_r block,

degree 3:  c_r three-blocks, two D_r blocks,
           one block of dimension 2d_r,

degree 4:  one D_r block,

degree >4: no nontrivial recurrent SCC.                (8)
```

This proves, rather than assumes, the stable pattern observed in the earlier
rank-four through rank-seven semigroup census.

## 3. The self-duality criterion

For a diagonal SCC block `V`, a Laurent form `J` satisfying

```text
J B_s = B_s^T J                                        (9)
```

gives reversal invariance when it is nondegenerate.  More generally,
`ker J` is invariant.  If the quotient has a nondegenerate form and the
radical character is reversal-invariant, additivity of trace in

```text
0 -> ker J -> V -> V/ker J -> 0
```

gives reversal invariance for `V`.  Every radical below is a direct sum of
one-dimensional 0-Hecke characters, hence is self-dual.

The transport equations (9) are the signed Laurent two-cell equations of
claim 21.  On `A_r` and `C_r` they have one canonical good component; its
symmetrization is the form used below.

## 4. The degree-one block `A_r`

The basis is the full list (3).  The radical is explicit.

For weights `z_ab=z_ba` on ordinary unordered pairs with total sum zero, put
`w_a=sum_b z_ab` and

```text
V(z) =
  sum_(a<b) z_ab F6_ab - sum_a w_a F7_a,

W_p(z) =
  q V(z) + sum_(a<b) z_ab F8_(p;ab)
         - sum_a w_a F14_(p;a).                        (10)
```

The spaces of `V(z)`, `W_0(z)`, and `W_1(z)` are respectively sums of the
characters vanishing on `{0,1}`, `{0}`, and `{1}`.  Each has dimension

```text
C(r,2)-1 = (r-2)(r+1)/2.                               (11)
```

For each ordinary `c`, use the vectors

```text
u_(p,a;c) =
  F16_(p;c) - F3_c - F18_(p,a;c) + F9_(a;c),

v_(a,b;c) =
  F17_(a;c) - F3_c - F4_(a,b;c) + F9_(b;c),            (12)
```

where `a,b!=c` and `a!=b`.  Their span has dimension

```text
(r^2+3r-6)/2
```

and is a sum of copies of the character vanishing only at `c`; the only
relations among the `v`-vectors are the antisymmetric divergence-free
flows.  Direct substitution in the 70 transition orbits proves the
character assertions.  Substitution in the transport form shows that all
vectors (10)--(12) lie in its radical.  Their leading supports prove
independence, so the displayed space `K_A` has

```text
dim K_A = (r^3+6r^2-9r-6)/2.                           (13)
```

The quotient has dimension `(3r^2+37r+6)/2`.  Under `S_r x S_2`, its
isotypic multiplicity blocks have sizes

```text
even trivial       17,
even standard      16,
odd trivial         8,
odd standard        7,
S^(r-2,2)            2,
S^(r-2,1,1)          1.                                (14)
```

Every entry of these Gram blocks is a polynomial in `r` of degree at most
four: each orbit test vector is parametrized by at most two ordinary labels,
so a pair of test vectors has at most four free labels.  Exact evaluation at
`r=4,5,6,7,8` therefore determines every entry.  After clearing the common
Laurent monomial, the lowest nonzero `q`-coefficients of the six determinants
in the order (14) are

```text
2^20 (r-1)^6 r^19,
2^39 r(r-2)^2,
2^14 (r-1)^2 r^9,
2^21,
-2^7,
-12.                                                   (15)
```

They are nonzero for every `r>=4`.  Hence the quotient is nondegenerate,
the radical is exactly (13), and `A_r` has reversal-invariant character.

The five-rank interpolation is load-bearing.  A previous four-rank fit
produced a spurious quartic factor; adding the fifth value recovers (15).

## 5. The `D`-shaped blocks

For every ordinary `c`, define four-point fibers

```text
A_c = (F7_c,       F12_(0;c),       F12_(1;c),       F0_c),
B_c = (F2_c,       F10_(0;c),       F10_(1;c),       F1_c),
C_pc= (F14_(p;c),  F15_(p;c),       F11_(p;c),       F13_(p;c)),
D_ac= (F17_(a;c),  F18_(0,a;c),     F18_(1,a;c),     F9_(a;c)).
                                                               (16)
```

There are `d_r=r(r+3)` such fibers.  The two degree-two `D` blocks use
positions `12` and `03`; the two `D` blocks in degree three use positions
`012` and `123`; the doubled degree-three block uses both `013` and `023`;
the degree-four block uses `0123`.

The position-`12`, position-`012`, and position-`123` actions are literally
the degree-four `D` action.  In every copy the radical is

```text
K_c = {
  sum_(a!=c) z_a D_ac : sum_a z_a=0
},                                                     (17)
```

with the evident copy index in the doubled block.  Thus each copy contributes
`r-2` copies of the character vanishing only at `c`.

For the degree-four form, in quotient coordinates
`(A,B,C_0,C_1,D)` for one `c`, the local matrix is

```text
[ q^-2   -q^-3   -q^-1  -q^-1   1    ]
[ -q^-3   q^-4    q^-2   q^-2  -q^-1 ]
[ -q^-1   q^-2    0      1      0    ]
[ -q^-1   q^-2    1      0      0    ]
[ 1      -q^-1    0      0      0    ],               (18)
```

and the only cross-`c` entry is `<B_c,B_d>=-1`.  For the position-`03`
degree-two block, the local matrix is

```text
[ 1      -q^-1   -q     -q      q^2 ]
[ -q^-1   q^-2    1      1     -q   ]
[ -q       1      0      q^2    0   ]
[ -q       1      q^2    0      0   ]
[ q^2     -q      0      0      0   ],                (19)
```

and the only cross entry is `<B_c,B_d>=q^2`.

For the doubled block, put

```text
S = [2 4; 4 2],    T = [4 2; 2 4].
```

Its local matrix, again ordered `(A,B,C_0,C_1,D)`, is the symmetric
`5 x 5` matrix of `2 x 2` blocks whose upper triangle is

```text
S,  -q^-1 S,  -q T,  -q S,   q^2 T
     q^-2 S,    T,      S,   -q T
                 0,    q^2 T, 0
                         0,    0
                                0,                    (20)
```

and its only cross-`c` block is `BB=q^2 T`.

Substitution in the uniform action table proves (9) for (18)--(20) and
shows that (17) is precisely their radical.  Splitting the remaining
permutation module into its trivial and standard parts gives the determinants

```text
                         standard          trivial
D:                       1                 -(r-1)
position-03 D:          -q^10              (r-1)q^10
doubled D:               2^10 3^5 q^20     2^10 3^5 q^20 (r-1)^2.   (21)
```

All are nonzero for `r>=4`.  Hence every `D`-shaped block has
reversal-invariant character.

## 6. The degree-two bulk block `C_r`

The 22 pair families `X1,...,X22` form a basis of dimension

```text
dim C_r = r(r^2+8r+17).                                (22)
```

The special-character radicals are as follows.  For fixed `a` and
zero-sum weights `z_c` on `c!=a`,

```text
sum_c z_c X17_(a,c),

sum_c z_c [X17_(a,c) + q^-1 X19_(p,c,a)]               (23)
```

give respectively the characters vanishing on `{0,1}` and on `{p}`.
Each of the three special characters therefore has multiplicity `r(r-2)`.

For an ordinary `c`, take the zero-sum subspaces on each of the following
groups:

```text
{X16_(b,c), X18_(0,b,c), X18_(1,b,c)}
  union {X22_(a,b,c): a!=b,c}                   (b!=c),

{X3_(p,c)} union {X21_(p,a,c): a!=c}            (p=0,1),

{X20_(p,a,c): a!=c}                             (p=0,1).     (24)
```

Their total dimension for fixed `c` is

```text
r(r-1) + 2(r-1) + 2(r-2) = r^2+3r-6.
```

Direct substitution proves that (23)--(24) are character subspaces and
annihilate the canonical form.  Their supports are independent.  Thus

```text
dim K_C = r(r^2+6r-12),
dim C_r/K_C = r(2r+29).                                (25)
```

The quotient multiplicity blocks have sizes

```text
even trivial       19,
even standard      21,
odd trivial        14,
odd standard       14,
S^(r-2,2)            2,
S^(r-2,1,1)          2.                                (26)
```

The same degree-at-most-four interpolation argument as in Section 4 gives
the exact determinants

```text
2^33 q^14 (q+1)^5 (r-1)^5 r^19,
2^56 q^16 (q+1)^5 (r-1)(r-2)^2 r^2,
-2^28 q^9 (q+1)^5 (r-1)^2 r^14,
-2^42 q^9 (q+1)^5,
-2^8 q^2,
2^4 3^2 q^2.                                          (27)
```

They are nonzero for `r>=4`; hence (25) is the full radical and `C_r`
has reversal-invariant character.

## 7. The three-state blocks

The endpoint/ordered-pair blocks number `2r(r-1)` in each of degrees two
and three.  The ordinary oriented-triple blocks number `2 C(r,3)` in each
degree.  In both degrees and both families, opposite orientations are paired
by

```text
P(q) =
[ q    1   q^2 ]
[ q^2  q    1  ]
[ 1   q^2  q   ].                                     (28)
```

The four uniform transition tables give

```text
P(q) B_s = (B_s^op)^T P(q),

det P(q) = (q-1)^2(q^2+q+1)^2 != 0.                   (29)
```

Thus every three-state block is reverse-dual to its opposite orientation.

## 8. Conclusion

Sections 4--7 close every nontrivial diagonal block in (8).  Every remaining
SCC is a singleton: its diagonal generator actions are the scalar
readability values `0` or `1`, while all advance terms go strictly off the
diagonal.  It therefore contributes a one-dimensional self-dual character.
Thus each positive exterior degree satisfies (1), proving the theorem.

The exact implementation, interpolation scope, determinant data, and
reproduction commands are in
`../../../results/op-invariance/cyclic_one_edge_defect_uniform_certificate.md`
and
`../../../data/op-invariance/cyclic_one_edge_defect_uniform_certificate.json`.

This theorem settles a genuinely infinite noncomplete family, but not
universal OP.  Its structural output is a promising missing-edge step: the
new edge defect contributes only three character-radical bulk modules and
two local triangle families.

## Canonical implications

- Claim 20 is strengthened from the isolated graphs `K_5-e,K_6-e` to
  `K_n-e` for every `n>=4`.
- The one-edge-defect item is removed from opportunity O2; the next cyclic
  target is to determine whether the pair-graph/character-radical mechanism
  persists under a second missing edge and supports induction on the
  complement graph.
- The earlier rank-seven finite-field bottleneck is superseded by exact
  `S_r x S_2` quotient determinants.
