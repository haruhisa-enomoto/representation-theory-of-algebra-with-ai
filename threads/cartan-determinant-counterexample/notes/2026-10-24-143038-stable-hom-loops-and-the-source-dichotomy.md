# Stable-Hom loops in common channels and the complete A38 source boundary

Date: 2026-10-24T14:30:38+09:00
Agent: /root/geometric_orientation (constructing); /root (recording)

Status: `proved/agent`, with the explicitly cited strong no-loop theorem
as a literature input. All fields; no computation, independent audit,
or owner check. `/root` proposed the generator-cogenerator loop test and
its combination with the complementary recurrence branch. The final
combination uses `/root/graded_realization`'s frozen constructing theorem
with its provenance, without an independent audit.

The result is a boundary on the actual common-channel construction. For
the A38 source with D=S_1, both the connected duplicated-Kronecker
coefficient pair and its tensor square remain singular for every finite
source module L and projective epimorphism U→L. The proof separates a
new-simple loop from an old-simple recurrence; neither is inferred from
a Cartan matrix alone.

## 1. The quotient and the relevant coefficient module

Use the right-module common-channel construction with

```
0→K→V_R→D→0,       0→I→U→L→0,
M=(D^vee⊗I)⊗T,       B=R⋉M,
G=P⊕E_W,       Λ=End_B(G),       P=inflated R.
```

Here U,V_R are projective, V_R→D is a projective cover, and D,I
are nonzero. Let W=⊕W_i be a basic split coefficient family and put

```
C=End_T(W),       S=underlineHom_R(L,K).
```

The actual left C-module W is its underlying fiber representation.
The constructing Hom calculation from
`2026-10-24-133042-common-channel-intertwiners-and-coefficient-kernels.md`
gives, as an algebra with composition,

```
Γ=End_B(E_W)/[P] ≅ C⋉N,
N=S⊗End_k(W)=S⊗W⊗DW,       N²=0.                    (1)
```

The left C-action on End_k(W) is postcomposition and the right action
is precomposition. In particular the bimodule in (1) is not a freely
prescribed square-zero vector space: it uses this actual representation
of C on W.

## 2. Exact loop space of the quotient

Write J_C=rad C. Since N is nilpotent,

```
rad Γ=J_C⊕N,
(rad Γ)²=J_C²⊕(J_C N+N J_C).
```

The quotient of the second term is naturally

```
N/(J_C N+N J_C)
 ≅ S⊗(W/J_CW)⊗(DW/DW J_C)
 ≅ S⊗top(_C W)⊗D soc(_C W).                        (2)
```

For the last identification, the annihilator in W of DW J_C is
exactly the subspace killed by J_C, namely soc(_C W).

At a primitive coefficient vertex i, the extra loop space is therefore

```
S⊗top_i(_C W)⊗D soc_i(_C W).                        (3)
```

There may also be the pre-existing loops of C. In dimensions, the
number of additional loops at i is

```
(dim S)(dim top_i W)(dim soc_i W).                   (4)
```

Thus nonzero S forces an extra loop precisely at those vertices where
the top and socle of the fiber both have a nonzero component. If W
is a left C-generator-cogenerator, this happens at every vertex:
its projective-generator summands supply every simple in the top,
and its injective-cogenerator summands supply every simple in the socle.

## 3. These are loops of the full basic algebra, with actual maps

Pass to a basic generator by deleting old projective summands from the
E_i and repeated copies of old projectives. Write f for the sum of old
vertex idempotents and e for the sum of the new ones. Old and new
indecomposables are pairwise nonisomorphic. Every map from an old
indecomposable to a new one, or back, is therefore radical. Consequently

```
eΛfΛe ⊂ e(rad Λ)²e.
```

For A=eΛe, this ideal is exactly the old-projective factorization
ideal. Moreover

```
e(rad Λ)e=rad A,
e(rad Λ)²e=(rad A)²+eΛfΛe.
```

The second identity simply separates the intermediate indecomposable
in a composition into its old and new possibilities. Since
Γ=A/(eΛfΛe), it follows that at every new vertex

```
e_i rad Λ/(rad Λ)² e_i
 ≅ e_i rad Γ/(rad Γ)² e_i.                           (5)
```

Thus (3) is an actual new-vertex loop space of the full algebra. It
cannot disappear by factoring through an old projective, because those
factorizations already lie in the square of the radical.

Here is a representative at the level of source-module maps. Choose
c:L→K with nonzero stable class s, an element w_i∈e_iW with nonzero
top class, and a functional φ_i on e_iW whose restriction to its
socle is nonzero. Let ξ_i(z)=φ_i(z)w_i. The lower-left block map

```
E_(W_i)→E_(W_i),
(u,v)⊗z ↦ (0,cπ(u))⊗ξ_i(z),                        (6)
```

where π:U→L, is B-linear: it kills I on the source and its image
is in K on the target, so it commutes with every square-zero action.
Its residue under (2) is the nonzero tensor s⊗[w_i]⊗[φ_i]. Hence
it is radical but not in the square of the full radical. Equation
(6), rather than only the quotient dimension, supplies the loop.

## 4. Connected coefficients and their tensor square

For the connected pair in `2026-10-24-141353-connected-duplicated-kronecker-coefficients-and-their-return.md`,
the coefficient algebra is C_0=k(0 --a,b→1), and its actual left
fiber is W=C_0⊕DC_0. In the vertex order 0,1,

```
dim top W=(1,4),       dim soc W=(4,1).              (7)
```

One can read this directly from W_0=(e_0,a,b,z) and
W_1=(e_1,c,d,s): the images of a,b span three dimensions in W_0,
and their common kernel on W_1 is ks. Thus (4) gives exactly
4 dim S additional loops at each of the two new vertices. C_0
itself has no loops.

For the tensor-square coefficient pair, C=C_0⊗C_0 and the actual
fiber is W⊗W. It is again a generator-cogenerator, since it contains
C_0⊗C_0 and DC_0⊗DC_0=D(C_0⊗C_0) as summands. More explicitly,
rad(C_0⊗C_0)=rad C_0⊗C_0+C_0⊗rad C_0 gives

```
top(W⊗W)=top W⊗top W,
soc(W⊗W)=soc W⊗soc W.
```

The socle identity follows by intersecting the two annihilator
subspaces soc W⊗W and W⊗soc W. In vertex order (0,0),(0,1),(1,0),(1,1),

```
dim top(W⊗W)=(1,4,4,16),
dim soc(W⊗W)=(16,4,4,1).                            (8)
```

There are exactly 16 dim S additional loops at each new vertex.
The coefficient algebra C_0⊗C_0 has no loops; its radical quotient
is the sum of the two coordinate-arrow spaces. These calculations
hold over every field.

## 5. The no-loop literature input and field scope

The strong no-loop theorem for a one-dimensional simple is already
source-checked in counterexample Claim 2. The precise primary source
is Kiyoshi Igusa, Shiping Liu and Charles Paquette, *A proof of the
strong no loop conjecture*, arXiv:1103.5361v1,
`references/items/arxiv/1103.5361v1/source/arxiv-source.tex`, lines
509–530. The displayed theorem states: over any field k, a simple
module one-dimensional over k and of finite projective or injective
dimension has zero first self-extension.

The basic algebras here are split: old simples are split and the new
residue endomorphism fields are k. Thus each loop exhibited in (6)
gives nonzero Ext¹ of a one-dimensional new simple. That simple has
infinite projective dimension, so Λ has infinite global dimension.
No algebraic-closure restriction is being imported from the paper's
abstract.

## 6. Maps to a simple cannot factor projectively after projective removal

Let R be split basic and let S_j have projective cover P_j. Suppose
L has no direct summand isomorphic to P_j. Then

```
Hom_R(L,S_j)=underlineHom_R(L,S_j).                  (9)
```

Indeed a nonzero factorization L→Q→S_j through a projective Q
has a nonzero component through some copy of P_j, since the other
indecomposable projectives have no maps to S_j. Thus for one map
a:L→P_j, its composite with P_j→S_j is nonzero. Its image is not
contained in rad P_j, so Nakayama's lemma gives im a=P_j. This
epimorphism splits because P_j is projective, contradicting the
assumption on L. Hence every projectively factoring map is zero.

For the A38 source, the actual source decomposition proved in
`2026-10-24-135854-new-simple-resolutions-in-the-euler-neutral-composite.md`, Section 4, is

```
K=rad P_1=(a'R+uR)⊕cR⊕hR,
cR≅hR≅S_2.                                         (10)
```

After removing projective summands of L, equations (9),(10) give

```
dim underlineHom_R(L,K) ≥ 2 dim Hom_R(L,S_2).        (11)
```

At map level, compose a nonzero L→S_2 with either inclusion
S_2→K. If it factored through a projective, composing with the
corresponding projection K→S_2 would contradict (9). The two
summands in (10) make the two stable-Hom subspaces independent.

Projective removal does not alter this common-channel problem up to
Morita equivalence. Write L=L_0⊕Q with Q projective. Split the
epimorphism U→L over Q, obtaining U=U_0⊕Q with I⊂U_0. Then

```
E_Z=E'_Z⊕(Q⊗Z),
```

and Q⊗Z is an inflated old projective. The square-zero host and its
action on E'_Z are unchanged, and P=R already supplies all these
projectives. The two generators have the same additive closure.
This justifies reducing to projective-free L, rather than merely
assuming away a case.

## 7. Complete fixed-source consequence, combining two constructing proofs

For R=A38, D=S_1 and V_R=P_1, take either coefficient pair in
Section 4 and any finite L with projective epimorphism U→L.
If I=0, the square-zero action is zero and every selected E_Z is
an old projective; the output is Morita equivalent to the singular R.
Otherwise remove the projective summands of L as in Section 6.

If Hom_R(L,S_2)≠0, (11) gives S≠0. Equations (7),(8) and the
actual maps (6) produce loops, so Section 5 gives infinite global
dimension.

If Hom_R(L,S_2)=0, use the complementary frozen constructing theorem
of `/root/graded_realization` in `2026-10-24-143038-coefficient-independent-functor-survivors.md`,
especially its A38 application in Section 6. Its source hypotheses
are an actual S_2 direct summand of Ω_R(rad P_2) and
Hom_R(L,S_2)=Hom_R(P_1,S_2)=0. The source has that direct summand,
with the explicit vector (-ac,0,d), and the second vanishing is
automatic. That theorem applies to arbitrary coefficient T,W, without
a stable-Hom or coefficient projective-dimension assumption, and
constructs an H(S_2) self-summand in the old-simple second kernel.
It proves infinite projective dimension. This theorem is used with
its original constructing provenance, not independently audited here.

The two cases exhaust L. Therefore neither the connected coefficient
pair nor its tensor square can repair this fixed A38/D=S_1 source,
regardless of the choice of L or its projective cover. This is a
source-specific construction boundary, not a general positivity
theorem for common channels, and no new source search is proposed.

## Canonical implications

The displayed square-zero coefficient bimodule gives actual loops of the full endomorphism algebra, with the exact loop-space formula and source hypotheses above. The fixed-source dichotomy is also covered by the stronger [whole-syzygy retraction](2026-10-24-143038-common-actions-preserve-every-old-syzygy-after-hom.md); the loop formula remains separate map-level evidence.
