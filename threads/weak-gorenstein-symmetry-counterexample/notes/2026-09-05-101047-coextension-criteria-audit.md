# Corrected one-point-coextension criteria

Date: 2026-09-05T10:10:47+09:00
Agent: Codex
Status: proved/agent

## Scope

This audits the construction criteria in the Claude note
[`2026-09-02-083040`](2026-09-02-083040-finite-certificate-and-triangular-criteria.md).
The finite-window argument in its sections 1--2 is correct. The
classification assertion at the end of section 3.4 and the stable-syzygy
comparison at the end of section 3.5 are false. The earlier note is retained
with its original provenance; this note supplies the corrected statements.

Let `A=[[k,N],[0,C]]`, where `C` is a finite-dimensional algebra and `N`
is a finite-dimensional right `C`-module. All unspecified modules are left
modules. Write `U=DN`, `S_1=Ae_1=(k,0,0)`, and
`F(W)=Ae_2 tensor_C W=(N tensor_C W,W,id)`.

## The finite window survives

If the cosyzygy `Sigma^n A` belongs to
`add(A direct-sum Sigma A direct-sum ... direct-sum Sigma^(n-1) A)`,
dimension shifting makes `Ext^(i+n)(M,A)` a summand of a finite sum of the
groups `Ext^(i+j)(M,A)`, `0<=j<n`, for every `i>=1`. Consequently
vanishing in degrees `1,...,n` implies vanishing in all positive degrees.

The Ringel--Zhang mho-quiver theorem then excludes an `N`-component:
a vertex at distance `n` from its sink passes the window and would have
an infinite outgoing path, contradicting that component's shape.
Thus `A` is right weakly Gorenstein. A non-torsionless left module passing
the window would still certify weak Gorenstein asymmetry.

The source checked here is Ringel--Zhang, *Gorenstein-projective and
semi-Gorenstein-projective modules*, arXiv:1808.01809v4,
`source/arxiv-source.tex`, lines 304--384 (the theorem in section 1.5 and
Remark 3). The dimension-shifting proof is independent of any triangular
construction.

## All semi-Gorenstein-projective left modules

The correct classification is

```
X is semi-Gorenstein-projective over A
  iff X is isomorphic to F(W) direct-sum S_1^c,
      Ext_C^i(W,C)=Ext_C^i(W,U)=0 for every i>=1.
```

Indeed, for `X=(V,W,f)` a calculation with projective covers gives
`Ext_A^{>0}(X,S_1)=0` exactly when `f` is injective and
`Tor_i^C(N,W)=0` for all `i>=1`. In that case a vector-space complement
to `im f` splits off `S_1^c`; the remaining minimal projective resolution
is obtained by applying `F` to the minimal projective resolution of `W`.
Adjunction against `Ae_2` identifies its positive Ext with
`Ext_C^{>0}(W,C)`. Finally, finite-dimensional duality identifies the Tor
condition with `Ext_C^{>0}(W,U)=0`.

This places no torsionlessness assumption on `W`. The previous assertion
that every such `W` is `Omega W'` for a semi-Gorenstein-projective `W'`
incorrectly inserted that assumption.

For a connected counterexample to that assertion, take `C=Lambda(2)`
over the rationals from Ringel--Zhang and `N=C_C`. Their left module
`W=M(2)` is semi-Gorenstein-projective and non-torsionless
(arXiv:1808.01809v4, source lines 395--404). Since `N` is projective,
all the required Tor groups vanish, so `F(W)` is semi-Gorenstein-projective
over `A`. Its `C`-component cannot be a syzygy, since every syzygy is
torsionless. Adding copies of `S_1` does not change that component.

For the restricted construction `W=Omega W'` with `W'` semi-Gorenstein-
projective and without projective summands, the old criteria remain valid:

```
F(Omega W') is semi-Gorenstein-projective
  iff Ext_C^i(W',U)=0 for all i>=2;
F(Omega W') is torsionless iff Ext_C^1(W',U)=0.
```

For the second assertion, `Omega W' -> P(W')` is a left
`add(C)`-approximation because `Ext_C^1(W',C)=0`. Every embedding of
`Omega W'` into a projective factors through it. Tensoring that embedding
by `N` is injective exactly when `Tor_1^C(N,W')=0`, which is dual to
the displayed Ext group. The first assertion follows from the corrected
classification and dimension shifting.

## The regular-module coresolution

Let `g: DN tensor_k N -> DC` send `xi tensor n` to the functional
`c |-> xi(nc)`. Choose a projective cover `Q -> coker g`, lift it to
`q:Q -> DC`, and put `K=ker(g,q)`. Dualizing the two indecomposable
summands of the left regular module gives

```
Omega_A D(_A A) = (0,N direct-sum K,0)
```

as right `A`-modules. For every `j>=0`, its subsequent syzygies are
`(0,Omega_C^j(N direct-sum K),0)`. This is an exact reduction, not a
comparison with syzygies of `DC`. In particular, ultimate closure of the
projective resolutions of `N` and `K` is sufficient for the finite window.

The claimed general stable isomorphism
`Omega_C^j K ~= Omega_C^(j+1)(DC)` is false. Take
`C=k[x]/(x^2)` and `N=C/(x)`. Identify `DC` with `C`, with the dual of
`1` corresponding to `x`. The evaluation map `DN tensor N -> DC` is
then the socle inclusion `k -> C`. Its cokernel is `k`; choose `Q=C`
and the identity lift `Q -> DC=C`. The kernel of

```
k direct-sum C -> C,   (a,c) |-> ax+c
```

is isomorphic to `k`. Hence `K=k` and `Omega^j K=k` for all `j>=0`,
whereas `Omega^(j+1)(DC)=0`. These cannot be stably isomorphic because
`k` is not projective. The old proof used a length-one projective
resolution of arbitrary `N`, without a projective-dimension hypothesis.
The comparison does hold when `N` itself is projective, by Schanuel's
lemma; no such assumption is made in the general construction.

## Scope of the surviving obstructions

For the restricted `F(Omega W')` construction, periodicity of `W'`, or
recurrence of `U` as a summand of a positive cosyzygy of itself, prevents
`Ext^1(W',U)!=0` together with `Ext^{>=2}(W',U)=0`.

The exclusion of a self-injective `C` requires the additional ultimate-
closure hypothesis on `N`. Over a self-injective algebra, syzygy is an
autoequivalence of the stable category. Ultimate closure of `N` therefore
forces each nonprojective indecomposable summand of `N` to be periodic:
the finite set of indecomposable syzygies is permuted by this
autoequivalence. After dualizing, each noninjective summand of `U` is
cosyzygy-periodic. Injective summands contribute no positive Ext. This
excludes the required Ext pattern. Self-injectivity alone does not exclude
such an Ext pattern for an arbitrary nonperiodic `N`.

## Canonical implications

- The finite-window and finite-witness claims remain proved/agent.
- Replace the old classification in claim 3 by the classification using
  arbitrary `W` orthogonal to `C` and `DN`.
- Retain the exact reduction to the resolutions of `N` and `K`; remove
  the false stable comparison with `DC`.
- Earlier unaudited obstruction sketches must not use either deleted
  assertion. The weak Gorenstein symmetry conjecture remains open.
