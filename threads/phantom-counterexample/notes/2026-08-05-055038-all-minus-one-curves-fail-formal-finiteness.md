# Every `(-1)`-curve projection fails formal finiteness

Date: 2026-08-05T05:50:38+09:00
Agent: codex

## Status and conclusion

The theorem below is `proved/agent`, with its finite exact stratum
`verified-computationally`.  It strengthens P27 from the ten original
exceptional divisors to every geometric `(-1)`-curve on the ten-point blowup:
for every integer twist, projection of its line bundle into Krah's phantom is
a nonnegative brick of finite self-Ext amplitude, but its completed
Maurer--Cartan algebra is infinite-dimensional.  Thus Cremona/Weyl motion and
higher plane degree do not reopen the unperiodized Extension-conjecture route.

## 1. Geometry and restriction degrees

Let `X` be the blowup of `P^2` at the ten points in the Krah--Mattoo setup,
let `j:C -> X` be a `(-1)`-curve, and put

```text
K_a=j_*O_C(a),             G_a=i^*K_a in the phantom P.
```

Apart from an original exceptional divisor, write

```text
C=nH-sum_i m_iE_i,         n>=1,  0<=m_i<=n.
```

The equations `C^2=-1` and `K_X.C=-1` give

```text
sum_i m_i=3n-1,            sum_i m_i^2=n^2+1.          (1)
```

For an original `E_i`, use `n=0`, one `m_i=-1`, and all other `m_j=0`.
The restriction degrees of the ordered Mattoo collection

```text
A=O(-2F), B=O(-F), C_i=O(-D_i), O=O_X
```

are

```text
x_A=2n+12,       x_B=n+6,       x_Ci=m_i+2,       x_O=0. (2)
```

This follows directly from
`F=-19H+6 sum E_i`, `D_i=-6H+2 sum E_j-E_i`, and (1).  Every arrow in the
weighted graph

```text
A->B:3; A->C_i:5; A->O:6;
B->C_i:2; B->O:3; C_i->O:1                              (3)
```

strictly lowers restriction degree.  For a proper strict transform this uses
`m_i<=n`; the original divisors give degrees `12,6,(1,2,...,2),0` as in the
earlier P27 calculation.

Because `C=P^1` and `N_(C/X)=O_C(-1)`, divisor adjunction gives, for a vertex
line bundle `L` of restriction degree `x`,

```text
RHom_X(L,K_a)=RGamma(P^1,O(a-x)),
RHom_X(K_a,L)=RGamma(P^1,O(x-a-1))[-1].                 (4)
```

Thus `RHom(K_a,L)` has degree/dimension

```text
(1,x-a) if a<=x-1;       (2,a-x) if a>=x+1;
```

and is zero at `a=x`.  Similarly, `RHom(L,K_a)` has

```text
(1,x-a-1) if a<=x-2;     (0,a-x+1) if a>=x;
```

and is zero at `a=x-1`.  Finally, every `K_a` is exceptional.

## 2. Degeneration and the exact path formula

For a directed path with `s` vertices, strict decrease in (2)--(3) leaves
only the spectral-sequence bands

```text
(p,q)=(-s,2s) or (-s,2s-1),                             (5)
```

the latter being absent for a one-vertex path.  No differential
`d_r:(p,q)->(p+r,q-r+1)` connects two allowed positions or connects one to
the ambient scalar at `(0,0)`.  The projection spectral sequence therefore
degenerates for every `C` and `a`.  Consequently `G_a` is nonzero, is a
brick, has no negative self-Homs, and has self-Ext only in degrees `0,...,4`.

The exact vector is obtained as follows.  For every directed path
`v_0->...->v_(s-1)`, multiply the path weight by the two endpoint dimensions
from (4), and place it in degree

```text
(left endpoint degree)+(right endpoint degree)+s-2.    (6)
```

Add the ambient scalar in degree zero.  This is the path formula implemented
by the verifier; no multiplication rank or unknown higher `A_infinity`
operation enters it.

For clarity, put `e_q=dim Ext^q(G_a,G_a)` and `f(t)=t(t-1)`.  Formula (6)
gives

```text
e_1=sum_v f(x_v-a)
   +sum_(edges v->w) q_vw (x_v-a)(a-x_w+1)
      *1_{x_w<=a<=x_v-1}.                               (7)
```

An edge `v->w` of weight `q`, with `x=x_v>y=x_w`, contributes to `e_2`

```text
q(x-a)(y-a-1),       a<=y-2;
q(a-x)(a-y+1),       a>=x+1;
0,                   otherwise,                         (8)
```

and a length-two path from restriction degree `x` to `z`, of total weight
`q`, contributes

```text
q(x-a)(a-z+1) *1_{z<=a<=x-1}.                          (9)
```

## 3. Symbolic control of the two tails

For the low tail write `b=-a>=1`.  Equations (1)--(3) and (7)--(9) give,
independently of the multiplicity distribution,

```text
e_1=13b^2+(12n+61)b+6n^2+66n+180,
e_2=92b^2+(168n+924)b+42n^2+372n+719.                  (10)
```

The difference `Delta=e_1^2-4e_2` is

```text
 36n^4+144n^3b+300n^2b^2+312nb^3+169b^4
+792n^3+2316n^2b+3180nb^2+1586b^3
+6348n^2+11700nb+8033b^2
+22272n+18264b+29524,                                  (11)
```

which is positive term by term.

For the high tail put `X=2n+12` and `a=X+b`, `b>=0`.  Then

```text
e_1=13b^2+(40n+251)b+34n^2+424n+1320,
e_2=92b^2+(200n+1284)b+74n^2+924n+2879,                (12)
```

and

```text
Delta=
 1156n^4+2720n^3b+2484n^2b^2+1040nb^3+169b^4
+28832n^3+50988n^2b+31104nb^2+6526b^3
+269240n^2+317648nb+96953b^2
+1115664n+657504b+1730884.                             (13)
```

Again every coefficient is positive.  This settles `a<=-1` and
`a>=2n+12` for every `n`.

## 4. The middle region in high curve degree

Assume `0<=a<X`.  The one-vertex contributions at `A` and `O` alone imply

```text
e_1 >= (X-a)(X-a-1)+a(a+1) >= X^2/2.                  (14)
```

The total edge weight in (3) is `92`, and the total weight of length-two
paths is

```text
60+9+50+20=139.
```

Every endpoint product in (8)--(9) is at most `(X+1)^2`, hence

```text
e_2<=231(X+1)^2.                                       (15)
```

For `n>=25`, one has `X>=62`, and

```text
X^4/4 >= 62^4/4 = 3,694,084
                 > 3,667,356 = 924*63^2.
```

Since `X^2/(X+1)` is increasing, (14)--(15) give `e_1^2>4e_2` throughout
the middle region for every `n>=25`.

## 5. Exact finite audit

It remains to treat `0<=n<=24`.  The durable verifier recursively enumerates
every nonincreasing multiplicity tuple satisfying (1), not merely those
recognized by a Cremona reducer, and evaluates (6) for every
`0<=a<2n+12`.  The exact computation contains

```text
1,095 multiplicity types,       56,520 (type,a) pairs.
```

Every pair has `4e_2-e_1^2<0`.  The largest value is `-76,897`, attained for
an original exceptional divisor at `a=0`, with self-Ext vector
`(1,289,1656,1368)`.  The verifier also reproduces the four P27 calibration
vectors, checks 6,570 tail-formula instances, and asserts all decisive counts
and extrema.

The complete computation record is
[all finite-degree `(-1)`-curve formal-hull cases](../../../results/phantom-counterexample/minus-one-curve-formal-hulls.md).
The run used CPython 3.12.11 and `uv` 0.11.28 with exact integers.  Its local,
ignored machine-readable output is
`data/phantom-counterexample/minus-one-curve-formal-hulls.json`.

## 6. Formal-hull consequence

Sections 3--5 prove

```text
4 dim Ext^2(G_a,G_a)<(dim Ext^1(G_a,G_a))^2            (16)
```

for every geometric `(-1)`-curve and every integer twist.  By P21's complete
Golod--Shafarevich theorem,

```text
H^0(RHom_P(G_a,G_a)^!)
```

is infinite-dimensional for every possible minimal `A_infinity` structure
compatible with these exact Ext dimensions.  None of these objects can be
the finite formal-hull input needed for an unperiodized ordinary-simple
Extension counterexample.

The projection spectral sequence and weighted graph come from Mattoo,
arXiv:2510.26107v1, `Arxiv-10.29.25-Submission.tex` lines 101--154,
251--297, and 354--362.  P21 supplies the formal-hull inequality.

## Canonical implications

- Strengthen P27 from the ten original exceptional divisors to every
  geometric `(-1)`-curve and every integer twist.
- Close the whole Cremona/Weyl family as unperiodized Extension candidates.
- A new geometric candidate must leave the reduced `(-1)`-curve line-bundle
  stratum, and should be screened first by the P21 relation-density gate.

