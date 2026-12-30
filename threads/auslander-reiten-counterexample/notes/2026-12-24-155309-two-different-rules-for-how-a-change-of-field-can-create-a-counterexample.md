# Two different rules for how a change of field can create a counterexample

Date: 2026-12-24T15:53:09+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Fix a finite-dimensional algebra A over a field k. For each
extension L/k ask whether the conjecture in question fails
for some finite left module over A_L=L⊗ₖ A. The role of
self-extensions in this question is striking.

* For Auslander–Reiten the set of extensions giving failure
  is a union of root conditions for **separable polynomials**.
  In particular adding algebraically independent elements to
  an algebraically closed field cannot change the answer.
* For Strong Nakayama the set of extensions giving failure
  depends only on a **threshold for transcendence degree**.
  Algebraic extensions cannot change the answer.

We prove both rules and realize any single separable
polynomial condition, or any finite union, as an actual
Auslander–Reiten test over every k. This includes Tachikawa II
over symmetric algebras. A separate construction realizes all
transcendence degree thresholds over the prime field.

## 1. A descent argument using just linear equations

Use rigidity to mean Ext¹(M,M)=0. Over an algebraically
closed field k every rigid A_L-module N comes from k, up
to isomorphism, for any extension L/k. We recall a proof
to explain the role of rigidity.

Take a finitely generated k-subalgebra U of L supporting
the finite action matrices. We may invert finitely many
nonzero elements of U so that at every specialization they
still give a rigid module. Indeed for a pair X,Y the
complex computing Hom and Ext¹ has three terms

    Homₖ(X,Y) → Homₖ(A⊗X,Y) → Homₖ(A⊗A⊗X,Y),

where the notation at a specialization uses its field.
The middle kernel consists of derivations in rectangular
blocks, the image of changes of splitting, by writing
an extension as an upper triangular action. These maps
are matrices over U for the given family. For the self-pair
invert nonzero minors of the ranks at L in the two arrows.
The sum of these ranks is the middle dimension, so remains
so by the complex identity.

Take a k-point of the resulting nonzero finite type algebra
by the weak Nullstellensatz, and denote the module there
by N₀. Now take the same complex with **fixed** source
N₀, varying target N. At this point the complex is exact
in the middle. After another localization around it the
kernel on the left commutes with specialization. Indeed
again invert the two minors at that point. The image of
the first differential is a direct summand, by pivoting
on its minor and using the second one to force the
remaining block to vanish. Thus the identity of N₀ lifts
to an intertwining matrix. Its determinant is nonzero at
the point, so it gives the required isomorphism over L.
This proof does not require a classification of the rigid
orbits.

Consequently over arbitrary k a rigid module over an
algebraically closed extension comes from a finite algebraic
extension of k. Apply the result with the algebraic closure
of k inside the given field and keep the finitely many
entries of a model. Extension of fields preserves and
reflects projectivity, by the linear splitting equations
for a free surjection. It also commutes with Ext in every
fixed degree by finite-term resolutions.

## 2. Auslander–Reiten detects finite separable subextensions

A witness here is a nonprojective M with

    Extⁱ(M,M⊕regular)=0                         (i>0).                 (1)

**Theorem.** Failure over L occurs if and only if there
exists a finite separable E/k with a k-embedding E→L such
that failure occurs over E. In fact one can descend a
given witness up to a positive direct sum after passing
to an algebraic closure. Thus the answer for A_L depends
only on the elements of L separably algebraic over k.

Only descent needs proof. Take an algebraic closure Ω of
L and a witness N over L. By §1, applied to N_Ω, there
is a finite normal extension F of k in Ω and a model
M over A_F isomorphic to it over Ω. We allow inseparability
in F/k. Let F_s be its maximal separable part, a finite
Galois extension, and put

    H=image(Aut(Ω/L)→Gal(F_s/k)),              E=F_s^H.

Then E⊆L. Indeed every element of F_s fixed by Aut(Ω/L)
is separable over L and fixed by all its conjugations,
so has degree one over L. Every E-embedding F→Ω agrees
on F_s with an element of H, hence on F with an element
of Aut(Ω/L) by pure inseparability of F/F_s. Consequently
all these conjugates of M over Ω are isomorphic to N_Ω.

Restrict M from F to E. Over Ω the resulting module is
filtered by the conjugates just described. To see the
filtration take a composition series of the commutative
Artinian algebra Ω⊗_E F and tensor it over F with M.
All factors are copies of N_Ω, so the filtration splits
by rigidity. Thus after extension to Ω we have a positive
sum of N_Ω. The two tests (1) and nonprojectivity descend
to E by §1. This proves the theorem.

By the primitive element theorem each such E gives the
condition that a certain irreducible separable polynomial
over k have a root in L. One can use **countably** many
conditions even when k is uncountable. Descend the table
of A first to the subfield generated by its finitely many
coefficients over the prime field, keeping identity and
structure constants. Apply the theorem there. This field
is countable and its separable polynomials stay separable
on extension to k. No finiteness assertion for the union
is needed for the result.

The same argument applies to Tachikawa II over symmetric
algebras. More generally the proof descends rigid modules
with any conditions preserved and reflected by finite
positive sums and field extension. For a given (1) it
does not assert descent of dimension, endomorphism ring
or indecomposability. Over an algebraically closed base,
§1 gives descent in the original dimension as well.

## 3. Realizing root conditions

Let f be any nonconstant separable polynomial over k and
put F=k[t]/(f), a product of finite separable extensions.
Define the F-bimodule

    U=ker(F⊗ₖ F → F)

using multiplication. Make a three-vertex algebra C with
F on each vertex, with the indicated arrow bimodules

    0 ── F ──→ 1 ── U ──→ 2,              0 ── F ──→ 2.

Kill all products of two arrows. Impose two tests on
representations. The space at 1 must be zero, and the
direct arrow from 0 to 2 must act as an isomorphism.
These are types allowed in the [selection theorem](../../representation-at-infinity/notes/2026-12-24-152915-selecting-the-category-of-exceptions-by-an-enumerable-list-of-maps.md#1-statements),
using a projective at 1 and a fixed map between right
projectives. Write T(V) for a surviving module, with V
at vertices 0,2 and the direct map the identity. Use
this notation over any extension L with F,U also extended.

The algebra has global dimension at most two. For
surviving modules the only groups are

    Hom(T(V),T(W)) ≃ Hom_F(V,W),
    Ext²(T(V),T(W)) ≃ Hom_F(U⊗_F V,W).                                 (2)

Indeed the projective over vertex 0 induced by V surjects
onto T(V) with kernel V supported at 1. Resolving that
kernel uses the projective induced by V at 1, then the
projective induced by U⊗_F V at 2. All inductions here
are projective by semisimplicity of F. The same radical
calculation at each vertex proves the global dimension
bound. The extension degrees in (2) are ambient ones.

Over L write F_L=∏ F_j with field factors of degrees d_j
and identities e_j. For j≠h the space e_j U_L e_h is
F_j⊗_L F_h and is nonzero. For j=h the left F_j-dimension
is d_j−1. Consequently

* If f has a root in L, one factor is L and T(L)
  on that factor is an exceptional brick.
* If f has no root in L, the second line of (2) is
  nonzero for **every pair** of nonzero V,W.

In the latter case every nonzero bounded object X with
surviving cohomologies has a positive self-map. For l,u
its extreme nonzero cohomology degrees,

    Hom(X,X[u−l+2]) ≃ Ext²(H^l X,H^u X) ≠ 0,

by [the extreme-degree calculation](../../representation-at-infinity/notes/2026-12-24-153416-one-hundred-possibilities-for-left-and-right-homological-vanishing.md#1-three-small-inputs).
This map still lifts for every functional in the symmetric
construction, since its obstruction is dual to maps in
degree −(u−l+2)−2, below l−u.

Apply both outputs B,R of the selection theorem, with
no extra shifts. We obtain connected algebras such that

    ARC fails for B_L       ⇔       f has a root in L
                             ⇔       Tachikawa II fails for R_L.       (3)

Indeed in the first case inflate T(L). In the second
the positive maps exclude every possible witness on
both sides of (3), using the exponential estimate outside
a=0 over R. The tables can be chosen over k once for all L.
The semisimple quotient of C is separable, so all radical
quotients and tests in the construction extend as required,
using the same prime-field choice of the isolated simple
as in [the prescription theorem](../../representation-at-infinity/notes/2026-12-24-144126-prescribing-the-category-of-modules-of-infinite-grade.md#2-the-triangular-algebra).
The row DA connects all blocks over every extension.
A finite union of root conditions uses the squarefree
product of their distinct irreducible factors.

Always B_L fails Strong Nakayama, since T(F_L) survives.
It satisfies Generalized Nakayama since no nonzero T(V)
is simple. GARC fails for both outputs even in the absence
of a root, since (2) is bounded. For example f=t²+1 over
the reals gives a connected symmetric algebra satisfying
Tachikawa II on real modules whose complexification fails
it. No choice of a complex witness in this example can
be descended to a real witness. The nonzero off-diagonal
terms of U explain why summing conjugates does not work.

## 4. Strong Nakayama detects transcendence degree

For any A/k the following three properties of A_L each
have their own threshold d∈{0,1,…,∞}. With ∞ denoting
failure of the property at every field, the property
holds exactly for trdegₖ L≥d when d is finite.

1. Existence of a nonzero module of infinite grade,
   i.e. failure of Strong Nakayama.
2. Existence of a nonzero bounded finite complex of
   infinite grade.
3. Failure of the left weakly Gorenstein condition.

Each property passes up by field extension. Each also
passes down by restriction of modules for any finite field
extension F/E. For the first two, if Q is a bounded-above
finite-term projective resolution over A_F, the restricted
terms are projective over A_E and one has a natural
isomorphism on restriction

    Hom_{A_F}(Q,A_F) ≃ Hom_{A_E}(Q,A_E)

by composing with a nonzero E-linear form on F in the
coefficient, since its multiplication pairing on F is
nondegenerate. This works for inseparable extensions.
For the third property, take a module with zero positive
regular Ext which is not Gorenstein-projective. Its regular
dual restricts by the displayed rule, and the same applies
on the other side. Under these identifications the bidual
evaluation restricts to the bidual evaluation, by using
the same linear form. Thus the two Ext tests and biduality
in [the criterion for Gorenstein-projectivity](../../representation-at-infinity/notes/2026-12-24-154357-the-smallest-counterexample-can-count-every-output-of-a-program.md#3-exact-decision-complexity-and-absence-of-a-size-bound)
are preserved and reflected. This also explains ascent
for the third property.

Every witness is defined over a finitely generated field
inside L, by the finitely many matrix entries, and retains
its properties there by faithful extension. This applies
to complexes using the action and differential matrices.
Take a transcendence basis of that field over k and
restrict across the remaining finite extension. We obtain
a witness over k(t₁,…,t_d) for finite d. Conversely any L
of transcendence degree at least d admits this field.
Taking the least possible d proves the assertion. In
particular the answer at fixed A is unchanged under all
algebraic extensions. Also if k already has infinite
transcendence degree over its prime field then none of
the three answers can change at all. Apply the same
argument over a finitely generated field of definition
of the multiplication table.

For (1) of §2 we had to ensure that the various conjugates
can coexist without introducing mutual extensions. The
regular-dual test here is linear in the one object and
has no such requirement.
