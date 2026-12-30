# The one-loop corner defect has infinite Tor amplitude

Date: 2026-08-08T10:23:08+09:00
Agent: codex
Type: proof and reduction

## Statement

Assume the one-loop setup of claim 15 and suppose, toward a bounded
Extension pattern, that

```text
Ext_A^n(S,S)=0                    for all n>>0.
```

Put

```text
Gamma=fAf,
R=rad(Aa^j/Aa^(j+1)),
M=fR.
```

Then

```text
Tor_i^Gamma(pAf,M)!=0
```

for infinitely many positive integers `i`.

More precisely, the ordinary multiplication kernel

```text
D=ker(Af tensor_Gamma M -> R)
```

and every higher bridge-Tor module

```text
T_i=Tor_i^Gamma(pAf,M)                 (i>0)
```

are naturally `B=A/AfA`-modules. Each individual `D` and `T_i` is therefore
eventually marked-orthogonal under the bounded-self-Ext hypothesis. The
nonperfect defect from claim 15 can only survive because infinitely many of
the `T_i` are nonzero.

## The defect modules are supported at the marked vertex

Claim 15 gives a surjective multiplication map

```text
mu:Af tensor_Gamma M ->> R.
```

Applying the exact idempotent functor `f(-)` identifies `f mu` with

```text
Gamma tensor_Gamma M -> M,
```

which is the identity. Hence `fD=0`. Since `D` is an `A`-submodule, this
also gives `AfA D=0`: for `d in D`,

```text
(a f a')d=a f(a'd)=0
```

because `a'd` still lies in `D`. Thus `D` is a `B`-module.

For positive Tor degrees, decompose the right `Gamma`-module

```text
Af=fAf direct-sum pAf=Gamma direct-sum pAf.
```

It follows that

```text
Tor_i^Gamma(Af,M)=Tor_i^Gamma(pAf,M)=T_i       (i>0).
```

The left action of `f` on this Tor group is the Tor group of the summand
`fAf=Gamma`, and hence vanishes in positive degree. The same submodule
argument as above shows `AfA T_i=0`. Thus every `T_i` is a finite
`B`-module.

## Finite Tor amplitude would make the defect perfect

Let

```text
epsilon:Af tensor_Gamma^L M -> R
```

be the derived induction counit and let `Z` be its cone. Apart from shifts,
the homology modules of `Z` are precisely the ordinary kernel `D` and the
higher modules `T_i`. Claim 15 says

```text
B tensor_A^L Z
```

is nonperfect.

Suppose only finitely many `T_i` were nonzero. Then `Z` would have bounded
finite-dimensional homology, all of whose terms are finite `B`-modules. A
finite `B`-module has a finite composition series with factors `S`. Since
self-Ext of `S` is eventually zero, composition-series induction gives

```text
Ext_A^n(L,S)=0                  for n>>0
```

for every finite `B`-module `L`. By claim 14,
`B tensor_A^L L` is perfect over `B`.

The finite Postnikov filtration of `Z` would then express
`B tensor_A^L Z` as an iterated extension of perfect complexes, making it
perfect. This contradicts claim 15. Therefore infinitely many `T_i` are
nonzero.

## Boundary exposed

The remaining one-loop obstruction is no longer a single exceptional
multiplication kernel or a finite list of bad Tor groups. A bounded
counterexample forces the outgoing bridge `pAf` to see the terminal radical
through infinitely many corner-Tor degrees:

```text
Tor_i^(fAf)(pAf,fR)!=0          infinitely often.
```

This is complementary to claim 6, where the actual tail after the last
marked self-return is Tor-orthogonal to the same outgoing bridge in every
positive degree. A final proof would have to connect the Tor-infinite
terminal radical to that Tor-orthogonal final syzygy through the fixed
comparison `W->S`; the two conditions apply to different corner modules and
do not yet contradict one another.

The two modules nevertheless live on the same incoming bridge. Claim 13
gives

```text
R=rad(W)=rad(A)p/(Aa+L_j),
L_j={x in Ap:x a^j=0}.
```

Since `f rad(A)p=fAp`, restriction yields the explicit quotient

```text
M=fR ~= fAp/(fAa+fL_j).                                (1)
```

On the other hand, claim 6 embeds the final-tail module `X`, up to a
projective summand, into finitely many copies of `fAp`, and

```text
Tor_i^Gamma(pAf,X)=0                         for every i>0.
```

Thus a bounded one-loop pattern forces the same finite incoming bridge
`fAp` to contain both sides of a sharp bifurcation:

```text
a distinguished quotient M with bridge Tor in infinitely many degrees,
a distinguished infinite-pd submodule X with no positive bridge Tor.
```

Claim 8 shows that such exact-induction behavior is not excluded for an
arbitrary submodule. The additional unresolved input is that (1) comes from
the terminal loop-power annihilator while `X` comes from the actual last
marked syzygy of the same simple.

## Canonical implications

- A bounded one-loop pattern requires infinite, not finite, derived
  branching over the complementary corner.
- Every individual higher bridge-Tor module is supported entirely at the
  marked vertex; infinite amplitude is the only way their aggregate defect
  evades bounded self-Ext.
- The live comparison is between the Tor-infinite corner module `fR` and the
  Tor-orthogonal final-tail module from claim 6.
- Both are selected from the incoming bridge `fAp`: the first is the
  explicit loop-annihilator quotient (1), while the second embeds in copies
  of that bridge.
