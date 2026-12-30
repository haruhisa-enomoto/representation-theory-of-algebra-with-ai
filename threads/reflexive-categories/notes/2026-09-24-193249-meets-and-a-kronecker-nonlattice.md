# Meets of categorical representatives and a Kronecker nonlattice

Date: 2026-09-24T19:32:49+09:00
Agent: /root
Status: proved/agent; classical Kronecker inputs checked in the cited source

## Question and answer

The owner asks whether the representatives in a finite-dimensional algebra's
class form a lattice when its reflexive completion has infinitely many
indecomposables, and asks the analogous question for Hom-finite
Krull–Schmidt categories. The answer depends on which representatives are
allowed:

- Finite-dimensional algebra representatives always form a distributive
  lattice, even for an infinite completion. In the infinite case this
  lattice has a least element but no greatest element.
- All Hom-finite categorical representatives form a poset with greatest
  element and binary joins. Even a class containing a finite-dimensional
  algebra, hence having a least element, can fail to have a binary meet.
- For a general Hom-finite categorical class a least element is not
  guaranteed either. The nilpotent-module example already gives two
  representatives without any common lower representative.

The new point is an explicit failure of a binary meet in the second case.
The previous Kronecker example showed failure of directed-union closure;
that alone did not establish absence of a binary meet.

## Conventions and existing inputs

Categories are essentially small, Hom-finite, additive, idempotent complete
and k-linear. Write Ψ(C)=ref_fp C, requiring finite presentation of both
functor and conjugate. Fix a completion E. The poset P(E) consists of full
replete additive summand-closed C⊆E for which restricted Yoneda gives
E≃Ψ(C). These are compatible representatives, ordered by their actual
inclusions in E. Abstract equivalence classes are autoequivalence orbits
and are not the elements of this inclusion poset.

The [preceding poset note](2026-09-24-132515-posets-and-classification-inside-a-reflexive-class.md)
proves the greatest-element and binary-join statements, the finite-subset
description of algebra representatives, and

    C∈P(mod B) ⇔ C is functorially finite and contains proj B and inj B

for a finite-dimensional B. The
[categorical enlargement theorem](2026-09-13-222231-categorical-enlargements-and-failure-of-minima.md)
allows adjoining any finite number of objects of E to a representative.

## A meet must be the literal intersection

**Proposition.** For any family (C_i) in P(E), its meet exists if and only
if the full intersection U=∩_i C_i belongs to P(E). When it exists it is U.

**Proof.** If U is a representative, its universal property is immediate.
Conversely, suppose L is a greatest lower bound. For every X∈U,
finite adjoining gives

    L_X=add(L∪{X})∈P(E).

Since L and X lie in each C_i, L_X is another lower bound. Greatestness
forces L_X⊆L, hence X∈L. This proves U⊆L; the opposite inclusion follows
from L being a lower bound. Thus L=U. The empty family has meet E. ∎

More strongly, if U is not a representative but there is a lower bound L,
then L is not maximal among lower bounds: choose X∈U outside L and adjoin
it. This proves absence of a meet, rather than merely failure of the most
obvious candidate.

The proof also applies over a commutative coherent base when every Hom
module is finitely presented over that base, since finite adjoining is
available in that domain. No general-ring version without a finite-adjoining
hypothesis is asserted.

## Finite algebra representatives always form a lattice

Let E≃ref A for finite-dimensional A, and identify E=ref D for its
canonical basic minimum D. Put I=ind E and K=ind(proj D). The subposet
P_alg(E) is

    {T⊆I : K⊆T and T is finite}.

For finite T and S containing K, both T∩S and T∪S still satisfy these
conditions. Consequently their intersection and union are meet and join,
and the lattice is distributive. Equivalently it is the lattice of finite
subsets of I\K, including the empty optional subset.

If I is infinite there is no greatest element: any finite T can be
enlarged by an omitted label. This does not prevent it from being a
lattice; a lattice only requires binary meets and joins. It is not a
complete lattice. If I is finite, all categorical representatives are
finite, and P_alg(E)=P(E) is a finite Boolean lattice.

## Two representatives whose meet does not exist

Let k be algebraically closed, B the Kronecker algebra of the quiver
1⇉2, and E=mod B. Write P_n, I_n for its indecomposable preprojective
and preinjective modules, n≥0, using dimension vectors

    dim P_n=(n,n+1),       dim I_n=(n+1,n).

Thus P₀,P₁ are projective and I₀,I₁ injective. Let R_λ(r), for
λ∈k∪{∞} and r≥1, be the regular indecomposables. The classification
into these three families and the Hom/Ext facts used below are classical;
precise source information appears at the end.

Define U to be the additive closure of all preprojectives, all regulars,
and I₀,I₁. Put

    C_even = add(U ∪ {I₂,I₄,I₆,...}),
    C_odd  = add(U ∪ {I₃,I₅,I₇,...}).

Both contain all projectives and injectives. Krull–Schmidt gives

    C_even∩C_odd=U,       add(C_even∪C_odd)=E.             (1)

### Both categories are representatives

For n≥0 there is an exact sequence

    0→I_{n+2}→I_{n+1}²→I_n→0.                          (2)

Here is an explicit description. Realize I_m by the two truncations
k^{m+1}→k^m deleting the last and first coordinates. Let d₀,d₁:I_m→I_{m−1}
be the corresponding truncations at both vertices. The maps in (2) are
(d₀,d₁)ᵗ and (d₁,−d₀). The truncations commute. The first map is
injective at each vertex, the second surjective, and the dimensions
identify the kernel, proving exactness.

For a missing I_n in either category, n≥2, both neighbors I_{n−1}
and I_{n+1} belong to that category. The maps

    I_{n+1}²→I_n,       I_n→I_{n−1}²                    (3)

are a right and left approximation, respectively. We verify their
factorization properties directly instead of assuming them from a diagram
of the Auslander–Reiten quiver.

For the right approximation, take an indecomposable X in the category.
If X is preprojective or regular, Ext¹_B(X,I_{n+2})=0; applying Hom(X,−)
to (2) gives the desired factorization. If X=I_m with m>n, then
Ext¹_B(I_m,I_{n+2})=0, and the same argument applies. If m<n,
Hom_B(I_m,I_n)=0. The remaining case m=n is excluded by choice of I_n.

For the left approximation, use (2) with n replaced by n−2. If X is
preprojective or regular, Hom_B(I_n,X)=0. If X=I_m with m>n, this Hom
also vanishes. For m<n, Ext¹_B(I_{n−2},I_m)=0, so applying Hom(−,I_m)
to that sequence gives factorization through the second map in (3).

Objects already in the category have identity approximations. Direct sums
handle arbitrary modules. Thus C_even and C_odd are functorially finite,
and the module-category criterion puts both in P(E).

### The intersection is not a representative

Suppose q:U₀→I₂ were a right U-approximation. The module U₀ contains
only finitely many regular summands, hence only finitely many regular
parameters. Choose λ∈k outside those parameters and put S_λ=R_λ(1).
Then

    Hom(S_λ,P_n)=0 for all n,
    Hom(S_λ,R_μ(r))=0 for μ≠λ,
    Hom(I₀,I₂)=Hom(I₁,I₂)=0,
    Hom(S_λ,I₂)≅k.

Every composite S_λ→U₀→I₂ is zero: maps through the preprojective or
regular summands vanish on the first leg, and those through I₀,I₁ on
the second. This contradicts Hom(S_λ,I₂)≠0. Thus U is not
contravariantly finite, and does not belong to P(E).

The meet proposition now proves that C_even and C_odd have no meet.
They nevertheless have many common lower representatives. With
G=P₀⊕P₁⊕I₀⊕I₁, each add(G⊕X), X∈U, is one of them. A greatest
lower bound would have to contain every such X and hence equal U.

### The class contains a finite-dimensional algebra

The module G is a finite generator-cogenerator, and add G is the least
representative of E. Let Γ=End_B(G). Then Γ is finite-dimensional and

    ref Γ≃E=mod B.

In particular this is a class of a finite-dimensional algebra with an
infinite completion. Its full categorical poset has both bottom add G
and top E, and has binary joins, but is not a lattice. The two witnesses
are infinite categories, so there is no contradiction with the lattice
of finite algebra representatives.

## A simpler failure for general Hom-finite categories

For E the finite-dimensional nilpotent k[t]-modules, the
[complete representative classification](2026-09-13-222231-categorical-enlargements-and-failure-of-minima.md)
identifies P(E) with unbounded subsets of the positive integers. The
even lengths and odd lengths give two representatives with zero
intersection. Since E is nonzero, the zero category is not a
representative. These two elements have no common lower bound at all.
This establishes failure of the lattice property in the Hom-finite
Krull–Schmidt domain without using any order over a local base ring.

## Literature inputs and verification

The Kronecker decomposition and explicit matrices are checked in
Csaba Szántó and István Szöllősi, *Preinjective subfactors of preinjective
Kronecker modules*, arXiv:1309.4710v1, local
`references/items/arxiv/1309.4710v1/source/arxiv-source.tex`, lines 288–381.
Their arrows are 2⇉1, so exchange the vertex names to obtain our dimensions.

For the Hom and Ext formulas, the checked published source is István
Szöllősi, *The extension monoid product of preinjective and preprojective
Kronecker modules*, Acta Sci. Math. (Szeged) 80 (2014), 419–432,
DOI 10.14232/actasm-012-315-9, Lemma 1, printed p. 423:
[publisher PDF](https://www.acta.hu/download.phtml?id=3270).
Its relevant assertions, with P preprojective and R regular, are

    Hom(R,P)=Hom(I,P)=Hom(I,R)=0,
    Ext¹(P,I)=Ext¹(R,I)=0,
    dim Hom(I_n,I_m)=max(0,n−m+1),
    dim Ext¹(I_n,I_m)=max(0,m−n−1),
    Hom(R_λ(r),R_μ(s))=0 for λ≠μ,
    dim Hom(R_λ(1),I_n)=1 for λ∈k∪{∞}.

The introductory sentence of Lemma 1 interchanges the names R and P;
the definitions preceding the lemma, its indexed formulas and part (a)
fix the intended convention. Its formula page was visually checked.
The source statements are classical literature inputs; the approximation
construction and nonlattice consequence are agent deductions.

Local original:
`references/items/papers/szollosi-2014-extension-monoid-product/original/paper.pdf`.
The identical download remains at
`references/inbox/szollosi-2014-extension-monoid-product.pdf`.
The repository preparation tool produced
`references/derived/text/szollosi-2014-extension-monoid-product.txt`
and its metadata for physical pages 4–6. Physical page 5 was rendered as
`references/derived/pages/szollosi-2014-extension-monoid-product_p5.png`.
The original SHA-256 is
`0575d1135fc6b58b5f74d7f14ff47b9d3bbb380da7967127bf0632c42602ac0a`.

No QPA or finite-scope computation is used: (2) is checked symbolically
for every n, and the approximation and nonexistence arguments are uniform.
No publication-novelty assertion is made.

## Canonical implications

Claim 40 gains the theorem identifying every existing meet with its
intersection in the Hom-finite domain. Claim 94 gains the explicit
failure of a binary meet in a finite-dimensional algebra class, while
its earlier directed-union obstruction remains valid. Claim 81's finite
algebra classification already implies the positive distributive-lattice
statement and needs no new scope assertion. The earlier note is retained
as the record of what had then been proved.
