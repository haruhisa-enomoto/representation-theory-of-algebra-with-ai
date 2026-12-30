# Relative cohomology of sphere families and embeddings of whole module categories

Date: 2026-12-26T17:43:33+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

For a sphere with a marked point the relative cohomology has
just the orientation line. For a family of such spheres this
line can have monodromy. We construct an ordinary finite algebra
from the family and an exact functor from representations of
the base. The functor preserves all ordinary derived maps.
In the singularity category two more lists of maps appear,
twisted by the orientation system and its inverse.

The motivating question here is which usual categories of
coefficients can be recovered in the singularity category
by taking all the maps of nonnegative degree. In particular
one can recover all extensions between all modules of an
incidence algebra. A projective of the base gives an ARC
counterexample. The [single-object calculation](2026-12-26-173657-negative-powers-of-the-period-compute-the-extra-singular-maps.md#5-all-degrees-for-the-relative-suspension)
is the case of a base consisting of one point.

## 1. The geometric statement

Use finite left modules over finite-dimensional algebras over a
field k containing q of infinite
multiplicative order. Let J be a nonempty finite poset. At i∈J
take a finite poset E_i, a point x_i and the following data.

* Each |E_i| has the k-cohomology of an a-sphere for a common
  odd a≥3.
* For i≤j take order maps f_ij:E_j→E_i carrying x_j to x_i,
  composing strictly and preserving identities. Require that
  pullback on top cohomology be nonzero.

Let B=kJ. The lines Hᵃ(E_i,k) and these pullbacks give a
rank-one local system ℓ on J. Write L for pointwise tensor
with ℓ, an exact autoequivalence with inverse tensor by the
dual local system. Put n≥2 even and d=a+n−1. Write O_B(V,W)
for RHom_B(V,W), I_B(V,W) for RHom_B(V,B)⊗ᴸ_B W, and S_B(V,W)
for the cone of evaluation I_B→O_B, computing singular maps.

**Theorem.** There is an ordinary finite-dimensional algebra Δ
and an exact functor Ψ:B-mod→Δ-mod, fully faithful on bounded
derived categories, with bounded regular duals on the image.
For modules V,W one has additively

    S_Δ(ΨV,ΨW) ≃ O_B(V,W)
        ⊕ ⊕_{m≥0} O_B(V,L⁻¹ W)[a−2+md]
        ⊕ ⊕_{m≥0} O_B(V,L W)  [n−2+md].                               (1)

Here [b] shifts cohomology in degree j to degree j−b. The first
summand is the ordinary comparison with its given composition.
We specify the groups of the other summands, without a splitting
assertion on products.

* For a nonzero projective V, a sufficiently high syzygy of
  ΨV violates ARC. For n>2, all the endomorphisms of that
  projective survive as exactly the singular endomorphisms.
* If a,n>gldim B+2, the comparison after Ψ identifies all
  nonnegative derived maps of all B-modules with their singular
  maps. In particular every module V≠0 with zero positive
  self-extensions gives an ARC example. When ℓ is trivial the
  latter assertion already holds with a,n≥2.

Indeed (1) gives the vanishings. In all these assertions the
identity survives. After taking the indicated syzygy there is
zero positive regular Ext, whence positive ordinary self-Ext
agrees with positive singular self-maps. This uses the triangle
for I,O,S and dimension shifting. One bound valid simultaneously
for all B-modules is given below.

The construction will use the [coefficient theorem for diagrams](2026-12-25-212536-euler-characteristic-zero-realizes-diagrams-of-local-systems-inside-singularity-categories.md#1-the-precise-statement),
with the [Euler characteristic zero covers](2026-12-25-212134-covering-a-finite-space-when-its-euler-characteristic-vanishes.md#1-the-finite-condition)
of the individual fibres. If the fibres are joins of polygonal
circles the explicit [arc covers](2026-12-26-172028-two-maps-to-and-from-a-product-of-odd-spheres.md#2-one-model-for-both-purposes)
suffice, regardless of what the maps f_ij do to these arcs.
The choices in the proof yield (1) for any such family. We do
not assert that its ordinary algebra is determined by ℓ.

## 2. A criterion in terms of exact functors

Here are the algebraic hypotheses giving (1). They involve no
posets. Let B,S be finite-dimensional algebras of finite global
dimensions b,s. Take another finite-dimensional algebra R and
exact k-linear functors

    B-mod  ──F──→  R-mod  ──P──→  S-mod,

with PF fully faithful on bounded derived categories. Take exact
autoequivalences L of B-mod and D of R-mod with D F≅F L⁻¹.
Assume a≥2 and the following properties.

1. There is an a-extension α:Id_R→D[a] of exact functors, zero
   after applying P on the left in Extᵃ(P,P D). For all modules
   V,W the map

       O_B(V,L⁻¹ W) ⊕ O_B(V,W)[−a] → O_R(FV,D FW)                       (2)

   is an isomorphism, using F on the first summand and composition
   with α on the second. Equivalently test on the graded groups.
2. For all modules V,W we have I_R(FV,FW)=0 and
   top O_R(FV,R)≤h with h≥0. The top is the highest nonzero
   cohomological degree, with value −∞ for the zero complex.

Then (1) holds with any n≥2 for which d=a+n−1 is even, and
any q∈k* such that all [m]_q=1+q+⋯+q^{m−1} for m>0 are nonzero.
The regular bound for ΨV is at most

    max( h+n, a+b+1, s+n+1 ).                                         (3)

We give the construction and proof. Two ordinary categories of
diagrams are needed, one to represent V with its image FV and
the other to compute extensions relative to P.

### The category of maps into F

Use the algebra A with modules

    (U,V, U→F V),             U∈R-mod,  V∈B-mod.

In fact F is tensor with the R–B bimodule M=F(B) projective on
the right. Its left adjoint is tensor with N=Hom_{Bᵒᵖ}(M,B),
a B–R bimodule projective on the left. Thus A is triangular
with diagonal R,B and lower left block N. Write r for restriction
to R and put

    E V = (F V,V,1).

This exact functor is right adjoint to restriction to B, so
O_A(EV,EW)=O_B(V,W). Restriction r induces an equivalence on
singularity categories. Indeed r preserves projectives. Its
section U↦(U,0,0) takes projectives to modules of projective
dimension at most one by the projective columns of A, and the
projection to the section of r has kernel supported at B.
Every such kernel is perfect since B has finite global dimension
and insertion there preserves projectives.

Under these identifications the map from O_A(EV,EW) to the
singular maps is F followed by localization. Assumption 2
identifies the latter singular maps with O_R(FV,FW). Using
(2) with W replaced by L W and taking the fibre gives

    I_A(EV,EW) ≃ O_B(V,L W)[−a−1].                                     (4)

For the regular bound first test (FV,0,0). If Q resolves FV by
projectives, the termwise sequence

    0 → (0,N⊗_R Q) → (Q,N⊗_R Q,1) → (Q,0) → 0

uses the adjoint form of the comparison. The first two terms
are complexes of projectives. Mapping into A tests O_R(FV,R)
and O_R(FV,F(N⊕B)), the latter costing one degree. The bound
on the latter before the shift is a+b by (2). The exact sequence
with kernel (0,V) from EV to (FV,0) now gives

    top O_A(EV,A) ≤ max(h,a+b+1).

### The category of complexes ending with P

Use the [complexes of the relative calculation](2026-12-26-162315-relative-self-extensions-as-the-self-extensions-of-one-module.md#2-the-two-terms-of-the-relative-calculation)
over the algebra C,

    U₀ → ⋯ → U_{n−1},             P U_{n−1} → Z,

where the U_i are over R, Z is over S and successive maps
compose to zero, applying P at the last step. Let H₀ be the
stalk at zero and G₀ the last disk, with entries U,P U and
identity comparison. Write

    H = H₀ r,                 G = G₀ D r.

Both are exact and preserve perfect complexes. Indeed G₀
preserves projectives. Resolve H₀ using the disks and a last
stalk on P as in the cited calculation. On a projective of R
only the last term may require a further projective resolution,
of length at most s.

For T=O,I the two end positions give

    T_C(H₀ U,G₀ U′) ≃
        fib( T_R(U,U′) → T_S(PU,P U′) )[1−n].                           (5)

For O this is the two-column disk calculation. To include I
when P takes projectives only to perfect complexes, use the
same finite disk sequence in the source. Each disk functor
and the last stalk are induction from the corresponding
position. The regular C-module restricted to a position is
perfect there. Its pieces are copies of R, respectively S and
P R. The [adjunction for I](2026-12-26-173657-negative-powers-of-the-period-compute-the-extra-singular-maps.md#proof)
therefore holds at each induction by evaluating the derived
dual on that restricted column. As in the ordinary calculation
only the last disk and last stalk contribute, with the map
given by P followed by the structure map. This proves (5).

By assumption 1, the extension α lifts by (5) for O to a
d-extension

    c : H → G[d]

of exact functors. More precisely first do the disk calculation
with the regular R-bimodule, retaining its right action, then
precompose with r. The right-projective bimodules used to
describe exact functors have the same Ext as in the whole
bimodule category by resolving by free bimodules. The map to
the last column on these Ext groups is composition with P.
This is the [lifting argument for relative self-extensions](2026-12-26-162315-relative-self-extensions-as-the-self-extensions-of-one-module.md#classes-on-the-functors-themselves)
with target D instead of the identity. It uses exactly Pα=0.
Projection from the last disk to the penultimate stalk takes
the lifted class, after removing the first n−1 disk steps,
to α.

Now take the arrow G⊕H out of A into C. The period substitution
on the arrow is the matrix

    ( t     c  )
    ( 0    q t ).

Use [the lift with the cycle property](2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#2-constructing-a-lift)
to give its ordinary diagram algebra Δ. Apply [the construction
for a pair of functors](2026-12-26-173657-negative-powers-of-the-period-compute-the-extra-singular-maps.md#4-testing-a-functor-by-composition-with-one-extension)
to the modules EV. Thus ΨV has stalks on EV and G EV, with
the projection (1,0) as comparison.

### All maps and the regular bound

In the ordinary fibre of (5) for U=FV,U′=D FW the first summand
of (2) goes isomorphically to the target by full faithfulness
of PF, and the second goes to zero by Pα=0. Consequently
composition with c gives the isomorphism

    O_A(EV,EW) → O_C(H EV,G EW)[d].

Indeed projection from the fibre reads precisely the second
summand by the preceding construction. This proves full
faithfulness by [formula (8)](2026-12-26-173657-negative-powers-of-the-period-compute-the-extra-singular-maps.md#4-testing-a-functor-by-composition-with-one-extension),
first on all modules and then on the bounded derived category.

For I the first term in the fibre (5) is zero by assumption 2.
Its second term is O_B(V,L⁻¹ W) by full faithfulness of PF
and finite global dimension of S. Therefore

    I_C(H EV,G EW) ≃ O_B(V,L⁻¹ W)[−n].                                  (6)

The map χ_I in [formula (9)](2026-12-26-173657-negative-powers-of-the-period-compute-the-extra-singular-maps.md#4-testing-a-functor-by-composition-with-one-extension)
is zero. Indeed applying H on finite-support maps factors through
applying r, with target I_R(FV,FW)=0. Both r and H₀ preserve
perfect complexes, so these operations compose. One can see this
on projective resolutions by applying r first, then applying H₀
and replacing images of projectives by bounded complexes of
projectives. Now (4) and (6) give (1) directly. The power −1
gives the m=0 term with L⁻¹.

Finally the regular test is unchanged by the period substitution.
Use the presentation by two inductions before that operation.
At A the test is the one for EV above. At C one tests H₀ FV
against C, G₀ D R and H₀ R, at a cost of one degree. In the
disk resolution of H₀ FV all the original positions test against
projective R-modules or zero, costing at most n−1 additional
degrees. In the last position the test is over S at shift n.
This proves (3) and the algebraic criterion.

## 3. The orientation class of a pointed family

Return to the geometric hypotheses. Make the finite poset E
with points (i,y), y∈E_i, and

    (i,y) ≤ (j,z)    if    i≤j and y≤f_ij(z).

Write p:E→J for projection and u:J→E for the section given by
the x_i. Work first with ordinary scalar representations.
We show that there is a unique class

    α₀ ∈ Hᵃ(E,p*ℓ⁻¹)

restricting to zero by u and to the identity in ℓ_i⊗ℓ_i* on
each fibre. Cohomology on these posets means Ext from the
constant. For all B-modules V,W, pullback and multiplication
by α₀ give an isomorphism

    O_B(V,L⁻¹ W) ⊕ O_B(V,W)[−a] → O_{kE}(p*V,p*L⁻¹ W).                 (7)

No local constancy of V or W on J is needed.

Indeed p* is exact with right adjoint p_* taking sections on
each fibre. At i this adjunction follows by pulling the projective
B1_i back to the induction of the constant on E_i. Induction
uses exact pullbacks along the f_ij. Thus restriction to a
fibre preserves injectives. The two nonzero rows of R p_* p*W
are W and L W, in degrees zero and a. The structure maps on
the second row use f_ij* on the line and the given maps of W.
This follows by restriction of sections along f_ij and passing
to cohomology, or by the same calculation with the projectives.

Evaluation at the section gives a natural retraction

    W → R p_* p*W → W.

For example, evaluate sections of an injective resolution at
the x_i. The evaluations commute by f_ij(x_j)=x_i. The fibre
of the retraction has just the second cohomology row, so is
L W[−a]. Apply this first to W=ℓ⁻¹ and take maps from the
constant, shifted to degree a. In the fibre the identity of
the constant gives exactly α₀. This proves existence and
uniqueness with the two stated normalizations.

Represent α₀ by an extension of the constant. Tensor pointwise
with p*W. The resulting map p*W→p*L⁻¹ W[a] restricts to zero by
u. Its adjoint lands, after shifting, in the fibre just computed
for L⁻¹ W and is an isomorphism onto that summand since it gives
the identity on every fibre in degree a. This proves (7).
In particular any failure to choose compatible bases for the
top lines is accounted for by tensoring with ℓ⁻¹.

## 4. Changing the coefficients and retaining the section

We describe exactly how to keep a functor playing the role of
restriction along the section. Each E_i has Euler characteristic
zero since a is odd. Apply the [coefficient theorem](2026-12-25-212536-euler-characteristic-zero-realizes-diagrams-of-local-systems-inside-singularity-categories.md#2-the-combinatorial-instructions)
to this diagram, using the Kronecker module with a twisted
differential, as in [the short verification](2026-12-26-164037-periods-on-a-cut-of-a-finite-space.md#one-familiar-input-for-3).
It gives an algebra R, a poset D₀ with an order map w:D₀→E,
and an exact functor

    Φ : kE-mod → R-mod,           F = Φ p*.

The functor Φ pulls back by w and then tensors pointwise
with the modules at the labels. On scalar diagrams locally
constant in each fibre it preserves all ordinary maps, also
upon passage to the singularity category. In particular (7)
is preserved and I_R(FV,FW)=0. All these modules have regular
bound h equal, for example, to the maximum number of labels
at a point plus the maximum length of a strict chain in D₀,
by the [bounds on induced modules](2026-12-25-212536-euler-characteristic-zero-realizes-diagrams-of-local-systems-inside-singularity-categories.md#5-high-syzygies).
Write D for tensoring R-modules pointwise with w*p*ℓ⁻¹, an
autoequivalence since the coefficient functors are k-linear.
Then D F=F L⁻¹. Pull back the extension for α₀ by w and tensor
pointwise with the variable R-module. This gives α as in (2).

The remaining detail is that the old section u need not be
a section in the indexing poset of R. For that reason the
algebra S of §2 will generally be different from B. Recall
the poset of triples in the coefficient theorem,

    J′ = { (i,m,j) | i≤m≤j in J },

ordered with the two outside entries increasing and the middle
one decreasing. Write π:J′→J for the first coordinate. Take
S=kJ′. The poset D₀ over a triple uses a covered replacement
Q_j of E_j. Write r_j:Q_j→E_j for its retraction and s_j for
the section. On a strict comparison of indices j<l the new
map is s_j f_jl r_l. On equal indices it is the identity.
Thus there is an order map v:J′→D₀ taking the point s_j(x_j)
at (i,m,j). Moreover w v=u π.

On a module over R evaluate each of its label factors at the
chosen line idempotent, then restrict the resulting scalar
diagram to v. This gives an exact functor P:R-mod→S-mod.
Indeed evaluating every factor on the two sides of a comparison
gives a map of vector spaces, since comparison functors keep
the common factors, evaluate on lost ones and insert the fixed
module on new ones. The latter has the chosen one-dimensional
evaluation. These maps compose. Therefore

    P F = π*,                     Pα = 0 in Extᵃ(P,P D).

For the second assertion, after P the extension of functors is
tensoring P with π* u* of the extension representing α₀.
The latter represents zero, and pointwise tensor is an exact
construction into exact functors.

For completeness π* is fully faithful on bounded derived
categories. Test a projective B1_i against the injective
supported on the lower set at l. After pullback the source
is constant on the upper set of triples with first entry at
least i and zero elsewhere, hence is induction from this upper
set. The target restricts there to the constant on the lower
set with first entry at most l extended by zero. The derived
maps are therefore the cohomology of

    { (j,m,t) | i≤j≤l,   j≤m≤t }.

Indeed the chain resolution of the constant uses the value
at the last vertex, so all contributing chains stay in this
set. It is empty if i is not below l. Otherwise it contracts
by three successive pointwise comparisons of order maps
replacing first j by i, then m by i, then t by i. This gives
exactly the original maps by pullback, including the nonzero
degree-zero map. Use finite projective and injective resolutions
on J. This verifies the last hypothesis of §2 and proves (1).

## 5. Detecting the twisting

Take J the face poset of a polygonal circle. Take all fibres
equal to a pointed sphere poset. On all comparisons except one
use the identity. On that last incidence use reflection, fixing
the point. For example take the boundary of an (a+1)-simplex,
swap two vertices and mark a third. Equally one may reflect one
polygon in an iterated join and choose the marked point fixed
by that reflection. No strict comparisons compose on this J.
For characteristic other than two, ℓ has monodromy −1.

Let V be the constant line and W=ℓ. All ordinary derived maps
from V to W vanish. Indeed sections on a spanning path of the
polygon determine one scalar and the remaining equation is
multiplication by −1−1. The two-term cochain calculation then
gives zero kernel and cokernel. The singular maps from ΨV to
ΨW, however, contain both lists in (1), each formed from the
two ordinary cohomology groups of the circle, since ℓ² is trivial.
In the self-calculation of V the opposite occurs. There are no
extra summands, since both twists are ℓ. This shows why the
parameter matters even though the fibre dimension and the
ordinary categories in (1) are unchanged.

Taking a projective at any vertex of J, instead of these local
systems, gives the promised ARC examples. The proof also permits
all other nonzero degrees on the top cohomology lines whenever
they are realized by the stated order maps. The two twists in
(1) come from different operations, the restriction to the
marked points in (6) and the reduced cohomology in (4).
