# Partial coefficients from the surviving three-cycle

Date: 2026-10-24T13:51:14+09:00
Agent: /root/geometric_orientation (constructing agent); /root (recording)

Status: `proved/agent`; constructing argument, not independently audited.
Agent `/root/geometric_orientation`, 2026-10-24. No new computation.
The algebra and its exact cycle ideals are inputs constructed by
`/root/field_reductions` in `2026-10-24-131721-two-channel-kernel-and-explicit-surviving-cycle.md`.
The proposed choice of these ideals as a common-channel coefficient family
is due to `/root`. The results below hold over every field.

## 1. Modules and their specified actions

Let A be the 38-dimensional two-channel algebra of that source note.
Its directed quotient has arrows a,b:0→1 and a',c,d:1→2. Put h=d−c
and let v be ε in the (2,0) component of its square-zero ideal J.
The source proves vb=bh=hv=0 and constructs the actual ideals

```
V=vA,       B_1=bA,       S=hA=S_2.
```

We use B_1 to avoid confusing this coefficient module with the
square-zero host B of the common-channel construction. The module V
has dimensions (1,1,2), with bases p_0,p_1,p_2,q_2 and actions

```
p_0 a=p_1,       p_1 a'=p_2,       p_1 c=q_2.
```

All other radical actions, including J, vanish. In particular
p_1h=−q_2≠0 in every characteristic.

The module B_1 has the two directed-quotient elements b and ba',
and the following ideal elements: ε,ε² at positions (0,0) and
(0,1), and 1,ε,ε² at position (0,2). Thus its dimensions are
(2,3,4). Right multiplication gives

```
bc=bd=z_(0,2)(1),       bJ=εJ_(row 0),
```

with the identity a,a' transports and right c,d actions ε,ε² on
the ideal part. These are restrictions of the source algebra actions;
no independent multiplication table is being inferred from dimensions.

## 2. The three-object family has an actual endomorphism loop

Define n:B_1→B_1 by

```
n(b)=z_(0,1)(ε²),       n(ba')=z_(0,2)(ε²),
n(B_1∩J)=0.                                             (1)
```

This is A-linear. On the two quotient basis elements, a' is the only
nonzero quotient action to check, and (1) commutes with it. The actions
c,d send b into J, while ε²c=ε²d=0. All J-actions on the image of
n vanish, and all J-images of b or ba' are killed by n. The remaining
actions are zero or identity transports already covered. Also n²=0.

Every endomorphism of B_1 is determined by the image of its generator
b, which belongs to

```
(B_1)e_1 = kb ⊕ k z_(0,1)(ε) ⊕ k z_(0,1)(ε²).
```

If b maps to λb+uε+vε², the relation bh=0 forces
0=u(ε³−ε²)=−uε², so u=0. Identity and n are actual independent
maps, and therefore

```
End_A(B_1)=k·id ⊕ k·n ≅ k[t]/(t²).                     (2)
```

In particular B_1 is indecomposable. A map B_1→V sends b to a scalar
multiple of p_1. The relation bh=0 then forces that scalar to vanish,
since p_1h=−q_2. A map B_1→S is zero because S e_1=0. Thus

```
Hom_A(B_1,V)=0=Hom_A(B_1,S).                            (3)
```

Both V and S are bricks. For V, commutation with a,a',c forces its
maps on p_0,p_1,p_2,q_2 to be one common scalar. They are distinct
from B_1 and from each other by their dimensions.

Let C=End_A(V⊕B_1⊕S). Equation (3) shows that a radical endomorphism
of B_1 cannot factor through either other summand. Equation (2) shows
that the square of its own radical is zero. Hence n survives in
e_(B_1)(rad C/rad² C)e_(B_1): it is an actual loop.

The common-channel endomorphism algebra surjects onto C by its
top-intertwiner map, with old vertices and the lower-left square-zero
ideal killed. A loop of C lifts to a nonzero class modulo the square
of the full radical at the same vertex: a product of two radical
elements would map into rad² C. Consequently this coefficient family
cannot give a finite-global-dimension common-channel output, regardless
of its Schur determinant. This is a gate on the actual partial family,
not on an arbitrary numerical matrix.

## 3. The two-object family and its actual fiber representation

Remove B_1 temporarily and put W=V⊕S. Directly from the displayed
actions,

```
End(V)=End(S)=k,
Hom(V,S)=0,
Hom(S,V)=k²,                                          (4)
```

where the last two maps send a basis of S to p_2 and q_2. Thus
C=End_A(W) is a two-arrow Kronecker algebra. As a left C-module,
the actual fiber W has dimensions (4,1), and the two coefficient
arrows send the one-dimensional S component to the independent
vectors p_2,q_2 in V. Therefore

```
_C W ≅ (C e_V)² ⊕ C e_S.                              (5)
```

Here C e_V has dimensions (1,0) and C e_S has dimensions (2,1).
This is an explicit left projective generator decomposition. In
particular DW is an injective cogenerator, with right C-projective
dimension one. Its projective cover has source (e_V C)^4 and kernel
(e_S C)^7: the two structural maps from k^4 to k are independent,
so the cover has dimensions (4,8) and kernel (0,7). This finite-pd
calculation alone is not used to infer a reset.

## 4. A general projective-fiber reduction to regular coefficients

The following reduction explains why (5) closes the two-object choice.
For a coefficient family W of right T-modules, set C=End_T(W).
If the actual left C-module W is a projective generator, put

```
T'=End_C(W)^op.
```

Morita theory makes W a right T'-projective generator and gives
End_(T')(W)=C, with the same action of C on the underlying vector
space W. Decompose W using the same coefficient idempotents. Every
Hom space and every composition in the common-channel endomorphism
algebra is unchanged on replacing its original coefficient action by
this T'-action: Section 2 of
`2026-10-24-133042-common-channel-intertwiners-and-coefficient-kernels.md` expresses
the maps as the actual coefficient intertwiners C, together with the
four fixed R-Hom tensor blocks. This describes them as the same
subalgebra of End_R((U⊕V)⊗W), not merely isomorphic dimension tables.

Since add(W)=proj(T'), the generator P⊕E_W has the same additive
closure as P⊕E_(T') in the new common-channel host. Their endomorphism
algebras are Morita equivalent. Therefore every conclusion for regular
coefficients applies to this partial family.

In particular, for singular R the common-channel output has infinite
global dimension: if T' has finite global dimension this follows from
the tilting closure in the common-channel note; if T' is singular it
follows from `/root/graded_realization`'s exact coefficient-functor
theorem in
`2026-10-24-133042-regular-coefficients-preserve-projective-dimensions.md`. That latter theorem is used with
its constructing provenance, without an independent audit here.

For (5), T' is Morita equivalent to the hereditary Kronecker algebra
C, so the first case already suffices. Thus dropping B_1 removes the
explicit coefficient loop but does not repair a singular old host.
This is stronger than merely observing that DW has finite projective
dimension; its load-bearing extra fact is the actual projective-
generator fiber decomposition (5).

## 5. The next specified operation

The image of n is the length-two module Q supported on vertices 1→2,
with a' acting identically and all other radical arrows acting by zero.
Adjoining Q factors the particular loop n as

```
B_1 --n onto image→ Q --inclusion→ B_1.
```

The analysis of the four-object family V⊕B_1⊕S⊕Q is a separate
construction step. The three-object loop obstruction does not silently
extend to it. No global-dimension conclusion for that larger family is
claimed here.

## Canonical implications

The projective-generator fiber reduction extends the singularity boundary in Claim 99 to those partial families. The three cycle ideals have a coefficient loop, while dropping bA yields a projective fiber and cannot repair the old algebra. The image-adjoined successor is recorded in [2026-10-24-135114-image-adjunction-creates-a-nonexact-coefficient-return.md](2026-10-24-135114-image-adjunction-creates-a-nonexact-coefficient-return.md).
