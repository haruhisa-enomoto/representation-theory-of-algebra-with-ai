# Lifting semibrick faces across the first two radical layers

Date: 2026-11-18T14:18:15+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be basic and finite-dimensional over an algebraically closed field.
Let I⊂rad A be a two-sided ideal killed on both sides by rad A and put
B=A/I. Let T₁,…,T_d be distinct indecomposable summands of a common
minimal two-term presilting B-complex. Write T_h=(P⁻_h→P⁺_h), put
M_h=H⁰(T_h), and put W_h=H⁻¹(νT_h) for the Nakayama functor ν on
projectives. Assume that after omitting zeros the M_h form a semibrick
with no repetitions, and likewise for the W_h.

**Theorem.** First suppose I∩(rad A)³=0. Choose a lift of each
differential to A. Form a quiver Q whose vertices are the summands,
with an arrow h→l for every basis entry of an I-valued matrix from
the lift of P⁻_h to the lift of P⁺_l. At a chosen multiplicity vector
m the isomorphism classes of A-complexes reducing to ⊕ T_h^{m_h}
are exactly the isomorphism classes of k-representations of Q of
dimension m. The correspondence respects direct sums, and for the
lift F of Z it gives

    dim Hom_{Kᵇ(proj A)}(F,F[1]) = dim Ext¹_Q(Z,Z).

Thus a Dynkin graph has only finitely many indecomposable lifts on
this face, allowing all multiplicities. A non-Dynkin graph exhibits
a missing integral g-vector and a fixed-vector stable brick family
over A. This last assertion also holds for arbitrary two-sided socle
I when Q is formed with I/(I∩(rad A)³).

For I=ka in the first two radical layers with a∈eⱼAeᵢ, the quiver
has q_h p_l arrows h→l, where p_l counts Pᵢ in P⁺_l and q_h counts
Pⱼ in P⁻_h. In particular one indecomposable presilting T with
M,W both bricks and g_i(T)>0>g_j(T) yields stable brick Brauer–Thrall
at A, even if a is in (rad A)². Its own g-vector is already missing.

## Maps acting trivially on both cohomology modules

Write d_h:P⁻_h→P⁺_h for the differential. Take a chain map
(u,v):T_h→T_l, where d_l u=v d_h. If its induced map M_h→M_l is
zero, projectivity gives v=d_l a for a:P⁺_h→P⁻_l. If its induced
map W_h→W_l is zero, νu vanishes on ker(νd_h), so νu factors
through im(νd_h). Extend this factorization into the injective νP⁻_l
across νP⁺_h. By the Nakayama equivalence this gives u=b d_h for
b:P⁺_h→P⁻_l. The two factorizations give d_l(b−a)d_h=0 over B.

The whole presilting face has disjoint indecomposable projectives
in degrees −1 and zero. Consequently *every* lift of a or b to A
is a radical matrix, as are the lifted minimal differentials. Use
tildes for these lifts. The pair of maps

    ũ = b̃ d̃_h,       ṽ = d̃_l ã

lifts (u,v). Its failure to be a chain map is d̃_l(b̃−ã)d̃_h,
whose entries belong to both I and (rad A)³. It therefore vanishes.
These lifted components are themselves radical, so multiplication
by any additional I-valued matrix on the appropriate side gives
zero. Changes of lifts of u,v by I-valued matrices have zero
commutator with any radical differential.

All chain maps between distinct T_h,T_l meet the two cohomological
vanishings by hypothesis. For an endomorphism of one summand,
subtract a scalar multiple of the identity to get both vanishings.
Indeed each nonzero cohomological action is a unital map from the
same finite-dimensional local endomorphism algebra to k. These maps
are the same residue character when both exist. At least one exists:
a minimal indecomposable two-term presilting complex is a minimal
presentation of a nonzero indecomposable module or a shifted
indecomposable projective. Its two modules are then the module and
its translate, or zero and an indecomposable injective, respectively.
Thus every chain map on sums splits as scalar multiplicity matrices
and maps with the two vanishings. Both cohomological actions are
homotopy invariant.

## Classification of the lifts

Lift the diagonal differential of ⊕ T_h^{m_h} to the direct sum d̃ of
the chosen lifts. All other lifts of the same differential have the
form d̃+z, where z is an I-valued matrix. Its blocks in a basis of
the I-entries are precisely the arrow maps of Z. Changes of
projective bases over B lift to invertible changes over A, since I
is radical. Hence this description also includes all complexes with
the prescribed isomorphism class of reduction and the minimal terms.

An isomorphism over B has invertible multiplicity matrices at each
summand after division by the radical of the endomorphism algebra of
the sum. For any possible A-isomorphism between d̃+z and d̃+z′ use
the above splitting of its two reduced component maps. The part
with zero cohomological actions lifts to a chain map for d̃, and its
components annihilate the I-entries. Hence the full equation is
exactly g_l z_{lh}=z′_{lh}g_h on every arrow, with g_h the diagonal
multiplicity matrix. Conversely such matrices give an A-isomorphism
directly. Minimal bounded projective complexes isomorphic in the
homotopy category are chain-isomorphic. Additivity and the finite
Krull–Schmidt property give the direct-sum assertion.

For a two-term complex the degree-one self-Hom is the cokernel of
the commutator from endomorphisms of its two projective terms to
maps between them in degree one. Over B this commutator is surjective
by presilting. Subtracting a lift of a preimage shows that over A
it suffices to take the I-entries and divide by the commutators whose
reduction is zero. Such pairs reduce to chain maps. The calculation
above shows their image on the I-entries is precisely the span of
the quiver changes of basis g_l z_{lh}−z_{lh}g_h, now for all
multiplicity endomorphisms. This proves the dimension formula, by
the usual arrow complex for representations of a quiver.

## A missing g-vector

If the graph is non-Dynkin there is a nonzero nonnegative integral
vector m with χ_Q(m,m)≤0. A loop gives the corresponding unit vector,
and otherwise one may use the positive null root of an extended Dynkin
subgraph, including a double edge. Its support can be a proper
subset of the original face. Every representation of that vector
has positive self-extension dimension by the arrow complex, since
its identity endomorphism is nonzero. There is therefore no presilting
lift of ⊕ T_h^{m_h}. The [quotient lifting property for two-term
g-vectors](2026-11-11-114852-e-finite-socle-derivations-and-stability-wall-coverage.md)
identifies Σ m_h g(T_h) as a missing integral vector: a rigid
complex of that class would remain rigid on reduction, and the
presilting B-complex of that class is unique. The [missing-vector
theorem](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md)
provides the stable family over k. A Dynkin graph has finite
representation type, giving the other assertion.

For a deeper socle ideal first pass to A/(I∩(rad A)³). The remaining
ideal has zero intersection with the radical cube there and quotient
B. Stable ordinary modules inflate from this algebra to A with exactly
the same submodules and composition vectors.
