# A fully faithful lift through degree three is a periodic partial diagonal

Date: 2026-12-16T17:24:23+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let A be a split basic finite-dimensional directed algebra over a
field k. Use left modules, and let

    F=C⊗_A− : A-mod → A-mod

be exact, fully faithful and preserving Ext¹ isomorphically. Assume
all tensor powers of C are right projective generators. We use the
same F on all modules and its extension to complexes. Write

    Q=Hom_{right A}(C,A),       Γ X=Q⊗ᴸ_A X⊗ᴸ_A C,
    A_s=End_{right A}(C^{⊗s}),  E=colim_s A_s.

The maps in the system for E tensor with C on the right. The
shift R on E-bimodules tensors on the left and right with mutually
inverse Morita bimodules. On the left use the colimit of right
module maps C^{⊗s}→C^{⊗(s+1)}, on the right the reverse maps,
with the same operation to advance. For positive multiplicities
these are weights 1 and −1 of the ordinary Leavitt algebra
[of the orbits](2026-12-16-131837-restoring-invertibility-and-an-exact-calabi-yau-algebra-of-the-orbits.md).

By a **partial diagonal** over a ring D in this note we mean a
complex of finite projective D-bimodules in homological degrees
0,…,3, with H₀≃D and H₁=0. Here and below finite projective means
finitely generated projective over the enveloping algebra. We allow
both H₂ and H₃. Isomorphisms of complexes are in the derived category.

**Theorem.** For each integer l>0 the following are equivalent.

1. There is a proper enhanced k-linear triangulated category with
   bounded t-structure and heart A-mod, with no maps between heart
   objects in degrees >3, and with a fully faithful enhanced
   endofunctor acting by F^l there.
2. There is a finite triangular semifree connective dg algebra L,
   with H⁰L=A and generators in degrees 0,−1,−2 over the vertex
   fields, and a matrix substitution on unshifted vertex sums
   inducing F^l on cohomology, fully faithful on all of D(L).
   The degree-zero quiver can be taken to be the ordinary quiver
   of A.
3. There is a partial diagonal X over A with Γ^l X≃X.
4. There is a partial diagonal P over E with R^l P≃P.

In 2 we take the degree-zero quiver directed. One can prescribe
**any** X of 3 as the reduction A⊗ᴸ_L A. The isomorphism of 3
can be prescribed up to normalization in degree zero. One can
likewise prescribe any P of 4 as the reduction E⊗ᴸ_B E at
infinity, where B is the dg algebra of infinite predecessors for
the lift.

For the original five levels such complexes exist and **every**
one in 4 has nonzero H₂, even over the infinite ring and allowing
arbitrary period. Over finite fields one can replace the periodicity
question for some l by a boundedness question on ranks. Finally,
under ordinary recognition tests and unimodularity, any of these
conditions for **some** l supplies a finite-dimensional counterexample
to Gorenstein symmetry (§5).

## 1. The diagonal of an enhancement

For 1 ⇒ 3 use the [connective dual presentation](2026-12-16-115112-the-quotient-on-finite-valued-functors-and-the-telescope-obstruction.md#1-the-dual-category-has-a-connective-presentation)
from the finite category on its simples. Idempotents split by the
bounded t-structure, or one can take the idempotent completion and
use truncations. The presentation identifies the category with
D_fd(L) for a finite triangular semifree L. The graded generators
are dual to simple maps of degrees 1,2,3, in degrees 0,−1,−2
respectively. The equivalence matches the hearts since it matches
their simples. Thus identify H⁰L with A, using the chosen
identification on the heart and the corresponding projective
covers. By the [reduced diagonal calculation](2026-12-12-182446-a-single-reduced-diagonal-proves-the-transfer.md),
X=A⊗ᴸ_L A is a partial diagonal.

For complexes of finite A-modules U,V, restricting along L→A by i,

    RHom_L(i U,i V) ≃ RHom_A(X⊗ᴸ_A U,V).                              (1)

Let φ be the endofunctor in 1. There is an enhanced equivalence
φ i≃i F^l. Indeed φ i is determined on per A by its value on A
with the right A-action. This L-A-bimodule has homology only in
degree zero, so is the bimodule C^{⊗l} with the prescribed actions
by the heart calculation. This proves the assertion since A has
finite global dimension. Full faithfulness gives an equivalence
on (1) with the same expression for F^l U,F^l V. By adjunction
the latter has Γ^l X in place of X. Evaluating at A,DA with
their endomorphism actions, where D is k-duality, gives the
equivalence X≃Γ^l X of bimodules after dualizing.

Condition 2 directly gives 1 by taking D_fd(L). Smoothness follows
from the finite word resolution and implies properness of this
category. The simple-pair tests on the reduced diagonal give the
degree bound. This also gives 3 by the actual substitution
comparison in the reduced diagonal calculation.

## 2. Building an action from an isomorphism of ordinary complexes

Here is 3 ⇒ 2. All the choices in this section involve only finite
linear algebra after the isomorphism is supplied.

Take X minimal by removing contractible summands. Present
A=kΔ/I on its ordinary directed quiver, with admissible ideal I.
Write J for the arrow ideal in kΔ. Use a generator from a to b
for a symbol [a,b]=Ae_b⊗ₖe_a A. There is a model

    W → Q₂ ⊕ H → Q₁ → Q₀,                                              (2)

where Q₀,Q₁,Q₂ are the vertex, arrow and minimal relation
projectives. The second differential is the derivative of the
relations and zero on H. To verify this, the first two terms are
forced by H₀,H₁ and minimality. The vertex and arrow terms with
the endpoint difference present A. Their kernel at the arrows
identifies with I/I² by the derivative: tensor the word resolution
over kΔ on both sides with A, and compute Tor₁^{kΔ}(A,A) also
from I→kΔ→A. Lifting a relation to the cuts of its word gives
the derivative in this identification. The derivative entries
are radical since I⊂J². Representatives of a vertexwise basis
of I/(JI+IJ) give the projective cover of this kernel and generate
I by nilpotence of J. Thus the projective in degree two surjecting
onto the kernel splits as indicated after a change of basis. These
arguments allow unused projective summands in degree two and an
arbitrary differential from W into the kernel there.

Start with the free graded path algebra on the arrows and on
generators of degree −1 for Q₂ and H. Give these last generators
the relations and zero as differentials. Call the result L₁.
There is a natural identification

    H^{−1}L₁ = ker(Q₂ ⊕ H → Q₁).                                      (3)

As in the [cycle formula](2026-12-12-182446-a-single-reduced-diagonal-proves-the-transfer.md#free-quiver-and-relations),
a representative with one negative letter is sent to its derivative
with both coefficients reduced to A. This is the connecting
isomorphism H₂(A⊗ᴸ_{L₁}A)≃H^{−1}L₁, using the word resolution.
Choose representatives under (3) for the differential of each W
generator in (2), and adjoin these generators in degree −2 with
those differentials. For the resulting L, reduction of the word
resolution gives (2), because differentiating a coefficient next
to a negative letter contributes zero. The algebra is degreewise
finite by directedness of the arrows.

Now fix the isomorphism h:Γ^l X→X. We have H₀Γ^l X≃A by the
ordinary counit on H₀Γ^l A, since F^l is fully faithful on modules.
Equivalently test at A,DA by (1) over A. Normalize h to this
identification by multiplication on X by a central unit of A.
Both complexes are projective term by term, so use a chain map.

Write F^l by matrices of paths in A, and lift the entries of the
arrows arbitrarily to kΔ in the required corners. On degrees 0,1
of (2) the desired comparison is the contraction of matching vertex
copies and the derivative of the lifted entries. It has the required
map on H₀ and respects the endpoint difference by telescoping.
One may homotope h to precisely these two components: first lift
the difference on degree zero into X₁ by projectivity, then the
new difference on degree one into X₂ by H₁X=0.

For every degree −1 generator take any array of degree −1 elements
in L₁ with the required differential. Such arrays exist since each
substituted relation vanishes in A. The reduced derivative in degree
two and the given h₂ now differ by a map into (3). The generators
of Γ^l X₂ are just the matrix positions with their old endpoints.
Therefore one can add cycles entry by entry using (3) to realize
exactly h₂, preserving all differentials.

For a generator of W write expressions linear in the W letters
representing h₃, lifting path coefficients to kΔ. The discrepancy
in commuting with the differential is a degree −1 cycle in L₁.
Its value in (3) is zero by the remaining chain map square and the
product rule. Correct by a degree −2 primitive in L₁. The primitive
contains two degree −1 letters, so it does not change the reduced
derivative. This constructs the dg matrix substitution.

By the [reduced counit formula](2026-12-12-182446-a-single-reduced-diagonal-proves-the-transfer.md#the-comparison-on-cells)
the counit of its left adjoint, evaluated on the regular module
and reduced to A on both outer sides, is the map h just constructed.
The cone before reduction is cohomologically bounded above. Its
highest nonzero cohomology would survive reduction by connectivity,
so it vanishes. This gives full faithfulness on the unbounded
category. Notice why the three-step bound helps. After relations
there was just one cycle lifting problem, and its entire obstruction
space was the ordinary kernel (3).

## 3. Descending from infinity

Use J_s for Morita transport to A_s followed by induction on both
sides to E, derived throughout. We use

    J_s=R^s J₀,          J_s X≃J_{s+1} ΓX.                             (4)

These follow by cancelling matching projective generators in the
two slots as in [the partial resolution criterion, §§1,4](2026-12-16-170833-yoneda-finiteness-partial-diagonals-and-the-two-novikov-directions.md).
For d=1 or d=∞ let [−]_d retain homological degrees 0 through d
on connective complexes. The same reference proves

    Hom([J_s X]_d,[J_s Y]_d)
         = colim_m Hom([Γ^m X]_d,[Γ^m Y]_d).                          (5)

Here X,Y are finite connective perfect bimodules, and on the right
the transition applies Γ and truncates. These identities are natural
and compatible with composition. For d=∞ this is also just descent
of morphisms between finite projective complexes and their homotopies.
We have

    [Γ^m A]₁≃A,                 [J_s A]₁≃E.                           (6)

Indeed the counit for F^m induces the isomorphism through one by
the Hom and Ext¹ assumptions, testing on A,DA. The second assertion
follows by passage to E in Morita coordinates, or from the ring
epimorphism and first Tor vanishing in the same reference.

If X satisfies 3, put P=J₀ X. This has H₀=E, H₁=0 by (6) since
J₀ preserves lower bounds, and R^l P≃P by (4). Conversely every
P as in 4 is J_s Y for a finite projective complex Y of the same
length over A. Indeed all idempotents, differentials and equations
descend to some A_sᵉ. Since J_s Γ^l Y≃R^{−l} P≃P, (5) for d=∞
gives Γ^{m+l} Y≃Γ^m Y for all sufficiently large m, descending an
isomorphism, inverse and both identities. For d=1 we also have

    [J_s Y]₁≃E≃[J_s A]₁.

Again (5) descends this isomorphism and its inverse. By (6) this
gives [Γ^m Y]₁≃A for all large m. In particular X=Γ^m Y is the
required partial diagonal. We can make s+m divisible by l, whence
J₀ X≃P by (4). No assumption on the second Tor group was needed
to descend the first two homology groups.

Take the lift constructed from this X and let B be the colimit of
the right endomorphism dg algebras of the iterated substitution
bimodules, with B₀=L. We have H⁰B=E by cofinality. Moreover

    P ≃ J₀ X ≃ E⊗ᴸ_L E ≃ E⊗ᴸ_B E,             H₂P ≃ H^{−1}B.           (7)

Indeed each L→B_m is a homological epimorphism. Restriction is
fully faithful by Morita equivalence and full faithfulness of the
m-th iterate. The multiplication isomorphisms B_m⊗ᴸ_L B_m≃B_m
pass to the colimit using cofinality of the diagonal index. Thus
B⊗ᴸ_L B≃B, proving the last tensor identification. The last
homology formula holds by connectivity, applying the reduced
diagonal calculation again. For the original five levels,
[the forced backward maps](2026-12-16-172023-backward-maps-are-forced-and-the-ordinary-diagonal-needs-at-least-four-steps.md)
give H^{−1}B≠0, proving the assertion for **every** periodic P.
In general existence implies FP₃ for E by §1 and the injection
of Yoneda Ext² in the union into its lifted degree-two maps,
using the partial resolution criterion.

## 4. Bounded ranks over finite fields

Suppose k is finite. Existence in 1–4 for some l>0 is equivalent
to existence of a partial diagonal X over A such that for all
simple pairs i,j the dimensions

    dim H^a RHom_A(X⊗ᴸ_A F^m S_i, F^m S_j),       a=2,3,                (8)

are bounded independently of m≥0. If the Euler matrix of X is
invariant under congruence by T (i.e. TᵗχT=χ for the multiplicity
matrix T), the test at a=2 alone suffices.

Indeed (8) reads off projective multiplicities in the minimal
representative of Γ^m X. The lower terms are fixed by (6).
The Euler matrix after m steps is (T^m)ᵗχ T^m. Thus the assertion
on the Euler matrix follows from the alternating sum. Bounded
multiplicities imply that only finitely many minimal complexes
can occur up to isomorphism, since all matrix spaces are finite
sets. Two terms repeat, and we take the earlier of these as the
new X, using (6). The converse for the two ranks is immediate.
Condition (8) also has a numerical formulation without derived
Hom by evaluating the four projective terms on the finite matrices
F^m S_i,F^m S_j and taking ordinary linear cohomology.

## 5. Applying the criterion at an arbitrary period

Suppose in addition F has proper image, its multiplicity matrix
is unimodular, and the ordinary image on all modules admits the
following finite tests. Use three-term complexes of finite vertex
sums with entries in A, evaluated on the module. They are short
exact on every member of the image, and exactness at all the
middle terms forces membership. The original five levels have
these tests by [recognition and completion](2026-12-12-gorenstein-symmetry-simplified-proof.md#recognizing-the-second-image).
Then 1–4 for **any** l>0 give an ordinary finite-dimensional algebra
over k with finite left and infinite right regular injective dimension.

Here it is important that we have tests for F while the dg action
may exist only for F^l. Work in D(L) with the lift of §2. Let 𝓤_s
consist of objects with all cohomologies in im F^s. The image on
all modules is wide and extension closed. Indeed the finite
epimorphism A→A_s has Tor₁^A(A_s,A_s)=0 by (6) in Morita
coordinates. The counit through degree one remains invertible
on arbitrary A_s-modules by tensoring over A_s. This gives the
assertions on Hom and extensions. Equivalently the same argument
uses Γ^s A→A with fibre in homological degrees ≥2. Thus 𝓤_s
inherits the t-structure, is triangulated and closed under sums.
The image of the dg lift is exactly 𝓤_l: on the heart this is
the substitution, and the image is closed under triangles,
products and sums by full faithfulness and the two continuity
properties. Apply truncations and then their homotopy limits and
colimits, computed on cohomology.

Inductively the inclusion of 𝓤_s has a left adjoint g_s whose
kernel is generated by finitely many compact objects. This starts
at s=0. In 𝓤_s the compact object g_s L represents the underlying
cohomology functor. It is cohomologically nonpositive by adjunction
and t-exactness of inclusion. Its H⁰ represents on the heart, in
A-module coordinates via F^s,

    Y ↦ underlying vector space of F^s Y.

Thus H⁰g_s L in those coordinates is the projective generator
dual to the right module C^{⊗s}. Every endomorphism of this
generator lifts uniquely as a degree-zero map of g_s L in the
homotopy category: mapping from g_s L to its strictly negative
truncation gives zero in degrees zero and one by representability
of cohomology. This identification is compatible with composition
and with evaluation on cohomologies of arbitrary objects, by
naturality for truncations. Splitting idempotents in finite sums
therefore gives compact lifts of all vertex projectives and their
degree-zero maps.

In these coordinates lift each three-term test to the reversed
diagram on those compact projectives. The composite is zero in
the homotopy category by the same endomorphism identification.
Choose a null homotopy and totalize. Maps from the total object
to any target are computed by a three-column filtration with
horizontal maps the original tests on each cohomology module in
the coordinates of 𝓤_s. The middle column of the second page
survives. Vanishing of all maps therefore forces the middle
conditions, and exactness throughout gives vanishing. The
orthogonal to the finitely many total objects is precisely
𝓤_{s+1} within 𝓤_s.

Localizing by these compacts has this orthogonal as image, by
the successive evaluation cone construction for compact objects.
To see the induction on the kernel in D(L), each compact test object is
a summand of the image of some compact. A projector can be
lifted as a map by a compact roof with back cone in the previous
compact kernel, by [the compact roof argument](2026-12-12-gorenstein-symmetry-simplified-proof.md#getting-roofs-from-tests)
applied also to finite cones. More explicitly any compact object
Z of the quotient is a summand of g_s V with V compact. This
holds because the summand closure of the image of compacts is
thick by the roof argument and contains the compact generator.
Lift the map on g_s V which is zero on Z and the identity on its
complement by such a roof. The forward cone is compact and has
image Z⊕Z[1]. Adjoining these forward cones to the preceding
generators gives the new kernel by transitivity of the two
localizations. This proves the induction and hence compact
generation at s=l.

Finally the action on K₀ is unimodular and the lift misses a
heart object since its cohomology action is F^l. The [finite lift
theorem](2026-12-16-115112-the-quotient-on-finite-valued-functors-and-the-telescope-obstruction.md)
now gives the ordinary algebra. In particular all the inputs in
conditions 3 and 4 and in the extra recognition hypotheses are
ordinary bimodule or ordinary module data.
