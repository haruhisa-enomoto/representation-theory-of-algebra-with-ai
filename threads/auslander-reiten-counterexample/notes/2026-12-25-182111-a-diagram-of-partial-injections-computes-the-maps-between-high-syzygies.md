# A diagram of partial injections computes the maps between high syzygies

Date: 2026-12-25T18:21:11+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Start with a module M with one first self-extension
x, and with a specified line at a vertex. A list of
n copies of M has n elementary first extensions, one
for each position. A partial injection between lists
tells us which of these extensions to keep and where
to put them. It also defines an exact operation on
**arbitrary** modules over the corresponding tensor
powers. Keep the matched actions, evaluate the lost
ones at the specified vertex, and tensor with M at
the new positions.

This gives two rules for constructing counterexamples
to the Auslander–Reiten conjecture (ARC).

* All ordinary extension calculations on the induced
  modules, including composition and cones, can be
  made with exterior algebras on the finite sets.
* Under one vanishing hypothesis on M, the calculation
  on high syzygies uses the same exterior algebras.
  First discard **every** comparison matching no
  position, even if it arose as a composite of
  comparisons that do match positions.

In particular a nonzero finite construction with no
positive self-maps after the deletion gives an
ordinary ARC counterexample. In §6 we show that the
test is necessary too for the specified class of
objects, and explain how to use it over arbitrary
fields. The final sections give concrete examples.
All results used from the repository have status
proved/agent.

## 1. The algebra

Work over a field k with left modules over finite-dimensional
algebras. Take a finite R-module M, an idempotent e of
R and a fixed identification eM=k. Assume

    Ext*_R(M,M) = k·1 ⊕ k·x,       |x|=1.                              (1)

First take a finite directed category C, so that
all nonidentity arrows strictly increase an ordering
of the objects. Write B=kC for its algebra. Give
each i a nonempty finite set I_i, and each arrow
f:i→j a partial injection

    f_* : I_i ⇢ I_j.

This is an injection on a subset, possibly empty.
Composition keeps exactly those elements carried all
the way through. Require identities and composition
to be respected. The rank of f is the number kept.
We will also allow some products in B to be zero,
as specified below.

Write R_i=R^{⊗I_i}, M_i=M^{⊠I_i}, where ⊠ means
the exterior tensor product of modules. For f:i→j
define F_f:R_i-mod → R_j-mod as follows.

1. Apply e in all source factors not matched by f.
2. Carry the remaining actions to their new positions.
3. Tensor in one copy of M at each missing position
   of the target.

These are exact functors. In particular F_f M_i=M_j
canonically. The comparison F_g F_f≃F_{gf} uses
eM=k on each position born and lost during the
composition. The comparisons are associative, as
can be checked separately on each string of matched
positions. We use the ordinary symmetry of vector
spaces for modules and the signed symmetry for
complexes.

Let Γ be the algebra of the diagrams with R_i-modules
U_i and compatible maps F_f U_i→U_j. More explicitly,
use the bimodule F_f(R_i) for the f block, with
right multiplication induced from that on R_i.
Tensoring with this bimodule realizes F_f by checking
on free presentations. Multiply blocks by the natural
comparisons above. Elements corresponding to distinct
parallel arrows are in separate summands. In particular
the identity blocks are R_i. This defines a finite
triangular algebra with all blocks projective over
their source on the right.

We allow the following variant throughout. The spaces
of arrows B_{ji} can be finite-dimensional vector
spaces graded by the partial injections I_i⇢I_j.
Composition is bilinear and respects this grading.
Each endomorphism space is k on the identity and
the order is still directed. Choose homogeneous bases,
use a copy of the bimodule for every basis arrow,
and multiply using the structure constants of B.
This covers zero products and linear relations between
arrows carrying the same partial injection. The
formulas use basis arrows, with linear extension.

For a B-module V put

    T(V)_i = M_i ⊗ₖ V_i,

with maps those of V using the identification on M.
This is exact and applies termwise to complexes. Let
J_i denote induction from R_i. It is exact, left
adjoint to evaluation, and preserves projectives.
For the vertex projective B e_i one has

    T(B e_i) = T_i := J_i M_i.                                           (2)

Here e_i is a block idempotent, separate from e.
Indeed at j both sides give one copy of M_j for
each basis arrow from i. Maps between the vertex
projectives use the same multiplication table on
both sides.

## 2. The exterior algebra rule

Write L_i for the vector space with basis I_i. An
arrow f carries a matched basis vector to the
corresponding vector and all others to zero. Denote
by f_* also this linear map and its exterior powers.
For a complex W of B-modules, let W⊗Λ^q L have
entries W_i⊗Λ^q L_i and arrow maps W_f⊗Λ^q f_*
on homogeneous basis arrows. Extend linearly.
This is well defined even in the variant with
zero relations, where L alone need not be a
B-module. Put

    E(W) = ⊕_{q≥0} (W⊗Λ^q L)[−q].

A shift [s] lowers cochain degrees by s. Thus q
counts positively. Write [U,V]^p for degree p
derived maps, or Extᵖ for modules.

**First rule.** For bounded complexes of finite
B-modules there are isomorphisms

    [T(V),T(W)]^n_Γ = ⊕_q [V,W⊗Λ^q L]^{n−q}_B.                          (3)

Composition on the right takes V→E(W) and W→E(Z),
applies the latter to the W factor, then multiplies
in each exterior algebra, with the signed tensor
convention for complexes. In particular on a finite
poset and the constant module k, (3) reads

    Extⁿ_Γ(T(k),T(k)) = ⊕_q H^{n−q}(C,Λ^q L).                           (4)

The cochains on chains i₀<⋯<i_p have values in
Λ^q L_{i_p}. Use the alternating face maps, carrying
the last value forward when dropping the last vertex.
Indeed the ordinary resolution of the constant module
puts B e_{i_p} on each such chain, with the deletion
maps. At a vertex j the augmented chains have final
object j and are contracted by appending j. This
proves (4) directly from (3).

In fact (3) has a version for constructing new objects
by cones. Define a graded category D with zero differential,
one object D_i per vertex, and

    D(D_j,D_i) = ⊕_{f:i→j} Λ L_j,                                       (5)

where the exterior generators have degree one.
For f:i→j, g:j→l the composition in this order is

    (f,b) ∘ (g,c) = (gf, g_*(b) ∧ c).                                  (6)

Use the multiplication in B, extending the right
side linearly. The full dg subcategory of derived
Γ-modules on the T_i is quasi-equivalent to D. Thus
one may form finite sums, shifts and successive cones
in (5)–(6) and use graded matrices to calculate
all maps between the results. We prove the dg
statement because equality of graded Ext spaces
alone need not give this conclusion.

## 3. Why the exterior calculation is simultaneous

Choose a projective resolution P of M in nonpositive
degrees with finite terms, and augmentation π:P→M.
Choose a chain map u:k→eP lifting the identity of
k=eM. Any lift in degree zero works. Resolve T_i by

    C_i = J_i P^{⊠I_i}.

For f:i→j take the chain map p_f:C_j→C_i whose
adjoint is

    P^{⊠I_j} → F_f(P^{⊠I_i}).

Use identities on matched factors, π on the new
positions, and u to fill the lost positions of the
source. This is a lift of the corresponding map in
(2). These lifts multiply strictly. At a position
inserted and then removed the composite is eπ u=1.
All other strings give an identity, π, u or the tensor
of the endpoint maps. For linear products the same
check applies before distributing the coefficients.

A representative in End_R(P) of x need not square
to zero on the nose. Use the free graded associative
algebra H on y₁,y₂,… in degree one with differential

    d y_n = Σ_{a+b=n, a,b>0} y_a y_b.

Indeed d² vanishes by cancellation on triples.
The map H→Λ(kx) taking y₁ to x and all higher y_n
to zero is a quasi-isomorphism. To see this give y_n
weight n. The weight n words correspond to the subsets
of the n−1 possible cuts in a string of n letters.
The differential inserts one new cut, with the sign
given by the number of earlier cuts. For n>1 it is
contracted by deleting the first possible cut if
present, and giving zero otherwise. Weights 0 and 1
give the two desired classes.

There is also a quasi-isomorphism H→End_R(P).
Send y₁ to any cocycle for x. Choose each next image
by the differential formula. The required right side
is closed by the same triple cancellation, and
H² End_R(P)=0 by (1). This gives the map, which
induces the isomorphism by the preceding calculation.
Crucially each y_n acts by zero on u, for degree
reasons, so a factor lost by a partial injection
acts there by its augmentation.

Use (5)–(6) first with H^{⊗I_j} in place of Λ L_j,
carrying the retained factors forward, augmenting
those lost and inserting units at new positions.
This dg category maps to D by the first
quasi-isomorphism on each factor. It also maps
to the complexes C_i by

    (f,b) ↦ p_f b,

where b acts by the second map on the tensor
resolution, followed by induction. Indeed

    b p_g = p_g g_*(b).

On a retained factor this is the identity comparison,
and on a forgotten one it is the augmentation
calculation with u. There is no condition on π
against a positive-degree operator at a new factor,
since b only acts on the earlier positions.
The signed tensor convention handles permutations.
This proves compatibility with all products.

The latter functor is a quasi-isomorphism on each
space of maps. By adjunction the component at f has
target complex

    Hom_{R_j}(P^{⊠I_j}, F_f(P^{⊠I_i})).

Mapping the second argument to M_j is a quasi-isomorphism
on Hom, by exactness of F_f and the bounded-above
projective source. After this composition our map
is the tensor of the maps H→End_R(P)→Hom_R(P,M),
the last by augmentation. Each is a quasi-isomorphism.
The tensor computes Hom into M_j because the modules
in the resolution are finite and there are only
finitely many terms per position of the tensor
resolution. This proves the dg assertion in §2.

Here are details about its use. A finite iterated cone
can be written as a list of shifted terms with a strictly
triangular matrix of degree-one maps satisfying the
equation that the total differential squares to zero.
For two such lists the Hom differential is the original
one plus the signed commutator with those matrices.
A functor inducing quasi-isomorphisms on maps still
does so on lists by the finite filtration, or by the
cone exact sequences one term at a time. Conversely
a finite cone can be transported back along such a
functor on the same objects by lifting its defining
degree-zero cohomology class at each step. Homotopic
maps give isomorphic cones. This preserves the shifts
of the list.

Finally all bounded B-complexes have finite projective
representatives by directedness. Indeed resolve the
simples in descending order, since the radical of
each vertex projective is supported strictly later.
On projective complexes use their differentials on
both sides, with the maps p_f and the unit elements
of H. These give resolutions of the complexes T(V)
by the finite filtration and (2). With (5) the matrix
complex is just Hom_B(V,E(W)) on the projective
representatives, including the differentials and
composition. The functor E is exact on modules
componentwise, so it respects quasi-isomorphisms.
This proves (3).

## 4. What changes on high syzygies

For complexes of finite projectives bounded above
with bounded cohomology let Q be the complex of
maps modulo those with finitely many nonzero
components in each degree. This computes maps
in the [singularity category](../../representation-at-infinity/notes/2026-12-24-062320-quasi-functors-to-a-singularity-category-are-represented-by-bimodules.md#1-maps-on-tails-of-projective-resolutions).
Equivalently we use maps arbitrarily far along
resolutions up to homotopy there. Put

    I = RHom_R(M,R) ⊗ᴸ_R M,           O = RHom_R(M,M).

The first complex is represented by the subcomplex
of finite-component maps P→P. In fact it is
Hom_R(P,R)⊗_R P with direct sums in each total
degree. The comparison holds termwise by finite
projectivity and P is K-flat.

Fix f:i→j of rank t. For C_j→C_i the finite-component
complex on its summand is homotopy equivalent over k to

    I^{⊗t} ⊗ O^{⊗(|I_j|−t)}.                                             (7)

To see this, use adjunction componentwise as in §3.
The lost positions give eP, which retracts up to
homotopy onto k. All terms in F_f(P^{⊠I_i}) are
finite in each degree. The homotopies still preserve
finite support, so the lost positions may be removed.
Now separate factors by the tensor Hom identity
using direct sums. Each matched position gives
finite-component Hom from P to P and each new one
ordinary Hom from P to M. The latter is already
finite-component in each degree. In separating
these factors we used that in each fixed source
or target position there were only finitely many
tensor decompositions. This proves (7).

When t=0 the whole Hom summand has zero Q. Indeed
the target retracts up to homotopy onto M_j in
degree zero and all maps there have finite support
in each degree. When t>0 and I=0 in the derived
category, (7) is acyclic and ordinary maps compare
isomorphically to Q on cohomology.

### A quotient including zero composites

Let B⁺ be B modulo all arrows of rank zero. They
span an ideal since composition can only decrease
rank. A product that has lost every position on
the way is zero in B⁺ even if both factors survived.
Likewise let Γ⁺ be the algebra of diagrams for B⁺.
It is the quotient by exactly the corresponding
bimodules. This induces an equivalence on the dg
singularity categories by [the deletion theorem](../../representation-at-infinity/notes/2026-12-25-175954-what-is-lost-on-collapsing-a-branch-of-the-cylinder.md#2-removing-arrows-in-the-singularity-category).
Indeed each rank-zero bimodule has the form
M_j⊗ₖ e^{⊗I_i} R_i. One can also see full faithfulness
on the C_i immediately by the preceding homotopy.

Write π_! = B⁺⊗ᴸ_B−, using π here for the quotient.
Derived extension from Γ to Γ⁺ sends T(V) to

    T⁺(π_! V).                                                           (8)

Indeed on C_i it gives C_i⁺ term by term. On a basis
arrow it either gives the same lifted arrow or zero.
Apply the calculation on a finite projective representative
as in §3. In particular this operation on V is a
derived tensor, even if the original module was
specified by its vertex spaces and identity arrows.

**Second rule.** If I=0 then

    Hⁿ Q_Γ(T(V),T(W)) =
      ⊕_q [π_! V, (π_! W)⊗Λ^q L]^{n−q}_{B⁺}.                            (9)

In the formula Q is calculated on projective resolutions.
All products are as in §2. More generally on any finite
iterated cone apply (5)–(6) with the arrows of rank
zero set to zero, on both the object and its maps.
This is a dg description. Indeed the comparison from
ordinary Hom to Q is a quasi-isomorphism on every
pair of generators over Γ⁺ by (7), hence on all finite
cones. The functors of §3 commute with deletion on
each arrow and therefore give this rule also on cones
transported by lifting. This proves (9) and the
assertion about composition.

## 5. The size of a sufficient finite test

Suppose in addition to (1) that

    Ext^{>h}_R(M,R)=0,                 h≥0.

Use a finite cone construction Z from the T_i with
shifts in [a,b], including all shifts in the final
list. For an extension it is the two terms at the
ends of the short exact sequence that appear in
the list. Put

    r=max_i |I_i|,                n≥max(0,r max(1,h)+b).                 (10)

The following bounds will be useful.

* Maps from Z to Γ vanish in degrees above n.
  Indeed in testing T_j against an induced projective
  from i one tests against F_f(R_i). This is a product
  of projectives in the matched positions and copies
  of M in the others, with vector-space multiplicities.
  So the bound on each summand is th+|I_j|−t. Allow
  for the shifts and take triangles.
* Without assuming I=0, write top for the highest
  cohomology degree, taking the value −∞ on the zero complex.
  If top I≤0, the top of finite-component maps from
  Z⁺ to Z⁺ over Γ⁺ is at most

      top I + (r−1) + b−a.                                              (11)

  Here Z⁺ denotes the image by derived extension.
  Indeed now t≥1 for every summand and (7) has top
  at most t top I+|I_j|−t. For shifts s,s′ of source
  and target add s−s′. Filtering the complex of
  finite-component maps on a cone by its finite
  list of constituents gives the result.

Thus if

    top I ≤ −r−(b−a),                                                    (12)

the ordinary calculation over Γ⁺ is exactly the
singular calculation in degrees ≥0, including
composition. This finite bound will suffice below.

## 6. Producing ordinary counterexamples

Over Γ write C_Z for a bounded-above projective
representative of Z, and take the ordinary module

    K = coker(C_Z^{−n−1} → C_Z^{−n}).

One may take the minimal representative. The
cohomology of Z vanishes below −b by its list,
so the terms through degree −n give a resolution
of K. In the singularity category K agrees with
Z[−n], since all the discarded terms form a bounded
complex of projectives. Directly from (10) one has

    Extⁱ_Γ(K,Γ) = [Z,Γ]^{n+i}_Γ = 0        (i>0).

Consequently comparison to Q for K against any
module is invertible in positive degrees. Indeed
finite-component maps out of the resolution of K
have no positive cohomology. Filter by positions
of the target resolution, first taking finite
truncations and then the union. The term in target
position j contributes only degrees ≤−j.

**Criterion.** Assume (1), the regular bound and
(12), in particular allowing I=0. Compute the finite
cone Z by (5)–(6) and set every arrow of rank zero
to zero, obtaining a finite cone Z⁺ in the graded
category for B⁺. Then K is an ARC counterexample
if and only if

    Z⁺ ≠ 0,                 [Z⁺,Z⁺]^i=0  for every i>0.                 (13)

Here zero is tested up to homotopy. Indeed the
positive self-Ext of K has just been identified with
the positive part of that graded calculation by
(7), (10)–(12) and the deletion theorem. The degree-zero comparison says K is
nonzero in the singularity category precisely when
Z⁺≠0. A finite-pd K with the regular vanishing must
be projective, by testing the last map of a minimal
resolution against the regular module. This proves
the equivalence. For (1) alone the same cone
calculation without deletion gives ordinary maps
in the bounded derived category, whether or not
they control high syzygies.

One can therefore start with just a finite directed
algebra labelled by partial injections and seek a
nonzero **presilting** finite cone in (5), meaning
one with no positive self-maps. Products losing all
coordinates may be set equal to zero from the outset.
There is no need to lift a solution over B⁺ to one
over B. Take Γ⁺ itself. If I=0 the whole subcategory
built by these finite operations embeds fully
faithfully in the singularity category.

There are inputs both in the elementary case and
over an arbitrary field.

* With an infinite-order unit take a unicyclic
  hereditary quiver with the twisted differential
  of [the three diagrams](2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md#1-the-input).
  It has h=1 and I=0. For example exactness of all
  the rows in §7 there gives the latter by first
  taking cohomology of Hom_R(P,R) in the tensor
  computing I. Truncate that complex above h, which
  is allowed by K-flatness of P, to have a bounded
  direction. The remaining homology groups are those
  very rows.
* Over every field take the [module at the bottom](2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md#1-a-rule-for-an-arbitrary-complex-of-bimodules)
  with the [two ordinary Kronecker representations](2026-12-25-174132-multiplication-of-binary-forms-gives-the-ordinary-algebra-over-every-field.md#the-ordinary-algebra-at-the-bottom).
  Its regular bound h is independent of the length d
  there. One may increase d arbitrarily, since the
  proof only uses the separation of degrees and
  d greater than the indicated bounds. It gives
  top I≤h−d, so choose also d≥h+r+(b−a).
  This transports **any fixed finite solution**
  of (13) over the given field. The associated
  algebra may depend on the range of shifts.

## 7. Two obstructions and the number of tensor factors

Assume first that the comparisons of rank zero have
been removed. Every finite list has Euler characteristic
zero against every other list in (5). Indeed for each
arrow the Euler characteristic of its space of maps is
(1−1)^{|I_j|}=0, with |I_j|>0. Take shifted sums, and
use additivity or simply compute on the matrix complex.

In particular any nonzero solution of (13) has negative
self-maps. For an ordinary nonzero B⁺-module V the
self-calculation (3) has its identity and no negative
terms. Thus **one can never use just T⁺(V)** in (13).
The same obstruction applies if π_!V has even one
direct summand isomorphic to a nonzero module up to
shift. For example this holds for every nonzero bounded
complex over a hereditary B⁺. The truncation triangles
then split by the vanishing of all Ext from degree
two on. For a nonzero bounded B-complex V the complex
π_!V is still nonzero. A minimal projective representative
stays minimal with exactly the same terms by label, and
a nonzero bounded minimal projective complex cannot be
acyclic. Here and in these obstructions a nonzero
complex means a nonzero derived object.

Even allowing arbitrary finite cones, if **all sets
have just one element**, (13) is impossible. One way
to prove this for every field, including those without
an infinite-order unit, is to extend a putative finite
solution to the rational function field k(t). The
cohomology of the finite matrix calculation extends
as well. Use the elementary input with parameter t.
Now each surviving arrow is an identity on the only
position. The diagonal blocks have bounded Betti numbers
for every module and the off-diagonal blocks are
projective on the right. The [triangular bound and
rigidity obstruction](../../representation-at-infinity/notes/2026-12-25-175954-what-is-lost-on-collapsing-a-branch-of-the-cylinder.md#consequences) exclude ARC
failure over the resulting algebra, contradicting §6.
The same argument applies to any direct factor of
the diagram having only such sets.

There is a general bound in the other direction for
the hereditary input. For sets of size at most r,
all Betti numbers of all Γ-modules are O((j+1)^{r−1})
in resolution position j. The argument is that of
[the three diagrams](2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md#9-the-growth-of-resolutions).
Use bounded Betti numbers at each simple of R,
tensor on at most r factors for each diagonal simple,
and use the triangular bound. This needs the split
basic property of R in the indicated example.

## 8. How the three quivers fit the rule

In [the elementary construction](2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md#2-drawing-the-algebra-and-its-two-modules)
replace R,M,e by a singleton list, replace a tensor
product by concatenation, and replace the scalar
algebra by the empty list. The first diagram has
lists {a}→{a,b}←{b} with insertions. Its constant
module L has one class in degree three. In (4) the
coefficient at {a,b} in exterior degree two occurs
alone at the central vertex. Thus the two arrows
give one cokernel class with an extra cochain degree.
It is the join class.

The second diagram has two singleton lists mapping
to the empty one. In the actual algebra this diagram
is always tensored with the first. Use coordinates
c₁,c₂ on its two branches, no extra coordinate on
the common sink. The ordinary calculation gives a
first extension for each c_i. The two comparison
maps from the extra singleton {c} keep c on the
indicated branch and forget it elsewhere.

More precisely expand the third quiver into blocks,
retaining all its internal comparisons.

* Positions 0 and 6 have the singleton {c}.
* At 1,2,4,5 put the first diagram with c appended
  everywhere.
* At 3 take the product of the first two diagrams
  with lists concatenated.
* From an end to its neighbour map to every internal
  vertex, keeping c. On the two identity arrows use
  every internal comparison of the first diagram
  and keep c. Into 3 use every internal comparison
  of the first diagram and the indicated partial
  match on c, separately for every destination in
  the second diagram.

In particular there is one external comparison per
allowed pair in these rules. Multiplication by
internal comparisons is composition of the indicated
matches. This is precisely the previous algebra,
as can be checked on the image of each free vertex
module. Insertion at the end uses the constant module
on the first diagram. The two other operations use
the identity functor on the first diagram and the
two indicated branches. All sets are nonempty in
the expanded diagram. Every composite keeps c or
at least one of a,b. Thus B⁺=B.

The two supports X,Y there are T of ordinary constant
diagrams on their supports. The cross extension is
the product of a,b in exterior degree two with a
connecting class for the join and one across the cut,
of total degree four. The multiplications by the two
end classes in exterior degree one give the indicated
c₁ and c₂ independently. This yields (13) for the
extension of X[−3] by Y, using the two-column argument
of [§6 there](2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md#6-the-conclusion). The shift
convention is that a syzygy corresponds to [−1].
In particular the nontrivial cone cannot be replaced
by an ordinary B-module in the sense of §7.

The rule also explains the unsuccessful construction
with just two singleton ends, two singleton branches
and an empty central list. The central induction is
then projective. Omitting it and all rank-zero arrows
leaves two independent one-arrow diagrams.
Their singular objects give the two surviving
first self-extensions computed in [the direct example](../../representation-at-infinity/notes/2026-12-25-175954-what-is-lost-on-collapsing-a-branch-of-the-cylinder.md#4-the-calculation-with-no-boundary-factor).
