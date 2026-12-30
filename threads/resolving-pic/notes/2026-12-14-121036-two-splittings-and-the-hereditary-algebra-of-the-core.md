# Imposing both splittings gives a hereditary algebra of known projective rank

Date: 2026-12-14T12:10:36+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Work over ℂ. Use a complete hereditary pair (C,V) in finite modules
over basic A, with basic core T and B=End_A(T)^op. Fix both
[exact approximation sequences](2026-12-12-065537-exact-approximation-functors-and-morita-type.md)

    0 → Id → E → H → 0,       0 → G → F → Id → 0

with η:Id→E, ε:F→Id. Let W be left adjoint to F and Q left adjoint
to G, so 0→Id→W→Q→0 is exact on bimodules by dualizing the second
sequence over the input algebra. Write ι:A→W for the first map.
Products denote balanced tensors. Consider

    D = T_A(E⊕W)/(η(1)−1, ι(1)−1).

Thus D is the coproduct over A of the
[ring of splittings](2026-12-14-114848-the-ring-of-splittings-and-coherent-grothendieck-groups.md)
and the opposite of the corresponding ring for the dual pair. The
letters D here denote the ring, with vector-space dual denoted by (−)*.

The ring D is hereditary on both sides. Restriction to A of left
D-modules gives exactly Add T, including arbitrary direct sums.
All induced modules D⊗_A X are projective. Evaluation by dimension
of Hom on one finite D-module structure on each indecomposable T_j
induces an isomorphism

    K₀(proj D) → ℤ^{s(B)}.                                     (1)

Here proj denotes finitely generated projectives. In particular this
projective rank can be computed without any independence assumption
on the ambient dimension vectors of T.

## Modules and the relative differential sequence

A left D-module is an A-module M with a retraction f:E M→M of η_M
and a section g:M→F M of ε_M. These data are independent. The
description extends to arbitrary M by the finite projective dual basis
formula for the adjunction. Every member of add T has such choices by
the special sequences. Conversely the composite

    M → F M → E F M → E M → M,
        g     η       E ε    f

is identity. The exact functor E F has values in add T on finite
modules, hence its bimodule is a sum of T_j⊗ₖe_a A by rigidity
and the column-lifting argument in the first linked note. Thus M
is in Add T. In particular all short exact sequences of left D-modules
split over A by Ext¹_A(T,T)=0, also for infinite sums since T is
finitely presented over an Artin algebra. This proves projectivity of
D⊗_A X. The dual pair gives the corresponding assertion on the right.

For D-bimodules the displayed retraction on the left is right D-linear.
Using also its right counterpart shows that every D-bimodule restricts
to Add(T⊗ₖ T*) over the enveloping algebra of A. Consequently every
short exact sequence of D-bimodules splits on that restriction. Indeed
Ext¹ of T⊗ₖ T* with itself vanishes by taking tensor products of
projective resolutions over the field, and the assertion extends to
sums as before. In particular D⊗_A M⊗_A D is projective as a D-bimodule
for every A-bimodule M by adjunction.

There is an exact sequence of D-bimodules

    0 → D⊗_A (H⊕Q)⊗_A D → D⊗_A D → D → 0.                       (2)

The last map is multiplication. Its kernel represents derivations of
D vanishing on A, by the universal derivation d↦d⊗1−1⊗d. By the
presentation, a derivation with values in any bimodule is exactly
an arbitrary A-bimodule map from E⊕W killing the two points, thus
a map from H⊕Q. This gives the first isomorphism onto the kernel.
Both terms are finitely generated projective bimodules by the
preceding paragraph. Tensoring the one-sided split sequence on either
side with an arbitrary module proves hereditariness.

For finite D-modules M,N the Euler form is therefore

    dim Hom_A(M,N) − dim Hom_A(H M,N) − dim Hom_A(M,G N).

In particular it is independent of the chosen splittings. On finite
modules this formula uses the adjunction for Q.

## The rank by comparison with splittings over B

The equivalence Hom_A(T,−):Add T→Proj B, where Proj includes infinite
projectives, transports the two choices to sections of two functors.
We first give their formulas on finite B-modules. Set

    W₁=Hom_A(T,E T),     L=Hom_A(T,F T),
    J(N)=Hom_B(W₁,N),    K(N)=L⊗_B N.

Let a:J→Id be induced by μ:B→W₁ from η_T and b:K→Id by
Hom_A(T,ε_T). The [dual preenvelope argument](2026-12-14-113207-trace-spaces-on-the-core-and-the-injectives.md)
says that a is an exact special Y-precover functor for the counterpart
pair (Y,Z) with Y=Hom_A(T,V). For a projective N corresponding to
M=T⊗_B N, the retraction f corresponds to a retraction of
μ⊗N:N→W₁⊗N, or equivalently a section of a_N. The section g
corresponds directly to a section of b_N.

The functor K is exact on Y and sends Y into projectives, with b
surjective there. Indeed the [adjunction on C](2026-12-12-075846-adjoint-approximations-and-finite-hom-matrices.md)
gives W T≅T⊕P with P projective over A. For N in Y the natural
comparison

    L⊗_B N → Hom_A(T,F(T⊗_B N))

is an isomorphism. By adjunction it is the comparison for
Hom_A(W T,T)⊗_B N, which holds on T by the counterpart equivalence
and on P by projectivity. Now T⊗_B− is exact into V on Y and F
takes V exactly into add T, meaning it is exact there with values
in add T. Surjectivity of b follows from lifting maps out of T
along the precover.

Thus the composite K J is exact with projective values. It is a tensor
functor given by an exterior projective B-bimodule. For instance lift
the left projective columns from the right top and use the right
projective dual basis argument from the first linked note. Write

    c=b ∘ K(a)=a ∘ b_J: K J → Id.

This is onto on projectives since a is split there and b is onto
there. It is onto on all modules by right exactness. The functors and
identities extend to arbitrary modules by tensor products.

The category of B-modules with a section of c is the left module
category of a ring D₀. In fact c is an exact special precover for
(proj B,mod B), so D₀ is the opposite of the ring of splittings
for its dual pair over B^op. In particular

    K₀(proj D₀) ≅ ℤ^{s(B)}

by the one-sided result, projective duality, and the fact that the
resolving category of the dual pair is the full module category.
Every B-module with such a section is projective over B.

There is a retraction of categories. Given sections x:N→J N and
y:N→K N, the map K(x)y is a section of c_N. Conversely send a
section z of c_N to the pair

    b_(J N) z,       K(a_N) z.

These are sections of a_N,b_N and the composite on pairs is the
identity by naturality and the section identities. The constructions
preserve all intertwining maps. Hence the category of pairs on
projectives, which is the left D-module category, is a retract of
the left D₀-module category.

For clarity these functors give a retraction on Grothendieck groups
of projectives in the reverse direction. Each is exact and preserves
direct sums. On forgetting the output action its vector-space functor
is represented by a finitely generated projective over the input
ring. In the direction out of D this is Hom_A(T,−), represented by
D⊗_A T. In the other direction the underlying space is T⊗_B N
on B-projectives. This functor on D₀-modules is tensor by T⊗_B D₀,
a finitely presented
right D₀-module, flat since exact, hence projective. Its dual over
D₀ represents the vector-space functor. Thus precomposition takes
functors represented by finite projectives to functors of the same
kind by taking finite sums and summands. Yoneda gives the asserted
retraction on split groups. Hence K₀(proj D) is free of rank at most
s(B).

For the reverse bound on rank and integral surjectivity in (1), for
each T_j choose a map u:T_j→T' into add T whose components are bases
of the radical maps to the indecomposable summands of T. For M in
add T the cokernel of Hom_A(u,M) has dimension the multiplicity of T_j
in M. The induced map D⊗u has projective cokernel by projectivity of
induction on every module. Its kernel is therefore a finite projective
direct summand of D⊗T_j, and represents the cokernel of Hom_A(u,−)
on D-modules. This supplies every coordinate vector and proves (1).

## Canonical implications

The two one-sided rings can be combined into a hereditary algebra with
a finite projective bimodule resolution of length one. Its projective
rank equals the core count. A comparison of this rank with s(A) in
general is still needed.
