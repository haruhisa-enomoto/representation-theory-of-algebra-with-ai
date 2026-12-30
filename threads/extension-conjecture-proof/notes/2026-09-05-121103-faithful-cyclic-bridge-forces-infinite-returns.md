# A faithful cyclic bridge forces infinitely many self-extensions

Date: 2026-09-05T12:11:03+09:00
Agent: codex
Status: proved/agent

## Theorem

Let `A` be a finite-dimensional split basic algebra over any field `k`.
Let `p` be primitive, put `f=1-p`, and suppose

```text
R=pAp=k[x]/(x^N),       A/AfA=k[x]/(x^2),       N>=2.
Gamma=fAf,             U=pAf,                 V=fAp.
```

Suppose at least one of the following holds:

- `V` is nonzero and cyclic as a right `R`-module, and is faithful as a
  left `Gamma`-module;
- `U` is nonzero and cyclic as a left `R`-module, and is faithful as a
  right `Gamma`-module.

Then the marked simple `S_p` satisfies

```text
Ext_A^n(S_p,S_p) != 0 for infinitely many n>0.
```

There is no assumption on second self-Ext, no bound on `N`, and no
cyclicity assumption on the other bridge. The hypotheses force `Gamma`
to be local, so in the split basic setting they force `A` to have exactly
two vertices. The theorem does not cover arbitrary complementary corners.

This is a uniform contradiction to an arbitrary hypothetical last degree.
It does not rely on finite calculations of self-Ext or on the withdrawn
zero-Euler and derived-balancing assertions.

## What an arbitrary last degree would imply

Use left modules for this reduction. Suppose the marked self-Ext vanishes
eventually, and set

```text
b_i=dim_k Ext_A^i(S_p,S_p),       M=max{i:b_i!=0}.
```

The vertex quotient gives `b_1=1`. In particular the Strong No Loop
Theorem gives infinite projective dimension on both module sides.
The exact source used here is Igusa--Liu--Paquette, *A proof of the
strong no loop conjecture*, arXiv:1103.5361v1, local
`references/items/arxiv/1103.5361v1/source/arxiv-source.tex`, lines
509--515, theorem `main2`. Its hypothesis is a one-dimensional simple
over an arbitrary field, which holds for a split basic algebra here.

Claims 6 and 24 yield a left `Gamma`-module `X` and a right
`Gamma`-module `Y` with

```text
pd_Gamma(X)=infinity,       pd_(Gamma^op)(Y)=infinity,
Tor_i^Gamma(Y,V)=0                         for every i>0,       (1)

0 -> X -> C_M -> ... -> C_0 -> 0,
C_i=V^(b_i) direct-sum Q_i,                Q_i projective.      (2)
```

For completeness, these particular deductions need only minimal
resolutions and the Strong No Loop Theorem. Beyond degree `M`, a minimal
left `A`-resolution contains only projectives in `add(Af)`. Restriction
by `f` is exact, takes these projectives to `Gamma`-projectives, and
preserves minimality because `rad(Gamma)=f rad(A) f`. Thus the restricted
tail resolves `X=f Omega_A^(M+1)(S_p)` minimally and infinitely.
Restriction of the finite prefix gives (2).

Apply the same construction to the right simple `D(S_p)`. Duality
preserves its self-Ext dimensions, so the same `M` applies. Its restricted
tail is an infinite minimal right `Gamma`-resolution of `Y`. Tensoring
it with `fA` recovers the exact right `A`-tail term by term. Since
`fA=Gamma direct-sum V` as left `Gamma`-modules, this gives (1).

See the [one-sided construction](2026-08-08-091456-final-return-tor-orthogonal-corner-tail.md)
and [opposite-tail construction](2026-08-08-142426-opposite-tail-mutually-tor-independent-pair.md).
Their exact-tail arguments are used here; the latter note's historical
zero-Euler sentence is not used.

Two sufficient contradictions are now available. If `V` is projective
over `Gamma`, every term of (2) is projective. Splitting successively
from its right end makes `X` projective, contradicting (1). Alternatively,
if higher Tor with `V` detects every right module of infinite projective
dimension, the module `Y` in (1) is impossible.

## Classifying a faithful cyclic bridge

Assume the first bridge hypothesis and write

```text
V=bR_m,       R_m=k[x]/(x^m),       1<=m<=N.
```

The commuting left action gives an injective unital algebra map

```text
rho:Gamma -> End_R(V)=R_m.                                  (3)
```

Put `T=rho(Gamma)`. A subalgebra of `R_m` is local: its elements with
zero constant coefficient are nilpotent, and every element with nonzero
constant coefficient has a polynomial inverse in that subalgebra.
This proves the asserted two-vertex scope.

Since the vertex quotient is the dual numbers, the forward pairing has
image `UV=(x^2)` in `R`. Cyclicity of `V` and commutativity of `R` give

```text
UV=Ub.
```

Indeed, a product `u(br)` equals `(ru)b`. Choose `a in U` such that
`ab=x^2`; if `N=2`, one may take `a=0`. For every `i>=0`, associativity
gives

```text
(b x^i a)b=b x^(i+2),       rho(b x^i a)=x^(i+2) in R_m.
```

It follows that

```text
E_m=k+x^2R_m subset T subset R_m.                            (4)
```

If `m=1`, necessarily `T=R_m=k`. If `m>=2`, `E_m` has codimension one
in `R_m`, so there are only two possibilities: `T=R_m` or `T=E_m`.

If `T=R_m`, (3) identifies `V` with the regular left `Gamma`-module.
It is projective, contradicting (2) as above.

If `T=E_m` is proper, (3) and the identification `V=R_m` give an exact
sequence of left `Gamma`-modules

```text
0 -> Gamma -> V -> k -> 0.                                  (5)
```

Here the inclusion is `E_m subset R_m`; the quotient is spanned by the
class of `x`. The radical `x^2R_m` annihilates that quotient. For any
finite right `Gamma`-module `Y`, the long exact Tor sequence gives

```text
Tor_i^Gamma(Y,V) ~= Tor_i^Gamma(Y,k)             for i>=2.   (6)
```

The reason is that both adjacent positive Tor groups with the regular
module `Gamma` vanish. Combining (1) and (6) gives
`Tor_i^Gamma(Y,k)=0` for all `i>=2`. A minimal resolution over the local
algebra `Gamma` becomes a complex with zero differentials after tensoring
with its residue field. Therefore `pd_(Gamma^op)(Y)<=1`, contradicting
(1). This also covers `m=2`, when `E_m=k`.

Both possibilities in (4) contradict an arbitrary finite `M`. Passing
to the opposite algebra proves the theorem under the second bridge
hypothesis. No equality of derived loop actions is asserted anywhere.

## The whole sharp shortened-bridge family satisfies the conjecture

For every `N>=4`, the family in
[Claim 86's proof](2026-09-05-111506-cyclic-bridges-force-a-fourth-return.md)
has

```text
L=N-2,       R=R_N,       Gamma=E_L=k+x^2R_L,
U=R_L a,                 V=bR_L,
(ra)(bs)=x^2rs in R,      (br)(sa)=x^2rs in E_L.
```

Its bridge action is the faithful inclusion `E_L subset R_L`. Hence
the theorem proves infinitely many nonzero self-Ext groups for every
member of this family, over every field. This strengthens the previously
established prefix `1,1,1,0,1`. It does not assert periodicity or
nonvanishing in every degree; degree three is zero.

## A nonfaithful bridge can fail to detect an infinite resolution

The preceding dichotomy cannot simply be asserted without faithfulness.
This failure occurs in an ordinary algebra satisfying the same corner
and cyclicity conditions.

Let

```text
Gamma=k[s,t]/(s^2,t^2),       R=R_6,       U=R_4 a,       V=bR_4.
rho(s)=x^2,                  rho(t)=x^3 in R_4.
```

Use `rho` for both complementary actions and define pairings by

```text
(ra)(bu)=x^2ru in R_6,
(br)(ua)=psi(ru),
psi(c_0+c_1x+c_2x^2+c_3x^3)=c_0s+c_1t+c_3st.
```

They define a Morita context. To check bilinearity of `psi`, it suffices
to check the generators `s,t`: `psi(x^2r)=s psi(r)` and
`psi(x^3r)=t psi(r)`. The Morita identities then follow from
`rho(psi(r))=x^2r` in `R_4`. The resulting split basic algebra has
dimension `6+4+4+4=18` and quiver presentation, in traversal order,

```text
x:p->p,       a:p->q,       b:q->p,
x^2-ab=0,                  b x^2 a=0.                      (7)
```

Indeed, these relations give `x^4a=0`, `bx^4=0`, and `x^6=0`.
Paths reduce to `x^i` for `0<=i<=5`, `x^ia` and `bx^i` for `0<=i<=3`,
and `e_q,ba,bxa,bx^3a`. These eighteen elements map to the displayed
Morita-context basis, proving the presentation. In its complementary
corner `s=ba`, `t=bxa`, and `st=bx^3a` is nonzero. The action kernel
on either bridge is exactly `k st`.

Take the right `Gamma`-module `Y=Gamma/(s)`. Since
`ann_Gamma(s)=sGamma`, it has an infinite minimal one-periodic resolution

```text
... -> Gamma --s--> Gamma --s--> Gamma -> Y -> 0.             (8)
```

On tensoring with `V`, every differential becomes multiplication by
`x^2` on `R_4`. Its kernel and image both equal `x^2R_4`. Consequently

```text
pd_(Gamma^op)(Y)=infinity,
Tor_i^Gamma(Y,V)=0                           for every i>0.  (9)
```

Moreover `V` is not projective over `Gamma`: a projective module of
dimension four over this four-dimensional local algebra would be free of
rank one and faithful. Thus neither branch of the proof's dichotomy holds.

This is not a counterexample to the Extension Conjecture. In fact the
marked right simple for (7) is three-periodic. Write `P=pA`, `Q=qA`.
Its first two minimal differentials are

```text
d_1:P direct-sum Q -> P,       (r,u) |-> xr+au,
d_2:P -> P direct-sum Q,       r |-> (xr,-br).
```

To see exactness, put `g=(x,-b)`. At endpoint `p`, every element of
`ker(d_1)` is in `gR`. At endpoint `q`, a basis of the kernel is given
by `g a`, `g(xa)`, `g(x^2a)`, and `g(x^3a)`. The last vector is
`(0,-st)`, so it includes the otherwise invisible action-kernel term.
Thus `ker(d_1)=gA`. The `p`-component of `ker(d_2)` is `k x^5`;
its `q`-component is zero, since the only possible vector is `x^3a`
and `b x^3a=st!=0`. It follows that

```text
Omega_A^3(S_p)=k x^5 ~= S_p.
```

The self-Ext dimensions are therefore one in every nonnegative degree.
The module `Y` in (9) satisfies only the Tor condition from a hypothetical
final tail; it does not supply the required ancestry in the marked
simple's resolution.

The [verification manifest](../../../results/extension-conjecture-proof/faithful-cyclic-bridge-boundary.md)
records exact QPA checks over `Q`, `GF(2)`, and `GF(5)`. The infinite
Tor vanishing follows from the periodic certificate (8), not from a
finite window. The displayed algebraic arguments establish the examples
and their properties over every field.

## Canonical implications

- Add the uniform infinite-return theorem as Claim 88. It proves the
  Extension Conjecture in the faithful cyclic-bridge class and for the
  entire sharp shortened-bridge family, without restricting second
  self-Ext or the hypothetical last degree.
- Claims 86 and 87 remain useful: they require no faithful complementary
  action and prove specific finite-degree bounds outside this theorem.
- For nonfaithful actions, even a one-dimensional action kernel can
  destroy the projective-or-Tor-detecting dichotomy. A general extension
  of this argument must use more of the marked simple's finite prefix,
  or supply a different obstruction to a permanent escape.
- The full Extension Conjecture remains open. This theorem does not
  settle all cyclic bridges, all univariate marked corners, or the
  noncyclic and multiple-loop cases.
