# A reflexive category without weak kernels or weak cokernels

Date: 2026-09-13T20:29:07+09:00
Agent: /root
Status: proved/agent for the example; checked literature inputs identified below

The owner asks whether ref A has weak kernels and weak cokernels, so
that its finitely presented functor categories are abelian. The answer
is negative even for a commutative six-dimensional algebra whose
reflexive category is extension-closed and Frobenius. This is a symbolic
proof using a checked theorem, not a bounded computational counterexample.

## Weak kernels and functor categories

For a small additive category C, mod C denotes finitely presented
contravariant additive functors. A weak kernel of f:X→Y is a map
u:Z→X such that C(T,Z)→C(T,X)→C(T,Y) is exact for every T.
Weak cokernels have the dual definition. The classical criteria are

    mod C is abelian ⇔ C has weak kernels,
    mod(Cᵒᵖ) is abelian ⇔ C has weak cokernels.

Only weak kernels are needed for right C-modules. For C⊆mod A full,
a weak kernel of f exists precisely when ker_modA f has a right
C-approximation: compose with the kernel inclusion, or factor a weak
kernel through that inclusion. Dually a weak cokernel exists precisely
when coker_modA f has a left C-approximation. Thus functorial finiteness
is sufficient for both properties, without extension-closure assumptions.

Checked source: Ryo Takahashi, *Resolving subcategories whose finitely
presented module categories are abelian*, Comptes Rendus. Mathématique
359(5) (2021), 577–592, DOI 10.5802/crmath.197. Definition 15(3),
Lemma 18(2), and Proposition 19 give the definition, criterion, and
approximation sufficiency. The paper calls weak kernels pseudo-kernels.
Exact locators are lines 290–295, 316–321, and 329–339 of
`references/derived/text/takahashi-finitely-presented-module-categories-2021.txt`,
printed pp. 582–583. Original:
`references/items/papers/takahashi-finitely-presented-module-categories-2021/original/paper.pdf`.
Public source: https://doi.org/10.5802/crmath.197.

## The six-dimensional algebra

Let k be any field and put

    S=k[y,z]/(y²,yz,z²),
    R=S[x]/(x²)=k[x,y,z]/(x²,y²,yz,z²).

The basis of R is 1,x,y,z,xy,xz. We prove

    ref R = {finite R-modules free over S} = Gproj R.       (1)

Here Gproj means finitely generated Gorenstein-projective, equivalently
totally reflexive, modules. Equality (1) is specific to this example.

Let τ:R→S extract the coefficient of x. Composition with τ gives
a natural isomorphism Hom_R(M,R)≅Hom_S(M,S). Its inverse sends
g:M→S to the map m↦g(xm)+xg(m); this is R-linear because x²=0.
On the S-dual the R-action is (xg)(m)=g(xm). Applying the isomorphism
twice identifies R-evaluation with S-evaluation, since τ(f(m))=g(m).
Thus M is R-reflexive iff its restriction is S-reflexive.

The established radical-square-zero calculation gives ref S=proj S,
which equals finite free S-modules. Briefly, every submodule of S^n
is S^a⊕k^b: split off vectors with unit coordinates until the remainder
is in the semisimple radical. But k*=rad S≅k² and k**≅k⁴, so
reflexivity forces b=0. This proves the first equality in (1).

Now suppose M is S-free of rank n. Multiplication by x is a matrix
d∈M_n(S) with d²=0. The module M is coker(xI−d), and

    ⋯ → R^n --xI+d→ R^n --xI−d→ R^n --xI+d→ R^n → ⋯

is exact. Indeed, writing a vector as u+xv gives
(xI−d)(u+xv)=−du+x(u−dv). This is zero exactly when u=dv,
so the kernel consists of dv+xv, precisely the image of xI+d.
Interchanging signs checks the other kernel. The R-dual complex has
transposed matrices, and the same argument proves its exactness.
Hence M is Gorenstein-projective. Conversely every Gorenstein-projective
module is reflexive. This proves (1) in every characteristic.

## The nonabelian functor categories

The second checked input is Takahashi's Theorem 37 in the same paper:
for a commutative noetherian henselian local ring T,

    mod Gproj T is abelian
    ⇔ T is Gorenstein or every finite Gorenstein-projective T-module is free.

The second alternative is called G-regular. The source also equates
these conditions with contravariant finiteness of Gproj T. Its exact
statement and proof are at lines 763–774 of the derivative, printed
p. 590. This input has status proved/literature. The author preprint
numbers it Theorem 4.2; the locator here is for the published version.

Our R is artinian local, hence complete and henselian. Its socle is
kxy⊕kxz of dimension two, so it is not Gorenstein. Nor is it
G-regular: R/(x)≅S is nonfree over R and Gorenstein-projective
by (1), or directly by the periodic complex with differential x,
since ann_R(x)=xR.

Theorem 37 gives mod Gproj R nonabelian, and (1) therefore gives
mod(ref R) nonabelian. By the weak-kernel criterion, ref R lacks
weak kernels for some morphisms. Commutativity supplies the duality
(ref R)ᵒᵖ≃ref R. If all weak cokernels existed, this duality would
give all weak kernels. Thus ref R also lacks some weak cokernels,
and mod((ref R)ᵒᵖ) is nonabelian.

This proves existence of a morphism lacking a weak kernel via the
nonabelianity theorem; no particular matrix is asserted to witness it.

## The inherited category is nevertheless Frobenius

Every short exact sequence with S-free endpoints splits over S, so
its middle term is S-free. Hence ref R is extension-closed, and all
its inherited exact sequences are S-split. The identification
Hom_R(−,R)≅Hom_S(−,S) makes finite free R-modules injective for
this structure, as well as projective. The totally acyclic complexes
above supply, for every object, a surjection from a finite free module
with reflexive kernel and an injection into one with reflexive cokernel.
Thus the inherited exact category is Frobenius, with projective-injectives
exactly add R. A projective or injective object splits off its corresponding
free object, proving the assertion about the projective-injectives.

Neither extension-closure nor even this Frobenius structure forces the
underlying additive category to have weak kernels or weak cokernels.

## Positive cases and canonical implications

Finite additive type gives both properties, since mod(add T) is the
module category of the finite-dimensional algebra End(T), and likewise
on the opposite side. This includes ref A=proj A. Hanihara's two-sided
(2,2) condition also gives both, since it gives actual kernels and
cokernels. More generally functorial finiteness in mod A suffices.

The earlier S=k[y,z]/(y,z)² example lacks actual kernels in ref S
but has both weak versions because ref S=proj S. For example
(y,z):S²→S is a weak kernel of multiplication by y.

Abelianity of mod(ref A), or of both finitely presented functor categories,
cannot be a necessary axiom for recognizing all reflexive categories of
finite-dimensional algebras. The large categories Mod C and Mod(Cᵒᵖ)
remain abelian; their finite-presentation subcategories need not.
The earlier unpointed recognition statement must retain the explicit
finite-presentation condition on the conjugate.
