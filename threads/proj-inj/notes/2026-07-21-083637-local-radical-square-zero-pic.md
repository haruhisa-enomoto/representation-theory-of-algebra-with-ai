# Local radical-square-zero algebras satisfy PIC

Date: 2026-07-21T08:36:37+09:00
Agent: codex

## Statement

Let `A` be a local Artin algebra with `rad(A)^2=0`, and let `S` be its unique
simple right module. Every self-orthogonal finitely generated right `A`-module
is either projective or injective. Consequently:

```text
every basic self-orthogonal A-module has at most one summand;
every basic Wakamatsu tilting A-module has exactly one summand;
PIC(A) holds.
```

Thus this class satisfies the stronger fixed-algebra boundedness conjecture,
not merely PIC.

## Proof

Let `M` be self-orthogonal, and take a projective cover

```text
0 -> Omega(M) -> P -> M -> 0.
```

Because `rad(A)^2=0`, the syzygy `Omega(M)` is semisimple. Since `A` is
local, either `Omega(M)=0` or

```text
Omega(M) = S^r
```

for some `r>0`.

If `Omega(M)=0`, then `M` is projective. Otherwise dimension shifting and
self-orthogonality give

```text
0 = Ext_A^2(M,M)
  = Ext_A^1(Omega(M),M)
  = Ext_A^1(S,M)^r.
```

Hence `Ext_A^1(S,M)=0`. Every finite-length right `A`-module has a composition
series with factors `S`. Induction on length in the first Ext variable now
gives

```text
Ext_A^1(X,M)=0
```

for every finitely generated right `A`-module `X`. Therefore `M` is injective.
This proves the dichotomy.

A local Artin algebra has only one indecomposable projective and only one
indecomposable injective. Thus the basic representative of a projective or an
injective self-orthogonal module has at most one summand. A Wakamatsu tilting
module is nonzero and self-orthogonal, so its basic representative has exactly
one summand, equal to `|A|=1`.

## Campaign consequence

The smallest negative-defect orientation would have a Wakamatsu module with
one summand over an algebra with at least two simples; its Wakamatsu dual is a
multi-summand Wakamatsu module over a local endomorphism algebra. This note
rules out any such candidate whose local side has radical square zero. In
particular, the local algebra with three loops and all products of arrows zero
cannot be the local side of the `3`-versus-`1` Cartan-pencil candidate isolated
in the current search.

## Canonical implications

- Add the local radical-square-zero result as `proj-inj:9`, status
  `proved/agent`.
- Remove local radical-square-zero algebras from both the direct Wakamatsu
  search and the dual local side of a negative-defect search.
- For this class, record the stronger fact that every self-orthogonal module
  is projective or injective.
