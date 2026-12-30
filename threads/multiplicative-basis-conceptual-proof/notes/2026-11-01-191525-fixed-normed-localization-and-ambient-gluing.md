# A fixed normed localization and the remaining ambient gluing

Date: 2026-11-01T19:15:25+09:00
Agent: Codex
Status: proved/agent; constructing-agent proofs, not independently audited
or owner-checked. Classical localization inputs are identified in §7.
No novelty or new computational claim.

The rigid attachment classes from the preceding note do not distinguish
normedness even when one retains their full extension-generated category,
their end terms, and all internal Yoneda products. That category is a fixed
hereditary star-quiver module category. Its inclusion in the ambient
hereditary category is a universal localization.

For the full-scope reduction C(A), the same localization is injective and
homological, and its target is finite-dimensional and normed. At fixed
corner dimensions the target is fixed up to isomorphism, independently
of the multiplication in A. Thus the localization target and the abstract
attachment category do not recognize normedness of C(A). The embedding
and the resulting ambient gluing remain essential.

## 1. The fixed star category

Retain H,N,P=P_w,Tᵢ,S_z,Q and the notation d,n,r,cᵢ,mᵢ,rᵢⱼ from
[the rigid attachment note](2026-11-01-190620-projective-functors-and-rigid-attachments.md).
In particular

    mᵢ=cᵢ−1,    Σᵢmᵢ=r,
    hᵢ=dim Ext¹_H(Tᵢ,P)=mᵢ+Σⱼrᵢⱼcⱼ,
    dim Ext¹_H(S_z,P)=d.

Let G be the path algebra of the star with center *, leaves 1,…,n,z,
hᵢ arrows i→*, and d arrows z→*. There are no composable arrows.
The finite-dimensional extension-closed subcategory

    K=Filt_H(P,T₁,…,Tₙ,S_z)                              (1.1)

is exactly equivalent to mod G. The equivalence sends the displayed
modules to the corresponding simple G-modules. We prove this explicitly,
including the ambient embedding, rather than requiring a general
extension-category reconstruction result.

Choose temporary bases of the arrow spaces Jᵢⱼ. The paths from w to
4ⱼ consist of the identity route through 2ⱼ,3ⱼ and the paths through
one additional arrow in some Jᵢⱼ. Their span has dimension cⱼ.

For an H-module X consider the conditions

    X₂ᵢ → X₃ᵢ is invertible for every i,
    evⱼ:X_w⊗H(w,4ⱼ) → X₄ⱼ is invertible for every j.     (1.2)

Set U=X_w and use (1.2) to identify X₃ᵢ=X₂ᵢ=Yᵢ and
X₄ⱼ=U^{cⱼ}. Let uᵢ:U→Yᵢ be the w→2ᵢ map.
Under evᵢ, the map Yᵢ→X₄ᵢ along 2ᵢ→3ᵢ→4ᵢ has, on
uᵢ(U), the identity-route coordinate equal to the identity of U.
Projection onto that coordinate gives a natural retraction
aᵢ:Yᵢ→U of uᵢ. Hence

    Yᵢ=uᵢ(U)⊕Vᵢ,    Vᵢ=ker aᵢ.                         (1.3)

On Vᵢ, the identity-route component is zero, leaving mᵢ free maps
Vᵢ→U. Each direct arrow in Jᵢⱼ contributes cⱼ further free
maps Vᵢ→U. Its restriction to uᵢ(U) is already forced by the
corresponding path coordinate. Altogether these are hᵢ independent
maps Vᵢ→U. The maps from Z=X_z to the X₄ⱼ provide d arbitrary
maps Z→U. There are no further relations because H is a path algebra.

Thus (1.2) is equivalent to a G-representation with spaces U,Vᵢ,Z.
Morphisms preserve the canonical splittings (1.3), and their commutation
conditions are precisely those for G. This gives an exact equivalence,
valid for arbitrary vector-space dimensions as well as finite ones.

The subrepresentation with spaces U at w, uᵢ(U) at 2ᵢ,3ᵢ,
all of X₄ⱼ at 4ⱼ, and zero at z is P⊗U. Its quotient is
⊕ᵢTᵢ⊗Vᵢ ⊕ S_z⊗Z. Therefore all finite modules satisfying
(1.2) belong to (1.1). Conversely P,Tᵢ,S_z satisfy (1.2), and
the invertibility conditions persist under extensions. This proves the
claimed description of K. It is wide, since kernels and cokernels of
maps between modules satisfying (1.2) still satisfy those conditions.

The ambient dimension functions under this equivalence are

    dim X_w=dim U,     dim X_z=dim Z,
    dim X₂ᵢ=dim X₃ᵢ=dim U+dim Vᵢ,
    dim X₄ⱼ=cⱼ dim U.                                   (1.4)

## 2. All the attaching bricks agree inside this category

The N(A) of the full-scope reduction belongs to K. Its corresponding
G-module N_G has dimensions

    dim (N_G)_*=1,    dim (N_G)_i=mᵢ,    dim (N_G)_z=r.     (2.1)

For each leaf α, the tuple of its arrow maps is a linear map from
the leaf space into k^{h_α}, where h_z=d. It is exactly the injective
map φ_α representing the attachment class in the preceding note.
For the input N(A), injectivity follows there directly from the
multiplication-graph formula.

Changing the basis of each arrow space of G gives an automorphism
of G fixing all vertex idempotents. These changes act as GL(h_α)
on the codomains of the maps φ_α. Together with isomorphisms of the
leaf spaces, they send any tuple of injections with the dimensions
(2.1) to the coordinate inclusions. Consequently, at fixed corner
dimensions, any N(A) and N(A') are carried to each other by an exact
autoequivalence of K induced by an automorphism of G.

This autoequivalence preserves the isomorphism classes of P,Tᵢ,S_z
and Q. It also identifies the attachment sequences, since their P-image
is canonical and their quotients have the fixed isomorphism type Q.
It preserves all dimension functions (1.4). In particular it identifies
all Yoneda groups and their products inside K, including the attachment
classes after transport. It induces an equivalence of the bounded
derived categories with N and the rigid end terms designated.

The inclusion K→mod H preserves all Ext: it is full and extension
closed, so preserves Ext¹, and both categories are hereditary. None
of the above autoequivalences is asserted to extend to mod H.
That is precisely the missing compatibility.

## 3. The ambient inclusion is a finite hereditary universal localization

For each i let σᵢ:P₃ᵢ→P₂ᵢ correspond to the arrow 2ᵢ→3ᵢ.
For each j let τⱼ:P₄ⱼ→P_w^{cⱼ} have components all the paths
w→4ⱼ in the chosen path basis. Put

    Σ={σᵢ,τⱼ : 1≤i,j≤n},    L=H_Σ.                     (3.1)

A change of path basis only postcomposes τⱼ by an automorphism of its
target and does not change the localization. Equivalently τⱼ is
the basis-independent coevaluation map into H(w,4ⱼ)*⊗P_w.

The condition that Hom_H(σᵢ,X) and Hom_H(τⱼ,X) be isomorphisms
is exactly (1.2). The standard universal-localization description
therefore identifies Mod L with the module category of G described
in §1, with its specified restriction to Mod H.

Let R_*,Rᵢ,R_z be the indecomposable right projectives of G and set

    t=1+2n+d,
    T=R_*^t ⊕ ⊕ᵢRᵢ² ⊕ R_z.                            (3.2)

Indeed the ambient evaluation at w is represented by R_*; at 2ᵢ
and 3ᵢ by R_*⊕Rᵢ; at 4ⱼ by R_*^{cⱼ}; and at z by R_z.
Thus the sum of all ambient evaluations is represented by T.
The regular L-module represents that same forgetful functor, giving

    L≅End_G(T).                                         (3.3)

In particular L is finite-dimensional, hereditary and Morita equivalent
to G. Counting the diagonal and arrow blocks yields

    dim L=t²+4n+1+2tΣᵢhᵢ+td.                            (3.4)

This localization depends only on H, hence only on the input corner
dimensions, and not on its multiplication.

The map H→L is injective. To verify this, first P=P_w detects every
nonzero corner map of H whose source is not z. Every such source is
reachable from w; concatenating a fixed path from w to that source
embeds its outgoing path space into a path space from w. Path
independence proves the required faithfulness on those corners.
For the remaining corner maps choose a G-module with U=k,Z=k,
all Vᵢ=0, and choose the d maps Z→U so that each original map
z→4ⱼ is nonzero. This is possible by taking, for each j, one
nonzero coordinate. Its corresponding H-module detects e_z and every
one-dimensional corner H(z,4ⱼ). The direct sum of this module and
P is therefore faithful. Since both are L-modules under the
restriction equivalence, ker(H→L)=0.

As H is hereditary, H→L is a homological ring epimorphism. This
last statement is the classical hereditary universal-localization theorem,
not a consequence of injectivity alone.

## 4. Localizing the source extension

Set C=C(A)=[k N;0 H]. Regard Σ as maps between the corresponding
old projectives of C. Universal localization commutes here with the
triangular construction:

    C_Σ ≅ D(A):=[k, N⊗_H L; 0,L].                       (4.1)

To check the universal property, a homomorphism from C to another
ring restricts on the old corner to a map from H. Inverting Σ
extends that map uniquely to L. The map on N extends uniquely by
tensoring to N⊗_H L; this supplies precisely the remaining corner
of the triangular algebra. No reverse corner from the old vertices
to the new source is created.

Since N satisfies (1.2), it already has the corresponding L-module
structure, and its canonical map

    N → N⊗_H L

is an isomorphism. This is the usual unit isomorphism for modules
in the restriction image of a ring epimorphism. Thus C→D(A) is
injective, using §3 on its old corner.

It is also homological. As a right C-module, D(A) is the direct sum
of the original source projective (k,N) and the old-corner module
(0,L). The latter has projective dimension at most one because H
is hereditary and old H-projectives remain C-projectives. Hence

    pd_C D(A)≤1.

Every universal localization has Tor₁^C(D(A),D(A))=0. The projective
dimension bound kills all higher Tor groups. This proves that the
ring epimorphism is homological and that derived restriction is fully
faithful. This argument supplies the homological claim for C, which
need not be hereditary; applying the hereditary theorem to C directly
would be invalid.

## 5. The target is fixed and normed

Under the equivalence with G, D(A) is Morita equivalent to

    B(A)=[k N_G;0 G].                                    (5.1)

The arrow automorphisms and module isomorphisms in §2 show that,
at fixed corner dimensions, all B(A) are isomorphic by isomorphisms
fixing the vertex idempotents. Let B₀ be the coordinate-inclusion
representative.

Choose coordinate vectors for each leaf of N_G and p for its
one-dimensional central space. After normalizing the injections,
each arrow sends one chosen leaf vector to p and every other chosen
vector to zero, or sends every vector to zero. The union of the
path basis of G, the new source identity, and these module vectors
is therefore a multiplicative basis of B₀. It is normed: all
nonidentity basis elements lie in the radical, and its powers are
spanned by the basis elements that occur as products of the
corresponding lengths. Thus B₀ admits a normed multiplicative basis.

Its dimension and vertex count are

    dim B₀=n+4+d+Σᵢhᵢ+2r,    number of simples=n+3.        (5.2)

It has global dimension at most two. If r>0 its radical cube is
zero and its radical square is nonzero, so its Loewy length is three.
When r=0 it is hereditary.

More precisely, D(A) is the matrix expansion of B(A) in which the
new source has multiplicity one, the star center has multiplicity t,
each leaf i has multiplicity two, and z has multiplicity one.
This follows from (3.2) and the source projective in (4.1).
The isomorphisms B(A)≅B₀ preserve the vertex types, so their matrix
expansions give one fixed isomorphism type D₀ for all D(A).
Expanding each corner basis with matrix units proves directly that
D₀ has a normed multiplicative basis. Its dimension is

    dim D₀=dim L+1+dim N
           =t²+3n+3+2tΣᵢhᵢ+td+4d.                     (5.3)

The isomorphisms to D₀ need not identify the embedded copies of C(A)
or H. Those embeddings retain the information eliminated by the
arrow-coordinate changes in G.

We have proved, for every split basic finite-dimensional input A,

    A normed ⇔ C(A) normed,
    C(A) ↪ D₀ is a finite-dimensional homological
                   universal localization,
    D₀ is normed and depends only on the corner dimensions. (5.4)

The first equivalence is Claim 110; the new assertions are the second
and third lines. In particular existence of such a localization cannot
be a sufficient recognition criterion, even on the full-scope reduction
class.

## 6. The normed/non-normed pair and the remaining problem

For the local four-dimensional pair used in Claims 110–111,

    n=1, d=4, r=3, c₁=4, h₁=15, t=7.

The star G has three vertices, with 15 arrows from one leaf and
four from the other to the center. It has dimension 22. The module
N_G has dimension vector (1,3,3) and total dimension seven. Thus
B₀ has dimension 30, while L and D₀ have dimensions 292 and 309.

Both 35-dimensional source extensions therefore embed by homological
universal localizations into the same 309-dimensional normed algebra,
whose basic representative is the 30-dimensional B₀. One source
extension is normed and the other is not. All assertions hold over
every algebraically closed field through the existing input pair.
These dimensions are symbolic consequences of (3.4), (5.2) and (5.3),
not a new finite computation.

This also sharpens the mixed-Yoneda issue from the preceding note.
Keeping the whole category generated by P,Tᵢ,S_z, with N marked
and the attachment sequence designated, still loses the answer:
§2 identifies all that structure. The actual embedding into mod H,
including the projectives not lying in that subcategory and their
composition with it, is not identified.

The next recognition task must control this ambient embedding or the
equivalent localization gluing. No full criterion for it is proved.
Neither classification of the abstract star modules nor testing
normedness of the localization target can supply the missing condition.

## 7. Precise precedents

The local source for the hereditary localization statements is Henning
Krause and Jan Šťovíček, *The telescope conjecture for hereditary rings
via Ext-orthogonal pairs*, arXiv:0810.1401v2:

https://arxiv.org/abs/0810.1401v2 .

Local source:
references/items/arxiv/0810.1401v2/source/arxiv-source.tex.
Lines 1099–1118 define universal localization and identify its module
category with the modules on which Hom(σ,-) is invertible.
Lines 1120–1142 give the equivalence between universal localizations
and homological ring epimorphisms for hereditary rings.
The present H satisfies that exact hypothesis.

For the nonhereditary source C, the separate input is the general
Tor₁-vanishing of a universal localization, stated in Frederik Marks
and Jorge Vitória, *From ring epimorphisms to universal localisations*,
arXiv:1207.4669v1, source lines 303–317:

https://arxiv.org/abs/1207.4669v1 .

Local source:
references/items/arxiv/1207.4669v1/source/arxiv-source.tex.
That source uses left projectives; passage to the opposite ring gives
the right-projective convention here. The projective-dimension bound
needed for higher Tor is proved in §4. Lines 240–249 record the
standard equivalence with fully faithful derived restriction.

The star category is the explicit extension category of a semibrick
with one layer of Ext arrows; its description is a classical mechanism.
Sections 1–5 give the entire calculation needed here. No priority
claim for the particular localization or normed-target boundary is
made, and no exhaustive citation audit is asserted.

## Canonical implications

- Retain the separate projective-functor obstruction of Claim 111:
  the new internal-category equivalence does not contain every
  ambient projective and so does not subsume that functor statement.
- Record the injective homological localization to a fixed normed
  target as a distinct full-scope reduction boundary.
- Refine the attachment entrance: even all internal mixed Yoneda
  products of the fixed rigid end terms and the brick are insufficient;
  the ambient embedding must be retained.
- Keep the full intrinsic-characterization goal active and unresolved.
