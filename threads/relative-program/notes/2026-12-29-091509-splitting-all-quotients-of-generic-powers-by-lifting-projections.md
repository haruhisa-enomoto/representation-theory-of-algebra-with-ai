# Generic presentations split all the permitted quotients

Date: 2026-12-29T09:15:09+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

We give a proof of [the tensor theorem](2026-12-29-090404-detecting-quotients-with-a-single-tensor-functor.md) directly over an
algebraically closed field k. The extra conclusion is a single nonempty open set for
**all powers at once**. The proof uses filtrations, finite-dimensional
algebras and a determinant. The same argument applies in every characteristic and at every
transcendence degree.

For the finite-count application, the first two sections below
can instead be followed by the [product argument](2026-12-29-093740-arbitrary-powers-from-one-quotient-over-the-function-field.md).
This gives arbitrarily many distinct inputs with all repetitions.

Let A be a basic finite-dimensional algebra, W a sincere right module
with {}^⊥W not functorially finite. Use the full subcategory X of
finite left modules N such that

    Tor₁ᴬ(Y,N)=0 for every right submodule Y⊆W.

Equivalently for a minimal presentation P₁→P₀→N, tensoring the
differential with W is injective. Indeed this injectivity persists
on submodules. Conversely a nonzero tensor in the kernel lives over
some Y of least length. By Tor vanishing it comes from tensoring
Y with the kernel of the differential, contained in (rad A)P₁.
So it already lives over Y(rad A), a contradiction.

**Theorem.** There exist fixed projectives P₁,P₀ with disjoint supports
and a nonempty open set of maps P₁→P₀ with cokernels in X such that
every quotient in X of any power of each cokernel splits. One can
choose |k| points with no shared indecomposable summands such that
this holds on all mixed sums as well. Thus the [inflation-source
argument](2026-12-29-090404-inflation-sources-as-ordinary-module-quotients.md) gives Fact 2 for extriangulated categories.

More precisely use the primitive weight θ of the [weight theorem](2026-12-29-094803-two-endpoint-weights-on-a-common-stability-cone.md).
Only its consequence for W and infinite length of the tilt are needed. Use the
disjoint terms of class θ and take their m-fold sums for **every
sufficiently large m prime to the characteristic**, with no coprimality
restriction in characteristic zero. One can include any finite list
of θ-semistables among the acyclicity tests below.

## The flags

Denote the class of N by x_N=[P₁]−[P₀] acting by dimensions after tensoring.
Write t,F,J,H,Q,L as in [the length criterion](2026-12-29-090404-the-length-criterion-and-perturbation-from-one-cogenerator.md).
The weight has both signs since a one-sign weight gives a length
tilt. Thus L has a unique simple s of multiplicity function θ.
Take representatives V in t and U[1] with U in F, and a nonscalar
z in End_L(s).

Call N acyclic on Y if tensoring the differential with Y is
bijective. As in [the tensor test](2026-12-29-090404-detecting-quotients-with-a-single-tensor-functor.md#the-detecting-functor),
we can impose acyclicity on a fixed finite list in J such that

* E(N)=U ⊗_A N carries a natural operator z. If x_N=mθ then
  dim E(N)=m.
* Each multiplicity space in the tops of P₁ and P₀ has a flag
  with all successive layers identified with E(N). **Every** lift
  of a module map to presentations respects these flags and acts
  on each layer by the same map on E.
* Every quotient in X of such an N of class mθ passes the list
  and has class on the same ray, allowing zero.

For clarity, evaluate right modules by tensoring with P₁→P₀
placed in degrees 0,1. Choose fractions for V≅U[1] and z. Kill
denominators by including the unshifts of their kernels and cokernels
among the tests. Evaluation then identifies the two representatives,
so is concentrated in degree zero on them by their two amplitudes.
Its value is E(N) with operator, giving the dimension by Euler
characteristic. For any given scalar λ one can add tests to make
z−λ invertible, since this difference is invertible on s. Indeed
for a fraction V ← V′ → V take the unshifted kernel and cokernel
of the right arrow minus λ times the left.

For each ordinary simple, shifted into H if necessary, lift a
composition series after Q and identify its nonzero factors in L
with s by fractions. Add the resulting denominator tests and
unshifted zero-size factors. Evaluation gives exactly the flags,
since on the ordinary simples the differential vanishes and
concentration gives ordinary short exact sequences. The spaces
are tensor multiplicities in the tops. All identifications are
natural for maps of presentations and on U[1] use ordinary tensor.
The finite constructions use just kernels, quotients and induced
maps on finite-dimensional spaces, hence are rational in the
differential on constant-rank charts. For example fix bounded
complexes and roofs for the derived maps before evaluation. Tensoring
with the projective terms preserves quasi-isomorphisms.

Include a finite list for (1) of the weight theorem, by compactness
of a unit sphere modulo ℝθ. If N→N′ is onto in X, then Y ⊗ N′=0
for every test Y by right exactness, so x_{N′}[Y]≥0. Likewise
B ⊗ N′=0 for θ-tight B⊆W, since B ⊗ N=0 by injectivity and
dimensions. Thus x_{N′}[B]=0. Condition (1) gives proportionality
and then acyclicity by dimensions. This proves the assertions.

## A determinant argument

Use the disjoint terms of class θ and their m-fold sums P₁,P₀.
A general differential x between the sums is a sum of basis maps
tensored with independent m by m matrices. GLₘ acts by simultaneous
conjugation on these parameters. Scalars act as themselves on
both terms, hence on spaces obtained by tensoring either term
and on their subquotients.

**Every equivariant rational subspace of such a space has dimension
divisible by m.** For a subspace in a fixed tensor space take a
rational generator of its determinant line in the exterior power,
clearing denominators and removing common factors. A constant
change of basis preserves the property of having coprime polynomial
coordinates. Thus the polynomial vector transforms up to a constant,
giving a character of GLₘ. On scalar matrices the exponent is the
dimension up to sign, hence a multiple of m since every character
of GLₘ is a power of determinant. For subquotients use preimages and subtract. The same
argument applies to a uniquely determined equivariant subspace
over the geometric generic point when m is prime to the characteristic.
Indeed its Plücker ratios are fixed by all automorphisms of the
algebraic closure over the function field, so are purely inseparable.
Raise them to a common p-power in characteristic p and apply
the same proof to the resulting polynomial vector with entrywise
p-power action. The scalar exponent is multiplied by that power.

Consequently the tests on W and any finite list in J succeed
generically at all large m. Here are details of the
[rank argument](../../brick-semibrick-bicompact/notes/2026-12-22-001350-uniform-tests-for-generic-presentations-and-stabilized-e.md#fixed-module-saturation).
For a tested module Y, ranks at generic size m are divisible by m
by the rational case above. Choose m and an evaluation T maximizing
rank divided by m. With B the space of all evaluations at that size,
iterate Z ↦ B(T⁻¹Z) from zero, taking spans. The terms stay inside
im T. Otherwise some vector in ker T, acted on by a string of
members of B with a fixed partial inverse to T between them, exits
im T. A block matrix with T on the diagonal and these members on
the first subdiagonal then beats the normalized rank. Indeed cancel
the intermediate images using the negative partial inverse, leaving
a last component outside the diagonal pivots.

At stabilization let D=T⁻¹Z and regard its elements as maps
P₁*→Y where * denotes projective duality. For R the sum of their
images, BD=Hom(P₀*,R) by projectivity. Thus θ[R]≤0 gives
dim Z≥dim D and T is injective. Repetition leaves bounded deficit
in larger sizes and divisibility makes it zero eventually. Intersect
the opens for all tests. The resulting presentations are minimal by
disjointness and sincerity of W.

Choose m sufficiently large, prime to the characteristic. Generically
the characteristic polynomial of z on E varies. Indeed at one
successful point take an eigenvalue λ. Appending that block gives
λ at all large sizes, whereas adding the tests for z−λ excludes it
generically at those sizes. No scalar can be a fixed eigenvalue
at the chosen size, since the kernel of z minus that scalar would
be a nonzero equivariant rational subspace, thus all of E. Hence
after any further open restriction we can choose |k| points with
pairwise disjoint spectra. At each step fewer than |k| proper
polynomial zero sets must be avoided, possible by induction on
the number of variables.

## Lifting projections

At a successful x let B consist of pairs of endomorphisms of the
projectives preserving the flags on tops and inducing a common
endomorphism of E on all layers. No commutation with z is required.
The map B→End E is onto since the flags split as vector spaces
and maps on projective tops lift. Its kernel J is nilpotent by
strict triangularity and radical nilpotence.
In this section J denotes that ideal. The space M of differentials
is a B-bimodule via target and source. Use the filtration

    L₀=M,        L_{i+1}=J L_i + L_i J,

ending at zero. Let S_i⊆End E be the image of the pairs commuting
with x modulo L_i. In particular S₀=End E.

We describe a finite sequence of semisimple algebras R_i acting on E
whose commutants are S_i, starting with R₀=k. We work at the
geometric generic point. **Every rationally defined
GLₘ-equivariant subalgebra of End E is semisimple there.** Indeed
for any such R the subspace (rad R)E is canonical, including under
automorphisms over the function field, and proper by nilpotence.
The determinant argument forces it to be zero since dim E=m.

Suppose R_i is constructed. The obstruction to lifting one step
is the derivation

    δ : S_i → C=L_i / (L_{i+1} + (L_i ∩ [J,x])),
    s ↦ [b,x]     for any lift b commuting modulo L_i.

Here [b,x]=bx−xb. The indicated lifts act on L_i/L_{i+1}
through S_i. The commutator product rule shows the denominator
is stable and δ is a derivation with kernel S_{i+1}. Let R_{i+1}
be the algebra generated by all operators a satisfying

    [s,a] = φ(δs)    for all s∈S_i

for some S_i-bimodule map φ:C→End E. This includes R_i by
double centralizers and is intrinsic. Its commutant is S_{i+1}.
Indeed S_i is split semisimple. Every φ occurs since a derivation
into End E is inner, by splitting the representation on E⊕E
with that derivation in the upper corner. And the φ separate C,
since all simple S_i-bimodules occur in End E by faithfulness.
This completes the construction.

All these finite steps hold on a common nonempty open over k.
The spaces, maps and commutants use linear systems and products,
with generated algebras obtained by taking words until the span
stops growing. They are thus rational and equivariant, as used
above. Shrink to constant ranks. Split semisimplicity
persists, for example because a bimodule section of multiplication
is a solution to linear equations, hence spreads from the generic
point. Such a section gives semisimplicity by averaging vector
space splittings. No choice here depends on a power of a module.

## Why every power splits

First take a surjection Nⁿ→N′ in X, with N=coker x for a point
in this open. Lift to presentations. The two term maps are split
epic since they are onto on every layer of the tops. Their kernels
are direct summands carried one to the other by the differential
xⁿ. On each top they inherit flags with common layers

    K=ker(E(N)ⁿ→E(N′)).

Indeed the maps are surjective on the layers, so taking kernels
commutes with passing to these layers.

We show K is invariant under each R_i. This is clear for i=0.
Choose an R_i-linear projection p onto K, possible by semisimplicity.
Then p∈Mat_n(S_i). Lift it to an idempotent P of pairs commuting
with xⁿ modulo L_i by idempotent lifting through the nilpotent
kernel of the map to Mat_n(S_i).

The two actual kernels are graphs over the images of P, with graph
entries u=(1−P)uP in Mat_n(J). Indeed projection by P onto these
images is invertible on the kernels, as seen on the common layers
of the tops, and the graph entries vanish there. Since xⁿ respects
the kernels,

    (1−P−u)xⁿ(P+u)=0.

Modulo matrices over L_{i+1} this says (1−P)xⁿP=[u,xⁿ],
since P commutes with xⁿ modulo L_i and J kills L_i at the next
step. In particular [u,xⁿ] has entries in L_i. Hence
(1−p)δ(p)p=0 in matrices over C. Applying φ gives
(1−p)aⁿp=0 for every generator a of R_{i+1}, where aⁿ is diagonal
repetition. Thus K is invariant as claimed. At the last stage P
commutes with xⁿ exactly. The complementary summand of the
presentation maps isomorphically to the quotient presentation
on each layer, hence on both terms. This splits the surjection.

Finally take any finite collection of points with disjoint spectra.
The kernel K now decomposes over those points since it is invariant
under z. Use the same argument separately on its components,
taking block diagonal P. The graph entry u can mix the points,
but the equation modulo L_{i+1} on each diagonal block still reads
(1−P)xⁿP=[u,xⁿ] on that block. Indeed the spaces of strictly
flag-lowering pairs between blocks and of all differentials between
blocks are copies of J and M in bases adapted to the flags, which
have identical shapes. Thus products defining the L_i are computed
by the same filtration on every block. The commutator on a diagonal
block uses only the corresponding diagonal part of u. This proves
the simultaneous assertion, allowing any repetitions.

A nonzero summand has nonzero E by the flags. Disjoint spectra
therefore exclude shared summands. Passing to any selection of
summands preserves splitting by adding split complements, proving
the theorem.
