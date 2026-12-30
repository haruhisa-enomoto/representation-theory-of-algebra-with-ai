# A brick-finite algebra with a singular minimum-rank contraction

Date: 2026-09-05T12:25:39+09:00
Agent: codex
Status: proved/agent; explicit computations verified over Q, F_2, and F_3

## Statement and scope

Over every algebraically closed field `k`, there is a 12-dimensional
brick-finite algebra `A` and a faithful indecomposable tau-rigid right
module `T` of projective dimension one with the following properties.
Write `E=End_A(T)`, `B=T/(rad E)T`, and let `I` be a minimum-rank
nonzero endomorphism image. Then

```
dimvec T = (3,1,1,1),  dim E = 3,  (rad E)^2 = 0,
dimvec B = (2,1,1,1),  I = S_0,
Hom(I,B) = 0,         dim Hom(B,I) = 2,
dim Ext^1(I,B) = 1,   Ext^1(B,B) = Ext^1(I,I) = 0.
```

Every nonzero `B->I` is an epimorphism. Every induced pullback
`Ext^1(I,B)->Ext^1(B,B)` is zero and fails injectivity. Nevertheless,
almost all maps in this projective-line pencil have isomorphic brick
kernels. At each of the three remaining parameters the kernel decomposes.

Thus the strict contraction and its singular pullbacks cannot alone force
another infinite-semibrick pencil, even when `T` is faithful and has
projective dimension one. The qualification is essential: **`B` is
unfaithful**, with a five-dimensional annihilator. This example does not
model the faithful DIJ quotients in the tail of Claim 33. It refutes a
local strengthening of the proposed route, not either campaign conjecture.

The module calculations below work over every field. Brick-finiteness is
asserted here over algebraically closed fields, using the exact literature
input in the next section.

## Algebra and brick-finiteness

The vertices are `0,1,2,3`, with arrows

```
a_i: 0 -> i,  b_i: i -> 0  (i=1,2,3).
```

Paths are written in traversal order. Impose

```
b_i a_j = 0  (all i,j),
a_1 b_1 + a_2 b_2 + a_3 b_3 = 0.
```

Put `c_i=a_i b_i`. All paths of length three vanish. A basis consists
of the four vertex idempotents, six arrows, and `c_1,c_2`, with
`c_3=-c_1-c_2`. Hence `dim A=12`.

This is a quotient of the preprojective algebra of Dynkin type `D_4`:
the latter imposes `b_i a_i=0` and `sum a_i b_i=0`, while the additional
relations here are `b_i a_j=0` for `i!=j`. Mizuno's classification gives
finitely many support tau-tilting modules for the preprojective algebra.
The brick/tau-tilting finiteness equivalence and fully faithful inflation
from a quotient show that `A` is brick-finite.

Checked source: Yuya Mizuno, *Classifying τ-tilting modules over
preprojective algebras of Dynkin type*, arXiv:1304.0667v3.

- Local source: `references/items/arxiv/1304.0667v3/source/arxiv-source.tex`.
- Lines 154--164: bijection with the finite Dynkin Weyl group.
- Lines 234--237: algebraically closed field; right-module convention.
- Lines 257--262: preprojective presentation.
- Official version: <https://arxiv.org/abs/1304.0667v3>.

The source was fetched with
`uv run python tools/fetch_arxiv.py 1304.0667v3 --source-only`.

## The faithful module and its projective resolution

At vertex 0 take `T_0=kx+ky+kz`; at vertex `i` take `T_i=ku_i`.
The nonzero arrow actions are

```
y a_1 = u_1,       u_1 b_1 = -z,
x a_2 = u_2,       u_2 b_2 =  z,
x a_3 = u_3,       y a_3 = -u_3,       u_3 b_3 = -z.
```

All actions not specified are zero. These satisfy the relations in every
characteristic. Every arrow acts nontrivially; `c_1,c_2` act as independent
maps from `kx+ky` to `kz`. The corner decomposition of `A` therefore shows
that the action is faithful.

Write `P_i=e_i A`. A projective cover `P_0^2 -> T` sends its two
vertex-0 generators to `x,y`. Its kernel is the image of

```
delta: P_1 + P_2 + P_3 -> P_0^2,
e_1 |-> (a_1,0),
e_2 |-> (0,a_2),
e_3 |-> (a_3,a_3).
```

The images of the three socle generators are
`(c_1,0), (0,c_2), (c_3,c_3)`. They are independent because
`c_1,c_2` are independent and `c_3=-c_1-c_2`. The leaf components are
also independent. Thus `delta` is injective. Dimension counting gives the
minimal resolution

```
0 -> P_1 + P_2 + P_3 -> P_0^2 -> T -> 0.
```

For `u,v in T_0`, restriction along `delta` sends the pair `(u,v)` to

```
(u a_1, v a_2, (u+v) a_3)
= (u_y, v_x, u_x+v_x-u_y-v_y)
```

in the respective leaf bases. This map onto `k^3` is surjective.
The projective-presentation criterion gives tau-rigidity; the resolution
is minimal with nonzero first term, so `pd T=1`.

Commuting with the three outgoing arrows forces an endomorphism on
`T_0/kz` to be scalar and gives the same scalar on all leaves.
Commuting with the incoming arrows gives that scalar on `kz` too.
Consequently every endomorphism is uniquely

```
x |-> lambda x + p z,
y |-> lambda y + q z,
z |-> lambda z,
u_i |-> lambda u_i.
```

Hence `E=k + k^2` with square-zero radical. It is local, proving
indecomposability. Every nonzero radical map has the same image `kz=S_0`
and rank one, the smallest possible nonzero rank. All maps outside the
radical are invertible. The two-sided socle condition used in Claim 34
also holds, since the endomorphism radical is square-zero.

## The quotient and the Ext obstruction

The DIJ quotient is `B=T/kz`. Its vertex-0 space has basis `x,y`;
the three outgoing arrow forms are `(0,1), (1,0), (1,-1)`, and all
incoming arrows vanish. The three distinct kernels of those forms force
`End(B)=k`, in every characteristic.

The common kernel of the three forms is zero, so `Hom(S_0,B)=0`.
Every functional on `B_0` gives a map `B->S_0`; thus
`Hom(B,S_0)=k^2`. Every nonzero such map is surjective.

For `Ext^1(S_0,B)`, use `0 -> rad P_0 -> P_0 -> S_0 -> 0`.
A map `rad P_0 -> B` vanishes on the cycles and can send each leaf
generator to any scalar multiple of its leaf basis. Thus
`Hom(rad P_0,B)=k^3`. Restriction from `Hom(P_0,B)=B_0=k^2` is the
rank-two map

```
(u_x,u_y) |-> (u_y,u_x,u_x-u_y).
```

It follows that `dim Ext^1(S_0,B)=1`. Also `Ext^1(S_0,S_0)=0`, since
there is no loop at 0. Applying `Hom(-,B)` to the resolution of `T`
gives the same surjective restriction formula as above, now with
`u,v in B_0`, so `Ext^1(T,B)=0`. The sequence
`0 -> S_0 -> T -> B -> 0`, together with `Hom(S_0,B)=0`, then gives
`Ext^1(B,B)=0`.

Every pencil pullback is therefore the zero map from a one-dimensional
space to zero. Both endpoint bricks are rigid; their rigidity does not
repair the nonzero backward Ext group.

## Why the kernels give no family of isomorphism classes

Write `f_(s,t):B->S_0` for the map with values `x |-> s`, `y |-> t`.
For `[s:t] in P^1(k)`, its kernel has central line spanned by
`t x-s y` and all three leaf spaces. The outgoing scalars are

```
(-s, t, t+s).
```

When `s t(s+t)!=0`, rescaling the leaf bases makes all three arrows
the identity. All these kernels are therefore isomorphic to the same
brick of dimension vector `(1,1,1,1)`. When one scalar vanishes, the
corresponding leaf simple splits off; the other summand has the central
vertex and the remaining two leaves. Exactly three projective parameters
are exceptional, including in characteristic two.

Over `F_2` all rational projective parameters happen to be exceptional.
The nonempty geometric open set in characteristic two appears after field
extension. The all-characteristic statement concerns algebraically closed
fields, not the existence of an `F_2`-rational generic parameter.

## Faithfulness limitation

The annihilator of `B` is precisely the span of
`b_1,b_2,b_3,c_1,c_2`, so it has dimension five. In fact `c_1,c_2`
are central nilpotent elements of `A`, and every brick kills them.
Thus `A` has no faithful brick at all, even though `T` is faithful.

The distinction matters for the campaign. Claim 33 supplies faithful
quotient bricks for sufficiently large modules in a minimal Enomoto
counterexample. The present example cannot refute an implication that
uses that hypothesis, or the unbounded sequence and the global finiteness
of unfaithful bricks. It does rule out substituting faithfulness of `T`
for faithfulness of its quotient.

## Computational certificate

Run from the repository root:

```
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/verify_d4_singular_contraction.py
```

The verifier uses the QPA Rust port's Python binding, `qpa-rust` 0.1.0,
with Python 3.12.11. It checks the algebra and specified modules over
`Q`, `F_2`, and `F_3`, including the exact sequence, endomorphism radical,
faithfulness, projective dimension, tau-rigidity, Hom and Ext dimensions,
and five explicit kernel parameters per field. This is not a census.
All algebra and module operations are QPA calls.

Machine-readable input and output:
`data/brick-semibrick-bicompact/d4-singular-contraction.json`.
The preceding proof supplies the infinite-field and all-characteristic
conclusions; the finite computations are cross-checks.

## Canonical implications

- Add the brick-finite singular-contraction obstruction to the claim catalog.
- Keep Claim 35 as a sufficient pencil criterion. Its singular case does
  not itself force a replacement pencil, even with a faithful tau-rigid
  module of projective dimension one.
- Retain faithfulness of the DIJ quotient and the global hypotheses of
  Claim 33 in the remaining route. Neither target is resolved.
