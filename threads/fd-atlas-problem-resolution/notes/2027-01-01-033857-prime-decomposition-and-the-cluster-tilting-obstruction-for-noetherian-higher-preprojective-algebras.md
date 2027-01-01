# Prime decomposition for noetherian generalized AS regular algebras

Date: 2027-01-01T03:38:58+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Prior theorem and conventions (added by /root)

The prime decomposition statement is already in
[Silu Liu, *Prime decomposition of generalized Artin–Schelter regular algebras*](https://hexagonmath.org/2612.05309v1),
hexagon:2612.05309v1, published 2026-12-21, mixed authorship and
full human understanding declared. See `main.tex` lines 336–341,
363–375 and the corollary at 602–604. This source was located after
the subagent returned the following argument. The latter is kept
as a separately obtained proof (proved/agent). We claim no priority
for the prime decomposition theorem. The application to approximation
below is also proved/agent.

For the comparison, Liu assumes an arbitrary field and two-sided
noetherianity. The invertible graded bimodule condition on Ext of
the graded semisimple quotient agrees with the graded-simple
formulation by [Reyes–Rogalski](https://arxiv.org/abs/1807.10249v2),
lines 2568–2583, (a) and (d′). For the ordinary global and injective
dimensions in Liu's definition, here is the comparison in the
noetherian case.

If graded global dimension is N, filter any finitely generated
ungraded module by the degree filtration from a finite set of
generators. Resolve by finite filtered free modules by lifting
homogeneous generators of successive associated graded kernels.
Those sets are finite by noetherianity, and the lifts are strict
surjections by descending the filtration degree. Thus the
associated graded resolution is exact. Its Nth syzygy is a
finitely generated graded projective and so is a sum of shifts
of eA for primitive idempotents e in degree zero. This follows
by taking the graded projective cover modulo the graded radical,
splitting and applying graded Nakayama. Lift each generator of
this sum to the filtered syzygy, multiplying its lift by e. The
resulting filtered map is an isomorphism since its associated
graded is and the filtrations are bounded below and exhaustive.
So the ordinary projective dimension is at most N. This for
cyclic modules bounds the global dimension by Baer's criterion
and dimension shifting. The opposite argument is identical.
Nonzero top Ext of the graded simples into A, which agrees with
ordinary Ext on forgetting degrees by finite generation of the
resolution terms, forces injective and global dimensions N.

## Argument of the constructing subagent

Take an arbitrary field k. All gradings on algebras here are by
nonnegative integers, with finite-dimensional graded pieces.
Noetherian means left and right noetherian.

**Theorem.** A noetherian generalized Artin–Schelter regular
algebra A is a finite direct product of prime rings, with
homogeneous product factors. In particular every nonzero
indecomposable such algebra is prime.

As in the prior theorem, this gives the noetherian case of the expectation for
indecomposable graded twisted Calabi–Yau algebras in
[Reyes–Rogalski](https://arxiv.org/abs/2407.13119v1)
(koszul-domain-v1.tex lines 324–326). It also shows that
noetherian higher preprojective algebras of indecomposable
n-representation infinite algebras are prime, over any field.
Applications to cluster tilting follow at the end.

The semiprimeness argument and the use of generic flat dimension
are adapted from [Chen–Liu](https://arxiv.org/abs/2612.03454v2)
(main.tex lines 275–296, 373–430). They prove the domain property
when A₀=k, credit Antigravity for their result and Xu-Yang Chen
for the flat dimension lemma. We extend the generic argument to
arbitrary A₀ using a balanced dualizing complex and the lowest
term in a spectral sequence. The additional step from semiprime
to product of primes uses a second application in degree one,
to the ideal built from the annihilators of the minimal primes.

## Conventions and duality

We use the definition of generalized AS regularity in
[Reyes–Rogalski](https://arxiv.org/abs/1807.10249v2)
(twistedcyareasregular-arxiv-v2.tex lines 2568–2583,
2674–2695, 2921–2932). There is a finite graded global
dimension N and RHom into A followed by [N] induces a
bijection on the isomorphism classes of graded simples from
one side to the other. The graded twisted Calabi–Yau condition
implies this condition.

Through the proof of the theorem modules are right modules,
and Ext includes all internal degrees. For finitely generated
graded modules over our noetherian algebra these Ext groups
agree after forgetting grading with ordinary Ext, by taking
graded resolutions with finitely generated terms. In ungraded
arguments we will use that the ordinary global dimensions are
finite. Indeed for any ungraded right A-module M put
L=M[t,t⁻¹], graded by the powers of t, with

    (m tⁱ) aⱼ = (m aⱼ) tⁱ⁺ʲ           for aⱼ ∈ Aⱼ.

Forgetting grading gives an exact sequence
0 → L → L → M → 0 with maps t−1 and evaluation at 1.
Thus pd M≤N+1, and similarly on the left.

By [Li–Wu](https://arxiv.org/abs/2508.06068v1)
(Arxiv.tex lines 519–536, 586–593, 788–797, 1806–1817),
A has a balanced dualizing complex U[N] with U an invertible
graded bimodule. Indeed the noetherian hypothesis gives
Ext-finiteness, the simple-module dualities force graded
injective dimension N on both sides, and the semisimple-module
form of generalized AS regularity gives their AS-Gorenstein
condition. Write Γᵣ and Γₗ for graded torsion on the right and
left and D for graded k-duality. Local duality on each side
uses this same balanced dualizing complex.

Let p be a homogeneous prime ideal and P=A/p. Put

    Eᵢ = Extⁱ_A(P,U).

These are graded P-bimodules, finitely generated on each side.
Here the right P-action is by precomposition on P. We give
the justification for the other side. By local duality,

    Eᵢ ≅ D R^(N−i)Γᵣ(P)

as graded bimodules. The Eᵢ are finitely generated as left
A-modules by a finite projective resolution of P over A.
It follows that all RʲΓᵣ(P) are bounded above in internal degree.
The same holds for RʲΓₗ(P) by the reverse argument. Each of
these local cohomology modules is therefore torsion also on
the opposite side. Graded torsion modules are acyclic for the
corresponding Γ since their graded injective hulls are torsion
(Li–Wu lines 888–904), and one can continue with the quotient.

For clarity, the two local cohomologies agree here as graded
bimodules. Use the double Ext calculation for the bimodule

    (A/A_{≥l}) ⊗ₖ (A/A_{≥m})

into P, taking first the left and then the right Ext, or in
the opposite order. The calculation uses the tensor of bounded
resolutions by finite graded projectives on the two respective
sides. Take the filtered colimit in l,m. The resulting two
spectral sequences have second pages

    RᵃΓₗ(RᵇΓᵣ(P))       and       RᵃΓᵣ(RᵇΓₗ(P)).

Indeed the tails are cofinal with powers of the graded Jacobson
radical, by finite generation of A, nonnegative grading and
nilpotence of rad A₀. Filtered colimits are exact and the
finite resolutions allow Ext in one variable to commute with
the other colimit. All maps are natural, by comparison maps
of projective resolutions. The two remaining A-actions are by
precomposition with the unused actions on the quotients.
Both sequences collapse to the line a=0 by torsion acyclicity.
Consequently

    Eᵢ ≅ D R^(N−i)Γₗ(P) ≅ Extⁱ_{Aᵒᵖ}(P,U)

as graded bimodules. This proves the assertion on the left
P-action and right finite generation.


## Localizing and detecting flat dimension

Let Q be the classical quotient of P, simple artinian by
Goldie's theorem. The P-bimodules Eᵢ are evenly localizable,
so that both arrows

    Eᵢ ⊗_P Q → Q ⊗_P Eᵢ ⊗_P Q ← Q ⊗_P Eᵢ

are isomorphisms. We use
[Yekutieli–Zhang](https://arxiv.org/abs/math/0412013v2),
arxiv-source.tex lines 1335–1346, 2024–2060, 2086–2096,
the lemma labeled xxlem6.3(c). Here is the filtration check
to handle arbitrary P₀. Put F₀P=k and FⱼP=P_{≤j} for j≥1.
The associated graded ring is the extension of

    C = k ⊕ P_{>0}

by the finite-dimensional ideal P₀/k placed in degree one
and killed by positive degrees. The algebra C is noetherian.
Indeed for any right ideal H of C, write HP=∑hⱼP for finitely
many hⱼ∈H. Then ∑hⱼC⊂H has finite codimension in HP, proving
finite generation of H. The left argument is identical.
Thus P has a noetherian connected filtration. Filtering Eᵢ
by degree, shifted to start at zero, gives a filtered finite
bimodule. Its associated graded is finite on each side over
C, as C has finite codimension in P as a vector space
and Eᵢ was graded finite on both sides over P.
This proves the localization assertion.

Set Dᵢ=Eᵢ⊗_P Q and suppose that at least one Dᵢ is nonzero.
Write d=min{i | Dᵢ≠0}. Then

    fd_A( Q ) ≤ d,                                        (1)

where the flat dimension is that of Q as a left A-module.
Moreover for any finitely generated right A-module M we have

    Tor_d^A(M,Q)=0   ⇔   Hom_A(P,M⊗_A U) ⊗_P Q=0.             (2)

To see this, use the spectral sequence with indices (−s,t)

    Tor_s^A(M,Dₜ)   ⇒   Ext^(t−s)_A(P,M⊗_A U) ⊗_P Q.

Indeed M is perfect. Tensoring a finite projective resolution
of M with RHom_A(P,U) computes RHom_A(P,M⊗_A U) by evaluation,
since U is projective on the left. For compatibility with the
right P-action one may resolve P by its right bar resolution
carrying the left P-action. Evaluation is termwise valid for
finitely generated projectives resolving M. Localization on
the right over P is exact and yields the displayed sequence
by taking the Hom cohomology first.

By even localization each nonzero Dₜ, as a left A-module, is
the restriction of a nonzero left Q-module. It has the same
Tor vanishing pattern as Q since Q is simple artinian.
Put h equal to the flat dimension on the left of Q over A,
finite by the global dimension bound. There is a finitely
generated right module M with Tor_h^A(M,Q)≠0, by the flat
dimension criterion and filtered colimits. The term (−h,d)
for this M is nonzero and survives, since differentials from
it would decrease t and differentials to it would have to
start further left. Its total degree cannot be negative,
proving (1). Now in total degree zero the only possible
term is (−d,d), which survives for every M by the same
argument. This proves (2).

## Semiprimeness

We recall the prime choice in Chen–Liu. If V is a nonzero
graded bimodule finitely generated on the left, there is a
homogeneous prime p⊇annᵣ V such that, with P,Q as above,

    Hom_A(P,V) ⊗_P Q ≠ 0.                                      (3)

Choose a nonzero graded subbimodule W of V with p=annᵣ W
maximal. If graded ideals I,H satisfy IH⊂p with I⊄p, then
0≠WI has right annihilator containing H and p, so H⊂p.
Graded primeness implies ordinary primeness by passing to
highest-degree ideals in the quotient. For finite homogeneous
left generators wⱼ of W, the right P-map P→Wʳ given by
a↦(wⱼa)ⱼ is injective. Evaluation at 1 identifies Hom_A(P,V)
with the submodule annihilated on the right by p, containing W.
Right localization therefore gives (3).

If A is not semiprime, it has a nonzero square-zero ideal, so
also a homogeneous one V by taking highest-degree parts.
Apply (3) to V. Then V⊂p, and

    K = Hom_A(P,V) ⊂ Hom_A(P,A)

survives right localization. Since A is a summand of finitely
many copies of U as a right module, we get D₀≠0. Thus Q is
flat on the left over A by (1). Yet the inclusion K⊂V⊂A,
using evaluation at 1, induces the zero map

    0 ≠ K ⊗_A Q = K ⊗_P Q → Q,

because K⊂p. This contradiction proves semiprimeness.


## Separating the minimal primes

Let p₁,…,pᵣ be the distinct minimal primes of A, which are
homogeneous, finite in number and have intersection zero.
Indeed every proper graded ideal contains a finite product of
homogeneous prime ideals, by taking a maximal counterexample
and using the product of two strictly larger graded ideals
when it is not graded prime. Apply this to zero. Each ordinary
prime contains one of the factors, and their intersection
is a nilpotent ideal, hence zero.

Set

    Jᵢ = ⋂_{j≠i} pⱼ,                 J = ⊕ᵢ Jᵢ.

Each Jᵢ is nonzero and has nonzero image in A/pᵢ, by
incomparability and primeness. These ideals are mutually
orthogonal and their sum in A is direct since ⋂ pᵢ=0.
Projecting onto the prime quotients gives the left and
right annihilator identities

    ann Jᵢ = pᵢ,        ann pᵢ = Jᵢ,        ann J = 0.

It suffices to show J=A, since then A is the direct product
of the Jᵢ, each identified with A/pᵢ.

Assume B=A/J is nonzero and apply (3) with V=B. We obtain a
homogeneous prime p⊇J. As ann J=0, we have Hom_A(P,A)=0,
so Hom_A(P,U)=0 by right projectivity of U. Thus D₀=0.

We claim D₁≠0. For each i the projection πᵢ:J→Jᵢ⊂A defines
a class αᵢ in Ext¹_A(B,A) by the connecting homomorphism.
The right P-linear map

    Hom_A(P,B) → Ext¹_A(P,A)ʳ,           f ↦ (f*αᵢ)ᵢ

given by pullback is injective. To prove it, write f(1)=b+J.
The i-th pullback is represented by the map

    p → A,                  x ↦ πᵢ(bx).

If all the classes vanish, each of these maps extends to a
right module map A→A, given by left multiplication by cᵢ∈A.
Restricting to x∈Jⱼ⊂p for j≠i shows that cᵢ belongs to pⱼ,
so cᵢ∈Jᵢ. Restricting to x∈Jᵢ gives b−cᵢ∈pᵢ. Consequently

    b−∑ᵢ cᵢ ∈ ⋂ᵢ pᵢ = 0,

and f=0, as required. Now (3) and exactness of localization
give Ext¹_A(P,A)⊗_P Q≠0. Since U is a right progenerator,
D₁≠0 follows. We can thus apply (2) with d=1.

Each Mᵢ=A/Jᵢ embeds as a right module in a finite sum of
copies of A, by multiplying on the left by a finite set of
left generators for pᵢ and using annᵣ pᵢ=Jᵢ. Thus Mᵢ⊗_A U
embeds in a finite sum of copies of U, and

    Hom_A(P,Mᵢ⊗_A U)=0.

By (2), Tor₁^A(Mᵢ,Q)=0. This forces Jᵢ⊗_A Q→Q to be
injective, but the map is zero since Jᵢ⊂p. It follows
that J⊗_A Q=0, and therefore Tor₁^A(B,Q)=0. By (2) again,

    Hom_A(P,B⊗_A U) ⊗_P Q = 0.                                (4)

Finally J is preserved by the ideal correspondence of U.
Indeed an invertible bimodule gives an automorphism σ of the
lattice of two-sided ideals by IU=Uσ(I), as is seen by
tensoring on the left with the inverse of U. The correspondence
preserves products, and hence permutes minimal primes. It
therefore fixes J. Thus JU=UJ and B⊗_A U is invertible as a
B-bimodule, with inverse given by reducing the inverse bimodule
modulo J. In particular B is a summand of finitely many copies
of B⊗_A U as a right module. Now (4) contradicts (3) for B.
This proves the theorem.

## Higher preprojective algebras

Let Λ be an n-representation infinite algebra over any field k
and Π=T_Λ Extⁿ_Λ(DΛ,Λ). Then **if Π is noetherian, it is a
product of prime rings, one for each indecomposable component
of Λ**.

Here are details to include fields where the semisimple quotient
of Λ need not be separable. Use left modules in this application.
By the calculation of the finite-dimensional dual in the final
section of the
[Goldie obstruction](2027-01-01-032554-a-transcendental-parameter-excludes-cluster-tilting-for-semiprime-goldie-higher-preprojective-algebras.md),
for every left Λ-simple Y in degree zero,

    Extⁱ_Π(Y,Π) = 0       for i≠n+1,
    Extⁿ⁺¹_Π(Y,Π) ≅ DY    in internal degree −1.

Indeed that calculation leaves RHom_Λ(Y,DΛ[−n]) in internal
degree −1, contributing in cohomological degree n+1, naturally
for the right Λ-action. Also Y is graded perfect over Π by
the same triangle

    Π ⊗ᴸ_Λ Π₁ ⊗ᴸ_Λ Y → Π ⊗ᴸ_Λ Y → Y →,

since Λ has finite global dimension. A finite minimal graded
projective resolution has nonzero Ext into Π in its last
degree, by reducing the dual final differential modulo the
graded radical. Thus pd Y=n+1. These Y give all graded
simples up to shift. By Reyes–Rogalski, 1807.10249v2 lines
1711–1722, the graded global dimension equals the projective
dimension of the graded semisimple quotient, hence equals n+1.
This proves generalized AS regularity and gives the product
decomposition. The higher preprojective construction commutes
with finite products. For each indecomposable Λ the homogeneous
decomposition is trivial, since degree zero would also split.

In particular, for n≥2 every n-representation infinite Λ over
an algebraically closed field of infinite transcendence degree
whose higher preprojective algebra is noetherian has **no**
n-cluster tilting subcategory of mod Λ, by the Goldie obstruction.
Over arbitrary fields it suffices instead that Π be
Auslander-regular. The same note gives the more precise
one-sided statements and the version over a proper algebraically
closed subfield.
