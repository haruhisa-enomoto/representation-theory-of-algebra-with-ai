# Short bridges with radical actions in the second loop layer

Date: 2026-09-05T11:35:11+09:00
Agent: codex
Status: proved/agent

## Theorem

Let `A` be a finite-dimensional split basic algebra over any field. Use
right modules. Let `p` be primitive, `f=1-p`, and set

```text
R=pAp=k[x]/(x^N),       N>=4,       L=N-2,
Gamma=fAf,             U=pAf,      V=fAp.
```

Assume `A/AfA=k[x]/(x^2)` and the following conditions on the actual
bridge modules and their complementary actions:

```text
x^L U=0,                  V x^L=0,                      (1)
U rad(Gamma) subset x^2U,
rad(Gamma) V subset Vx^2.                                (2)
```

No cyclicity is assumed. If the marked simple satisfies
`dim_k Ext_A^2(S,S)=1`, then

```text
Ext_A^3(S,S)!=0 or Ext_A^4(S,S)!=0.
```

The fourth-degree alternative is necessary for every `N>=4`, by the
shortened-bridge family in the
[cyclic-bridge theorem](2026-09-05-111506-cyclic-bridges-force-a-fourth-return.md).
That family satisfies (1)--(2), and its explicit resolution works over
every field.

In particular, conditions (1)--(2) exclude the terminal-degree-two pattern
without requiring either full bridge to be cyclic. The proof does not
show that these conditions hold in an arbitrary hypothetical realization.

## The quadratic relation count isolates one mutually connected vertex

Write `J=rad(A)` and `J_Gamma=rad(Gamma)=fJf`. For every complementary
primitive vertex `r`, put

```text
u_r=dim_k(Ur/xUr),       v_r=dim_k(rV/rVx).
```

The quotient hypothesis gives `UV=(x^2)` inside `R`. By (2),

```text
pJ^2f=xU+U J_Gamma=xU,
fJ^2p=Vx+J_Gamma V=Vx.
```

Thus `u_r` and `v_r` are respectively the numbers of arrows `p->r` and
`r->p`. Also

```text
pJ^2p=x^2R,       pJ^3p=x^3R.
```

There is one loop at `p`. The vector space of length-two paths from `p`
to itself therefore has dimension `1+sum_r u_r v_r`, whereas its image
in `pJ^2p/pJ^3p` has dimension one. It follows that

```text
dim_k Ext_A^2(S,S) >= sum_r u_r v_r.                     (3)
```

For completeness, in an admissible quiver presentation the left side is
the dimension of the marked component of `I/(QI+IQ)`, with `Q` the arrow
ideal. Its quadratic projection surjects onto the kernel of multiplication
from length-two paths to `pJ^2p/pJ^3p`. Products in `QI+IQ` have length at
least three, so the dimension of that kernel gives (3).

Since `UV=(x^2)`, some products of bridge generators have a nonzero
coefficient of `x^2`. Consequently at least one `u_r v_r` is nonzero.
The assumption on second self-Ext and (3) imply that there is exactly
one such vertex `q`, with

```text
u_q=v_q=1,       u_r v_r=0 for r!=q.                     (4)
```

Nakayama's lemma over `R` shows that `Uq` and `qV` are cyclic, and that
at every other vertex at least one of `Ur,rV` is zero. Choose generators
`a in Uq`, `b in qV`. Their product generates `UV`, so a unit rescaling
gives `ab=x^2`. This requires both cyclic lengths to be at least `L`;
condition (1) makes them exactly `L`:

```text
Uq=R_L a,       qV=bR_L,       R_L=k[x]/(x^L).           (5)
```

Only these two components are asserted to be cyclic. There may be any
number of other components, of any multiplicity allowed by (1).

## Choosing the degree-two generators

Put `P=pA`. Choose bridge generators lifting bases of `Ur/xUr`, and let

```text
d_1:P direct-sum G -> P
```

be the minimal projective cover of `rad(P)=pJ`: its marked column is `x`,
and its complementary columns are those bridge generators. Write
`K_1=ker(d_1)`.

By (4), `Gp=qV=bR_L` in the single copy corresponding to `a`.
Multiplication by `a` identifies this space with `(x^2)` in `R`. Thus

```text
W=K_1 intersect (0 direct-sum G)       satisfies Wp=0.    (6)
```

The element `g=(x,-b)` belongs to `K_1p`. Its marked top class is nonzero.
Indeed, the first coordinate of an element of `K_1p` lies in `xR`, by
the equation `xr+x^2s=0`. Multiplication through complementary endpoints
has first-coordinate image in `UV=(x^2)`. Hence the first `p`-coordinate
of `K_1J` lies in `x^2R`, whereas that of `g` is `x`.

Since second self-Ext has dimension one, choose a minimal cover

```text
d_2:P direct-sum F -> P direct-sum G
```

whose marked generator maps to `g` and whose remaining generators have
complementary types. We can choose every remaining generator at a vertex
`r` with `rV!=0` to have first coordinate zero:

- If `r!=q`, its first coordinate is already zero because `Ur=0` by (4).
- At `q`, write the first coordinate as `t a`. In the relation
  `x t a+sum_i a_i s_i=0`, the semisimple part of the sum is a scalar
  multiple of `a`; all other terms belong to `x^2Uq` by (2). Reduction
  modulo `xUq` makes that scalar zero, and then `x t` belongs to
  `x^2R_L`. Since `L>=2`, `t` belongs to `xR_L`. Subtracting a multiple
  of `g` removes the first coordinate. This multiple lies in `K_1J`,
  because its multiplier is in `pJq`, so the selected top class is unchanged.

Generators at vertices with `rV=0` need not have zero first coordinate.
In particular short extra summands killed by `x` cause no problem: the
proof does not assert that all first coordinates of `K_1` lie in `xP`.

## Vanishing in degree three removes all returning summands of F

Assume now `Ext_A^3(S,S)=0`. If `F` had a summand `rA` with `rV!=0`,
its selected image would belong to `W`. By (6) it would annihilate every
element of `rV`. Choose an incoming arrow `v in rJp` nonzero modulo
`rJ^2p=rVx`. The element supported by `v` in that summand belongs to
`K_2=ker(d_2)` and is not in `(P direct-sum F)J^2`.

Minimality gives `K_2 subset (P direct-sum F)J`, so this element is not
in `K_2J`. It gives a marked top class, contradicting third-degree
vanishing. Therefore

```text
Fp=0.
```

At endpoint `p`, the map `d_2` is now just
`r |-> (xr,-br)` on `R`. Equation (5) yields

```text
K_2p=k x^(N-1).                                        (7)
```

## The fourth return

Take a minimal cover `d_3:P_3->K_2`. Its source has no marked summand.
Suppose it has a summand `rA` with `rV!=0` and `r!=q`. Its image has
zero first coordinate, because `Ur=0`, and multiplication by `rV` also
gives zero in `F`, because `Fp=0`. An incoming arrow in this summand
therefore belongs to `K_3=ker(d_3)` and survives modulo `K_3J`, by the
same arrow argument as above. In this case fourth self-Ext is nonzero.

It remains to consider the case that only copies `Q_1,...,Q_s` of `qA`
in `P_3` have a nonzero `p`-component. If the first coordinate of the
image of the generator of `Q_j` is `t_j a`, multiplication by `b` and
(7) force

```text
x^2 t_j in k x^(N-1),       t_j=lambda_j x^(L-1) in R_L.
```

Some `lambda_j` is nonzero, by surjectivity onto (7). Put
`h=x^(L-1)a`; then `hb=x^(N-1)` and `hbx=0`.

As in the cyclic-bridge calculation, define

```text
ell:P_3p -> R_L,       ell((b r_j))=sum_j lambda_j r_j.
```

We have `ell(K_3p) subset xR_L`. For any index with `lambda_j!=0`, the
element `z` with `lambda_j^(-1)bx` in `Q_j` and zero elsewhere belongs
to `K_3p` and satisfies `ell(z)=x`.

On the other hand,

```text
ell((K_3J)p) subset x^2R_L.                             (8)
```

Products through `p` lie there because `ell(K_3p) subset xR_L` and
`pJp=xR`. For products through any complementary vertex `r`, minimality
gives `K_3 subset P_3J`, so the relevant coordinate in every `Q_j` lies
in `qJr subset J_Gamma`. Its product with `rV` belongs to `qVx^2` by
(2). This includes incoming vertices other than `q`; they cannot be
silently omitted from (8).

Since `x` is nonzero modulo `x^2R_L`, (8) shows that `z` survives in the
marked top of `K_3`. Thus fourth self-Ext is nonzero. This completes the
proof over every field.

## Noncyclic examples with short additional components

The following fixed examples check that the hypotheses allow a bridge
which is not cyclic, including an additional summand killed by `x`.
For `ell=1,2`, take the quiver

```text
x:p->p, a:p->q, b:q->p, c:p->r, d:r->q
```

and relations

```text
x^2-ab, x^3a, bx^3, bxa, bx^2a, x^ell c, cd, db.
```

Here `R=R_5`, `U=R_3 a direct-sum R_ell c`, and `V=bR_3`.
The radical of `Gamma` has basis

```text
ba, d, bc,                     if ell=1,
ba, d, bc, bxc,                if ell=2.
```

The only nonzero basis products for its action on either bridge are
`a(ba)=x^2a` and `(ba)b=bx^2`. Thus (1)--(2) hold, while `U` needs two
generators over `R`. The dimensions are `17` and `19`. The quiver is
strongly connected, although some of its paths vanish under the relations.

QPA verifies both presentations over `Q`, `GF(2)`, and `GF(5)`. In every
case the projective top vectors in degrees zero through four are

```text
(1,0,0), (1,1,1), (1,1,1), (1,2,0), (2,3,1).
```

These examples return already in degree three. The cyclic family cited
above supplies sharpness of degree four. See the
[computation manifest](../../../results/extension-conjecture-proof/noncyclic-short-bridge-return.md)
for the exact finite scope and reproduction command.

## Canonical implications

- Add this theorem as Claim 87. It is not subsumed by the cyclic-bridge
  theorem, and it does not subsume that theorem's unrestricted cyclic
  module lengths and actions.
- A univariate terminal-degree-two realization must violate at least one
  of (1)--(2), in addition to having a noncyclic bridge by Claim 86.
- The remaining concrete alternatives are a bridge with a cyclic summand
  longer than `N-2`, or a complementary radical action whose image is not
  contained in the second loop layer. Neither alternative has been
  excluded. Nonunivariate marked corners remain outside these theorems.
