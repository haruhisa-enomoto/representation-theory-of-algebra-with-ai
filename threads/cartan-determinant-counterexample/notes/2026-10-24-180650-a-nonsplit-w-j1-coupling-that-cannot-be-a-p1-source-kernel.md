# A nonsplit W--J1 coupling that cannot be a P1-source kernel

Date: 2026-10-24T18:06:50+09:00
Agent: /root/field_reductions
Status: `proved/agent`, over Q; not independently audited or
owner-checked. No computation is used.

This is a concrete extension construction and an obstruction to its
use as a submodule of a sum of copies of P1. It is separate from the
returned-module proofs in
[`2026-10-24-180650-exact-returns-for-the-enlarged-quotient-kernels-w-and-j1.md`](2026-10-24-180650-exact-returns-for-the-enlarged-quotient-kernels-w-and-j1.md).

## 1. An explicit nonzero extension

Use the exterior source R, and write J1=e1J and W=k a' direct_sum J1.
Let u=z_10(1). The projective cover of W is

```text
0 -> rad P0 --kappa-> P2 direct_sum P0 --(a',u)-> W -> 0,
kappa(v)=(-(a')^(-1)(uv),v).
```

Define the R-map f_b:rad P0->J1 by

```text
f_b(a)=0,           f_b(b)=z_11(xy),
f_b(ba')=z_12(xy),
```

and zero on aa',ac,ad_a and the entire coefficient row J0.
This is R-linear. The only products requiring attention are
bc=z_02(1) and bd_a=z_02(y); their images are zero, while
z_11(xy)c=z_12(xyx)=0 and z_11(xy)d_a=z_12(xyy)=0.
Coefficient products also give zero on both sides, and the
a' product is the displayed value on ba'.

Push out the projective cover along f_b. Concretely put

```text
E_b=(J1 direct_sum P2 direct_sum P0)
    / { (f_b(v),-kappa(v)) : v in rad P0 }.
```

It gives an actual exact sequence

```text
0 -> J1 -> E_b -> W -> 0.                           (1)
```

The class is nonzero. Every map P0->J1 kills b, since its value
on e0 is a coefficient vector and right b acts by zero on J1.
The P2 coordinate of kappa(b) is also zero, because ub=0.
Thus every map P2 direct_sum P0->J1 composed with kappa kills b,
whereas f_b(b) is nonzero. The extension class of (1) is
therefore not a coboundary.

## 2. The inclusion into P1 detects every nonzero class

Let i:J1->P1 be the coefficient-row inclusion, and D0=P1/J1.
Any map W->D0 kills J1: vertex 0 of D0 is zero, the arrow a
then kills the entire vertex-1 coefficient row, and a' kills
the vertex-2 coefficient row. Its value on the remaining
generator a' is arbitrary in the three-dimensional vertex-2
space of D0. All three possible directions lift to maps
W->P1: use the inclusion W->P1 for the a' direction and the
composites W->S2->P1 with images c,d_a for the other two.

Hence Hom_R(W,P1)->Hom_R(W,D0) is onto. The long exact
sequence from 0->J1->P1->D0->0 gives an injection

```text
i_*:Ext^1_R(W,J1) -> Ext^1_R(W,P1).                (2)
```

Every map J1->P1 has image in J1 and is left multiplication
by a unique element t in T. Indeed annihilation by the
coefficient ideal excludes directed top components, the
identity a,a' transports identify its three component maps,
and commutation with right x,y makes the common map T->T
right-T-linear. Thus

```text
Hom_R(J1,P1)={ i composed with L_t : t in T }.       (3)
```

If j:J1->P1^r is monic, at least one component t of (3) is
a unit. Otherwise every t lies in I, and the nonzero xy
coefficient vector is killed by every component. For a unit
t, L_t is an automorphism of J1, so (2) implies that pushing
out any nonzero class in Ext^1(W,J1) along that component
remains nonzero.

## 3. The source-kernel obstruction

Suppose a nonsplit extension

```text
0 -> J1 -> E -> W -> 0
```

admitted a monomorphism E->P1^r. Its restriction gives a
monomorphism j:J1->P1^r. Since the map on J1 extends to E,
pushing the extension out along j gives the zero class.
But Section 2 supplies a unit component of j, and that
component detects every nonzero class. This is a contradiction.

Therefore no nonsplit extension of W by J1 can embed in any
finite direct sum P1^r. In particular the explicit E_b in
(1) cannot be used as the kernel of a quotient P1^r->D0.

This is an obstruction to this particular extension operation,
not to arbitrary proper-row submodules of J1^r or to source
projectives of other types. It explains why merely placing a
nonzero W--J1 extension inside a larger P1 evaluation source
is not an available repair.
