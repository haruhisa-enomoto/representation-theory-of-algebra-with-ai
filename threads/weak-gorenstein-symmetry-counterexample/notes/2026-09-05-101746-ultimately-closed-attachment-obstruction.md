# Ultimately closed attachments preserve weak Gorensteinness on each side

Date: 2026-09-05T10:17:46+09:00
Agent: Codex
Status: proved/agent

## Statement

Let `C` be a finite-dimensional algebra over any field, and let `N` be a
finite-dimensional right `C`-module with an ultimately closed projective
resolution. Put `A=[[k,N],[0,C]]`. Then

```
C left weakly Gorenstein  => A left weakly Gorenstein;
C right weakly Gorenstein => A right weakly Gorenstein.
```

In particular, attaching a vertex in this way to an algebra weakly
Gorenstein on both sides cannot produce weak Gorenstein asymmetry. This
holds over infinite fields as well as finite fields. The hypothesis on
`N` is part of the existing finite-certificate construction; no assumption
on the evaluation kernel `K` is needed for this obstruction.

Here ultimate closure is equivalent to the existence of a finite module
`T` such that all syzygies of `N` belong to `add(T)`. We use the exact
coextension formulas proved in
[`2026-09-05-101047`](2026-09-05-101047-coextension-criteria-audit.md).

## A Tate-Ext lemma

Let `G` be a finitely generated Gorenstein-projective module over a
finite-dimensional algebra `C`. Fix a complete resolution of `G` by
finitely generated projectives. Its Hom complex defines
`TateExt_C^i(G,V)` for every integer `i` and every finite module `V`.
For `i>=1` these are ordinary Ext groups. All these groups have finite
dimension, and they vanish in every degree when `V` is projective or
injective: total acyclicity handles projectives and injectivity handles
injectives.

**Lemma.** If either the projective resolution or the injective
coresolution of `V` is ultimately closed, and `Ext_C^i(G,V)=0` for
all sufficiently large `i`, then `TateExt_C^i(G,V)=0` for every integer
`i`.

**Proof for an ultimately closed injective coresolution.** Choose the
finite list `V_1,...,V_r` of indecomposable summands of all cosyzygies
of `V`. This is a finite list by ultimate closure. Minimal injective
envelopes commute with direct sums, so for each `j` there are integers
`b_jl>=0` such that

```
Sigma V_j is isomorphic to direct-sum_l V_l^(b_jl).
```

Include any injective summands in the list; their rows are zero. Since
Tate Ext kills injectives, dimension shifting in the second variable
holds for every integer degree. With the column vector

```
d(i)_j = dim_k TateExt_C^i(G,V_j),
B=(b_jl),
```

it gives `d(i+1)=B d(i)` for every `i` in `Z`.
Each `V_j` is a summand of some fixed cosyzygy `Sigma^a V`;
hence `d(i)=0` for all sufficiently large `i` by the hypothesis on `V`.

Regard `B` as a matrix over the rationals. For a sufficiently large `s`,
the subspace `E=im B^s` stabilizes, and `B` is bijective on `E`.
The bilateral recurrence shows `d(i)=B^s d(i-s)` belongs to `E` for
every integer `i`. Since a sufficiently far forward iterate is zero,
bijectivity on `E` forces `d(i)=0` for every `i`. This includes every
summand of `V` and proves the assertion.

**Proof for an ultimately closed projective resolution.** Instead use
the finite list of indecomposable summands of the syzygies of `V`.
Total acyclicity gives `d(i)=B d(i+1)` for every integer `i`.
Again every coordinate vanishes in sufficiently high degrees, because
each listed module is a summand of a fixed syzygy of `V`.
Thus `d(i)=B^t d(i+t)=0` for large `t`. QED.

The lemma concerns eventual vanishing against a Gorenstein-projective
source. It does not apply to an arbitrary semi-Gorenstein-projective
source: the proof uses the negative half of a complete resolution.

## Preservation on the left

Suppose `C` is left weakly Gorenstein. Let `X` be a semi-Gorenstein-
projective left `A`-module. The corrected classification gives

```
X = F(W) direct-sum S_1^c,
F(W)=(N tensor_C W,W,id),
Ext_C^{>0}(W,C)=Ext_C^{>0}(W,DN)=0.
```

Consequently `W` is Gorenstein-projective over `C`. Since `N` has an
ultimately closed projective resolution, `DN` has an ultimately closed
injective coresolution. The lemma implies
`TateExt_C^i(W,DN)=0` for all integers `i`.

Choose a complete projective resolution `P` of `W`. The complex
`Hom_C(P,DN)` is exact, so its finite-dimensional dual
`N tensor_C P` is exact. Therefore `F(P)` is an exact complex of
projective `A`-modules. It is totally acyclic: degreewise adjunction gives

```
Hom_A(F(P),Ae_2) = Hom_C(P,C),
Hom_A(F(P),Ae_1) = 0.
```

The cycles of `F(P)` are the corresponding induced cycles of `P`.
For example, from a short exact cycle sequence in `P`, the required
tensor injectivity follows from the vanishing of the corresponding
Tate Ext group against `DN`. Thus `F(W)` is a cycle of `F(P)` and
is Gorenstein-projective. Adding the projective summand `S_1^c` proves
that `X` is Gorenstein-projective.

## Preservation on the right

Suppose `C` is right weakly Gorenstein. A right `A`-module is a triple
`Y=(V,W,g)` with `g:V tensor_k N -> W`. Its projective cover is an
isomorphism at the first vertex, so its kernel has the form
`Omega_A Y=(0,L,0)`. For any right `C`-module `L`, the embedding
`J(L)=(0,L,0)` is exact, takes projectives to projectives, and gives

```
Ext_A^i(J(L),e_2A)=Ext_C^i(L,C),
Ext_A^i(J(L),e_1A)=Ext_C^i(L,N)             (i>=1).
```

If `Y` is semi-Gorenstein-projective, so is `J(L)`. It follows that
`L` is semi-Gorenstein-projective over `C`, hence Gorenstein-projective,
and `Ext_C^{>0}(L,N)=0`. Apply the projective-resolution half of the
lemma to `N`. It gives `TateExt_C^i(L,N)=0` for all integers `i`.
Applying `J` to a complete projective resolution of `L` is therefore
totally acyclic over `A`: its dual complex against the regular module
is the sum of the Hom complexes against `C` and `N`. Thus `Omega_A Y`
is Gorenstein-projective over `A`.

Finally, a semi-Gorenstein-projective module whose first syzygy is
Gorenstein-projective is itself Gorenstein-projective. Here is a direct
argument. Write `G=Omega_A Y`, choose `0 -> G -> P -> H -> 0` with
`P` projective and `H` Gorenstein-projective, and push it out along
`G -> P(Y)`. The pushout `E` has exact sequences

```
0 -> P -> E -> Y -> 0,
0 -> P(Y) -> E -> H -> 0.
```

Both split, the first by `Ext^1(Y,P)=0`, the second by
`Ext^1(H,P(Y))=0`. Consequently `Y` is a summand of the
Gorenstein-projective module `P(Y) direct-sum H`. QED.

## Canonical implications

The earlier self-injective-core obstruction extends to every core weakly
Gorenstein on both sides, and no finite-field argument is needed.
In particular it excludes any finite iteration of these attachments
starting from a self-injective algebra. It also excludes
Iwanaga--Gorenstein cores. These are exclusions of construction families,
not a proof of weak Gorenstein symmetry for arbitrary algebras.

The remaining construction problem must use a core already failing weak
Gorensteinness on at least one side, or abandon the ultimate-closure
hypothesis on the attachment and find a different certificate for the
good side. The Ringel--Zhang algebra is an admissible core for the first
option because it fails weak Gorensteinness on both sides.
