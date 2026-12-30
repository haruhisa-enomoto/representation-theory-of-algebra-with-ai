# Opposite tails give a mutually Tor-independent infinite-pd pair

Date: 2026-08-08T14:24:26+09:00
Agent: codex
Type: proof and two-sided Artinian reduction

## Statement

Let `A` be a finite-dimensional split basic algebra, let `S` be the simple
left module at a primitive idempotent `p`, and suppose

```text
Ext_A^1(S,S)!=0,
b_i=dim_k Ext_A^i(S,S),
N=max{i:b_i!=0}<infinity.
```

Put

```text
f=1-p,      Gamma=fAf,      U=pAf,      V=fAp.
```

Let `X` be claim 6's final left `Gamma`-tail. Apply the same construction
to the left `A^op`-simple `D(S)` and regard its final left
`Gamma^op`-tail as a right `Gamma`-module `Y`. Then

```text
pd_Gamma(X)=infinity,
pd_(Gamma^op)(Y)=infinity,

Tor_i^Gamma(U,X)=0,
Tor_i^Gamma(Y,V)=0,
Tor_i^Gamma(Y,X)=0                         for every i>0.       (1)
```

Moreover there are finite exact bridge coresolutions

```text
0 -> X -> C_N -> ... -> C_0 -> 0,
C_i ~= V^(b_i) direct-sum Q_i,

0 -> Y -> D_N -> ... -> D_0 -> 0,
D_i ~= U^(b_i) direct-sum R_i,              (2)
```

where `Q_i` is left `Gamma`-projective and `R_i` is right
`Gamma`-projective. In particular, a bounded loop forces a
Tor-independent right/left pair in which both modules have infinite
projective dimension, and both are tied to the same finite self-Ext prefix.

## Proof

Claim 6 applied to `A,S` gives `X`, its infinite projective dimension, and
the first vanishing in (1). Exact restriction of the finite prefix of the
minimal `A`-projective resolution gives the first sequence in (2): the
multiplicity of `Ap` in degree `i` is `b_i`, and its restriction is `V`.

The duality `D=Hom_k(-,k)` identifies

```text
Ext_(A^op)^i(D(S),D(S)) ~= Ext_A^i(S,S).
```

Hence the opposite construction has the same last degree `N` and the same
multiplicities `b_i`. Under the equivalence between left `Gamma^op`-modules
and right `Gamma`-modules, the two opposite bridge modules translate as

```text
p A^op f  <-> V,        f A^op p <-> U.
```

Opposite claim 6 therefore gives `pd_(Gamma^op)(Y)=infinity` and
`Tor_i^Gamma(Y,V)=0`; opposite restriction gives the second sequence in
(2).

Every module `D_i` is `X`-acyclic for positive Tor: its nonprojective
summands are copies of `U`, and claim 6 gives
`Tor_>0^Gamma(U,X)=0`. Break the second exact sequence in (2) into short
exact sequences, starting at its right end. The long exact Tor sequences
show inductively that every successive kernel is `X`-acyclic. The final
kernel is `Y`, proving

```text
Tor_i^Gamma(Y,X)=0                         for every i>0.
```

Equivalently, finite-dimensional tensor--Hom duality gives the symmetric
orthogonality statements

```text
Ext_Gamma^i(X,DY)=0,
Ext_(Gamma^op)^i(Y,DX)=0                   for every i>0.
```

## Boundary exposed

Ordinary Tor-independence of two distinct infinite-projective-dimension
modules is not contradictory over a general Artin algebra. The familiar
rigidity theorems require additional hypotheses such as commutativity,
complete-intersection or Gorenstein structure, or self-Tor vanishing; none
is forced for the corner `Gamma`.

The new content is the simultaneous finite bridge presentation (2). It
reduces differential-level transport to one exact question. Claim 16's
terminal quotient `M` has `Tor_i^Gamma(U,M)!=0` in infinitely many degrees,
whereas every `U`-term in the right-hand coresolution (2) is acyclic against
`X`. A contradiction would follow from a theorem forcing the actual
prefix differentials in (2) to transport a nonzero part of that infinite
Tor tail. Additive transport cannot do so because the one-loop
characteristic-zero coefficient `sum(-1)^i b_i` is zero by claim 2.

## Canonical implications

- A hypothetical bounded loop yields a two-sided Artinian rigidity packet,
  not only the one-sided Ext bifurcation of claim 21.
- Both final tails have infinite projective dimension but their derived
  tensor product is concentrated in degree zero.
- Any closing theorem must use the bridge coresolutions or the actual
  polynomial-relation differentials; Tor-independence by itself is an
  insufficient invariant.
