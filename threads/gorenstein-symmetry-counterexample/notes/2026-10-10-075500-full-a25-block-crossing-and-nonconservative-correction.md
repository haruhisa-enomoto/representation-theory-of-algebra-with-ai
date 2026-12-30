# Full-algebra crossings can kill a phantom copy

Date: 2026-10-10T07:55:00+09:00
Agent: /root/regular_ext_construction; recorded by /root.
Status: proved/agent; constructing proof, not independently audited.

Unlike a crossing through one exceptional object, a crossing through an
entire finite-global-dimension algebra can give a nonconservative correction
on the phantom component. This note constructs it by actual evaluation
maps. The explicit vertex-copy instance still fails the eventual counit;
the resulting interface isolates the remaining coupled-kernel question.

## 1. The block-crossing identity

Let C,D,U be smooth proper dg categories and let

```
i:C→D,     u:U→D
```

be fully faithful admissible embeddings with RHom_D(uU,iC)=0. Put r=i^R,
β=ru, and define the enhanced right mutation

```
d=Cone(iβ --ε_i u→ u):U→D.
```

The functor d is fully faithful with image in C^perp. To check this, apply
RHom(uU,−) to its defining triangle and use RHom(uU,iC)=0; apply
RHom(−,dV) and use RHom(iC,dV)=0. Both comparisons identify the result
with RHom_U(U,V). As a perfect-kernel functor between smooth proper
categories, d has compact adjoints. Thus it is admissible.

For either embedding v=u,d use the actual block mutation

```
L_v=Cone(vv^R --ε_v→ Id_D).
```

Then there is an isomorphism of enhanced functors, retaining the counit map,

```
r L_u L_d i ≅ Cone(ββ^R --ε_β→ Id_C).              (1)
```

Here is a map-level derivation. The defining triangle for d gives

```
u^R d=Id_U,       d^R i=β^R[-1],       rd=0.
```

The first identity uses u^Ri=0. For the second, applying RHom_D(−,iX)
gives RHom_D(dY,iX)=RHom_C(βY,X)[−1]. The evaluation map
dβ^R X[−1]→iX is, under this identification, the composite

```
dβ^R X[−1] --boundary→ iββ^R X --iε_β→ iX.
```

The two evaluation cones, or their functorial homotopy-pushout square,
therefore give a map uβ^R X→L_d iX. Under r, the target is X and this
map is exactly ε_β:ββ^R X→X. Taking its cone proves (1). A simultaneous
change of cone-sign convention conjugates the source by −1 and does not
change this cone. This proof uses the actual adjunctions, not a comparison
of Grothendieck classes.

The new embedding i'=L_d i is fully faithful by the same orthogonality
argument, since RHom(iC,dU)=0. For any compact endofunctor f of C, the
finite return

```
F=L_d i f r L_u = i' A',       A'=f r L_u
```

has compressed return

```
A'i'=f Cone(ββ^R→Id_C).                             (2)
```

The actual right adjoint for transfer is (i')^R. The retraction r satisfies
ri'=Id, but is not asserted to equal (i')^R. The companion
[admissible-image transfer](2026-10-10-074900-admissible-image-counit-transfer.md) applies to i',A' and shows that an
eventual counit for F requires one for (2), together with the specified
uniform complementary-input condition. Formula (2) alone does not settle
those extra inputs.

## 2. Realizing a nonconservative correction through A25

Let A=A25, let P be its rational admissible phantom in the right-orthogonal
convention, and let a:Perf(A)→P be the right adjoint to its inclusion.
It has a fully faithful right adjoint a^R, with actual counit

```
aa^R ≅ Id_P.
```

For completeness, the localization property follows from admissibility:
the kernel of a is an admissible complement, and its complementary
admissible image maps equivalently to P. Equivalently, Serre duality gives
a^R=S_A j S_P^−1. The adjunction aa^R→Id is invertible because the latter
embedding is fully faithful. This is distinct from identifying a^R with j.

Set C=Perf(C44⊗P). For a vertex j let

```
g:P→C,       g(Z)=(C44 e_j)⊗Z.
```

This is fully faithful since C44 e_j is exceptional. We now construct an
ordinary enlargement with a whole Perf(A) block u and β=ru=ga.

Start with D_old=Perf(B_old), B_old=C44⊗A. Glue U=Perf(A) to it by

```
RHom_D(uY,X)=0,
RHom_D(X,uY)=RHom_(B_old)(X,(C44 e_j)⊗Y)
```

for X in D_old. On the ordinary projective generators these cross Hom
spaces are concentrated in degree zero. The endomorphism algebra of the
sum of these generators, with the opposite chosen for left modules, is
therefore an ordinary triangular algebra. Its two diagonal algebras are
B_old and A, and its cross module is (C44 e_j)⊗A. This Hom-space
description specifies the handedness and composition without an implicit
transpose convention. The dimension is

```
1100+25+25·dim_k(C44 e_j).
```

For j=0 in the left-to-right path convention C44 e_0 is one-dimensional,
so the ordinary enlargement has dimension1150. It has finite global
dimension: both diagonal algebras do, and the cross bimodule has finite
projective dimension on both sides; the usual two-column projective
resolution, equivalently the defining two-block recollement triangles,
then gives a finite bound for all modules. No numerical bound is needed.

Embed C through D_old. The new block u lies in {}^perp C by construction.
For every Y and X∈C, the cross Hom formula identifies

```
RHom_D(iX,uY)=RHom_C(X,g aY).
```

Consequently β=ru=ga, with its actual adjunction structure. Now form
d=Cone(iβ→u) and the two block mutations as in §1. The correction in (1)
is

```
B= Cone(g a a^R g^R→Id_C)
  ≅Cone(g g^R --ε_g→ Id_C).                         (3)
```

The identification of the map uses the invertible counit aa^R→Id_P and
the composite-adjunction counit, so (3) is an actual projector cone. In
particular B g=0, while g(P) is nonzero. The intermediate U=Perf(A25)
contains a nonzero phantom and is not being replaced by Perf(k) or a
hereditary approximation. This is a concrete positive nonconservative
correction, obtained inside a specified finite ordinary enlargement.

The projection a and the block mutations are finite perfect kernels. They
can be assembled from the existing finite A25 seed resolutions and the
three exceptional evaluation cones. This is an explicit finite recipe;
the large matrices have not been allocated, and no coordinate output is
claimed.

## 3. Why this vertex-copy instance still has no eventual counit

Retain the section functor f=Q44⊗Id_P. The correction (3) is the external
product of L_(C44 e_j) with Id_P. Thus the compressed return fB is the
external product with Id_P of

```
t=Q44⊗^L_(C44) L_(C44 e_j)
```

on Perf(C44). We can exclude t by an exact integral argument. In the
projective basis, the section acts as 2I. Let e_j be the selected basis
vector and let h_j be the integral row χ(C44 e_j,−). Then

```
E=I−e_j h_j,     E²=E,     t_*=2E.
```

Every diagonal entry E_ii with i≠j equals1. If t^n ε_t were invertible,
write U=(t^R)_* for the integral matrix of its actual compact right adjoint.
For n≥1, equality on K0 would imply

```
(2E)^(n+1) U=(2E)^n,   hence   2EU=E.
```

The latter is impossible because the left side has even integral entries
and E has a diagonal1. For n=0, (2E)U=I is impossible by rank. Thus the
actual counit cone of t remains nonzero at every exponent.

This is not an Euler argument performed inside the phantom. The adjoint,
counit and all powers of the external product are the external products
of the actual maps for t with Id_P. A nonzero value of its counit cone
tensored with any nonzero object of P is nonzero by Künneth over k.
Therefore fB fails the eventual counit, and §1 excludes the same test for
the outer return F. The larger block changes the actual kernel, but this
particular instance does not repair the section return.

## 4. The precise coupled frontier

The abstract identity (1) permits a general perfect cross functor β:U→C.
When U=Perf(A25), a genuinely coupled ordinary cross bimodule M would
give β=rM. Its deciding correction is the actual counit cone

```
Cone(ββ^R→Id_C),
```

not the cone of an arbitrary map with the same class. To kill a nonzero
object Z, ε_β(Z) must actually be invertible. The vertex construction
achieves this by factoring β=ga with g fully faithful, but remains an
external product. A new construction must change that coupling, preserve
the evaluation maps, and then decide fB and the outer complementary-input
condition. A quiver diagram in different phantom autoequivalences would
still require a proof of full faithfulness or a direct counit calculation;
the phantom's vanishing K0 supplies neither.

This note constructs the nonconservative correction and excludes its
specified external-product return. It does not exclude all full-A25
crossings, does not construct a new coupled fully faithful embedding, and
does not claim an ordinary GSC counterexample.

## Canonical inputs and provenance

- C44, Θ, Q44: `threads/gorenstein-symmetry-counterexample/notes/2026-10-09-230958-finite-linearizations-and-integral-counit-obstruction.md`, §§3–4, by /root/adjoint_construction and /root.
- A25 and its phantom projection: `threads/gorenstein-symmetry-counterexample/notes/2026-10-10-003459-finite-projective-model-of-the-whole-phantom.md`, with the source and finite seed certificate recorded there.
- Universal phantom input, used to situate the earlier rank-one obstruction but not needed for the block identity: `threads/gorenstein-symmetry-counterexample/notes/2026-10-10-023119-universal-phantom-and-zero-kernel-classes.md`.
- The current block-crossing construction, ordinary1150 realization recipe,
  and its compressed-return calculation are new constructing arguments by
  /root/regular_ext_construction. No independent proof review or new
  computation is represented by this note.

## Canonical implications

Claim71 supplies a positive ordinary block-crossing construction beyond the conservative one-exceptional case. Its vertex-copy correction kills a nonzero phantom subcategory; its specified external-product section return nevertheless fails every eventual counit. Genuinely coupled cross bimodules and their complete outer-input tests remain open.
