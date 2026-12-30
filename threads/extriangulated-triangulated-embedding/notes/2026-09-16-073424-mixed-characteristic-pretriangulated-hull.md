# A pretriangulated hull for the mixed-characteristic example

Date: 2026-09-16T07:34:24+09:00
Agent: Codex

Evidence status: `proved/agent`, not owner-checked.

For every prime p, the extriangulated category C_p of
[Claim 28's construction](2026-09-16-070053-mixed-characteristic-octahedral-proof.md)
has a full extension-closed realization in an explicitly specified
*Puppe pretriangulated* category T_p. Here this means an additive
category with a suspension equivalence and distinguished triangles
satisfying (TR1)–(TR3), including rotation and cones for all maps.
The octahedral axiom (TR4) is not established. This is not a
triangulated realization or a settlement of the campaign question.

The point of the construction is to leave one precise axiom to test
in a concrete candidate target. Unlike adjoining just the shifts of
P,M,I, it supplies cones for all morphisms. It also shows that the
previous scalar/Toda obstruction does not contradict (TR1)–(TR3).

## 1. The standard category and its socles

Put k=F_p, R=k[ε]/ε², and T₀=Kᵇ(proj R). Work in a small
skeleton of finite direct sums of its indecomposable objects. The
indecomposables are the shifts of the interval complexes L_n,
n≥1, with n copies of R and consecutive differentials ε.

For completeness, a bounded complex of finite free R-modules splits
as a minimal complex plus contractible summands by cancelling unit
entries in its differentials. A minimal differential is ε times
a matrix over k; arbitrary consecutive such differentials compose
to zero. Changes of basis reduce their classification to the
interval decomposition of a finite type-A quiver representation.
The corresponding interval complexes have local endomorphism rings,
so this is the indecomposable decomposition in the homotopy category.

For each interval X choose t_X to be the homotopy class of ε on
its lowest nonzero degree and zero elsewhere. Then

```
End_T₀(X)=k id_X ⊕ k t_X,           t_X²=0.          (1.1)
```

Indeed a chain endomorphism has the same constant coefficient at
each degree. Its ε coefficients are arbitrary, and the boundaries
from degree-minus-one homotopies span the n−1 adjacent sums.
The quotient of these n coefficients is one-dimensional, detected
by their alternating sum. This proves (1.1), including t_X≠0.

The socle t_X annihilates every radical map on both sides:

```
f t_X=0,  t_X g=0
whenever f:X→Y and g:Y→X are radical.               (1.2)
```

One way to verify (1.2) without listing interval-overlap cases is
to use the elementary duality of bounded free complexes over the
symmetric algebra R. The coefficient-of-ε form R→k, combined with
the alternating matrix trace, gives perfect pairings

```
T₀(X,Y) × T₀(Y,X) → k,              (f,g)↦tr_X(gf).
```

This follows already on the finite mapping complexes from the
nondegenerate symmetric form on R, and then on their cohomology.
If f is radical and X is indecomposable, gf lies in the radical
k t_X of End(X) for every g. Hence gf t_X=0. Nondegeneracy
gives f t_X=0; the other assertion is dual. Direct sums give the
same assertion componentwise.

Choose the skeletal suspension Σ and these socles compatibly,
so Σt_X=t_{ΣX}. There is no periodic indecomposable to obstruct
this choice. Equivalently one can use actual shifted interval
complexes; the diagonal normalization of their differential signs
does not change a single-degree ε endomorphism.

## 2. Changing the additive order of selected identities

Select the entire suspension orbit of L₂. For a selected X replace
its endomorphism ring k[t_X]/t_X² by Z/p², with the new socle

```
t_X=p id_X.
```

For every other indecomposable retain its ring (1.1). Retain every
Hom group between distinct indecomposables as a k-vector space.
Define composition as follows.

- Within a selected endomorphism ring use multiplication in Z/p².
- A scalar from that ring acts on an off-diagonal Hom group by
  its residue in k; its socle acts by zero.
- Products of off-diagonal maps are the old products. If their
  value lies in k t_X for a selected X, interpret that value in
  the new socle p Z/p² via λ t_X↦λ p id_X.
- All other products are unchanged. Extend by matrices to sums.

These prescriptions are additive and associative. For a triple of
maps between indecomposables, if all objects coincide this is
associativity of the specified local ring. Otherwise at least one
map is off-diagonal. All possible carry differences in an
endomorphism-ring product are socles, which annihilate that radical
map by (1.2). Products through different objects that return to one
indecomposable are radical, never units; their socle products agree
with the old ones. Thus the old associativity identity applies in
every remaining case. This also checks compatibility with the
bilinearity of an off-diagonal product landing in a new socle.

Call the resulting additive category T_p. The suspension shifts
objects and all chosen morphisms as before; it preserves the new
local ring multiplication since the selected set is a full orbit.
It is an additive equivalence.

The categorical radical still consists of matrices with radical
entries between indecomposables. For any finite direct sum, this
ideal is nilpotent: its multiplication is the old radical
multiplication, and the corresponding old finite-dimensional
endomorphism algebra has nilpotent radical. Its quotient is the
same product of full matrix algebras over k. Hence a matrix is
invertible exactly when its image in that semisimple quotient is
invertible. The category is Krull–Schmidt and idempotent complete;
the primitive projectives of each such finite endomorphism ring
are represented by the already included indecomposables. All Hom
groups are finite abelian groups.

## 3. The comparison of radical diagrams

There is a set-bijection φ on each Hom group, from T_p to T₀.
For a selected indecomposable set

```
φ(λ id_X+p μ id_X)=λ id_X+μ t_X,
                 0≤λ<p, μ∈F_p,
```

and elsewhere use the identity; on matrices work entrywise.
This is not an additive functor. Its useful exact properties are:

```
φ(1)=1,   φ(0)=0,   φ(Σf)=Σφ(f);
φ is additive on the radical;
φ(gf)=φ(g)φ(f) if either f or g is radical;
f is invertible if and only if φ(f) is invertible.   (3.1)
```

The product statement follows from (1.2) and the composition rule;
for matrices all summands of the product then lie in the radical,
where φ is additive. The last assertion uses the unchanged
semisimple quotient. In particular φ preserves the negative of
a radical map. It need not preserve the negative of a general map,
products of two general maps, or sums of general maps.

A radical triangle means that all three of its structure maps
(including its connecting map) are radical. Declare the following
triangles in T_p distinguished:

1. entrywise inverse images under φ of distinguished radical
   triangles of T₀;
2. finite direct sums of these with contractible triangles; and
3. all triangles isomorphic to those in 2.

Contractible triangles here are the usual sums of rotations of
X --1→X→0→ΣX, with actual identities and signs in T_p.
They are not defined by applying φ to general nonradical matrices.

Every declared triangle is Hom-exact in both variables. For a
radical triangle, (3.1) identifies each composition function in
its long Hom sequence with the corresponding function in T₀,
by set-bijections preserving zero. Kernels and images therefore
agree, which proves exactness of the abelian-group sequence;
an additive comparison map is not needed. Contractible summands
and isomorphisms preserve this conclusion.

## 4. Verification of (TR1)–(TR3)

**Rotation.** A rotation of a radical triangle remains radical,
and φ commutes with suspension and the negative of each structure
map. Its image is the corresponding distinguished rotation in T₀.
Contractible triangles and their isomorphic sums are closed under
rotation as well. This gives both directions of (TR2).

**Cones for every map.** In the Krull–Schmidt category T_p, cancel
unit matrix entries to express an arbitrary morphism, up to source
and target isomorphisms, as a direct sum of an isomorphism and a
radical morphism f. The isomorphism has its contractible cone.

Complete φ(f) to a distinguished triangle in T₀. A triangle in
a Krull–Schmidt triangulated category decomposes as a radical
triangle plus contractible summands: cancel an invertible block
of a structure map, rotate if necessary, and repeat. Each
cancellation is the splitting of an identity triangle; the
process terminates because it removes indecomposable summands.

In this decomposition the contractible summands have zero first
map, since φ(f) is radical. Lift the radical summand entrywise
and the contractible summands literally to T_p. Lift the two
endpoint isomorphisms used in the decomposition using φ^{-1};
they are still isomorphisms by (3.1). Their square with the first
map commutes in T_p because that map is radical and (3.1)
preserves its compositions. Transporting the lifted triangle
back along these actual isomorphisms gives a cone of f itself.
Undo the initial unit cancellations. This proves the cone part
of (TR1); its identity and isomorphism clauses hold by definition.

**Morphisms of triangles.** First consider a square on the first
two terms of two radical distinguished triangles. All four
triangle-commutation equations multiply an unknown vertical map
by a radical structure map. Thus (3.1) carries the square to T₀,
and carries any (TR3) fill-in there back to a fill-in in T_p,
including the equation at the connecting maps.

For general declared triangles reduce by isomorphisms and direct
sum decompositions to pairs of radical or elementary contractible
triangles. The radical-radical case was just proved. When the
source is X --1→X→0, the fill-in is zero. When it is
0→X --1→X, the fill-in is the composite of the given middle
map with the target's second map. When it is X→0→ΣX --1→ΣX,
the given first map lies in the appropriate kernel, and the
required fill-in exists by the target's Hom-exactness. Signs are
changed in the evident way for signed rotations. The cases with
contractible target are the dual argument using the source's
Hom-exactness. Blockwise addition now gives (TR3) in full.

This proves the claimed Puppe pretriangulated structure. No good
fill-in or distinguished mapping cone of a triangle morphism has
been asserted in this verification.

## 5. The specified C_p is fully and extension-closed embedded

Take P=R[0], I=P[1], and M=(R --ε→R) in degrees −1,0.
In T₀ use u as the inclusion at degree 0, v as projection to
degree −1, b as ε at degree 0, and a as ε at degree −1.
The chosen t_M is ε at degree −1. The homotopy relation between
the two single-degree ε maps gives

```
bu=ε_P,  ub=−t_M,  va=ε_I,  av=t_M.
```

Thus their full additive subcategory in T_p is exactly the
specified additive C_p, including End(M)=Z/p² and p id_M=t_M.

On these old objects the groups T_p(C,A[1]) are exactly the old
extension bimodule E(C,A). Their identification with the standard
groups is additive: no selected endomorphism group appears among
these degree-one values. The bimodule actions agree with the
recorded actions; selected socles annihilate E in both variables.
The zero-middle extension identifies I=P[1].

The five elementary conflations of C_p give, respectively, a
contractible triangle and four radical triangles that are inverse
images of their standard distinguished triangles in T₀. Hence
all their direct sums and changes of endpoints give distinguished
triangles in T_p with the prescribed labels. The extension-matrix
normal forms in the construction of C_p cover every extension.

Conversely, in any category with (TR3) and Hom-exact triangles,
two distinguished triangles with the same connecting morphism
are isomorphic with identities on the endpoints: rotate, apply
(TR3), and use the five lemma and Yoneda for the middle map.
Consequently any declared triangle in T_p with its two extension
endpoints in C_p has its middle object isomorphic to the specified
one in C_p and induces that same conflation. This proves the
full, E-preserving, extension-closed assertion, without (TR4).

## 6. The first negative maps and their signs

The following relations are forced even in an arbitrary triangulated
realization, not just in the constructed hull. Put e=u[1]v:M→M[1].
There exists z:M[1]→M such that

```
z u[1]=a,      v z=b[1],
z e=p id_M,    e z=−p id_M[1].                      (6.1)
```

Apply Hom(−,M) to the shifted presenting triangle
I --ε_I→I --u[1]→M[1]→I[1]. Since a ε_I=0,
exactness gives z with z u[1]=a. Then (v z−b[1])u[1]=0.
This difference factors through I[1], but
Hom(I[1],I)=Hom(I,P)=0, so it vanishes. The last two
identities follow from av=p id_M and ub=−p id_M.

These formulas are consistent with associativity: they imply
2p z=0, and therefore p z=0 for odd p, not p id_M=0.
In the constructed T_p the map z is ε on the unique overlapping
degree of M[1] and M, and p z=0 for all p. More generally the
choice of z in any realization is unique modulo maps
u h v[1] with h:I[1]→P. This follows twice from the same
Hom-exact sequences and Hom(I[1],I)=0. Thus unprescribed
further negative Hom groups can add ambiguity, not remove the
existence or the signs in (6.1).

## 7. The unresolved octahedral step

The proof does not transport (TR4). A mapping cone of a morphism
of radical triangles contains the vertical maps as entries; those
maps need not be radical. Reducing this new triangle to radical
and contractible summands can multiply and add general
endomorphisms, where φ does not preserve arithmetic.

For example, in the selected corner at p=3 the matrix

```
[[1,2],[2,1]]
```

has Schur complement −3 in Z/9, whereas its digit image has
Schur complement zero over F₃[t]/t². Thus the radical-diagram
argument does not justify transferring such a cancellation.
This example exhibits a failure of the proof mechanism, not an
octahedral counterexample.

The next concrete test is (TR4) in T_p, especially diagrams whose
cones involve intervals of length three or more. The construction
can also be made with any shift-invariant selection of interval
lengths other than one, provided length two is selected; the
proof of (TR1)–(TR3) is unchanged. We have fixed only length two
above so that there is one fully specified target to test.

If this target satisfies (TR4), it realizes C_p and rules out C_p
as a counterexample to the main question. If it fails (TR4), that
only rejects this target; other enlargements, including ones with
additional negative Hom groups, remain possible. No equivalence
between the main question and this target's octahedral axiom is
claimed. The stable-enhancement obstruction continues to apply.

## Canonical implications

There is now a proved/agent Puppe pretriangulated hull of C_p
with all morphism cones, correct old Hom and E, and the specified
conflations. The general realization question and (TR4) for this
concrete hull remain open. All arguments here are symbolic; no
computational certificate or data output was produced.
