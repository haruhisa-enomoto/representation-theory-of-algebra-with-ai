# The entire finite-pd tail on two simple modules

Date: 2026-12-24T12:53:13+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the [construction on two or three simples](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md).
The two simple version has radical eighth power zero, the three
simple version radical fifth power zero. Include the extra disks
there, so both opposite finitistic dimensions vanish and the
bounded derived category is generated as a thick subcategory by
projectives and injectives. All fields are allowed.

We show that **all** late terms of **all** finite projective
resolutions in that construction are controlled by the input.
The crucial issues are recognizing the matrix representations
and proving that identification of vertices does not introduce
additional long resolutions.

## 1. Results

As there T is tensor on the left over a finitely presented B by
a k-central bimodule finite projective on the right. One may
require that a finite list of matrices over B act invertibly
on the input modules, as long as this property is preserved by
T. Call these modules admissible. Use terminating for T^j V=0
at some j. We have two constructions with the same size bounds.

* In the first, use **different** actions as in §6 there.
  In the second, use **identical** actions, both equal to T.
  In either case the little and big left finitistic dimensions
  are infinite exactly when the termination lengths on
  terminating admissible **finite** and **arbitrary** modules,
  respectively, are unbounded. If the last nonzero index is
  at most l on those inputs, l≥0, the corresponding dimension
  is at most l+20 in the first case, 2l+20 in the second.
* Put c_j=sup |T^j V|/|V| on nonzero terminating admissible finite
  V, with empty supremum zero. Put b_j=sup |Ω^j Y|/|Y| for
  nonzero finite left modules of finite pd over the output A.
  Write ρ and r_f for the limits of their respective j-th roots.
  With different actions

      c_n ≤ K b_n,             b_{n+20} ≤ K c_n             (n≥0),
      r_f = ρ.                                                        (1)

  With identical actions

      r_f² = ρ(1+r_f).

  Here K is a constant for the construction. With identical
  actions the [moment measure](2026-12-24-045305-a-moment-measure-for-two-sided-orbits-and-an-example-with-none.md)
  applies with d=1.
* With different actions, from some fixed degree on, a finite
  system of linear equations reads an admissible terminating
  B-module V_n of size at most K |Ω^{n−1}Y| and

      V_{n+1} ≃ T V_n,        |Ω^n Y| ≤ K ∑_{i=0}^3 |V_{n−i}|.          (2)

  The isomorphisms and vanishing implications hold for arbitrary
  modules of finite pd. There are finite modules Y_j with
  Y₀ nonzero projective and Ω Y_{j+1}≃Y_j iff there are nonzero
  admissible finite W_j with T W₀=0 and T W_{j+1}≃W_j. This
  remains true with an exponential upper bound on sizes.

In particular no rescaling of the index is needed in (1). All
constants in the **shifts** are independent of the presentation,
the field and the matrices. The constructions are effective on
computable input presentations with the given actions. As in the
previous construction, identities over a presented algebra that
are known to hold can be witnessed by enumeration of finite
ideal expressions.

## 2. Tests by simple summands

Write Γ for the three-vertex algebra, Γ' for its two-vertex
version. We use the paths and diagrams N(V) and N'(V)=ΦN(V)
of the construction. Let G stand for the chosen base, I_G for
the square-zero ideal and A=G⋉I_G.

It will be convenient to have the Γ–G-bimodule U defined as
follows. For G=Γ take U=Γ. For G=Γ' use the formulas in
[§4](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md#4-two-vertices) with
D_i=P_i=Γ e_i, using the arrows for the two maps and **without**
applying Φ on the left. Thus

    U e₀=P₀⊕P₂,                    U e₁=P₁⊕P₀⊕P₂.

In both cases U is projective on the left. On a right Γ-module
D the functor D↦D⊗_Γ U gives just the right action formulas
of the identification of vertices. For a left Γ-module Z
write Φ Z=Z when G=Γ. Hence the ideal is

    I_G=Φ(I⊗_Γ U)

where I is the three-vertex bimodule including disks. The action
of Φ on the left here only involves taking the indicated sums
of spaces and using the given arrows, so commutes with tensor
over G and with homology. On the minimal G-resolution of Φ N(V),
tensoring by U gives the minimal Γ-resolution of N(V) up to
identity disks. This is the same calculation with x₀=1 as in
the construction.

Denote by D_a,D_b the two right Γ-modules coming from the
identity disks in degrees 1,0 and 2,1. The nonzero spaces are
one-dimensional, with right a₀ or b₀ acting by the identity.
For any additional matrix test linearize it by adjoining
coordinates for the successive evaluations of words, a
triangular auxiliary block with identity diagonal. Use the
resulting linear pencil as a right module D_f in positions 1,0,
acting by its coefficients on the a_i. Constants use a₀. Thus
on tensoring with resolution (3) of the construction it gives
the pencil on V. Use the tests separately on the two factors
of B×B in the different-action case, placing identities on the
other factor. Include S₁⊗D_f in I for each test. This changes
nothing on admissible inputs and none of the radical bounds,
since the new left terms are simple. In particular in both
cases I_G contains as direct bimodule summands

    S₁ ⊗ (D⊗_Γ U)                      (D=D_a,D_b,D_f).

We use S₁ here on either base since ΦS₁=S₁. This simple has
infinite pd over A since it is a summand of its own first
syzygy by the disk construction.

Let P be a minimal projective resolution of any left Y of
finite pd, including arbitrary dimensions. Write

    C=G⊗_A P,                      K=U⊗_G C.

These are bounded complexes of projectives, and C is minimal.
For each D above we claim

    H_n(D⊗_Γ K)=0                        (n≥1).                         (3)

Indeed a cycle gives a simple submodule of the kernel of the
differential on P_n using the indicated summand of the ideal
part I_G⊗_G C_n, unless the cycle is zero. Since this kernel
has finite pd, the submodule must lie in its radical. Otherwise
it splits off by projection on the top. The radical of the
kernel is the image of (rad A) P_{n+1}. Project this image
onto the indicated summand of the ideal part in P_n, using
vertex decompositions of the projectives. Products from rad G
with the ideal component of a differential have zero projection,
since rad G kills S₁ and the bimodule summand is direct.
Products inside the ideal vanish. What remains is exactly
the image of the differential on S₁⊗D⊗_Γ K. This proves (3).

## 3. From exactness of the tests to the representations

Consider a minimal representative for K over Γ, splitting off
disks. In degree n use the multiplicity spaces U_n,V_n',W_n'
at 0,1,2 for the moment. The differential has components

    α_{n,i}:V_n'→U_{n−1}       along a_i,
    β_{n,j}:W_n'→V_{n−1}'      along b_j,

and arbitrary further components W_n'→U_{n−1} along length-two
paths. By (3) with D_a,D_b, both α_{n,0} and β_{n,0} are
isomorphisms for n≥2. Indeed each disk test sees just the one
indicated set of maps and no others.

Group the three terms U_j,V_{j+1}',W_{j+2}' into a column at j.
For j≥1 use the isomorphisms to identify the three spaces.
Within the column the slides in the zero composite say that
the two tuples of arrow coefficients agree. All of E then
says that the tuple is an R-action, for the presented algebra R
in the construction. The column is the shifted resolution (3)
there, up to the choice of shift signs. The length-two
components of the differential only go from column j to j+1.
Consequently the columns j≥1 form a subcomplex whose homology
in degree j≥1 is N(Z_j) with Z_j the representation just found.
Indeed adding each lower column to the higher ones leaves
their homology unchanged and supplies the new module in its
own degree, by the long exact sequence. The quotient is
supported in degrees at most two. Thus

    H_j K ≃ N(Z_j)                              (j≥3).                   (4)

On the full subcategory of Γ-modules of the form N(Z), the
functor N is an equivalence from R-modules, with extension-closed
image and exact inverse there. Indeed the space at 0 and the
kernel graph of the first arrows recover all operators. Every
map respects those graphs and is determined at 0 by generation.
For an extension take the horseshoe resolution. Its terms have
the same vertex pattern, the two constant-arrow coefficients
are invertible block triangular, and all maps are radical by
the vertex pattern. The same identification and zero-composite
calculation prove the assertion. Exactness at 0 proves exactness
of the inverse.

For D_f the homology spectral sequence from the homologies of
K has only columns 0,1,2 since Γ has global dimension at most
two. In high rows column 2 is zero by the form of the test.
The surviving two columns there are the cokernel and kernel
of the tested pencil. Neither can have a nonzero differential
on sufficiently high diagonals. Thus (3) forces admissibility
of every Z_j for j≥6.

Apply the same argument to I⊗_Γ K. On rows j≥6 the only
columns are 0 and 1, giving exactly N(T₀ Z_j), N(T₁ Z_j)
by (4) of the construction and the acyclicity of the tests.
In the short exact sequence of G-complexes

    0 → I_G⊗_G C → P|_G → C → 0

the middle has no positive homology. It follows by the
extension assertion that for n≥9

    H_n C ≃ Φ N(L_n),             L_n filtered by
                        T₀ Z_{n−1}, T₁ Z_{n−2}.                        (5)

The shift by one comes from the connecting isomorphism.
The formula I_G⊗_G C=Φ(I⊗_Γ K) allows us to make the extension
calculation **before** applying Φ.

## 4. Returning from two vertices to three

We need to know that a bounded exceptional part in low degrees
does not affect late homology after applying U. Although U was
chosen projective on the left, we made no assumption on its
projective dimension on the right.

**Lemma.** Every left Γ'-module of finite pd has pd at most
two, also for arbitrary modules.

Indeed put H=e₀Γ'e₀=k⊕E* with the second summand square zero.
For any first syzygy Z the joint map

    A₁⊗Z₀ → Z₁

is injective, by embedding in a projective and the path table
of §4 there. Take a projective cover F→Z. Its map from
F₁/(A₁⊗F₀) to Z₁/(A₁⊗Z₀) is an isomorphism since these
are exactly the tops at 1. Thus its kernel Y' satisfies
A₁⊗Y'₀≃Y'₁ by the two injections. It follows that

    Γ'e₀ ⊗_H Y'₀ → Y'

is an isomorphism by evaluation at the vertices. The bimodule
on the left is free as a right H-module, by the path table.
It carries a minimal free H-resolution to a minimal projective
Γ'-resolution, since entries from E* are radical. So for Y'
of finite pd, Y'₀ has finite pd over the local H and must be
projective. This proves the lemma.

Truncate C canonically into homology in degrees ≥9 and in
degrees ≤8. The first part is perfect in the sense of a
bounded complex of projectives of the allowed size, since
each of (5) has a length-two resolution and C is bounded.
Hence so is the other part. Its minimal representative ends
at most at degree 10. In fact truncate that representative
brutally to degrees ≥8. It resolves the cokernel at 8, of
finite pd and hence pd at most two by the lemma or the
global dimension of Γ. This proves the bound. On the high
part, each homology Φ N(L_n) has derived tensor with U
concentrated in degree zero and equal to N(L_n) by §2.
Consequently (4) and (5) give

    Z_n ≃ L_n                         (n≥12).                            (6)

Here K computes derived tensor on C because C is a bounded
projective complex. The low part contributes nothing above 10.

Similarly the top of P_n equals that of C_n by reduction,
and at n≥12 it is computed by tensoring the high part with
the semisimple quotient of G. The same length-two resolutions
give a constant K' with

    |Ω^n Y| ≤ |P_n| ≤ K' ∑_{i=0}² |Z_{n−i}|                            (7)

for n≥14, including the vanishing implication for arbitrary
Y. Conversely Z_n is the space at 0 of H_n K, bounded in
size by a constant times |P_n|. It can also be read in
degree one on Ω^{n−1}Y, by dimension shifting for
Tor_n^A(U,Y), with U a right A-module by inflation. This
gives the tighter stated bound in terms of |Ω^{n−1}Y|.

## 5. Size, termination and compatibility

With different actions write Z_n=(V_n,V_n''). The two factors
in (5) have disjoint support in the product of algebras, so

    V_n ≃ T V_{n−1},                     V_n'' ≃ T V_{n−2}             (8)

for n≥12. Thus all V_j for j≥12 terminate. Since |TW|≤r|W|
for a fixed r, (7) gives (2) for n≥16, using V_{n−i}''
≃V_{n−i−1} in that range. In particular for n≥0, each
V_{n+20−i} with 0≤i≤3 is T^n of a module in the fixed
strip 17 through 20. The sizes in this strip are O(|Y|)
by the cover bounds. This proves the upper bound in (1)
and the stated cutoff in the finite and arbitrary versions.

On the modules M(V) in the construction, for any admissible V,
reduction of the given minimal resolution just takes the sum
of its columns. Thus the first component of the representation
in H_n K is T^n V for every n≥0. The dimension of H_n K
is at most a constant times the projective term of index n,
in turn bounded by a constant times |Ω^n M(V)|. For terminating
V this proves the lower bound in (1) by |M(V)|=c |V|, c fixed.
The same resolution proves unboundedness for unbounded
termination lengths in both size classes.

Suppose Ω Y_{j+1}≃Y_j for finite modules and Y₀ is nonzero
projective. Read V_{16} on Y_j. By dimension shifting and (8)
this sequence has T of each term isomorphic to the preceding
one. Its initial terms vanish. It cannot vanish identically,
by (2) applied to Ω^{20} Y_j for large j and (8). Start at
its first nonzero term. This gives the required sequence W_j
with the claimed bound when present. Conversely take X(W_{j+1})
from (2) of the construction. This gives actual isomorphisms
and comparable sizes to |W_j|. In particular the no-sequence
conclusion for multiplicity p>1 follows on replacing T by
its p-fold direct sum. The dimension of a fixed W_j would
be divisible by every power of p.

With identical actions the filtration of Z_n itself has
terms T Z_{n−1},T Z_{n−2} for n≥12. Each sufficiently late
Z_n terminates by exactness of T and boundedness of C, (4).
The paths from the fixed initial strip with steps one and
two give the stated cutoff using (7). Explicitly start with
11 and 12, both terminating and admissible, and each step
applies T once. The generating series bound and the lower
bound by binomial multiplicities are those of
[§6 of the original realization](2026-12-24-044820-realizing-a-nonunital-endomorphism-in-finite-projective-resolutions.md#6-bounds-and-examples-attaining-the-transfers)
with d=1. For clarity, at any w>0 with ρ(w⁻¹+w⁻²)<1 the
weighted size is bounded by a constant times
∑ c_j(w⁻¹+w⁻²)^j, finite by the root test. Conversely the
two shifted outputs for the inflated input give at degree
j+i at least binom(j,i)|T^j V| in H_{j+i} K for 0≤i≤j.
This implies c_j(w⁻¹+w⁻²)^j≤C(j+1) whenever w>r_f,
giving the equation. Unboundedness in the big and little cases
again follows by the exhibited minimal resolutions.

Finally each matrix rank on Z_n for n≥12 is a continuous
linear test of the outgoing Hom profile of Y, on the
finite-pd cone. Compute Tor_n^A(U,Y) by a fixed right
resolution with lifts of the arrows of Γ. On the homology
use the kernel graph at 0 and 1 of §2 of the construction
to read the operators. Thus only kernels of finite linear
systems, their images and quotients are used, whose
dimensions are linear combinations of the outgoing Hom
tests as in the [iterated size calculation](2026-12-24-045305-a-moment-measure-for-two-sided-orbits-and-an-example-with-none.md#1-reading-the-iterated-sizes).
In particular the proof of the moment measure cited in §1
applies unchanged to identical actions, with steps one and
two. The inequalities needed there follow from (7), dimension
shifting to degree one, and |T^j Z_n|≤c_j|Z_n|.
The spectral equation just proved supplies exactly the upper
endpoint required for lifting all the measures.
