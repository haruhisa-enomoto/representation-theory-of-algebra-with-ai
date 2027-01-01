# A finite range of tests gives the extension dimension for abelian defect

Date: 2027-01-01T04:47:14+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Use the notation of the [stable dimension proof](2027-01-01-043937-the-exact-stable-dimension-of-every-finite-abelian-p-group-algebra.md),
in particular

    A=k[x₁,…,xᵣ]/(x₁^{m₁},…,xᵣ^{mᵣ}),
    d=2r−1−⌈2∑ᵢ1/mᵢ⌉,           r≥1, mᵢ≥2.

**Theorem.** The ordinary extension dimension of mod A is at
most d, with equality if ∑1/mᵢ≤1 or the mᵢ are totally ordered
by divisibility. The same is true for cyclic Nakayama tensor
products with these truncations. Thus for **every block with
nontrivial abelian defect group** with elementary divisors mᵢ
in defining characteristic the extension dimension is exactly d.
This holds also for group algebras with the indicated abelian
Sylow subgroup. For a type A Hecke block of positive weight w
at quantum characteristic e with w! invertible the extension
dimension is 2w−1−⌈2w/e⌉.

Extension dimension ≤d means generation by a fixed finite
module in d+1 layers, using short exact sequences, finite
direct sums and summands. For A we will in fact prove that
a fixed finite list of modules detects every nonzero stable
product of d+1 maps in at least one factor. The main point is
the following strengthening of (7) of the stable dimension
proof. Keep the same μ, b, q and test intervals N_s.

Put h=r+6. Let f be a composite of d+1 maps in mod A.
If each factor a satisfies

    Ext_Aⁱ(DₖN_s,a)=0    for every s and h−1≤i≤h+r+μr,                 (1)

then f is stably zero. The starting h may be increased at will.
The number of tests is independent of the modules in the product.

We refer to the preceding proof for the curved models, filtrations,
trace identity, binary powers and method credits. Here we take
boundaries in **one degree**. This forces a change in how we lift
the trace partner. We resolve the diagonal of the operators tᵢ,
so that denominators can be cleared on free terms before imposing
the filtration.

## 1. Taking boundaries

For a bounded below cochain complex C of injective A-modules put

    B(C) = im(C^{h−1} → Cʰ).

The terms and boundaries need not be finite-dimensional initially.
The following conventions let us work in the ordinary stable
category of finite modules.

* A chain homotopy induces zero difference on boundaries modulo
  projectives, since on cycles the difference factors through
  the preceding injective term of the target. A quasi-isomorphism
  is a homotopy equivalence for bounded below complexes of
  injectives. For two consecutive terms it suffices to have a
  commuting square to get a map on B.
* If the cohomology of Hom_A(k,C) in degrees h−1 and h is
  finite-dimensional, B(C) is a finite module up to projectives.
  Indeed split off contractible pairs, proceeding from the bottom.
  At each step split off the injective envelope in the current
  term of the kernel of its outgoing differential. On a complement
  the differential is a split injection into the next term, so
  that pair can be removed by a change of splitting. The remaining
  minimal complex has zero differential on socles, hence finite
  terms at the indicated positions since k is the only simple
  and the injective envelope of k is finite. This argument uses
  only finite stages up to and just beyond the positions in
  question.

* A closed map C→C′ of degree −1 gives

      B(C) → ker(C′^{h−1}→C′ʰ) = Ω B(C′),                            (2)

  using the indicated projective presentation, naturally modulo
  projectives. No acyclicity at h−1 is needed. When the complexes
  are resolutions of modules in degree zero this gives the usual
  map on h-fold cosyzygies up to the common shift sign. More
  generally for complexes acyclic above degree m<h−1, truncate
  at position h−1 by the kernel there. Removing the earlier
  bounded projective terms in the singularity category identifies
  this last term with the corresponding shift of the complex.
  Equivalently use the truncation ending at degree h with last
  term B(C) and the one for C′ ending at h−1. These operations
  identify (2) with the shifted singular map. Bounded pieces of
  large projectives can first be removed by the minimal complex
  argument above when all Hom_A(k,−) cohomologies are finite
  degree by degree.

Here is the exact sequence version. In a short exact sequence of
complexes of injectives, if the third complex is acyclic in
degree h−1, applying B gives a short exact sequence. Indeed if
a boundary in the middle maps to zero, its primitive becomes a
cycle in the third complex. Subtract a lifted boundary from that
primitive. Maps as in (2) on diagrams of such sequences use the
projective presentation of the whole **inclusion arrow** by the
terms in degree h−1, since these terms form a split sequence of
projectives. The kernel gives the corresponding presentation
also on the quotient.

We can therefore apply trace additivity (2) of the preceding
proof to these maps, to composites, and after inverting maps
which are stable isomorphisms on both vertices. To see this
with large terms, write a short exact sequence whose terms are
finite up to projectives as a sum of a finite sequence and split
sequences of projectives.

Indeed split out projective parts first on the left using
injectivity and then on the right using projectivity. The split
pieces give projective arrows. A map of finite arrows factoring
through a possibly infinite projective arrow factors through a
finite one, by embedding that projective into a free one.
Consequently all choices and compositions project unambiguously
to the singularity category of finite arrows. An isomorphism
on the two vertices there is invertible, by the criterion on
cones in §1 of the preceding proof.

## 2. Cutting the maps

Apply §1 here to C_p(X)=G(U_p⁻), using the constructions
of §§2–3 of the preceding proof. These are bounded below
complexes of injectives with finite total cohomology. Their
Hom from k has finite-dimensional cohomology in each degree
by (5) there and finiteness over k[t]. The same holds with
plus. The comparison from minus to plus thus induces a
stable isomorphism on B. The bottom sequence (6) has
third complex quasi-isomorphic to X⁰ by augmentation and (4)
there, which allows the exact sequence comparison of §1.

For a map a satisfying (1), the interval proof in §4 there gives

    B(C_p(X)) → B(C_{p+b}(Y))

for sufficiently negative p, with the same transition and
bottom-copy compatibilities. Here are the precise indices.
Use the restriction of J(E_y(â)) from minus to plus on
the components needed by G in degrees h−1 and h. A free
generator of E_z(A) has cochain index between −r and zero.
Thus in the target of Hom the relevant indices are between
h−1−r and h. Removing auxiliary exterior symbols of J
adds between zero and μr to the original degree a′ in
E_y. The interval test is in Ext degree a′+r, exactly
within (1). All t powers stay in the original degree
calculation. The estimates proving restriction apply on
these terms, yielding a commuting square for boundaries.
There is no need to assert restriction on other terms.

## 3. A diagonal for the operators

Write W(z,t)=∑tᵢzᵢ^{mᵢ}. For U of this potential write
U_{≥1} for the submodule in cochain degrees ≥1. The
differential raises the degree and all polynomial cochain
degrees are nonnegative. The inclusion

    G(U_{≥1}) → G(U)

is an isomorphism on terms in degrees greater than r, hence
on B. For the bottom quotient this truncation leaves
cohomology unchanged above degree r+1. We use it before
adding any new variables.

Introduce t′ of the same bidegrees as t and exterior θᵢ
of bidegree (1,−2μ). On U⊗k[t′]⊗Λ(θ) use the differential

    ∂_U + ∑(t′ᵢ−tᵢ) ι_{θᵢ} + ∑ zᵢ^{mᵢ} θᵢ∧.

Call the result K_z(U). It has potential W(z,t′).
There is a natural augmentation

    K_z(U) → U′,

where prime denotes renaming t to t′. After G over k[z,t′]
this is a quasi-isomorphism. For a single variable t′−t acts
injectively by monicity, even for nonfree U. With V denoting
the terms before the corresponding exterior generator, the
kernel has terms (t′−t)V and θV. Division by t′−t from the
first to the second, with the symbol placed first, contracts
it over the new ring. Projection is surjective on terms,
which suffices for Hom from E_z(A). Eliminate all variables
this way. The resulting quasi-isomorphism is a homotopy
equivalence of bounded below complexes of injectives. This
works in particular for U_{≥1}.

## 4. An explicit homotopy for free modules

Let P₀=A⊗V₀ be free, possibly with infinitely many graded
labels. We claim that the augmentation on

    K_y((t)E_y(P₀)) → E_y(P₀)′                                     (3)

is nullhomotopic over k[y,t′]. Here (t) denotes the entire
ideal of the original t variables. The homotopy has bidegree
(−1,0) and is independent of the labels, acting on the
A factor.

Use the one-variable diagonalizations of §2 of the earlier
proof, which are homogeneous with the indicated shifts and
independent of t. If any factor is a contractible pair,
compose the augmentation with a contraction in the target.
It remains to work on the tensor of the pairs

    yᵢ^{mᵢ} ι_{εᵢ} + tᵢ εᵢ∧,

where now εᵢ has bidegree (−1,2μ). Multiplication by the
product of 1−θᵢεᵢ is a change of curved complexes from
K_y of these pairs to

    Q ⊗ E′,       Q=(t)k[t,t′]⊗Λ(θ),    d_Q=∑(t′ᵢ−tᵢ)ι_{θᵢ},

where E′ uses the same pairs with t′. Indeed for
N=θᵢεᵢ the commutator of the old differential with N
is (t′ᵢ−tᵢ)εᵢ−yᵢ^{mᵢ}θᵢ and N times that expression
is zero. All these changes preserve (t) and give the
identity after evaluation at θ=0.

The scalar map Q→k[t′] evaluating t at t′ and θ at zero
lifts to a chain map Q→L′ where L′ is the truncated
Koszul resolution of (t′) used in §2 of the preceding
proof.

To construct this lift use exterior length as homological
degree for Q, and |I|−1 on e_I in L′. Give t,t′,θ
ordinary degree one and e_I ordinary degree |I|. The
differentials preserve ordinary degree. Lift from the free
graded terms of Q successively by exactness of the resolution
L′. This preserves both original degrees since cochain degree
is twice ordinary degree minus homological degree, and
internal degree is −2μ times ordinary degree. Tensor with E′.
Now L′⊗E′→E′ is nullhomotopic by the ordered-product formula
of §5 there, using the contractions Hᵢ for t′ᵢ and
(−1)^{|I|−1}H_I on each e_I. This proves the claim.

We must also interchange the two diagonals. There is a
natural isomorphism

    K_z(J(M)) → J(K_y(M)),

where J on the right uses t′ in its auxiliary wedge.
Multiply by the product of

    1−Zᵢ(zᵢ,yᵢ) θᵢ η_{i0}.

Indeed the commutator with the subtracted monomial is

    (t′ᵢ−tᵢ)Zᵢ η_{i0} − (zᵢ^{mᵢ}−yᵢ^{mᵢ}) θᵢ.

As above its product with that monomial is zero. The
isomorphism respects the augmentation setting θ=0. Neither
the change of variables nor the auxiliary J changes the
requirement of divisibility by the ideal (t).

## 5. The trace partner at the chosen degree

Use g:Y→ΩX and g̃:Ŷ→P_{X̂} of the preceding proof, with
π:P_{X̂}→X̂. Start on

    K_z((U_p⁻(Y))_{≥1}).

All terms before K are divisible in the ambient free module
by (t). Indeed the original and auxiliary exterior generators
have nonpositive cochain degrees and only t can give a positive
one.

Apply the interchange, then J of the following composition.
Apply K_y to E_y(g̃), use the nullhomotopy in (3), and
apply E_y(π)′. The result is closed of degree −1 and internal
degree ω since πg̃=0. On the auxiliary symbols of J use the
tensor sign also for the homotopy.

The resulting map takes values in

    (U_{p−ω+μ}⁻(X))′.

To check this, ignore θ at first in measuring the source
weight and count t′ like t. A term of the interchange adding
a subset S of new θs costs at most ∑_{i∈S}(mᵢ−1) in
the old weight by the digit sum inequality. Now suppose
the θ set after the interchange is I⊇S. Relative to the
original generators with t powers included, the homotopy
composition has cochain change |I|−1 and internal change
ω−2μ|I|. In particular the change of weight by the analogue
of (8) in the preceding proof is at least

    −ω+2μ|I|−μ(|I|−1) = −ω+μ+μ|I|.

Indeed the map may change t exponents arbitrarily but is
linear in y with polynomial coefficients on each fixed t
monomial. The effects of t and t′ cancel in the weight
formula by their bidegrees. The additional μ|I| pays the
entire cost of the interchange. Thus the image lies in the
required cut. Closedness and stability of the source under
the differential give the minus condition.

Apply G and (2) and invert the augmentation of §3 on B.
Identify B on the truncation with the original B. This
gives, for all sufficiently negative p, maps

    B(C_p(Y)) → Ω B(C_{p−ω+μ}(X)).

All operations on the original modules are compatible with
the transition and the diagrams (6) in the preceding proof.
For the latter, the interchange does not change copies, and
both g̃ and π preserve positive labels and commute with
multiplication by u. The chosen homotopy acts independently
of labels.

For clarity on the bottom quotient, the same homotopy
before applying π lifts the map into the kernel of π as
in §5 of the earlier proof. Its differential there is
the augmentation followed by the socle-coefficient map
Y⁰→ΩX⁰→P_{X⁰}. The sequence for X⁰ stays exact on
applying GJ E, and its three complexes are resolutions
of the indicated modules. Thus (2) for the projected
homotopy gives the h-fold cosyzygy of the map Y⁰→ΩX⁰
of that proof up to sign, after the source augmentation
and truncation inclusion. Explicitly, apply the homotopy
to a boundary in degree h. Its differential is the given
map of that boundary into the kernel complex in degree h.
Projection gives a cycle in degree h−1 of the quotient
complex. This is precisely the inverse connecting map
from boundaries of the kernel complex to cycles one degree
earlier in the quotient, modulo projectives. Indeed the
presentation by degree h−1 of the middle complex has
projective boundary module in degree h, since it resolves
P_{X⁰}. One can also compute this on the tail starting
in degree h−2, where the inclusion from §3 is the identity.
In particular no uniform bound on cohomology of the
intermediate cuts is being used.

## 6. Conclusion and transfers

We can now repeat the trace comparison of §6 of the
preceding proof with B(C_p(−)) in place of its levels.
The d+1 factors gain (d+1)b in total. The trace partner
costs ω−μ. The remaining gain is at least one, so cyclicity
gives equality on consecutive cuts. Their difference is
the bottom trace by §1. On the bottom it is the original
trace up to sign since trace is invariant under syzygy.
This proves (1)'s vanishing assertion.

Take T to be the direct sum of the modules Ωⁱ DₖN_s
in (1). Each stable evaluation from add T uses a finite
sum, since Hom is finite-dimensional. The next map in
its triangle satisfies (1), since positive Ext from DₖN_s
is stable Hom from the indicated syzygy. The composite
of d+1 such maps is zero. The octahedral axiom gives
generation by d+1 layers of add T **without shifts**.
Hence mod A has extension dimension at most d. Indeed
every triangle of the stable category is induced by a short
exact sequence, and if one fixes representatives for its
outer terms one can realize the connecting map by an
extension of those representatives. Stable summands lift
to summands up to adding projectives, so one adds A to T.
The lower bound in the equality cases follows from stable
dimension, since every short exact sequence gives a triangle.

For all transfers use the [stable and Oppermann
comparison](2027-01-01-044131-stable-and-oppermann-dimensions-for-abelian-defect-and-hecke-blocks.md). An exact functor with
image dense up to summands transfers the upper bound
on extension dimension directly, by applying it to
the layers. The induction, restriction and grading
functors used there have this property in the required
directions. For derived equivalences of self-injective
algebras, one can either use the exact bimodule functors
there or the description just proved by extension layers
in the stable category without shifts. Thus the same
upper bounds transfer. The matching lower bounds are
the stable ones.

The finite tests here control products in the ordinary
stable category. This does not by itself control the
length of resolutions which must stay exact under Hom
from a chosen generator.
