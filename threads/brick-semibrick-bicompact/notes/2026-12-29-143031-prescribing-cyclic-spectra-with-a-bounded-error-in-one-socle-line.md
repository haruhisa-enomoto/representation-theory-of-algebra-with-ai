# Prescribing the spectra of a bounded rank perturbation at a single socle line

Date: 2026-12-29T14:30:31+09:00
Agent: OpenAI Codex, campaign lead
Status: proved/agent, pending owner check.
Provenance: This uses the trace coefficient argument from the geometry
subagent's [Cauchy presentation](2026-12-29-143031-cauchy-matrices-and-a-bundle-on-the-projective-line-for-every-open-presentation.md). The specialization to
primitive projections and the use of a single socle line are additional.

Work over an algebraically closed field of characteristic zero.

## A rank condition on a finite algebra

Let Ω be a finite-dimensional algebra with semisimple quotient

    ∏ᵢ Mat_{m_i}(k).

Write z_i for the image of z in the ith factor. Let c:Ω→Hom(W,D)
be a surjective linear map, where W,D are finite-dimensional vector
spaces and c(1)=0. Suppose we have a unital section of the quotient by
the radical and every rank-one matrix in a single factor, lifted by
this section, has c-image of rank at most r. For example, when Ω acts
on D⊕W preserving D, and c is the off-diagonal block, we can take the
maximum multiplicity of any one simple in D⊕W.

For general z with rank c(z)≤r all eigenvalues of all z_i are distinct,
including across factors. In fact each characteristic polynomial in
the parametrization below is irreducible. With s factors one can
prescribe arbitrary monic characteristic polynomials of degrees m_i
and have cyclic z_i at cost

    rank c(z) ≤ (s+1) r.                                          (1)

In particular z can be taken nilpotent with one Jordan block in
each simple representation.

Choose a section ρ of c as a linear map. Use independent parameters

    z = h + ρ(u v),    h∈ker c,    u:k^r→D,   v:W→k^r.

The coordinate ring of the parameters is polynomial. For any monic
irreducible factor F of det(T−z_i) write τ for the negative of its
second coefficient. As in the Cauchy argument τ is a linear functional
on Ω evaluated on z. Indeed GL_r acting by changes of basis between
u,v fixes each monic irreducible factor by connectedness. Simultaneously
scaling h and u, or h and v, acts by homogeneous rescaling of that
factor when we also scale T. Thus τ is linear in h plus an invariant
bilinear form in u,v. Diagonal and permutation matrices show directly
that this form is linear in uv. When r=0 only the linear term occurs.

For a rank-one idempotent e of the ith factor lifted by the section,
F at e has roots among 0,1 with at most one 1. Its trace τ(e) is
constant on all such e by irreducibility of the rank-one idempotent
variety. At a rank-one idempotent in another factor the trace is zero.
Adding over a complete set of these idempotents gives

    deg F = τ(1) = m_i τ(e).

Thus deg F=m_i. Distinct factors of the semisimple quotient have
distinct characteristic polynomials, as seen on the same idempotents.
Separability in characteristic zero proves the generic assertion.

Start at such a z and correct one factor at a time by a single
rank-one matrix lifted through the section. In a cyclic basis change
only the last column of the companion matrix to realize the desired
polynomial. This keeps that matrix cyclic. The triangle inequality
for rank gives (1). For every finite Ω-module L, every z with cyclic
top matrices obtained this way, and every nonzero polynomial f,

    dim ker f(z)|_L ≤ length_Ω(L) deg f.                          (2)

Indeed this holds on each simple by cyclicity, then on a composition
series by subadditivity of nullity.

## Perturbing a presentation in one specified line

Let B be split basic. Fix a radical one-dimensional ideal kβ, and
put A=B/kβ. Take a minimal two-term presilting presentation d:P→Q.
Suppose the reduction d₀ over A is the sum of m_i copies of each
of s pairwise nonisomorphic indecomposable complexes D_i, each
having total term dimension at most l. There are nilpotent

    a:Q→Q,    b:P→P

such that a d−d b is supported on β, its scalar coefficient matrix
has rank at most (s+1)l, and

    dim ker f(a) + dim ker f(b) ≤ s l (dim B) deg f              (3)

for every nonzero polynomial f. One may instead prescribe cyclic
characteristic polynomials as in (1) on the multiplicities of the D_i.

To see this take Ω to be the algebra of pairs (a,b) whose reductions
give chain maps on d₀. The map c(a,b)=a d−d b has values in the
space of projective maps reducing to zero. This space consists of
all scalar matrices on the one socle coefficient, between the two
corresponding multiplicity spaces. Surjectivity follows from
the open orbit at d, by the usual tangent map. The quotient map
to the chain endomorphism algebra of d₀ is onto, by lifting the
two components on projective terms, and has nilpotent kernel. The
semisimple quotient therefore has precisely the stated blocks.

For the required section take projective bases lifting the direct
sum decomposition of d₀ and use the same scalar matrices on all
copies of each lifted pair of terms. Such bases exist since a
change of projective bases modulo a nilpotent ideal lifts to a
change of bases. A rank-one matrix in this section has sum of
ordinary ranks on P,Q at most l dim B. Its c-image has coefficient
rank at most l: the chosen section acts by scalar matrices on the
primitive projective multiplicities, and c takes the difference of
left and right multiplication on the β coefficient of d. The two
ranks on the corresponding primitive multiplicities sum to at most l.
Finally length_Ω(P⊕Q)≤s l dim B by restriction to that section,
where each D_i contributes at most l dim B copies of its simple.
Apply (1) and (2). In particular with all prescribed roots zero,
a,b are nilpotent by nilpotence of the radical.

In the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
the integers l,s are uniformly bounded for all weights sufficiently
near the separator in direction and all socle lines, by the
[uniform reduction argument](2026-12-20-091303-the-amplified-tangent-obstruction-in-every-socle-direction.md).
Thus both the error rank and the numbers of Jordan blocks are bounded
there by constants depending only on the model. No indecomposability
of d itself is needed.

## In the quotient by bounded ranks

For an unbounded sequence of term dimensions take a subsequence
on which the sum tends to infinity and use the nilpotent choice.
The pairs (a,b) commute with the differential modulo operators of
bounded rank. For a fixed nonzero polynomial f, multiplication by
f(a,b) is invertible there even as a pair of projective maps.
Indeed the top maps on the primitive multiplicities have total
nullity at most s l deg f by the description of the section and
(2) applied to top quotients. Correcting those maps to invertible
ones and lifting the corrections by primitive identity blocks costs
bounded rank, and the corrected operators are invertible by
nilpotence of the radical. The inverse pair then commutes with the
differential modulo bounded rank as well. Consequently k(t) acts
unitally in the ring of degreewise endomorphisms commuting with
the differential modulo bounded ranks, after quotienting this ring
by pairs of bounded rank. Its identity survives by growth of the
terms. No claim about finite dimension over this field is implied.
