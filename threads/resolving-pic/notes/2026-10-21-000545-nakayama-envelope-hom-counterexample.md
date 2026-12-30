# Minimal special envelopes need not have Hom-orthogonal cokernels

Date: 2026-10-21T00:05:45+09:00
Agent: /root/ar_boundary; integrated by /root
Status: refuted for automatic envelope Hom vanishing, by a proved/agent
symbolic witness. Not independently audited or owner-checked. No computation
or QPA operation was used.

## Scope

There is a complete hereditary cotorsion pair `(C,V)` in finite modules over a
split Nakayama algebra, with an outside simple `S` and minimal special
`V`-envelope

```text
0 → S → M → Q → 0
```

such that `Hom_A(Q,M) ≠ 0`. Thus minimality of these envelopes does not imply
the vanishing `Hom_A(Q_l,M_j)=0` in the
[finite ascent criterion](2026-10-21-000133-finite-hom-criterion-for-periodic-ascent.md), even for `l=j`. The example does not
refute resolving PIC or goodness ascent. It does not refute the separate
vanishing involving inside simples.

## Algebra and modules

Let `k` be any field. Take the quiver

```text
1 --a→ 2 --b→ 1
```

and `A=kQ/(bab)`. Use left modules, with paths composed right-to-left; thus
`bab` is the length-three path starting at vertex 2. A word such as `121`
denotes the uniserial module with these composition factors from top to
socle. Write

```text
S1 = 1,     S2 = 2,     U = 12,     L = 21,     W = 121,
P1 = 1212,  P2 = 212.
```

Here `P_i=Ae_i`. Both projectives are uniserial, so this is the Nakayama
algebra with Kupisch series `(4,3)`. Its indecomposable modules are precisely
the seven nonzero uniserial quotients of `P1` and `P2` displayed above.
The indecomposable injectives are `I1=W` and `I2=P1`.

Set

```text
C = add(P1 ⊕ P2 ⊕ U ⊕ S2),
V = add(P1 ⊕ W ⊕ S2).
```

We prove explicitly that these form a complete hereditary cotorsion pair.

## Orthogonality and heredity

The kernels of the projective covers give

```text
ΩS1 = P2,   ΩS2 = U,   ΩU = U,
ΩL = S2,    ΩW = S2,   ΩP1 = ΩP2 = 0.
```

Applying `Hom_A(-,S2)` to these projective-cover sequences gives:

| `X` | `S1` | `S2` | `U` | `L` | `W` | `P1` | `P2` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `dim_k Ext¹_A(X,S2)` | 1 | 0 | 0 | 1 | 1 | 0 | 0 |

For clarity, the nonzero cases follow as follows. For `S1`, the space
`Hom_A(P2,S2)` is one-dimensional and `Hom_A(P1,S2)=0`. For `L`, the
restriction of every map `P2→S2` to `ΩL=soc P2` is zero. For `W`, its
syzygy is `S2` and `Hom_A(P1,S2)=0`. The zero entries for `S2` and `U`
follow from `Hom_A(U,S2)=0`.

Since `W` and `P1` are injective, this table shows
`C = {X : Ext¹_A(X,V')=0 for every V'∈V}`.

For the opposite orthogonality, use the exact sequence

```text
0 → U = rad²P1 → P1 → U → 0.
```

A homomorphism `U→N` is determined by the image of its top generator at
vertex 1, which must be annihilated by `ba`. Restriction of a homomorphism
`P1→N` to `rad²P1` corresponds to applying `ba` to the image of the top
generator of `P1`. Therefore:

| `N` | `S1` | `S2` | `U` | `L` | `W` | `P1` | `P2` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `dim_k Hom_A(U,N)` | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| dimension of the restriction image from `Hom_A(P1,N)` | 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| `dim_k Ext¹_A(U,N)` | 1 | 0 | 1 | 1 | 0 | 0 | 1 |

The survivors of the last row are exactly `S2,W,P1`. They also satisfy
`Ext¹_A(S2,N)=0`: the latter two are injective, and the first table gives
the assertion for `S2`. As `P1,P2` are projective, this proves
`V = {N : Ext¹_A(C',N)=0 for every C'∈C}`.

The displayed syzygies show that `C` is closed under syzygies.
Dimension shifting now gives `Ext^n_A(C,V)=0` for every `n>0`.
Consequently this cotorsion pair is hereditary. In particular, the
orthogonality description and the higher vanishing show that `C` is
resolving.

## Completeness without an approximation theorem

Every module in `V` has its identity special `V`-preenvelope. For the four
remaining indecomposables, special `V`-preenvelopes are:

```text
S1 → W,         the socle inclusion,                cokernel U;
U  → P1,        the inclusion rad²P1 ⊆ P1,          cokernel U;
L  → W ⊕ S2,    (rad W inclusion, top quotient),    cokernel U;
P2 → P1 ⊕ S2,   (rad P1 inclusion, top quotient),   cokernel U.
```

The two last maps are monomorphisms because their first components are
monomorphisms. To check their cokernels directly, use basis elements along
the uniserial chains. For `L→W⊕S2`, the relation in the quotient identifies
the middle basis vector of `W` with the negative of the added `S2` basis
vector and kills `soc W`; the resulting module is `12`. For
`P2→P1⊕S2`, the quotient kills the last two chain vectors of `P1` and
identifies its second chain vector with the negative of the added `S2`
basis vector, again leaving `12`. These statements also hold in
characteristic two.

All four middle terms belong to `V`, and all four cokernels belong to `C`.
Applying `Hom_A(-,V')`, for `V'∈V`, shows that each displayed monomorphism
is a left `V`-approximation. Taking direct sums provides such a special
preenvelope for every finite module.

For completeness on the other side, start with a projective presentation
`0→ΩN→P→N→0`, and take one of these special preenvelopes
`0→ΩN→V_N→C_N→0`. Its pushout along `ΩN→P` gives exact sequences

```text
0 → V_N → E_N → N → 0,
0 → P   → E_N → C_N → 0.
```

The second sequence places `E_N` in the extension-closed class `C`.
The first is therefore a special `C`-precover, as its kernel belongs to
`V`. Thus the pair is complete in finite modules.

Its core is

```text
C ∩ V = add T,      T = P1 ⊕ S2.
```

This is also a classical 1-cotilting example: `P1` is projective-injective,
the injective resolution `0→S2→P1→W→0` gives `id_A S2≤1`, and the same
sequence supplies an `add T`-resolution of the nontrivial injective
summand `W` of `DA`. Self-orthogonality follows from the tables.

## The offending minimal envelope

The only simple outside `C` is `S1`. Its special `V`-envelope is

```text
0 → S1 --e→ W --q→ U → 0,
```

where `e` is the socle inclusion. It is special because `W∈V` and `U∈C`.
The orthogonality above shows that it is a left `V`-approximation.

Write the chain basis of `W` as `x,y,z`, with `x,z` at vertex 1 and `y`
at vertex 2, and actions

```text
a x = y,     b y = z,     a z = 0.
```

Every endomorphism of `W` has the form

```text
f(x) = αx + βz,     f(y) = αy,     f(z) = αz.
```

Thus

```text
End_A(W) = k·id_W ⊕ k·ε ≅ k[ε]/(ε²),
```

where `ε(x)=z` and `ε(y)=ε(z)=0`.
If `fe=e`, then `α=1`, so `f=id_W+βε` is invertible. This proves
left minimality and hence that `e` is a minimal special `V`-envelope.

On the other hand, `Hom_A(U,W)=k h`, where `h` is the nonzero composition

```text
U → top U = S1 → soc W ⊆ W.
```

In particular, if this envelope is indexed by the outside simple as in the
proposed criterion, then

```text
Hom_A(Q_1,M_1) = Hom_A(U,W) ≅ k ≠ 0.
```

The separate inside-simple vanishing holds in this example:
`Hom_A(S2,W)=0`, since `soc W=S1`.

## What radical nilpotence does and does not give

The composite `hq:W→W` is precisely `ε`. Endomorphisms of `W` that
annihilate `e(S1)` are exactly `kε`, and `(kε)²=0`. Thus the
minimality/radical observation in the proposed ascent argument is fully
compatible with the nonzero obstruction space `Hom_A(U,W)`.

Moreover, for every `n≥1`,

```text
Hom_A(U,W) ⊗_k ··· ⊗_k Hom_A(U,W) ≅ k
```

with `n` factors. Nilpotence of compositions consequently does not by
itself imply vanishing of these tensor words. A proposed finite correction
based on a bar-type construction needs an additional argument connecting
its actual differentials or quotients to composition nilpotence.

This last observation does not exclude other finite correction mechanisms.
In fact the pair has `|T|=2`, equal to the number of simples of `A`, so it
satisfies the PIC count. The tensor-goodness agent has separately supplied
an ascent argument for this example using the short special `C`-precover
`0→S2→U→S1→0`; that construction and its generalization have
`/root/tensor_goodness` provenance and are not independently audited here.
They are preserved in the
[finite-resolution ascent criterion](2026-10-21-000133-finite-hom-criterion-for-periodic-ascent.md#stronger-criterion-using-finite-proper-c-resolutions).
