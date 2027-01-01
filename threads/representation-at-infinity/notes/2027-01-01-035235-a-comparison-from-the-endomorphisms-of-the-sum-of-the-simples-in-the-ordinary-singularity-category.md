# A comparison from the endomorphisms of the sum of the simples in the ordinary singularity category

Date: 2027-01-01T03:52:35+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. The result

Work over a field k and use finite-dimensional algebras. Write
T_A for the ordinary singularity category on right modules,
q for the quotient, J=rad A, S=A/J, U=qS. Assume

* U[−1] belongs to add U in T_A, and
* R=End_{T_A}(U) is the union of an increasing sequence of
  finite-dimensional separable unital k-subalgebras.

For example one may use a union of products of full matrix
algebras over k. The conditions are on ordinary morphisms.
They are also applicable when R is infinite-dimensional.
The first condition can equivalently be imposed on qJ since
the cover sequence gives U[−1]≅qJ.

**Theorem.** Let F:T_A→T_B be any k-linear triangle functor.
For every finite left B-module X choose the numbers

    v_i(X)=|H_i(F(U)⊗ᴸ_B X)|

using a fixed bounded representative of F(U), homological
indexing and k-dimension |−|. There is b≥0 independent of X
such that one can find a finite left A-module W with

    |S⊗_A Ω_A^n W| = v_{b+n}(X)                      (n≥0).            (1)

Here the syzygies are minimal. One can increase b at will.

If the image of F thickly generates, then there are C,h such
that W can be taken to satisfy

    |Ω_B^{n+h} X| ≤ C |Ω_A^n W|,       |Ω_A^n W| ≤ C |Ω_B^n X|       (n≥0).

In particular finiteness of the little left finitistic dimension
passes from A to B. For an equivalence the estimates hold in
both directions under just the hypotheses on A, by §8 below.

The argument constructs two consecutive differentials in the
ordinary category. The second is isomorphic to a translate of
the first. This allows the same fixed data to give the entire
resolution in (1). A finite-dimensional descent argument in §6
is needed for the isomorphism between the differentials.

The case U=0 is immediate since v_i vanishes uniformly for high i
and thick generation in that case implies T_B=0. We assume U≠0.

## 2. A minimal complex for the representable functor

We use the method of the
[pointwise finite criterion](2026-12-24-012600-what-pointwise-finite-homological-functors-remember.md),
including the variant for infinite-dimensional values needed here.
For Y in T_A there is a minimal cochain complex Q_Y of possibly
infinite projective left A-modules such that on Dᵇ(mod-A)

    Hom_{T_A}(Y,qM[j]) ≅ H^j(M⊗_A Q_Y).                               (2)

Every natural transformation of the degree-zero functors is
induced by a chain map, and every such lift of an isomorphism
is an isomorphism of minimal complexes. We provide details
since we will lift group actions through (2).

All the values on the left have at most countable k-dimension.
Indeed write a target as a shift of a module in T_A, using a
projective resolution truncated far enough. The maps to the
successive shifts of its syzygies have perfect cones. A right
fraction with this target, having denominator from the target
to Z with perfect cone K, can use one of those maps as
denominator. The map to the shifted syzygy factors through Z
in Dᵇ since Hom from K[−1] to that syzygy with the indicated
shift vanishes for sufficiently late syzygies, by boundedness
of K as a projective complex. The assertion now follows from
Hom-finiteness of Dᵇ and the countable list of denominators.

Apply k-duality D to the argument of the degree-zero functor
to get a contravariant cohomological functor L on Dᵇ(A-mod).
It is a sequential colimit of representables Hom(−,X_i).
Indeed pairs X,x∈L(X) form a filtered system. Use sums for
common successors and the triangle of a difference of two
arrows for coequalization, lifting the target element by
exactness. Similarly if f:T→X satisfies L(f)x=0, then X→cone f
kills f and allows a lift of x. Enumerate bases of the values
on all shifts of the left simples, and at stage i include the
first i elements and kill bases of the kernels from the current
representable on those simple shifts of absolute index ≤i.
These are finitely many kernels between finite-dimensional
sources and possibly infinite targets. The colimit agrees with L
on all such shifts, hence on the whole category by triangles.

On bounded below injective resolutions iX_j form the telescope
I, the cone of 1−shift on the sum of these resolutions.
Then Hom_K(T,I)=L(T) for a bounded complex T of finite modules.
Indeed maps out of T commute with sums, and 1−shift on the
corresponding direct sums of Hom groups is injective. For any
complex I' of injectives the maps

    Hom_K(I,I') → lim_j Hom_K(iX_j,I') = Nat(L,Hom_K(−,I'))

are surjective by the telescope triangle. The equality uses
Yoneda and Hom_K(iX_j,I')≅Hom_K(X_j,I'), since maps from a
bounded below acyclic complex to I' are null-homotopic, extending
the homotopy one step at a time by injectivity. In particular
the functors used here descend to bounded derived categories.

Split off the contractible disks of injectives to make I minimal.
One can do this by choosing in each socle a complement to the
cycles and taking its injective hull in the corresponding term.
The differential embeds the hull by essentiality and its image
is disjoint from the next such hull. The resulting disks split
off simultaneously, by choosing projections onto these images
killing the next hulls and using the differential for the other
components of the retraction. The minimal differential kills
socles. Thus a lift of an isomorphism of functors is an isomorphism
on socles, hence on injective terms.

Now take Q_Y=Hom_A(DA,I) on left modules, a complex of projectives
by the equivalence between sums of DA and sums of A and their
summands. The natural formula Hom_A(DM,I)≅M⊗_A Q_Y on modules,
extended to complexes, gives (2). Differentials are radical,
meaning their images lie in the radical of the next term, by
the equivalence or by testing with S. This proves all the
assertions for the constructed complexes, including the lifting
assertion whenever complexes
giving (2) are used which are isomorphic to direct summands
of finite sums of shifts of these minimal complexes. For those
summands use inclusions and projections before and after lifting.

## 3. Giving Q_U a strict right R-action

Put Q=Q_U. The algebra of chain endomorphisms maps onto the
natural endomorphisms in (2) by §2. Its kernel is nilpotent.
Indeed an element of the kernel is zero on every Q^j/JQ^j by
testing with S[j], and a product of as many such endomorphisms
as the Loewy length is zero. Precomposition gives a homomorphism
from Rᵒᵖ to the target of this algebra map. It lifts to an
algebra homomorphism to the chain endomorphisms.

Here are details of the lift. Across a square-zero kernel, any
map from a finite-dimensional separable algebra C lifts. A unital
linear lift l has multiplication defect
f(x,y)=l(x)l(y)−l(xy) in the kernel. Take a separability element
∑ a_i⊗b_i with product 1 commuting with C on the two ends.
Associativity gives

    x f(y,z) − f(xy,z) + f(x,yz) − f(x,y) z = 0.

Thus g(x)=∑ a_i f(b_i,x) satisfies
x g(y)−g(xy)+g(x)y=f(x,y), so l−g is a lift. Use the successive
powers for a nilpotent kernel. Two lifts p,q are conjugate by
the unit ∑ p(a_i)q(b_i) which is 1 modulo the kernel and
intertwines q with p. Consequently one can lift on the nested
finite subalgebras in succession, conjugating each lift to agree
with the preceding one. This proves the claim.

In particular Q is now a complex of A-R-bimodules. By construction

    Q^j/JQ^j ≅ Hom_{T_A}(U,U[j])                                     (3)

with the left S-action and the right R-action by precomposition.
The complex is exact, by (2) on A. For j≤0 the right side of
(3) is a finitely generated projective right R-module, since
U[j] is a summand of a finite sum of U by the shift hypothesis.

## 4. Finite matrices

For j≤0 the term Q^j is a summand of a finite sum of copies of
A⊗_k R as A-R-bimodule. To see this first work on (3). Its
right R-projective and the left S-action descend to a finite
separable subalgebra C⊆R by writing down the idempotent and
the action matrices on a basis of S. Over C the resulting module
is projective over S⊗Cᵒᵖ. Indeed lift through any surjection
S-linearly by semisimplicity of S and average over the right
C-action using the separability element. Extending back to R
proves projectivity over S⊗Rᵒᵖ. Lift its idempotent through
A⊗Rᵒᵖ→S⊗Rᵒᵖ, using nilpotence of the kernel. For example
iterate x↦3x²−2x³ on a matrix lift to square the error ideal.
The resulting projective lifts to a map into Q^j inducing
(3) on tops. It is surjective by nilpotence of J and is
split over A by projectivity of Q^j. Its kernel has zero top,
so it is an isomorphism.

We use the following convenient way of reading these finite
matrices. By Hom(U,−), the summands of finite sums of U
correspond fully faithfully to projective right R-modules.
One may freely use formal summands by working in the additive
idempotent completion. Thus any finitely generated projective
right R-module can be treated as an object of this category.
An A-action is given by finitely many endomorphisms, and
a term which is a summand of copies of A⊗R corresponds to a
summand of copies of A⊗U. Here tensoring a vector space with
an object just takes the corresponding sum. All the equations
for a projective term, an A-linear arrow, its top and any
radical factorization are finite matrix equations. For the
top use the idempotent on the corresponding copies of S⊗U.
A radical map gives zero there. In this notation denote the
terms of Q for j≤0 by P^j, objects with left A-action, and
write their differential as d^j. By (3) their tops are U[j]
with left S-action.

Use the part

    P^{−2} → P^{−1} → P⁰,          arrows d^{−2}, d^{−1}.              (4)

The arrows compose to zero and (4) is split exact in the middle
on forgetting the A-action. Indeed for Q this holds as right
R-modules. Every map of finite projective right R-modules
has a generalized inverse by descent to a finite semisimple
stage, so images and kernels split. In particular there
are right R-linear maps h going back with

    d^{−2} h + h d^{−1} = 1

on the middle object, again a finite matrix equation.

## 5. Comparing the two arrows after forgetting R

We claim that d^{−2}[1] and d^{−1} are isomorphic arrows,
with A-linear isomorphisms. We first produce isomorphisms
after evaluating by Hom(U,−) and forgetting right R-linearity.

Put V=U[−1] and E=Hom(U,V), a finite projective over R.
The complex Hom_R(E,Q) of left A-modules is a minimal complex
for (2) with Y=V. In fact E is a summand of a finite free,
and the idempotent giving this summand acts on (2) by the
corresponding precomposition, by §3. Thus it gives precisely
the functor for V. Another minimal complex for that functor
is the shift of Q with terms Q^{j+1}. Use the signless
shift for this assertion, changing signs in alternate degrees
in the conventional shift. For clarity the degree-zero functors
are compared by shifting the second argument in
Hom(V,qM)=Hom(U,qM[1]). In the tensor formula the identification
with the signless shift uses the usual shift sign on the
first tensor factor.

By §2 the canonical functor isomorphism lifts to an isomorphism
of the minimal complexes over A. On tops it is the canonical
identification

    Hom(V,U[j]) ≅ Hom(U,U[j+1])

up to the shift signs, by testing on S[j]. Such scalar signs
do not affect the argument. On the left we used the canonical
identification of the tops via Hom_R(E,−) and (3), for j≤−1.
Now Hom_R(E,−) applied to the arrow at −2 is evaluation of
d^{−2} by Hom(V,−), equivalently evaluation of d^{−2}[1]
by Hom(U,−). This proves the claim after forgetting R.
Moreover the top maps of this A-linear isomorphism are
R-linear isomorphisms when the two sides are read as
evaluations of d^{−2}[1] and d^{−1} by Hom(U,−). Indeed the
right action under the identification just displayed is
precomposition by r[−1] on the left and r on the right.

## 6. Recovering R-linearity

We give the descent argument to complete the claim. Consider
two arrows of finite projectives over A⊗Rᵒᵖ with an isomorphism
over A inducing specified R-linear isomorphisms on tops. Then
they have an isomorphism over A⊗Rᵒᵖ with those same top maps.

Descend the four projectives, two arrows and two top maps
to one finite separable C⊆R, by their finite matrices. Restrict
the A-linear isomorphism on each term to the descended source
using the canonical map into its scalar extension. The targets
are still the full terms over R. Average both maps over C
by the same separability element to make them right C-linear,
using u↦[x↦∑u(xa_i)b_i]. The arrow equation is preserved because
the arrows are C-linear, and the prescribed maps on tops are
preserved since they were already right C-linear on restriction.
Extend the averaged maps from C to R. The arrow equation
and the prescribed maps on tops now hold over R since they
hold on generators. The new maps are isomorphisms by the same
top argument as in §4.

This applies to §5. The shifted terms are still summands of
copies of A⊗U, since U[−1] belongs to add U and the tops
at issue after shifting are U[−1] and U. More explicitly,
before shifting each projective term with top U[j] can be
presented using copies of A⊗U[j]. Take the action surjection
from A⊗U[j] to the top and lift it to the term by projectivity
of the source as in §4. The resulting surjection splits since
the term is projective. Thus the assertion uses only the
indicated shifted tops and does not require U[1]∈add U.
Equivalently, this argument shows directly that the shifted
objects used for evaluation in §5 lie in the additive
idempotent completion generated by U. The claim follows
by full faithfulness.

## 7. Using an ordinary functor

Use the arrays of the
[ordinary tensor comparison](2027-01-01-005336-ordinary-singularity-comparison-for-tensor-constructions.md#2-homological-functors-with-values-in-arrays),
now written H_n(Z)=H_n(F(Z)⊗ᴸ_B X), suppressing X. As there,
a fixed finite list of additive diagrams and identities holds
for all sufficiently large n simultaneously and uniformly
in X. One uses representatives and roofs, with fixed perfect
complexes contributing zero on this tail. Formal summands
are interpreted by images of idempotents. Apply this to
(4), its contraction and the isomorphism of arrows just
proved, reading H_n(Z[j]) as H_{n−j}(Z).

For each high n write

    D_{n+1}:L_{n+1}→K_n

for the evaluation of d^{−1} at n, with source named L_{n+1}
and target K_n. These are finite projective left A-modules
and the maps are radical, by the summand and top formulas
in §4. The top of K_n has dimension v_n(X). The evaluation
of d^{−2} at n, with target L_{n+1}, is isomorphic to D_{n+2}
by §§5–6. In particular there is an A-linear isomorphism
a_{n+1}:K_{n+1}→L_{n+1} with

    a_{n+1} im D_{n+2} = ker D_{n+1}.

Here we have used the contraction and zero composite from
§4. Thus the maps D_{n+1}a_{n+1}:K_{n+1}→K_n give a minimal
exact tail. Take W=coker(D_{b+1}a_{b+1}) for any sufficiently
high b to obtain (1).

Finally if F(U) thickly generates, set u_i=|Ω_B^i X|. By
triangles, shifts, summands and the minimal resolution formula
for B/rad B there are c,t independent of X with

    v_i ≤ c ∑_{|j|≤t} u_{i+j},         u_i ≤ c ∑_{|j|≤t} v_{i+j}

on a common high tail, since q_B(B/rad B) and F(U) each
thickly generate. The top dimension in (1) is comparable to
the dimension of the syzygy by projective covers. Enlarge b
past t and use the first estimate at b+n and the second at
b+n+t. The fixed one-step upper bounds for syzygy sizes give
the two assertions of §1 with h=b+t.

The proof constructs the right R-action only on a complex
representing (2) for A. No lift of the given F is used.

## 8. Invariance of the two hypotheses

The two hypotheses imply that every arrow in T_A admits a
generalized inverse and every endomorphism ring is a union as
in §1. Indeed for the full subcategory of summands of finite
sums of shifts of U, each finite list belongs to add U[t]
for a single t by the first hypothesis. Its endomorphism
algebras are corners of matrices over R and inherit the second
hypothesis by passing to stages containing the idempotent.
In particular all arrows have generalized inverses.

That subcategory is closed under triangles. In the idempotent
completion an arrow with a generalized inverse is the sum of
an isomorphism and a zero map, and its cone is a summand of
the target plus the shifted source. This last observation does
not require a triangle structure on the completion. For a
triangle X→Y→Z→X[1] with first arrow f, choose g with fgf=f.
On Hom from each test object the image of Y→Z identifies with
the summand cut out by 1−fg on Y, and the image of Z→X[1]
with that cut out by (1−gf)[1] on X[1]. The latter summand is
projective as an additive functor by Yoneda, so the sequence
splits and Z is a retract of Y⊕X[1]. This proves the closure
and hence the assertions on all of T_A by thick generation.

Conversely if every arrow of T_B admits a generalized inverse
and all endomorphism rings have the stated form, the two
hypotheses hold for B. In any triangle the middle term is
a retract of the sum of the ends by the preceding argument
and rotation. Composition series now show that q_B M belongs
to add q_B(B/rad B) for every module M. Take M=rad B.
Thus the hypotheses are intrinsic to the ordinary k-linear
triangulated category. In particular for an equivalence the
second application of (1) is justified.
