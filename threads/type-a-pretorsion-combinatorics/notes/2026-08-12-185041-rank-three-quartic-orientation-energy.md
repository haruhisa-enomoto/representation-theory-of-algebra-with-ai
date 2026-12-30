# The rank-three quartic orientation energy

Date: 2026-08-12T18:50:41+09:00
Agent: codex
Type: theorem
Strand: BIP-I

## Summary

Let `Q` be an orientation of `A_n`, with orientation word
`w=w_1...w_(n-1)`, and put

```text
N=n(n+1)/2,
F_3(w)=binom(N,3)-[q^3]R_I(Q;q).
```

Thus `F_3(w)` is the number of three-element interval families which are
not image-closed.  This note proves four exact results.

1. `F_3` has a complete finite formula in terms of the crossing-pair graph
   and a new primitive-ternary term.
2. Every primitive ternary obstruction has a unique normal form: one proper
   superinterval maps onto a root `J`, while two proper quotient intervals
   jointly and irredundantly embed `J`, or the dual configuration.  Its
   total count is an explicit boundary-weighted `LR/RL` subsequence sum.
3. After encoding the arrows by signs, the orientation-dependent part of
   `F_3` is a quartic Ising energy.  It has a local decomposition over all
   contiguous subwords, and every local term is minimized by the most
   balanced sign sum allowed by parity.
4. Consequently, for every `n>=3`, `[q^3]R_I(Q;q)` is uniquely maximal at
   the two alternating source--sink orientations and uniquely minimal at
   the two equioriented orientations.  Together with Claim 58, bipartite
   coefficientwise maximality is now proved through degree three in every
   rank and over every field.

All new statements are `proved/agent` and field-independent.

## 1. The rooted crossing graph

Claim 58 shows that a pair of intervals is not image-closed exactly when,
after ordering its endpoints, it has the form

```text
I=[a,c],       K=[b,d],       a<b<=c<d,            (1)
```

with

```text
w_(b-1)=w_c.                                        (2)
```

Its unique new image is the root `[b,c]`.  Let `G_w` be the graph whose
vertices are the `N` intervals and whose edges are these rooted crossing
pairs.  Write

```text
E=|E(G_w)|,       W=sum_X binom(deg(X),2),
T=#triangles of G_w.                                (3)
```

Claim 58 gives

```text
E=D_2(w)=sum_(i<j, w_i=w_j)i(n-j).                 (4)
```

The degrees and triangles are also explicit.  For `X=[a,c]`, with a term
omitted when its boundary arrow does not exist,

```text
deg(X)=
 (a-1) #{j:a<=j<c and w_j=w_(a-1)}
 +(n-c)#{i:a<=i<c and w_i=w_c}.                    (5)
```

Moreover

```text
T=sum_(1<=p<q<r<s<=n-1, w_p=w_q=w_r=w_s)p(n-s).   (6)
```

Indeed, three pairwise crossing intervals can be written uniquely as

```text
[a_1,c_1], [a_2,c_2], [a_3,c_3],
a_1<a_2<a_3<=c_1<c_2<c_3.
```

The four inner boundary positions are
`p=a_2-1,q=a_3-1,r=c_1,s=c_2`; all three pair conditions say that their
four arrows agree.  There are `p` choices for `a_1` and `n-s` choices for
`c_3`, proving (6).

An edge implication is violated by a three-set containing its two premises
but not its root.  There are `N-3` choices of the third interval.  Two such
violations occur together exactly at a wedge of `G_w`, and three occur
together exactly at a triangle.  The root of a crossing pair is nested in
each premise and is therefore never another crossing neighbor, so there is
no exceptional wedge.  Inclusion--exclusion gives

```text
V_3(w)=E(N-3)-W+T,                                  (7)
```

where `V_3` counts nonclosed triples already detected by a two-element
rooted crossing.

## 2. Primitive ternary stems

It remains to count nonclosed triples containing no violated crossing-pair
implication.  Call these primitive ternary obstructions and denote their
number by `H_3(w)`.

For a root `J`, a premise different from `J` cannot contribute to both a
minimal source cover and a minimal sink cover: that would require nonzero
maps in both directions between two distinct type-A interval modules.
Hence the q- and s-parts of a primitive h-stem are disjoint.  If their union
has size three, their sizes are therefore `1+2` or `2+1`.

Suppose first that the q-part has size one.  Its premise is a proper
superinterval `B` admitting an epimorphism

```text
B ->> J.                                             (8)
```

The other two premises `A,C` give an irredundant monomorphism

```text
J -> A direct_sum C.                                (9)
```

They must be proper subintervals of `J`.  Otherwise the nonzero composite
`B -> J -> A` (or `C`) has a proper intersection image and already makes
that pair a rooted crossing, contrary to primitivity.  Equation (9) now
says precisely that `A,C` are proper quotient intervals of `J` whose union
is `J`.  Conversely, every configuration (8)--(9) is a primitive ternary
stem.  The two quotient intervals have opposite inner boundary arrows, so
their pair is image-closed by Claim 58.  The root is uniquely recovered as
`A union C`.  The case `2+1` is dual.

This normal form has a short word count.  For `J=[a,b]`, put

```text
LR_(a,b)=#{a<=i<j<=b-1:w_i=L,w_j=R},
RL_(a,b)=#{a<=i<j<=b-1:w_i=R,w_j=L}.               (10)
```

The `LR` pairs index the irredundant quotient pairs in (9): they are
`[a,j]` and `[i+1,b]`.  Dually, `RL` indexes the two-submodule generating
pairs.  With nonexistent boundary indicators interpreted as zero, define

```text
e_q(a,b)=
 {1+(a-1)1_(w_(a-1)=L)}{1+(n-b)1_(w_b=R)}-1,

e_s(a,b)=
 {1+(a-1)1_(w_(a-1)=R)}{1+(n-b)1_(w_b=L)}-1.      (11)
```

These count, respectively, the proper superintervals mapping epimorphically
onto `J` and those into which `J` maps monomorphically.  The two endpoints
can be extended independently exactly when the displayed boundary arrow
allows it.  Therefore

```text
H_3(w)=sum_(1<=a<=b<=n)
 {e_q(a,b)LR_(a,b)+e_s(a,b)RL_(a,b)}.              (12)
```

Combining (7) and (12) gives the complete rank-three defect formula

```text
F_3(w)=E(N-3)-W+T+H_3(w).                          (13)
```

## 3. The quartic orientation energy

Encode `L,R` by signs `x_i in {+1,-1}`.  Directly expanding the equality
indicators in (4)--(6) and the directional indicators in (10)--(12) gives

```text
F_3(w)=C_n
 +sum_(1<=i<j<=n-1) A_(i,j)x_i x_j
 -1/4 sum_(1<=i<j<k<l<=n-1)
       i(n-l)x_i x_j x_k x_l,                     (14)
```

where `C_n` is independent of the orientation.  Put

```text
r=i,       s=n-j,       g=j-i.
```

Then

```text
A_(i,j)=rs/24 *
 {6g^2+3g(r+s)-6g+4r^2+6rs+12r+4s^2+12s-8}.      (15)
```

The particularly simple quartic coefficient is a cancellation between the
wedge, triangle, and primitive-stem terms; it is not visible from any one
of them separately.

There is a stronger local form of (14).  For `1<=a<d<=n`, put

```text
ell=d-a,
S_(a,d)=sum_(k=a)^(d-1)x_k,
e_4(a,d)=sum_(a<=i<j<k<l<d)x_i x_j x_k x_l.        (16)
```

For `ell>=2`, set `r=a`, `s=n-d+1`, `g=ell-1` and define

```text
16c_(a,d)=
 2g^2-2g(r+s)+4g+3r^2+8rs+r+3s^2+s-6.             (17)
```

Mixed finite differences in (15) give

```text
A_(i,j)=2 sum_(a<=i<j<d)c_(a,d).                  (18)
```

Every quadruple in (14) belongs to exactly `i(n-l)` contiguous subwords.
Consequently, up to another orientation-independent constant,

```text
F_3(w)=sum_(a<d, d-a>=2)c_(a,d)S_(a,d)^2
       -1/4 sum_(a<d)e_4(a,d).                    (19)
```

This is the promised local quartic orientation energy.

## 4. Bipartite maximality through degree three

First note the uniform lower bound

```text
c_(a,d)>=ell^2/96.                                 (20)
```

To check it, put `u=r+s>=2`.  Since `rs>=u-1`, the numerator in (17) is at
least

```text
2g^2-2gu+4g+3u^2+3u-8.
```

For `g=1`, comparison with `(g+1)^2/6` is immediate.  For `g>=2`, six times
the difference from `(g+1)^2/6` is

```text
18(u-g/3+1/2)^2+(18g^2+56g-107)/2 >0.
```

Since `ell=g+1`, (20) follows.

For `ell` signs with sum `S`, Newton's identities give

```text
e_4={S^4-(6ell-8)S^2+3ell(ell-2)}/24.             (21)
```

Thus the local summand in (19), as a function of `z=S^2`, is concave.  Its
two endpoint values correspond to the most balanced possible word,
`z_0=0` for even `ell` and `z_0=1` for odd `ell`, and to the constant word,
`z=ell^2`.  The balanced endpoint is smaller precisely when

```text
c_(a,d) >=
 (ell-4)(ell-2)/96       for even ell,
 (ell-3)^2/96            for odd ell.              (22)
```

The stronger bound (20) proves (22), strictly.  Hence every local term in
(19) is minimized exactly when its contiguous subword has the smallest
sign imbalance allowed by parity.  An alternating word has this property
for every subword simultaneously.  Conversely, equality for all
length-two subwords forces adjacent arrows to have opposite signs.  This
proves that the alternating orientations uniquely minimize `F_3`, and
therefore uniquely maximize `[q^3]R_I`.

## 5. The opposite strict extremum

The same quartic expansion also proves that equioriented paths uniquely
maximize `F_3`.  For four signs,

```text
1-x_i x_j x_k x_l
 <=(1-x_i x_l)+(1-x_j x_k).                        (23)
```

Allocate each quartic term in (14) to its outer pair `(i,l)` and inner pair
`(j,k)` according to (23).  The total allocated coefficient at a pair
`p<q` is

```text
O_(p,q)=p(n-q)/4 binom(q-p-1,2),
M_(p,q)=p(p-1)(n-q)(n-q-1)/16.                    (24)
```

With `r=p,s=n-q,g=q-p`, subtraction from (15) gives

```text
A_(p,q)-O_(p,q)-M_(p,q)=rs/48 *
 {6g^2+6gr+6gs+6g+8r^2+9rs+27r
  +8s^2+27s-31}.                                  (25)
```

The brace is positive for `r,s,g>=1` (its value is already `72` when all
three equal one, and every remaining coefficient is positive).  Comparing
an arbitrary sign word with the constant word in (14), equations
(23)--(25) yield

```text
F_3(w_lin)-F_3(w)
 >=sum_(p<q){A_(p,q)-O_(p,q)-M_(p,q)}(1-x_p x_q)
 >=0.                                               (26)
```

Equality forces every pair of signs to agree.  Thus the two equioriented
orientations uniquely maximize `F_3` and uniquely minimize `[q^3]R_I`.

## 6. Closed extremal values

For the equioriented word, (3)--(7) reduce to

```text
E=binom(n+1,4),
W=n(n-3)(n-2)(n-1)(n+1)^2/120,
T=n(n-4)(n-3)(n-2)(n-1)(n+1)/720,
H_3=0.
```

Therefore

```text
[q^3]R_I(Q_lin;q)
 =n(n-1)(n+1)(n^3+9n^2+14n-48)/144.               (27)
```

For an alternating word, the four terms `E,W,T,H_3` in (13) are as follows:

```text
n=2m:
 E=m(m-1)(2m^2-2m-1)/6,
 W=m(m-2)(m-1)^2(8m^2+4m+1)/60,
 T=m(m-3)(m-2)(m-1)(4m^2-12m-1)/360,
 H_3=m(m-2)(m-1)(m+1)(m^2+8m-3)/90;

n=2m+1:
 E=m^2(m-1)(m+1)/3,
 W=m(m-1)(m+1)(8m^3-4m^2-7m-4)/60,
 T=m(m-3)(m-2)(m-1)^2(m+1)/90,
 H_3=m(m-1)(m+1)(4m^3+36m^2-m-54)/360.           (28)
```

These are elementary parity-separated evaluations of (4)--(6) and (12).
Substitution into (13) gives

```text
[q^3]R_I(Q_bip;q)=

 m(280m^5+924m^4+235m^3-1410m^2+25m+306)/360
                                              if n=2m,

 m(m+1)(280m^4+1484m^3+2111m^2-41m-234)/360
                                              if n=2m+1.       (29)
```

For example, (29) begins `1,20,113,408,1141,2713` for `n=2,...,7`, while
(27) begins `1,17,90,310,840,1946`.

## Canonical implications

- Add (1)--(29) as Claim 59.
- Upgrade `BIP-I`: coefficientwise bipartite maximality and linear
  minimality are proved through degree three in every rank and over every
  field.  Degree four is the first open coefficient.
- Retain the primitive-ternary normal form and the exact formula (12) as a
  reusable description of the first genuinely collective image-closure
  obstruction.
- Use the local energy (19), rather than arrow-flip monotonicity, as the
  promising finite mechanism for higher coefficients.  The degree-four
  discriminator is whether rooted stems of size four still combine into a
  subword-local energy with a parity-balanced minimum.
