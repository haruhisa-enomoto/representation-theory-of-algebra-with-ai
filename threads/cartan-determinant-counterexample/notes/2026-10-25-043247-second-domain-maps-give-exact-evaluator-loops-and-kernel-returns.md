# Exact evaluator loops and returns from a variable second domain

Date: 2026-10-25T04:32:47+09:00
Agent: `/root/graded_realization`.
Coauthor construction: `/root` proposed the stable cross-block obstruction
and the return from new second-domain maps to A. The fixed opposite-corner
source and its factorization maps are the supplied constructions cited
below. `/root/geometric_orientation` constructs the separate application
with D=W_l. Status: `proved/agent` over Q, not independently audited or
owner-checked. No computation is used.

## 1. The fixed first source and the variable algebra

Fix positive m and the actual opposite-corner sequence

```text
0 -> K=B_b -> U=U_m --q--> W=W_m -> 0.
```

Its source is
[OPPOSITE-CORNER-PUSHOUT-AND-Z-BOUNDARY.md](2026-10-25-032359-an-opposite-corner-pushout-reverses-the-incoming-hom-defect.md).
In particular q is a categorical radical morphism and

```text
Hom_R(W,U)=[add R](W,U).                                (1)
```

The ordinary and path-source lifting facts for U are in
[EVALUATOR-SIMPLE-AND-FIRST-SOURCE-COVER.md](2026-10-25-032359-the-identity-domain-source-has-full-first-source-and-simple-covers.md).
The attached-row maps used below are in
[A-APPROXIMATION-AND-DEGREE-OBSTRUCTION.md](2026-10-25-032359-the-identity-domain-construction-has-incompatible-projective-dimension-bounds.md).
They are ordinary maps between the fixed R-modules; their new Hom
exactness will be proved where it is needed.

Let D be any nonzero finite-dimensional right R-module. Define

```text
M_D=Hom_k(D,K),       B_D=R semidirect M_D,
E_D=U(first)+D(second),       (u,t)theta=(theta(t),0),
G0=R+Z+S2,       G_D=G0+E_D,
Gamma_D=End_(B_D)(G_D),       H=Hom_(B_D)(G_D,-).
```

The first summands are inflated. We have actual identities

```text
E_D M_D=K,       ann_(M_D) E_D=U,       E_D/E_D M_D=W+D. (2)
```

All assertions below concern this fixed q, fixed G0, and full
k-linear evaluation. They do not assert a classification for arbitrary
first sources or arbitrary evaluation bimodules.

## 2. The complete evaluator loop space

Full evaluation forces every endomorphism of E_D to have the form

```text
lambda id + [ a q   b ],       a:W->U, b:D->U,
            [  0    0 ].                               (3)
```

Indeed, comparing an endomorphism with all rank-one maps D->K
first kills its lower-left block. The remaining evaluation equation
forces one scalar on D and on K. Subtracting that scalar leaves
an upper-left map vanishing on K, hence factoring through q.

Since q belongs to the categorical radical, every a q belongs to
rad End_R(U). Products of sufficiently many such maps are zero.
A product of the zero-scalar matrices in (3) has upper-right block

```text
(a_1 q)...(a_(n-1) q)b_n.
```

Thus their ideal is nilpotent. The quotient is k, so E_D is split
indecomposable, with radical exactly the zero-scalar matrices.
Its nonzero M_D action distinguishes it from every summand of G0.

Let `[G0](D,U)` denote the subspace of maps factoring through a
finite direct sum of the inflated modules P0,P1,P2,Z,S2. Then

```text
e_E(rad Gamma_D/rad^2 Gamma_D)e_E
       = Hom_R(D,U)/[G0](D,U).                          (4)
```

Here and below the identification is the actual map which sends b
to the upper-right matrix in (3). To prove (4), first observe that
every upper-left map a q factors through inflated R by (1). As an
E_D endomorphism this is a composition E_D->R^n->E_D of radical
maps, so it vanishes modulo rad^2 Gamma_D.

The product of two zero-scalar matrices has upper-right block
a q b'. This factors through R by (1). A product through a
summand of G0 has upper-right block factoring through that summand.
These are all possible intermediate indecomposables of the basic
generator. Conversely every factorization D->G0'->U gives an
actual product E_D->G0'->E_D: use the second quotient on the left
and the annihilator inclusion on the right. Both maps are radical,
since the two indecomposables are distinct. This proves both the
kernel and the surjectivity in (4).

If the right side of (4) is nonzero, the one-dimensional evaluator
simple has a self-extension and infinite projective dimension.
The literature implication is the strong no-loop theorem for a
one-dimensional simple, Igusa--Liu--Paquette, arXiv:1103.5361v1,
Theorem 2.2. This is the same supplied theorem and local source
locator used in
[E-F-SIMPLE-AND-QUOTIENT.md](2026-10-25-005812-an-actual-new-vertex-loop-closes-the-original-encoded-negative-unit.md),
Section 4. No inference from singularity of an algebra quotient
is used.

## 3. Looplessness supplies the full U presentation

Assume now that the right side of (4) is zero. The fixed ordinary
cover of U is

```text
p_U:P_W->U,
ker p_U=J_U=X+J_(1-f)+S2^(m-1).                        (5)
```

All G0 maps into U lift p_U by the supplied actual path and socle
lifts. Maps W->U factor R by (1), so they lift as well. Every map
D->U now factors G0 by (4), and therefore lifts p_U. Since every
map E_D->U factors the inflated quotient W+D, this proves that
(5) is full for G_D. In particular

```text
0 -> H(J_U) -> H(P_W) -> H(U) -> 0                     (6)
```

is an actual projective presentation. This fullness is a consequence
of the vanishing of the exact loop space; it is not an additional
unproved lifting assumption on D.

## 4. The full attached-row cover for an arbitrary second domain

Let n=m+1 and use the fixed maps t_i:W->A for 0<=i<=m. The map
t_0 is W->A; for i>0, t_i sends the i-th tower head to d and is
zero on Q_A. Put

```text
psi_i=t_i q:U->A,       Psi=sum psi_i:U^n->A,
C_A=ker Psi.                                           (7)
```

The supplied attached-row calculation proves that these maps cover
all G0->A maps and all W->A maps. Its directed head classes are
independent modulo precomposition by maps W->U->W. This input
depends only on the fixed first source.

The precise space of new second maps is

```text
F_A(D)=coker[Hom_R(D,U^n) --Psi--> Hom_R(D,A)].           (8)
```

Choose representatives delta_1,...,delta_s of a k-basis of (8).
Using s=0 when that space is zero, define

```text
Theta_D:E_D^(n+s)->A
```

by the first-only maps t_i q on its first n copies and by the
second-only maps delta_j on its last s copies. This is a full
right add(G_D)-approximation. The G0 and first-W maps are covered
by (7). Every D->A map is a sum of the delta_j and a map lifting
through Psi. Such a lift D->U^n is an actual zero-scalar map
E_D->E_D^n, so it factors through Theta_D.

The map is right minimal. On the first W coordinates, the supplied
independent directed head classes force the first n residue
coordinates of any endomorphism fixing Theta_D to be the identity.
On the second coordinates, the quotient (8) forces the same for
the last s coordinates. More invariantly, the n+s displayed maps
form a basis modulo precomposition by rad End(E_D); a residue
matrix fixing this basis is the identity and hence invertible.

This same argument identifies its kernel without assuming that
the kernel is inflated. For a map E_D->ker Theta_D, the component
endomorphisms of E_D have scalar operators lambda_i. The first-W
head equations force the first n scalars to be zero. The second
equation then reads

```text
sum_j lambda_(n+j) delta_j in Psi Hom_R(D,U^n),
```

so (8) kills the remaining scalars. All maps from the inflated G0
are already annihilator-valued. Consequently

```text
H(ker Theta_D)=H(ann ker Theta_D)=H(C_A)+H(U)^s.          (9)
```

The last equality comes from the literal inflated decomposition
of the annihilator kernel: the first n copies of U satisfy Psi=0,
whereas the last s copies of U map zero under the second-only
maps. Thus the full minimal projective sequence is

```text
0 -> H(C_A)+H(U)^s -> H(E_D)^(n+s) -> H(A) -> 0.        (10)
```

If (4) vanishes, then the denominator in (8) is exactly
`[G0](D,A)`. One inclusion follows from D->U factoring G0; the
other follows because all G0->A maps lift Psi. Thus the two
stable-map tests have an exact common meaning in that case.

## 5. A return criterion with explicit lifting hypotheses

Consider the two fixed ordinary epimorphisms

```text
q_0:P1^2->R0,                ker q_0=J_(1-f)+A,
q_X:U_X+Z+S2^d->X,          U_X=(I tensor_k P0)+P1,
ker q_X=R1+R0+B01^(d-2)+S2.                             (11)
```

Their maps and the displayed kernel graphs were constructed in
the first-source companion cited in Section 1. They are full on
G0 and on the fixed first W. The additional hypotheses for the
variable domain are exactly

```text
(L0) every D->R0 map lifts q_0;
(LX) every D->X map lifts q_X.                          (12)
```

These conditions concern actual maps, not the finite projective
dimension of D over R or over a coefficient algebra. They imply
that (11) remains full for G_D.

Suppose that (4) vanishes, (12) holds, and s>0 in (8). Then
Gamma_D has infinite global dimension.

To prove this, suppose all relevant projective dimensions are
finite and put

```text
a=pd H(A), r0=pd H(R0), j=pd H(J_(1-f)),
x0=pd H(X), u0=pd H(U).
```

The projective cover (10) has nonzero kernel, since it contains
H(U)^s and U is nonzero. Hence a>=1. The first sequence in (11)
then gives r0=1+max(j,a)>=a+1>=2. The second gives x0>=r0+1.
Since j<=r0-1, (6) gives

```text
u0=x0+1>=r0+2.                                        (13)
```

In particular H(U) is nonprojective. Its occurrence in the minimal
kernel (10) forces a>=u0+1. Combining the inequalities yields
r0>=u0+2 and u0>=r0+2, a contradiction. This is a return through
full projective sequences; no direct B-module U summand of the
unreduced kernel is asserted.

## 6. The zero-new-class case and its separate tower condition

When s=0, the preceding immediate U return is absent. There is a
second criterion, with one additional map hypothesis.

The fixed C_A has an actual ordinary sequence

```text
0 -> R0+Ytilde -> C_A -> U^m -> 0,
Ytilde=P2^m/<Y_i z-Y_(i-1)f : 2<=i<=m>.                (14)
```

The explicit presentation and graph map are given in the attached-
row note cited in Section 1. That map lifts each tuple in P_W^m
to C_A. Fullness of p_U, already obtained in Section 3, therefore
proves that (14) is H-exact for the new G_D.

The ordinary sequence

```text
0 -> S2^(m-1) -> P2^m -> Ytilde -> 0                   (15)
```

is full on G0 and W. Require, separately,

```text
(LY) every D->Ytilde map lifts P2^m->Ytilde.             (16)
```

Then pd H(Ytilde)<=1. Under a finite-pd assumption, (13) still
holds: the minimal cover (10) has nonzero kernel H(C_A), since
(14) contains nonzero R0 and H includes the inflated regular R.
Thus a>=1 and r0>=2 exactly as above.

The left term of the H-exact (14) has projective dimension r0,
whereas its right term has projective dimension u0>=r0+2. Hence
pd H(C_A)=u0. Equation (10) now gives a=u0+1, contradicting (13)
and r0>=a+1. Thus the case s=0 is also singular when (L0), (LX),
and (LY) all hold.

The precise boundary is important. A second domain is excluded
if it produces an evaluator loop by (4), or if the stated lifts
and the corresponding second-domain return criterion hold. The
proof does not claim that (L0), (LX), or (LY) holds for every D.
A domain failing one of them creates a new actual approximation
obligation rather than a contradiction with this theorem.

## 7. Constructing application with two independent tower lengths

The separate note
[CROSS-TOWER-MAPS-AND-ATTACHED-ROW-RETURN.md](2026-10-25-043247-two-independent-towers-retain-an-actual-first-source-return.md)
constructs, for every positive l,m, the maps with D=W_l:

```text
Hom_R(W_l,U_m)=[add R],
dim F_A(W_l)=l+1,
W_l->X maps factor terminal S2,
W_l->R0 maps have actual P1^2 lifts.
```

These are supplied cross-length constructions, not an inheritance
from l=m. They verify (4)=0, (L0), and (LX), with s=l+1>0.
Section 5 therefore proves infinite global dimension for this
entire specified two-tower operation, independently of its Cartan
sign. No condition (LY) is needed for this application.

## Provenance

Promoted by /root from the frozen constructing proof. Original SHA256: `12d4662c2364fe50445447236e283eda03710126e16b4e34d06c97ec8ef38172`. No independent mathematical audit was performed.
