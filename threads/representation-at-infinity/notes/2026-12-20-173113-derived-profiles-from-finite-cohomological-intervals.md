# Derived profiles from finite cohomological intervals

Date: 2026-12-20T17:31:13+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional k-algebra, D=Dᵇ(mod A), T=per A.
For a finite interval I=[a,b] of integers let D_I be the full
subcategory with cohomology supported in I, and t_I the ordinary
cohomological truncation to I. Let F_I and F_T be the categories
of finitely presented covariant k-linear functors on D_I and T.
Use the [derived profiles and evaluation of tests on D](./2026-12-20-165942-the-face-of-module-profiles-in-derived-rank-space.md).
In particular |Z| is total cohomology dimension.

**Theorem.** Each F_I is abelian, and precomposition with t_I
gives fully faithful exact functors into F_T. For nested intervals
these fit together by truncation, and the increasing union is
F_T up to equivalence. Thus every profile r∈Cᵈ(A) is specified
by sizes μ_I on these categories. On an actual Z they are

    μ_I(G) = Σ_j dim G(t_I(Z[j])) / |Z|.                               (1)

Exactly the following families occur.

1. The sizes are compatible under truncation and translation
   of the degree interval.
2. On each I they are pointwise limits of sizes
   G↦|I| dim G(Y)/|Y| for nonzero Y∈D_I, where |I| counts
   integers.

This correspondence is an affine homeomorphism with pointwise
topologies. In particular the count in (1) of actual direct
summands of any one type in D_I is continuous. There is no
uniform bound on the homological dimensions of those types
in the assertion.

## 1. Presentation of the truncation tests

We use B_U=Hom_D(U,−). Let U∈D_I. Choose a bounded-above
projective resolution zero above b, and take its brutal piece Q
in degrees a−1 through b. On all of D there is a natural formula

    B_U(t_I X) ≅ coker(B_{Q^(a−1)[1−a]}(X) → B_Q(X)).                 (2)

Indeed Q→U has cone in degrees ≤a−2, hence induces an isomorphism
on maps into D_I. Maps from Q into X agree with those into
τ_{≤b}X by orthogonality. Quotienting this target by its part
in degrees ≤a−1 induces a surjection on Hom, since Q starts
at a−1 and is projective termwise. The kernel consists of maps
from Q factoring through that lower part. Represent the latter
by a complex zero above a−1. Such maps factor through the
projection of Q onto its term in degree a−1, and conversely
all maps from this term into X factor through the lower part.
This proves (2). Presentations give the assertion on objects
of F_I. There is a dual formula for D_k Hom_D(t_I X,U)
using a piece of an injective resolution, since
D_k Hom_D(−,J) for bounded injectives J is represented by
the inverse Nakayama image of J.

We give two details about restricting and extending these tests.

* Any B_P for P perfect restricts to a finitely presented
  functor on D_I. Use a bounded projective representative.
  For Y∈D_I one may quotient P by its brutal part in degrees
  ≥b+1, imposing the relations from that part shifted by one,
  by the triangle and degree vanishing. Maps from the shifted
  part into Y are already covered by maps from P^(b+1)[−b]
  via projection, representing Y in degrees ≤b. Both remaining
  sources have cohomology bounded above by b and may be
  truncated below a by adjunction. Thus we have a presentation
  on D_I. The same assertion follows for every test by taking
  cokernels.
* The extension to D of a test in F_T by a presentation is
  functorial and exact, as shown in the derived profile note.
  Transformations between such extensions are determined by
  restriction to T, by Yoneda on their perfect presentations.
  In particular (2) and presentation cokernels realize the
  actual composite with t_I on D, including its action on
  maps. For a map of functors on D_I this follows either by
  lifting to representable presentations or by restriction of
  its natural composite on D and the same Yoneda observation.

Taking kernels of maps of the composites on T, extending
exactly and restricting to D_I now proves that F_I is closed
under pointwise kernels. Cokernels were automatic, so F_I
is abelian. A transformation between the composites on T
extends to D and is determined there by its values on D_I:
the natural maps X←τ_{≤b}X→t_I X become isomorphisms after t_I.
This proves full faithfulness. The same arguments give the
transition functors for nested intervals.

For any presentation in F_T take I containing the supports
of the projective terms of its two sources. Their Hom functors
ignore the upper truncation and also the lower truncation by
the degree argument of (2) with zero term in degree a−1.
Thus the whole functor comes from I. This proves the union
assertion.

## 2. Approximation in both directions

For an actual Z the right side of (1) uses only finitely many
nonzero objects and their direct sum has size |I| |Z|.
Compatibility and both conditions follow, also on taking
limits. Conversely condition 2 gives nonnegative additive sizes,
with μ_I on Hⁱ equal to 1 for every i∈I by condition 1 and
the singleton normalization. The union gives a unique
shift-invariant size r on F_T, normalized on B_A. All
correspondences so far are coordinatewise continuous.

To see that r is approximable, fix finitely many tests F∈F_T
and use a common interval J from which they come. Take a much
longer interval I. On D_I consider

    W_{I,F}(Y)=⊕_j F(Y[j]).

Only translates J+j meeting I can contribute. Every summand
is coherent by restriction. Each of the |I|−|J|+1 translates
contained in I contributes r[F] to μ_I(W_{I,F}). At most
2(|J|−1) other translates contribute, each a bounded amount
independent of I. Indeed on D_J the value of the fixed test
is bounded by C_F times total cohomology dimension, using
the perfect presentation. On D_I each translate is thus
bounded by C_F times the sum of cohomology dimensions in the
overlap. Condition 2 passes this bound to μ_I and the
single-degree sizes are one. Therefore

    μ_I(W_{I,F}) / |I| → r[F].

Using condition 2 on these finitely many W_{I,F} simultaneously
produces a single Y with r_Y close to r on all the chosen tests.
This proves sufficiency.

## 3. Counting actual summands

For an indecomposable U in D_I choose a nonzero linear functional
on its residue division ring and pull it back to End_D(U).
The composition pairing gives an image functor

    im(Hom_D(U,−) → D_k Hom_D(−,U))

on D_I. Both functors are coherent by §1. Its dimension is
the multiplicity of U times the dimension of its residue
division ring, by the radical criterion for indecomposables
and the nondegenerate multiplication pairing on a division ring.
This proves the claim about (1).

For example if r_{Z_λ}→r_U and I contains the cohomology
of U, then

    Σ_j mult_U(t_I(Z_λ[j])) / |Z_λ| → 1/|U|.                          (3)

A shift of U cut nontrivially by a truncation has smaller
total dimension, and only the zero shift can give U itself.
For I consisting of a single degree this recovers counting
summands of cohomology modules. For a longer interval it
also detects whether the surrounding extensions split.
