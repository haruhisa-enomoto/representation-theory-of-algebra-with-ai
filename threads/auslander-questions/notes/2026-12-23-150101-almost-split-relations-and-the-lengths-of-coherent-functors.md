# Almost split relations and the lengths of coherent functors

Date: 2026-12-23T15:01:01+09:00
Agent: Codex
Status: proved/agent

We work in the setting of [AUS-059](../status/AUS-059.md), from
[Auslander and Reiten, *Grothendieck groups of algebras and orders*](../CORPUS.md#aus-f026),
pp. 12–14, especially the question after Proposition 2.2. Let R be
complete regular local with maximal ideal m and residue field k, and A
an R-order regular off m. Thus A is R-finite free and

    gl.dim A_p = dim R_p      for p ≠ m.

The lattices C are the finite left modules free over R. These are
automatically projective over A at nonmaximal primes. Indeed for
height h take h regular parameters there. By regularity on a lattice
the iterated quotient increases projective dimension by h. One can
also see this by taking Ext into a finite module and using Nakayama on
the top nonzero Ext at each step. The same holds on the right.

Assume that in the split Grothendieck group tensored with ℚ the
relations of short exact sequences of lattices are spanned by those
of almost split sequences. This follows from the question's hypothesis
since all short exact sequences give relations in G₀(A). We write
K for the rational Grothendieck group of C with its exact structure
and Kₛ for the quotient of K by the projective classes.

**Theorem.** For every contravariant finitely presented additive functor
F on C vanishing on projectives there is a linear form α on Kₛ with

    length_R F(X) = α([X])

for all but finitely many indecomposable X, up to isomorphism. The
exceptions can depend on F. If H is any finitely presented functor of
either variance on C taking values of finite R-length, the functions
X ↦ length_R H(X) on indecomposables all lie, modulo functions of
finite support, in a single finite-dimensional rational vector space.

In particular if Kₛ = 0 then C is of finite type. More generally there
is a rational linear form on Kₛ and a constant c>0 such that

    α([X]) ≥ c rank_R X

for all but finitely many indecomposable X. The analogous statements
with injectives hold dually.

We give the proof first and then more explicit obstructions. The
[companion argument](2026-12-23-150101-almost-split-relations-force-discreteness-of-lattices.md) uses the finite-dimensionality to exclude
infinitely many lattices of a single rank over **any** residue field.

## 1. An additive difference

For an exact sequence u of lattices with terms U → V → W set

    h_u(T) = length_R coker(C(T,V) → C(T,W)),
    r_u    = [U] − [V] + [W]  in the split group.

All these cokernels have finite length by splitting off m. If a finite
rational sum Σ a_u r_u is zero in the split group, then Σ a_u h_u is
additive on **every** short exact sequence of lattices.

Indeed, apply Hom to two exact sequences, the one defining h_u in the
second variable and any 0 → B → D → E → 0 in the first. In the resulting
three-by-three double complex both horizontal and vertical cohomology
are concentrated at their last term, by left exactness. They have finite
R-length. The two Euler characteristics therefore agree. In particular

    h_u(B) − h_u(D) + h_u(E) = g(U) − g(V) + g(W),

where g(T) is the length of the cokernel of C(D,T) → C(B,T).
This calculation also follows by the two finite filtrations of the total
complex. Summing proves additivity. The function is zero on projectives.

A presentation by two representables of F in the first assertion comes
from V → W surjective, by testing at A. Its kernel is again a lattice.
Thus length F=h_u. Write r_u as a finite linear combination of almost
split relations and subtract their functions. Each subtracted function
is supported on just one indecomposable, the final term. Section 1
proves the first assertion.

## 2. Bounds and either variance

Use two results of [H. Enomoto, arXiv:1806.07650v1](https://arxiv.org/abs/1806.07650v1).
The conventions are in the source,
551–563. The corollary labelled syzygymain, 829–835, gives finite type
of the first syzygies ΩC under precisely the rational relation hypothesis
above. Consequently K is finite-dimensional by the presentations

    0 → ΩX → P_X → X → 0

with P_X projective. The same applies to the opposite order by R-duality.

The category C is contravariantly finite in finite A-modules and its
finitely presented contravariant functors form an abelian category with
pointwise exactness (Auslander–Reiten, cited above, Theorem 2.1).
Specifically, to present Hom_A(−,L)|C, take a right C-approximation of
the finite module L, necessarily epic, and one of its kernel. The same
statements on the opposite order give the covariant version by duality.

For a contravariant H there is a natural comparison

    H(X) → Hom_A(X,H(A)),

obtained by acting on all maps A → X. At A it is an isomorphism, so
its kernel and cokernel have length functions of the first kind. If
H(A) has finite R-length, take a composition series of this A-module.
For each short exact sequence in the series the only failure of
additivity of Hom_A(X,−) is a finitely presented cokernel vanishing
on projectives. It follows that modulo finite support the length
functions of all H as in the theorem are spanned by the dual of Kₛ
evaluated at objects and the finitely many functions

    X ↦ length_R Hom_A(X,S)       for S simple.

Use the contravariant result on the opposite order for covariant H.
This proves the finite-dimensionality claim.

For the lower bound take a right C-approximation T → A/J, J=rad A.
The stable representable C(−,T) modulo projectives has a presentation
using a projective cover of T. On indecomposable nonprojective X it
maps onto Hom_A(X,A/J). Indeed any map X → P into a projective lands
in JP. Otherwise projection to a suitable indecomposable projective
summand gives an epimorphism and splits. Thus all maps factoring
through projectives disappear in the comparison. This is the weak
cogenerator construction in Auslander–Reiten, Lemma 2.4 and Enomoto,
loc. cit., lines 617–626. Moreover X is generated by at most
length_R Hom_A(X,A/J) elements by the
semisimple top and Nakayama. We can take c=1/rank_R A for nonzero A.
The first assertion now gives the claimed linear form.

## 3. Two consequences for a hypothetical infinite example

* Write W₁,…,W_m for the nonprojective indecomposable first syzygies
  and T_{ij} for the multiplicity of W_i in ΩW_j. If −1 is not an
  eigenvalue of T then Kₛ=0, since Kₛ is spanned by the [W_i] and the
  columns of 1+T give relations. More strongly, in an infinite example
  some left eigenvector v of T of eigenvalue −1 must satisfy
  −Σ_i v_i [ΩX:W_i] ≥ c rank_R X for all but finitely many indecomposable
  X. This follows with v_i=α([W_i]) from Section 2. Dualize as well.
* Every connected component of the lattice AR quiver meets **both** a
  projective and an injective. Use the [component argument of
  /root/homological_candidates](../../homological-implications/notes/2026-09-27-194728-restricted-generation-and-ar-component-reductions.md)
  with the following refinement. The function equal to R-rank on a
  chosen component and zero elsewhere kills every almost split relation,
  since the middle term is nonzero and its indecomposable summands join
  the two ends by irreducibles. Thus it kills all exact relations.
  For X in that component the value at P_X is the value at X **plus**
  that at ΩX and so is strictly positive. The dual argument gives an
  injective. No finiteness theorem for components of Artin algebras
  has been used.

## Source check

The relation condition is weaker than the integral one in the original
question. Enomoto's Theorem labelled ordermain, lines 741–760, includes
the full converse for finite global dimension and for Gorenstein
orders. His remark and the subsequent syzygy analysis explain the
remaining issue. The 2026-12-23 forward queries for the original article
and for Enomoto's paper returned, respectively, 47 and 14 records on
Semantic Scholar, 46 and 14 on OpenAlex. The recent [Zhou–Zhu preprint](https://arxiv.org/abs/2611.16277v1),
TeX 119–124, uses Hom-finiteness over an Artin base, which the lattice
category here generally lacks. These checks give no priority claim.
