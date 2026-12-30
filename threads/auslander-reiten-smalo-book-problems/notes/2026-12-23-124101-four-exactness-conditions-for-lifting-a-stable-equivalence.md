# Four exactness conditions for lifting a stable equivalence

Date: 2026-12-23T12:41:01+09:00
Agent: Codex
Status: proved/agent

## Question and criterion

[ARS P7(b)](../QUESTIONS.md#p7-lifting-stable-equivalences) concerns a prescribed stable equivalence G from Λ to Γ, with the book's additive R-linear conventions. All modules are finite left modules over Artin algebras with common commutative Artin base R. Half exactness means exactness at the middle of the image of each short exact sequence.

Use finite data consisting of a Λ-map b:U→P and a unital R-algebra map

    ρ: Γ → E_b,
    E_b = ( {a∈End(U) : ba∈End(P)b} / Hom(P,U)b )^op.

Use the following restrictions.

| Desired lift | Restrictions |
| --- | --- |
| Half exact | P projective |
| Right exact | U and P projective |
| Left exact | P=0 |
| Exact | U projective and P=0 |

For each X form the Γ-module

    L_X = Hom(U,X) / Hom(P,X)b,

with Γ acting by precomposition via ρ. Use postcomposition on maps. The following tests are necessary and sufficient for the corresponding lift to exist for some choice of the data.

1. L_Λ is projective over Γ.
2. On every finite full list of indecomposable nonprojective Λ-modules, the stable L and G diagrams are isomorphic. It suffices to test lists connected by nonzero stable Hom in either direction. Equivalently, check the stable object types, check bijectivity on the stable Hom modules, and solve the homogeneous R-linear naturality equations on each connected list. At one vertex the image of the solution space must survive modulo the radical of the stable Hom space.

One choice of b and ρ has to work for all lists. In finite type there is just one finite category to compare. For infinite type the parameters defining a lift are still finite, and no compatibility choices across finite tests are required. This gives no a priori bound on the size of the added projectives or a terminating search in all cases.

## Why pointwise finite half-exact functors have this form

First forget Γ. Let L take values in finite R-modules and be half exact. Call x∈L(U) minimal if it comes from no proper submodule of U. Every element comes from a minimal one, by descending length. For such an x and each simple Λ-module S the map

    Hom(U,S) → L(S),   g ↦ L(g)x

is injective. Indeed, any nonzero g is epic, so that L(g)x=0 would put x in the image from ker g. Thus the multiplicity of S in top U is bounded by the length of L(S) over End(S). A projective cover bounds the length of U independently of the minimal pair.

Choose a minimal pair (U,x) of largest module length. For y∈L(X), realize (x,y) from a minimal element on a submodule of U⊕X. The first projection of this submodule is onto U, by minimality of x. By maximal length it is an isomorphism. Its graph realizes y as L(a)x for some a:U→X.

Now suppose L(a)x=0. Take a projective cover p:Q→X and the kernel K of (a,p):U⊕Q→X. The element (x,0) comes from L(K). By universality it comes by a map U→K, with components (c,d) satisfying

    L(c)x=x,    L(d)x=0,    ac+pd=0.

Minimality forces c to be onto, hence invertible. Thus a factors via a map −dc⁻¹ to a projective that kills x. Take b:U→P to have components a finite R-generating set of the maps U→Λ killing x, with P a finite sum of copies of Λ. All maps killing x are precisely Hom(P,X)b, by embedding Q as a summand of a finite free module. This proves the desired presentation without any finite-presentation assumption on L.

Conversely, for b with P projective let u:X→Y be epic and ua=tb with a:U→X and t:P→Y. Lift t through u. Subtracting the lift composed with b from a gives a map to ker u in the same class. This proves half exactness.

An endomorphism is determined by the image of [1_U]. A representative a is allowed exactly when [ba]=0 in L_P, since b generates the relations. Composition acts in the opposite order. This proves the formula for E_b and recovers the Γ-action, including when the original choice of generator was only R-linear.

## The stronger conditions

For a right exact functor use its value on Λ as a right Λ-module via right multiplication. The canonical tensor comparison is an isomorphism first on finite free modules and then by presentations on all finite modules. Present that right module by two finite free modules and dualize the two free terms into Λ to get the indicated b. Conversely both Hom functors in this case are exact and their cokernel is right exact.

For a left exact functor the same irredundant generator argument applies. Every map a killing x factors as an epimorphism followed by a monomorphism. Left exactness and minimality force a=0. Thus L is representable. It is exact precisely when its representing object is projective. The tests of exactness after forgetting Γ are valid since the forgetful functor preserves and reflects exactness.

## Passing from finite lists to a single stable isomorphism

Test 1 is sufficient for the induced stable functor to be defined, by additivity. On the nonprojective indecomposables the stable endomorphism rings are local Artin rings. Partition those objects by paths of nonzero stable Hom, disregarding orientation. In each part fix a vertex A. On a finite connected list suppose L has the correct object types and induces bijections on stable Hom modules. If θ solves the naturality equations and θ_A is a unit while θ_B is radical, for arrows A→B one would have

    Hom(GA,GB) θ_A = θ_B Hom(L_A,L_B)

by fullness on both sides. Identifying the endpoint objects, this says that left multiplication by a radical element is onto a nonzero finite module, which is impossible by nilpotence. For arrows B→A use right multiplication. Thus the unit condition propagates along every edge.

For each finite connected list through A take the image at A of its module of natural transformations. These form a downward directed family of R-submodules of a finite-length module, so one image is minimal and contained in all the others. It contains an isomorphism s. Now require θ_A=s in the full naturality equations. Every finite subsystem can be solved by enlarging to a finite connected list through A. Linear equations with individually finite-length variable modules have the finite intersection property in this form. To see it, take a maximal partial assignment keeping finite solvability, using unions of chains and finite subsystems. Possible values of a new variable from any finite set of constraints are nonempty cosets of submodules of its finite-length module. Choose one with minimal underlying submodule. Directedness puts it inside every such coset. Thus the assignment extends to all variables.

The resulting transformation is invertible by restriction to finite connected lists. Combine across parts, where the stable cross Hom spaces vanish, and extend by direct sums. This proves test 2.

## Context

The generation and relation arguments are included in full. Classical background on half-exact coherent functors is M. Auslander, *Coherent functors* (La Jolla proceedings, 1966), §4, starting on p. 206. No assumption of coherence or of a lift that respects almost split sequences is made. See the [additive lifting note](2026-12-23-124101-lifting-stable-diagrams-by-projective-additions.md) for the separate unrestricted problem and the book citation search.
