# Every attachment in the fixed corrected F2 construction is removable

Date: 2026-10-24T21:52:48+09:00
Agent: /root/graded_realization and /root

The source projections are constructing inputs from /root/field_reductions; the source and operator maps are those of /root/geometric_orientation.
Status: `proved/agent`, over Q, not independently audited or
owner-checked. No computation or family search is used.

This result keeps the current B++, H0, N, quotient E, five coefficient
objects and inflated generator list fixed. It closes changes to the
evaluation action that retain the specified full corrected F2
approximation. It is not a statement about arbitrary relative evaluation,
arbitrary source quotients, or arbitrary kernels of a similar dimension.

## 1. Fixed objects and the source projection

Use the notation and actual full cover q0 from
[`2026-10-24-213841-a-full-generator-cover-returns-the-radical-in-the-enlarged-evaluation.md`](2026-10-24-213841-a-full-generator-cover-returns-the-radical-in-the-enlarged-evaluation.md).
In particular

```text
H0=Hy plus L2,       N=D plus Z_b <= H0,
H0/N=Q_u plus Q_h,   Q=Qa,

Q0=P0 plus J plus W^2 plus Z0 plus Z^2,
q0:Q0 -> H0.
```

The two Q summands are Hy/D=Jy/Q_y and L2/Z_b. The module J retained
in Q0 is (I/I^2,T/I^2,T/I^2), not the full coefficient row J1.

The fixed source for the relative kernel is

```text
T=T2*=U2(first) plus (Axy plus Y_z plus S2_c plus S2_d)(second),
U2=P1 plus Axy plus Y_z plus P2^3.                       (1)
```

New L acts zero on T. The following actual B++-maps are supplied by
[`2026-10-24-215248-the-first-projective-summand-splits-from-the-corrected-kernel.md`](2026-10-24-215248-the-first-projective-summand-splits-from-the-corrected-kernel.md):

```text
T = P1_inflated plus T_red,
pr_1:T -> P1,
b:T -> S2^3.                                           (2)
```

The map b projects the three first buffer P2 summands to their tops
and kills all other coordinates. The reason these are B++-maps is
specific to (1). Every active second input evaluates to zero in the
first P1 coordinate: free T orbits contribute their augmentation,
and the active I,x,y inputs have zero augmentation. All buffer action
images lie in rad P2=X, so the three buffer-top projections also
kill the action image. These statements concern the actual evaluation
action, not merely the R-direct-sum decomposition.

Write A2 for the old-M image inside the first U2 of F2++. Its known
quotient is

```text
U2/A2 = X2 plus S2^3,       X2=S0 plus J.               (3)
```

The additional L-image is the appended N and does not alter (3).

## 2. An attachment factorization theorem

Let a:T->H0 be an actual B++-map which is zero on the displayed
second coordinates in (1). Assume its first-coordinate map satisfies

```text
a(A2) <= N.                                           (4)
```

Then there are actual B++-maps nu:T->N and lambda:T->Q0 such that

```text
a = iota_N nu + q0 lambda.                            (5)
```

Here is an explicit construction. First use the full cover q0 on the
inflated P1 source to choose a lift lambda_1:P1->Q0 of a|P1. Such a
lift can also be written on the five basis directions of H0 at vertex
1: g lifts through the annihilated q:P1->W followed by beta; u,y
lift through J; the a,b directions in L2 lift through the two Z
summands. Consequently

```text
a' = a-q0 lambda_1 pr_1
```

is an actual B++-map and is zero on the first P1 summand.

Let pi:H0->Q_u plus Q_h be the quotient. By (4), pi a factors the
quotient (3). Every R-map X2->Q^2 has zero vertex-zero component.
Indeed S0 has no map into the a-injective Q, and an R-map J->Q kills
the x,y images in J_1 by the c,d equations. Its a equation then kills
J_0=I/I^2. Thus the images under pi a of the vertex-zero generators
of Axy and Y_z are zero. Since these two modules are generated at
vertex zero, their entire pi a images vanish.

On each first buffer P2, pi a factors its simple top S2. Choose its
two terminal values in Q_u plus Q_h, and lift them to the actual
socle vectors

```text
u_2 in Hy,       h aa' in L2.                         (6)
```

They are annihilated by the whole radical of R and by M plus L.
Hence they define a B++-map s:S2^3->H0. This map lifts through q0:
u_2 lifts to the terminal constant vector of J, and h aa' lifts
to the terminal vector of the Z_a summand. Let lambda_b:S2^3->Q0
be this lift. Subtract q0 lambda_b b as well.

The resulting map

```text
a''=a-q0(lambda_1 pr_1+lambda_b b)
```

has zero image in H0/N on the first P1, on Axy plus Y_z, on all
three buffers, and on the second coordinates. These exhaust (1).
Its image therefore lies in N. Since a'' is a B++-map and N is an
actual submodule, it corestricts to a B++-map nu:T->N. Taking
lambda=lambda_1 pr_1+lambda_b b proves (5).

There is no assertion that the first Axy or Y coordinate projection
is B++-linear. The proof only subtracts the actual maps in (2);
the remaining map corestricts to N after its quotient is shown to
vanish. This distinction is necessary because evaluation couples
those coordinates.

## 3. Why actual corrected operators satisfy the hypothesis

Keep the underlying R-extension

```text
0 -> H0 -> W -> R0 -> 0
```

and the underlying R-module of W from the fixed construction. Consider
a B++ action on it with all the following properties:

1. H0 is inflated, W(M plus L)=N, and the identified quotient W/N is
   the fixed inflated E.
2. The q generator is annihilated and gives the same map P1->W lifting
   b:P1->R0. The action is still square-zero over the fixed B++.
3. For K=ker(P1 plus W->R0), there is the actual full relative cover
   H0 plus F2++ plus S2^2 -> K. Its F2++ map has second-P1 component
   equal to the external P1 identity, zero on the other second
   coordinates, appended-N component equal to the identity, and an
   R-linear first-coordinate map a_U:U2->H0. The two displayed simple
   maps to external c,d are actual inflated source maps. Fullness is
   part of this hypothesis; it cannot be inferred from dimensions.

These are the exact corrected-operator and kernel-type conditions,
not a claim that every action with quotient E has them.

The same ordinary kernel equations as before give

```text
ker[H0 plus F2++ plus S2^2 -> K]=T plus N,
H0-component of its inclusion = -(a+n),               (7)
```

where a is a_U on the first U2 and zero on the second coordinates.
This is an actual B++-kernel. In particular a:T->H0 is a B++-map.

The actual F2++ operator forces (4): its image on the first evaluation
submodule A2 is the image of an ideal-action vector in K. Since the
target action is the W action, this image belongs to N. Thus a(A2)
is contained in N. No additional grading, nilpotence estimate, or
coefficient calculation is needed for this implication.

The factorization (5) therefore holds for every action satisfying
these stated conditions. In the obstruction space of the earlier note,

```text
Hom_B(T,H0)/(iota_N Hom_B(T,N)+q0 Hom_B(T,Q0)),         (8)
```

every such attachment has zero class.

## 4. The full cover and recurrence remain valid

The map q0 remains a full generator cover for any action in Section 3.
All coefficient objects and inflated sources are unchanged. Maps from
the changed W to an inflated target are exactly maps from its unchanged
quotient E. Thus the source factorizations proving the Hy and L2
covers are unchanged, including the two maps alpha,beta:W->D through
E. Likewise (a,eta):P1 plus W->R0 is full: the old b lift remains q,
and its only changed-source Hom calculation is the same E->R0 one.

Pull back (7) along q0. Formula (5) permits the two actual shears
of the N and Q0 coordinates proved in Section 6 of
`2026-10-24-213841-a-full-generator-cover-returns-the-radical-in-the-enlarged-evaluation.md`. They remove the T attachment.
The remaining pullback only uses the fixed inclusions N<=H0 and
the fixed maps of q0. Its explicit decomposition is still

```text
ker[Q0 plus F2++ plus S2^2 -> K]
 = T plus R0 plus Q^2 plus rad Z0 plus W^2 plus Z.      (9)
```

The W^2 summand in this formula has the current action. It remains a
projective represented object because W is in the current generator.

For completeness, H(R0) cannot become projective under these changes.
The source E is indecomposable with residue field Q. Every endomorphism
of W induces an endomorphism of E, and the kernel consists of maps
into N. Such a map kills N, because N=W(M plus L) and N(M plus L)=0;
this endomorphism ideal is square-zero. The image algebra in End(E)
contains the identity and is local with residue Q. Hence End_B(W)
is local. W is therefore still split indecomposable and is distinct
from the fixed other generator summands.

Evaluation of a hypothetical projective H(R0) at the inflated R
summand gives R0 as a sum of the source annihilators. R0 is
indecomposable, as proved in the earlier full-cover note. None of the
fixed annihilators is R0. The changed annihilator of W is also too
large: it contains H0 plus qR, and eta(qR)=bR has dimension 10,
whereas eta(H0)=0. Consequently

```text
dim ann_(M+L) W >= dim H0+dim bR = 13+10=23,
dim R0=18.                                           (10)
```

Here bR has dimension vector (2,3,5), directly from xT at vertex0,
b plus xT at vertex1, and ba' plus T at vertex2. The fixed coefficient
annihilators contain U_i plus N and have dimension at least 41;
the dimensions of the other fixed indecomposable inflated summands
are different from 18. This excludes projectivity of H(R0).

The two full projective steps and (9) now give

```text
Omega^2 H(R0) = H(T) plus H(R0) plus H(Q)^2 plus H(rad Z0)
```

modulo projectives. Nonprojectivity and the finite-projective-dimension
inequality imply pd H(R0)=infinity. Thus every actual action satisfying
Section 3 has an endomorphism algebra of infinite global dimension,
regardless of whether its separately computed Cartan determinant is
-1. No Cartan formula is assumed for unspecified actions.

## 5. Scope of the resulting construction boundary

Moving a correction from N into the u row of Hy is insufficient when
it is supported on the split first P1. Its full-cover lift is already
available. Terminal buffer corrections are likewise removed by the
actual S2 top projections and terminal lifts. Vertex-zero corrections
on the remaining first coordinates are forced into N by (3)--(4).

Accordingly a successor cannot escape this proof while retaining all
of the fixed quotient, host, and corrected-operator/kernel-type
hypotheses in Section 3. It must change at least one of them, for
example the source quotient and its Hom-to-Q behavior, the actual
relative kernel, or the action products supporting the source
projections. This is a necessary construction change, not a sufficient
condition for finite global dimension.
