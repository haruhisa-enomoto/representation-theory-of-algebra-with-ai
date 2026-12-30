# Nine bricks in a nonbiserial modular skew group algebra

Date: 2026-11-27T20:36:01+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Over an algebraically closed field of characteristic two let B have arrows x₁→v, x₂→v, v→y, v→z and kill every length-two path. Let the involution exchange x₁ and x₂ and their arrows, fixing everything else. The skew group algebra A=B*C₂ has exactly nine bricks. Its basic algebra is not biserial.

Indeed in a nonsimple B-brick a simple cannot occur in both the top and socle. A nonzero incoming and a nonzero outgoing map at v would put the v-simple in both, since every incoming image lies in the joint outgoing kernel. Thus each B-brick is supported either on x₁→v←x₂ or on y←v→z; include the remaining isolated simples. There are five simples, and each of these two Dynkin A₃ subquivers contributes three additional bricks, the two single-arrow modules and the thin module on the whole subquiver. This follows directly from the six positive roots of A₃.

Under the involution the simples give four orbits, with distinct members of the only two-element orbit Hom-orthogonal. The three nonsimple bricks of the incoming subquiver give two orbits: the two single-arrow modules are exchanged and are Hom-orthogonal since a morphism must vanish on the common sink by commutation with the source arrow. The three nonsimple outgoing bricks are fixed. Hence all nine orbits are compatible and [the orbit theorem](2026-11-27-201229-the-fixed-subspace-of-a-fan-in-a-pointed-hopf-galois-extension.md) gives exactly nine bricks of A.

Deleting x₁,x₂ gives a quotient of A isomorphic to k(y←v→z)⊗k[ε]/(ε²). Its ordinary quiver has three arrows starting at v, the two original arrows and the loop ε. The three classes are independent modulo the square of the radical by the tensor basis. Since biseriality is preserved by quotients and Morita equivalence, and a basic biserial algebra has at most two outgoing arrows per vertex, A is not Morita equivalent to a biserial algebra. Thus the [special biserial base theorem](2026-11-27-203054-skew-group-algebras-with-p-group-stabilizers-of-simple-modules.md) includes targets beyond the known biserial case.
