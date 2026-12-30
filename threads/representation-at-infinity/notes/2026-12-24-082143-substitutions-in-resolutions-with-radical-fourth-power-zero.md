# Substitutions in resolutions with radical fourth power zero

Date: 2026-12-24T08:21:43+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Fix any field k. Let B be a finitely presented unital k-algebra
and let σ,τ be k-linear multiplicative maps B→B such that

    σ(1)=τ(1)=e,              σ(e)=τ(e)=p.                             (1)

Thus p and q=e−p are orthogonal idempotents. On a left module V
use T V=eV with action by σ and L V=eV with action by τ. One
can require any finite list of square matrices over B to act
invertibly on V, provided both functors preserve the condition.
Call the modules so selected admissible. We use homological degrees.

**Theorem.** The [realization in finite resolutions](2026-12-24-044820-realizing-a-nonunital-endomorphism-in-finite-projective-resolutions.md)
can be made with radical fourth power zero, 43 simples and d=3.
The two outputs are T and L. This includes σ=τ for every σ.
One can take d≥3 at will, with 7(d+3)+1 simples. The two outputs
can be repeated with any common positive multiplicity. Everything
is effective over computable fields given the hypotheses.

More precisely the ordinary algebra is split basic. Let X have
finite projective dimension, on the left. In the notation of
Sections 4–6 of the realization the Γ-component of the reduced
homology of X in high degree n has the form N(W_n) with W_n
admissible. For all sufficiently large n there is a filtration
of W_n with factors

    (T W_{n−d})^{⊕m},             (L W_{n−d−1})^{⊕m},                  (2)

for the chosen multiplicity m. This has the same uniform cutoff,
cover estimate and converse by inflation as there, with |N(V)|=6|V|
in place of 3|V|. The cutoff depends only on d. The filtration
works for arbitrary modules, and on the individual iterates of
the inflated inputs it works from the beginning.

For identical actions and m=1 this gives the entire theorem
there. Thus the left little and big finitistic dimensions are
infinite exactly for unbounded termination lengths among terminating
admissible **finite** and **arbitrary** modules respectively.
For c_j the supremum of |T^j V|/|V| on nonzero terminating
admissible finite modules, zero for an empty set, and b_n the
analogous supremum for Ωⁿ on nonzero finite modules of finite
projective dimension, one has

    r_f^{d+1}=(1+r_f) lim_j c_j^{1/j},         r_f=lim_n b_n^{1/n}.

The condition on p in (1) will cost nothing even in applications
where two different rates of termination are wanted.

## 1. Seven vertices

As in [Section 2 of the realization](2026-12-24-044820-realizing-a-nonunital-endomorphism-in-finite-projective-resolutions.md#2-a-three-level-algebra-and-its-local-modules),
put the presentation in degree ≤2 using extra letters, including
e,p,q as named elements. Include the valid equations p²=p,
q²=q, pq=qp=0. Use the vertices 0,1,2, with arrows z_i and a_i
for each letter a on step i→i+1. Require a₁ z₀=z₁ a₀ and the
homogenized equations, with products ab read as a₁ b₀, letters
as z₁ a₀ and constants using z₁ z₀. Write (1−h)_i=z_i−h_i.

Add two vertices W₊,W₋ at level zero and M₊,M₋ at level one.
For each sign add arrows

    0 ─v±→ M± ─u±→ 2,              W± ─r±→ M±.

Impose only the further relations

    u₊ v₊=z₁(1−e)₀,        u₋ v₋=z₁ e₀,        u± r±=0.                (3)

Write Γ for this finite-dimensional algebra. Its global dimension
is at most two by levels. On the right put P_i=e_i Γ, writing
arrows also for maps of these projectives. In particular P₀,P_{W±}
are simple projectives. Mark z₀,z₁,v₊,v₋ and the matrix

                 ⎛ v₊   r₊   0  ⎞
    s          = ⎝ v₋   0    r₋ ⎠

from P₀⊕P_{W₊}⊕P_{W₋} to P_{M₊}⊕P_{M₋}.

The left modules making the marks invertible are exactly N(V)
up to isomorphism. Here V is a left B-module, used on all five
vertices other than W±, with marked single arrows identities,
a_i acting by a and u₊,u₋ by 1−e,e. At W₊,W₋ put eV,(1−e)V,
with the inclusions for r±. Indeed (3) puts the two images in
these summands, and modulo the diagonal V the matrix s tests
that the difference of the maps to V is an isomorphism. This
also proves the assertion for infinite dimensions. The resulting
equivalence preserves exact sequences. Similarly the right
modules H making Hom_Γ(s,H) and the four other induced maps
invertible are the right B-modules Y with Y e,Y(1−e) at W±,
the r± acting by projection. In fact the matrix now acts by
(x,y)↦(x+y,x r₊,y r₋), and (3) makes the two projections factor
through the prescribed summands.

Let F=−⊗_Γ N(B), with B acting on the right of N(B). It sends
projectives to projective right B-modules. For each such right
B-module Y the right diagram just described is Hom_B(N(B),Y).
Thus for every right projective P the map

    P → Hom_B(N(B),F P)

is universal for maps to right diagrams inverting the marks.
This is ordinary tensor-Hom adjunction. In particular F P_{W₊}=eB.
Tensoring the F-image with V computes tensoring with N(V).

## 2. Lifts in three degrees

We give a finite way to lift maps and equalities with target eB.
Start with C=P_{W₊} in degree zero. Allow the following enlargements
by direct summands in the indicated degrees, for any mark a:S→D.

* Given x:S→C₀ add D in degree zero and S in degree one with
  differential (x,−a).
* Given x:D→C₀ and y:S→C₁ with x a=d_C y, add D in degree one
  with differential x and S in degree two with differential
  (−y,a) into C₁⊕D.

Each inclusion of complexes becomes a homotopy equivalence under F,
since its quotient is a two-term complex with invertible differential
there. In the first operation x factors through a modulo boundaries.
In the second x becomes a boundary.

For a finite list of maps F P→eB with P projective of finite type,
one can lift them all to P→C₀ using only the first operation.
Indeed every such map is built by compositions and sums of
arrows, inverses of marks and scalar matrices. For clarity the
inclusion eB→B uses r₊ and v₊⁻¹, and the projection B→eB uses
the W₊ row of s⁻¹ applied to (v₊,0). The other inclusion and
projection are obtained the same way using the other sign and
the other column. Multiplication by letters uses a₀ and z₀⁻¹.
Read each composite from the target backwards. Precomposition by
a map over Γ poses no problem, and precomposition by an inverse
uses the first operation. If all the source projectives are from
the first two levels only, the construction uses only these
levels as well.

Now let x:P→C₀ have zero image on H₀(F C). It can be made a
boundary by finitely many further operations, still in degrees
0,1,2. To see this continue to adjoin both kinds of solutions,
allowing arbitrary direct sums of the cells at each stage to
include all current requests and iterating over the natural
numbers. In H₀ of the union, precomposition by every mark is
bijective. Indeed any request uses finite projectives and the
stated lifts and witnesses therefore occur at finite stages.
Moreover every map of the initial P_{W₊} to a right diagram
inverting the marks extends uniquely on H₀ at each step. In the
first case this is existence and uniqueness of the preimage
and in the second the relation is already forced by injectivity.
Hence the H₀ of the union is the universal diagram of Section 1.
The maps to this diagram are precisely those from the augmentations
F C₀→H₀(F C)≅eB by adjunction. Thus x becomes a boundary. A witness
uses only finitely many cells and their finitely many dependencies,
as required. Finitely many such equalities can be handled at once.

In particular for finitely many two-term complexes K in degrees
0,1 with right projective terms we can lift maps H₀(F K)→eB to
chain maps K→C. Lift on K₀, kill the composites with the differential
as boundaries and lift on K₁. We can also make a finite number
of zero composites from projectives in degree zero null-homotopic
whenever they vanish on H₀ after F. We use these statements even
if K has repeated summands. All finite choices have witnesses
over the input field, which one can search for by enumeration.
Equalities in B used as certificates have finite ideal witnesses.

## 3. The diagram at the first two levels

Construct a complex of Γ-bimodules projective termwise on the
right by giving right complexes at the seven vertices and chain
maps for arrows. The target after F and tensoring with V will be

    H₀=N(T V),           H₁=N(L V),           H_i=0 otherwise.           (4)

In this section the complex is unshifted. We use separate copies
for degrees j=0,1, shifting the second by [1]. Write λ for σ in
the first copy and τ in the second.

At vertex 0 take P_{W₊} in each copy. At 1 use Section 2 to lift
the actions λ(a) and the identity on eB to maps from P_{W₊} to a
common complex C¹ in degrees 0,1 on the first two levels. This
gives the first arrows including z₀. Make C¹ minimal by projecting
away contractible pairs, transporting the maps and the identification
on homology. Thus its differential has radical entries.

At each M± use the same two-term complex K in each copy,

    P₀²⊕P_{W₋}  →  P_{M₊}⊕P_{M₋}⊕P₁,

with columns (v₊,0,−z₀), (0,v₋,−z₀), (0,r₋,0). After F the
cokernel is eB by identifying the three copies of B and killing
(1−e)B, and the differential is split injective. The map for
each v± from P_{W₊} goes via r₊ into the first summand, so it
is the identity on eB. Denote the inclusion of the last summand
by i:P₁→K₀. It gives the projection B→eB after F on H₀.

It remains to represent pV and qV at the two W vertices for
**both** homology degrees. Use h=p at W₊ and h=q at W₋. Take
the following **single** complex Z(h) in degrees 1,0,−1:

    P₀ ──(0,(1−h)₀)ᵗ──→ P₀⊕P₁ ──(z₁(1−h)₀,h₁)──→ P₂.                (5)

The composite is zero by h²=h. On V the kernel at the top is
hV. The middle cycles are hV⊕(1−h)V and the boundaries are the
second summand. The bottom map is onto. For r± map the first
P₀ in the middle to i h₀ in the degree-zero copy of K and the
top P₀ to i h₀ in the shifted copy. All other entries are zero.
This is a chain map, giving the inclusions in (4). In particular
the two maps out of Z(h) use only simple projectives of Z(h).

## 4. The last vertex and strict relations

In each copy at 2 use the complex C from Section 2 with H₀(F C)=eB.
Lift the second arrows from C¹ using λ, including z₁. Lift u±
from K with the following prescription on H₀. For the sign using h
in (5) set h'=e−h. The required map on eB is multiplication by h',
since λ(1−e)=q and λ(e)=p. On the summand i lift this map **as
the composite**

    P₁ ─h'₁→ P₂ ─t→ C₀,

where t lifts projection B→eB. Indeed h' e=e h'=h'. We can use
this choice on that summand before lifting on the others and
making boundaries in Section 2. Thus u± r±=0 holds on the nose
by h'₁ h₀=0.

All remaining relations start at 0. They vanish after F on H₀
in each copy by the action of λ. Use Section 2 to make all these
relations null-homotopic. At 2 take C minimal by projecting off
contractible pairs. This preserves the homotopies and the strict
zero products.
To impose them strictly choose a basis of their row space in
the length-two paths from 0 to 2, with a scalar right inverse.
For each first arrow out of 0 add a disk on P_{W₊} at its target
with this first arrow also mapping by the identity into the
bottom of that disk. For each path extend its second arrow on
the corresponding disk by the linear combination, given by
the row of the right inverse for that path, of the negatives
of the homotopies. In detail a null-homotopic map f:P_{W₊}→C₀
with f=d_C b extends over the disk by (f,b). The new path
composites therefore add exactly the required corrections in
the relations. The arrows from W± have zero new components, so
u± r± remains zero.

This gives a strict diagram, supported in [−1,3] including the
shift of the second copy. Tensor with N(V) gives (4) for every V.
All uses of H₀ after F are legitimate after tensoring because
the resulting complexes are split over B, by Section 2 and the
explicit formulas above. In particular the statement uses
neither flatness nor finite dimension of V.

## 5. The ordinary algebra and its radical

Shift the diagram by l=d−2≥1 to get M in [0,b] with b=l+3.
Let D be the sum of the two-term mark complexes, also including
any additional invertibility tests. Linearize a polynomial test
by auxiliary variables computing each partial word, with unit
triangular auxiliary block. Use the resulting linear matrix
from copies of P₀ to copies of P₁, with z₀ for 1. In particular
all differentials in D have radical entries. D⊗_Γ− on complexes
is acyclic exactly when the homology modules are admissible
local diagrams. This follows from the long exact sequence of
each cone. Admissibility is closed under extensions by the same
matrix test.

Use [Sections 4–6 of the realization](2026-12-24-044820-realizing-a-nonunital-endomorphism-in-finite-projective-resolutions.md#4-an-ordinary-algebra).
Explicitly H is the radical-square-zero line b→⋯→0,
Λ=H⊗Γ and G=Γ×Λ×k. The ordinary algebra is G⋉I with square-zero
ideal having, in the direction of left tensor, the blocks

    Γ→Λ    S_b⊗Γ,       Λ→Γ    U^{⊕m},       Λ→k    U',       k→k    k.

Here U and U' read M and D as right Λ-modules with component
b−i the term in degree i and right line arrows the differentials.
Thus the two derived composites through Λ from Γ are M^{⊕m} and D.
There are 7+7(b+1)+1=7(d+3)+1 simples. The global dimension of G
is at most b+2 by tensoring simple resolutions.

Write J=rad G. We have J⁴=0. We verify that

    J^a I J^c=0                       for a+c=3.                       (6)

For S_b⊗Γ this follows from (rad Γ)³=0 and the trivial action of
the line radical. On any row of U or U' a product of three right
radical factors must vanish. Indeed only two Γ arrows and one
time differential could contribute. The differential has radical
entries, except on disks on simple projectives, which are already
killed by one Γ radical. This also handles U' completely.

For one left arrow and two right radical factors, act first on
the right. Rows at 0,1,M± have only projectives of the first two
levels and radical differentials, apart from disks on simples.
Hence two right factors kill them. The row at 2 has no outgoing
arrow. At W± the only outgoing arrow uses just the indicated
P₀ summands of (5), killing the image of each differential as
well as the right Γ radical. For two left arrows and one right
factor the only possibly nonzero paths start at 0, whose row
consists of simple projectives with zero differential. Three
left arrows in Γ already vanish. This proves (6), whence

    (rad(G⋉I))⁴=0.

We may arrange that the third power is nonzero. Include a dummy
letter y with its sole defining relation y=0. The path y₁ y₀
occurs in no relation of Γ. Tensoring this path with a line
arrow gives the required triple product in Λ.

## 6. The transfers

For precision, reduce a minimal resolution of X to G, calling
its three components C₀,C₁,C₂ in this paragraph. There is a
triangle I⊗ᴸ_G C→X|_G→C→(I⊗ᴸ_G C)[1]. If the resolution is
finite in length, the loop on k kills all H_n C₂ and all
H_n(U'⊗ᴸ_Λ C₁) for n≥1. Applying U'⊗ᴸ_Λ− to the component at
Λ gives H_j(D⊗_Γ C₀)=0 for j>g=b+2. Thus H_j C₀=N(W_j) for
j>g, with W_j admissible. The analogous calculation with U
gives H_n C₀≅H_{n−2}(M⊗_Γ C₀)^{⊕m} for n>g+2. The spectral
sequence from the homologies of C₀ has just the two columns
l,l+1 on the relevant diagonals for n≥g+2b+6, giving (2).
The other component at Λ in high degrees is a one-step shift
with S_b⊗Γ. The projective size estimate (7) there therefore
uses the same fixed range of degrees. A nonzero T-iterate of
any late W_j occurs as a subquotient in a later degree, proving
termination under T.

For the inflated N(V), reduction is the sum of the shifted
derived iterates of I⊗ᴸ_G−. All even steps stay on Γ and are
the iterates of M^{⊕m} before their shifts by the step number.
All odd steps simply apply S_b⊗Γ to the preceding one. This
uses (4), the two-column filtration and admissibility, so every
term of the D test is acyclic on the relevant complexes.
The same assertions hold for bounded Γ-complexes with admissible
local homologies. In the identical-action case the binomial
factors at step 2j are N(T^j V), now of size 6|T^j V|. This
proves the claimed transfers by the estimates there. The
[moment measure](2026-12-24-045305-a-moment-measure-for-two-sided-orbits-and-an-example-with-none.md)
for m=1 uses only (2), the size estimates and the linear tests
on vertex 0. Thus it too is unchanged.

For a family over ℚ(t), the operations in Sections 1–4 are
finite. Besides the usual finite linear algebra and homotopies,
retain ideal expressions for all the identities over B in the
lifts. These expressions specialize outside finitely many
parameters, as do the projective summands and radical matrices.
The proof then works on **all** specialized local modules.
Clearing denominators by scaling the radical basis as in the
[fixed-table argument](2026-12-24-051912-a-fixed-multiplication-table-with-one-parameter-for-successive-dimension-losses.md#5-one-fixed-dimension-and-polynomial-entries)
preserves the fourth-power identity. No specialization of an
infinite diagram is required.
