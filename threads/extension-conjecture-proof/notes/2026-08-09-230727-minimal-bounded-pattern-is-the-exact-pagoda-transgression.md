# The minimal bounded pattern is the exact Pagoda transgression

Date: 2026-08-09T23:07:27+09:00
Agent: codex
Type: proof and minimal-counterexample classification

## Statement

Let `A` be a finite-dimensional split basic algebra, let `p` be primitive,
put `f=1-p`, and let `S` be the simple at `p`. Assume that there is exactly
one loop at `p` and that

```text
dim_k Ext_A^i(S,S)=1        for 0<=i<=3,
Ext_A^i(S,S)=0              for i>3.                       (1)
```

Write

```text
B=A/AfA~=k[z]/(z^d),        d>=2,
R=B^e~=k[x,y]/(x^d,y^d),
delta=x-y,
N=sum_(i=0)^(d-1) x^(d-1-i)y^i.
```

Then the minimal `R`-free model of the derived intersection

```text
C=B tensor_A^L B
```

is, after changes of the three positive-degree bases, exactly

```text
0 -> R --delta--> R --N--> R --delta--> R -> 0           (2)
```

in homological degrees `3,2,1,0`. Consequently

```text
Tor_i^A(B,B) ~= B          for i=0,3,
Tor_i^A(B,B) = 0           otherwise.                     (3)
```

Moreover

```text
Tor_i^A(B,S) ~= S          for i=0,3,
Tor_i^A(B,S) = 0           otherwise.                     (4)
```

The Cartan--Eilenberg change-of-rings spectral sequence

```text
E_2^(p,q)=Ext_B^p(Tor_q^A(B,S),S) => Ext_A^(p+q)(S,S)
```

therefore has only the rows `q=0,3`. Its sole possible nonzero differential
is the transgression

```text
d_4:E_4^(p,3) -> E_4^(p+4,0),                             (5)
```

and (1) forces (5) to be an isomorphism for every `p>=0`.

Thus the smallest possible bounded one-loop pattern has no remaining
freedom in its underlying derived-intersection complex or its
change-of-rings cancellation: it is precisely the Pagoda four-term complex
and one all-degree periodic `d_4`. The unresolved finite-dimensional input
is the realization of that transgression by the complementary Morita
context, not another earlier differential.

## The first two bimodule maps

Claim 2 gives a minimal `R`-free model of `C` with one free module in each
degree `0,1,2,3` and no other terms. The degree-one generator is the unique
loop, so its bimodule differential is multiplication by

```text
delta=x-y
```

up to a unit and a sign. Normalize it to `delta`.

Let `c_2 in R` be the next differential. Since `delta c_2=0` and

```text
ann_R(delta)=(N),                                          (6)
```

we have `c_2=Nq` for some `q in R`.

The unique marked minimal relation has pure-loop projection generating the
ideal `(z^d)` in `k[z]`. Its lowest pure term is therefore
`lambda z^d`, with `lambda!=0`. After base change to `B` on both sides, all
excursion terms disappear and the bimodule relation differential is the
divided difference of the pure-loop polynomial. Its lowest radical-degree
part is

```text
lambda N.
```

Every term of `N m_R` has strictly larger radical degree. Hence the constant
term of `q` is `lambda`, so `q` is a unit. Rescaling the degree-two basis
makes

```text
c_2=N.                                                     (7)
```

The annihilator identity (6), together with

```text
ann_R(N)=(delta),                                         (8)
```

is the elementary calculation in claim 18.

## Balancing forces the last map

Let `c_3` be the last differential. Equations (7)--(8) and `Nc_3=0`
give

```text
c_3=delta q_3                                             (9)
```

for some `q_3 in R`.

The two actions of `z` on `B tensor_A^L B` agree by derived balancing.
Therefore multiplication by `delta` on the projective complex `C` is
chain-null-homotopic. Let `h_i:C_i->C_(i+1)` be such a homotopy. In top
degree the identity

```text
d h+h d=delta id_C
```

reduces to

```text
h_2 c_3=delta id_(C_3).                                   (10)
```

All modules have rank one, so write `h_2` as multiplication by `t in R`.
Substituting (9) into (10) gives

```text
delta(tq_3-1)=0,
tq_3-1 in (N).                                            (11)
```

Since `N` lies in the maximal ideal of the local ring `R`, equation (11)
shows that `tq_3` and hence `q_3` are units. Rescaling the degree-three
basis changes (9) to `c_3=delta`. This proves (2).

Claim 18's annihilator calculation now gives

```text
H_0(C)=B,       H_1(C)=H_2(C)=0,       H_3(C)=(N)~=B,
```

which is (3).

## The unique change-of-rings cancellation

Every term of (2) is right `B`-projective, so derived associativity computes
`B tensor_A^L S` by tensoring (2) on the right with `S`. The right variable
`y` then acts by zero. The resulting left `B`-complex is

```text
0 -> B --z--> B --z^(d-1)--> B --z--> B -> 0.            (12)
```

The annihilator identities

```text
ann_B(z)=(z^(d-1)),             ann_B(z^(d-1))=(z)
```

show directly that (12) has homology `S` in degrees zero and three and
zero homology in degrees one and two. This proves (4), including the left
`B`-module structures, without choosing a one-sided splitting of (2).

For the hypersurface `B=k[z]/(z^d)`, its residue has the standard
two-periodic minimal resolution alternating multiplication by `z` and
`z^(d-1)`. Hence

```text
dim_k Ext_B^p(S,S)=1                         for every p>=0. (13)
```

Equations (4) and (13) leave two one-dimensional rows in the
change-of-rings spectral sequence. Rows separated by three admit no
differential before `d_4`, and `d_4` is the only differential which can
join them. The abutment (1) has one dimension in total degrees `0,1,2,3`
and zero in every larger degree. Thus every source in row `q=3` must map
injectively to the corresponding row-zero target, and every row-zero term
from column four onward must be hit. Since both spaces are one-dimensional,
(5) is an isomorphism for all `p>=0`.

## Canonical implications

- The vector `(1,1,1,1)` forces the standard Pagoda `B^e` complex; the
  last `delta` is a consequence of the actual balancing homotopy, not an
  additional assumption.
- The quotient has relative Tor only in degrees zero and three, one copy of
  `B` in each.
- All infinite periodic self-Ext over `B` is absorbed by one all-degree
  `d_4` transgression. A finite-dimensional exclusion of the minimal pattern
  must rule out this specific transgression through `fAf`.
