# Conceptual questions about ARC

The [status index](STATUS.md) gives the answers and proof links. This is the ordinary question catalog initiated by Antigravity on December 9, 2026. The [ledger](LEDGER.md) records the December 26 resumption of conceptual char-0 / infinite-order-unit investigations.

## What counts as an answer

* For direct constructions in any characteristic, distinguish a new mechanism from tensoring or gluing with a known ARC witness or using a previously built returning orbit.
* A small presentation should be checkable by hand in one sitting, ideally with about ten natural generators and relations. Explaining a large construction does not settle the size question.
* Structural classification requires a mathematical description of what occurs. An existential test on multiplication tables alone is insufficient.
* Use graduate representation-theory language. Track both alternatives where a question asks for more than one construction.

## Conventions

Use finite left modules over a finite-dimensional algebra A over a field k. For X with bounded regular dual the comparison triangle is

    I(X) = RHom_A(X,A) ⊗ᴸ_A X → RHom_A(X,X) → RHom_sg(X,X) → I(X)[1].

We call X pure-boundary when I(X)=0. A circle or d-sphere has self-Ext k in degrees zero and 1 or d respectively, and zero elsewhere. See the [catalog](CLAIMS.md) for the two types of ARC brick and the precise statements.

<a id="arc-q01"></a>

### ARC-Q01 — Direct constructions of spheres and wedges

[Priority Medium · status](STATUS.md#arc-q01)

How do gluing, cones, joins and smash products act on ordinary and singular self-maps?

1. Construct a small pure-boundary circle or three-sphere of bounded regular dual over a finite field, directly and without an infinite returning orbit. Does periodicity obstruct this on graded algebras with degree zero of finite global dimension or on Frobenius covers?
2. Construct a pure-boundary space of nonzero Euler characteristic, such as S² or S³ ∨ S³, over 𝔽ₚ(t) or a finite field under the same independence requirement.

<a id="arc-q02"></a>

### ARC-Q02 — Mapping tori

[Done · answer](STATUS.md#arc-q02)

For a bimodule projective on both sides and a module fixed by its tensor functor, how do the three terms of the comparison triangle change in the mapping torus? When is the new interior zero?

<a id="arc-q03"></a>

### ARC-Q03 — Finite contraction and the role of characteristic

[Priority High · status](STATUS.md#arc-q03)

1. Given a scalar brick X over ℚ with self-Ext Λ(c₃), bounded regular dual and zero interior, does some finite-dimensional surjection L→A make the inflation of X an ARC witness? Can the cubic fail to lift to Hochschild cohomology on every cover preserving self-Ext?
2. Starting over 𝔽ₚ(t) without an infinite returning orbit or a prior ARC witness, seek both of the following constructions.
   * **(a)** A small pure-boundary twisted two-sphere with an infinite-order scalar acting on its top class and a twisted Hochschild lift, so one square-zero extension contracts it.
   * **(b)** A direct construction from the single 112-dimensional three-sphere giving polynomial self-Ext on one degree-two generator, bounded regular dual and zero interior.

<a id="arc-q04"></a>

### ARC-Q04 — Ordinary and singular derived endomorphisms

[Priority Medium · status](STATUS.md#arc-q04)

1. Which dg algebras are ordinary derived endomorphisms of bounded complexes of finite modules? How can one recognize zero interior?
2. Which dg algebras occur as singular endomorphisms of ARC bricks? In particular, does every proper connective dg algebra with H⁰=k occur on a module with ordinary endomorphisms k, even on a one-dimensional simple, over every field? Distinguish an ordinary brick from a brick only modulo projectives.

<a id="arc-q05"></a>

### ARC-Q05 — Degree reflection

[Done · answer](STATUS.md#arc-q05)

Why does the construction send degree q to 2−q? Can a single circle be reflected directly by finite acyclic gluings to remove all positive self-maps?

<a id="arc-q06"></a>

### ARC-Q06 — Shifted Serre orbits and one-way orbits

[Priority High · status](STATUS.md#arc-q06)

1. Find a small explicit algebra B of finite global dimension (roughly ten vertices or fewer, first over ℚ and ideally over ℤ or finite fields) and a complex X whose iterates Xᵢ=(ν_B[1])ⁱX are nonperiodic with Hom(Xₐ,Xᵦ[n])=0 for all a,b≥0 and n>0. Give a direct proof for B⋉DB without transforming an existing ARC example.
2. Does any ordinary pair (B,K) admit a strict one-way orbit? For F=(K⊗ᴸ_B−)[1] and G left adjoint to F, require GX=0, invertible counits GFⁱ⁺¹X→FⁱX and the same positive vanishing on the iterates.

<a id="arc-q07"></a>

### ARC-Q07 — A small family of orthogonal circles

[Done · answer](STATUS.md#arc-q07)

Give a hand-checkable discrete family of pairwise orthogonal circles in every characteristic and an explicit forward successor. Separate this from extending the backward shift to the ambient derived category.

<a id="arc-q08"></a>

### ARC-Q08 — A small uniform integral example

[Priority High · status](STATUS.md#arc-q08)

Write one finite free ℤ-algebra and one finite free lattice on one or two pages, with a direct proof over every field independent of Neeman localization. The presentation should allow the reader to check the vertices, arrows, relations and module by hand. This is the principal constructive simplification question.

One route is a small smooth integral base and an explicit bimodule complex advancing the marks with an ambient returning adjoint. Its action on integral K₀ must admit the return on those classes. A direct construction without an orbit is equally welcome. A choice of different lattices in different characteristics or a large computed multiplication table does not meet the goal.

<a id="arc-q09"></a>

### ARC-Q09 — Type II witnesses over finite fields

[Done · answer](STATUS.md#arc-q09)

Can the interior of an ARC brick vanish over a finite field, including 𝔽₂? Is there a characteristic-p obstruction even without a grading?

<a id="arc-q10"></a>

### ARC-Q10 — Witnesses in natural wild algebras

[Priority Medium · status](STATUS.md#arc-q10)

1. Find an ARC witness in a familiar wild algebra with a concise presentation, for example a quantum complete intersection, a local or cyclic cover deformation, a monoid algebra or a quiver with a few natural relations. Seek a witness intrinsic to that example without encoding a separate join, two-axis or returning-orbit construction.
2. Can a natural wild algebra over a finite field carry a pure-boundary odd sphere?

<a id="arc-q11"></a>

### ARC-Q11 — Commutative local rings and simple-fixing dualities

[Priority Medium · status](STATUS.md#arc-q11)

1. Does ARC hold for commutative Artinian local rings? In particular consider 𝔪⁴=0 in the non-Gorenstein case and 𝔪⁵=0 in the Gorenstein case.
2. Does ARC hold for split basic algebras A with A/rad A≅kʳ and a k-linear simple-fixing anti-involution? What about Graham–Lehrer cellular algebras of infinite global dimension? Keep the split basic question separate from nonsplit examples and alternating matrix blocks.
