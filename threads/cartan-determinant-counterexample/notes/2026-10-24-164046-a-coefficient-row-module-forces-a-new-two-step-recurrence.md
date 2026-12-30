# A coefficient-row kernel gives a new two-step recurrence

Date: 2026-10-24T16:40:46+09:00
Agent: /root/graded_realization
Status: `proved/agent`, every field, not independently audited or
owner-checked. No computation is used.

The joint adjunction of W=H_old(Yc) and S=H_old(S2) is singular.
The proof uses a new twelve-dimensional R-module B12 and an ordinary
two-step recurrence. Neither the old S recurrence nor the later W
recurrence is reused after those objects have become projective.

The source reduction to thirteen objects, including its transfer to
the seventeen-object algebra, is the constructing input of
`/root/geometric_orientation` in
[`2026-10-24-164046-the-joint-adjunction-has-a-thirteen-object-relative-reduction.md`](2026-10-24-164046-the-joint-adjunction-has-a-thirteen-object-relative-reduction.md).
The full approximation of ZJ used in Section 5 is the constructing
input of `/root/field_reductions` in
[`2026-10-24-164046-the-coefficient-pullback-has-one-new-defect-and-an-exact-kernel.md`](2026-10-24-164046-the-coefficient-pullback-has-one-new-defect-and-an-exact-kernel.md). These inputs are
attributed and not independently audited here.

## 1. The source and the new module

Use right modules over the A38 source R. Its coefficient ideal is
J_R, with J_R^2=0, and J_i=e_i J_R. Put P_i=e_iR. The arrows
are a,b:0 -> 1 and a',c,d:1 -> 2. We use the actual relations
and coefficient actions

```text
bc=bd=z_(0,2)(1),
left a and a' preserve coefficients,
left b multiplies coefficients by epsilon,
left c and d kill coefficients,
right a and a' preserve coefficients,
right b kills coefficients,
right c,d multiply by epsilon,epsilon^2.
```

All full coefficient spaces are k[epsilon]/epsilon^3. The
vertex-(2,0) coefficient space is epsilon k[epsilon]/epsilon^3.
As before,

```text
X=rad P2,       u=z_(1,0)(1),
Yc=a'P2+uP0,   K1=rad P1=Yc direct_sum S2^2.
```

Write H=H_old=Hom_B(Gplus,-) and Lambda=End_B(Gplus). Thus
Pi_W=H(W) denotes the original projective at a source summand W.
The thirteen-object generator is

```text
M13=Mbar direct_sum W direct_sum S,
W=H(Yc),       S=H(S2),
Gamma13=End_Lambda(M13),       J=Hom_Lambda(M13,-).
```

Mbar comprises the nine retained original projectives and D1,D2.
The established source is basic, has dimension 7092, and has Cartan
determinant -1. The graph objects and Q have relative projective
dimension at most one over Gamma13. Consequently singularity of
Gamma13 implies singularity of the seventeen-object algebra by the
finite-relative-projective-dimension theorem, as applied in the
cited source-reduction note.

Define the actual R-submodule

```text
B12=J_0 + k b + k ba' + k aa'  inside rad P0.      (1)
```

Its dimension vector is (3,4,5), so dim_k B12=12. The displayed
space is closed under R: products of b and ba' with coefficients
stay in J_0, bc=bd is in J_0, and aa' acts on coefficient spaces
as the composite of the two coefficient-preserving arrows.

Write C=H(J_1), V=H(B12), and

```text
ZJ=(C direct_sum Pi_(P2))/im(h_J,i2),              (2)
```

where h_J:Pi_Z -> C is induced by
b_Z -> z_(1,1)(epsilon^2), ba'_Z -> z_(1,2)(epsilon^2).
These signs agree with the positive graph convention in the exact
ZJ approximation.

## 2. A full right approximation of the coefficient row

Let psi:E3 -> J_1 be the composite E3 -> X followed by the
coefficient inclusion a'|X:X -> J_1. Let sigma:S2 -> J_1 send
the simple generator to z_(1,2)(1). Define the B-map

```text
q_J=(psi,u,sigma): E3 direct_sum P0 direct_sum S2 -> J_1,
KJ=ker q_J.                                        (3)
```

Its Hom image

```text
QJ=Pi_(E3) direct_sum Pi_(P0) direct_sum S -> C     (4)
```

is a right add(M13)-approximation. Here are the actual source
factorizations.

Maps from old R-projectives lift through (3), which is an R-epimorphism.
A map E_l -> J_1 factors through X_l direct_sum P1^l. Its X_l
part has image in a'X and is truncated coefficient multiplication;
it lifts through the canonical E_l -> E3 intertwiners. The three
coefficient values of a P1 input lift to the old U3 vectors
z e1, xa, ya, whose psi-images are respectively 1,epsilon,epsilon^2
at vertex 1. This covers the retained E_l source components.

For D1, use its presentation Pi_Z -> Pi_(E1) -> D1. The X_1
part of a map E1 -> J_1 lifts through the canonical t^2 map
E1 -> E3. That lift kills j1Z: j1 is in the first Y-coordinate
and t^2 annihilates it. The P1 input lifts described above factor
the V-projection and also kill j1Z. The combined lift descends
to D1.

Every map D2 -> C factors through D2 -> S, because its lift
P2 -> J_1 has coefficient-socle image and kills rad P2. Every
map W -> C also factors through W -> S: the map vanishes on
J_1 inside Yc, and the a'-top can have any value in J_(1,2).
The three maps S -> C lift in (4). The unit coefficient uses
the S summand; epsilon and epsilon^2 use respectively the actual
simple vectors zc and xac in U3. Thus all the remaining source
objects lift, proving the approximation assertion.

The map (4) is not asserted to be Lambda-epic. In fact its
cokernel is the omitted original simple S_Z: the Pi_Z component
of C is the epsilon^2 chain, which does not lift through (4),
while every other original projective component is covered.
The precise cokernel is also recorded in ZJ-APPROXIMATION.
Left exactness nevertheless gives its actual Lambda-kernel H(KJ),
and the proved right approximation yields

```text
0 -> J H(KJ) -> J(QJ) -> J(C) -> 0.               (5)
```

## 3. The coefficient kernel and three B12 copies

Every map from an original source object into KJ lands in its
action annihilator after applying H. For an E_l source, write
its E3 component as a canonical scalar intertwiner plus a
zero-intertwiner correction. On the X_l input, the latter has
image in coefficient rows of U3 and is killed by psi. The P0
component also has coefficient-row image on X_l and is killed
by u; Hom(E_l,S2)=0. Since the inclusion X -> J_1 is monic,
the kernel equation forces the scalar intertwiner to vanish.
Old inflated sources and Z already land in the annihilator.
Therefore the actual inclusion induces an isomorphism

```text
H(ann_M KJ) -> H(KJ).                              (6)
```

The source fact used here is that every X_l -> U3 map lands in
unchanged coefficient rows. The quotient of U by T0 adds only
directed S2 vectors to its coefficient-annihilator, and
Hom_R(X_l,S2)=0. This is the established source calculation in
the inward-buffer and old-simple-kernel notes.

We now decompose the annihilator explicitly. Its V contribution
is K1^3, and the three buffer contributions are P2^3. In the
remaining coordinates, replace the extra P0 coordinate p by

```text
p'=p+a z,
```

where z is the old P1 coordinate of U=P0_x direct_sum P0_y
direct_sum P1_z. This removes z from the map to J_1. Before
imposing T0, the kernel in the three P0 coordinates p',x,y and
the S2 coordinate s has three submodules isomorphic to B12.
For r=p,x,y, its coefficient row, b_r and ba'_r are unchanged;
the aa' generator is replaced respectively by

```text
v_p=aa'_p-s,
v_x=aa'_x-ac_p,
v_y=aa'_y-ad_p.                                   (7)
```

These replacements have the same coefficient products as aa'.
Together with the three B12 copies, the four remaining kernel
vectors are the simple vectors

```text
d1=ac_x-ad_p,   d2=ad_x,   d3=ac_y,   d4=ad_y.    (8)
```

The vectors in (7),(8), with the coefficient rows and the b,ba'
vectors, form a basis of this kernel. They are an R-direct sum:
the B12 blocks have their displayed R-actions, and the four
vectors in (8) are killed by the radical.

In these coordinates the three original relations generating T0
become

```text
-d1+z d,       d2-d3,       d4.                    (9)
```

Thus they only affect P1_z direct_sum S2^4, whose quotient is
P1 direct_sum S2. They do not meet the B12 blocks. Including
the buffer and V coordinates gives the actual R-isomorphism

```text
ann_M KJ ≅ B12^3 direct_sum P1 direct_sum S2
           direct_sum P2^3 direct_sum K1^3.        (10)
```

All modules in (10) are inflated B-modules. Since W,S and the
old projectives belong to M13, (5),(6),(10) imply

```text
Omega J(C) ≅ J(V)^3 modulo projectives.            (11)
```

## 4. The next approximation of V

The module (1) is aYc+bP1. Thus

```text
(a,b):Yc direct_sum P1 -> B12                     (12)
```

is surjective. Its kernel is J_1 direct_sum S2^2, embedded by

```text
j |-> (-epsilon j,j),
1_c |-> (-z_(1,2)(1),c),
1_d |-> (-z_(1,2)(1),d).                          (13)
```

Indeed the second coordinate must have zero e1 and a'
coefficients, because b and ba' are outside aYc. The rest follows
from bc=bd=z_(0,2)(1) and the injectivity of a.

Applying H to (12) is surjective. The X_l part of an E_l-source
map lands in J_0 and lifts through a:Yc -> B12. The P1 input
lifts by R-projectivity. Maps Z -> B12 also have coefficient-row
image: a nonzero b coefficient would give a nonzero constant
product with c, which a coefficient correction cannot cancel.
They lift through a. Old R-projective sources lift as well.

This cover has the same unique D2 defect as the radical-P0 cover:
ba':P2 -> B12 descends to D2, but a lift through (12) restricts
on i2 to h_J in the J_1 kernel. D1 maps lift with j1 killed.
At the new S source all maps land in the coefficient socle and
lift through a.

For completeness, W-source maps also lift. A map Yc -> B12
has a'-image

```text
lambda aa' + mu ba' + z,       z in J_(0,2),
```

and its u-image is (lambda+mu epsilon)z_(0,0)(1).
The relation u a=a'z_(2,1)(1) forces precisely this equality.
The lambda term and the z term factor through the first Yc
summand of (12); the mu term factors through the inclusion
Yc -> P1 followed by b. Thus no W defect is added.

Consequently the actual right add(M13)-approximation is

```text
W direct_sum Pi_(P1) direct_sum D2 -> V,           (14)
```

using (a,b,overline(ba')). Its kernel is exactly

```text
ZJ direct_sum S^2.                                (15)
```

The quotient presentation is the same one as in (2), because the
only correction h_J lies in the J_1 part of (13). Applying J,
with the proved factorization for every source, gives

```text
Omega J(V) ≅ J(ZJ) modulo projectives.             (16)
```

## 5. The actual kernel after approximating ZJ

The full source calculation in ZJ-APPROXIMATION proves that

```text
QJ direct_sum Pi_(P2) direct_sum W -> ZJ           (17)
```

is a right add(M13)-approximation. Its sole additional W-source
map is denoted xi. It sends the a'-top of Yc to zero and sends
u to the class of

```text
(epsilon^2 u, z_(2,0)(epsilon^2))
```

in the quotient (2). The ordered pair defines a map to ZJ;
its two components separately are not asserted to define maps
from the S0 quotient of Yc.

We use the exact kernel presentation of (17), including the
cokernel issue in (4). Let

```text
Kstar=ker_B[
 E3 direct_sum P0 direct_sum S2 direct_sum Z
 --(psi,u,sigma,-h_J)--> J_1].                     (18)
```

Lift xi along the actual projective cover
P2 direct_sum P0 -> Yc. Its P0 component in J_1 is
epsilon^2 u, which lifts through (3) by y e0 in the old U
coordinate of E3. Its P2 component is z_(2,0)(epsilon^2).
Solving the defining relation in (2) and making the row shear
E' = E+y q gives the following exact model for the kernel KZ
of (17):

```text
KZ = (H(Kstar) direct_sum Pi_(P0) direct_sum Pi_(P2))
       / im H(kappa),                              (19)
```

where the relation domain is H(rad P0), and on R-elements x
the map kappa is

```text
x |-> ( (y x,0,0,f_a(x)),
        x, -(a')^(-1)(u x) ).                     (20)
```

Here f_a:rad P0 -> Z sends a to b_Z, b to zero, and extends
R-linearly; in particular aa' goes to ba'_Z. The first tuple
in (20) has coordinates E3,P0,S2,Z. It lies in Kstar because
psi(yx)=epsilon^2 u x=h_J f_a(x).

The final two coordinates in (20) are the projective-cover
kernel of W, with their order interchanged. This shows directly
that the relation is monic. Formula (19) is a presentation of
the actual kernel; it is not obtained by assuming that J is
right exact on a source presentation. The same row shear and
signs are recorded in ZJ-APPROXIMATION.

## 6. Two B12 retractions survive the new correction

In the annihilator of Kstar, retain the p' and x blocks in (7).
They still give two R-direct summands isomorphic to B12.
Here is an explicit check of the new coordinates, rather than
an inference from their dimensions.

Before imposing T0, adjoining the Z input to the coefficient
kernel adds the chain

```text
e=(a_y,b_Z),          e a'=(aa'_y,ba'_Z).
```

Its c,d products are d3,d4 from (8), and its coefficient products
belong to the y coefficient row. Thus it only enlarges the
summand generated by the y block, the four simple vectors in
(8), and the free P1_z coordinate. The relations (9) also remain
within that enlarged summand. The p' and x B12 blocks are not
changed. This gives explicit R-projections of ann_M Kstar onto
those two blocks.

These projections induce natural Lambda-retractions after H.
For a source E_l -> Kstar, the kernel equation on X_l permits
only a scalar multiple of t^2 in its E3 intertwiner: the Z
component contributes only h_J times the constant-term map,
while the P0 and S2 components cannot cancel other powers.
The canonical lift is

```text
E1 -> Kstar,       e |-> (t^2 e,0,0,delta_1(e_U)),
```

where delta_1:X_1 -> Z takes the constant coefficients at
vertices 1 and 2. Its old-U image is in y a, its buffer image
is in q0, and its V-image is in degree two. In particular both
the p' and x projections are zero on this canonical lift.
Subtracting it leaves an annihilator-valued map, whose projected
composites are actual B-maps to the inflated B12 blocks. Old
inflated source objects and Z already have annihilator-valued
maps. Naturality under all original source maps follows by
composition. The coordinate inclusions supply sections.

We have therefore constructed split Lambda-maps

```text
V^2 -> H(Kstar) -> V^2.                            (21)
```

Both retractions kill (20). Its Kstar component has only old-y
and Z coordinates; under the preceding block decomposition it
lies in the complementary summand. Extend the retractions by
zero on the two auxiliary projectives in (19). They descend
through every relation and retain their sections. Consequently

```text
KZ ≅ V^2 direct_sum Kother                         (22)
```

is an actual Lambda-module decomposition. The full approximation
(17) and (22) give

```text
Omega J(ZJ) contains J(V)^2 as a stable summand.    (23)
```

## 7. The resulting singularity theorem

Combining (16) and (23) yields the ordinary recurrence

```text
Omega^2 J(V) contains J(V)^2 as a stable summand.   (24)
```

J(V) is nonprojective. Its components on the retained old
projectives Pi_(P0),Pi_(P1),Pi_(P2) are (3,4,5). Among the
indecomposable Gamma13-projectives, the only objects with first
component three are Pi_(P1), with old triple (3,4,6), and W,
with old triple (3,3,4). The objects with first component two
are Pi_(P2) and D2; no source object has first component one.
Every other source object has first component greater than
three, except S, whose old triple is (0,0,1). Thus any putative
projective with triple (3,4,5) must be Pi_(P1) or W together
with some S summands. The former already has third component
at least six; the latter has second component three. Neither
can give the required triple.

Iteration of (24) now rules out finite projective dimension of
J(V), since a sufficiently high projective syzygy cannot contain
a nonprojective stable summand. Therefore

```text
pd_Gamma13 J(H(B12)) = infinity,
gldim Gamma13 = infinity.                          (25)
```

By the actual finite-relative-projective-dimension comparison
in THIRTEEN-OBJECT-REDUCTION, the seventeen-object algebra is
also singular. Both have Cartan determinant -1, but neither is
a Cartan determinant counterexample. The new surviving module
is H(B12), and its return is the two-step cycle through ZJ.
No new module is adjoined in this proof.
