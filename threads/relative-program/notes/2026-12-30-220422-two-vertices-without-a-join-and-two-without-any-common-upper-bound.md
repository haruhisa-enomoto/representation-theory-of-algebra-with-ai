# Two vertices without a join, and two without any common upper bound

Date: 2026-12-30T22:04:22+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. The two ordinary module categories

Over any field k take right modules, with paths written in
travel order. Let Γ have quiver

    1 ─a→ 2 ─b→ 3,          1 ─c→ 3,

and no relations. For Λ add

    0 ─d→ 1,                dab = dc.

In either case let Iᵢ be the indecomposable injective at i.
Use the [hereditary graph](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
on finite additive summand-closed families. Take the size-three
component of A = {I₁,I₂,I₃}.

* In mod Γ the component has a quotient-closed source and
  a submodule-closed sink. Two vertices have **no join**.
* In mod Λ the component has a source and no sink. Two
  vertices have **no common upper bound**. It has neither
  closed vertex.

Both components are infinite acyclic posets under reachability.
In fact every comparison is an arrow. Both have single exchanges
as their covers. Taking opposite algebras gives the dual failures.

The pair of vertices witnessing the assertions is given by
the same formulas in the two examples. For a path u:i → j
let I(u):Iⱼ → Iᵢ be dual to right multiplication by u on
the left ideals. Use the families

    X = {I₁, I₃, ker I(b)},
    Y = {I₂, ker I(a), ker (I(a),I(c))}.

The last map has domain I₂ ⊕ I₃. We verify the formulas in §3.

## 2. Why the whole component can be described

Write B for either algebra and e for the sum of the three old
idempotents. Then eBe=Γ. Set W=0 for B=Γ, and W=e₀Λe for
B=Λ. As a right Γ-module the latter W has one-dimensional
spaces, with all three maps identities. Indeed the paths d, da
and dc=dab give its basis.

Let H consist of the modules admitting a short exact sequence

    0 → z → a₀ → a₁ → 0,            a₀,a₁ in A.

These are precisely the objects of H⁺(A) and its extensions
are the ambient ones since A consists of injectives. For Γ,
H is the entire module category. In mod Λ it consists exactly
of the z with Extⁱ(S₀,z)=0 for all i ≥ 0, including Hom in
degree zero. Indeed the condition excludes I₀ from all terms
of a minimal injective resolution, since the differentials kill
the socles. All old simples have projective dimension at most
one by their path presentations, so every later term is zero.
The converse follows by applying Hom(S₀,−). Thus H is closed
under two-out-of-three in short exact sequences in both cases.

Every vertex of the component lies in H by the rows of an
arrow applied in either direction. Every such vertex is rigid
in the ambient category by the [presilting argument](2026-12-30-220246-the-order-in-a-presilting-component-without-any-finiteness-of-neighbourhoods.md).
Consequently the vertices are precisely the full-size rigid
families in H, since all these occur as outgoing neighbours
of A. An arrow V → V′ implies Ext¹(V′,V)=0 by the same
argument, and the converse holds by [agreement of the local
orders](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#2-one-sided-hereditary-categories).
In particular every comparison is an arrow.

Here is the explicit coordinate poset for this component.

    {functorially finite torsion classes of mod Γ contained in N},
    N = {M | Hom_Γ(M, Γ ⊕ W)=0}.                                (1)

Indeed the endomorphism algebra of the basic sum J=D(Be)
of A is Γ, with J a left Γ-module. The defect class on A
is exactly N. Given a projective presentation in mod Γ,
write its differential as Hom(J,f) for f:a₀ → a₁ in A.
The cokernel M belongs to the defect class precisely if f
is epic. This is equivalent to M ⊗_Γ J = 0, by evaluation
on the two projectives, or Hom_Γ(M,Be)=0 by duality.
But Be=Γ ⊕ W. Now apply [the local description by torsion
classes](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#4-simultaneous-exchanges-without-a-greatest-outgoing-arrow).
Here the module attached to z is Δz = Ext¹(J,z). A family V
has coordinate the Δz for which Ext¹(V,z)=0.

## 3. The two vertices

Let Sᵢ denote the simple at i, and let E be the Γ-module
with c the identity between one-dimensional spaces and zero
space at 2. The two torsion classes to use are

    U = add S₂,             V = add(S₁,E).

The latter consists exactly of the modules supported on 1,3
for which c is onto, so both are torsion classes and clearly
functorially finite. Both belong to (1). In Γ and W the
maps a and b act injectively. Thus a map from S₂ is zero,
and a map from S₁ or E must be zero at 1, hence everywhere.

The projective presentations of S₂, E, S₁ have differentials
given by b, a, (a,c) respectively between the corresponding
projectives. By §2 the three maps of injectives in §1 are
therefore onto. Their kernels have these three indecomposable
defects. Each kernel is indecomposable because it has no
injective summand by minimality, and the defect equivalence
is modulo A.

For a row x → a₀ → a₁, vanishing of Ext¹(x,z) in H is
surjectivity of Δz(a₁) → Δz(a₀). Thus for X the tests on
a module M=Δz are M₁=M₃=0 and surjectivity of b. For Y
they are M₂=0 and surjectivity of a and of the column
(a,c). These give precisely U and V. Each family passes
its own tests on its members, proving rigidity and hence
the vertex assertions.

## 4. An obstruction over every field

Let T be the least torsion class in mod Γ containing U and V.
For m ≥ 1 take Zₘ with space kᵐ at each vertex, a=c=1 and b
a single nilpotent Jordan block Jₘ. Then Zₘ belongs to T.
The Jordan flag gives factors Z₁, and Z₁ is an extension of E
by S₂.

We claim that **no** functorially finite torsion class containing
U and V is contained in the left Hom perpendicular of the
three-identity module W of §2. Suppose otherwise. Such a class
is generated under sums and quotients by some G. For instance
take the target of a left approximation of the regular module.
Since Hom(G,W)=0, every map G → Zₘ has image at each vertex
inside ker Jₘʳ for a single r independent of m.

Here are details of the uniform bound. Use the representation
with three rank-one free k[t]-modules, a=c=1 and b=t. The
equations for maps from G form a finite matrix L(t) with entries
in k[t], with one unknown per basis vector of G at each vertex.
At t=1 this matrix has full column rank by Hom(G,W)=0. Take
a square minor using all columns with determinant p(t) nonzero
at 1. The adjugate shows that p(t) kills every solution over
any k[t]-algebra. Use k[t]/(tᵐ) to obtain Zₘ, and write
p(t)=tʳu(t) with u(0)≠0. This proves the bound. For m>r no
sum of copies of G can surject onto Zₘ, a contradiction.

For Λ, (1) therefore has no common upper bound of U and V.
There is no sink either. Indeed at any functorially finite
class properly below N there is a larger one still in N
by [the universal extension step](2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md#3-a-step-toward-any-larger-class)
applied to H. The class N cannot itself be functorially finite
by the same obstruction. Upward steps also prove infinitude.
The unique source A misses the quotient S₀ of I₁. Thus neither
closed family occurs.

For Γ the whole N is functorially finite, since H has enough
projectives. The classes U and V therefore have common upper
bounds in (1). But T, which is also contained in the left
Hom perpendicular of W since that is a torsion class, is not
functorially finite. No larger functorially finite class can
be a least upper bound, by the argument below. Thus the
component is not a lattice, and it must be infinite. Here the
injectives and projectives are the two closed ends.

## 5. Moving strictly down toward a torsion class

For precision, the fact needed above is that whenever a
functorially finite torsion class Z properly contains a
torsion class T in mod Γ, there is a functorially finite
torsion class Z′ with T ⊆ Z′ ⊊ Z. We give the deduction for
arbitrary fields. Apply the universal extension step to the
opposite algebra and the [exact category of maps of projectives](2026-12-30-211613-simultaneous-mutation-and-the-polygons-between-exchange-sequences.md#5-every-representation-finite-algebra-occurs-in-this-way).
Its two presentations work without finite representation type.
Its defect class is the entire module category, so the step
moves any functorially finite torsion class strictly up inside
a larger torsion class.

The order-reversing bijection Z ↦ D(Z^⊥) on torsion classes
for opposite algebras preserves functorial finiteness. Here
the perpendicular uses Hom, and invertibility follows from
the torsion sequence in a length category. For a direct
verification of finiteness, use the same category of maps of
projectives. If X is its full-size rigid family corresponding
to Z, then Z consists of the quotients of sums of cokernels
of the maps in X. Indeed the category on the injectives
and X consists of deflation targets from X, and cokernel
takes deflations to epimorphisms. The reverse inclusion uses
quotient closure. Apply projective duality to the maps of
X and reverse the arrows, giving the full-size rigid family
X* over the opposite algebra. For f:P₁ → P₀ in X, the
surjectivity test from §3 for f* on a module DV is the dual
of injectivity of

    Hom(P₀,V) → Hom(P₁,V).

That is exactly Hom(coker f,V)=0. Thus X* gives D(Z^⊥).
Apply the upward step between D(Z^⊥) and D(T^⊥) and return
by this bijection. When Z ⊆ N the new class automatically
lies in N too. This proves the needed assertion.

## 6. Scope and precedent

The failure of joins for functorially finite torsion classes
is classical. See Iyama, Reiten, Thomas and Todorov, [Lattice
structure of torsion classes for path algebras](https://arxiv.org/abs/1312.3659v2),
source,
lines 172–178, 463–472, 646–655 and 842–863, for their field
convention, the intermediate-class property and obstructions
using modules with extensions in both directions or a tube.
The CE subcategory investigation
also uses the intermediate-class property in a different
embedding. Here the two witnesses are given directly in
the graph. The one-point extension imposes an extra vanishing
condition on the **entire component**. The determinant argument
and §5 make the examples independent of algebraic closedness.

## Canonical implications

In infinite components even a closed source and sink need
not give a lattice. Acyclicity and existence of a source
alone need not even give common upper bounds, already for
finite-dimensional algebras and families of size three.
