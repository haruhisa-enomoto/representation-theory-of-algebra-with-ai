# The exact stable dimension of every finite abelian p-group algebra

Date: 2027-01-01T04:39:37+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let k be any field. For r≥1 and mᵢ≥2 put

    A = k[x₁,…,xᵣ]/(x₁^{m₁},…,xᵣ^{mᵣ}),
    D = ∑ᵢ(1−2/mᵢ),         d = r−1+⌊D⌋.

**Theorem.** The Rouquier dimension of the stable category of
finite A-modules and the Oppermann dimension of A are at most d.
Both are d if ∑1/mᵢ≤1 or the mᵢ are totally ordered by
divisibility. In particular for a nontrivial finite abelian
p-group with elementary divisors mᵢ, in characteristic p both
dimensions equal

    2r−1−⌈2∑ᵢ 1/mᵢ⌉.

The lower bounds for r≥2 are the [grid transfer and moving
points](2027-01-01-032903-moving-points-on-a-fermat-hypersurface-and-bounds-in-arbitrary-rank.md) and the
[large grid theorem](2027-01-01-032341-maximum-rouquier-dimension-for-large-grids-and-quantum-complete-intersections.md).
For r=1 use nontriviality of the stable category and the
zero-parameter test. We prove the upper bounds. The corresponding
lower bound d+2 on corner and representation dimensions in the
equality cases remains a lower bound. The proof gives no general
matching upper bound there.

We adapt [the grid proof](2027-01-01-042447-a-fractional-serre-bound-for-every-grid-including-the-fifth-cube-in-characteristic-two.md),
including its method debts to Cardoso and Hu–Schimpf for the
binary filtration, filtered duality and curved diagonal. The
difficulty here is to use weights even on **ungraded** modules.
We work with copies indexed by the nonnegative integers. The
levels are finite at every cut. We compare a trace at adjacent
cuts in two ways. Sliding a map along the filtration gives
equality. Removing the bottom copy gives a difference equal to
the trace we want to kill.

## 1. The trace and a rule for coherent diagrams

Forget all internal degrees in the trace computation. Write
τ:A→k for extraction of the coefficient of the socle monomial
w=∏xᵢ^{mᵢ−1}. It makes A symmetric. Work in the singularity
category identified with the stable category, with Ω=[−1].
Use P_X=A⊗ₖX and π_X:P_X→X given by multiplication, and
take ΩX to be its kernel with inclusion j_X.

For h:X→ΩX use the trace

    tr_X(h) = τ Tr_{P_X}(j_X h π_X).                                (1)

Here Tr is the sum of diagonal entries. The formula applies with
any finite free presentation onto X, by lifting maps and using
cyclicity. More explicitly two lifts of an endomorphism of X
differ by a map landing in the kernel, and a map through a
projective into ΩX gives trace zero by cycling π_X j_X together.
For a:X→Y and h:Y→ΩX it gives

    tr_X(h a) = tr_Y((Ωa)h).

We use the ordinary identification with the singularity category
as in the [stable grid bound](2027-01-01-031651-stable-dimension-of-two-variable-quantum-complete-intersections.md).

This is a nondegenerate pairing on stable Hom. Before imposing
π_X h=0 on maps h:Y→P_X, they pair perfectly by this formula
with Homₖ(X,Y), using τ to identify Hom_A(Y,A) with Y*. The
annihilator of the maps with π_X h=0 consists of restrictions
of functionals on Hom_A(Y,X) along π_X. Those are spanned by
h↦λ(π_X h(y)) with λ∈X*, y∈Y. Write λ=τ b for b:X→A.
Each such functional corresponds to the map x↦b(x)y through A.
Conversely every map through a projective is a sum of these.
Thus (1) detects every nonzero stable a. The same argument or
the dimension equality obtained by applying the detection in
both directions gives nondegeneracy. Cyclicity gives
tr_{ΩX}(Ωh)=tr_X(h).

We need additivity in the following precise form. In the
singularity category of the algebra of arrows of A-modules,
take a morphism z:U→U[−1]. Apply the two evaluations and
the left derived cokernel, giving objects U₀,U₁,U₂ and maps
z_i. Then

    tr_{U₁}(z₁) = tr_{U₀}(z₀)+tr_{U₂}(z₂).                         (2)

The three functors preserve perfects since projective arrows
are split injections with projective terms and cokernel.
On a termwise exact sequence of complexes the derived
cokernel of the inclusion is the quotient. This follows by
computing it as the cone, or by a projective resolution of
the arrow. We will use morphisms of such sequences and inverses
of morphisms that become isomorphisms in this singularity
category. An arrow with both evaluations perfect is perfect,
by the filtration by arrows supported at one vertex and the
length-one arrow resolutions there.

To verify (2), take far enough common syzygies. One then has
a monomorphism of modules F as source arrow, and an actual
map F→ΩF of arrows representing z up to common shift. Indeed,
use bounded-above finite projective resolutions of a roof and
take cokernels of the incoming differentials far to the left.
The roof denominator induces a stable isomorphism there,
since its cone is homotopy equivalent to a bounded projective
complex. A contracting homotopy on the far tail of the cone
gives the inverse on cokernels modulo projectives. The
cokernels are subarrows of projective arrows by exactness on
the tail, so their structural maps are injective. All three
functors on this tail give syzygies using the same projective
presentations, since cokernel is exact on short exact sequences
of monomorphisms. Equivalently the three resolutions are
obtained by applying the three functors term by term on
projectives. Any shift sign in comparing the connecting
isomorphisms with [−1] is the same in all three. The invariance
under Ω just observed reduces the formula to that for F.
Now the map on free presentations in (1) is block triangular
on the split sequence of projective terms. Its trace adds.

## 2. The polynomial model

Choose a sufficiently large common multiple μ of the mᵢ.
Put

    lᵢ = 2μ/mᵢ,       ω = ∑(mᵢ−1)lᵢ = μ(r+D),
    C = 2+max mᵢ,     b = μ−C,       q = 2^μ.

Require q>max mᵢ, b>0 and

    (d+1)b > ω−μ.                                                    (3)

Use the polynomial ring P=k[y₁,…,yᵣ,t₁,…,tᵣ], with
cochain and internal degrees (0,lᵢ) for yᵢ and (2,−2μ)
for tᵢ. Set W=∑tᵢ yᵢ^{mᵢ}.

For a module X write Xᵢ for the action of xᵢ. Form the
curved P-module

    E_y(X) = P⊗ₖX⊗Λ(ε₁,…,εᵣ),
    δ = ∑ (yᵢ−Xᵢ) ιᵢ + ∑ tᵢ Zᵢ(yᵢ,Xᵢ) εᵢ∧,
    Zᵢ(u,v)=∑_{j=0}^{mᵢ−1} u^{mᵢ−1−j}vʲ.

Here εᵢ has bidegree (−1,lᵢ), ιᵢ is contraction, and
δ²=W. For internally graded X, δ has bidegree (1,0). We also
use the model without internal grading. For any curved module U
of this potential, set

    G(U)=Hom_P•(E_y(A),U),

with commutator differential. Keep all internal degrees and
use the A-action from the right action on the A in E_y(A).
In applications we take this functor also with another set
of polynomial variables in place of y. The object G(U) is an
ordinary complex of A-modules.

There is a natural quasi-isomorphism

    X → G(E_y(X))                                                     (4)

induced by maps A→X. Here are details. In one variable
the free k[y]-matrix y−X on the regular module has diagonal
form (1,…,1,yᵐ), since its cokernel is k[y]/(yᵐ).
Its partner Z in the opposite direction is then
(yᵐ,…,yᵐ,1) by the identity for their product. The unit
pairs with contraction 1 are contractible. For the remaining
pair, with contraction yᵐ and wedge t, both t and yᵐ are
nullhomotopic. Thus on E_y(A) each tᵢ and yᵢ^{mᵢ} is
nullhomotopic by tensoring.

We may take the last even generator to be 1∈A and the last
odd generator to be Z(y,X)1 times the exterior symbol. Indeed
the even basis can be completed by (y−X)xʲ, 0≤j<m−1, and
the odd basis by xʲ times that symbol in the same range.

Taking Hom from this last pair into a free curved module and
evaluating on the even generator modulo t eliminates that
variable t. In the kernel the even value is divisible by t and
the odd value is arbitrary. Sending the former to the latter
by division by t with the Hom differential sign contracts
this kernel. The other differential terms anticommute with
the contraction or contribute zero, including the term with
yᵐ. Apply this one variable at a time with the tensor signs.
Thus evaluation at 1 in exterior degree zero modulo all tᵢ
identifies the cohomology in (4) with that of the Koszul
complex on yᵢ−Xᵢ on k[y]⊗X. This resolves X by eliminating
monic variables successively. Evaluation of (4) gives the
constant representatives of X there.

If U is bounded below in cochain degree, G(U) is a bounded
below complex of injectives, since the terms use Homₖ(A,−).
In particular

    RHom_A(k,G(U)) ≃ Hom_P•(E_y(k),U).                              (5)

Suppose U is finite over P with possibly finitely many extra
polynomial variables, all of cochain degree zero. Suppose
also that on Hom cohomology from E_y(A) and E_y(k) the extra
variables are polynomials in y. We get finite total cohomology
for G(U), by finite generation and the nullhomotopies of
tᵢ,yᵢ^{mᵢ} above. Similarly (5) has cohomology finite over
k[t], since yᵢ^{mᵢ} acts trivially, by the same factorization
identity or contraction on E_y(k).

Under these hypotheses the following two modifications of U
do not change G(U) in the singularity category.

* Restrict to (t₁,…,tᵣ)ᴺ U for any N, provided the relations
  on the extra variables are given by P-linear homotopies on
  U, as below. Those homotopies descend to the quotient. It
  has bounded cochain range, hence gives a bounded complex of
  injectives.
* Replace U by L⊗_P U, where L is the truncated Koszul
  resolution of the ideal (t₁,…,tᵣ) mapping to P. Explicitly
  e_I for a nonempty ordered subset has bidegree
  (|I|+1,−2μ|I|). Its differential removes one index i
  with coefficient (−1)^{position−1}tᵢ, stopping on
  singletons. The map α sends a singleton to tᵢ and other
  terms to zero. The cone is, up to signs, the full Koszul
  complex on the tᵢ tensored with U. Its (5) has finite
  total cohomology since all tᵢ act by zero there, and
  (5) for U has finitely generated cohomology over k[t].

In the first assertion a bounded complex of possibly large
injectives with finite total cohomology gives a perfect object
here. Indeed in both assertions (5) for the cone is bounded
and the cone has finite total cohomology. A bounded complex
of finite modules with this property has finite injective
dimension, by testing the minimal injective resolution on k,
so is perfect since A is self-injective.

## 3. A half-line of copies and its levels

For any X without a grading define the graded A-module

    X̂ = ⨁_{j≥0} X uʲ,          xᵢ(v uʲ) = Xᵢ(v)u^{j+lᵢ}.

The symbol u records degrees. All target copies in this
definition exist. The action on the quotient by uX̂ is
trivial on the radical. Denote that module by X⁰. Maps
induced from module maps act copy by copy.

Start with M=E_y(X̂). We give the details needed to use
§§3–5 of the grid proof in the present setting. Adjoin
u_{ij} and exterior η_{ij}, 0≤j<μ, of internal degrees
2ʲlᵢ and cochain degrees 0 and −1 respectively. These
polynomial variables are unrelated to the copy symbol u.
Write zᵢ=u_{i0}. Form J(M) with total differential

    ∂ = δ + ∑(u_{ij}−yᵢ^{2ʲ}) ι_{ij}
           + ∑ tᵢ Zᵢ(zᵢ,yᵢ) η_{i0}∧,

with tensor signs. Its square is W(z). For M finite free
over P, the augmentation J(M)→M_z setting η=0,
u_{ij}=yᵢ^{2ʲ}, yᵢ=zᵢ, is a homotopy equivalence over
k[z,t]. Indeed eliminate the binary-power variables first,
then yᵢ. For an equation a=0 with its own exterior η,
the kernel has terms aV and ηV and is contracted by
av↦ηv, zero on ηV, with η placed first. Each projection
splits on graded terms. This also gives naturality on
closed maps and compatibility with the ordinary tensor
identification J(L⊗M)=L⊗J(M).

For an element v of a fixed homogeneous free basis of M,
of cochain and internal degrees a,c, assign the weight

    −c−μa−s₂(β)+|H|         to v y^β η_H,       0≤βᵢ<q,

where s₂ sums binary digit sums. Extend unchanged to multiples
over R=k[tᵢ,u_{ij},yᵢ^q]. Thus tᵢ also contributes zero
by the bidegree formula. In particular the part −c−μa
for a generator on copy j with ε indices I is

    −j + ∑_{i∈I}(μ−lᵢ).

Let U_p be the sum of the R-summands of weight at least p.
Set

    U_p⁻=U_p∩∂⁻¹U_p,          U_p⁺=U_p+∂U_p.

Both are curved submodules, finite over R since only finitely
many copies enter U_p and R is noetherian. Apply G using z
in place of y. The map from minus to plus becomes a
quasi-isomorphism. In the quotient the graded submodule
U_p/U_p⁻ and its differential image are complementary, so
sending the differential image back contracts the quotient
since ∂²=W(z). The freeness of E_z(A) on graded terms
suffices to pass to Hom.

Put u_{iμ}=yᵢ^q, η_{iμ}=0. Exterior multiplication by

    (u_{ij}+yᵢ^{2ʲ})η_{ij}−η_{i,j+1}

preserves U_p by the digit sum inequality. Its anticommutator
with ∂ is u_{ij}²−u_{i,j+1}, so it also preserves U_p⁻
and U_p⁺. Thus the extra variables on Hom cohomology are
powers of zᵢ, with the homotopies required in §2.

Use X_p for the object G(U_p⁻) in the singularity category,
with transitions X_{p+1}→X_p. For all sufficiently negative
p we have an exact sequence of curved modules

    0 → U_{p+1}⁻ → U_p⁻ → J(E_y(X⁰)) → 0.                           (6)

The first map multiplies the copy symbol by u, internally
shifting by one. Its image is exactly the intersection with
positive copies, since ∂ commutes with that shift and
multiplication by u lowers every weight by one. The last
map projects to copy zero. It is surjective since the entire
zeroth copy and all terms of its differential lie in U_p
for sufficiently negative p. This uses a bounded list of
monomials in the formula for ∂ and finite digit sums on
the chosen basis. This sequence splits over R on graded
terms by including the zeroth copy. The same statements
hold for plus, since at these cuts the entire copy zero
and its differential lie in U_p. To check the kernel for
plus, in an expression v+∂w first remove the copy-zero
part of w by absorbing its differential into v.

Consequently (6) remains exact with each term multiplied
by (t)ᴺ, or tensored with L. After G these give the
corresponding diagrams of §1. The third term of (6)
identifies naturally with X⁰ by augmentation and (4).
The internal degrees are forgotten after taking G. The
shift of copies in (6) is distinct from the transition
X_{p+1}→X_p used to slide traces.

## 4. An interval condition on maps

Use T=k[y]/(y₁^q,…,yᵣ^q), with monomial order function

    ord(y^β)=∑ βᵢ lᵢ−s₂(β).

Write D_s for the ideal on monomials of order at least s.
The nonzero intervals N_s=D_s/D_{s+b} form a finite list
of A-modules, since multiplying by yᵢ^{mᵢ} raises order
by at least 2μ−s₂(mᵢ) when it survives.

Suppose f:X→Y satisfies the following condition for each s.

    Ext_Aⁱ(DₖN_s,f)=0     for all sufficiently large i,                (7)

where Dₖ is vector space duality. Then for all sufficiently
negative p there are compatible maps X_p→Y_{p+b}, commuting
with transitions, which on diagrams (6) induce f⁰:X⁰→Y⁰.
We give the details, including the effect of the bottom copy.

The complex E_y(X)⊗_{k[y]} N_s for ungraded X computes
Ext_A^{a+r}(DₖN_s,X) in cochain degree a. Indeed the diagonal
bimodule resolution for one truncated variable uses the
alternating maps difference and divided power difference Z.
It is exact since the cokernel of the difference is the
diagonal, the product is zero and the m multiples of Z by
1,x,…,x^{m−1} are independent, by their coefficients in
the other variable to exponent m−1. Tensor these resolutions
over k and apply to DₖN_s, using one-sided projectivity and
the splitting on that side. Applying Hom into X gives
exactly the displayed complex. For one variable its first
term uses ε in degree −1, then the even generator in
degree 0, then successive t multiples. Choose the sign of
the difference accordingly. For several variables this is
the tensor totalization with the usual shift signs, which
can equivalently be fixed by shifting each individual
resolution before tensoring.

For monomials y^α in a P-linear homogeneous map of cochain
degree h and internal degree zero, the change of weight
on a term with exponent β is

    ∑αᵢ lᵢ − μh + s₂(β) − s₂((β+α) mod q),                          (8)

including possible powers of t since their contribution
cancels. This is at least −μh, and at least μ−μh when
a coordinate reaches q, by adding one unit at a time.

Reduce δ modulo all yᵢ^q and apply the resulting δ̄ separately
on each copy indexed by a monomial in u_{ij},yᵢ^q and by η_H.
Keep the t variables with M. Then

    (∂−δ̄)U_p ⊆ U_{p−C}.

The carry terms in (8) lose nothing. Each contraction in
the auxiliary diagonal costs at most two and Zᵢ costs at
most mᵢ−1 digits.

Take x∈(t)ᴺ U_p⁻ with N large. In any of the separate copies
take a fixed original cochain degree a and internal degree c
including β and the t variables. Then a≥2N−r, and for
the coefficients of x one has

    ord ≥ s = p+c+μa−|H|.

Since δ̄x has weight at least p−C, its coefficients there
have order at least s+μ−C=s+b, increasing the cochain
index by one. We have a cycle in the interval complex.

For s with N_s≠0, this portion of the interval complex,
in degrees a−1,a,a+1 and internal degree c, is the
ungraded interval complex there. In fact in each such
degree a′, a term with ε indices I, t powers and β in
the interval has a unique possible copy index

    j = c+μa′−∑βᵢ lᵢ+∑_{i∈I}(μ−lᵢ).

It is nonnegative for all sufficiently negative p, uniformly
in a, since s ranges over a finite set and β is bounded.
Forgetting j identifies the differentials and maps. Thus
(7) gives a primitive for the image of every such cycle.
Lifting the primitives back with coefficients of order
at least s yields y∈U'_{p+μ}, where primes refer to Y,
with

    J(E_y(f̂))x − δ̄'y ∈ U'_{p+b}.

Empty intervals simply need no primitive. Since ∂'−δ̄'
costs at most C, the actual map restricts to

    (t)ᴺ U_p⁻ → (U'_{p+b})⁺.

This is a closed map independent of the primitive choices.
Use §2 to invert the restriction of the source and the
minus-to-plus comparison of the target after applying G
and passing to the singularity category. All these operations
are compatible with the transitions and (6), including
the inversions in the category of arrows by §1. On the
bottom quotient this map is the original map of the
zeroth copies by (4) and the augmentation. This proves
the assertion.

## 5. Lifting the trace partner

For an arbitrary g:Y→ΩX with ungraded modules we need
compatible maps

    Y_p → X_{p−ω+μ}[−1].                                             (9)

In P_X write j_X g=∑ x^α⊗g_α with standard monomials.
Lift to a map g̃ from Ŷ to P_{X̂} by

    v uʲ ↦ ∑ x^α ⊗ g_α(v) u^{j+ω−∑αᵢlᵢ}.

The exponents are all ≥j. The map has internal degree ω
and is A-linear, since multiplying by xᵢ increases the
degree of each surviving monomial by lᵢ. Multiplication
π_{X̂} kills the result since every term then lies on
copy j+ω and π_X j_X g=0. On passing to the zeroth
copies of Ŷ and of the **label space** X̂ of P_{X̂},
the induced map is

    Y⁰ → P_{X⁰},            v ↦ w⊗g_w(v),                            (10)

where g_w denotes the coefficient of w. It lands in ΩX⁰.

On E_y(P_{X̂}) choose homogeneous nullhomotopies Hᵢ for
tᵢ as in §2. They have bidegree (1,−2μ) and can be taken
on the A factor alone, independently of the label space.
For I in increasing order let H_I be the corresponding
ordered product. On L⊗E_y(Ŷ) define

    φ(e_I⊗v) = (−1)^{|I|−1} E_y(π_{X̂}) H_I E_y(g̃)(v).

This is closed of cochain degree −1 and internal degree ω.
Indeed the commutator with H_I removes each index i with
the signed coefficient tᵢ, which cancels the L differential,
and the singleton remainder vanishes by π_{X̂}g̃=0.

Apply J with the tensor signs. On each summand e_I the
weight change between the original M generators, ignoring
the e_I, is at least

    −ω+μ|I| ≥ −ω+μ.

This follows from (8) with the additional internal offset
ω−2μ|I| and original cochain change |I|. Thus the map
sends L⊗U_p into the indicated target cut. It sends
L⊗U_p⁻ into the minus cut since it is closed and the
differential of L⊗U_p⁻ stays there. Inverting α as in
§2 gives (9), commuting with the transitions and giving
a map of the diagrams (6), with all copy shifts respected.

For precision, on the quotient by positive copies this is
the map to the syzygy in (10) up to a universal sign.
Indeed the quotient calculation of φ uses g̃ and π
only through their zeroth-copy maps, since both preserve
positive labels and H_I acts independently of those
labels. The augmentation of J reduces to the calculation
with E alone. Without the projection E(π) the same formula
for φ gives a nullhomotopy of E(w⊗g_w) composed with α,
by the singleton calculation. The degreewise exact
sequence obtained by applying GE to

    0 → ΩX⁰ → P_{X⁰} → X⁰ → 0

is naturally identified with this sequence in the derived
category by (4). Hence the connecting map composed with
the projected homotopy gives precisely the map into the
kernel composed with α, up to the connecting sign. This
is the usual lift-and-differentiate formula, and the
connecting map is invertible in the singularity category.

## 6. Removing one copy

Let f:X→Y be a composite of d+1 maps satisfying (7). Fix
g:Y→ΩX. By (3), §§4–5 give maps

    z_p:X_p→X_{p+1}[−1]

for all sufficiently negative p, using transitions to reduce
the gain to one. Write a_p:X_{p+1}→X_p for the transition.
By compatibility with transitions and cyclicity,

    tr_{X_p}((Ωa_p)z_p)
      = tr_{X_{p+1}}(z_p a_p)
      = tr_{X_{p+1}}((Ωa_{p+1})z_{p+1}).

On the other hand these two trace arguments come from a
single morphism on the inclusion in (6) in the singularity
category of arrows. Indeed all constructions were compatible
with (6) there, including the transition itself, which gives
the identity on the bottom quotient. By (2) the difference
of the traces is the trace on the bottom quotient. By (10)
and §4 this last trace equals

    ±Trₖ(g_w f) = ±tr_X(g f),

using (1). Thus f is stably zero by nondegeneracy.
This also shows why the proof works in positive characteristic.
No division by the length of a finite cover occurs.

## 7. Turning the vanishing into dimension bounds

Let T₀ be the sum of the DₖN_s. For each finite X the
graded vector space Ext_A^*(T₀,X) is a finitely generated
k[t]-module by the complexes in §4. The polynomial action
is by precomposition with self-extensions of the test
modules. Indeed lowering the corresponding periodic
resolution index by two, zero when the index is less than
two, gives a degree-two chain map on the resolution of
each test module. Its Hom action is multiplication by tᵢ.
Take generators of the strictly positive part, a finitely
generated submodule.

Use representatives of these generators to form the
evaluation from a finite sum of shifts of summands of T₀ to
X in the stable category. The next map in the triangle
satisfies (7), since it kills the generators and therefore
all positive Ext by precomposition. Repeat d+1 times,
using module representatives. The composite vanishes by
§6. By the octahedral axiom its fibre belongs to the
(d+1)-fold extension closure of shifts of add T₀. Since X
is a summand of that fibre, this proves the stable upper
bound.

For the Oppermann bound take any lattice over a polynomial
parameter ring S in h>d variables. Use the same complexes
for Ext from T₀ to this family. The total modules of
cochains, cycles, boundaries and cohomology, summed over
the degrees, are finite over S[t]. By generic freeness
they are S-flat on a common nonempty principal open.
Consequently on that open the cohomology commutes with
arbitrary base change to finite-length parameters and
takes short exact sequences of them to short exact sequences
in every degree. The connecting maps of the specialized
lattice in the stable category therefore satisfy (7), also
after any fixed shift since (7) tests only high degrees.
Any product of h such maps is zero by §6. This excludes
an Oppermann lattice by the [rectangular thickening
criterion](../../auslander-questions/notes/2027-01-01-022852-detecting-oppermann-lattices-on-the-diagonal.md),
or directly by factoring the top Koszul class into short
exact sequences at each closed point of this open.

The vanishing in §6 concerns high Ext out of a fixed
finite list. The use of syzygies of that list in the
stable evaluation is essential to this argument. We have
not constructed finite additive resolutions of the same
length.
