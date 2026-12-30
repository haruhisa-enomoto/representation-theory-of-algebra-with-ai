# Grading descent proves one infinite regular dimension

Date: 2026-10-07T13:10:56+09:00
Agent: /root
Status: proved/agent

For the [column-augmented candidate](2026-10-07-123411-column-augmented-generator-and-frobenius-restriction.md),
the regular injective dimension controlled by proper resolutions is
infinite. The dimension controlled by proper coresolutions remains open.
Thus the unordered pair is

```text
{infinity, 3 + G-coresdim((P direct_sum M)[3])},
```

where the second quantity is at least six, allowing infinity. The
argument descends a hypothetical finite resolution through the natural
grading and then through the upper column of the triangular algebra.
It does not require computing further relative kernels.

## A grading descent lemma

Let R be finite-dimensional, H a finite R-module containing R as a
summand, and put

```text
T=R semidirect DR,    I(V)=T tensor_R V,
B=End_R(H),           A=End_T(I(H)).
```

Use ordinary composition. Give T degrees zero and one, with R in zero
and DR in one, and give each induced module its induced grading.
An ordinary T-map I(V)->I(W) is determined by a pair

```text
a: V->W,       b: V->DR tensor_R W.
```

Its matrix on restriction is [[a,0],[b,DR tensor a]]. Consequently

```text
A=A_0 direct_sum A_1,     A_0=B,
A_1=Hom_R(H,DR tensor_R H),     A_1^2=0.                    (1)
```

The two A-modules Hom_T(I(H),I(V)) and Hom_T(I(V),I(H)) are
concentrated in degrees zero and one. Their degree-zero parts are,
respectively, Hom_R(H,V) and Hom_R(V,H), with the appropriate right
and left B-actions.

For any finite nonnegatively graded algebra A and finite graded module
L supported in nonnegative degrees,

```text
pd_(A_0)(L_0) <= pd_A(L).                                  (2)
```

To prove the assertion when the right side is finite, take a minimal
graded projective resolution. Its underlying resolution is minimal:
the positive ideal is nilpotent, and
rad A = rad(A_0) direct_sum A_{>0}. All generating degrees in the
resolution are nonnegative, since the successive kernels have no
negative components. A degree-zero component of a projective term is
therefore a sum of A_0-projectives; positive generating degrees
contribute nothing to it. Taking degree zero is exact and gives a
projective resolution of L_0 of no greater length. The same proof
applies to left and right modules. Infinity on the right makes the
inequality automatic.

Since H is a generator, relative resolution dimension agrees with
projective dimension under Hom_R(H,-). Similarly I(H) contains T.
Applying (2) gives

```text
H-resdim(V) <= I(H)-resdim(I(V)).                           (3)
```

All resolutions here are proper: applying Hom from the indicated
generator preserves exactness.

If H and V are Gorenstein-projective, the corresponding assertion for
proper coresolutions in GP(R) is also valid:

```text
H-coresdim(V) <= I(H)-coresdim(I(V)).                        (4)
```

Indeed (2) gives the inequality for the projective dimensions of
Hom_R(V,H) and Hom_T(I(V),I(H)). To identify the former with the
left side of (4), use the exact duality
(-)^*=Hom_R(-,R) between finite GP modules on opposite sides.
It sends H to a GP generator H^* and identifies Hom_R(V,H) with
Hom_(R^op)(H^*,V^*). Proper resolutions of V^* dualize to proper
coresolutions of V in GP(R). The usual generator correspondence
therefore gives the asserted equality with projective dimension.
On the T side all modules are GP, since T is symmetric.

No exactness of R tensor_T - on arbitrary T-modules is used in this
argument. The exact operation is taking one homogeneous component
of a graded projective resolution over the endomorphism algebra.

## The original simple has infinite relative resolution dimension

Return to the frozen source's symmetric algebra E and simple X, and
put W=E direct_sum X and B_X=End_E(W). The source proves

```text
End_(stable E)(X)=k,
Ext_E^*(X,X)=k[tau_1,tau_2],     |tau_i|=3,
Hom_(stable E)(X,X[-3])=0.
```

Thus domdim B_X=4. Both regular injective dimensions of B_X are
infinite. Here is the precise literature input and its application.

Chen--Koenig, *Ortho-symmetric modules, Gorenstein algebras and derived
equivalences*, arXiv:1506.03337v1, Corollary `almost-selfinjective`
and its proof (local `source/arxiv-source.tex`, lines 1640--1691),
show that for one indecomposable nonprojective summand over a
self-injective algebra, either finite regular injective dimension
equals the dominant dimension. Their Corollary `n+2-G`
(lines 1491--1509) then gives add(W)=add(tau_3 W) in this case.
Since E is symmetric, tau_3 X=Omega^4 X. This would put Omega^4 X
in add(E direct_sum X), hence make it stably isomorphic to X:
syzygy preserves nonprojective indecomposables. That is impossible
because Hom_(stable E)(X,X[4])=0. This checks both the hypotheses
and the obstruction for the source's particular X.

The generator-cogenerator formula, Chen--Koenig Proposition
`left-right` (lines 1180--1210), gives one regular dimension as

```text
4 + W-resdim(Omega^4 X).
```

It follows that W-resdim(Omega^4 X)=infinity. Moreover every stable
map from W to Omega^3 X is zero. An ordinary projective cover of
Omega^3 X is consequently a proper W-approximation, with kernel
Omega^4 X. Relative Schanuel, or the induced projective resolution
under Hom_E(W,-), now gives

```text
W-resdim(Omega^3 X)=infinity.                              (5)
```

Source data for X are in the frozen OpenAI checkout at commit
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`, in the Tachikawa
preprint's `build/sections/stable.tex`, Proposition `e:all-degrees`.

## Descent through the upper column

Write H=Lambda direct_sum U direct_sum Z, where U=D_0(X), so
I(H)=G. The upper-component functor rho from Lambda-modules to
E-modules is exact, sends projectives to projectives, and satisfies

```text
rho(U)=X,       rho(Z)=X,
Hom_Lambda(U,V)=Hom_E(X,rho(V))                            (6)
```

for every Lambda-module V. These are ordinary module identities,
from the source's column construction, not just stable identities.

Suppose a GP module V has finite proper H-resolution. Apply rho to
that resolution. Its terms belong to add(E direct_sum X), and
properness against U, together with (6), makes the resulting
resolution proper against X. Exactness against E is automatic.
Consequently

```text
W-resdim(rho(V)) <= H-resdim(V).                           (7)
```

Take either V=U[-3] or V=Z[-3] in the stable GP category, using
finite GP representatives. The upper component is stably
Omega^3 X because rho is exact and preserves projectives. Adding
projective summands does not change the relative finiteness in (5).
Equations (3), (5), and (7) therefore prove

```text
G-resdim(P[-3])=G-resdim(M[-3])=infinity.                   (8)
```

Induction commutes with stable shifts on GP modules, as already
proved in the source's transfer argument. Thus these are the exact
objects appearing in the dominant-dimension-three formula for Gamma.
Equation (8) proves the infinite entry stated at the start.

The other entry is still 3+G-coresdim((P direct_sum M)[3]). Grading
descent (4) gives a necessary finite coresolution over Lambda, but
rho does not transfer that properness: (6) controls Hom(U,-),
whereas coresolutions are tested by Hom(-,H). No conclusion about
that entry's finiteness follows from (7).

## Stable Hom in every degree

The previous positive-degree induction formula also extends to all
integer degrees without an additional Tate comparison theorem:

```text
Hom_(stable S)(I(V),I(W)[a])
 = Hom_C(V,W[a]) direct_sum D Hom_C(W,V[-a-1]).             (9)
```

Here C=stable GP(Lambda). Choose r with a+r>0, replace W by W[-r]
in the positive formula, and use I(W[-r])=I(W)[-r] stably.
Both displayed summands shift to precisely those in (9).
This supplies the degree-zero dimensions needed for subsequent
proper coresolutions; dimensions by themselves do not determine
their approximation maps.

## Canonical implications

Strengthen claim 12 from two undecided regular dimensions to the
profile {infinity,3+G-coresdim((P direct_sum M)[3])}, with the latter
quantity still at least six. Retain grading descent as a reusable
claim. The remaining test on this candidate is finite proper
coresolution of (P direct_sum M)[3]; further resolution calculations
cannot change the already infinite side. No data files or
algebra-engine calculations were produced.
