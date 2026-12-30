# Bridge hyper-Tor exposes the higher Pagoda differentials

Date: 2026-08-08T14:46:30+09:00
Agent: codex
Type: proof and differential-level obstruction

## Statement

Retain the bounded one-loop characteristic-zero setup. Put

```text
Gamma=fAf,       U=pAf,       V=fAp,
M=f rad(Aa^j/Aa^(j+1)),
T_q=Tor_q^Gamma(U,M).
```

Let `Y` be claim 24's right final tail and let

```text
0 -> Y -> D_N -> ... -> D_2 -> D_1 -> D_0 -> 0,       (1)
D_i ~= U^(b_i) direct-sum R_i
```

be its finite right bridge coresolution. Here `b_i=dim Ext_A^i(S,S)`,
`b_0=b_1=1`, and every `R_i` is right `Gamma`-projective.

The hyper-Tor spectral sequence obtained by tensoring (1) with `M` has,
in every positive vertical degree `q`, the right-hand end

```text
... -> T_q^(b_2) --[z^(d-1),0,...,0]--> T_q --z--> T_q,       (2)
```

after a scalar change of the marked degree-two basis, where
`B=A/AfA~=k[z]/(z^d)` acts naturally on every `T_q`. Consequently

```text
E_2^(0,q) ~= T_q/zT_q.                                  (3)
```

In particular, claim 16 makes `E_2^(0,q)` nonzero for infinitely many
`q`. All of these classes can disappear from the abutment only through
higher differentials arriving from later prefix columns. The first loop
and relation maps themselves never cancel them.

More quantitatively, if

```text
T_q!=0,
T_(q-1)=...=T_(q-N+1)=0,
```

then the class in (3) survives to `E_infinity` and gives nonzero
`Tor^Gamma(Y,M)` in the corresponding total degree. Hence either
`Tor_i^Gamma(Y,M)!=0` infinitely often, or the infinite bridge-Tor support
`{q:T_q!=0}` is eventually syndetic with gaps at most `N-1`.

## Construction of the spectral sequence

Place `D_i` in horizontal homological degree `i`. The unaugmented complex

```text
D_N -> ... -> D_0
```

has its sole homology `Y` in degree `N`. Resolve its terms over `Gamma` and
tensor the resulting bounded double complex with `M`. Filtering by the
horizontal degree gives a strongly convergent hyper-Tor spectral sequence
whose positive vertical rows are

```text
E_1^(i,q)=Tor_q^Gamma(D_i,M)
          ~=T_q^(b_i)                         (q>0),     (4)
```

because the `R_i` are projective. The abutment is the appropriately shifted
`Tor_*^Gamma(Y,M)`.

## The first two row maps

The sequence (1) is obtained by restricting the minimal projective
resolution of `D(S)` over `A^op`. Its marked degree-one block is the
original loop. On positive Tor it therefore induces multiplication by the
class `z` of the loop on the left `B`-module `T_q`.

For the next marked block, base change to the one-vertex quotient gives the
standard local relation map

```text
B^(b_2) -> B,             image=(z^(d-1)).
```

Every component of an ambient relation that factors through `f` induces a
map `U->U` factoring through a projective right `Gamma`-module: an element
of `pAfAp` is a sum of products `uv`, with `u in U`, `v in V`, and

```text
U -> Gamma -> U,             x |-> vx |-> u(vx).
```

Such a map acts trivially on positive Tor. The remaining pure-loop entries
are scalar multiples of `z^(d-1)`; a scalar basis change gives (2).
Equation (3) follows.

Since `T_q` is a nonzero finite module over the local algebra `B`, Nakayama's
lemma gives `T_q/zT_q!=0`. Thus every nonzero positive bridge-Tor group
creates a nonzero right-edge class on the second page.

## The only remaining cancellations

There is no outgoing higher differential from horizontal column zero. A
class in `E_r^(0,q)` can only be hit from column `r`, and the width of (1)
is `N`. In homological indexing its possible source has vertical degree
`q-r+1`. Therefore the displayed gap condition removes every possible
source for `2<=r<=N`, proving survival.

The exact four-term Pagoda pattern explains why (3) alone is not a
contradiction. When bridge Tor occurs densely, higher operations from the
later prefix columns can successively hit the right-edge top classes. These
are precisely the higher polynomial-relation operations which ordinary
Euler characteristic, `K_0`, and the first `z,z^(d-1)` matrix-factorization
window forget.

## Canonical implications

- Claim 16's infinite bridge Tor is already visible on infinitely many
  nonzero second-page edge terms.
- Cancellation by the loop or its first pure relation is impossible; only
  higher prefix differentials can absorb those terms.
- A sparse infinite bridge-Tor tail automatically propagates to
  `Tor^Gamma(Y,M)`. The unresolved worst case has dense Tor support and an
  infinite ladder of genuine higher Pagoda cancellations.
