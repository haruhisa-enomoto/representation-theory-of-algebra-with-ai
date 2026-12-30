# Separating all stable determinants on the original terms of a sincere face

Date: 2026-12-29T17:51:43+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner review. No independent audit.

Let B be basic and finite dimensional over an algebraically closed field.
Assume the equal-class test for bricks, meaning that two nonisomorphic
bricks of the same dimension vector cannot be Hom-orthogonal in both
directions. In particular this applies to E-finite algebras. We also
give a version using the test only in a lower torsion interval.

Let P be a two-term presilting complex of projectives in degrees −1,0,
with minimal terms and sincere signed class g. Thus every ordinary
projective type occurs, in just one of the two degrees. Let W be the
g-semistable category, with simple types Y. The stable determinants

    p ↦ det Hom_B(p,Y),           p∈Hom_B(P⁻¹,P⁰)

are irreducible and pairwise nonassociate, with no amplification.
They are all the irreducible factors occurring in nonzero polynomial
semi-invariants of the action by changes of bases on the two terms.
This strengthens the [high-multiple statement on faces](2026-12-07-040347-presilting-presentation-discriminants.md)
under the indicated hypothesis.

In fact for each Y there is a differential p between the given terms
such that Hom_B(p,Y) has kernel and cokernel of dimension one, and
Hom_B(p,Y′) is invertible at every other W-simple Y′. We produce
p as a quotient by a map from a single summand of a completion of P.

## The middle for each summand

Use the two standard torsion classes L,V at g with L the strict
positive class on all nonzero quotients, V the weak positive class.
Write

    H_L=L^⊥[1]∗L,        H_V=V^⊥[1]∗V.

Use the usual two-term completion, heart, and silting reduction
descriptions, as in the [middle calculation for a ray](2026-11-28-190530-almost-split-sequences-and-the-two-bricks-of-a-silting-ray.md).
In either heart the functor

    q=Hom(P_bas,−),

for P_bas a basic copy of P, is the Serre quotient by W[1] for
H_L and W for H_V. Its target is the same category of right modules
over the endomorphisms of P_bas in the homotopy category.
Specifically use the upper completion of P_bas for the heart H_V.
Write A for its basic endomorphism algebra with the opposite
multiplication so that H_V=mod A on the left, and e for the sum
of idempotents corresponding to P_bas. Thus q is restriction to
eAe. In either heart this quotient takes the simple types outside
its kernel bijectively to the simple eAe-modules.

For each primitive e_i in this sum, put

    U_i = Ae_i / Ae (rad eAe) e_i.

This is the left adjoint image of the simple eAe-module at i, and
has no quotient in W. It maps onto the simple at i in H_V with
kernel C_i∈W. For each W-subobject X⊆C_i use the quotient

    F(X)=U_i/X                in H_V.

It has no quotient in W either. Consequently it is also in H_L.
Indeed for an object of H_V, the maximal W-quotient of its
ordinary degree-zero cohomology is its final slope-zero factor,
and this quotient vanishes exactly when that cohomology is in L.
Thus the ordinary cohomologies of F(X) in degrees −1,0 are in
V^⊥ and L, respectively. If both were nonzero, their contributions
to the exact functor q in H_V, with degree minus one shifted up,
would both be nonzero. This is impossible because qF(X) is simple.
Hence F(X) is either an ordinary module or the shift by one of an
ordinary module.

For X,X′⊆C_i the Hom space F(X)→F(X′) is one-dimensional if
X⊆X′, zero otherwise. Indeed precomposition embeds it into
Hom(U_i,F(X′)), which by adjunction is spanned by the quotient map.
In particular the unshifted underlying modules are bricks. If
distinct X,X′ have equal ordinary class, the two quotients have
equal derived class, hence are in the same degree and give
Hom-orthogonal ordinary bricks of the same class. This is excluded.
Thus C_i has only finitely many actual subobjects in W. This
extends the [unit-object argument for one summand](2026-11-28-192401-submodules-of-the-semistable-middle-and-kronecker-families-in-degree-two.md)
to a face.

There is a useful localized version. Suppose the equal-class test
is available just in 𝒦={}^⊥N for a fixed finite module N, and

    g[Y₀]<−1                 for all 0≠Y₀⊆N.                      (1)

Use **basic** P in this version. Every ordinary F(X) is in 𝒦
since every nonzero quotient has positive weight. For a shifted
F(X)=H[1] the module H has g[H]=−1 by basicness and simplicity of
qF(X). Its nonzero subobjects have strictly negative weight, so
every nonzero quotient has weight at least −1. This puts H in
𝒦 as well. The same proof therefore gives finiteness of the
subobjects. This applies in the [minimum model](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md)
at all sufficiently late primitive rays tending projectively to a
strict separator. Once proved for the basic complex, the separating
differential below works with any extra multiplicities by adding
the original differential on the extra copies.

## One summand and one nilpotent endomorphism

Fix a simple Y of W. Write f for the corresponding primitive
idempotent of A, and R for the associated summand in the upper
completion. Put D=fAf, a local algebra. For every i the D-module
fC_i has only finitely many submodules. Indeed each lifts to the
W-subobject of C_i generated over A by that submodule. Each fC_i
is therefore uniserial, allowing also the zero module. If a radical
layer had length at least two there would be infinitely many
intermediate submodules, and one-dimensional layers imply the
claim by Nakayama's lemma.

Choose x∈rad D acting by one nilpotent Jordan block on every
nonzero fC_i. In fact it is enough to induce nonzero maps on
each pair of consecutive nonzero radical layers, finitely many
open conditions, each nonempty by definition of a radical layer.
Now

    fC_i=fU_i=fAe_i / fAe (rad eAe) e_i.

Choose u_i∈fAe_i lifting a cyclic vector for x, using zero if
this quotient vanishes. With u=Σu_i we obtain

    fAe = k[x] u eAe,           fAe = u eAe + x fAe.                (2)

The first equality follows by Nakayama on the right over eAe.
In particular every A-module M generated by eM satisfies

    fM = u(eM) + x(fM).                                            (3)

This calculation gives a map of two-term complexes

    (u,x): R → P_bas ⊕ R                                         (4)

which is a split monomorphism on each of the two projective terms.
Here we lift u,x from the homotopy category to chain maps, using
the convention on multiplication in A. To see the assertion take
any ordinary B-simple S. If g[S]>0 use M=S in H_V, and if g[S]<0
use M=S[1] in H_V. In both cases M has no maps to W, by strict
positivity in the first case and degrees in the second. It is
therefore generated by eM. Equation (3) says precisely that
applying Hom(−,M) to (4) gives a surjection. By minimality these
tests compute Hom into S separately on each of the two terms.
Surjectivity for all ordinary simples means injectivity on tops
of each term, which for finite projectives gives split injectivity.

## The quotient and the divisors

Take the degreewise cokernel of (4). Its terms are isomorphic to
those of P_bas by cancellation. Its differential p is minimal since
it is a quotient of a radical differential by split maps of terms.
For a W-simple Y′, the derived Hom from P_bas into Y′ vanishes
in all degrees. From R it vanishes outside degree zero, with
degree-zero space k exactly for Y′=Y and zero otherwise. The map x
on this one-dimensional space is zero. The exact triangle of (4)
therefore gives the asserted kernel and cokernel for Hom(p,Y′).
Add the extra copies of summands of P if necessary.

For completeness, each determinant is nonzero at P and is a
semi-invariant. Each irreducible factor is a semi-invariant since
the acting group is connected. Distinct irreducible polynomial
semi-invariants, taken up to scalars, have linearly independent
characters over the rationals: an integral relation gives a
rational invariant on the open orbit, hence a constant, and
one applies unique factorization. The space of such characters
has dimension at most n−r where n is the number of projective
types and r the number of summand types in P. Indeed a character
on the term groups is given by integral determinant exponents
on the multiplicity spaces, with one exponent per vertex by
sincerity and disjointness. It vanishes on the simultaneous
scalings of each indecomposable summand, giving r independent
conditions by independence of the signed classes.

There are n−r simples in W. The differential p constructed for Y
exhibits a prime factor of its determinant absent from every other
simple's determinant. This exhausts the possible prime factors
and shows each determinant is the power of a single prime. The
character of that determinant has exponents up to signs equal to
the ordinary dimension vector of Y. This vector is primitive since
it pairs to one with the signed projective class of R. Thus the
exponent is one.

In particular one has the unamplified estimate

    Σ_{Y simple in W} Σ_{i:g_i>0} g_i dim e_i Y
        ≤ dim Hom_B(P⁻¹,P⁰),

where e_i in this last formula denotes the ordinary B-vertex.
Indeed the product of these distinct determinants divides every
maximal minor of the linear-entry orbit derivative, one of which
is nonzero by presilting. The estimate bounds the sum of the
ordinary lengths of the stable bricks linearly in the size of g
on any closed subslice of an open projective orthant. It does not
bound that size.
