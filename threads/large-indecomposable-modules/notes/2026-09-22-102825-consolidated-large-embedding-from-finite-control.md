# The large Kronecker embedding from finite morphism control

Date: 2026-09-22T10:28:25+09:00
Agent: GPT-6
Status: proved/agent; audited and consolidated by the developing agent, without independent audit or owner checking.

The assumed background is finite-dimensional representation theory, including
Krull–Schmidt, radicals, quiver representations and filtered colimits of
modules. Modules are unital left modules; sums and dimensions are algebraic.

Let K be the Kronecker quiver 1 ⇉ 2. Write its representations as
T=(V,W;a,b), where a,b:V→W, and put

    D = {T : ker a ∩ ker b=0},
    C = {T∈D : a(V)+b(V)=W},
    S_+=(k,0),       S_-=(0,k).

Their finite-dimensional parts are D_fin and C_fin. A morphism is a pair
(g,h) with ha=a′g and hb=b′g. Exact sequences in D have all three terms
in D and are exact in Mod kK. A representation embedding is an exact
k-linear functor preserving indecomposable objects and reflecting
isomorphism classes; fullness is not required.

**Theorem.** For every representation-infinite finite-dimensional algebra A
over an algebraically closed field k, a chosen finite Bongartz embedding
F_fin:D_fin→mod A extends to a representation embedding F:D→Mod A.
It commutes with arbitrary direct sums and filtered colimits and preserves
every infinite k-dimension. For T,U∈C there are k-linear retractions

    ρ_(T,U):Hom_A(FT,FU)→Hom_K(T,U),      ρF=1,

respecting identities and composition, whose kernels form an ideal with
n_A-th power zero for one fixed n_A≥1. Reflection includes decomposable
objects. No locality hypothesis is imposed on their endomorphism rings.

We use Bongartz's specified finite constructions. The proof below checks
finite morphism control and then passes to arbitrary modules. In particular,
no extension of a bare finite representation embedding is asserted.

## 1. The finite constructions used

Basic Morita reduction and inflation reduce A to a connected basic minimal
representation-infinite quotient B. Bongartz's proof supplies a faithful
exact finite representation embedding F_fin on D_fin in one of these forms.

1. **Socle quotient.** A quotient B→B₀ has independent
   s,t∈e_x(rad B₀)e_y, with e_x,e_y chosen primitive vertex idempotents
   and s,t annihilated on both sides by rad B₀. Before inflation, the
   finite functor is

       F_fin(V,W;a,b)=(B₀e_y⊗W)/{s⊗a(v)+t⊗b(v):v∈V}.

2. **Covering.** There is a torsion-free Galois covering π:R→B and a finite
   full convex subcategory Γ⊂R. An exact fully faithful finite functor
   L_fin:mod kK→mod Γ has nonzero simple images P_+=L_fin(S_+),
   P_-=L_fin(S_-) with disjoint supports. Extend its values by zero to R;
   then F_fin=π_*L_fin.

3. **Winding.** A primitive cyclically reduced closed walk in a presentation
   B=kQ/I gives a cycle quiver D_w with r≥2 vertices and a source u.
   The finite functor L_fin puts V at u, W elsewhere, a,b on the two
   outgoing arrows and identities on the remaining arrows. For the winding
   p:D_w→Q, F_fin=p_*L_fin. Pushdown takes direct sums over vertex fibres
   and places arrow maps in the corresponding blocks.

These are finite data, including that the specified F_fin takes values in
mod B and is a representation embedding. Their exact locators appear in
Section 6. In case 2 the simple's multiplicity one in Bongartz's finite
extension gives disjoint support; any duality is applied in finite dimension.
Convexity makes extension by zero exact and fully faithful. In case 3,
the identity arrows connect all vertices other than u, so their morphism
equations give full faithfulness of L_fin. Its simple images also have
disjoint supports. Faithfulness of F_fin follows from the top in case 1
and from full faithfulness and fibre sums in cases 2–3.

We only need to examine finite images already known to be B-modules.
Their filtered colimits remain B-modules. Thus a separate construction of
an arbitrary-dimensional winding, or a new relation check for it, is unnecessary.

## 2. Extending finite control

This section works over any field and with any finite-dimensional target A.
Suppose F_fin:D_fin→mod A is a faithful exact representation embedding,
and suppose the retractions in the theorem exist on C_fin with one
uniform kernel exponent n. We prove the asserted large extension.

**Colimits, exactness and dimensions.** D is closed under submodules,
extensions and filtered colimits. C is closed under summands and filtered
colimits. Every object of D is a union of finite D submodules. For T∈C,
the finite submodules

    T(V₀)=(V₀,a(V₀)+b(V₀);a,b),      dim V₀<∞,

are cofinal: enlarge V₀ to include preimages under a,b of any specified
finite target data. Finite K-modules are finitely presented. Consequently
D and C are the respective filtered-colimit completions of D_fin and C_fin.
Define F(T)=colim_(U⊂T, dim U<∞) F_fin(U). Finite presentation identifies
maps into these source colimits, so this defines a functor commuting with
filtered colimits and extending F_fin. Finite additivity gives arbitrary sums.

For a short exact sequence in D, intersect its kernel with each finite
submodule of the middle term and take that submodule's image in the
quotient. These give finite exact sequences in D whose colimit is the
original sequence. Exactness of F_fin and of filtered module colimits
proves exactness of F. If F(f)=0, restrict f to a finite U and factor it
through a finite V in the target. Since F_fin(U) is finitely presented,
its map into the target colimit becomes zero at a later finite stage.
Faithfulness of F_fin forces f|U=0. Thus F is faithful.

The regular module kK and its direct sums and submodules belong to D.
A free presentation of T in D gives

    dim F(T) ≤ (dim F_fin(kK)) dim T.

Put P=F_fin(S_-), a nonzero finite module. Faithfulness embeds
W=Hom_K(S_-,T) into Hom_A(P,F(T)), so

    dim W ≤ (dim P) dim F(T).

Joint injectivity gives dim V≤2 dim W. If T is infinite-dimensional,
dim T=dim W, and the two inequalities give dim F(T)=dim T.

**Morphisms.** For X,Y∈C, finite presentation gives

    Hom_A(FX,FY)=lim_U colim_V Hom_A(F_fin(U),F_fin(V)),
    Hom_K(X,Y)=lim_U colim_V Hom_K(U,V),

over their cofinal finite C submodules. The finite retractions are natural
under source morphisms because they respect composition and split F_fin.
They therefore induce retractions ρ in these formulas. Successive finite
factorizations verify compatibility with composition.

If ρ(f)=0, any representative φ:F_fin(U)→F_fin(V) of its restriction
satisfies ρ(φ)=0: the composite V→Y after ρ(φ) vanishes, and V→Y is
injective. For n composable kernel maps, choose successive finite
factorizations starting from any F_fin(U). All n finite representatives
are in the finite kernel, so their product vanishes. The extended kernel
has the same exponent n. Idempotents modulo a nilpotent ideal prove
preservation of indecomposability on C; applying ρ to inverse maps proves
reflection there. The target transition maps need not be injective.

**The remaining simple summands.** If a finite-dimensional indecomposable
module P satisfies (rad End_A(P))^ℓ=0 for ℓ≥1, then on modules having no P direct
summand, maps factoring through arbitrary sums of P form an ideal J with
J^(ℓ+1)=0. Indeed every composite P→X→P is radical: a unit would split
P off X. Maps between sums of P are column finite. A product of ℓ+1
factorizations therefore contains ℓ middle matrices with entries in
rad End(P), and vanishes.

For P=F_fin(S_-), each F(T₀), T₀∈C, has no P summand. A split inclusion
P→F(T₀) would factor through a finite F_fin(U₀), by finite presentation;
composing the colimit map with the retraction splits P off that stage.
Finite Krull–Schmidt and the finite embedding would force an S_- summand
in U₀∈C, a contradiction. This argument does not require the stage to
inject into the colimit.

Every T∈D decomposes as T₀⊕S_-^(I), T₀∈C, by choosing a complement to
a(V)+b(V). Given an isomorphism X⊕P^(I)→Y⊕P^(J), where X=F(T₀) and
Y=F(U₀), write it and its inverse as [a b;c d] and [a′ b′;c′ d′]. Then

    a′a=1_X−b′c,       aa′=1_Y−bc′.

The correction terms belong to the nilpotent ideal just proved, so a
is invertible. This also covers zero objects. Reflection on C gives
T₀≅U₀. Block elimination gives P^(I)≅P^(J); since P has positive finite
dimension, |I|=|J|. This proves reflection on D. Every indecomposable
in D is either in C or is S_-, which proves preservation of all
indecomposables. No infinite Krull–Schmidt theorem has been used.

## 3. One matrix lemma

Let E be a unital algebra of block matrices on a nonempty finite sum
⊕_(i∈S) X_i of nonzero spaces, preserving a partition of S into fibres
of size at most m, where m≥1.
Let δ extract the block diagonal. Assume δ(E)⊂E, each coordinate
evaluation of E₀=δ(E) is injective, and ker δ is spanned by matrices with
at most one nonzero block in each row and column and with a zero column.
Then δ:E→E₀ is a split algebra surjection and (ker δ)^m=0.

A nonempty product of the sparse spanning matrices is sparse and retains
a zero column from its rightmost factor. Its diagonal part lies in E₀
and has a zero coordinate; hence it is zero. Products with diagonal
matrices also have zero diagonal, so ker δ is an ideal. If a product of
m sparse factors were nonzero, its unique contributing chain of block
indices would visit m+1 indices in one fibre. A repeated index would
give a consecutive subproduct with nonzero diagonal, a contradiction.
This proves the lemma. No bound on the dimensions of X_i is needed.

## 4. Finite control in the three cases

**Socle quotient.** Write J₀=rad B₀ and J₀^q=0. Independence of s,t and
joint injectivity identify the relation space with S_x⊗V, and the top
of F_fin(T) with S_y⊗W. Here S_z denotes the simple at e_z. Since
sJ₀=tJ₀=0, multiplication on the top defines a canonical map

    W⊕W → e_x F_fin(T),       (w₁,w₂)↦sw₁+tw₂,

whose kernel is {(a(v),b(v)):v∈V}. A morphism of quotient modules induces
h on the tops and carries this kernel into the target kernel, recovering
a unique g with ha=a′g and hb=b′g. This is a compatible Hom retraction,
split by the map induced by 1⊗h. Its kernel consists of maps into J₀
times the target. They lower the radical filtration, so any q compose to
zero. Thus control holds even on all of D_fin in this case.

**Covering.** For a finite R-module X with support S, write endomorphisms
of π_*X in blocks. The Galois hypotheses mean a free action of G on
objects with orbit fibres and bijective incoming and outgoing lifting maps.
Retaining only blocks X(x)→X(gx) preserves the morphism equations: for
f:x→y the equation is u_y X(f)=X(gf)u_x. The identity component is
End_R(X), and every other component is sparse. Only finitely many
components occur, since S is finite. If g≠1, then gS≠S: otherwise a
positive power fixes an object, contrary to freeness and torsion-freeness.
That component has a zero column. If all vertex evaluations of End_R(X)
are injective, Section 3 applies, with m the largest support fibre.

**Primitive cycle.** Let X be a finite representation of D_w with nonzero
space at every vertex, and suppose p_*X is a B-module. Form the matching
graph H whose vertices are pairs (j,i) with p(j)=p(i) and whose edges are
pairs of equally labelled arrows, respecting their directions. Cyclic
reduction makes p locally injective on incoming arrows and on outgoing
arrows. Both projections H→D_w are locally injective on incident edges;
each component has degree at most two.

A reduced path projects to walks moving in fixed cyclic directions. A
shortest path cannot have r edges, since both coordinates would repeat
after r steps. If two vertices in one component have equal first or
second coordinate, their shortest connecting path has length divisible by
r, hence zero. Both projections are injective on component vertices.
The diagonal pairs form an entire component.

An off-diagonal component cannot project onto all r vertices. For r=2,
the cycle has a source and a sink, and the off-diagonal pairs are isolated.
For r≥3, a full projection would give a spanning path in both copies of
the cycle, extending to a cycle symmetry. A fixed vertex makes the
component diagonal. A reflection without fixed vertices reverses two
edges, at least one of which belongs to the spanning path; this contradicts
preservation of arrow direction. A nonidentity rotation preserves the
signed labels on all but possibly one edge. Equality of the full multisets
of labels gives the last equality too. This would make the word a proper
power. The shorter repeated word is closed because a repeated signed
arrow has the same initial vertex label. Primitivity excludes it.

The endomorphism equations split by these components: local injectivity
leaves at most one term on each side of an arrow block equation. Keeping
one component therefore preserves the equations, including one-term zero
equations. The diagonal component is End_(D_w)(X); every off-diagonal
component is sparse and has a zero column. With injective vertex
evaluations, Section 3 again gives a split algebra surjection with kernel
of m-th power zero, for m=max_q |p^(-1)(q)|. Endomorphisms as Q-representations
and as B-modules agree, so no extra relation argument enters this calculation.

## 5. Application and completion

In cases 2–3 let S be the union of the disjoint supports of P_+,P_-.
The exact fully faithful finite functor L_fin sends

    0 → S_-⊗W → T → S_+⊗V → 0

to an exact sequence upstairs. Hence L_fin(T)(x) is naturally P_-(x)⊗W
on supp P_- and P_+(x)⊗V on supp P_+. For nonzero T∈C_fin both V,W
are nonzero, so the support is exactly S. Either vertex component detects
a Kronecker morphism between objects of C: h=0 forces g=0 by joint
injectivity, and g=0 forces h=0 by generation. Full faithfulness of L_fin
therefore makes every support-vertex evaluation injective.

The same holds for every finite direct sum in C_fin. Apply Section 4 to
L_fin(T₁⊕⋯⊕T_t) and take its object corners. Diagonal extraction gives
the compatible Hom retractions, split by F_fin. Their kernel ideal has
exponent m: each finite composable list can be placed in such a direct
sum, whose support remains S. The bound is independent of the number
of objects and their dimensions. Zero objects cause no exception.

Section 2 now proves the large theorem in every case. Inflation preserves
Hom spaces, exactness and colimits. A fixed Morita equivalence does too;
it and its inverse use finite-dimensional bimodules and so preserve
infinite dimensions. Thus all assertions pass back to A, including the
chosen finite restriction and uniform Hom-ideal exponent.

## 6. Sources, provenance and scope

The finite construction input is Klaus Bongartz, *Representation embeddings
and the second Brauer–Thrall conjecture*,
[arXiv:1611.02017v5](https://arxiv.org/abs/1611.02017v5). The exact local
source is `references/items/arxiv/1611.02017v5/source/arxiv-source.tex`.
Theorem 6 supplies the finite embedding; its proof specifies the cases.

| Required finite datum | Checked source locator |
|---|---|
| Socle functor, exactness and finite embedding | Theorem 1, lines 193–244; non-distributive reduction, Corollary 2, lines 291–300 |
| Exact fully faithful extension functor from orthogonal bricks | Theorem 3, lines 425–462 |
| Finite embedding on D_fin and reduction | Theorem 6 and following discussion, lines 749–786 |
| Disjoint-support finite pair, up to finite duality | Lemma 4, lines 797–826; exactness at the simple's multiplicity-one vertex gives disjoint support |
| Free covering, convex subcategory and selected finite pushdown | Proof of Theorem 7, lines 855–879 |
| Primitive cycle and selected finite winding functor | Proof of Theorem 7, lines 883–905 |

The finite structural theorem retains its classification and covering
dependencies. They are not reproved here. Source hypotheses and the
earlier standalone structural derivation remain in
[frozen v2](2026-09-12-103822-frozen-mathematical-proof-v2.md). The present
argument uses the already-defined finite functor, so its extension needs
neither that derivation's separate all-powers check nor new group theory.

The transfer and cancellation come from the
[finite-control note](2026-09-20-210312-finite-kronecker-control-and-cancellation.md).
The common matrix lemma and matching geometry are the earlier
[vertex-evaluation transport](2026-09-13-101834-bongartz-embeddings-on-arbitrary-modules.md),
now used only in finite dimension. This consolidation adds no new catalog
theorem. It selects the elementary route and retains the sharper fibre
bound. The [one-relator proof](2026-09-20-210312-large-embedding-by-finite-control-and-one-relator-covers.md)
remains an alternative. The accompanying [mathematical audit](2026-09-22-102825-audit-of-finite-control-embedding-proof.md) records the audit
scope, clarifications and remaining simplification assessment. The
Göbel–Simson large Kronecker bricks give the prescribed-dimension corollary
as before; their existence is separate from this embedding proof.

## Canonical implications

This is the consolidated mathematical proof of the embedding part of
Claim 1, retaining its entire statement and Claims 13–14 as reusable
ingredients. Its status remains proved/agent. It is a proof note, not a
manuscript revision, owner check or independent audit.
