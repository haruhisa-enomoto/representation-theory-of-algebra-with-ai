# A proper arrow image excludes every rigid tensor-perpendicular input

Date: 2026-09-09T07:15:57+09:00
Agent: /root, with /root/gsc_n2
Origination: /root and /root/gsc_n2 independently obtained the
negative-form obstruction for every tensor-perpendicular input.
/root/gsc_n2 derived the induced-module and actual cokernel formulas;
/root/gsc_n2/tau_orbit_transport_audit independently checked their
module sides, induction, Tor, End and Ext calculations, including the
projective-case guard. The reflection and slope inputs were independently
audited in the preceding canonical checkpoint.
Status: proved/agent. The lead checked the full written proof. No proper-image canonical example is
asserted and no classical conjecture is resolved.

## 1. The actual canonical proper-image setup

Use the minimal n=2 canonical setup of GSC claim 91. Thus T=D(A),
pd_A T=2, W lies in B=T^{perp>0}, pd_A W<=2, W has no injective
summands, and Ext_A^{>=2}(W,W)=0. Put

```text
S=End_A(W)/[injectives],    E=Ext_A^1(W,W).
```

Assume S is the split r-arrow Kronecker algebra. Left S-modules have
arrows Y->X, and the two diagonal E-corners are nonzero. Let
alpha:A->S be the canonical homomorphism. After conjugating the
idempotents, its image is

```text
R=S_s subset S=S_r,
```

with the same vertex idempotents and an s-dimensional arrow subspace.
Assume the image is proper. The local-image Hochschild argument and
the one-arrow grade/generation coupling exclude s=0,1, so

```text
2 <= s < r,    e=r-s>0.                              (1)
```

The canonical source presentation proves Tor_0,1^A(E,E)=0. Because
A->R is onto and R is hereditary, this descends to

```text
E tensor_R^L E=0,
Hom_left-R(E,D(E_right))=Ext_left-R^1(E,D(E_right))=0. (2)
```

The two restricted actions are still the specified canonical actions.
In particular every left R-summand M of E has Hom_A(M,A)=0, and
every left R-summand N of D(E_right) is torsionless with
Ext_A^1(N,A)=0. Restriction to R has not replaced these conditions by
arbitrary bimodule assumptions.

The nondegenerate Euler form in (2) confines each side's indecomposable
dimension vectors to one ray. Both totals are sincere because both
diagonal corners are nonzero; hence every vector on either side is
sincere. The canonical slope inequality and elementary reflection
descent in the [slope proof](2026-09-09-064704-slope-rigidity-and-generalized-kronecker-extraction.md) then show that each indecomposable has quadratic
form one and endomorphism ring k. Consequently every left summand of
E has the same vector (a,b), with

```text
a,b>0,    q_s(a,b)=a^2+b^2-sab=1.                    (3)
```

Indeed vectors on one ray with quadratic form one have the same
positive scaling. The reflection equivalences also give uniqueness of
the split indecomposable with this vector, if isotypy is desired, but
only the dimension statement is needed below. Write

```text
dim_R E_left = h(a,b),     h>=1.
```

Because s>=2, (3) excludes a=b=1 and therefore ab>=2.

## 2. No rigid right S-module satisfies the lifting criterion

Let V be any finite right S-module with

```text
Tor_i^S(V,E)=0,    i=0,1.                            (4)
```

Write v_X=dim V e_X and v_Y=dim V e_Y. The tensor Euler characteristic
for the split r-arrow algebra is

```text
0 = h(a v_X+b v_Y-rb v_X).
```

Thus

```text
b v_Y=(rb-a)v_X.
```

If v_X=0, then v_Y=0 and V=0. Otherwise substitution into the
self-Euler form gives

```text
q_r(V)=v_X^2+v_Y^2-r v_X v_Y
      =(v_X^2/b^2) q_r(a,b)
      =(v_X^2/b^2)[1-(r-s)ab] < 0.                 (5)
```

Since S is hereditary,

```text
dim Ext_S^1(V,V)=dim End_S(V)-q_r(V)>0               (6)
```

for every nonzero V satisfying (4). This excludes every possible
rigid input to claim 96 in the proper-image stratum, not merely the
modules obtained by inducing a particular R-module. No choice of the
additional S-arrow actions on E changes the Euler argument.

This is a restriction derived from the full canonical conditions on
restriction to R. It neither constructs those conditions nor proves
that the proper image is possible.

## 3. The additional arrow terms give exact relative defects

Fix a vector-space complement of the R-arrow space in the S-arrow
space. The two-term tensor complex over R has differential

```text
(E e_X tensor_k e_Y E)^s
   -> (E e_X tensor_k e_X E)+(E e_Y tensor_k e_Y E),
```

which is an isomorphism by (2). The complex over S adds e copies of
E e_X tensor_k e_Y E to its domain. Its kernel is the graph of the
negative R-differential inverse composed with the additional-arrow
differential. It follows that

```text
E tensor_S E=0,
Tor_1^S(E,E) is isomorphic to
     (E e_X tensor_k e_Y E)^e.                       (7)
```

The displayed isomorphism depends on the arrow complement. It is an
isomorphism of outer S-bimodules: both differentials are S-bilinear
for the outer actions. In particular this Tor group is nonzero.

Similarly, the canonical HH_0,1(A,E) vanishings descend to R, so the
R Hochschild arrow differential (E_YX)^s->E_XX+E_YY is an isomorphism.
Adding the remaining arrows gives

```text
HH_0(S,E)=0,
HH_1(S,E) is isomorphic to (E_YX)^e                  (8)
```

as vector spaces. Its dimension is positive: the R Hochschild
isomorphism says s dim E_YX=dim E_XX+dim E_YY>0.
These are exact failures of descent to the full stable endomorphism
algebra; they do not contradict the canonical vanishings over A.

## 4. The natural R-based construction gives an actual first-Ext defect

Choose an indecomposable left R-summand N of D(E_right), and put
V=D N, a right R-module. Write dim N=dim V=(c,d). Reflection gives
End_R(V)=k and Ext_R^1(V,V)=0. The combined source map for the sincere
indecomposable left module N is injective. Dualizing shows that the
right module V is generated at X. Thus its minimal presentation is

```text
0 -> (e_Y R)^t -> (e_X R)^c -> V -> 0,
t=sc-d.
```

Here t is strictly positive in the present canonical branch. To see
this without assuming that every sincere exceptional is nonprojective,
choose a left summand of E with vector (a,b). Equation (2) gives

```text
ac+bd-sbc=0,
t=sc-d=ac/b>0.                                     (9)
```

As an R-bimodule the arrow inclusion has the direct-sum decomposition

```text
S=R + (R e_X tensor_k e_Y R)^e.
```

In particular S is projective as a left R-module. Form
Vtilde=V tensor_R S, a right S-module. Then

```text
pd_S Vtilde<=1,
Tor_i^S(Vtilde,E)=Tor_i^R(V,E)=0,    i=0,1,
Res_R Vtilde=V+(e_Y R)^(ec),
dim_S Vtilde=(c,d+ec).
```

Since V is generated at X, Hom_R(V,e_Y R)=0. Induction-restriction
adjunction therefore gives End_S(Vtilde)=k. Its Euler form is

```text
q_r(Vtilde)=q_s(V)-ec(sc-d)=1-ect,
dim Ext_S^1(Vtilde,Vtilde)=ect>0.                    (10)
```

The ordinary cokernel proof of claim 96 uses rigidity only at its
last step. Without that final hypothesis it still constructs an actual
module C with

```text
C in B,    pd_A C<=3,    C noninjective,
Hombar_A(W,C)=Vtilde,
Ext_A^{>0}(W,C)=0,
Ext_A^{>=2}(C,C)=0,
Ext_A^1(C,C)=Ext_S^1(Vtilde,Vtilde),
dim Ext_A^1(C,C)=(r-s)c(sc-d)>0.                     (11)
```

Thus the natural R-based cokernel has an exact nonzero self-Ext defect
measuring the omitted arrows. No assertion End_A(C)/[injectives]=k
is made; Hombar_A(W,C) being a brick does not establish that claim.

## Canonical implications

For a surjective action the [hereditary extraction](2026-09-09-071557-positive-euler-pairings-and-hereditary-extraction.md)
in claim 97 supplies the desired rigid cokernel.
For a proper arrow image, Section 2 proves that the entire
projective-dimension-one tensor-perpendicular lifting criterion has no
nonzero rigid input. The exact source action from double cosyzygy is
still not proved surjective: backward lifting through I^1->Z_2 retains
the known obstruction in Ext_A^2(I^1,A). None of the deductions here
annihilates that obstruction or asserts an actual proper-image example.

This proves the proper-arrow-image boundary in claim 98. No algebra
computation or data output was used.
