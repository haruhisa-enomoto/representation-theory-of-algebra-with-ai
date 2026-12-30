# Stable brick families for radical-square-zero coefficients at a deleted vertex

Date: 2026-11-18T17:25:44+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional basic algebra over an algebraically
closed field, i a vertex, B=(1−eᵢ)A(1−eᵢ), R=A/A(1−eᵢ)A and
J=rad R. Fix distinct B-bricks V₁,…,Vₖ forming a semibrick,
stable at one integral weight with linearly independent ordinary
vectors. Let Wⱼ be their coinduction quotients at i. Assume
J²Wⱼ=0. There may be arbitrarily many ordinary loops at i.

**Theorem.** Among cogenerated bricks with corner restriction in
add(⊕Vⱼ) there are finitely many isomorphism classes unless one of
the following occurs. In each of the three cases there is an
infinite family of one vector stable at a single integral weight.

- Some Wⱼ is nonuniserial.
- At least four Wⱼ are nonzero.
- Among the uniserial Wⱼ of length two the extension classes in
  Ext¹_R(Sᵢ,Sᵢ) are linearly dependent, with one nonzero
  representative chosen for each such coefficient.

If all coefficients are uniserial, each is zero, simple or of
length two by the radical-square hypothesis. Its length-two
extension class is a line in (J/J²)*. More explicitly, for
generators wⱼ at the top and sⱼ at the socle it is given by the
nonzero functional ηⱼ with r wⱼ=ηⱼ(r)sⱼ for r∈J. The dependence
condition is invariant under changes of these generators.

The generated orientation has the dual test. In particular stable
brick Brauer–Thrall II holds whenever deleting one vertex leaves
a semisimple full corner B and the local quotient R satisfies
J²=0. This allows arbitrary rank, arbitrarily many loops and
relations between paths entering or leaving the vertex.

## Dependent extension classes give a stable family

Write a cogenerated lift as the kernel data of a surjective R-map
f:⊕ Wⱼ⊗Eⱼ→N. Maps of lifts are the commuting squares, with
independent linear maps on the spaces Eⱼ. The [weight test for
these quotients](2026-11-18-172436-stable-brick-families-over-a-corner-semibrick-at-a-vertex-with-one-loop.md#quotients-of-the-coefficients-and-ordinary-stability)
applies to any local R. Nonuniseriality gives a family by varying
a submodule over one corner brick. For four nonzero coefficients
send their simple tops to four parameter-dependent lines in the
semisimple N=k². If two functions η₁,η₂ are proportional, the
corresponding nonsimple modules are isomorphic, and their common
quotient gives the stable two-source family. [Four lines and
the common quotient construction](2026-11-18-172436-stable-brick-families-over-a-corner-semibrick-at-a-vertex-with-one-loop.md).

It remains to treat three pairwise nonproportional, dependent
classes. Rescale so that η₃=η₁+η₂. Use N with basis u₁,u₂,s,
with J killing s and r uₐ=ηₐ(r)s for a=1,2. This defines a module
over R/J². Give each source multiplicity one and send its
generator respectively to

    u₁,   u₂,   u₁+u₂+λs.

The third choice has the required radical action η₃, so the three
maps are R-linear. A commuting square at λ and μ gives an
endomorphism of N taking u₁ and u₂ to scalar multiples of
themselves. Their shared radical image ks forces the two scalars
equal and fixes the same action on s. The third generator forces
the common scalar times λ−μ to vanish. Thus distinct parameters
give zero Hom and equal parameters give just scalars. For
stability give each source coefficient aⱼ=1 in the cited weight
test. One generator has image of dimension two and two distinct
generators span N as an R-module because their top lines are
independent. These are all proper nonempty choices, so the
strict inequalities give one integral A-weight.

This construction also applies to longer coefficients which admit
these three length-two quotients. If three longer uniserial
coefficients have pairwise nonproportional but dependent length-two
socles, use the dual diagrams. In detail, dualize the three
length-two embeddings to quotient maps on Wⱼ*. The preceding
surjection onto a three-dimensional right module gives, on dualizing,
a submodule U of dimension three in ⊕Wⱼ. Its intersection with
one or two chosen summands has dimension 3 minus the rank of the
dual family on the complementary summands. This is zero for one
chosen summand and one for two. In the quotient by U take
aⱼ=dim Wⱼ−1, so these intersection bounds give exactly the required
strict inequalities. Annihilators reverse the Hom test and preserve
the scalar endomorphisms and zero maps across distinct parameters.

## Independent extension classes

Suppose there are at most three nonzero coefficients, all
uniserial, and the ηⱼ for the length-two coefficients are linearly
independent. Consider an arbitrary surjection f as above. For
N=0 a brick has just a single copy of one corner brick, so take
N≠0. Put Z=soc_R N and write uⱼ:Eⱼ→N for the map on chosen
generators. Each uⱼ is injective for a brick: an endomorphism
of Eⱼ with nonzero image in its kernel gives a nonzero square
acting by zero on N.

For a length-two coefficient let yⱼ:Eⱼ→Z be its socle map.
Then r uⱼ(x)=ηⱼ(r)yⱼ(x). For a simple coefficient set yⱼ=0.
Write Yⱼ=im yⱼ, Kⱼ=ker yⱼ, Dⱼ=uⱼ(Kⱼ)⊆Z. Choose a vector-space
complement of Kⱼ in Eⱼ. The images of these complements under the
uⱼ map isomorphically onto independent summands of N/Z, and
together span N/Z. Indeed if a sum of their images lies in Z,
apply radical elements dual to the independent ηⱼ. Each individual
yⱼ-value must vanish. Spanning follows from surjectivity of f.
Thus N as a vector space is Z⊕⊕Ỹⱼ with Ỹⱼ identified with Yⱼ
on its chosen complement, and r at the j-th summand acts by
ηⱼ(r) times the inclusion of Yⱼ in Z.

A brick cannot have both Yⱼ and Dⱼ nonzero for the same j. Any
nonzero linear map Yⱼ→Dⱼ gives an endomorphism of N sending Ỹⱼ
into Dⱼ and vanishing on Z and all other complements. It is R-linear
because both JN and its own image lie in Z. On Eⱼ use the
corresponding map from its complement into Kⱼ and use zero on
all other sources. This is a nonzero nonscalar endomorphism of f.

Hence each occurring j supplies exactly one subspace Cⱼ of Z:
either Yⱼ, in which case the generators give its separate lift
Ỹⱼ, or Dⱼ, in which case the generators land in Z. The Cⱼ span Z
since f is onto. For each fixed choice of these alternatives the
isomorphism class is determined by the labeled subspaces Cⱼ⊆Z.
In fact any simultaneous isomorphism of these subspaces extends
to N on each lifted summand and to its source by the generator
identifications above. Every endomorphism of the subspace diagram
extends in the same way. Thus a brick entails scalar stabilizer
for a configuration of at most three inclusions into Z.

Put cⱼ=dim Cⱼ and z=dim Z. The kernel dimension in the simultaneous
map equations gives

    1 ≥ z² + Σ cⱼ² − zΣ cⱼ
      = Σ (cⱼ−z/2)² + (1−s/4)z²,

where s≤3 counts the included subspaces. This positive integral
form bounds all dimensions and equals one on every nonzero brick
diagram. The base-change orbit then has the full dimension of
the affine matrix space of the inclusions. There is at most one
open orbit, hence at most one brick diagram for each dimension
tuple. There are finitely many alternatives and tuples. This
proves finiteness and completes the test.

For the algebra-level consequence take all ordinary simples of
the semisimple B as the corner semibrick. Every nonsimple brick
is cogenerated or generated at the complementary idempotent.
An infinite subfamily in either orientation gives a stable family
by the test and its dual, since J²=0 on the entire local quotient.
