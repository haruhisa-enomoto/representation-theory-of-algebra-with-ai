# Radical-square-zero Nakayama tensor tails have positive CM-Auslander orientation

Date: 2026-08-10T13:01:53+09:00

Agent: codex

## Status

The classification of the exact strings and the determinant recurrence are
proved/agent.  The identification of the Gorenstein-projective modules with
monic representations is proved/literature.  Finite global dimension of the
CM-Auslander algebra is the literature input already audited in Claim 75.
This closes a higher-Gorenstein family of arbitrary rank and arbitrary
Gorenstein dimension, but it does not produce a Cartan counterexample.

## 1. The higher-Gorenstein family

Fix a field `k`.  For `t>=1`, let `A_t` be the split selfinjective
radical-square-zero Nakayama algebra on an oriented `t`-cycle.  Thus `A_1` is
the dual-number algebra `k[x]/(x^2)`.  For `L>=1`, let `B_L` be the
radical-square-zero algebra of the line

```text
L-1 -> L-2 -> ... -> 1 -> 0.
```

Put

```text
R_(t,L)=A_t tensor_k B_L.
```

The algebra `B_L` has global dimension `L-1`.  Since `A_t` is
selfinjective, `R_(t,L)` is Iwanaga--Gorenstein of dimension `L-1`.
In particular `L>=4` gives exactly the dimension-at-least-three tails which
survive Claim 75's low-Gorenstein-dimension obstruction.

Luo--Zhang prove that, for a selfinjective algebra `A` and an acyclic monomial
bound quiver `(Q,I)`, the Gorenstein-projective modules over
`A tensor kQ/I` are precisely the monic representations of `(Q,I)` over
`A`.  Their monic condition says in the present line case that an object is a
complex

```text
0 -> X_(L-1) -> X_(L-2) -> ... -> X_1 -> X_0
```

which is exact at `X_i` for every `i>=1`; there is no exactness condition at
the sink `X_0`.

Literature locator: Luo--Zhang, *Monic monomial representations I:
Gorenstein-projective modules*, arXiv:1510.05124v3, Definition 2.1 and its
exact-sequence interpretation at source lines 284--314, the main theorem at
lines 1056--1066, and the selfinjective specialization at lines 1128--1155.

## 2. All indecomposable exact strings

Write `S_j` for the simple `A_t`-module at `j in Z/tZ` and `P_j` for its
projective cover.  The radical-square-zero structure gives

```text
0 -> S_(j+1) -> P_j -> S_j -> 0.
```

Every indecomposable exact string is one of the following.  Zero branches
outside the displayed support are suppressed.

1. For every `j` and every position `p`, the projective shapes are the stalk
   `P_j` at the sink and the adjacent identity strings
   `P_j --1--> P_j` in positions `p,p-1`.
2. The analogous stalk and adjacent identity strings on `S_j`.
3. For `p>=1`, the tail from position `p` to the sink:

   ```text
   S_j -> P_(j-1) -> P_(j-2) -> ... -> P_(j-p).
   ```

4. For `0<=q<=p-2`, the arch supported in positions `p,...,q`:

   ```text
   S_j -> P_(j-1) -> ... -> P_(j-p+q+1) -> S_(j-p+q+1).
   ```

The first and last maps in a nonsplit string are respectively the socle
inclusion and projective-cover quotient; the intervening maps send the top
of one projective onto the socle of the next.

For completeness, split off every isomorphism component of a differential.
This produces the adjacent identity strings.  In the remaining minimal
complex, an injective top map from a simple must enter either an isomorphic
simple or the socle of the unique adjacent projective.  Exactness then
forces, successively, the radical maps between the displayed projectives and
either the terminal quotient or the terminal sink branch.  Row and column
reduction over the simple endomorphism division rings separates multiple
copies.  Induction down the line therefore gives exactly the list above.

There are `tL` projective objects and

```text
t * (L + (L-1) + binomial(L-1,2))
  = tL(L+1)/2
```

nonprojective objects.  Hence `R_(t,L)` is CM-finite, with

```text
rank Gproj(R_(t,L)) = tL(L+3)/2.
```

Let `G_(t,L)` be the direct sum of these indecomposables and put

```text
Gamma_(t,L)=End_(R_(t,L))(G_(t,L))^op.
```

By the CM-Auslander finite-global-dimension theorem used in Claim 75,
`Gamma_(t,L)` has finite global dimension.

## 3. The determinant recurrence

Let `H_(t,L)` be the Hom-dimension matrix of the above ordered generator.
It is a Cartan matrix of `Gamma_(t,L)`, up to transpose.  Order first all
strings whose top branch `X_(L-1)` is zero.  They are exactly the objects for
`L-1` layers, so the upper-left principal block is `H_(t,L-1)`.

For each label `j`, there are `L+1` new strings reaching the top layer:
the projective identity shape, the simple identity shape, the full tail,
and the `L-2` arches.  Order these in that sequence and group them by `j`.
A direct calculation with maps between the exact strings gives the Schur
complement

```text
S_(t,L)=I_t tensor A_(L+1) + P_t tensor E_(L+1),                 (1)
```

where `P_t` is the cyclic permutation matrix on the simple labels.  With
indices starting at zero, the `m by m` matrices in (1) are

```text
(A_m)_(0,c)=1                                      for every c,
(A_m)_(1,c)=1                                      for c>=1,
(A_m)_(r,c)=1                                      for r>=2 and 2<=c<=r,
all other entries of A_m are zero,

E_m = (all-ones column) * e_0^T.
```

These formulas merely record whether a chain map is determined at the
projective top, the simple top, or the terminal interval.  They are valid in
every characteristic.

The matrix `A_m` is unimodular.  Moreover

```text
e_0^T A_m^(-1) (all-ones column)=0.
```

Indeed `A_m^(-1)` sends the all-ones column to `e_2` for `m>=3` and
to `e_1` for `m=2`.  Therefore, with `X=A_m^(-1)E_m`, one has

```text
X^2=0.
```

Factoring `I_t tensor A_m` from (1) now gives

```text
det S_(t,L)
 = det(A_m)^t det(I + P_t tensor X)
 = 1,                                                       (2)
```

because `P_t tensor X` is nilpotent.  The Schur determinant formula and
(2) imply

```text
det H_(t,L)=det H_(t,L-1).
```

At `L=1`, `Gamma_(t,1)` is the classical Auslander algebra of the
representation-finite algebra `A_t`, so its Cartan determinant is one.
Induction proves the uniform identity

```text
det C(Gamma_(t,L))=1                  for every t,L>=1.       (3)
```

As exact sanity checks, the explicit QPA Hom matrices over `GF(3)` gave (3)
for `t=1`, `1<=L<=8`, and for `1<=t<=6`, `L=4`.  The `t=1,L=6` matrix was
also checked over `GF(2)` and `GF(5)`.  These checks are discovery evidence;
the characteristic-free proof above is the claimed evidence.

## 4. Strategic consequence

The Cartan matrix of the host is a Kronecker product.  In particular

```text
det C(R_(t,L)) = det(C(A_t))^L,
det C(A_t)=1-(-1)^t.
```

Thus the even-cycle hosts can have singular projective Cartan boundary, and
the odd-cycle hosts have boundary determinant `2^L`; neither phenomenon
changes the CM-Auslander orientation in (3).  Arbitrarily long Gorenstein
tails and arbitrarily many simples therefore do not suffice.

The common reason is that the stable category of `A_t` is additively
semisimple: its nonprojective indecomposables are the simples, with no
off-diagonal stable morphisms.  The exact-string category only adds type-A
interval combinatorics, and the nilpotent rank-one correction in (1) cannot
reverse orientation.  A viable higher-Gorenstein successor must begin with a
non-semisimple stable core, not merely a longer replicated or tensor tail.

## Canonical implications

- The CM-Auslander compiler gives determinant one on every
  `A_t tensor B_L`, including all cases of Gorenstein dimension at least
  three.
- This closes the radical-square-zero selfinjective Nakayama source at all
  ranks and tail lengths, rather than only the four-layer dual-number probe.
- The foreground higher-Gorenstein route must now use a CM-finite host whose
  stable category has nontrivial morphisms between distinct nonprojective
  indecomposables and whose projective boundary can change their mesh
  orientation.
