# The even Fibonacci middle strip and derived retraction

Date: 2026-09-08T19:37:35+09:00
Agent: codex /root and /root/boundedness_construction; middle-strip proof independently audited by /root/phantom_presilting; remaining constructions audited by /root
Status: proved/agent

These all-field results isolate the remaining even-Fibonacci construction.
They do not resolve Boundedness. The family, right-module convention and
universal resolution tail are fixed in claim 64. No finite computation
is a dependency of this note.

## The exact inner reduction

Let A=F_(2m), m>=2, in the conventions of [the uniform resolution-tail note](2026-09-08-185819-fibonacci-resolution-tails-and-odd-boundedness.md).
Write a=r_1 and d=r_(2m). Let E be the full subcategory of finite
A-modules on which a is surjective and d is injective. The relation
da=0 makes im d a subspace of ker a.

## Exact reduction

For U in E put

```text
Y=U_1,       Z=ker(a:U_0 -> U_1)/im(d:U_1 -> U_0).
```

Use Y as vertex 0 and Z as vertex 1 of an inner F_(2m-2) module H(U).
For j=1,...,2m-2, its arrow s_j is induced by original r_(j+1):

* If j is odd, original r_(j+1):Y->U_0 has image in ker a, since
  r_(j+1)a=0. Compose with ker a->Z to obtain s_j:Y->Z.
* If j is even, original r_(j+1):U_0->Y vanishes on im d, since
  d r_(j+1)=0. Restrict it to ker a and descend to s_j:Z->Y.

These maps satisfy all inner descending-index relations. For a pair of
consecutive-direction arrows whose outer product vanishes, their induced
inner product also vanishes: either it is the composite through ker a
followed by its quotient, or it is the induced composite on that quotient.
The old indices j+1 retain their ordering and parity difference, so the
relations are exactly those of F_(2m-2).

The subcategory E is extension-closed. For a short exact sequence in it,
surjectivity of a and injectivity of d are preserved by the usual snake
lemma. Moreover H is exact on this exact category. Indeed form the
three-term complexes

```text
U_1 --d--> U_0 --a--> U_1.
```

Their only possible homology is the middle Z. A short exact sequence of
such complexes therefore gives a short exact sequence of their middle
homology spaces. Exactness at Y is automatic. All induced arrow maps are
natural, so this proves exactness as inner modules, not just as spaces.

If U also satisfies the stronger gates

```text
ker a=(rad U)_0,       im d=(soc U)_0,
```

then H(U) has top and socle supported only at its vertex Y. The images
of the inner arrows Y->Z span Z by the radical equality; the common
kernel of the inner arrows Z->Y is zero by the socle equality.

## Coordinates and the extra outer data

Choose vector-space splittings U_0=Y direct-sum Z direct-sum Y, so that
a is projection to the last Y and d is inclusion of the first Y. For
i=1,...,m-1 write

```text
r_(2i)(t)=(t C_i, t A_i, 0),
r_(2i+1)(u,z,t)=z B_i+t J_i,
```

where A_i:Y->Z and B_i:Z->Y are precisely the inner arrows, and
C_i,J_i are endomorphisms of Y. The relations involving C_i and J_i
which are additional to the inner module relations are

```text
B_j C_i=0,       J_j C_i=0,       J_j A_i=0   whenever j>=i.
```

The other middle relations are A_j B_i=0 for j>i, already present in
the inner module. These formulas follow by multiplying the displayed
blocks and distinguish the extra extension data C_i,J_i from the inner
module itself.

For a morphism U->U', write its component at Y as f. Its component at
U_0 necessarily has block matrix

```text
[[f,0,0],
 [g,h,0],
 [t,s,f]],
```

in row-vector conventions. The induced inner morphism is (f,h). Besides
the inner commutation conditions, the equations on the extra data are

```text
f C_i' = C_i f + A_i g,
J_i f = s B_i' + f J_i'.
```

The block t:Y->Y' is unrestricted. Thus H is generally not fully
faithful, and the extra C_i,J_i cannot simply be discarded in an Ext
comparison for an arbitrary U.

## An exact canonical section and its first-extension consequence

There is an exact functor G from inner modules to E, obtained by using
the same Y,Z, setting every C_i=J_i=0, and taking the extreme arrows
to be the specified projection and inclusion. On morphisms use diagonal
blocks (f,h,f) and the component f at vertex 1. One has H G equal to
the identity, up to the canonical coordinate identifications.

For any inner modules V,W, applying G to short exact sequences gives
an injective map

```text
Ext^1_inner(V,W) -> Ext^1_A(GV,GW).                      (1)
```

Indeed if two image sequences are equivalent as A-extensions, their
middle terms and the equivalence maps belong to E; applying H recovers
an equivalence of the original extensions. The same argument sends a
split image sequence back to a split original sequence. Additivity and
compatibility with Baer sum follow from the exact functor.

In particular, a rigid canonical outer module G(V) requires V rigid.
For general U in E there is a natural map

```text
Ext^1_A(U,U) -> Ext^1_inner(HU,HU),                      (2)
```

since every middle term of an extension of U by U remains in E. Neither
surjectivity of (2) nor a higher-extension comparison follows from the
section G: a general U need not be G(HU). In fact the explicit example
below shows that (2) need not be onto. A transfer of full
self-orthogonality remains open.
The exact-category argument here proves (1) only in degree one, since
a higher Yoneda equivalence can use terms outside E. The subsequently
proved derived retraction in the derived-retraction proof below
supplies the missing argument and upgrades the canonical-section
injection to every degree. It also shows |GV|=|V| for every inner V.

## Meaning of the F_4 calculation

For m=2 the inner algebra is F_2, with A_1:Y->Z onto and B_1:Z->Y
injective when the stronger gates hold. Its relation B_1 A_1=0 gives

```text
H(U) is isomorphic to P_0^z direct-sum S_0^(y-2z).
```

This recovers the W,H,Q coordinates in the separate F_4 proof. The
outer second-extension obstruction rules out z>0 even though the inner
module can be self-orthogonal. Thus inner self-orthogonality is not
sufficient for outer self-orthogonality; any useful recursive argument
must respect the direction of implication.

For m=3 the inner algebra is F_4. A module with top and socle at its
vertex 0 need not have its first arrow onto or its last arrow injective.
Consequently the F_4 theorem cannot presently be applied recursively
without first proving a valid self-orthogonality transfer from U to HU.

## General first-extension surjectivity fails

The following counterexample works over every field and belongs to the
subcategory with both stronger top/socle gates. Use outer A=F_8 and
inner F_6, so there are three pairs A_i,B_i. Let

```text
Y=k w direct-sum k e direct-sum k t,       Z=k z.
```

Define the inner module V by

```text
A_2(t)=z,   A_2(w)=A_2(e)=0;
B_2(z)=w;
A_1=A_3=B_1=B_3=0.
```

Every inner relation holds, and the A_i are jointly onto while the B_i
are jointly injective. Define a noncanonical outer U by using the
standard extreme-arrow projection and inclusion on U_0=Y direct-sum Z
direct-sum Y, setting all J_i=0, and taking

```text
C_1(e)=e,   C_1(w)=C_1(t)=0,       C_2=C_3=0.
```

The only nontrivial condition B_j C_i=0 is B_2 C_1=0; this holds
because C_1 kills w. The remaining additional relations hold as well.
Thus U is a well-defined F_8 module of dimension (7,3). The joint
onto/injective properties above give

```text
ker a=(rad U)_0,       im d=(soc U)_0,
```

in addition to a onto and d injective.

There is a valid first-order inner deformation which changes only B_3:

```text
B_3^epsilon(z)=epsilon e.
```

Indeed the relations B_3 A_i=0 hold to first order because every A_i
kills e. There is no relation A_j B_3 with j>3. Every other relation
is unchanged. This deformation represents a nonzero inner first
self-extension: an infinitesimal basis change has zero effect on an
arrow whose original matrix is zero, so it cannot change the nonzero
first-order coefficient of B_3.

This extension does not lift to an outer first self-extension of U.
Any outer extension can be normalized to retain the extreme projection
and inclusion over k[epsilon]/(epsilon^2). The induced inner extension
has the given B_3 coefficient, even after an equivalence of inner
extensions, because the base B_3 is zero. But the outer relation
B_3 C_1=0 would then have linear term

```text
delta B_3 C_1 + B_3 delta C_1 = delta B_3 C_1,
```

which sends z to e and is nonzero. No choice of delta C_1 or other
outer correction can change this contradiction. Therefore

```text
Ext^1_(F_8)(U,U) -> Ext^1_(F_6)(V,V) is not surjective.  (3)
```

This refutes a general lifting theorem even inside the full four-gate
subcategory. It does NOT refute the implication that an outer
self-orthogonal module might have self-orthogonal inner reduction:
the displayed U is not rigid. For example the e component is a direct
summand with zero middle homology, so the separate zero-middle
nonrigidity lemma already gives a nonzero first self-extension of U.

The obstruction in (3) is exactly the genuinely quadratic compatibility
J_j C_i=0 / B_j C_i=0 which an affine-fibre argument would overlook.
An argument at an actually self-orthogonal U would need extra information
from its vanishing groups; arbitrary extension lifting is unavailable.

## An explicit large-middle family whose whole fibre is canonical

Let p=m-1, let Y=T direct-sum W with dim T=dim W=t>0, and let
Z=direct-sum_(i=1)^p Z_i, each Z_i identified with T and W. Take
A_i to map T isomorphically onto Z_i and kill W, and B_i to map Z_i
isomorphically onto W and kill every other Z_j. These data satisfy
every inner relation, have top and socle supported only at Y, and give

```text
dim Z=(p/2)dim Y.
```

Thus a speculative dimension bound dim Z<dim Y fails already when
p=2, and dim Z<=dim Y fails when p>=3.

Nevertheless, every outer U with this specified inner module is
isomorphic to G(V). Indeed B_i C_i=0 makes every C_i kill W, so one
map g:Z->Y can be defined separately on the Z_i to satisfy
A_i g=-C_i for all i. Also J_i A_i=0 makes every J_i have image in W,
so one s:Y->Z can be defined componentwise to satisfy s B_i=J_i for
all i. The outer block matrix

```text
[[1,0,0],[g,1,0],[0,s,1]]
```

is invertible and, by the displayed morphism equations, defines an
isomorphism U->G(V). Thus all the apparent extra data in this fibre
can be removed simultaneously.

For p>=2 the inner V is nonrigid. Keep all A_i fixed and independently
change B_i|Z_i from the identity T->W to 1+epsilon D_i. These p
endomorphism parameters satisfy every relation. A basis change which
keeps the A_i fixed changes all D_i by the same endomorphism, coming
from the difference of its T and W components. The resulting quotient
therefore has dimension at least (p-1)t^2. By (1), every outer U over
this inner V has nonzero first self-Ext. This closes the stated fibre,
including nonzero extra C_i,J_i, and no more general fibre theorem is
claimed.


## Zero middle homology forces first self-Ext

Let A=F_n for even n>=4, over any field. Suppose U is nonzero, the
first arrow a is onto, the last arrow d is one-to-one, and ker a=im d.
Then Ext^1_A(U,U) is nonzero. This does not assume any condition on
the intermediate arrow ranks, nor does it assume self-orthogonality.

Put Y=U_1, y=dim Y, and p=n/2-1. Normalize U_0=Y direct-sum Y, with
a projection to the last Y and d inclusion of the first Y. Every
intermediate even arrow has the form C_i:Y->Y in the first component,
and every intermediate odd arrow has the form J_i:Y->Y acting on the
last component. There are p of each. Besides the extreme-arrow
relations, the only conditions are

```text
J_j C_i=0 whenever j>=i,                               (1)
```

where composition is written in traversal order. Reverse-order products
C_j followed by J_i vanish automatically: the image of C_j is in the
first Y, on which J_i vanishes.

For each i define a descending family of subspaces

```text
A_i=sum_(j>=i) im J_j inside Y.
```

Condition (1) means C_i kills A_i. Consider first-order perturbations
over k[epsilon]/(epsilon^2) which fix a,d and independently choose

```text
delta J_i in Hom_k(Y,A_i),
delta C_i in Hom_k(Y/A_i,Y).                            (2)
```

They satisfy every linearized relation. If j>=i then A_j is contained
in A_i, so delta J_j followed by C_i vanishes. Also J_j followed by
delta C_i vanishes. Therefore

```text
(J_j+epsilon delta J_j)(C_i+epsilon delta C_i)=0.
```

For each i the space in (2) has dimension

```text
y dim A_i + y(y-dim A_i)=y^2.
```

Since each parameter modifies a distinct arrow block, these provide a
linear space of p y^2 independent valid first-order deformations.

Two such normalized deformations define the same first self-extension
only if their difference is an infinitesimal change of bases which
commutes with the two fixed extreme arrows. At vertex 1 write this
change as S:Y->Y. Its vertex-0 change then has matrix

```text
[[S,0],[T,S]],
```

with T arbitrary. The T block acts trivially on all intermediate arrow
parameters. The S block acts by simultaneous commutators with the
C_i,J_i. If E is their simultaneous centralizer in End_k(Y), the space
of such coboundaries has dimension y^2-dim E. It follows that

```text
dim Ext^1_A(U,U) >= p y^2-(y^2-dim E)
                  = (p-1)y^2+dim E.                    (3)
```

This bound is valid even if some of the coboundaries lie outside the
chosen perturbation subspace: its intersection with that subspace has
dimension at most the displayed total coboundary dimension.

Since U is nonzero, y>0, and the identity belongs to E. Thus the right
side of (3) is positive. The proof uses only vector spaces and
first-order extension matrices, so it works over every field.

The statement closes z=dim(ker a/im d)=0 in the even-Fibonacci inner
reduction, including F_8 and beyond where Euler values no longer give
the earlier contradiction. Any remaining self-orthogonal U with both
projective and injective dimension >=2 must therefore have nonzero
middle homology Z.

## The necessary middle-dimension strip

Let A=F_(2p+2), p>=1, over any field. Use the four gates and coordinates
of the inner-reduction note: U_0=Y direct-sum Z direct-sum Y, U_1=Y,
a projection to the last Y, d inclusion into the first Y; internal
even arrows are (C_i,A_i,0), internal odd arrows (0,B_i,J_i), 1<=i<=p.
Write y=dim Y>0,z=dim Z. Assume a is onto, d injective,
ker a=(rad U)_0 and im d=(soc U)_0. Thus the A_i:Y->Z jointly span Z
and the B_i:Z->Y have common kernel zero. Composition is in traversal
order. Relations include

    B_j A_i=B_j C_i=J_j A_i=J_j C_i=0 for j>=i,
    A_i B_j=0 for i>j.

## A universal upper bound on the middle dimension

Let A:Y^p->Z be the sum of the A_i, and B:Z->Y^p have components B_i.
The gates make A onto and B injective. The identity
BA=sum_i B_i A_i=0 implies im B is contained in ker A. Hence

    2z<=p y.                                             (1)

## First-order deformations in the fibre

Set F_i=sum_(j>=i)(im B_j+im J_j), a descending flag in Y. The
relations imply that C_i and A_i kill F_i. Fix all A_i,B_i,a,d and
choose independently

    delta J_i:Y->F_i,       delta C_i:Y/F_i->Y.

Every linearized relation vanishes: im delta J_j is contained in
F_j subset F_i when j>=i, and im B_j,im J_j are in F_i. This gives
p y^2 independent first-order module deformations.

An infinitesimal change of bases which identifies two of these
deformations must preserve a,d and all A_i,B_i. At the two vertices
it has the form

    alpha on Y,
    [[alpha,0,0],[beta,delta,0],[eta,gamma,alpha]] on U_0.

Here (alpha,delta) is an endomorphism of the inner representation V,
beta:Z->Y and gamma:Y->Z are arbitrary, and eta:Y->Y acts trivially
on every intermediate parameter. Since the A_i jointly span Z,
End(V)->End(Y), (alpha,delta)|->alpha, is injective. Thus the active
parameter space has dimension at most y^2+2yz. Its scalar identity
lies in the kernel of the infinitesimal action. The intersection of
the chosen deformation space with all coboundaries has dimension at
most y^2+2yz-1. Therefore

    dim Ext_A^1(U,U)>=(p-1)y^2-2yz+1.                     (2)

No smoothness or algebraic-closure hypothesis is used: Ext^1 is the
space of first-order extension matrices modulo infinitesimal changes
of bases. Consequently a rigid nonzero module obeying the four gates
must lie in the strict strip

    (p-1)y < 2z <= p y.                                  (3)

This is a necessary condition, not an existence statement.

## Equality at the upper edge removes the extra data

If 2z=py, then im B=ker A. Regard C=(C_i) as a map Y^p->Y and
J=(J_i) as a map Y->Y^p. We have BC=sum_i B_i C_i=0 and
JA=sum_i J_i A_i=0. Hence C factors through A, and J factors through B:

    C=A beta,       J=gamma B.

The triangular coordinate changes in the inner-reduction note can
therefore kill all C_i and J_i simultaneously. Thus U is isomorphic
to the canonical section G(V), and Ext^1_inner(V,V) injects into
Ext^1_A(U,U). This is an exact maximal-middle assertion, not merely
the previously checked star family. It does not assert that every
inner module on this dimension edge is nonrigid.

If h=py-2z is positive, the residual data after eliminating beta and
gamma can be represented by maps H->Y and Y->H, where
H=ker A/im B has dimension h. Their composite Y->H->Y is zero because
sum_i J_i C_i=0. This observation alone does not replace the individual
triangular relations or establish an equivalence of module categories.

## The canonical section has a derived left inverse

Let p>=1, A=F_(2p+2), and B=F_(2p), over any field k. Use right modules
and traversal-order path products. Write a=r_1 and d=r_(2p+2). Denote
the two inner B vertices by Y and Z, respectively 0 and 1; its arrow
s_j corresponds to the middle outer arrow r_(j+1).

The exact canonical section G:mod B->mod A has

```text
G(V)_1=Y,
G(V)_0=Y direct-sum Z direct-sum Y,
a(u,z,t)=t,       d(t)=(t,0,0),
r_(2i)(t)=(0,t A_i,0),
r_(2i+1)(u,z,t)=z B_i,
```

for an inner module V=(Y,Z;A_i,B_i), i=1,...,p. On morphisms G uses
diagonal blocks (f,h,f) at vertex 0 and f at vertex 1.

**Conclusions.** For all finite B-modules V,W and all n>=0,

```text
Ext_B^n(V,W) -> Ext_A^n(GV,GW)
```

is split injective. Moreover |GV|=|V| for every V, without imposing
any top or socle restriction. Hence Boundedness for B implies the
summand bound for all self-orthogonal modules of the form GV over A.

## 1. A three-term complex of inner modules

Define an additive functor

```text
K:mod A -> C^b(mod B)
```

as follows. At the inner vertex Y, K(U) has U_1 only in degree zero.
At the inner vertex Z, it is the complex

```text
U_1 --d--> U_0 --a--> U_1
degree -1    degree 0    degree 1.
```

All inner arrows have only their degree-zero component nonzero, where
s_j acts by original r_(j+1). The degree-zero module is therefore just
the restriction of U to its middle-arrow bound quiver, with the vertex
names exchanged. The outer descending relations between middle arrows
give precisely the B relations.

The differential from degree -1 is a B-map: every middle arrow out of
the inner vertex Z has composite d r_(2i+1)=0, and the other required
commutative squares have zero Y component. The differential into degree
1 is also a B-map: every middle arrow into Z has composite r_(2i)a=0.
Finally da=0 is an outer relation. Thus K(U) is genuinely a complex
in mod B, not only a diagram of vector-space complexes.

An A-map f induces K(f) using its component at U_1 in degrees -1 and
1 and its two vertex components in degree zero. This is functorial.
Every term K^q is an exact functor of U: degree zero is restriction to
the middle bound quiver, while degrees -1 and 1 are the exact vector
space functor U->U_1 tensored with the inner simple S_Z.

## 2. Passage to bounded derived categories

Apply K to each term of a bounded complex X^r of A-modules and take
the total complex. With q the internal degree -1,0,1, one convention is

```text
Tot(KX)^ell = direct-sum_(r+q=ell) K^q(X^r),
d_Tot = K(d_X) + (-1)^r d_K.
```

Naturality makes the two component differentials commute, so this sign
gives d_Tot^2=0. The construction respects chain homotopies and mapping
cones. If X is acyclic, each of the three rows K^q(X) is acyclic by
termwise exactness. The bounded double-complex filtration then shows
Tot(KX) acyclic. Thus totalization descends to a triangle functor

```text
K:D^b(mod A) -> D^b(mod B).                              (1)
```

The exact functor G also extends to bounded derived categories.

For an outer U with a onto and d one-to-one, the only cohomology of
K(U) is in degree zero. It has Y=U_1, Z=ker a/im d, and precisely the
induced middle-arrow actions defining the earlier inner reduction H(U).
Consequently K(U) is naturally identified with H(U) in the derived
category via standard truncation. This requires no functorial choice
of vector-space complements for a general U.

## 3. Natural contraction on the canonical section

For G(V), the degree-zero B-module K^0G(V) splits naturally as

```text
V direct-sum (S_Z tensor Y) direct-sum (S_Z tensor Y).
```

The second summand uses the first Y inside G(V)_0, and the third uses
the last Y. The two differentials are identities onto/from these
summands. Hence there is a natural chain decomposition

```text
K G(V) = V[0]
         direct-sum [ S_Z tensor Y --1--> S_Z tensor Y ]_(-1,0)
         direct-sum [ S_Z tensor Y --1--> S_Z tensor Y ]_(0,1).
```

Naturality follows directly from the diagonal definition of G on maps.
Projection to V and inclusion from V compose to the identity, and the
two remaining identity disks have their standard natural contracting
homotopies. For bounded complexes of V's, totalization yields the same
natural homotopy equivalence (the disk parts totalize to cones of
identity maps). Therefore

```text
K G is naturally isomorphic to Id on D^b(mod B).         (2)
```

Applying Hom into shifts, the map induced by G

```text
Hom_(D^b B)(V,W[n]) -> Hom_(D^b A)(GV,GW[n])
```

has the left inverse induced by K and (2). For modules and n>=0 this
is exactly the claimed split injection on Ext. This is a faithful
derived functor with a retraction; it is NOT asserted to be fully
faithful. The extra Hom and Ext groups upstairs need not vanish.

## 4. The indecomposable count needs no top/socle gates

The earlier block calculation for an endomorphism of GV gives its
vertex-0 matrix as

```text
[[f,0,0],
 [g,h,0],
 [eta,s,f]],
```

with (f,h) an endomorphism of V, and conditions A_i g=0 and s B_i=0.
Its component at the outer vertex 1 is f. Taking (f,h) is a surjective
algebra map

```text
End_A(GV) -> End_B(V),                                  (3)
```

split by the diagonal maps defining G. Its kernel has f=h=0 and thus
consists of strictly lower triangular three-by-three block matrices.
The cube of this ideal is zero. It is therefore contained in the
Jacobson radical and induces an isomorphism of semisimple quotients in
(3). Their numbers of simple factors coincide. By Krull--Schmidt this
gives |GV|=|V|.

Equivalently, the nilpotent kernel shows that G preserves
indecomposability, while H G=Id on modules shows that G reflects
isomorphism classes. Together these facts give the same count.

If the A_i are jointly onto and the B_i jointly injective, then the
conditions A_i g=0 and s B_i=0 force g=s=0. In this special case the
kernel consists only of eta:Y->Y and is square-zero. These stronger
gates improve its nilpotence index but are unnecessary for the count.

## 5. Consequences and exact boundary

If GV is self-orthogonal, every positive self-Ext of V vanishes by the
split injections. If B satisfies Boundedness, then

```text
|GV|=|V|<=2=n(A).
```

In particular the proved F_4 result closes all canonical-section
modules over F_6. More generally this excludes canonical-section
amplification of a summand-count counterexample whenever the inner
module already satisfies the bound. It also applies to any entire
outer fibre previously shown to be isomorphic to the canonical section.

The converse self-orthogonality implication is false: the canonical
section of the F_2 projective P_0 has dimension (5,2) over F_4, and
the separate explicit F_4 proof gives nonzero second self-Ext for it.
Thus the derived retraction does not provide a derived equivalence.

For arbitrary U in the four-gate category, (1) gives maps in every
degree from outer Ext to Ext of H(U), but (2) applies only to the
canonical G images. The already recorded F_8 example shows that such
a map need not be onto in degree one for a noncanonical U. Nothing here
asserts that arbitrary outer self-orthogonality descends to H(U), or
settles Boundedness for every remaining even Fibonacci algebra.

## Canonical implications

For a self-orthogonal U over F_(2p+2) with pd U,id U>=2, put
y=dim U_1 and z=dim U_0-2y. Then (p-1)y<2z<=py. At the upper
edge U is canonical and descends, preserving its summand count, to
a self-orthogonal F_(2p)-module. The F_4 theorem therefore closes
this edge and every canonical section over F_6. A minimal even-index
counterexample must be noncanonical and satisfy 0<py-2z<y; in
particular y>=3. The arbitrary inner Ext map is not surjective, but
its explicit counterexample is nonrigid. Transfer at an actually
self-orthogonal noncanonical module remains open.
