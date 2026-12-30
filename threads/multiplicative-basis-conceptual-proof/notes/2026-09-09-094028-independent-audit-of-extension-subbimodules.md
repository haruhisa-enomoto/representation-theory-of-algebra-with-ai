Date: 2026-09-09T09:40:28+09:00
Agent: Codex; audit by independent subagent ext_submodule_audit

Original audit date: 2026-09-09T09:32:08+09:00
Agent: Codex /root/ext_submodule_audit

# Independent audit of extension subbimodules

Audited candidate: `extension-submodule-refinement.md` in this directory.
Audited mathematical dependency: the proof in
`threads/multiplicative-basis-conceptual-proof/notes/2026-09-09-091934-extension-embeddings-with-nonscalar-endpoints.md`,
specifically its construction, recovery, fullness, families, and bimodule-radical
arguments. No earlier audit or canonical claim was used as mathematical
evidence. Required repository boot state was read only for scope and conventions.
No computation, external theorem search, or canonical edit was performed.

## Verdict

The subbimodule refinement, the nonuniserial consequence, the C8/D7 Ext and
inflation calculations, and the distributive A9 example are mathematically
correct. The written candidate needs the two right-module notation repairs
below. These repairs do not change any action, dimension, hypothesis, or
conclusion. All checked arguments work in characteristic two.

Universal detection, minimality of any example, other possible endpoint
pairs, and consecutive-length existence are outside this verdict. The cited
dependency's separate example and external bibliographic attribution are
also outside the mathematical dependency needed here; its elementary proof
was checked directly.

## Notation repairs

1. In the candidate's Section 2, the right projective kernels are
   `b R_c ⊕ ab R_c` over C and `b R_c ⊕ k ab` over D. Write these in the
   displayed Hom formulas and the map of kernels as well. The existing
   `R_c b` notation is incompatible with literal path multiplication:
   `bc` is the nonzero path, whereas `cb` is not composable. The actual
   calculations consistently use the correct right action.
2. In Section 3, define the localized arrow without composition ambiguity:
   `b(x)=β⁻¹(δ(x))`. If maps are written in left-to-right path order, this is
   `δβ⁻¹`. The candidate's `β⁻¹δ` is the usual right-to-left function or
   column-matrix notation; it should not be left unexplained beside the
   declared path-order convention. The explicit functor with `β=id` is
   already correct.

For completeness, the radical-layer proof should treat the zero submodule
separately when choosing j. It is the last, zero radical power, so this is
only an omitted trivial case.

## Recheck of the block-extension dependency

For right A-modules, the dependency explicitly passes to left A^op-modules
before using column matrices. Choosing a vector-space splitting of an
extension produces an upper-right derivation z with
`z(ab)=u(a)z(b)+z(a)v(b)` in A^op. Conversely that identity gives an
associative action, and z(1)=0 follows from the identity at `(1,1)` in every
characteristic. The chosen block construction and its diagonal maps therefore
define a k-linear faithful exact functor with the stated endpoint sequence.

An arbitrary middle-term map preserves the designated submodule because
`Hom(U,V)=0` also kills every map between their finite direct sums in that
direction. Its endpoint maps p and s obey the usual pushout/pullback
compatibility equation. Their scalar residues exist because the endomorphism
rings of the nonzero indecomposable finite-dimensional modules are local,
and their residue division algebras are k. Independence of the chosen Ext
classes after radical reduction gives precisely the Kronecker morphism
equations.

The resulting endomorphism-ring homomorphism has the displayed functor as a
section. If `(rad R)^p=0` and `(rad S)^q=0`, a product of q maps in its kernel
has zero quotient map and hence image in the designated submodule. A further
p kernel maps kill that submodule. Thus the whole kernel ideal is nilpotent,
not merely elementwise nilpotent. A local quotient modulo this nilpotent
ideal gives a local endomorphism ring; this proves indecomposability
preservation. Applying endpoint reduction to an isomorphism and its inverse
proves isomorphism reflection.

Fullness forces the two images of the Kronecker simples to be mutually
Hom-orthogonal bricks. Conversely, under that condition, every middle-term
map differs from its scalar diagonal map by one factoring from the quotient
through the designated submodule; `Hom(V,U)=0` kills that difference. This
proves the exact claimed fullness characterization.

The functor `(Z,T) ↦ (Z,Z;id,T)` from finite-dimensional k[t]-modules is
full, exact, and reflects isomorphisms. Its endomorphisms are the intertwiners
of T. For one Jordan block they form a local algebra, and distinct
parameters give nonisomorphic modules. Adding zero Kronecker arrows and
applying the block construction preserves these assertions. The matrices
depend affinely on the parameter. Composition length follows by additivity
in the designated short exact sequence, without a basicness assumption on A.

Finally, the ideal
`(rad R)⊗S^op + R⊗rad(S^op)` of `Λ=R⊗S^op` has quotient k. Its two
summand ideals commute and its `(p+q−1)`st power is zero, so it is exactly
`J=rad Λ`. Consequently `JE=(rad R)E+E(rad S)`. This argument uses ideal
products, not a binomial-coefficient division, and is valid in characteristic
two.

## The refinement and radical layers

Both sides of the extension compatibility equation lie in
`E0⊗Hom_k(X,Y′)` because E0 is stable under both endpoint actions. Their
equality in the corresponding tensor product with E is therefore equality
in that subspace: tensoring a vector-space inclusion over k is injective.
Write the endpoint maps as scalar residues plus matrices with radical
coefficients. Reduction modulo `JE0` kills precisely those latter terms.
Independence in `E0/JE0` recovers the Kronecker equations even when the
classes vanish in `E/JE`. All subsequent parts of the checked dependency
use this recovery and the original endpoint radicals only. They therefore
apply without another hypothesis.

For the nonuniserial consequence, suppose each nonzero quotient
`J^jE/J^(j+1)E` has dimension one. Given a nonzero submodule N, choose j with
`N⊆J^jE` and `N⊄J^(j+1)E`. The one-dimensional quotient then gives
`N+J^(j+1)E=J^jE`. In the finite-dimensional Λ-module `M=J^jE/N`, this is
`JM=M`, hence M=0 by Nakayama. Thus `N=J^jE`; the zero submodule is also a
radical power because J is nilpotent. Every submodule lies in this chain,
so E is uniserial. The contrapositive proves the claimed two-dimensional
radical layer, to which the refinement applies using `E0=J^jE`.

## C8, D7, and the inflation image

The eight surviving paths of C are
`e1,a,e2,c,b,ab,bc,abc`. The ideal generated by abc is the single line
`k abc`, so D has dimension seven. The endpoint modules U and V have
disjoint vertex supports and are the regular right modules over the
respective dual-number corners. Both are indecomposable, both Hom spaces
between them vanish, and their endomorphism algebras are the stated dual
numbers.

For C, `P1=e1C` maps onto V with kernel `K=bR_c⊕abR_c`. Since
`Hom_C(P1,U)=Ue1=0`, the long exact sequence gives the asserted natural
identification `Ext_C^1(V,U)=Hom_(R_c)(K,R_c)`. The four independent maps are
`f0, cf0, f1, cf1`. Right linearity specifically means
`f(bc)=f(b)c` and `f(abc)=f(ab)c`.

The endomorphism of U labeled c postcomposes f by multiplication by c. The
endomorphism of V labeled a has the right-C-linear lift `p ↦ ap` on P1.
On K it sends b to ab and ab to zero. Pullback therefore gives
`f1 a=f0` and `f0 a=0`; it also gives `(cf1)a=cf0` and `(cf0)a=0`.
Thus the map from `k[c,a]/(c²,a²)` taking 1 to f1 sends its basis
`1,c,a,ca` to four independent maps and is a module isomorphism. Its radical
and successive radical are exactly
`span(f0,cf1,cf0)` and `k cf0`. The whole top has dimension one, and the
radical's top has dimension two. Both endpoint lengths are two, giving the
claimed 4n families.

For D, the kernel is `bR_c⊕k ab`. A right-R_c-linear map on the second
summand must take ab into `ann_(R_c)(c)=kc`. Hence the displayed basis
`f0,cf0,g1` is complete, and the same lift of a gives
`g1 a=cf0`, `f0 a=0`, while postcomposition gives `cg1=0`.
Together with `c f0=cf0`, these show that its radical is exactly `k cf0`
and its top has dimension two.

The quotient map `e1C→e1D` maps the kernels by killing precisely abc.
Precomposition sends `f0↦f0`, `cf0↦cf0`, and `g1↦cf1`. It is injective
and has image exactly `rad Λ E_C`. This is the natural inflation map on
Ext: a lift of `e1D→V` into the middle term of a D-extension, composed
with `e1C→e1D`, produces exactly the precomposed map on the kernel.

One can also check the middle terms directly by the pushout presentation
of an extension. Since abc annihilates U and V and spans its two-sided
ideal, the middle term is a D-module exactly when `f(abc)=0`. Right
linearity makes this equivalent to `f(ab)c=0`, or `f(ab)∈kc`. This again
gives the same three-dimensional submodule. No change-of-rings surjectivity
claim is needed or used.

## The distributive A9 example

The surviving paths are
`e1,e2,e3,α,γ,β,αβ,δ,γδ`, so the dimension is nine. The only nonzero
primitive corners are the two dual-number diagonal corners, the scalar
corner at vertex 2, and
`e1Ae2=span(β,αβ)`, `e3Ae2=span(δ,γδ)`.
Each bridge corner is a cyclic length-two module for the dual-number ring
at its source, with its other endpoint acting by scalars; its subbimodules
form a chain. The diagonal corners have the same property.

Here is a direct justification of the distributivity implication used in
the candidate. Every two-sided ideal I is the direct sum of its components
`ei I ej`. Taking components commutes with sums and intersections, so the
ideal lattice embeds as a sublattice of the product of the primitive-corner
subbimodule lattices. These factors are chains in this example; their
product and every sublattice are distributive. No classification or
minimality theorem enters.

For a right C-module with spaces (X,Y), the proposed functor assigns spaces
`(Y,Y,X)` and maps `α=c`, `γ=a`, `β=id`, `δ=b`. Its only relations are
satisfied because c²=a²=0. An A-morphism between such objects has equal
components at vertices 1 and 2 by compatibility with β. Its remaining
equations are exactly the C-morphism equations. Thus the functor is fully
faithful, and exactness holds at each vertex.

Conversely, if β is invertible, take the C-spaces to be `X=M3`, `Y=M1`
and define `b(x)=β⁻¹(δ(x))`, with a and c induced by γ and α. The isomorphism
back to the A-module has components `id_(M1),β,id_(M3)`. This proves
essential surjectivity onto the indicated full subcategory. An extension
whose two endpoint β-maps are invertible has invertible middle β-map, as
is seen from its diagram of short exact vertex-space sequences. Hence
every ambient A-extension between the image objects lies in this
subcategory. Equivalence therefore identifies Ext^1 in both directions,
and the identification respects pushout and pullback, so it respects the
two endpoint actions.

The endpoint images have exactly the claimed spaces, length four for U_A
and length two for V_A. As an additional direct check of the Ext
identification, the cover `e3A→V_A` has kernel
`kδ⊕kγδ`, two copies of the simple at vertex 2. Since `U_A e3=0`, Ext is
the Hom space from that kernel to U_A, of dimension four. The γ-endpoint
lift sends δ to γδ and γδ to zero; the α-endpoint action on the two-dimensional
space `U_A e2` is the same square-zero regular action as c. This recovers
the same regular Λ-module and the same two-dimensional radical top without
relying solely on the equivalence argument.

The refined criterion consequently gives the claimed faithful exact
Kronecker embedding and 6n families. Algebraic closedness ensures infinitely
many parameters, and isomorphism reflection keeps them distinct. This
establishes representation infinitude for this displayed algebra only.

## Characteristic and scope

All explicit relations and maps use coefficients 0 and 1. The arguments use
no division by 2, sign distinction, eigenvalue separation between fixed
constants, or square-root choice. Pushout presentations may use a minus
sign in their defining graph; that sign has no bearing on their kernel,
image, or annihilation statements and remains valid in characteristic two.
The refined criterion and all three examples therefore pass the stated
arbitrary-characteristic scope.

The evidence proves a strict distinction between two sufficient conditions
for the same endpoint pair. It supplies no verdict about whether a different
pair satisfies the whole-Ext-top condition, no universal detection theorem,
and no minimality assertion.

The [durable proof](2026-09-09-094028-extension-subbimodules-and-ambient-radical-loss.md) incorporates all notation and zero-submodule clarifications in this report.
