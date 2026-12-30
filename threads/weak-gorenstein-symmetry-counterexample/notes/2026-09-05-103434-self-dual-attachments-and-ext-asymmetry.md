# Self-dual attachments do not turn commutative Ext asymmetry into weak Gorenstein asymmetry

Date: 2026-09-05T10:34:34+09:00
Agent: Codex
Status: proved/agent; the Jorgensen--Sega Tate-Ext example is proved/literature

## Statement

Let `C` be a finite-dimensional commutative self-injective `k`-algebra
and let `N` be a finite-dimensional `C`-module with `DN` isomorphic to
`N` as a `C`-module, where `D=Hom_k(-,k)`. Then

```
A=[[k,N],[0,C]] is left weakly Gorenstein
  iff A is right weakly Gorenstein.
```

No ultimate-closure hypothesis is made. This closes a second natural
route through a self-injective core, including the direct use of the
Jorgensen--Sega example of asymmetric eventual Ext vanishing.

## Two complete-resolution criteria

Every finite `C`-module is Gorenstein-projective. For a finite left
`C`-module `W`, let `F(W)=(N tensor_C W,W,id)`; for a right module
`L`, let `J(L)=(0,L,0)`. Commutativity identifies the left and right
`C`-module conventions when comparing the resulting conditions.

The corrected coextension calculation gives

```
F(W) is semi-Gorenstein-projective iff Ext_C^{>0}(W,DN)=0;
J(L) is semi-Gorenstein-projective iff Ext_C^{>0}(L,N)=0.
```

The corresponding complete-resolution criteria are

```
F(W) is Gorenstein-projective iff TateExt_C^i(W,DN)=0 for all i in Z;
J(L) is Gorenstein-projective iff TateExt_C^i(L,N)=0 for all i in Z.
```

For the first sufficiency, tensor a complete `C`-projective resolution
of `W` by `N`. The Tate-Ext vanishing is precisely the dual of the
required tensor exactness. Its induced complex consists of projective
`A`-modules and is totally acyclic by adjunction against `Ae_2` and
the vanishing of maps from induced projectives to `Ae_1`.

For the first necessity, take a projective coresolution of the
Gorenstein-projective module `F(W)` whose successive cokernels are
Gorenstein-projective. Restriction to the `C`-component is exact and
takes `A`-projectives to `C`-projectives. Its successive cokernels are
therefore stably the successive negative syzygies of `W`, since `C`
is self-injective. Each cokernel's `C`-component has positive Ext
vanishing against `DN`, by the semi-Gorenstein-projective
classification. Dimension shifting along the complete resolution of
`W` now gives all integer Tate-Ext degrees.

For the second sufficiency, apply the exact embedding `J` to a
complete `C`-projective resolution of `L`. Hom against `e_2A` is
exact because `C` is self-injective; Hom against `e_1A` is exact by
the Tate-Ext hypothesis. For necessity, remove projective summands
from `L` and use a minimal complete projective resolution of `J(L)`
over `A`. At the first vertex every differential in a minimal
complex is zero: the corner algebra there is `k`, and all radical
maps between projectives have zero first-vertex component. Exactness
there forces every projective term to have first-vertex component
zero, so the terms are all of the form `J(P)` for `C`-projectives
`P`. Restriction is a complete resolution of `L`, and Hom against
`e_1A` gives the necessary Tate-Ext vanishing. Projective summands
of `L` contribute no Tate Ext and cause no change to the conclusion.

## Comparing the two sides

Define the following property of a finite `C`-module `V`:

```
For every finite C-module Z,
Ext_C^{>0}(Z,V)=0 implies TateExt_C^i(Z,V)=0 for all i in Z.
```

The left semi-Gorenstein-projective classification and the first
complete-resolution criterion say that `A` is left weakly Gorenstein
exactly when `DN` has this property.

The right side is equivalent to the same property for `N`.
Necessity follows by testing the modules `J(L)`. For sufficiency,
every semi-Gorenstein-projective right `A`-module `Y` has first syzygy
`J(L)`, with `Ext_C^{>0}(L,N)=0`. The property makes `J(L)`
Gorenstein-projective; since `Y` is semi-Gorenstein-projective it too
is Gorenstein-projective. The last implication follows from the
projective pushout argument in the
[attachment-obstruction note](2026-09-05-101746-ultimately-closed-attachment-obstruction.md).

Since `DN` is isomorphic to `N`, the two properties agree. This proves
the theorem.

## The Jorgensen--Sega candidate fails on both sides

The relevant source is David A. Jorgensen and Liana M. Sega,
*Asymmetric complete resolutions and vanishing of Ext over Gorenstein
rings*, arXiv:math/0510644v1. Its field `k` has an element `alpha` of
infinite multiplicative order (source lines 469--473). Its commutative
self-injective algebra `R` has Hilbert series `1+6t+6t^2+t^3`, hence
dimension fourteen (lines 478--507).

The theorem at source lines 830--841 supplies modules

```
M=coker(d_0^*),
N=R/(t,u,v-x,y-x,z-x),
```

with positive Tate Ext from `M` to `N` zero and negative Tate Ext
nonzero. The proof at lines 906--928 identifies `N` with
`k[x]/(x^2)`. In particular `DN` is isomorphic to `N` as an
`R`-module: the coefficient-of-`x` functional gives a nondegenerate
associative pairing on this quotient.

Thus the seventeen-dimensional algebra `[[k,N],[0,R]]` fails weak
Gorensteinness on both sides. The left module `F(M)` and the right
module `J(M)` are semi-Gorenstein-projective but not Gorenstein-
projective, by the two criteria above. The source's asymmetric
Ext-vanishing example does not separate the two weak Gorenstein
properties after this attachment.

The socle test from the preceding note also does not apply to this
`N`: it has socle dimension one and total dimension two, exactly at
the equality boundary of that sufficient condition.

## Canonical implications

- Self-dual attachments to commutative self-injective cores satisfy
  weak Gorenstein symmetry, without an ultimate-closure assumption.
- The direct Jorgensen--Sega attachment is closed: both sides fail.
- A future use of commutative self-injective cores must distinguish
  the positive-to-all-degree Tate-Ext properties of `N` and `DN`.
  Asymmetric Ext vanishing between a single pair of modules does
  not by itself certify this distinction.
