# The image-adjoined inward buffer has a new old-simple survivor

Date: 2026-10-24T14:56:19+09:00
Agent: /root/graded_realization (constructing); /root (recording)

Status: proved/agent over every field, not independently audited or
owner-checked. No computation or additional image adjunction is used.

The actual inward-buffer modules are constructed in
[The inward projective-buffer action](2026-10-24-145619-inward-projective-buffer-breaks-the-old-source-lift.md).
The added module and its determinant-preserving role were proposed by
`/root`. The independent constructing Hom/Cartan calculation is
[`2026-10-24-145619-loop-image-adjunction-gives-a-negative-unimodular-loopless-algebra.md`](2026-10-24-145619-loop-image-adjunction-gives-a-negative-unimodular-loopless-algebra.md), due to `/root/geometric_orientation`.
This note supplies the actual old-X approximation and its new split
functor summand; it does not import a previous survivor theorem.

## 1. The enlarged source and its maps

Continue with right modules over the fixed A38 source. Put

```text
U=P0_x⊕P0_y⊕P1_z,
rho(x,y,z)=vx+epsilon v y+uz,
X=rad P2,       I=ker rho,
v=z20(epsilon),       u=z21(1).
```

The buffer uses A(x,y,z)=(az,x,0), and

```text
tau0=(-ac,0,d),
tau1=(ad,−ac,0),
tau2=(0,ad,0),       T=span{tau0,tau1,tau2}⊂I.
```

It has S6=k[t]/t^6 modules E_l, l=1,...,6, with

```text
E_3|R=(U/T)⊕P2^3⊕P1^3,
ann_M E_3=(U/T)⊕P2^3⊕K1^3,
E_l/E_lM=X_l⊕P1^l,       X_l=X/t^lX.               (1)
```

For l≥3, X_l=X. The quotient map E_3→X uses rho on its U/T
summand and is zero on all other summands.

Let Y=P0/aP1, with basis e0,b,ba', and adjoin the inflated module
Z=rad Y. Write zeta=b and zeta'=ba' for its two basis vectors, so
Z has dimension vector (0,1,1) and a' is the identity. Its map to X is

```text
j:Z→X,       j(zeta)=z21(epsilon^2),
             j(zeta')=z22(epsilon^2).              (2)
```

This is injective, with image t^2X. Let
Gplus=R⊕E_1⊕...⊕E_6⊕Z, LambdaPlus=End_B(Gplus), and
H=Hom_B(Gplus,-).

The displayed X_l representations give

```text
Hom_R(X_l,X)=t^max(0,3-l) k[t]/t^3,
Hom_R(X_l,Z)=k delta_l,                            (3)
```

where delta_l is zero at vertex 0 and extracts the constant
coefficient at vertices 1 and 2. In particular j delta_l is
multiplication by t^2 on X_l. Also

```text
Hom_R(X_l,S2)=0,
Hom_R(Z,S2)=0,
Hom_B(E_l,S2)=0.                                   (4)
```

The last equality follows from (1) and Hom_R(P1,S2)=0.

## 2. The actual X approximation and its pullback module

The map

```text
q:E_3⊕Z→X,       q(e,z)=bar_rho(e_U)+j(z)           (5)
```

is a right add(Gplus)-approximation. To prove this with actual maps,
an old projective map to X lifts to U and then through U→U/T⊂E_3.
For a source E_l, its X_l part in (3) is supplied by the canonical
scalar maps E_l→E_3. Its P1^l part lifts through the same old
projective cover U→X. Finally every Z→X map is a multiple of j.
These statements prove H-surjectivity of (5); no minimality claim
is needed.

Let KX=ker q and put

```text
P=rho^(-1)(jZ)=I+(ya)R⊂U.                          (6)
```

Since j is injective, the Z coordinate of an element of KX is uniquely
determined by its U/T coordinate. This gives the actual R-module
identifications

```text
KX|R=(P/T)⊕P2^3⊕P1^3,
ann_M KX=(P/T)⊕P2^3⊕K1^3.                         (7)
```

The first coordinate w in P/T represents the pair
(w,−j^(-1)rho(w)) in E_3⊕Z. The action on this coordinate lands in
I/T; its quotient by that image is the new Z contribution. In
particular (7) is not a claim that this action splits.

## 3. The new coefficient cancellation and its exact return

There is a canonical B-map

```text
r:E_1→KX⊂E_3⊕Z,
r(e)=(t^2e,−delta_1(e_U mod E_1M)),                (8)
```

because bar_rho(t^2e)=j delta_1(e_U). The actual first restriction is
U6,1=Y⊕(P1/dR)⊕P2. On its Y summand multiplication by t^2 is
zero and delta_1 is zero. On the P1/dR summand, multiplication by
t^2 maps z to ya z in U/T; its kernel is precisely dR before
passing to P1/dR. On the P2 summand it maps injectively into the
first buffer P2 of U6,3. It is injective on the V_1=P1 component
as well. Consequently

```text
ker_B r=Y.                                        (9)
```

For completeness, the natural projection E_3→E_2 induces the exact
B-module sequence

```text
0→Y→E_1 --r→KX→F2→0,
F2=ker(E_2→X/t^2X).                               (10)
```

Its surjectivity follows by lifting an E_2 element to E_3: the
remaining X image lies in t^2X=jZ and is cancelled uniquely by Z.
Its kernel is the image t^2E_3 with that determined Z coordinate,
which is exactly r(E_1). We do not assert that applying H makes
(10) exact at H(F2). The survivor below comes directly from (5).

## 4. A different simple class in P/T

In P/T the vectors xac and zd have the same class because tau0
vanishes. Call that class s. It is nonzero: none of the other two
relations tau1,tau2 can cancel the zd coordinate of tau0. Both
representatives are terminal simple S2 vectors, so sR≅S2.

There is an R-linear retraction p:P/T→S2 given on representatives by

```text
p(w)=coefficient_(x ac)(w)+coefficient_(z d)(w).    (11)
```

It kills tau0,tau1,tau2 and sends s to one. To prove R-linearity,
the condition rho(w) in jZ at vertex 1 forces x_a=z_e1=0:
the epsilon and unit coefficients must vanish, while only the
epsilon^2 coefficient is allowed. At vertex 0 it also forces the
two e0 coefficients to vanish. These are the only directed-path
coefficients whose right radical products can produce xac or zd.
Products involving J remain in J. Thus (11) kills P rad R and
defines the asserted map to S2.

Extend p to the R-map

```text
p_ann:ann_M KX→S2
```

by zero on the other summands of (7). This map need not extend to a
B-map on KX. Its section is nevertheless an actual B-map S2→KX:
in E_3⊕Z it sends the generator to

```text
(xac,−zeta')=(xac,−ba').                           (12)
```

Equation (2) makes its q-image zero. Both components are annihilated
by the radical and by the action ideal, and p_ann takes it to one.

The retraction (11) is not the former last simple projection on I/T.
The added map j changes the pullback from I/T to P/T and supplies
this new class; its Z component in (12) is essential.

## 5. All enlarged-generator maps respect this retraction

Let f:E_l→KX be a B-map. Its component to E_3 has an induced
scalar intertwiner

```text
p_l in Hom_S6(Z_l,Z_3).
```

Faithfulness of the evaluation action on the image modules gives
the canonical scalar map and the zero-intertwiner correction blocks,
as in the inward source construction. On the X_l source quotient,
the equation qf=0 reads

```text
p_l:X_l→X  +  c j delta_l = 0                     (13)
```

for some c in k. Here the correction to the E_3 U-block contributes
zero. Indeed such a correction factors through X_l→U6,3.
The J-annihilator of U6,3=(U/T)⊕P2^3 is the direct sum of its
J-rows and simple S2 path summands: T consists only of simple path
vectors and has zero intersection with J. Since Hom_R(X_l,S2)=0,
every such map has image in the J-rows, killed by bar_rho. The
V-source blocks do not enter the X_l equation.

Equation (3) now forces p_l=−c t^2. Let pi_l1:E_l→E_1 be the
natural quotient map. A scalar multiple of r pi_l1 has exactly
this induced intertwiner and the required Z component. Subtract it
from f. The remainder has zero induced intertwiner in its E_3
component, so it has image in ann_M KX.

Such a remainder composes to zero under p_ann because it would
otherwise give a B-map E_l→S2, contrary to (4). The canonical
part r pi_l1 also gives zero after p_ann on maps from old
projectives. Its old-U image lies in (ya)P1, where (11) vanishes;
its other images lie in the buffer P2 and in the V components,
on which p_ann is zero. Therefore

```text
p_ann f alpha=0
for every old projective P and every alpha:P→E_l. (14)
```

For the new inflated source Z, every map Z→KX lands in the
annihilator, and its composite with p_ann is zero by Hom_R(Z,S2)=0.
This handles the added generator, rather than ignoring its maps.

## 6. The actual LambdaPlus summand and infinite tail

Define a componentwise map H(KX)→H(S2) by postcomposition with
p_ann at old projective summands, and by zero at E_1,...,E_6,Z.
The target components at those new objects are zero by (4).
Old-to-old precomposition respects the R-map p_ann. Precomposition
from a new source into an old source produces a map from that new
object to S2 and is zero. The reverse direction is covered by (14)
and its Z counterpart. Both-new target components are zero.
Thus this is an actual LambdaPlus-module homomorphism.

Applying H to the section (12) gives its section. Hence H(S2) is
an actual direct summand of H(KX).

Finally H(S2) is the old simple at P2, and the old cover gives an
exact sequence 0→H(X)→H(P2)→H(S2)→0, since all new-source
components of H(S2) vanish. Combining this with the actual right
approximation (5) gives

```text
0→H(KX)→H(E_3)⊕H(Z)→H(P2)→H(S2)→0.              (15)
```

The three displayed middle modules are projective. The nonprojective
simple H(S2) therefore occurs as a direct summand of its second
kernel. This proves pd_LambdaPlus H(S2)=infinity and
gldim LambdaPlus=infinity over every field. No minimality of (15)
is needed.

Together with the separate Hom/Cartan construction, this settles the
specified ten-simple, loopless, determinant-minus-one candidate as
singular. The proof uses the new pullback section (12); it neither
infers termination from the removed old socle sector nor imports the
previous common-action survivor. No further image is adjoined here.

## Canonical implications

The actual enlarged approximation kernel contains the same old simple as a Lambda-direct summand. Consequently the ten-simple negative-unimodular loopless algebra has infinite global dimension over every field. Intermediate Hom-exactness at F2 remains explicitly unasserted; it is not used in this conclusion.
