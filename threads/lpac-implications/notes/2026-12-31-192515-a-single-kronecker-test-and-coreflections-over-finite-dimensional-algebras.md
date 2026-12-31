# A single test at the Kronecker source and coreflections over finite-dimensional algebras

Date: 2026-12-31T19:25:15+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

Write Mod A for all left modules. All subcategories are full and closed
under isomorphism. Use the class conventions for Vopěnka's principle (VP)
of the [Kronecker argument](2026-11-21-150155-single-generation-of-kronecker-torsion-pairs.md).
Write WVP for weak Vopěnka's principle. A is brick-infinite if it has
infinitely many finite-dimensional brick types.

## The single test

Let A be a brick-infinite finite-dimensional algebra over any field k.
There are a simple S and one epimorphism f:U→S, with

    ℵ₀ ≤ dim_k U ≤ |k|^ℵ₀,

for which the following hold. Put C(f)={X | Hom_A(X,f) is bijective}.

* In the absence of uncountable measurable cardinals the maps from C(f)
  to S have no weakly terminal set. In particular S has no right
  C(f)-approximation.
* Under WVP, C(f) is coreflective.

For the **ordinary two-arrow Kronecker algebra** S is the source simple.
Over the prime field F₂ even one fixed test gives independence relative
to consistency of ZFC with WVP. There is no assertion that U is a brick
or countably dimensional. These stronger domain conditions still hold in
the [original 14-dimensional example](2026-11-21-092143-quiver-approximation-of-a-simple.md).

### Retaining one dual coordinate

By the [arbitrary-field embedding theorem, brick-semibrick-bicompact:103](../../brick-semibrick-bicompact/notes/2026-12-22-041845-maximum-semibricks-in-every-infinite-dimension-over-arbitrary-fields.md#the-theorem)
(proved/agent), there are a finite extension field L/k and a fully faithful
k-linear colimit-preserving functor F:Mod R→Mod A, where R is the
14-dimensional path algebra over L with two arrows 0→1 and three
arrows 1→2. Arrows act in the indicated direction. We use the theorem
with μ=ℵ₀, so dim_k FZ=max(ℵ₀,dim_L Z) for nonzero Z. Write S₀ for
the R-simple at 0. The A-module FS₀ is an infinite-dimensional brick.
Choose a simple quotient S. Such a quotient exists since the radical of A
is nilpotent. For the Kronecker algebra the sink simple is projective and
a quotient onto it would split, so S must be the source simple. Here
brick-infinitude over every k follows already from the bricks with the
two shifted inclusions kⁿ→kⁿ⁺¹. The overlap of the inclusions forces
the matrix on kⁿ to be constant on diagonals and zero off the diagonal.

Put P=F(R), a right R-module via the images of right multiplications.
Then FZ≅P⊗_R Z naturally. Indeed the maps R→Z determined by elements
of Z give the comparison, which is invertible on free modules by
coproduct preservation and in general by free presentations. In
particular

    Hom_A(FZ,S) ≅ Hom_R(Z,H),     H=Hom_A(P,S),

where (r y)(p)=y(pr) for y∈H. The chosen quotient gives a monomorphism
i:S₀→H by adjunction. We need a retraction whose scalar evaluations
are evaluations on P. Identify S₀ at vertex 0 with L and write e for
the corresponding idempotent. Choose p₀∈Pe and β∈D_k S with
β(i(1)(p₀))≠0, where D_k denotes the algebraic dual. Put

    τ(a)=β(i(1)(p₀ a)),    a∈L.

This functional is nonzero. Thus the pairing (a,b)↦τ(ab) is perfect
because L is a field of finite degree over k. Define π:H→S₀ by

    τ(a π(y))=β(y(p₀ a))    for all a∈L.

This is L-linear, supported on eH and hence R-linear since 0 is a
source. It satisfies πi=1. Write H=S₀⊕H′ using H′=ker π.

### Constructing the test

Use the [two-shift construction](2026-11-21-092143-quiver-approximation-of-a-simple.md)
with its [arbitrary-field extension](2026-11-21-104308-field-independence-of-the-shift-construction.md).
Let E have basis b₀,b₁,… over L. Write s,t for the forward and backward
shifts, t b₀=0. Form the R-module V with spaces E²,E,E, the two
projections and then 1,s,t. Let p,q:V→S₀ read the zeroth coordinates
of the first and second components of E², respectively. Put

    U=F(V⊕H′).

Define f,g:U→S by adjunction from the respective maps V⊕H′→S₀⊕H′
given by p⊕1 and q⊕0. This construction of f uses no hypothesis on
large cardinals. It is epic since nonzero. It cannot split, since the
map FS₀→S corresponding to i cannot lift along f by full faithfulness
and Hom_R(S₀,V)=0. The dimension bound follows since P is countably
dimensional and S is finite-dimensional.

For X∈C(f) let D_X=Hom_A(X,g) Hom_A(X,f)⁻¹ on Hom_A(X,S). These
operators commute with precomposition by maps in C(f). For every
R-module Y the test Hom_A(FY,f) identifies, by full faithfulness and
adjunction, with

    Hom_R(Y,p) ⊕ 1 : Hom_R(Y,V) ⊕ Hom_R(Y,H′)
                        → Hom_R(Y,S₀) ⊕ Hom_R(Y,H′).

This identity is the reason for adjoining H′. Even when Hom_A(FY,S)
has many extra coordinates, the test acts on them by the identity.

Assume now there is no uncountable measurable cardinal. Take an
L-vector space W and any algebraic endomorphism d of W*=D_L W. Use
Y with Y₀=W and Y₁=Y₂=Hom_L(W*,E), with the three arrows given by
postcomposition by 1,s,t. Its first two arrows are

    w ↦ (x ↦ x(w)b₀),     w ↦ (x ↦ d(x)(w)b₀).

By the [evaluation lemma](2026-11-21-092143-quiver-approximation-of-a-simple.md#the-three-arrow-evaluation-lemma),
Hom_R(Y,V) identifies with W* by evaluation. In these coordinates
Hom_R(Y,p)=1 and Hom_R(Y,q)=d. Hence FY∈C(f), with D_FY=d⊕0.

### Controlling factorizations through arbitrary A-modules

Let u:FY→Z with Z∈C(f). Take the image B of the composite

    Hom_A(Z,S) → Hom_A(FY,S) → W*

given by precomposition by u and projection onto the first summand.
It is d-invariant by naturality. We claim it is closed for pointwise
convergence with L discrete. Identify Hom_A(Z,S) with D_k(D_k S⊗_A Z)
by finite-dimensionality of S. Identify W* with D_k W by composition
with τ. This is a homeomorphism since recovery of x(w) from τ∘x
uses just the values on aw for a in a finite k-basis of L. In these
coordinates our composite is the transpose of

    W → D_k S⊗_A Z,    w ↦ β ⊗ u(p₀⊗w).

This follows from the defining formula for π with a=1. The image of
the transpose is the annihilator of the kernel, by extension of
linear functionals. This proves closedness without any condition on
Z beyond the test for invariance.

For any infinite cardinal κ take W free on {∗}⊔κ. In W* use the
vectors x_α=(1,1_[0,α)) for α≤κ. They are independent by triangularity.
Choose d taking x_α to x_{α+1} for α<κ by basis extension. Each vector
at a nonzero limit is the pointwise limit of its predecessors. Thus
any closed invariant subset containing x₀ contains all the x_α.
If the map FY→S corresponding to (x₀,0) factors through u, then x₀∈B
and |Hom_A(Z,S)|≥κ. A set of proposed targets is defeated by taking
κ larger than all these cardinalities. This proves the negative assertion.

The positive assertion follows from the [WVP upper bound of Hirata's notebook](2026-11-21-135213-check-of-hiratas-weak-vopenka-upper-bound.md).
For a parameter-free fixed instance over F₂ one can take the first
epimorphism to the Kronecker source simple in the constructible
universe's canonical well-order satisfying the displayed dimension
bounds and witnessing the negative assertion there. This prescription
uses only sets, since failure of a right approximation by C(f) at S
is first order. The constructible universe has no uncountable measurable
cardinal, so such tests exist there by the construction. In that
universe the prescription picks the same map. In a universe satisfying
WVP the very same map has the positive property, since the upper bound
applies to every test. In both assertions the quantifiers over modules
range over the ambient universe.

## All colimit-closed subcategories

For **any ring**, suppose C⊆Mod A is closed under all small colimits
and its torsion closure is Gen(G) for one module G, where Gen denotes
quotients of arbitrary sums. Then C is coreflective.

Indeed, for x:X→Y with X∈C take a maximal submodule K⊆ker x such that
M=X/K belongs to C. Such K exists by Zorn's lemma since quotienting by
a union of a chain is a colimit. Write m:M→Y for the induced map.
Then Hom_A(C,ker m)=0. Otherwise the cokernel of a nonzero map from
a C-object to M with image in ker m gives a larger admissible K.
As the left Hom-perpendicular to ker m is a torsion class, we have
Hom_A(G,ker m)=0 as well. In particular Hom_A(G,M) injects into
Hom_A(G,Y). Since M∈Gen(G), evaluation now exhibits M as a quotient
of G^(Hom_A(G,Y)), the direct sum indexed by Hom_A(G,Y).

Up to isomorphism over Y there are only set-many such pairs (M,m).
Their coproduct gives a right C-approximation. Apply the same maximal
quotient argument to that approximation, preserving existence of all
factorizations and giving uniqueness by the kernel condition. This
gives the coreflection at Y.

Consequently for a **finite-dimensional algebra over any field** the
following are equivalent.

1. A is τ-tilting finite or full VP holds.
2. Every torsion class in Mod A has the form Gen(G).
3. Every full colimit-closed subcategory of Mod A is coreflective.
4. Every simple admits a right approximation by every such subcategory.
5. Assertion 4 holds for semisimple abelian such subcategories closed
   also under ambient kernels.

The equivalence of 1 and 2 is [single generation, Claim 32](2026-11-21-181454-single-generation-for-all-tau-tilting-infinite-algebras.md)
with its [arbitrary-field extension](../../brick-semibrick-bicompact/notes/2026-12-22-041845-maximum-semibricks-in-every-infinite-dimension-over-arbitrary-fields.md#orders-and-generation-inside-one-fiber).
The argument above gives 2⇒3, and 3⇒4⇒5 is immediate.

Suppose 1 fails. A is brick-infinite. Apply the same arbitrary-field
embedding theorem with the four-subspace algebra over L in place of R.
By [the four-subspace construction under failure of VP](2026-11-21-104931-orthogonal-bricks-and-solution-sets-for-the-four-subspace-quiver.md#from-the-graphs-to-the-modules),
the images give a proper class of pairwise Hom-orthogonal bricks with
endomorphism field L. A fixed simple S is a quotient of a proper subclass
since there are finitely many simple types. Take the full subcategory of
all set-indexed sums of bricks from this subclass. A map from one brick
to such a sum has only finitely many nonzero components, by evaluation
on a nonzero vector since each nonzero component is invertible. Thus
morphisms are the usual column-finite matrices over L for each brick
type separately. Kernels and cokernels are computed on the multiplicity
spaces, since each brick is a right L-vector space. Coproducts are
ambient, giving all small colimits. This proves the closure properties
in 5. A proposed right approximation of S involves only a set of types.
An omitted brick maps onto S but has zero Hom to their sum, contradicting
5.

In particular, in the absence of uncountable measurable cardinals,
τ-tilting finiteness is also equivalent to existence of a right C(f)-
approximation of S for every simple S and every single epimorphism
f:U→S. Indeed C(f) is colimit-closed, and the negative direction follows
from the single test above.
