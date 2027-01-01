# A cellular embedding criterion for categories with a full exceptional collection

Date: 2027-01-01T07:59:51+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Consider a proper pretriangulated idempotent complete dg
category 𝒞 over a field k with a finite full exceptional
collection X₁,…,Xₙ. Thus the derived endomorphisms of each
Xᵢ are k by the unit, the maps from Xⱼ to Xᵢ are acyclic
for j>i, the objects generate under shifts, cones and
summands, and all mapping complexes have finite total
cohomology. Write χ for the Euler pairing, the alternating
sum of dimensions of the graded maps.

**Theorem.** The following are equivalent.

1. χ is symmetric.
2. 𝒞 embeds fully faithfully in the perfect complexes of
   a finite-dimensional split basic algebra with a simple-fixing
   anti-involution.
3. 𝒞 embeds fully faithfully and admissibly in the bounded
   derived category of a finite-dimensional split basic
   quasi-hereditary Graham–Lehrer cellular algebra.

In (3) the host can have a chain of ideals with successive
heredity factors having just one label, and with the
cellular involution fixing a complete set of primitive
idempotents. One can also choose the embedding to send
each member of the given collection to a shift of a finite
module.

The embeddings exist with dg enhancements, equivalently
via perfect-complex realizations of the whole dg category
on the collection. Thus for the generator ⊕Xᵢ this realizes
the full derived endomorphism algebra, including higher
products. The sufficient condition amounts to
χ(Xᵢ,Xⱼ)=0 for i<j. Necessity only needs a triangulated
embedding.

This is an application to [ARC-Q04(1)](../QUESTIONS.md#arc-q04)
and the cellular restriction of [ARC-Q11](../QUESTIONS.md#arc-q11).
It uses the construction of
[an asymmetric pair of tests](2027-01-01-074706-a-symmetric-cellular-algebra-violating-tachikawa-ii.md#2-a-two-term-complex-in-one-direction-only).
The extension from pairs to arbitrary complexes uses a
Grothendieck group argument as in
[lifting complexes of class zero](2026-12-26-114637-lifting-complexes-of-class-zero-and-the-role-of-an-even-cycle-in-auslander-reiten.md#3-a-cone-of-any-map).

## 1. A test on arbitrary perfect complexes

Use left modules except where indicated. Write O for RHom
and r for change of side by an anti-involution. Let R be
any finite-dimensional k-algebra. If M is a perfect right
R-complex of class zero in K₀(per Rᵒᵖ), there exist

* a finite split basic quasi-hereditary cellular algebra B
  as in (3),
* an exceptional simple left module Z,
* a B–R bimodule P projective on the right, and
* an integer d

such that

    O_B(Z,P)[d] ≃ M,                 Zʳ⊗ᴸ_B P = 0.                   (1)

The class condition is necessary too. Indeed a finite
projective resolution of Z uses multiplicities mᵢⱼ for
the left projective B eᵢ in step j. The Hom test and the
tensor test, before taking account of d, both have class
∑(−1)ʲ mᵢⱼ [eᵢP]. We will use right complexes throughout
the proof of this test.

First allow P to be a bounded complex with right-projective
terms whose **individual** terms are killed by Zʳ⊗ᴸ_B−.
Use d=0 for this step. We require B to be a tensor power of
D₁ from the cited construction. In the notation there take
Z the external product of the simples at zero. For any
perfect U, the object U⊕U[−1] occurs. Take P=V⊗ₖU
where V=D₁ e₁. Indeed Zʳ⊗ᴸ V=0 and O(Z,V) has a line
in degrees zero and one.

Suppose M,N occur with data B,Z,P and B′,Z′,P′. Every
map a:M→N lifts to a bimodule-complex map

    P ⊠ Z′ → νZ ⊠ P′                                                 (2)

over B⊗B′, retaining the right R-action on the indicated
factor. Here νZ=D(B)⊗ᴸ_B Z is the Serre translate. Use the
factorization

    P ⊠ Z′ → νZ ⊠ Z′ ⊗ₖ M
             → νZ ⊠ Z′ ⊗ₖ N → νZ ⊠ P′.

The middle map uses a and the last is evaluation. The
first is the natural trace-pairing map
P→νZ⊗ₖO_B(Z,P). To obtain it, use
O_B(P,νZ)=D O_B(Z,P), with the pairing by composition
and trace. This follows by checking a finite projective
resolution of Z and is natural with the R-action.
Equivalently the trace-pairing map is adjoint to the
identity of O_B(Z,P) under this isomorphism.

After applying O(Z⊠Z′,−) this composite is a under
O(Z,νZ)=k by trace and O(Z′,Z′)=k by the unit. We may
and do maintain termwise projectivity over B⊗Rᵒᵖ throughout
this step. It holds for the initial V⊗ₖU. Resolve Z′,νZ
by bounded projectives over their respective algebras.
Then (2) can be represented by a chain map and the cone
again has terms of the required kind. Each is killed by
the tensor test because it contains a P term or a P′
term. This proves closure under cones of arbitrary maps,
without taking summands. Shifts and sums are allowed too.

Here is the resulting cancellation argument. The class
of objects realized contains zero, and from U and U⊕V
in the class one gets V by the cone of the inclusion.
Declare M∼N if M⊕N[1] is in the class. Adjacent pairs
give reflexivity. To get symmetry, shift M⊕N[1] by one,
add N⊕N[1] and cancel N[1]⊕N[2]. Transitivity follows by
the same cancellation on the common middle pair. The
quotient under direct sum is an abelian group, with shift
giving negatives. It respects each triangle U→V→W→U[1].
Take the cone of the boundary W[−1]→U on the first
factors of W[−1]⊕W→U⊕U[1], with zero on the others.
This gives V⊕W[1]⊕U[1] in the class. Hence the quotient
factors through K₀ and every object of class zero occurs.

To return to an ordinary bimodule, take an interval
[p,p+m] containing the terms of the constructed complex L.
Use D_m defined in the cited note with the same relations
for any m≥0. Put L^{p+i} at vertex i with the differential
on the upward arrows, zero on the downward ones. The
resulting module over B⊗D_m is right R-projective. With
the simple at zero on D_m, the Hom test reads L[p], with
shift signs adjusted. The tensor test remains zero by
termwise vanishing on the B factor. Take d=−p in (1).

For completeness D_m is split quasi-hereditary cellular.
At the last vertex m the multiplication of its projective
column with its projective row over k is injective, with
basis at m>0 given by e_m,u_{m−1},d_{m−1},d_{m−1}u_{m−1}.
This is a heredity ideal with the required transpose,
and the quotient is D_{m−1}. The path bases give lifts
under transposition. The same properties hold for tensor
products, by taking the tensor product cellular basis and
refining the product order. Indeed each layer is a column
times its reversed row with nonzero pairing, the pairing
being the tensor product of the two cell forms. Alternatively
one can remove the layers in lexicographic order, using at
each step the corresponding tensor primitive idempotent.
This proves (1) over every field.

## 2. Gluing while preserving a cellular heredity chain

Let R,B have the properties required of the host in (3),
and let P be as in (1). Use
[the doubled arrow](2027-01-01-065324-the-auslander-reiten-conjecture-fails-for-cellular-algebras.md#2-the-doubled-arrow)

    Λ = [ R       Pᵒ              ]
        [ P       B ⊕ P⊗_R Pᵒ    ]

with PᵒP zero and PPᵒ the tensor, reversing the two
actions by the involutions. This has the same properties.
In fact the ideal of the R unit e is Λe⊗_R eΛ by
multiplication and both inner sides are projective.
Lift the chain of R by Λe⊗_R−⊗_R eΛ. It gives ideals,
and each successive quotient is the column of the
corresponding primitive idempotent in the remaining
algebra times its reversed row, freely over k. To see
this, after removing an ideal I of the chain its
column at e becomes Λe/(Λe)I, its row becomes
eΛ/I(eΛ), and one uses the heredity multiplication
isomorphism in R/I. Finish by the chain for B.

Each such layer has the transpose involution. To see
equivariant lifts even in characteristic two, choose a
right R-module decomposition of P by projectives respecting
the left vertex spaces. In Λe this gives copies of the
vertex rows of R, in addition to R itself. Make the
reversed choice in eΛ. The vector spaces of Λe⊗_R I⊗_R eΛ
are direct sums of vertex blocks of I with transposition
reversing the two outside indices.

Thus invariant complements respecting vertex corners in
the old chain give such complements in the new chain.
The quotient B lifts by the given corner subalgebra.
This proves the required splitting inductively starting
with the path bases in §1. A column basis and its reverse
in every heredity layer give a cellular basis by lifting
the elementary tensors through these splittings.
Multiplication on the left modulo earlier layers acts on
the column independently of the row. The quotient by
the crossing ideal is R×B, so split basicness persists.

For a perfect left R-complex X put JX=Λe⊗_R X. Let iZ
be the inflated B-simple in (1). Both J and i are
fully faithful on derived categories, both preserve
perfects, and there are no derived maps from J to i.
In the other direction (1) and the doubled-arrow
calculation give a natural quasi-isomorphism

    O_Λ(iZ[−d],JX) ≃ M ⊗ᴸ_R X.                                     (4)

Indeed Pᵒ⊗ᴸ_B Z=0 by reversal of the second formula
in (1), killing the second summand in that calculation.
For an enriched version one may simply use the induction
Λ(1−e)⊗ᴸ_B Z→iZ, which is an isomorphism since the
error is Λe⊗ᴸ_R Pᵒ⊗ᴸ_B Z. The induced mapping complex
into JX is computed from a fixed bounded projective
resolution of Z into P⊗_R X. Thus (4) is an identification
of dg functors up to quasi-isomorphism.

## 3. Proof of the theorem

The Euler form on perfect complexes of a split basic
algebra with simple-fixing anti-involution is symmetric.
Indeed the Cartan matrix is symmetric by duality and
the matrix of the pairing on indecomposable projectives
is that matrix up to transposition. This proves necessity.
The hosts we construct have finite global dimension,
either by the heredity chain or by the doubled-arrow
triangles and induction. Thus (3) implies (2) for these
hosts. More generally for a split basic cellular algebra
with the given anti-involution the cellular simples are
fixed by its duality, by their nondegenerate forms.

Now assume χ symmetric. Apply induction on n, starting
with k for one object, to the subcategory 𝒟 generated by
X₂,…,Xₙ. Write F for its realization inside per R.
Use G in 𝒟 with a morphism X₁→G inducing

    O(G,X) ≃ O(X₁,X)              for X in 𝒟.                       (5)

For example, starting at X₁, replace the current object
T by the fibre of the coevaluation T→D O(T,Xⱼ)⊗ₖ Xⱼ
for j from 2 through n. Each replacement kills maps to
Xⱼ and preserves vanishing into all earlier members of
the tail by semiorthogonality. Take G as the cone of the
final fibre object mapping to X₁. It belongs to 𝒟 by
successive triangles and gives (5).

The class of G is zero in K₀(𝒟). Its pairings with the
tail all vanish by (5), symmetry and semiorthogonality.
The tail classes generate the group by the same projection
triangles, and their Euler matrix is the identity. Thus
the right perfect complex

    M = O_R(FG,R)

has class zero, since the regular dual induces an
isomorphism on the perfect Grothendieck groups.

Realize M by (1) and take the host of §2. Send X₁ to
iZ[−d] and X in 𝒟 to JFX. Derived maps in the new
direction are identified, by (4), with O_R(FG,FX)
and hence with (5). All other pairs have the required
mapping complexes by construction.

To spell out coherence, on a collection one can replace
the endomorphism complexes by the scalar units and all
backward Hom complexes by zero. The inclusions from
these directed dg subcategories are quasi-equivalences.
Adding the first object to such a directed category
requires just a covariant dg module on the tail. There
is no composition of two successive new arrows. Formula
(5) identifies that module with the represented one,
and (4) gives the same represented module on the image
of the tail. These identifications are via zigzags of
quasi-isomorphisms, also when the induction identification
of the tail itself uses a zigzag. Indeed along a
quasi-equivalence one can restrict both modules to the
same collection of lifts. For perfect complexes the
represented modules correspond by extension to cones
and summands. A quasi-isomorphism of the added modules
gives a quasi-equivalence of the directed categories
by the identity on the tail. Passing to the perfect
hulls proves the enhanced embedding.

Finally each step uses an exact induction J and a shift
of one simple, so the asserted module property holds.
The image generated by a finite exceptional collection
is admissible. The construction of (5) gives its left
projection and the reversed order with evaluation gives
its right projection. This proves the theorem.
