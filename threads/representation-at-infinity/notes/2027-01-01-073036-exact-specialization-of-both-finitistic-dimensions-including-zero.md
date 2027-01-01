# Exact specialization of both finitistic dimensions, including zero

Date: 2027-01-01T07:30:36+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Result

Let C=ℤ[t₁,…,t_d], with d possibly zero, and X=Spec C.
Say that a set is enumerable if it is a computably
enumerable union of constructible tests, meaning finite
Boolean combinations of polynomial equalities over ℤ.

**Theorem.** Let f,B be functions on X with values in
{0,1,2,…,∞}. There is one free finite-rank algebra table
over C with little and big **left** finitistic dimensions
f,B on every field specialization if and only if

* f≤B and f=0 iff B=0 at each point,
* the sets {f≥n} are uniformly enumerable,
* the sets {B<n} are uniformly enumerable.

Here the point is the kernel of the given map from C.
There are no conditions on the field or the residue
field extension. The table can be built effectively
from the enumerations, with the following properties
simultaneously over all fields.

* The algebra A is connected, with split semisimple
  quotient and (rad A)⁶=0.
* Both right finitistic dimensions are zero and
  Dᵇ(A-mod)=thick(A⊕DA).

In particular this is a complete classification on
the characteristics, using d=0. There at most eight
simples suffice. For arbitrary d the number of simples
in our construction depends only on a constructible
description of the common positive locus. The number
of simples may vary under specialization. We make
no assertion that every specialization is basic.

Use the [positive classification](2027-01-01-072031-all-positive-pairs-of-finitistic-dimensions-over-the-parameter-space.md),
the [pd-two argument](2027-01-01-071811-projective-dimension-two-is-already-undecidable-on-three-simples.md)
and the [infinite-loci classification](2027-01-01-064729-prescribing-both-infinite-finitistic-dimension-loci-over-every-field.md#2-necessity-and-field-extensions)
at proved/agent status. Necessity follows from the last
reference for field extensions and the two enumerability
conditions, and from the right socle test of the pd-two
argument for the zero locus. For sufficiency the main
new issue is allowing a positive value only when
specified polynomial equations hold. Scaling products
will handle inequations. Equations require more care,
since for a fixed split basic quiver with fixed radical,
occurrence of a given simple in the right socle is
a closed rank condition.

By the hypotheses the common positive locus and its
complement are enumerable. They are constructible.
Indeed a cover of Spec C by constructible sets admits
a finite subcover. For a direct argument, on an
irreducible closed subset take a member of the cover
containing its generic point and use the nonempty
relatively open set it contains, then apply Noetherian
induction on the closed remainder, using finitely many
irreducible components. A finite subcover can be found
by testing finite stages using effective quantifier
elimination over algebraically closed fields.

Write the common positive locus as a finite union of
pieces of the form

    s₁=⋯=s_r=0,                       q≠0,                              (1)

using r≥1 and allowing the zero polynomial. We construct
two blocks per piece, with a total of 2(r+3) vertices
before any identifications over a field. They will
realize exactly f,B on that piece, and both dimensions
zero outside. The products and connections for several
pieces are in §9. Over ℤ a constructible subset is
either finitely many positive primes or the complement
of such a set, so one piece with r=1 suffices, including
the empty and full cases.

## 2. The base algebra for the equations

First use s₁,…,s_r as independent variables over C.
At the end evaluate them on the polynomials in (1).
Let R be the finitely presented input algebra over C.
Use the presentation with x₀=1 and letters x₁,…,x_m,
m≥1, and the split space E of arrays of quadratic
equations and slides in [§1 of the pd-two argument](2027-01-01-071811-projective-dimension-two-is-already-undecidable-on-three-simples.md#1-the-three-vertices).
Write c_{ij}∈E* for evaluation at entry (i,j). In
particular splitting the array space into E and a
complement is possible over C. Use composition order
for multiplication of paths.

Start with an algebra Ω at a vertex 2 and r other
vertices indexed by l=1,…,r, called leaves and distinct
from 0,1,2. Write e_l for a leaf idempotent when l
is a leaf index. Use arrows

    c_l:l→2,               d_l:2→l,
    c_l d_l=s_l⁴ e₂,       d_l c_l=s_l⁴ e_l.

The free basis consists of the idempotents, these
arrows and all d_l c_h with l≠h. Reduction of a
composable word gives a spanning set of this form.
Independence follows by mapping to matrix units
over the fraction field, multiplying the unit for
d_l by s_l⁴. This also proves associativity of the
free table after every specialization.

Form a block triangular algebra Γ with vertices 0,1
in addition to Ω. It has arrows a_i:0→1 for 0≤i≤m.
The Ω parts of its projectives at 1 and 0 are

    e_Ω Γe₁ = Ωe₂ ⊗ k^{m+1},
    e_Ω Γe₀ = Ωe₂ ⊗ (E* ⊕ F)  ⊕  ⨁_l Ωe_l,                           (2)

where k denotes the coefficient ring in a table or
the field on a fibre. Write b_j:1→2 for the indicated
m+1 generators at 1. Use a free space F with basis
η^l_{ij} for all l and 0≤i,j≤m, and denote the
generators at the leaves in the second row by a'_l.
The remaining products are specified Ω-linearly by

    b_j a_i = c_{ij} + δ_{i0}δ_{j0} ∑_l c_l a'_l + ∑_l s_l η^l_{ij}.    (3)

Here c_{ij} belongs to the E* term. Formula (2)
describes free coordinates for all products including
those not spanned by paths in the a_i,b_j. This is
a triangular algebra since (3) just specifies the
maps of Ω-modules given by right multiplication by a_i.

The following radical facts will be used on each fibre.
The vertices 2 and the leaves with s_l≠0 form a full
matrix block in the semisimple quotient of Ω, by the
inverse pairs of arrows up to scalars. Each remaining
leaf gives a k factor. The kernel J_Ω of this quotient
is generated by the c_l,d_l for s_l=0, since after
killing these arrows the remaining matrix units give
exactly that quotient. It has cube zero. In fact an
inactive leaf, meaning s_l=0, can enter a nonzero
product of matrix positions only at the initial or
final position since c_l d_l=0. A product through
the matrix block going back to the same inactive
leaf is also zero. In particular J_Ω² e₂=0.
The radical of Γ consists of J_Ω and the strictly
triangular blocks. Hence

    (rad Γ)⁴=0,                 (rad Γ)³(Γe_i)=0   for i≠0.             (4)

Indeed two triangular steps end in copies of Ωe₂.
Every possible product of three radicals ends at
an inactive leaf and has a factor d_l on the left
for such a leaf.

## 3. Special columns and their first two vertices

In this section specialize all s_l to zero, and write
P_i=Γe_i. For an R-module Z take the following complex
Q(Z), in degrees 2,1,0, with all terms tensored over k
with Z.

    P₂  →  P₁ ⊕ ⨁_l P_l  →  P₀.                                      (5)

The first map has coefficients ∑ b_j⊗x_j and c_l⊗1
to the respective summands. The second uses ∑ a_i⊗x_i
and −a'_l⊗1. These form a complex by (3). This is a
minimal resolution of its cokernel N(Z). At the first
two vertices use the identity x₀. On Ω restriction
the leaf projectives in the middle cancel isomorphically
with those in P₀. What remains is Ωe₂ tensored with

    Z → Z^{m+1} → (E* ⊕ F)⊗Z

using x_j on the left and (v_j)↦(∑ f_{ij} x_i v_j)_{f∈E}
on the right, with zero F component. As in (1) of the
pd-two argument the slides force v_j=x_j v₀ in the
kernel, and the relations give the converse. The Ω
part of N(Z) is copies of Ωe₂ with coefficient space
Z^u, where

    Q₀ = rank E + rank F,                    u = Q₀−m.                 (6)

The formula at 0,1 is denoted by N_{01}(Z). It is the
same graph module as in that argument restricted to
0,1, generated at 0 with spaces Z,Z^m and kernel graph
of the x_i on the arrows. Thus N_{01} is fully faithful
and exact, with exact inverse on its image by evaluation
at 0. These formulas also work for the regular input
over the presentation with commuting right R-action,
since the needed eliminations are split using the
identity and the slides.

## 4. Right modules for the tests

Return to the whole family. We describe right Γ-modules.
In formulas for arrows on right modules we apply the
right multipliers in the order in which they are
written. Write C_l for the map of spaces at 2 to l
given by right c_l, and D_l for the reverse map given
by d_l. We always require both composites to be s_l⁴
times the identity. Take the following modules.

* D_a has spaces k at 1 and 0 and only a₀ acting by
  the identity.
* D_b has k at 2, each leaf and 1, and k^r at 0.
  Put C_l=D_l=s_l². Take b₀ the identity, all a_i
  zero, the a'_l the coordinate inclusions and the
  η^l_{00} minus s_l times these inclusions. Other
  η and all E* actions vanish, as do the other b_j.
* D_c has k^r at 2 and each leaf, no space at 1
  and r copies of k^{r−1} at 0. For x∈k^r at 2 use

      (C_l x)_l=x_l,
      (C_l x)_h=s_l²(s_l x_h−s_h x_l)                        (h≠l).

  The reverse map on y at l is

      (D_l y)_l=s_l⁴ y_l,
      (D_l y)_h=s_l y_h+s_l³ s_h y_l                         (h≠l).

  Let a'_l project away coordinate l and include the
  result in the l-th block at 0. Let η^l_{00} take
  x to the same block with entries −s_l(s_l x_h−s_h x_l)
  for h≠l. All other η and E* actions vanish.

Both reversed products of C_l,D_l are the indicated
scalar by substitution. Rule (3) holds in D_b and D_c
because the action through c_l a'_l cancels that
through s_l η^l_{00}. These specifications and (2)
therefore give the modules, including when r=1.

Take a square-zero extension by an ideal I. For both
blocks in the construction include the summands

    S₁⊗D_b,         S₁⊗D_c,            J_*⊗D_a,                        (7)

where S₁ is the left simple at 1 and J_* is a sum
of r+2 copies of each of the left simples at 0,1 and
of the following left Ω-module, inflated to Γ. Use
one coordinate at each Ω vertex and take c_l,d_l
both acting by s_l². This last module is semisimple
on every fibre, with one copy of every Ω-simple.
In particular (7) includes S₁⊗D_a.

The two right finitistic dimensions vanish by the
left socle test, independently of any further
summands. Also every left simple splits off Ω_A DA,
where Ω_A denotes first minimal syzygy. Indeed the
projective cover of DA uses Ae₁ because of the right
socle at 1 in D_b. The copies from D_a at 1 in the
radical of this projective are simple summands
independent modulo its radical square. They outnumber
the multiplicity of each simple in soc DA, which
is at most r+1 by the split matrix sizes. Thus the
kernel contains a copy of every simple that still
splits off there by projection to the top. This gives
the asserted thick generation as in the pd-two proof.

If **some s_l≠0**, both left finitistic dimensions
vanish as well. Indeed the right socle includes all
right simples already in (7). At 0 and 1 use D_a
and D_b. At an inactive leaf use the l-th coordinate
vector in D_c at that leaf. It is killed by d_l
and a'_l. For the matrix block use the nonzero vector

    x=(s₁,…,s_r)

at 2 in D_c. Every C_l sends x to s_l times the
l-th coordinate vector. This is zero on inactive
leaves and killed by a'_l on every leaf. Every η
and E* action kills x. The active matrix units send
it between those same lines. This gives the remaining
right simple. The use of the vector of parameters
allows any number of equations simultaneously.

When **all s_l=0**, D_a and D_b give exact disks on
(5). The maps used by D_b are b₀ and the a'_l, on
separate pairs of positions. In D_c the map out of
the l-th component at 2 goes to the l-th component
at leaf l by c_l. The other components there pair
with the l-th block at 0 by a'_l. Thus D_c too gives
only exact disks.

## 5. The tensor operation on the active fibre

This section is needed only in the main block. We
give the details because the extra coordinates in
(2) have to be present even where s_l=0.

Use R=L×L, the same two actions T₀,T₁ over R as in
[the positive classification, §§3–4](2027-01-01-072031-all-positive-pairs-of-finitistic-dimensions-over-the-parameter-space.md#3-controlling-the-number-of-deletions).
Their common underlying right R-module W is a summand
of R^b with complement W'. The test of that argument
is a separate summand dealt with below. We construct
a bimodule I⁰ in the entire family, such that at all
s_l=0 one has

    I⁰ ⊗_Γ Q(Z) ≃ N(T₀ Z) ⊕ N(T₁ Z)[1].                               (8)

Moreover I⁰ e_Ω is supported away from vertex 0 on
the left, and right d_l acts as zero when s_l=0,
also if just that one parameter vanishes.

**A three-term complex at zero.** We adapt the
[three-term construction of Codex /root](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md#3-a-three-term-complex-for-the-two-actions),
§3, at proved/agent status. First use (5) for the
action T₀ on W. For T₁ take Z=N(W) formed using
that action. Write Z₀,Z₁ for its first two vertex
spaces and Z_Ω=Ωe₂⊗U for its Ω part. As right
R-modules these have coefficients W,W^m,U=W^u,
respectively. Put

    L₀ = rad P₀,
    J = Hom_Ω(e_Ω Γ, Ωe₂),
    Q* = J / (its submodule on Ω).

Here L₀ is the strictly triangular part of P₀.
The Ω part of J is Ωe₂ by evaluation. The quotient
Q* has only the positions 0 and 1. The complex
in degrees 2,1,0

    L₀⊗Z₀ → P₀⊗Z₀ ⊕ S₁⊗Z₁ ⊕ J⊗U → Q*⊗U                                 (9)

has homology just Z in degree one. The tensors use
the coefficient spaces over the base. Here are the
maps. Write A:(Z₀)^{m+1}→Z₁ for the row of arrows.
Let h:Z→J⊗U be the coinduced map given by the
identity on Z_Ω. Let p:P₀⊗Z₀→Z be evaluation.
The first map is the inclusion in the first
summand and −A at vertex 1 into the second. The
last map uses the quotient of the third summand,
minus the composite hp from the first and minus h
at 1 from the second, followed by quotient. The
component on S₁ is a module map since the quotient
is zero on Ω. The product vanishes at 1 by the
definition of A, and all other product positions
are zero. The first map is injective and the last
is surjective. On middle homology take the first
coordinate at 0, the second plus A applied to the
first at 1, and the third on Ω. These are the
asserted spaces by immediate elimination. On arrows
ending in Ω the third coordinate is prescribed by
h and hp on the kernel, so the induced actions
are exactly those of Z. This proves the claim,
including exactness after evaluating on any input.

As in the cited construction, balance the right
coefficients by adding the following acyclic triples.
Here and below sums indexed by l are over leaves.

| Exact triple | Coefficient |
| --- | --- |
| P₂^{Q₀} ⊕ ⨁ P_l → L₀ → S₁^{m+1} | W |
| P₂^{m+1} → P₁ → S₁ | W' |
| P₂ → J → Q* | (W')^u |

The first two are the indicated Ω submodules and
their quotients. Add identity disks on
(L₀⊕⨁ P_l)⊗W' in degrees 2,1 and on
(P₀⊕S₁^m)⊗W' in degrees 1,0. Together with (5)
and (9), the terms from degree two down are now
copies with coefficient R^b of the following modules.

    P₂^{Q₀+1} ⊕ ⨁ P_l ⊕ L₀,
    P₁ ⊕ ⨁ P_l ⊕ P₀ ⊕ S₁^m ⊕ J^u ⊕ L₀,
    P₀ ⊕ (Q*)^u ⊕ S₁^{m+1}.

This uses Q₀=m+u from (6). In particular the top
term is supported away from 0.

**Lifting the matrices.** Use [simultaneous linearization](2026-12-24-025647-lifting-three-term-complexes-through-a-presentation.md#1-retaining-both-differentials)
of Codex /root at proved/agent status. We record the
details needed to extend the resulting Γ-maps from
s_l=0 to independent variables s_l over C. All the
coefficient modules just listed exist in the family
by the identical formulas with (2) and the triangular
kernel at P₀. In particular e_Ω Γ is a sum of
specified Ω vertex projectives. Thus the coinduction
and quotient spaces have fixed bases in the family.

For the original blocks, maps from vertex projectives
lift on their generators. The inclusion and projection
maps, the disk maps and J→Q* lift by the definitions.
Maps L₀→S₁ and S₁→Q* use arbitrary entries at 1
and lift. The changes of right coefficients from W,W'
are ordinary matrices in the displayed separate
types, and can be lifted to polynomials in the letters
of R. This gives the required lifts of all blocks.
For the product of the two lifted word matrices at
s_l=0 the possible coefficients from outer term to
outer term also have free positions which lift:

* From a vertex projective use the value on its
  generator.
* From L₀ to S₁ or Q* use arbitrary coordinates at 1.
* From L₀ to P₀ the product uses just scalar
  coefficients of the inclusion. Indeed the middle
  positions P₁ and P_l mapping to P₀ in (5) have
  zero incoming component from L₀. The other contribution
  into P₀ is its disk, with incoming map from L₀
  only by inclusion. Use one identity position at 1.

Each such coefficient in the product of the polynomial
lifts vanishes over R and hence has a finite expression
as a sum of word multiples of its defining equations
over C. Apply the cited linearization separately in
these positions. Its additional maps use only these
coefficients, identities on the outer terms and
addition and subtraction to move letters between
word positions. Its cancellations have identity
diagonal blocks, valid over C. This is also the
[uniform linearization argument](2027-01-01-064530-one-projective-resolution-construction-over-every-specialization.md#3-making-the-simultaneous-linearizations-over-c),
with the extra leaf projectives accounted for above.
The finite expressions can be found effectively by
enumeration. Thus we get terms D₂,D₁,D₀ and linear
differentials with coefficients B_j:D₂→D₁ and
A_i:D₁→D₀ on x_j and x_i. All terms and coefficients
lift to Γ-modules and Γ-maps in the family. Keep
the same letters for these lifts. The new top term
still uses only copies of the old one.

At s_l=0 the array (A_i B_j) belongs to E with
Γ-map coefficients by the linearization and the
slides for different paddings. Over the entire family
we can therefore write

    A_i B_j = H(c_{ij}) + ∑_l s_l G^l_{ij}                             (10)

for Γ-maps from D₂ to D₀, with H linear on E*. To
justify the division implicit here, project the array
to the summand E by a fixed splitting over C. Take
this part as H. The complement has entries in the
ideal of the parameters, but we need Γ-maps as
coefficients as well. In this complement the source
and target types are the outer terms listed above,
possibly repeated. From a vertex projective the
coordinates are free on its generator, so division
can be made in those coordinates. From L₀ to S₁
or Q* the same holds at 1. From L₀ to P₀ use the
inclusion position as above. Indeed in the linearized
product the additional outer-to-outer contributions
are from those same chosen coefficient positions
composed with copies of identity maps. The lifted
original products have the very same restriction.
Thus the decomposition in (10) holds by splitting
polynomial coefficients into monomials containing
the indicated parameters, in free coordinates.

**The right actions.** Put

    I⁰ e₂=D₂,              I⁰ e_l=D₂,
    I⁰ e₁=D₁,              I⁰ e₀=D₀ ⊕ ⨁_l D₂.

Use C_l=D_l=s_l² on the Ω part, B_j on b_j and
(A_i,0) on a_i. Use the inclusion in the l-th
extra D₂ at 0 for a'_l. On E* use (H,0). For
η^l_{ij} use G^l_{ij} to D₀, and
−δ_{i0}δ_{j0} s_l times the identity to the l-th
extra D₂, with other components zero. Formula (10)
proves precisely relation (3), with the extra
components canceling. This is the required bimodule
over the full parameter ring. At s_l=0 for all l
the leaf positions in its tensor with (5) give
identity disks. What remains is the linearized
complex above, which has the splitting (8) in the
derived category by its construction as a direct
sum up to acyclic complexes. This proves (8).

In the main block include I⁰ besides (7), along with
the injective cogenerator D(Γ_Γ) tensored with D_a
and the matrix-test summand S₁⊗D_M of the positive
classification. Here D means the dual on the fixed
free table before specialization. D_M is supported
at 1,0 and uses the indicated linear pencil on the a_i,
so is defined on the entire family. The threshold
block uses just (7).

## 6. Reading every finite-pd resolution at zero

Assume all s_l=0. Let F' be a minimal finite-length
projective resolution and C'=Γ⊗_A F' its reduction.
For each summand S₁⊗D of (7) or of the other indicated
tests, (3) of [the pd-two argument, §2](2027-01-01-071811-projective-dimension-two-is-already-undecidable-on-three-simples.md#2-low-degrees-in-a-general-square-zero-extension)
applies verbatim:

    H_n(D⊗_Γ C')=0                      (n≥1).

Indeed the S₁ from D_a still splits off its own first
syzygy, and projecting radical images onto each simple
summand in the ideal gives exactly the argument there.
Use multiplicity spaces U_n,V_n,W_n,T^l_n in degree n
at 0,1,2 and the respective leaves. Write

    α_{n,i}:V_n→U_{n−1}            along a_i,
    β_{n,j}:W_n→V_{n−1}            along b_j,
    γ^l_n:W_n→T^l_{n−1}            along c_l,
    δ^l_n:T^l_n→U_{n−1}            along a'_l.

By the disjoint pairs in the three disk tests, α_{n,0},
β_{n,0}, every γ^l_n and every δ^l_n are injective
for n≥1 and isomorphisms for n≥2. These tests see no
other entries, including any possible product terms,
as is immediate from their right actions in §4.

Use a column at j≥0 with spaces U_j,V_{j+1},W_{j+2},
T^l_{j+1}, taking im α_{1,0} at j=0 in place of U₀.
The coefficients of the square-zero composite on E*
give exactly the slides and relations from the
pd-two proof, so all α_{1,i} land in the specified
image and each column carries an R-module Z_j. From
the independent components c_l a'_l in (3) we also get

    δ^l_{j+1} γ^l_{j+2} = −α_{j+1,0} β_{j+2,0}.

No other product contributes here. In particular
even at j=0 the leaf arrows to U₀ have image the
specified space. Thus these indicated maps in each
column are those of (5) after the chosen identifications.

We only need the restriction of homology to vertices
0,1, and the tensor of C' with I. This avoids imposing
any unwarranted normal form on the remaining entries.
On restriction to 0,1 the projectives at 2 and the
leaves disappear. All remaining differential entries
are the α's, and they are injective from the top
at 1 by their constant component. Therefore

    (H_j C')|_{01} ≃ N_{01}(Z_j)                     (j≥1).             (11)

In taking I⊗_Γ C', every remaining entry with a left
factor d_l disappears because right d_l acts by zero
at these parameters on **all** the indicated summands.
By the bases in (2) the only other entries besides
the displayed maps are those from W_n to U_{n−1}
using E*, F or c_l a'_l. For n≥2 these go from one
column to the next higher one. The tensor complex
thus has subcomplexes consisting of all columns
from any given index upwards. The single-column
quotients are I⊗_Γ Q(Z_j)[j]. The residual quotient
below column zero has terms only in degrees 0,1
and the latter consists only of copies of I e₂.
This is a statement on the tensor complex itself,
so terms ignored there need not have been zero
in C'.

In the threshold block the ideal is semisimple on
the left at these parameters. The exact sequence

    0 → I⊗_Γ C' → F'|_Γ → C' → 0

therefore forces (11) to be semisimple. Thus Z_j=0
for j≥1. All projective terms above degree two vanish,
and reaching degree two requires nonzero Z₀. Conversely
(5) on any nonzero Z induces a minimal resolution of
pd two, by the exact disks. There is always a module
of pd one. Use the cokernel of the radical map

    Ae₂ → Ae₁ ⊕ ⨁_l Ae_l

with entries b₀ and c_l. On Γ it is injective by
the free Ωe₂ copy at b₀. On (7) it is injective
by the indicated tests.

## 7. The main block at zero

Write Z_j=(Y_j,Y'_j) for the two components of R=L×L.
The separate matrix-test summand gives invertibility
on Y_j for j≥1 and injectivity at j=0, by the same
argument as in [the positive classification, §5](2027-01-01-072031-all-positive-pairs-of-finitistic-dimensions-over-the-parameter-space.md#5-exact-control-of-all-finite-resolutions).
The tests supported at 1,0 see only the α's. Thus
in the filtration of I⊗C' the single-column tensors
have homology only in degrees j and j+1, given
by N(T₀Z_j) and N(T₁Z_j) from (8), allowing also
a cokernel in degree zero for the bottom column.

Add these tensors in descending order as in that
argument. In degree j≥1 the subcomplex of all
columns has homology an extension with submodule
N(T₀Z_j) and quotient N(T₁Z_{j−1}), since consecutive
columns have just one common homology index. This
homology embeds into H_j(I⊗C'), with quotient zero
except possibly at j=1 where it embeds in a sum
of I e₂. But H_j(I⊗C') is H_{j+1} C' for j≥1
by the displayed short exact sequence in §6.
After restriction to vertices 0,1 this is generated
at 0 by (11), so that possible quotient vanishes
on restriction too, since I e₂ has zero space
at 0. We get

    0 → N_{01}(T₀Z_j) → N_{01}(Z_{j+1}) → N_{01}(T₁Z_{j−1}) → 0.

Read this back by the fully faithful functor of §3.
The two outer terms come from different factors of
R. We obtain exactly

    Y_{j+1} ≃ T Y_j,                    Y'_{j+1} ≃ T Y_{j−1}     (j≥1).

Every nonzero column ends at index j+2, and the
only terms outside these columns are in degrees 0,1.
Consequently the upper bounds of the positive
classification, §5, apply without any change.

For clarity, choose the inputs of §§2–4 of that
classification for max(f,1), max(B,1). In either
size class put h equal to the desired positive
value. The threshold block uses H₁, nonzero in
that size class exactly for h≥2. In the main block
nonzero L-modules exist exactly for h≥3. If h<4,
T is zero on them. For h≥4 there is a nonzero
good identity input, and for t≥1 good terminating
inputs of last index t exist exactly for h≥t+4.
By the recurrence Y₁ is good terminating if nonzero,
and degree greater than four can occur only for
a positive last index t, then at most t+4. If
T vanishes, no column above index one can occur.
These give precisely the required upper bounds.

All lower bounds of §6 of that classification
carry over, using (5), (8) and the injective
cogenerator disk. On a nonzero zero-operation
input the induced resolution has length two, and
embedding the inflated module into the ideal of a
sum of projectives increases pd by one on taking
the quotient. On a good identity input take just
the second output of (8) for the additional column
in degree two, giving pd four. More explicitly
its resolution, shifted twice, maps into the first
ideal part shifted once by the derived inclusion,
and its own ideal part is acyclic. This cancels
all positive homology of the first ideal part.
On a good terminating input of last index t≥1
use both outputs and iterate on the first for
pd t+3, then embed as before for pd t+4. In each
case the additions to the differential take values
in the square-zero ideal. The column and minimality
proof in [the two-action construction, §6](2026-12-24-124641-two-simple-modules-suffice-for-infinite-little-finitistic-dimension.md#6-one-step-of-minimal-syzygy)
uses only these properties, the derived splitting
and the column length two. This proves the desired
thresholds when all s_l vanish.

## 8. Radical powers and the inequation

Before imposing q≠0, the entire square-zero extension
has radical sixth power zero. In fact (4) gives
the bound for the old radical J_Γ. On the right,
I J_Γ³=0 by §2 since d_l acts by zero for every
inactive leaf. For D_c this follows from its displayed
reverse maps even when some other s_h≠0. Also
J_Γ³ I J_Γ²=0, as two old right radical factors need
their left endpoint in Ω, and I e_Ω is supported
away from 0 on the left. This last assertion uses
the top terms of §5 and the fact that of the fixed
tests meeting the Ω vertices, only those with left
factor S₁ occur. These bounds prove the claim by
expanding a product of six radical elements.

For the inequation, use the fixed basis decomposition
into the span of the vertex idempotents and its
complement M, containing the ideal and all other
basis elements. Keep idempotent actions unchanged.
For products in M times M multiply the component
in M by q and the component at the idempotents by
q². This is associative, as seen first with an
indeterminate q, where after inverting it the map
multiplying M by q gives an isomorphism to the old
table. Thus the identities hold over the polynomial
ring and after substitution.

For q≠0 this is the same algebra on the fibre.
For q=0 the complement is the radical with square
zero. Every vertex has a nonzero radical element
starting there and one ending there, by (2) and
(7). Thus both left and right dimensions vanish.
The summands at vertex 1 of D_a used for thick
generation persist, as does the right socle at 1
in (7). All the desired conclusions hold for a
single piece, with the two blocks considered so
far separately.

## 9. Connections

Use the two blocks of each piece with the indicated
scaling, and connect main blocks to threshold blocks
by square-zero off-diagonal bimodules of the form

    S₁^{threshold} ⊗ D_a^{main}.

Include one from each main block to its own threshold
block, and one to the next threshold block when
there is one. The left character at 1 still exists
on the scaled table. On the right pull back D_a
by the scaling map, so its a₀ action is multiplied
by q from the main block. These bimodules are
annihilated by the old square-zero ideals and give
ordinary triangular connections, preserving the
radical bound. They ensure connectedness since
each individual block is connected. Indeed the
vertex projectives are linked by the nonzero
matrix positions in (2), the a_i and the Ω positions,
which remain nonzero spaces even under scaling.

Here is the check on finite resolutions of the
combined algebra. Restriction to each main block
is still a minimal projective resolution over that
block. There are no incoming connections there.
At a threshold block satisfying (1) the low-degree
proof of §6 applies verbatim to the projective
multiplicities there. The incoming bimodules simply
add semisimple left summands of the ideal complex.
In detail, on the threshold vertices the projection
of the resolution to the reduced complex over Γ
has kernel the sum of its old ideal part and the
incoming tensors with the corresponding reduced
main terms. The latter carry semisimple left action.
Projection onto each of the old test summands in
the simple-cycle proof still gives the old test
differential. The simples used there retain their
old resolutions because there are no outgoing edges
at a threshold block.

At a threshold block failing (1) no last nonzero
term in positive degree can use its projectives.
Indeed the right socle elements at every vertex
in §4 are in the ideal (7), so they kill also
each incoming bimodule. In the scaled case q=0
one may use radical elements, which also kill the
incoming bimodules since their left action is
semisimple. Therefore such a projective in the
last term would contradict injectivity, by the
right socle test. This proves the upper bounds
on the full resolution.

For lower bounds the threshold modules retain
their resolutions, and each new outgoing bimodule
on a main block satisfying (1) gives only exact
D_a disks on (5) under the identification at q≠0.
The lower-bound resolutions and the embeddings into
projective radicals still work. The opposite socle
and thick-generation arguments in §§4,8 also
persist, since the added products with the ideals
are zero and introduce no new simples.

The construction is over a free module of finite
rank with fixed bases, and the only arithmetic
parameters in its definition are evaluated by
polynomial substitution. Use one empty piece if
the common positive locus is empty. At each point
outside that locus every block gives zero on both
sides. At each point inside it at least one pair
of blocks gives precisely the required left values,
and the other pairs cannot raise them. This proves
the theorem.
