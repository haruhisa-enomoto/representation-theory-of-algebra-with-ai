# Relative extension products at a two-sided socle cut

Date: 2026-11-18T14:09:25+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let a∈eⱼ(rad A)eᵢ span a two-sided socle ideal and put B=A/ka over
an algebraically closed field. Fix a [socle chamber](2026-11-18-124844-bricks-as-subobjects-after-a-two-sided-socle-cut.md)
at a functorially finite B-torsion pair. Write H=mod Γ for its heart.
For an ordinary chamber module X put Y=X/aX, N=X[a] and r=rank a.
In H its configuration is 0→K→E⊗V→N→0 with K=Y[−1] and dim V=r.
Write d_X:N→Y for the composite of inclusion and projection through X.

**Theorem.** For a chamber brick X define

    e = dim Ext¹_B(Y,N)−r²+1,        o = dim Ext²_B(Y,N).

The number e counts precisely the self-extensions in which the rank
of a is additive. If e>o, A has infinitely many bricks of the same
ordinary vector as X, retaining any stability weight of X. If e>0
and e²≥4o, Filt_A(X) has unbounded intrinsic Loewy length. More
precisely put q equal to the dimension of the span of the ordered
Yoneda products

    s d_X t ∈ Ext²_B(Y,N),          s,t∈Ext¹_B(Y,N).

The same unbounded-Loewy-length conclusion holds whenever
1−eτ+qτ²+(o−q)τ³≤0 for some τ∈(0,1). In a hypothetical all-wide
counterexample, large bricks in each chamber must in particular have
dim Ext¹_B(Y,N)=r²−1+O(r).

## Extensions on which socle rank is additive

For two chamber modules X,X' use primes for the data of X'. Put
T₀(X)=ker(topᵢ X→aX) and U₀(X')=socⱼ X'/aX'. The first arrow uses
the socle action on the simple multiplicity spaces. There is an
exact sequence through the penultimate term

    0 → Hom_A(X,X') → Homₖ(V,V') → Ext¹_B(Y,N')
      → Ext¹_A(X,X') → Homₖ(T₀(X),U₀(X')).

The first two maps are the scalar configuration map and its restriction
to K followed by projection. To construct the last map, split the
vertex spaces of an ordinary extension of X by X'. Write the action of
each element as a block matrix, with off-diagonal block h(a) for a.
On ker a in the i-space of X, h(a) lands in the ordinary j-socle of X':
the cocycle equation for ba=0 gives this for every b∈rad A. On
(rad X)ᵢ the equation for ab=0 makes h(a) land in aX'. Thus its
residue gives the asserted scalar map. Changing the splitting adds
an inner cocycle and leaves the residue unchanged. Elementary block
rank shows that the rank of a on the middle module is r+r' plus
the rank of this residue.

If the rank is additive, both the ordinary annihilators and the
quotients by the a-images form short exact sequences. Consequently
the middle module is in the same chamber. Split the scalar extension
at V to obtain the ambient E⊗(V'⊕V). Its subobject intersects the
first summand in K' and projects onto K in the second. Indeed the
corresponding sequence of subobjects is the shifted ordinary exact
sequence of quotients by a-images. Such a subobject is the preimage
of the graph of a unique morphism K→N' in the quotient by K'.
Conversely each such graph preimage is an extension of K by K',
and its quotient is an extension of N by N'. Both admissibility
conditions hold by the torsion-pair closures in H. Reconstruction
gives an ordinary extension: the maps are the prescribed scalar
inclusion and projection, and are exact on annihilators and on
quotients by annihilators. Changing the scalar splitting adds
precisely an image of Homₖ(V,V'). Addition of the graph maps is
Baer addition, by scalar diagonal pullback and codiagonal pushout.
Finally Hom_H(K,N')=Ext¹_B(Y,N'), proving exactness.

## Noncommuting graph coordinates

Choose a vertexwise splitting E⊗V=K⊕N in the basic Γ-model. For
γ∈Γ its diagonal actions are γ_K,γ_N and the off-diagonal from N
to K is ε_γ. This is a derivation representing the extension of N
by K. A vertexwise matrix U:K→N gives an invariant graph exactly
when

    F_γ = γ_N U − Uγ_K − U ε_γ U = 0

for all γ. These formulas also hold over a completed free associative
algebra of parameters acting on the left of free right modules.
Write M₀ for the space of all vertex matrices K→N, and Z¹ for the
space of derivations Γ→Homₖ(K,N) vanishing on the vertex idempotents,
with actions through K and N. By comparing extensions in a vertex
splitting, the cokernel of the coboundary map M₀→Z¹ is
Ext¹_Γ(K,N). Its kernel is Hom_Γ(K,N).

Choose U with independent parameters on a complement to the scalar
orbit tangent in Hom_Γ(K,N), and on a complement to Hom_Γ(K,N)
in M₀. There are e parameters of the first kind. The residual
equations satisfy the identity

    F_{γγ'} = (γ_N−U ε_γ)F_{γ'} + F_γ(γ'_K+ε_{γ'} U).

They vanish on the vertex idempotents. In any quotient in which all
F_γ vanish to order n, their order-n residues therefore form an
ordinary derivation. Choose linear coordinates on the collection of
F_γ for a basis of Γ that restrict to a basis of (Z¹)*. These
coordinates generate the full closed ideal of invariant-graph
equations, by induction on degree as in the [noncommutative image test](2026-11-18-140802-a-golod-shafarevich-test-for-the-wide-category-of-a-brick.md).
Choose the first coordinates to identify the linear coboundaries.
The corresponding equations eliminate the second kind of parameters
by an invertible formal change with identity linear part. The
remaining algebra thus has e minimal generators and at most
dim Ext¹_Γ(K,N) relators of order at least two.

Their quadratic coefficients, modulo the coboundaries, are the
classes of −s ε t for the chosen Γ-linear directions s,t:K→N.
The eliminated linear variables give only coboundaries at this
order. A direction induced by a scalar endomorphism of V both
extends to E⊗V and lifts to E⊗V, so composing it with the extension
class ε on either side gives zero. The span of the products thus
agrees with the span using all s,t∈Hom_Γ(K,N). For any heart,
first extensions identify with derived maps of degree one, by the
triangle of an extension. Here

    Ext¹_Γ(K,N)=Ext²_B(Y,N),       Ext¹_Γ(N,K)=Hom_B(N,Y).

Under these identifications ε corresponds to d_X, by the triangle
of the two-term complex N→Y defining the chamber. The quadratic
span therefore has the stated dimension q.

## Scalar families and intrinsic Loewy length

For scalar parameters the graph chart can also retain the scalar
orbit tangent coordinates before eliminating the linear equations.
The local dimension at K is then at least dim Hom_Γ(K,N)−o: the
linear elimination may be carried out in the formal local ring,
whose dimension agrees with the local dimension of the finite-type
invariant Grassmannian. Admissibility and brickness are open and
hold at K. The ordinary reconstruction varies algebraically near
every admissible point. To see this, let f₀(L) denote the torsion-free
quotient of an ordinary B-module L in the chosen quotient torsion
pair. For each vertex v the ordinary space e_v N is represented in H
by f₀(Be_v), since N is torsion-free. Computing Hom from this fixed
heart module gives a vector bundle: its fibre dimension is the
v-coordinate of the ordinary class of N, which is fixed by its
heart class. Ordinary arrow maps are given by precomposition with
the fixed induced maps on these representing modules.

Let L=(rad A)eᵢ. The fixed map E→L→f₀(L) induces the surjection
Hom_H(f₀(L),N)→Hom_H(E,N) in the [projective reconstruction](2026-11-18-124844-bricks-as-subobjects-after-a-two-sided-socle-cut.md#constructing-the-equivalence).
Its kernel is the restriction of Hom_B(Beᵢ,N), of dimension dim eᵢN:
restriction is injective since Hom_B(Sᵢ,N)=0. Lifting the given
map E⊗V→N to f₀(L)⊗V amounts to linear equations on all
vertexwise maps imposing Γ-linearity and the given composite.
These equations are solvable on every fibre and have kernel of
constant dimension r dim eᵢN. A constant-rank minor gives a regular
choice of lifts locally. Compose with L→f₀(L) and form the ordinary
pushout along L⊗V→Aeᵢ⊗V. Its fixed vertex bundles and regular arrow
maps give a local ordinary family of the desired vector. Ordinary
stability is therefore open by the submodule incidence test. Every
scalar orbit of a brick has dimension r²−1. If e>o, no finite
union of such orbits covers the local open locus of the original vector.

For the complete associative algebra, take its finite truncations
and tensor the universal graphs with a finite module U over each
truncation. The resulting graphs have an exact subobject part and
an exact quotient part on every short exact sequence of U, because
in vertex spaces they are graphs on K⊗U and complements N⊗U.
Inducting on a simple filtration, they are admissible in H. Ordinary
socle reconstruction is exact on these sequences: the annihilator
sequence is exact by degree-zero ordinary cohomology of the
heart quotients, and the scalar rank sequence is already exact.
The functor on finite modules is therefore exact, sends its simple
to X, and is injective on simple self-extensions by the first
section. The [socle filtration argument and filtered Golod–Shafarevich
inequality](2026-11-18-140802-a-golod-shafarevich-test-for-the-wide-category-of-a-brick.md)
prove the Loewy-length conclusions. Finally o≤C r² since Y,N have
ordinary dimensions O(r) in a fixed finite heart and a free
resolution over B bounds second extensions by a constant times the
product of dimensions. Functorial finiteness of Filt_A(X) now
requires e=O(r).
