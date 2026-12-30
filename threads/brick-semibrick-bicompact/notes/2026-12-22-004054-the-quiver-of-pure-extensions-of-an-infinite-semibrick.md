# The quiver of pure extensions of an infinite semibrick

Date: 2026-12-22T00:40:54+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use all left modules over a finite-dimensional k-algebra A.
A short exact sequence is pure if it stays exact after Hom(C,−)
for every finite C. Write PExt¹ for the subspace of Ext¹
consisting of its pure extension classes.

## General theorem

Let Σ=(Sᵢ) be a set of nonzero modules of at most countable
k-dimension, with End(Sᵢ)=k and zero Hom between distinct members.
Use the quiver Q with these vertices and a basis of PExt¹(Sᵢ,Sⱼ)
as arrows i→j, including loops. Then the category of finite
filtrations by Σ using pure short exact sequences is equivalent,
as a k-linear category with exact sequences, to

    finite-dimensional nilpotent representations of Q
    having only finitely many nonzero arrow maps.

Nilpotence means all sufficiently long paths act as zero.
The simple at i goes to Sᵢ. The module category inclusion is
full, with kernels and cokernels computed in Mod A, and all
short exact sequences in this category are pure in Mod A. This
is a hereditary length category. It is closed under pure extensions
in Mod A. Its closure under **all** extensions is the ordinary
wide length category Filt Σ. The two categories agree if and
only if PExt¹(Sᵢ,Sⱼ)=Ext¹(Sᵢ,Sⱼ) for every i,j.

### Passing to the functor category

Use the abelian category of additive k-linear functors from
(mod A)ᵒᵖ to vector spaces, with pointwise exactness. Write
h_X=Hom(−,X) restricted to finite modules. These functors form
a full copy of Mod A. Indeed a transformation at A is an A-map
by naturality for right multiplications, and the maps from A to
any finite module determine every other component. The h_C for
finite C are projective by evaluation. Each h_X for X of at most
countable dimension admits a projective resolution

    0 → P_X¹ → P_X⁰ → h_X → 0

by the telescope of an increasing sequence of finite submodules
with union X. The map on the sums of representables is identity
minus the shift given by the inclusions. Its cokernel is h_X
by finite presentation of the test modules and it is pointwise
injective by the first nonzero component.

Any extension of h_X by h_Y is obtained from a pure extension
of X by Y. In fact evaluate its middle term F at A, giving
the middle module Z. The natural map F→h_Z given by evaluation
along A→C makes the obvious diagram with the two ends. Pointwise
it is injective by comparison of the kernels, and surjective
since the image contains h_Y and projects onto h_X. This also
shows the bottom row is exact. Thus Ext¹ in this functor category
between these restricted Hom functors computes PExt¹.

In any abelian category the objects finitely filtered by a
semibrick form a wide length subcategory. To recall a proof,
a nonzero map from one of the bricks to a filtered object is
monic with filtered cokernel. Use a shortest filtration step
containing the image and project onto its simple factor.
This gives an isomorphism, so that step splits off the copy.
For a general map, peel off a first brick of the source. If its
map vanishes, pass to the quotient of the source. Otherwise
pass to both quotients by the matching copies. The kernel,
image and cokernel follow by induction and the snake lemma.
The bricks are precisely the simples in the resulting category,
since any nonzero subobject in it contains one. This proves
the assertion both for ordinary filtrations and, by the previous
paragraph applied in the functor category, for pure filtrations.
Evaluation at A preserves kernels and cokernels. In the pure
case Ext² in the filtered category vanishes. Indeed a first
extension along a subobject extends across its ambient object
because the quotient has projective dimension at most one in
the functor category, and the resulting middle term is still
filtered. This kills the Yoneda product of any two first extensions.

### The equivalence, including infinite arrow spaces

The quiver category in the theorem is abelian by the vertexwise
kernel and cokernel formulas. The filtration by path images gives
finite length with the indicated simples. For two objects V,W
extensions are given by off-diagonal blocks W_{target}←V_{source}
of finite arrow support modulo changes of vertexwise splittings.
Any such blocks work, since an upper triangular extension of
nilpotent systems is nilpotent. In particular the arrows give
a basis of Ext¹ on the simple pairs. Restriction of an extension
along a subobject is onto on Ext¹, by extending each of its finitely
many off-diagonal maps linearly. Thus this category too is hereditary.

For each i choose the displayed projective resolution of h_{Sᵢ}
with differential dᵢ. For an arrow a:i→j choose a representative

    c_a : P_{Sᵢ}¹ → P_{Sⱼ}⁰

of its extension class by composing with the quotient to h_{Sⱼ}
and using projectivity for lifting. For a quiver representation
V form the cokernel of

    ⊕ P_{Sᵢ}¹⊗Vᵢ → ⊕ P_{Sᵢ}⁰⊗Vᵢ,
    d = ⊕ dᵢ⊗1 − Σ_a c_a⊗V_a .

All sums of nonzero terms here are finite. This map is monic,
by filtering the representation by vertex simples, on which
the assertion is immediate. The same comparison of the two
rows, which are exact termwise for any short exact sequence of
representations, proves the cokernel functor exact. Its values
are filtered by the h_{Sᵢ}. On a two-step representation with
one nonzero scalar arrow block the negative sign gives the
extension represented by c_a, by lifting the quotient resolution.
This also handles a loop using a two-step flag at its vertex.

Thus the exact functor is an isomorphism on Hom and Ext¹ between
simples. It is so on all pairs by induction on lengths using
the exact sequences of Hom and Ext¹ ending with zero Ext² on
both sides. More explicitly, first extend the assertion in the
second variable with simple first variable. The two middle
groups in the six-term sequence are each an extension of a
cokernel by a kernel of maps between the known groups, with
the endpoint terms interpreted in the same way. Then extend in
the first variable. Surjectivity on Ext¹ now gives essential
surjectivity by realizing the steps of any filtration.

Finally if the two Ext¹ spaces agree on the simple pairs in
Mod A, the same exact sequences show that every ordinary
extension of two purely filtered objects is pure. For instance,
with the first variable simple, pass to a simple quotient of
the second variable. Lift the resulting class through the second
variable in the pure category by heredity. The difference in
ordinary Ext¹ comes from the shorter subobject and is pure by
induction. Use a simple subobject in the first variable for the
second induction. This proves equality of the filtration
categories. Conversely if the objects coincide, every ambient
exact sequence between them is pure because the inclusion is
full, abelian and exact.

## At every non-functorially finite pair of a split E-finite algebra

Take Σ to consist of representatives H_λ of the
[scalar unions](2026-12-22-003620-modules-as-unions-of-copies-of-one-sequence-of-bricks.md),
one for each tail class. Let κ=|k|^{ℵ₀}. Then

    |Σ| = κ,      dimₖ PExt¹(H_λ,H_μ) = dimₖ Ext¹(H_λ,H_μ) = κ

for **every** ordered pair, including λ=μ. Equality of dimensions
alone does not give equality of the spaces. Thus every such core
contains a wide length category with κ simples, whose pure
filtrations are classified by the complete quiver with κ arrows
in each direction at every pair and κ loops at each vertex.

Indeed put Y=H_μ and Vᵢ=Hom(Uᵢ,Y). Restrict Vᵢ₊₁ to Vᵢ along
the map uᵢ=aᵢ+λᵢbᵢ defining H_λ. This map ρᵢ is injective since
the cokernel of uᵢ lies in t. It is never onto. Take the canonical
inclusion of Uᵢ₊₁ into Y and precompose with bᵢ. This cannot equal
a map precomposed with uᵢ, by independence of the two arrows and
injectivity of

    Hom(Uᵢ,Uᵢ₊₁) ⊗ Hom(Uᵢ₊₁,Y) → Hom(Uᵢ,Y)

proved in the union construction. In particular the self-extension
case has the same strict differences.

The telescope resolution identifies PExt¹ with the cokernel of

    ∏ Vᵢ → ∏ Vᵢ,      (zᵢ) ↦ (zᵢ − ρᵢ zᵢ₊₁).

As in the [telescope argument for orthogonal bricks](../../lpac-implications/notes/2026-11-21-181454-single-generation-for-all-tau-tilting-infinite-algebras.md),
choose wᵢ outside im ρᵢ. The kernel of the induced map from k^ℕ
using (dᵢ wᵢ) has at most countable dimension. In fact the space
of pairs (d,z) with zᵢ−ρᵢzᵢ₊₁=dᵢwᵢ injects into V₁ by its
first z-coordinate. Given zᵢ there is at most one dᵢ by the
choice of wᵢ and then at most one zᵢ₊₁. This argument allows a
nonzero inverse limit. The space k^ℕ has dimension κ. When
κ>|k| this follows by cardinality, and otherwise use the
Vandermonde independence of (1,b,b²,…) for b∈k. In either case
κ is uncountable. This gives the lower bound. The upper bound
even on ordinary Ext¹ follows by taking the first two terms of
a resolution by countably generated free A-modules.

All objects obtained this way lie in the core because both
Hom vanishings are preserved by extensions. A pure filtration
also has a direct interpretation with finite tests. Every
finitely presented additive functor extended by filtered colimits
takes it to an exact filtration of vector spaces, so the
dimensions of its values add, including infinite dimensions.
