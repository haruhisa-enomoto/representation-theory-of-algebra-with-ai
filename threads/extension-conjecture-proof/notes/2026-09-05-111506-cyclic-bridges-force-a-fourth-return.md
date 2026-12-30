# Cyclic bridges force a third or fourth self-extension

Date: 2026-09-05T11:15:06+09:00
Agent: codex
Status: proved/agent

## Theorem

Let `A` be a finite-dimensional split basic algebra over a field of
characteristic zero. Use right modules. Let `p` be primitive, `f=1-p`, and
suppose

```text
R=pAp=k[x]/(x^N),       A/AfA=k[x]/(x^2),       N>=2.
```

Suppose `U=pAf` is cyclic on the left over `R` and `V=fAp` is cyclic on
the right over `R`. For the marked simple `S`, if
`dim_k Ext_A^2(S,S)=1`, then

```text
Ext_A^3(S,S)!=0 or Ext_A^4(S,S)!=0.
```

There is no restriction on the number of complementary vertices or on
the dimension of `Gamma=fAf`. The fourth-degree alternative is necessary
for every `N>=4`, as the family below shows.

Consequently Claim 78's hypothetical terminal-degree-two single interval
has no realization with univariate marked corner and cyclic bridges.
This is a finite-return theorem; it does not prove infinitely many returns
in this class or resolve the general Extension Conjecture.

## Reduction and the first two differentials

For `N=2`, Claim 3 gives recurrence in every degree. For `N=3`, Claim 82
gives the asserted third-or-fourth return. Assume henceforth `N>=4` and
`Ext_A^3(S,S)=0`.

Apply Claim 85 and its
[proof](2026-09-05-105729-cyclic-bridge-morita-obstruction.md). Set `L=N-2`.
There is a unique complementary primitive vertex `q` supporting either
bridge, and generators can be chosen so that

```text
U=R_L a,       V=b R_L,       ab=x^2,       R_L=k[x]/(x^L).
```

All other components `pAr` and `rAp`, for `r!=p,q`, are zero. The two
`Gamma`-actions agree and factor through

```text
rho:Gamma -> E=k+x^2R_L.
```

In particular the image of `rad(Gamma)` lies in `x^2R_L`. The element
`b` is an arrow: indeed

```text
q rad(A)^2 p = b x R_L,
```

since the contributions through `p` lie there, those through `q` have
image in `b x^2R_L`, and there are no contributions through other vertices.

Write `P=pA`, `P_q=qA`, and `J=rad(A)`. The first differential in the
minimal resolution is

```text
d_1:P direct-sum P_q -> P,       (r,s) |-> xr+as.
```

Put `K_1=ker(d_1)` and

```text
g=(x,-b),       W=K_1 intersect (0 direct-sum P_q).
```

The proof of Claim 85 establishes `K_1=gA+W`, with nonzero marked top
class represented by `g`. Thus a minimal projective cover can be chosen
as

```text
d_2:P direct-sum F -> P direct-sum P_q,
```

where `F` is a sum of complementary projectives, the marked generator
maps to `g`, and each other generator maps into `W`. The first coordinate
of `d_2(r,s)` is exactly `xr`.

Moreover `Wp=0`: multiplication by `a` on `qAp=bR_L` sends `br` to
`x^2r`, which is injective from `R_L` to `R`.

## Vanishing in degree three removes every q-summand of F

Suppose a summand `qA` occurs in `F`, and let its generator map to
`(0,w)` under `d_2`. Since `w` lies in `Wq` and `Wp=0`, we have `wb=0`.
The element equal to `b` in this summand and zero elsewhere therefore
lies in `K_2=ker(d_2)`.

It is not in `(P direct-sum F)J^2`, because `b` is an arrow. On the other
hand, minimality gives

```text
K_2 subset (P direct-sum F)J,
K_2 J subset (P direct-sum F)J^2.
```

Thus this element defines a nonzero marked top class of `K_2`, contrary
to `Ext_A^3(S,S)=0`. Hence `F` contains no `qA` summand. Its other
complementary summands have zero `p`-component, so

```text
Fp=0,       K_2 p=k x^(N-1)
```

inside the marked summand of `P direct-sum F`.

Put `h=x^(L-1)a`, which is nonzero. At endpoint `q`, the first coordinate
of every element of `K_2` belongs to `k h`, since it is killed by left
multiplication by `x`. Notice

```text
h b=x^(N-1),       h b x=0.
```

## The next kernel has a marked top class

Let `d_3:P_3->P direct-sum F` be a minimal projective cover of `K_2`.
Since third self-Ext vanishes, `P_3` has no marked summand. Write its
copies of `qA` as `Q_1,...,Q_s`. All its other summands have zero
`p`-component.

For the generator of `Q_j`, the first coordinate of its image under
`d_3` is `lambda_j h`, for some scalar `lambda_j`. The vector
`(lambda_1,...,lambda_s)` is nonzero: otherwise `d_3` could not surject
onto `K_2 p=k x^(N-1)`.

Every element of `P_3 p` is uniquely a tuple `(b r_j)`, with `r_j in R_L`,
in these summands. Because `Fp=0`, its image is exactly

```text
d_3((b r_j))=x^(N-1) sum_j lambda_j r_j(0).
```

Define a linear map

```text
ell:P_3 p -> R_L,       ell((b r_j))=sum_j lambda_j r_j.
```

For `K_3=ker(d_3)`, the displayed differential gives
`ell(K_3 p) subset xR_L`. If `lambda_j!=0`, the element `z` with
`lambda_j^(-1) b x` in `Q_j` and zero elsewhere lies in `K_3 p` and
satisfies `ell(z)=x`.

We claim

```text
ell((K_3 J)p) subset x^2R_L.                             (1)
```

There are only two possible intermediate endpoints for a product in
`(K_3 J)p`.

- Through `p`, the inclusion `ell(K_3 p) subset xR_L` and multiplication
  by `pJp=xR` give an image in `x^2R_L`.
- Through `q`, minimality gives `K_3 subset P_3 J`. In each `Q_j`
  coordinate, an element of `K_3 q` therefore belongs to
  `qJq=rad(qAq)`. Its multiplication by `bR_L` has image in `b x^2R_L`,
  because `rho(rad(Gamma)) subset x^2R_L`.

Every other endpoint contributes zero because `rAp=0` for `r!=p,q`.
This proves (1). Since `L>=2`, `x` is nonzero modulo `x^2R_L`, and hence
`z` is not in `K_3 J`. It is a nonzero marked top class of `K_3`.
Therefore `Ext_A^4(S,S)!=0`, as asserted.

The proof uses minimal projective covers in the actual algebra. It does
not identify higher bridge Tor over `Gamma` with Tor over the action
quotient `E`, or balance the two loop actions on a derived tensor product.

## A sharp shortened-bridge family

For every `N>=4`, put `L=N-2`, `R=k[x]/(x^N)`, and
`E=k+x^2R_L`. Form the two-vertex Morita-context algebra with corners
`R,E`, bridges `U=R_L a`, `V=bR_L`, the natural actions, and pairings

```text
(r a)(b s)=x^2rs in R,
(b r)(s a)=x^2rs in E subset R_L.
```

These formulas are well-defined and satisfy the Morita identities by
associativity of truncated-polynomial multiplication. This is a split
basic algebra of dimension `N+2L+(L-1)=4N-7`; its vertex quotient is the
dual numbers. Here the action map `E->R_L` is injective, so `W=0` in the
preceding proof.

Its minimal resolution through degree three has differentials

```text
P direct-sum P_q -> P,       (r,s) |-> xr+as,
P -> P direct-sum P_q,       r |-> (xr,-br),
P_q -> P,                   s |-> h s,       h=x^(L-1)a.
```

Exactness follows from `K_1=gA` and
`ker(g)=k x^(N-1) direct-sum k h=hA`. Thus the marked self-Ext dimensions
in degrees zero through three are `1,1,1,0`.

The kernel of the last map has components

```text
K_3 p=b xR_L,       K_3 q=x^2R_L.
```

Its marked radical quotient is `b xR_L / b x^2R_L`, of dimension one.
At `q` the quotient is `x^2R_L / x^3R_L`, of dimension one for `L>=3`
and zero for `L=2`. The projective top vectors through degree four are
therefore

```text
(1,0), (1,1), (1,0), (0,1), (1,1)       if N>=5,
(1,0), (1,1), (1,0), (0,1), (1,0)       if N=4.
```

This establishes sharpness over every characteristic-zero field (the
family calculation itself works over any field). In particular the
vanishing of third self-Ext is compatible with only two vertices and a
zero reverse pairing on the bridge socle. Centrality alone does not
exclude that situation.

For the finite verification, a quiver presentation is

```text
x:p->p,       a:p->q,       b:q->p,
x^2-ab,       x^L a,       b x^L,
b x^(L-2)a,                 b x^(L-1)a.
```

Using `ab=x^2`, words at the complementary vertex reduce to scalars and
`b x^i a`; the last two relations truncate these to `0<=i<=L-3`.
They identify this presentation with the displayed Morita algebra.
QPA checked `N=4,5,6` over `Q` and `GF(5)`: dimensions, corner dimensions,
loop nilpotency, both bridge lengths, and the entire projective-top
prefix through degree four agree with the formulas. See the
[verification manifest](../../../results/extension-conjecture-proof/cyclic-bridge-fourth-return.md).
Those six checks are finite computational evidence; the argument above
is the proof for unrestricted `N` and characteristic-zero fields.

## Canonical implications

- Add the sharp third-or-fourth-return theorem as Claim 86.
- Close the terminal-degree-two branch within univariate marked corners
  with cyclic bridges. Claim 85 remains a reusable restriction under the
  weaker hypothesis of vanishing in degree three alone.
- Any terminal-degree-two realization must now have a nonunivariate
  marked corner or a noncyclic bridge. Longer single intervals and the
  multi-interval case remain open.
