# Generating full exact abelian subcategories by modules over an Artin algebra

Date: 2026-12-31T21:56:59+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

For [ENO-048](../QUESTIONS.md#eno-048) take an Artin algebra A over
a commutative Artin ring R. Use finite **left** modules. Let L be
the lattice of replete full additive subcategories closed under
ambient kernels and cokernels of their maps. We call these full
exact abelian subcategories. Closure under extensions is a further
condition. Write C(M) for the least member containing M.

The companion [classification by semibricks and ideals](2026-12-31-215659-full-exact-abelian-subcategories-from-semibricks-and-compatible-ideals.md)
gives all members with their inclusion and covers. Here we give
finite tests for the compact members and generation.

## Finite construction

For a finite module M take

    D₀ = End_R M,
    D_{j+1} = { x ∈ D_j | x ⊗ 1 = 1 ⊗ x in D_j ⊗_A D_j }.

Use the action of A and ordinary composition. Stop at the first
equality and call the resulting algebra D(M).

**Theorem.** There are at most ℓ_R End_R M − ℓ_R(A/ann M)
strict decreases. The map A → D(M) is a ring epimorphism.
Restriction identifies the category of finite D(M)-modules
with C(M). In particular

    X ∈ C(M)  iff  X → D(M) ⊗_A X,   x ↦ 1 ⊗ x,   is an isomorphism.

The algebra D(M) is the largest subalgebra of End_R M containing
the action of A for which A maps epimorphically to that subalgebra.
For M = 0 use the zero algebra and zero subcategory.

The iteration is the dominion construction. For the faithful
field case see [asai-bicompact:20](../../brick-semibrick-bicompact/notes/2026-11-11-090802-finite-ring-epimorphisms-inside-the-heart-core.md)
and [the generation-time comparison](../../brick-semibrick-bicompact/notes/2026-12-13-043804-pair-generation-at-a-cut-and-the-iterated-dominion-of-a-kronecker-algebra.md#a-finite-algebra-calculation-of-generation-time),
both proved/agent. We use the same contraction, starting with
the full R-linear endomorphism algebra, and include the proof
for arbitrary Artin bases and arbitrary M.

**Proof.** Each step gives a subalgebra containing the image of A.
Indeed the two identities for x,y imply xy ⊗ 1 = x ⊗ y = 1 ⊗ xy
by the outer bimodule actions. The bound follows by length.
Writing D for the stable algebra, multiplication D ⊗_A D → D
is invertible with inverse d ↦ 1 ⊗ d. This makes A → D epic,
since two ring maps f,g agreeing on A can be compared on d by
applying the balanced map x ⊗ y ↦ f(x)g(y). More generally a
map of unital rings A → E is epic exactly when these tensor
identities hold in E ⊗_A E. For the converse to the argument
just given, the difference d(x) = x ⊗ 1 − 1 ⊗ x is a derivation
vanishing on A. The two ring maps x ↦ (x,0) and x ↦ (x,d(x))
to the square-zero extension by the outer bimodule agree on A,
hence agree everywhere. This also proves the largest-subalgebra
assertion by induction and functoriality of tensor products.

For a left D-module X, multiplication D ⊗_A X → X is invertible
by the bimodule identity. Thus restriction is fully faithful by
adjunction, with essential image detected by the displayed unit.
This image is closed under kernels and cokernels and contains M.

Conversely, as left A-module D₀ is in C(M). Apply Hom_R(−,M)
to a finite free R-presentation of M, so D₀ is a kernel between
finite sums of M with A acting on the output. Once D_j belongs
to C(M), every finite D_j-module does by taking a finite
presentation. In particular D_j ⊗_A D_j belongs via its left
action. The defining tensor difference is left A-linear, so
its kernel D_{j+1} belongs. This proves the reverse inclusion.

## Compactness and approximations

For a member C of L the following are equivalent.

1. C is compact in L.
2. C = C(M) for a finite module M.
3. C is the essential image of restriction for a ring epimorphism
   A → B of R-algebras with B finite over R.
4. C is covariantly finite.
5. C is contravariantly finite.
6. C is functorially finite.

A directed union of members is a member, and every member is
the directed union of the C(M) for its objects M. This proves
1 equivalent to 2, including the converse by testing membership
of M in a directed union. The finite construction gives 3.
Restriction for 3 has both adjoints on finite modules by tensor
product and Hom. Its full faithfulness follows from the tensor
identity above. This yields 6, which implies 4 and 5.

For 4 choose a left C-approximation a:A → P with ℓ(P) minimum.
Every endomorphism h of P with ha = a is invertible by the
Fitting decomposition and summand closure of C. If f:P → X
has X ∈ C and fa = 0, then a factors through ker f ∈ C.
The map to that kernel factors back through a, yielding such
an h with image inside ker f. Thus f = 0, so a is universal.
It follows that Hom(P,X) → Hom(A,X) is an isomorphism on C.
Every map A → X factors through P, so X is a quotient of a
finite sum of P. Its kernel belongs to C, giving a presentation
of X by finite sums of P. This proves 2, and Artin duality
gives the same conclusion from 5. Compare the more general
one-sided construction in ce-ke-t-structures:6.

## An order model with finite operations

Use isomorphism classes of finite R-algebras under A as in 3,
ordered by B ≤ B′ if A → B factors through A → B′. Such
factorizations are unique by epimorphy. This is exactly the
order on the restriction images. Indeed for inclusion of the
image of B in that of B′, the regular left B-module admits a
B′-action. All its right multiplications are B′-linear by
fullness. Consequently the action gives a map B′ → B over A.
The converse is restriction. Mutual factorization gives inverse
maps by epimorphy.

This poset has finite joins. For B,B′ the join is D(B ⊕ B′)
where both regular modules are restricted to A, since each
image is generated by its regular module under cokernels and
finite sums. The whole lattice L is its ideal completion, with
ideals meaning nonempty lower sets closed under finite joins.
The inverse of taking all compact members below an element is
directed union. The tensor unit test above decides order between
any two given compact members by one module test. Thus this
classification works with an infinite set of module types while
each individual finite generation and inclusion test uses only
finite modules.
