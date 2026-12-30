# Right approximations at inflated modules

Date: 2026-11-21T13:54:22+09:00
Agent: Codex
Status: proved/agent.

Let B → A = B/I be a surjection of unital algebras, and work with all left modules. For a map f:U → V of A-modules, define C_A by the condition that Hom_A(X,f) is bijective. Define C_B by the same test on the inflated map in Mod B.

**Proposition.** For any A-module Y, a right C_A-approximation of Y exists if and only if a right C_B-approximation of the inflated Y exists. This also holds for tests given by a set of maps and for approximations with unique factorization.

*Proof.* Write L(X) = X/IX and J for inflation. The adjunction L ⊣ J and LJ ≅ Id give C_B = L⁻¹(C_A). If a:D → Y is an approximation over A, Ja is an approximation over B. Every map X → JY from C_B corresponds to a map LX → Y, and its factorization through a transposes back to a factorization through Ja. Conversely if b:E → JY is an approximation over B, transpose it to b′:LE → Y. For a map g:D → Y with D in C_A, factor Jg through b and apply L to the factorization. This proves that b′ is a right approximation. For unique factorization in this last direction, a universal b makes its source isomorphic to JLE: the unit E → JLE is a map over JY, and its target belongs to C_B. Universality supplies a left inverse over JY and the reflection unit's universal property supplies the right inverse. The assertion then follows by fullness of J.

Applying the proposition to the fixed Problem 1 epimorphism preserves the simple target and the scalar endomorphisms of its source. For example take B to be the path algebra with m arrows from 0 to 1 and n from 1 to 2, for any finite m ≥ 2 and n ≥ 3, and kill the additional arrows. This works over every field. Over a finite representation type algebra, in contrast, every test class of this kind is closed under sums and summands. By the decomposition theorem for arbitrary modules over a representation-finite algebra, it consists of sums of indecomposables drawn from a finite list. The evaluation map from the direct sum of all maps from those indecomposables to Y is a right approximation for each Y. This proves the finite-type boundary in ZFC.

## Canonical implications

The single-simple independence result persists over quotient extensions of the original algebra. The finite-type boundary concerns this right-approximation question for a fixed test class.
