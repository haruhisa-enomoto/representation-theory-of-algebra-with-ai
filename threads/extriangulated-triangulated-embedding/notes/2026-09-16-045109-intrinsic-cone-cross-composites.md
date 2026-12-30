# Intrinsic cross-composites and visible cone morphisms

Date: 2026-09-16 04:51:09 JST
Agent: Codex (`/root`)
Status: proved/agent for Sections 1–6. Section 7 records checked
literature comparisons. The realization question remains open.

## 1. A secondary map defined entirely in C

Let (C,E,s) be an extriangulated category and fix maps
f:A→B and f':A'→B'. Define abelian groups

```
K(f,f')={η∈E(B,A') : f*η=0 and f'_*η=0},

Q(f,f')=C(A,B') /
        ( f' C(A,A') + C(B,B') f ).                    (1.1)
```

There is an intrinsic additive map

```
θ_{f,f'}:K(f,f')→Q(f,f').                              (1.2)
```

To define it, realize η by a conflation

```
A' --i→ M --p→ B --η⇢.
```

The two vanishing conditions, together with Hom–E exactness,
give maps u:A→M and v:M→B' such that

```
p u=f,          v i=f'.
```

Set θ(η)=[vu]. This construction requires no ambient triangulated
category, no finiteness, and no projective or injective objects.

For a fixed realization, another lift u differs by ia with
a:A→A', and another extension v differs by bp with b:B→B'.
The resulting change of vu is f'a+bf; the cross term is zero
because pi=0. Equivalent realizations give the same class by
transport along the middle isomorphism.

For completeness, additivity follows directly from the Baer-sum
construction. Here is a comparison that tracks the indeterminacy.
Suppose (α,β) is a morphism from an extension η to an extension
η', with middle map m, and the outer maps satisfy

```
f_new=β f_old,          f'_new α=f'_old.
```

Choose u_old for η and v_new for η'. Then m u_old and
v_new m are allowable choices for the two comparisons, and both
products are v_new m u_old. Thus the obstruction classes agree
modulo the sum of their indeterminacy subgroups. For η₁⊕η₂
use outer maps (f,f)^T and (f',f'), and choose the direct-sum
lifts; their product is v₁u₁+v₂u₂. Pull back by Δ_B and
push forward by ∇_{A'} to obtain η₁+η₂. At each comparison
the indeterminacy subgroup is exactly the denominator of (1.1).
Therefore θ(η₁+η₂)=θ(η₁)+θ(η₂). The split extension has
zero obstruction, using its evident lifts.

Equivalently, θ(η)=0 if and only if the above u,v can be
chosen with vu=0. Indeed, if vu=f'a+bf, replace u by
u−ia and v by v−bp. Their product is zero and their two
prescribed boundary equations are unchanged.

## 2. Exactly which cross-composites occur in every realization

Suppose C has a realization in an arbitrary triangulated category T,
and suppress the embedding in notation. Choose triangles

```
A  --f → B  --g → Z  --h → A[1],
A' --f'→ B' --g'→ Z' --h'→ A'[1].                    (2.1)
```

The cross-composite of t:Z→Z' means the old extension

```
χ(t)=h'tg ∈ E(B,A').                                  (2.2)
```

**Theorem 1.** In every realization,

```
image χ = ker θ_{f,f'} ⊆ K(f,f').                     (2.3)
```

In particular the possible cross-composites do not depend on the
target. The statement is conditional on having a realization; it
does not assert its existence.

**Proof, necessity.** The equations gf=0 and f'[1]h'=0
put χ(t) in K. Write η=χ(t), x=tg, and realize η by
A' --i→M --p→B --η→A'[1] using C. Since h'x=η,
the triangulated morphism axiom, applied after two rotations,
gives v:M→B' such that

```
v i=f',           g'v=xp.
```

The rotation signs agree: the two rotated rows have maps
(η,−i[1],−p[1]) and (h',−f'[1],−g'[1]), respectively.
Choose u:A→M with pu=f. Then

```
g'vu=xpu=xf=tgf=0.
```

Exactness gives vu=f'a for some a:A→A'. Since all its
objects are old, fullness identifies a with a map of C.
Thus θ(η)=0.

**Proof, sufficiency.** If θ(η)=0, Section 1 supplies u,v
with pu=f, vi=f', and vu=0. The morphism axiom on the
square (id_{A'},v) gives x:B→Z' with

```
g'v=xp,           h'x=η.
```

Now xf=xpu=g'vu=0. Exactness of T(-,Z') on the first
triangle in (2.1) gives t:Z→Z' with tg=x. Its cross-composite
is η. ∎

No assertion that an arbitrary fill-in has a distinguished mapping
cone is used in either direction.

## 3. The zero-cross part and its boundary quotient

Let Sq(f,f') be the group of commutative squares, written as pairs

```
(a:A→A', b:B→B'),       f'a=bf.
```

Let N(f,f') be its subgroup consisting of those pairs for which

```
a=r f,         b=f' q
```

for some r,q:B→A'. The witnesses r and q are independent;
they need not be equal. Define

```
R(f,f')=Sq(f,f')/N(f,f').                             (3.1)
```

For the selected triangles (2.1), define the boundary-zero subgroup

```
J(f,f')={t:Z→Z' : tg=0 and h't=0}.                   (3.2)
```

**Theorem 2.** There is an exact sequence of abelian groups

```
0→R(f,f')→T(Z,Z')/J(f,f') --χ→ ker θ_{f,f'}→0.       (3.3)
```

**Proof.** Complete a square (a,b) by the morphism axiom to a
map of triangles (a,b,t). Two completions differ by an element
of J. This gives an additive map Sq→T(Z,Z')/J: a sum of
completions is a completion of the sum of squares. Its kernel
consists exactly of squares satisfying g'b=0 and a[1]h=0.
Triangle exactness identifies these two conditions with
b=f'q and a=rf, respectively. This proves the injection from R.

We verify its image without requiring a common homotopy for a and
b. If χ(t)=0, exactness first gives b:B→B' with g'b=tg.
Since g'bf=tgf=0, choose a₀:A→A' with f'a₀=bf, and
complete (a₀,b) to t₀. The difference t−t₀ kills g, so

```
t−t₀=s h          for some s:A[1]→Z'.
```

Write h's=c[1], with c:A→A'. Then f'c=0, because
f'[1]h'=0. Consequently

```
a=a₀+c,          f'a=bf,          h't=a[1]h.
```

Thus t itself completes the square (a,b). Conversely every
completion has zero cross-composite. Theorem 1 proves the
surjectivity at the right of (3.3). ∎

The quotient in (3.3) is only a quotient of abelian groups.
For arbitrary C and arbitrary presentations, J is not asserted
to be an ideal in the full category of cones. The invisible ideal
I of the [preceding note](2026-09-16-044013-first-cone-square-zero-kernel.md)
is contained in J, but equality need not hold. For example take
C=T, any nonzero X, f:X→0 and f':0→X[1]. Both cones are
X[1], and their boundary-zero subgroup is all of End(X[1]);
their invisible subgroup is zero because all objects are old.

The distinction between N and ordinary chain homotopies is also
essential: nullhomotopic squares have a single common witness
a=qf, b=f'q, whereas N permits different witnesses. Formula
(3.3) does not identify an arbitrary cone category with a
two-term homotopy category.

## 4. Enough projectives and injectives make the quotient visible

Suppose that the first object A in the source presentation is
E-injective and the middle object B' in the target presentation
is E-projective. Then (2.1) gives

```
H_Z=coker[C(-,A)→C(-,B)],
L_Z'=coker[C(B',-)→C(A',-)].                          (4.1)
```

Every old map into Z therefore factors through g, and every
map from Z' into a shifted old object factors through h'.
Consequently J(f,f')=I(Z,Z'). Theorem 2 now reads

```
0→R(f,f')→B_vis(Z,Z')→ker θ_{f,f'}→0,                (4.2)
```

where B_vis is the actual image category of paired Hom profiles.
Both outer groups are specified entirely by the old extriangulated
category and the displayed old arrows.

When C has enough injectives and projectives, these asymmetric
presentations are available for every pair of first-layer cones.
Here is the construction, including which hypothesis is used.

For the source Z=cone(f₀:A₀→B₀), choose an inflation
i₀:A₀→I₀ with I₀ injective. The augmented inflation has a
conflation

```
A₀ --(f₀,i₀)→ B₀⊕I₀ --(u,v)→ D₀.
```

The octahedron for A₀→B₀⊕I₀→B₀, whose second map is
the projection, supplies a triangle I₀→D₀→Z→I₀[1].
Up to changing the sign of the I₀ identification, its first
map is the displayed v. This is the required source presentation.

Dually, for Z'=cone(f₁:A₁→B₁), choose a deflation P₁→B₁
with P₁ projective. The augmented deflation has a conflation

```
W₁ --(a,b)→ A₁⊕P₁ --(f₁,−p₁)→ B₁.
```

The octahedron supplies W₁→P₁→Z'→W₁[1], with first map
b up to the corresponding sign identification. This is the target
presentation. Both constructions use old conflations; they do not
assume that arbitrary cones are already objects of C.

Equation (4.2) is an exact sequence in Ab for arbitrary targets.
It is not a specification of its middle extension class, of its
placement inside the full paired Hom group, or of its composition
with other cone maps. In particular, even k-linear input does not
justify silently requiring every ambient Hom group to be k-linear.

### The exact failure of fullness

Keep A injective and B' projective, and write P_pair(Z,Z')
for the full group of maps between their actual paired profiles.
Define the old-object quotient

```
O(f,f') = ( f'C(A,A') ∩ C(B,B')f ) / f'C(B,A')f.       (4.3)
```

**Theorem 3.** There is a canonical isomorphism of abelian groups

```
P_pair(Z,Z') / B_vis(Z,Z') ≅ O(f,f').                 (4.4)
```

In particular fullness on this Hom group is equivalent to the
equality of the intersection and denominator in (4.3).

**Proof.** A paired map is determined, using (4.1), by

```
x:B→Z',       l:Z→A'[1],
xf=0,         f'[1]l=0,        h'x=lg.                (4.5)
```

Indeed these are precisely the two Yoneda cokernel conditions
and the pairing identity on their generators. Its cross-coordinate
is η=h'x=lg. Every such x extends across g to a map t:Z→Z'
because xf=0. Thus its cross-coordinate is always in ker θ,
and by Theorem 1 both P_pair and B_vis map onto ker θ.
Consequently the cross-coordinate alone does not distinguish
liftable paired maps from nonliftable ones.

In the zero-cross kernel, write x=g'b and l=a[1]h. The
possible classes of b and a are independent and form the groups

```
V_b = {b:B→B' : bf∈f'C(A,A')} / f'C(B,A'),
V_a = {a:A→A' : f'a∈C(B,B')f} / C(B,A')f.
```

Their product V_a⊕V_b is exactly ker(χ:P_pair→ker θ).
Theorem 2 identifies the corresponding kernel on B_vis with
R(f,f'), embedded by commutative squares. The map

```
V_a⊕V_b → O(f,f'),       ([a],[b])↦[bf−f'a]          (4.6)
```

is well-defined. Its numerator belongs to the intersection in
(4.3), and changing representatives changes it by an element of
the denominator. It is onto: represent any member s of the
intersection as f'a and take the pair (a,0), with a sign change
if needed. Its kernel is exactly R: if bf−f'a=f'rf, replace
a by a+rf to obtain a commutative square without changing its
class in V_a. Conversely a commutative square maps to zero.

Both χ maps are surjective with the same target, so inclusion
of their kernels gives

```
P_pair/B_vis ≅ (V_a⊕V_b)/R ≅ O(f,f').
```

All maps here are additive; no scalar extension or additive
splitting is assumed. ∎

Although the quotient (4.4) is intrinsic, it does not specify the
subgroup B_vis inside P_pair on nonzero cross-coordinates. Using
an actual cone map to subtract such a coordinate is legitimate in
this conditional theorem, not an intrinsic construction of that
map when no realization has yet been supplied.

## 5. The whole visible image is intrinsic for split exact input

If E=0, (4.1) holds for all f,f', and K(f,f')=0. Thus

```
B_vis(Z_f,Z_f')≅R(f,f')                              (5.1)
```

in every realization. There is a categorical formulation independent
of all choices of triangle completions. On the arrow category Arr(C)
define the functor to paired objects with zero pairing by

```
f ↦ (coker C(-,f), coker C(f,-),0).
```

Its kernel on squares is exactly N, so N is an ideal and its
image is Arr(C)/N. By Theorem 2, this image is precisely the
visible image of any actual first cone layer, using the arrows
as object labels. The comparison respects composition because
the composite of two triangle completions completes the composite
square. Isomorphic cone labels can be identified by equivalence.

Thus the previous rigid-arrow diagonal restriction extends to
arbitrary split exact C: all liftable paired morphisms, not just
one endomorphism ring, are determined by commutative squares of
old arrows. This is not a new realization theorem for split
exact categories, which already embed in Kᵇ(C). Their invisible
extensions can still differ between targets.

## 6. A nonzero secondary obstruction in an exact example

Let C be the category of finite-dimensional modules over
R=k[ε]/(ε²), with its ordinary exact structure. Put S=R/(ε)
and write its nonsplit extension as

```
S --i→ R --p→ S --δ⇢,
```

where i(1)=ε and p is the quotient. Take f=p:R→S and
f'=i:S→R. The extension δ lies in K(p,i), because p*δ=0
and i_*δ=0. In its displayed realization both u and v can be
the identity of R. Therefore

```
θ_{p,i}(δ)=[id_R] ∈
End(R)/(i C(R,S)+C(S,R)p)
              = R/(ε) ≅ k,
```

and this class is nonzero. The equalities in the quotient follow
directly: every R→S is a scalar multiple of p, every S→R
is a scalar multiple of i, and ip is multiplication by ε.

Hence δ is not the cross-composite of a map cone(p)→cone(i)
in any realization. This is a paper calculation, not a finite
computer search. It does not obstruct realization of C; it
excludes a specified value for a proposed new cone map.

## 7. Literature comparison and provenance

The proofs above were developed directly from the extriangulated
and triangulated axioms. Their triangulated ingredients have the
following relevant precedents; no novelty claim is made for the
ordinary Toda-bracket criterion or square-zero triangle kernels.

Teimuraz Pirashvili, *Singular extensions and triangulated
categories*, [arXiv:0709.3169v3](https://arxiv.org/abs/0709.3169v3),
has been checked in local `source/arxiv-source.tex`, lines 650–729.
Its category of selected triangles maps onto the arrow category,
and the kernel of forgetting the third component is square-zero.
Its kernel is the boundary-zero group J used above, regarded
in the category of triangle morphisms, not in the full category
of unconstrained cone maps. The proof is the same factorization
mechanism as in the preceding note's invisible-kernel theorem.
This does not establish J=I for arbitrary C; Section 4 identifies
conditions under which that stronger comparison is valid.

J. Daniel Christensen and Martin Frankland, *On good morphisms
of exact triangles*, [arXiv:2008.03643v3](https://arxiv.org/abs/2008.03643v3),
JPAA 226(3) (2022), 106846, has been checked in local
`source/arxiv-source.tex`, lines 740–835 and 2145–2220.
The latter passage characterizes vanishing of a threefold Toda
bracket by factoring its middle map through the appropriate fibre
and cofibre. Theorem 1 is the relative old-object form of this
criterion, with θ defined explicitly without an ambient category.
The earlier passage warns that an arbitrary zero fill-in does not
give a common diagonal lift. Accordingly Section 3 permits distinct
witnesses r,q and does not infer a common chain homotopy.

The source versions were checked against their arXiv version
histories. Their sources are held in the ignored literature workspace.
The v2 source of the Christensen–Frankland paper was also downloaded
during discovery, but the locators and comparison here use v3.

## Canonical implications

The cross-composites of proposed cone maps are intrinsic: they are
exactly the kernel of the old conflation obstruction θ in every
realization. With enough projectives and injectives, the visible
cone Hom groups admit (4.2), whose two outer groups are intrinsic.
Their cokernels in the full paired Hom groups are the intrinsic
intersection quotients (4.3). This measures nonfullness, but the
cross-coordinate test alone cannot select the liftable subgroup.
For E=0, the whole visible image is the explicitly determined
arrow-category quotient (5.1), regardless of target.

For general E, neither the extension class of (4.2) nor the
composition law and invisible square-zero extension has been
constructed. A boundary-zero quotient must not be substituted for
the visible quotient without checking (4.1). These are constraints
and a structural reduction of cone-morphism data, not a resolution
of the realization problem.
