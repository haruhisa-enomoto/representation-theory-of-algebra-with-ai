# A characteristic-free adjoint trace theorem and resolving counting

Date: 2026-12-27T11:42:14+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

**Theorem.** Let 𝓝=add N be an idempotent complete k-linear category
with R=End(N) finite-dimensional and split. Let W ⊣ F be k-linear
endofunctors and let π:F→Id be a natural transformation. Assume one
of πF,Fπ from F² to F is invertible modulo transformations through
sums of U⊗ₖHom(P,−), with U,P in 𝓝. Then W and F have the same
characteristic polynomial over ℤ on the split Grothendieck group.

Equivalently, for a finite R-bimodule M projective on both sides
with ε:M→R, suppose one of ε M and M ε is invertible modulo maps
through projective bimodules. Then M⊗_R− acts with the same
characteristic polynomial on projective and ordinary classes.
The field is arbitrary. For nonsplit R the geometric statement,
after base change to an algebraic closure, always holds.

**Corollary.** Let C be contravariantly finite resolving in finite
left modules over a finite-dimensional k-algebra A. Assume A and
End_A(T) split, with add T the relative injectives. Then C has as
many indecomposable relative injective types as projective types.
In particular this holds over every algebraically closed field.
The proof uses no restriction on the characteristic, the algebra
dimension or the Loewy length.

## Proof of the theorem

Here are the reductions and the finite calculation needed for the
theorem. All the homology that enters this proof is the commutator
quotient [X]=X/[R,X]. A direct characteristic-zero argument via the
[cyclic sequence](2026-12-27-104501-the-cyclic-sequence-and-the-radical-in-degree-zero.md) is also available.

1. As in [adjoint traces](2026-12-27-112842-adjoint-traces-and-counting-by-two-approximations.md),
   use M=Hom(N,FN). Its actions on left and right projectives are
   W and F in the bases given by N. The latter is the transpose of
   its composition matrix, by the projective–simple pairing. The
   indicated elementary functors correspond to projective bimodules.
   Conversely a bimodule gives the adjunction by tensor on right
   projectives and dualizing the left projective action.
2. If both contractions are stably invertible then they coincide
   stably, by cancellation. The [one-contraction argument](2026-12-27-112442-two-transfers-by-cyclicity-and-dimension-shifting.md#one-contraction-suffices-for-numerical-traces)
   of /root/winding reduces one to two by splitting an idempotent.
   Here it suffices to prove equality of integer traces. The equality
   of characteristic polynomials follows from the [determinant ratio](2026-12-27-112842-adjoint-traces-and-counting-by-two-approximations.md#spectra-and-the-role-of-the-characteristic).
3. Reduce to a finite field. The last paragraph of the [powered
   traces proof](2026-12-27-113845-powered-traces-by-cyclic-repetition.md) of /root/hom records the finite data,
   including witnesses of projectivity, stable inverses and projective
   decompositions. Use the subring generated over ℤ by the entries,
   also in characteristic zero. Its maximal residue fields are finite.
   Indeed a field of finite type over ℤ in characteristic zero would
   be finite over ℚ by the field form of the Nullstellensatz. Its
   ring generators would be integral over ℤ[1/d] for some d, which
   is impossible since the base of an integral extension that is a
   field is a field. In positive characteristic the same field lemma
   gives finiteness. Reduction retains the two integer matrices.
4. Over k of order pˢ take n=pʳ with s dividing r. For a linear
   operator u, write tₙ(u) for the trace of the n-th power of any
   matrix lift to the unramified extension of ℤ/pʳ⁺¹ with residue
   field k. This is independent of lifts and additive on invariant
   exact sequences by [cyclic replacement](2026-12-27-113845-powered-traces-by-cyclic-repetition.md#cyclic-replacement-of-matrices).
   For each of the two coordinate transfers L,L′ on [R] we have

       tₙ(L) = dim[M] + dim[Mⁿ] − tₙ(ρ on [Mⁿ⁺¹]),

   where ρ rotates one place, in opposite directions for L and L′.
   This is the [powered partial trace formula](2026-12-27-113845-powered-traces-by-cyclic-repetition.md#stable-invariance)
   of /root/hom building on the partial traces of /root/winding.
   Its key step is [closing a projective factor](2026-12-27-113845-powered-traces-by-cyclic-repetition.md#closing-a-projective-factor-with-n-repetitions).
   On [Mⁿ⁺¹] the rotations are similar, since inversion of their
   eigenvalues is n-th powering, a field Frobenius fixing k. Hence
   tₙ(L)=tₙ(L′).
5. On the image of rad R in [R] both transfers are projections onto
   the same subspace, by [nilpotent cyclic words](2026-12-27-113838-the-radical-by-cyclic-words.md).
   Thus their tₙ there also coincide. Modulo that subspace of
   radical classes the two matrices are the projective matrix U and
   the transpose of the composition matrix V, reduced into k. Indeed
   on a primitive idempotent the coordinate trace computes the
   multiplicities of the corresponding summand of M by taking
   ordinary matrix traces on the top. This gives

       tr Uⁿ − tr Vⁿ ≡ 0  (mod pʳ⁺¹).

   Since Mⁿ and M are stably isomorphic, this integer difference
   always equals tr U−tr V. Projective bimodules contribute equally
   to both traces. Taking r arbitrarily large proves the theorem.

Extension of scalars preserves the projectivity splittings and
the stable identities, proving the geometric assertion.

## Applying the theorem

The [cotorsion pair of exact functors](2026-12-27-112618-cotorsion-pairs-in-categories-of-exact-functors.md)
gives special approximation sequences for the identity,

    0 → G → F → Id → 0,         0 → Id → E → H → 0.

For the first, F on add(A⊕T) has a left adjoint, and the two
contractions have split elementary kernels. The theorem proves that
G has the same trace on composition classes and on split core classes.
Dually the same holds for H. Both EF and HG carry all modules to the
core, so their traces agree on these groups by rectangular cyclicity.
The identity EF−HG=Id+G+H gives equality of ranks. This is the full
[argument by two approximations](2026-12-27-112842-adjoint-traces-and-counting-by-two-approximations.md#comparing-traces-for-exact-approximations)
with the characteristic restriction on its adjoint theorem removed.
It also proves the [equivalent counts](../CLAIMS.md#4-equivalent-resolving-dualizing-exact-and-good-wakamatsu-counting-conjectures)
over any algebraically closed field.

## Geometric types and permutation actions

For any finite-dimensional k-algebra R write g(R) for the number
of simple types over an algebraic closure. Each simple factor of
R/rad R contributes the separable degree of its center. Indeed after
extending the center to the algebraic closure the resulting commutative
algebra is Artinian with one local factor for each embedding. Removing
its radical leaves one matrix algebra per factor.

In the situation of the corollary set B=End_A(T)ᵒᵖ. If **either**
A/rad A or B/rad B is separable over k, then

    g(A) = g(B).

For the first hypothesis apply the [scalar extension certificate](2026-10-21-031616-finite-completeness-certificates.md)
over an algebraic closure and the corollary there. For the second
use the [counterpart pair](2026-10-08-195746-good-wakamatsu-equivalences.md)
over B, whose core endomorphism algebra up to opposites and Morita
equivalence is A. The same proof applies. Thus the count over k
itself follows whenever each center on both sides has separable
degree one and at least one of the two quotients is separable.
In particular one can allow nonsplit central division rings.

Over algebraically closed k the two permutations induced by a
finite-order k-algebra automorphism preserving C have equal cycle
multiplicities if its order is invertible in k. The [proof by cyclic
subgroups](2026-12-27-110111-geometric-counts-linear-actions-and-cartans.md#finite-order-linear-symmetries)
applies without change, since the order of each stabilizer is
invertible and counting holds for each skew group algebra. This
argument concerns k-linear actions.

In addition the [endomorphism dimension formula](2026-12-27-110111-geometric-counts-linear-actions-and-cartans.md#one-epimorphism-and-a-divisibility-test)
under the given epimorphism and Ext conditions holds over algebraically
closed fields of every characteristic. Its only use of characteristic
zero was the rank equality coming from counting.
