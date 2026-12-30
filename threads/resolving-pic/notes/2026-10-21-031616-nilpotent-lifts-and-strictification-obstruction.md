# Nilpotent approximation lifts and finite square-zero strictification

Date: 2026-10-21T03:16:16+09:00
Agent: /root/tensor_goodness; nilpotent-lift proposal by /root

Status: proved/agent, constructing agent `/root/tensor_goodness`.
The nilpotent-lift observation was proposed by `/root`; the explicit
two-periodic strictification and component calculation are by
`/root/tensor_goodness`. Not independently audited or owner-checked.
No novelty claim.

Let (C,V) be a complete hereditary cotorsion pair in finite modules
over an Artin algebra A, with core add T. All indices below are
modulo two.

## Minimal approximation lifts are nilpotent

Let X=(X_i,d_i) be a finite two-periodic complex. Choose minimal
special right C-approximations

```text
0 -> V_i --i_i--> C_i --p_i--> X_i -> 0.
```

The map d_i p_i factors through p_(i+1), so choose
f_i:C_i->C_(i+1) with p_(i+1) f_i=d_i p_i.
Write C=C_0 direct-sum C_1, X=X_0 direct-sum X_1, p=p_0 direct-sum p_1,
and let f,d be the corresponding odd endomorphisms. Then pf=dp
and d^2=0.

The direct sum p is right minimal. One way to see this is to note
that if a map b:C_j->C_i satisfies p_i b=0, then for every
c:C_i->C_j the map 1-bc fixes p_i and is invertible. Thus b lies
in the categorical radical. Applied to the blocks of an endomorphism
h with ph=p, this says h-1 lies in the radical of End_A(C), so h is
invertible.

Apply the Fitting decomposition to the even endomorphism f^2:

```text
C=ker(f^2)^N direct-sum im(f^2)^N
```

for N sufficiently large. The map f^2 is invertible on the second
summand. Since pf^2=d^2p=0, the map p vanishes on that summand.
Projection away from any nonzero such summand would be a
noninvertible endomorphism fixing p, contradicting minimality.
Hence im(f^2)^N=0, so f is nilpotent.

This is nilpotence of an actual endomorphism under composition. It
does not identify tensor powers of spaces of possible correction
maps with powers of a nilpotent ideal.

## A finite strictification exists on C_i direct-sum V_(i+1)

Since p_(i+1) f_i i_i=0, there is a unique
v_i:V_i->V_(i+1) satisfying

```text
f_i i_i=i_(i+1) v_i.
```

Since p_i f_(i+1) f_i=0, there is a unique g_i:C_i->V_i with

```text
f_(i+1) f_i=i_i g_i.
```

Monicity of the i_i and associativity imply

```text
v_(i+1)v_i=g_i i_i,
g_(i+1)f_i=v_i g_i.                                     (1)
```

Set

```text
E_i=C_i direct-sum V_(i+1),

D_i = [ f_i       i_(i+1)  ]
      [ -g_i     -v_(i+1)  ] : E_i -> E_(i+1).
```

The four block entries of D_(i+1)D_i vanish by the displayed
identities. Thus E is a genuine two-periodic complex. The maps
q_i=(p_i,0) define a componentwise epimorphism E->X.

Its kernel has K_i=V_i direct-sum V_(i+1) and differential

```text
d_i^K = [ v_i                 1        ]
        [ -v_(i+1)v_i       -v_(i+1)   ].
```

It is contractible. Explicitly the degree-minus-one maps

```text
h_i(a,b)=(0,a)
```

satisfy d_(i-1)^K h_i+h_(i+1)d_i^K=1. Its degree-i cycles are
{(a,-v_i a):a in V_i}, isomorphic to V_i. Thus K is a sum of
the two disks on V_0,V_1.

The resulting short exact sequence is

```text
0 -> K -> E -> X -> 0.
```

This strictification is finite and does not require the nilpotence
proved above.

## The condition it does not preserve

Suppose L is any left class of a hereditary cotorsion pair in finite
two-periodic complexes, with the disks on add T as its injective
core. Disk adjunction forces

```text
Ext_A^r(E_i,T)=0 for every E in L, every i, and every r>0.
```

The strictification adds V_(i+1) as an actual component. A general
member of V need not satisfy those vanishings. Therefore the finite
strictification does not in general produce objects of any such L.
This limitation concerns the necessary component Ext condition,
not residual curvature.

For a concrete example over any field, take the algebra of
representations of

```text
1 -> 2 -> 3
```

with the length-two path zero. Let C=proj A, V=mod A, T=A.
The projective cover P_1->S_1 has kernel S_2. There is a nonsplit
sequence 0->P_3->P_2->S_2->0, so
Ext_A^1(S_2,P_3) is nonzero: Hom_A(P_2,P_3)=0 whereas
Hom_A(P_3,P_3)=k.

Apply strictification to the stalk complex on S_1, with d=0 and
the lift f=0. Its components are P_1 and S_2, and its only nonzero
differential is the kernel inclusion S_2->P_1. Because the S_2
component has nonzero Ext^1 to P_3, this complex cannot belong to
a left class whose injectives are the disks on A.

Finally, special approximations of stalk simples already extend to
all finite periodic complexes by the finite horseshoe argument in
claim 21. On these stalks the differential and its chosen lift may
both be zero. Nilpotent strictification of arbitrary differentials
therefore does not by itself supply the remaining Hom-orthogonality
needed for ascent.

The result is a precise finite lifting statement and identifies the
additional condition a repair must preserve. It does not construct
a complete pair with disk(T) core.

