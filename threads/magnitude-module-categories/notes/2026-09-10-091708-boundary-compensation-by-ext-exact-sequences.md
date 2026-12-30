# Boundary compensation from ordinary Ext exact sequences

Date: 2026-09-10T09:17:08+09:00
Agent: Codex (GPT-6)

## Result

Status: `proved/agent`. This new argument has not been independently reviewed
or formalized.

Let A be a basic representation-finite representation-directed algebra over
an algebraically closed field k. Use finite-dimensional right modules. Fix
a primitive idempotent e, its simple module E, and B=A/AeA. The boundary
inequality in primitive deletion has a proof using ordinary module
approximations, Auslander--Reiten duality, and Hom--Ext exact sequences.
It does not require identifying the boundary Nakayama pairs in the
tau-factor category or assigning individual new arrows to meshes.

For indecomposable B-modules X,Y put

```text
F(X)=Ext_A^1(E,X),             a_X=dim_k F(X),
G(Y)=Ext_A^1(Y,E),             b_Y=dim_k G(Y),
c_XY=dim_k Irr_B(X,Y)-dim_k Irr_A(X,Y).
```

All Ext groups here are over A. The nonnegative integer c_XY counts new
irreducible occurrences. More intrinsically, the canonical surjection
Irr_B(X,Y) -> Irr_A(X,Y) has kernel of dimension c_XY; no canonical
inclusion of the ambient irreducibles is assumed. Let c=sum c_XY and let
r count B almost-split sequences which are not inherited from A.

The proof establishes three assertions:

```text
new mesh 0 -> M -> U -> N -> 0:       a_M+b_N=1;          (1)
new arrow X -> Y:                    a_X+b_Y<=1;         (2)

F(M) -> direct_sum_X F(X)^(c_XN),
G(N) -> direct_sum_Y G(Y)^(c_MY)                         (3)
```

are injective maps for every new mesh. The maps come from the two Hom--Ext
exact sequences of that mesh and reflected ambient approximations; no arrow
is chosen from a nonzero component. Since different meshes have distinct
initial and terminal terms, dimensions give

```text
r = sum_new_meshes (a_M+b_N)
 <= sum_new_meshes (sum_X c_XN a_X + sum_Y c_MY b_Y)
 <= sum_XY c_XY(a_X+b_Y)
 <= sum_XY c_XY = c.                                     (4)
```

Thus every new mesh contributes one unit of Ext dimension, this dimension
maps injectively to new middle summands, and each new arrow can contribute
at most one unit. Section 6 expresses c-r as a sum of nonnegative dimensions.

The intrinsic inequality for the primitive tau-factor remains a separate
input to the magnitude proof. This note simplifies boundary compensation,
not that intrinsic argument.

## 1. Two elementary consequences of directedness

### Hom and Ext in the same direction cannot both be nonzero

For indecomposable A-modules U,V,

```text
Hom_A(U,V) != 0  implies  Ext_A^1(U,V)=0.                 (5)
```

If the Ext group were nonzero, U would be nonprojective and AR duality would
give a nonzero map V -> tau_A U. Together with a nonzero map U -> V and
the two irreducible maps through any middle summand of the almost-split
sequence ending at U, this gives a cycle of nonzero nonisomorphisms.
Delete identity steps if objects coincide. The two almost-split maps are
nonisomorphisms, so the resulting cycle is nonempty. This contradicts
representation-directedness. The argument concerns a cycle of maps; their
total composite need not be nonzero.

### The Ext dimensions on B-modules are zero or one

The established zero-end multiplicity estimate says that an almost-split
sequence with one endpoint vanishing at e has multiplicity at most one at e
in its other endpoint. Thus, when the indicated translates exist,

```text
[tau_A^(-1) X:E]<=1,             [tau_A X:E]<=1
```

for every indecomposable B-module X. AR duality gives

```text
D F(X) = projective-stable Hom_A(tau_A^(-1)X,E),
D G(X) = injective-stable Hom_A(E,tau_A X).               (6)
```

These stable quotients are ordinary Hom spaces in (6). A nonzero map from
an indecomposable nonprojective p to the simple E cannot factor through a
projective: a nonzero composite through P(E) forces p -> P(E) to hit its
top, hence to be epic and split. Dually, a nonzero map E -> q for an
indecomposable noninjective q cannot factor through an injective: a map
I(E) -> q nonzero on its essential simple socle is monic and splits.

Consequently, interpreting the groups as zero at injective or projective
endpoints where appropriate,

```text
a_X = dim Hom_A(tau_A^(-1)X,E) in {0,1},
b_X = dim Hom_A(E,tau_A X) in {0,1}.                     (7)
```

The zero-end estimate is retained from the existing proof. No replacement
for its support-restricted quadratic argument is asserted here.

## 2. The relative mesh and its ambient endpoints

Write J=AeA and use the ordinary adjoints

```text
R(Z)={z in Z : zJ=0},             L(Z)=Z/ZJ.
```

The subcategory mod B is closed under submodules, quotients, and extensions.
In particular, Z/R(Z) has no nonzero B-submodule: lifting such a submodule
would give a larger B-submodule of Z. Thus Hom_A(T,Z/R(Z))=0 for every
B-module T.

For a B-module N which is nonprojective in mod B, let

```text
0 -> q -> V -> N -> 0,             q=tau_A N             (8)
```

be its ambient almost-split sequence. N is also nonprojective over A.
Adjunction makes R(V) -> N right almost split, and it is not a retraction.
It is epic because a nonsplit B-projective cover of N factors through it.

Here is an elementary minimality proof. Put Q_0=q/R(q). Torsion
orthogonality and AR duality give

```text
D Ext_A^1(Q_0,q)
  = projective-stable Hom_A(N,Q_0)=0.
```

Restriction therefore gives a surjection

```text
End_A(q) -> Hom_A(R(q),q)=End_A(R(q)).                    (9)
```

The kernel R(q) is nonzero: a nonzero B-extension ending at N remains
nonzero over A, and AR duality gives a nonzero map from a B-module to q.
Its image lies in R(q). Since End_A(q) is local, (9) makes R(q)
indecomposable. The right-almost-split epimorphism R(V) -> N, whose kernel
is R(q), is consequently minimal. Indeed, a nonminimal zero summand would
split its kernel; the remaining possibility would make the map a
retraction. Hence the relative almost-split sequence is

```text
0 -> R(q) -> R(V) -> N -> 0.                             (10)
```

The dual argument applies to a B-noninjective M and its ambient source
sequence. It gives the minimal relative source by applying L.

For a new mesh 0 -> M -> U -> N -> 0, put p=tau_A^(-1)M. Then

```text
R(q)=M,                  L(p)=N,
[p:E]=[q:E]=1.                                          (11)
```

Indeed, if q were a B-module, both endpoints and the middle of (8) would
be in mod B and the mesh would be inherited. Thus q is nonzero at e, and
the zero-end estimate makes this multiplicity one. The argument for p is
dual. Additivity in (8) gives

```text
V=V_0 direct_sum Z,       V_0 in mod B,       [Z:E]=1,
U=V_0 direct_sum R(Z).                                   (12)
```

The multiplicities in R(Z) are exactly the new incoming multiplicities
c_XN. Dually, the reflected non-B summand of the ambient source middle
has multiplicities c_MY. Formula (10), not a tau-factor realization,
supplies the identifications needed below.

## 3. A short exact sequence gives the mesh contribution

For a new mesh use (11) and set T=q/M=q/R(q). Since T has no nonzero
B-submodule and [T:E]=1, its socle is exactly one copy of E. Thus

```text
dim Hom_A(E,T)=1.
```

Apply Hom_A(E,-) to 0 -> M -> q -> T -> 0. The beginning is

```text
0 -> Hom_A(E,q) -> Hom_A(E,T)
  -> F(M) -> Ext_A^1(E,q).                               (13)
```

If Hom_A(E,q)=0, the middle line injects into F(M), whose dimension is at
most one by (7); hence it maps isomorphically onto F(M). If Hom_A(E,q)
is nonzero, (5) gives Ext_A^1(E,q)=0 and its map to Hom_A(E,T) is an
isomorphism, so F(M)=0. In either case (13) yields a short exact sequence

```text
0 -> Hom_A(E,q) -> Hom_A(E,q/R(q)) -> F(M) -> 0.          (14)
```

By (6)--(7) the first term has dimension b_N. The middle has dimension one,
so (14) proves a_M+b_N=1. It also proves that

```text
F(M) -> F(q) is zero.                                    (15)
```

Dually, the sequence 0 -> pJ -> p -> N -> 0 gives

```text
0 -> Hom_A(p,E) -> Hom_A(pJ,E) -> G(N) -> 0,
G(N) -> G(p) is zero.                                    (16)
```

The complementary alternatives at the boundary are therefore consequences
of ordinary Hom--Ext exactness and directedness. The correspondence between
p and q in an incidence realization is not needed.

## 4. The contribution of a new arrow is at most one

We first record a useful quotient observation. Let Z be indecomposable with
[Z:E]=1 and Hom_A(Z,E) nonzero. The trace ZJ is generated by its
one-dimensional component at e, so it has simple top E and
dim Hom_A(ZJ,E)=1. Restriction

```text
Hom_A(Z,E) -> Hom_A(ZJ,E)
```

is an isomorphism: the nonzero map to E is nonzero on that generating
component. By (5), Ext_A^1(Z,E)=0. The Hom--Ext sequence of
0 -> ZJ -> Z -> L(Z) -> 0 now gives

```text
Ext_A^1(L(Z),E)=0.                                       (17)
```

Suppose c_XY>0 and a_X=1. A new arrow starting at X requires an ambient
source middle summand outside mod B. (If X is injective over A, its source
map is X -> X/soc X and is already in mod B, so this case produces no
new arrows.) By the zero-end estimate the ambient source sequence has form

```text
0 -> X -> V_0 direct_sum Z -> p -> 0,
V_0 in mod B,             [Z:E]=1.
```

Applying L gives a left-almost-split map into V_0 direct_sum L(Z). Its
minimal part contains the B-source middle. All ambient B-irreducibles
survive, so c_XY>0 implies that Y occurs as a summand of L(Z). This last
assertion needs only minimalization, even if X is injective over B; no
claim of minimality in that case is necessary.

Since a_X=1, (7) gives Hom_A(p,E) nonzero. Applying Hom_A(-,E) to the
ambient source sequence and using Hom_A(X,E)=Hom_A(V_0,E)=0 gives
Hom_A(Z,E) nonzero. Formula (17) then yields G(Y)=0.

Thus a_X=1 forces b_Y=0 for every new arrow X -> Y. Since both dimensions
lie in {0,1}, this proves (2). It is a statement about every new arrow,
not just an arrow selected to compensate for a mesh.

## 5. Exactness transports the contribution to new middle terms

Apply Hom_A(E,-) to the new B-mesh. Hom_A(E,N)=0 gives an injection

```text
F(M) -> F(U)=F(V_0) direct_sum F(R(Z)).                   (18)
```

The component M -> V_0 in (12) factors through M=R(q) -> q. By (15),
its induced map on F is zero. Therefore (18) restricts to an injection

```text
F(M) -> F(R(Z)) ~= direct_sum_X F(X)^(c_XN).             (19)
```

This is the first map in (3). The dual argument uses (16) and
Hom_A(M,E)=0 to give the second map in (3). These constructions use an
identification of each relative almost-split sequence with its reflected
ambient sequence, as usual up to isomorphism. They assert no canonical
choice of an irreducible basis. The dimension inequalities and the vanishing
of the inherited components are independent of those choices.

Summing these injective maps proves (4). This completes the boundary proof.

## 6. The boundary defect is a sum of nonnegative dimensions

For each target N of new arrows, let C_N^+ be the cokernel in (19) if a
new mesh ends at N, and the entire target direct sum otherwise. Define
C_M^- dually at sources. All these spaces have nonnegative dimension.
The exact identity is

```text
c-r = sum_XY c_XY(1-a_X-b_Y)
       + sum_N dim C_N^+ + sum_M dim C_M^-.               (20)
```

By (2), the first sum counts the new arrow occurrences for which both
Ext groups vanish. The other two sums measure the unused dimensions in
the two injective maps. Thus equality c=r means exactly that every new
arrow has one nonzero Ext group in (2), all the maps in (3) are
isomorphisms, and there are no unused contributions at targets or sources
without the corresponding new mesh. The isomorphism types of the displayed
cokernels are not claimed to be canonical; their dimensions are intrinsic.

### A small directed example

Take the path algebra of 1 <- 2 -> 3 and delete E=S_1. Write P_2 for its
projective of dimension vector (1,1,1), and U_23 for the module of dimension
(0,1,1) with nonzero arrow map. The quotient has the new mesh

```text
0 -> S_3 -> U_23 -> S_2 -> 0.
```

The arrow S_3 -> U_23 is new: in A its map factors through P_2. The arrow
U_23 -> S_2 is inherited. Thus r=c=1. Here a_(S_3)=0,
b_(S_2)=1, and b_(U_23)=1. The second map in (3) is an isomorphism of
one-dimensional spaces; all three terms on the right of (20) vanish.
The opposite algebra gives the dual example with the first map in (3).
These computations follow directly from the displayed quiver modules and
their short projective resolutions; they are illustrative, not a separate
computational certificate or part of the general proof.

## Dependencies and canonical implications

The retained nontrivial input is the zero-end multiplicity estimate, proved
in the existing
[support-restricted quadratic argument](2026-08-23-135659-hammock-free-zero-end-boundary.md).
We also use ordinary AR duality, existence of almost-split sequences, and
the standard minimal-source/sink characterization of irreducible
multiplicities. Section 2 includes the relative minimality argument already
present in Section 4 of the
[earlier complete proof](2026-08-22-165222-hammock-free-short-proof.md), with
the projective-stable quotient in AR duality stated explicitly.

The new short exact sequence (14), the arrow inequality (2), and the
symmetric count (4) replace the Nakayama-pair evaluation and the selected
arrow injection in
[the previous boundary proof](2026-08-22-143723-iyama-ext-boundary-injection.md).
This is a change in the mathematical proof: boundary compensation now has
its own argument within ordinary module theory, independent of the
primitive-factor incidence realization. That realization remains an input
to intrinsic positivity and thinness.

The same argument applies to the locally representation-finite directed
categories used in Claim 9. The modules in the proof are finite-dimensional,
the required projective covers and AR sequences exist, and only finitely
many new arrows and meshes occur at a fixed deleted object, by the
[incoming-Hom locality lemma](2026-09-10-085127-deletion-order-average-without-finite-covers.md).
Alternatively, its finite-convex localization reduces the local surplus
inequality and equality clause to the finite directed case.

Claim 9 retains its statement and `proved/agent` status with this boundary
proof as an alternative. Combined with Claim 20's deletion-order average,
Claim 21 now has two separate simplifications: elementary boundary
compensation and global averaging without intermediate finite covers. The
paper and Lean source still implement the earlier arguments and have not
been edited in this investigation.
