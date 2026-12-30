# The full bridge Tor tail carries two forced Pagoda ladders

Date: 2026-08-08T15:03:55+09:00
Agent: codex
Type: proof and two-sided differential obstruction

## Statement

Retain the bounded one-loop characteristic-zero setup. Thus `A` is a
finite-dimensional basic algebra, `p` is the marked primitive idempotent,
`f=1-p`, and

```text
Gamma=fAf,       U=pAf,       V=fAp,
B=A/AfA ~= k[z]/(z^d).
```

Let `Q=A /^L AfA`, and put

```text
T_q=Tor_q^Gamma(U,V)                         (q>0).
```

Then `T_q!=0` for infinitely many `q`. Each `T_q` is naturally a finite
`B`-bimodule. Moreover the two finite bridge coresolutions of the final
tails `X` and `Y` from claim 24 produce bounded hyper-Tor spectral sequences
whose positive vertical rows end respectively in

```text
... -> T_q^(b_2) --[z_l^(d-1),0,...]--> T_q --z_l--> T_q,       (L)

... -> T_q^(b_2) --[z_r^(d-1),0,...]--> T_q --z_r--> T_q.       (R)
```

Here `b_i=dim Ext_A^i(S,S)`, `z_l` and `z_r` denote the left and right
actions of `z`, and a scalar change of the marked degree-two basis is
understood. The first spectral sequence abuts, up to the fixed horizontal
shift, to `Tor_*^Gamma(Y,V)`; the second abuts to
`Tor_*^Gamma(U,X)`. Both abutments vanish in positive degrees.

Consequently the second-page edge terms

```text
T_q/z_l T_q,             T_q/T_q z_r
```

are nonzero whenever `T_q` is nonzero, but every sufficiently high one must
be hit by a higher differential from a later prefix column. Hence higher
prefix differentials are nonzero in infinitely many bidegrees on both
sides. In particular, if `N=max{i:b_i!=0}`, the infinite support

```text
{q>0:T_q!=0}
```

is eventually syndetic, with gaps at most `N-1`.

Finite-dimensional duality gives the equivalent two-sided Ext packet

```text
Ext_Gamma^q(V,D(U))!=0                 for infinitely many q,
Ext_Gamma^q(X,D(U))=0                  for every q>0,

Ext_(Gamma^op)^q(U,D(V))!=0            for infinitely many q,
Ext_(Gamma^op)^q(Y,D(V))=0             for every q>0.
```

Thus the infinite test module in claim 21 may be taken to be the full
incoming bridge `V`, and the same intrinsic bridge-Tor tail is forced to
undergo Pagoda cancellation from both directions.

## The negative derived quotient is the bridge-Tor tail

Booth proves that for an ordinary algebra and an idempotent `e`, with
`R=eAe`, the derived quotient fits into the exact triangle of bimodules

```text
Ae tensor_R^L eA -> A -> A /^L AeA -> .                 (1)
```

For `e=f`, taking the `p`-`p` corner of (1) gives

```text
U tensor_Gamma^L V -> pAp -> Q -> .                     (2)
```

The last term really is all of `Q`: the image of `f` is null-homotopic in
the derived quotient and the complementary idempotent `p` is its unit in
cohomology. More concretely,

```text
Af=U direct-sum Gamma,          fA=V direct-sum Gamma
```

as right and left `Gamma`-modules. All positive Tor summands involving a
copy of `Gamma` vanish, while in degree zero the three non-`U tensor V`
summands map isomorphically to the corresponding off-corner pieces of `A`.
Thus Booth's explicit cohomology calculation applied directly to `e=f`
gives

```text
H^(-1)(Q)=ker(U tensor_Gamma V -> pAp),
H^(-n)(Q)~=Tor_(n-1)^Gamma(U,V)             for n>=2.    (3)
```

The exact triangle and the calculation are in Booth, *Noncommutative
deformation theory, the derived quotient, and DG singularity categories*,
arXiv:1810.10060v3, `dqdefm.tex` lines 800--818.

Claim 23 proves that `Q` is locally finite but nonproper, so its negative
cohomology is nonzero in infinitely many degrees. Equation (3) therefore
proves that `T_q` is nonzero infinitely often.

## The quotient actions on positive Tor

The natural `pAp`-bimodule structure on `T_q` factors through
`B=pAp/pAfAp` on both sides when `q>0`. Indeed, if `uv in pAfAp`, with
`u in U` and `v in V`, its left action on the right `Gamma`-module `U`
factors as

```text
U -> Gamma -> U,              x |-> vx |-> u(vx),
```

and its right action on the left `Gamma`-module `V` factors as

```text
V -> Gamma -> V,              y |-> yu |-> (yu)v.
```

Both factorizations pass through a projective `Gamma`-module and therefore
act trivially on positive Tor. This proves the asserted `B`-bimodule
structure.

## The two spectral sequences

Claim 24 supplies exact sequences

```text
0 -> Y -> D_N -> ... -> D_0 -> 0,
D_i ~= U^(b_i) direct-sum (right-Gamma-projective),

0 -> X -> C_N -> ... -> C_0 -> 0,
C_i ~= V^(b_i) direct-sum (left-Gamma-projective).       (4)
```

Tensor the first unaugmented complex derivedly with `V`. In positive
vertical degree its first page is `T_q^(b_i)`. The marked loop and first
marked relation act on the left, and the projective-factorization argument
from claim 25 removes all excursion components. This gives row end (L).
The second-page column-zero term is `T_q/z_lT_q`.

Likewise tensor the second unaugmented complex on the left with `U`. Its
positive rows have the same groups `T_q^(b_i)`, now with the right loop
action, and end as in (R). Its second-page column-zero term is
`T_q/T_qz_r`.

Because `B` is local and the two actions are unital, Nakayama's lemma says
that both edge quotients are nonzero for every nonzero `T_q`. Claim 24 gives

```text
Tor_>0^Gamma(Y,V)=Tor_>0^Gamma(U,X)=0.                  (5)
```

For all sufficiently high `q`, (5) forces each edge class to be hit by a
higher differential. A source in horizontal column `r`, where
`2<=r<=N`, has vertical degree `q-r+1`. Thus a nonzero `T_q` preceded by
`N-1` zero groups would survive, contradicting (5). This proves the gap
bound and the infinitely many nonzero differential components on each
side.

Finally, for finite-dimensional modules, tensor--Hom duality gives

```text
D Tor_q^Gamma(R,L) ~= Ext_Gamma^q(L,D(R))
                    ~= Ext_(Gamma^op)^q(R,D(L)).
```

Applying this to `(U,V)`, `(U,X)`, and `(Y,V)` yields the displayed Ext
packet.

## Boundary exposed

This removes the sparse-support alternative in claim 25 and makes the
obstruction intrinsic: it is the entire negative cohomology of the derived
quotient, not a selected terminal quotient. It also shows that a bounded
counterexample must realize simultaneous left and right infinite ladders on
finite `B`-bimodules.

There is not yet a contradiction. Nilpotence of `z_l` and `z_r` makes every
individual edge quotient nonzero, but the later prefix columns may carry
nonzero higher operations in every sufficiently high vertical degree.
Ordinary finite-dimensional duality merely restates those operations as the
two Ext bifurcations above; it does not make Ext-orthogonality
subquotient-closed. The missing theorem must prevent this *two-sided* dense
higher-operation ladder for bridge bimodules coming from an ordinary
finite-dimensional Morita context.

## Canonical implications

- The derived quotient's nonproper negative tail is exactly the positive
  bridge-Tor tail `Tor_*^Gamma(pAf,fAp)`, apart from degree `-1`.
- Claim 25's sparse alternative cannot occur for the full bridge: both
  opposite final-tail vanishings force eventual density and infinitely many
  higher cancellations.
- The finite Ext test from claim 21 strengthens from the terminal quotient
  to the full bridge `V`, with a symmetric right-module version.
