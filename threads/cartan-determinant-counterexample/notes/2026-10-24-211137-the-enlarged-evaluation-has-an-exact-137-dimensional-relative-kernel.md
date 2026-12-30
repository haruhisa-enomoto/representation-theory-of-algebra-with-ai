# The enlarged evaluation gives a different remaining kernel

Date: 2026-10-24T21:11:37+09:00
Agent: /root/graded_realization

The enlarged bimodule and corrected module were proposed by /root; the source maps are co-developed with /root/field_reductions and /root/geometric_orientation.
Status: `proved/agent` for the exact maps and kernel reduction below;
global dimension is open. Not independently audited or owner-checked.
No computation or module search is used.

This note preserves the new incoming operator and the actual remaining
kernel. It does not apply the earlier zero-operator or coefficient-row
projection obstructions. The relative middle term contains an object
not yet a generator, so the displayed sequence is not labeled a
projective resolution.

## 1. The actual enlarged source

Keep the fixed R, M and old balanced modules. Put

```text
D=P1/(Irow direct_sum kc direct_sum kd),
N=D direct_sum Z_b,
L=D_k(Z) tensor_k N,
B++=R semidirect (M direct_sum L),
ML=LM=0.
```

Here D_k(Z) is the k-linear dual left module of the a' chain Z.
This uses the Z quotient of X_i, not the whole X/IX. The enlarged
coefficient modules are

```text
F_i++=U_i(first) direct_sum N(first) direct_sum O_i(second).
```

The old M action is unchanged; L acts by the actual evaluation
O_i->X_i->Z and takes values in the appended N. The inflated old
source summands are unchanged. The fixed host is constructed in
[`2026-10-24-211137-adding-an-ideal-active-evaluation-preserves-the-cartan-cofactor.md`](2026-10-24-211137-adding-an-ideal-active-evaluation-preserves-the-cartan-cofactor.md).
Its inflated-target quotient agrees with the old F_i quotient.

Write Q=Qa and let H_new be the amalgamation of J_y and D along
their common Q_y submodule. Let

```text
L2=P0/(J0,ac,ad),
H0=H_new direct_sum L2.
```

The actual W31 pushout gives 0->H0->W->R0->0, with action image
N=D direct_sum Z_b and quotient W/N=E. Its q generator is annihilated
and lifts the b map. The corrected old-M action on p is

```text
free coefficient j -> epsilon(j)y in Q_y,
C(r) -> epsilon(r)y_2,
all B(v),D(s),buffer coordinates -> 0.           (1)
```

The new L action of p is onto N. It kills q,H0. These exact action
conditions define the case in this note. In particular the old
B(v)->Z_b map is absent; putting it back changes the operator equations.

The full reduced radical cover is

```text
(a,eta):P1 direct_sum W -> R0,
K=ker(a,eta)=P1_external direct_sum H0 as R-modules.             (2)
```

Choose the R-coordinates (t,h)|->(-t,p t+h) in this kernel, so its
evaluation action has the positive p sign used below.
The proof of fullness is unchanged: old maps lift through (a,b), b
factors through q in W, and W maps factor E and use its exact
E->R0 formula. The action in K is the p action, up to a harmless
common sign, and

```text
ann K=J1_external direct_sum S2_c direct_sum S2_d direct_sum H0.
                                                               (3)
```

## 2. The actual operator from F2++

Let g denote the directed generator of D, so
g z_1j(t)=epsilon(t)y_j and gc=gd=0. There is an actual B++-map

```text
r:F2++ -> K
```

with values

```text
first old P1 generator -> g in D inside H_new,
first old P0_x generator -> -y_0 in Q_y,
other old P0 and buffer generators -> 0,
appended N -> N inside H0 by identity,
second old P1 generator -> external P1 generator,
other second coordinates -> 0.                  (4)
```

These maps descend through the actual U2 quotients. In particular
the three Axy relations xac,yac+xad,yad are killed because the y
chain has zero c,d action. On the old M image, the free coefficient
relations give the first line of (1). The source vector
C*=(-x tensor aa',c) maps to y_2, while all its radical translates
map to zero; this gives the second line of (1). The D* family and
B(v) map to zero. On the new L image, (4) is the identity on N
and uses the same second-coordinate quotient to Z. Hence both
evaluation compatibilities hold simultaneously.

Every incoming F_i++ operator into K has at most one scalar:
its annihilator quotient is an R-map X_i->Z_external. The a equation
kills radical coefficient values and a' identifies the two remaining
values, giving precisely the augmentation-chain scalar.

No nonzero such scalar exists for F1++. Its x-P0 coordinate is
Y=P0/aP1, and every Y->H0 has zero top image since a is injective
on H0 at vertex 0. Also H0 c=0. The old C* vector in U1 therefore
maps to zero under every first-coordinate correction, whereas
compatibility with (1) would require the scalar times y_2. This
forces the scalar to vanish; in particular the required value
-y_0 cannot descend through Y.

For i=2,3,4,5, the values (4) descend through their stated source
quotients. The actual coefficient quotients to the second level,
with identity on appended N, give maps F_i++->F2++ whose composites
with r have scalar one. Thus r supplies all their operator classes.
W-source maps into K have zero operator, since modulo M+L their
external component factors E->P1 and is coefficient-valued.

## 3. The two simple-source corrections are necessary

After subtracting the operator maps, an incoming map into K is
annihilator-valued. Its external J1 component lifts into the second
old-P1 coefficient row of F2++, which is annihilated by M+L.
The external c,d simple components do not have that lift: in the
second P1 of F2 the images under rho are x,y, nonzero in X2.
Thus these vectors carry old M action. Treating their inclusions
as maps from inflated S2 would be incorrect.

Add two genuine inflated simple-source maps to external c,d. Then
the actual relative map

```text
q_K:H0 direct_sum F2++ direct_sum S2^2 -> K       (5)
```

uses inclusion, r, and those two external inclusions. It is B++-epic:
r covers the external P1 and H0 covers the internal coordinate.
It is also full on all chosen sources. Operators factor through r;
residual external J1 factors through its second coefficient row;
residual c,d factors through the added S2^2; the remaining map lands
in H0. This proves Hom-surjectivity by actual maps.

H0 is not asserted to be in the chosen generator. Thus (5) is a
relative factorization, with an unresolved ordinary source cover
still required for a projective-resolution step.

## 4. Exact kernel of the relative map

Use the actual R-decompositions

```text
U2=P1 direct_sum Axy direct_sum Y direct_sum P2^3,
O2=P1 direct_sum Axy direct_sum Y.
```

To lie in ker q_K, the second-P1 coordinate in F2++ can contain
only c,d; the two added simple coordinates are their negatives.
No second-P1 coefficient vector is allowed, since the H0 coordinate
has zero external component. Define the actual submodule

```text
T2*=U2(first) direct_sum
     (Axy direct_sum Y direct_sum S2_c direct_sum S2_d)(second).
                                                               (6)
```

Its old M action is the restriction of the F2 action into U2. Its
new L action is zero, because every displayed second input maps
to zero under X2->Z. The appended N is a separate inflated summand.

Let a_U:U2->D inside H0 be the first-coordinate map in (4). For
u in U2, n in N, o in Axy direct_sum Y, and scalars lambda,mu,
the exact kernel embedding is

```text
(u,n,o,lambda c,mu d) |->
(-a_U(u)-n,
 (u,n,o+lambda c+mu d),
 (-lambda,-mu)).                                (7)
```

The three outputs are respectively in H0, F2++, and the two
simple-source summands. Formula (7) is R-linear; evaluation
compatibility follows from (4) and the fact that (5) is a B-map.
It gives an actual B++-isomorphism

```text
ker q_K = T2* direct_sum D direct_sum Z_b.        (8)
```

Here dim U2=90, dim(Axy plus Y plus S2^2)=40, and dim N=7.
Thus dim ker q_K=137. The first proposed map without the two S2
corrections would have had a 135-dimensional ordinary kernel but
was not full. That proposal is replaced by (5)--(8).

Applying the chosen represented Hom functor gives the exact sequence

```text
0 -> H(T2* direct_sum D direct_sum Z_b)
  -> H(H0) direct_sum H(F2++) direct_sum H(S2)^2
  -> H(K) -> 0.                                 (9)
```

Only the latter two middle terms are known projective from the
generator list. No projectivity of H(H0), H(T2*) or H(D) is asserted.

## 5. The next compatibility remains an actual module problem

There are new W->H_new maps reaching the directed g top. On the
quotient E, examples send p to g and h2 to -Q_y, or q to g and
h1 to Q_y. These are consistent with E's coefficient and c,d
relations. They must be included when constructing a full H0 cover;
old projective source maps alone are not enough.

An apparent lift of a_U through these W maps has a concrete
compatibility defect. Lifting the first P0_x value through the
L2 top h sends the old B(x)=x tensor b vector to h b in Z_b.
The old-M action (1) has no Z_b output, while the corresponding
second input of T2* has zero new-L action. Hence this proposed
lift is not a B++-map. It cannot justify splitting T2* from the
next projective kernel.

The exact new handoff is therefore (5)--(9), together with this
specific B(x) lift defect. Neither finite global dimension nor a
new infinite return has been proved for this corrected operation.
