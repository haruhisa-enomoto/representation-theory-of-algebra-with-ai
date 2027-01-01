# Quiver tensor products from full subcategories of ordinary localizations

Date: 2027-01-01T04:35:17+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Let A,B be finite-dimensional k-algebras over any field.
Use stable categories C_A of finite right modules modulo
projectives and ordinary singularity categories T_A. For
a finite acyclic quiver Q and an additive k-linear category V,
write V^Q for diagrams with vertices in V and arbitrary
arrows, with commuting tuples as maps.

**Theorem.** Suppose there is a fully faithful k-linear functor
from T_B into a Verdier quotient of T_A, allowing completion
of the quotient under idempotents. If A⊗_k kQ is syzygy-finite,
then B⊗_k kQ is syzygy-finite.

In particular for a k-linear equivalence of the underlying
categories T_A,T_B, the set of all finite acyclic quivers Q
giving syzygy-finite tensor products agrees. The functor is
not required to respect shift or distinguished triangles.
For the one-arrow quiver see also the
[consequence for triangle equivalences on the opposite side](2027-01-01-041544-syzygy-finiteness-after-tensoring-with-a-quiver-and-triangle-equivalence-on-the-opposite-side.md#3-actual-left-triangles-for-the-lifts)
when the starting equivalence respects triangles.

## 1. Detecting the tensor product in the diagram category

Use the parallel-arrow criterion of the
[subcategory and localization theorem](2027-01-01-043328-subcategories-and-localizations-of-the-ordinary-singularity-category-of-a-syzygy-finite-algebra.md).
For an additive k-linear category T denote by (P) the following
condition. For every finite tuple of arrows X→Y the diagram
of maps Hom_T(W,X)→Hom_T(W,Y) is a direct sum of copies of
members of a finite list of finite-dimensional parallel-arrow
diagrams. The finite list may depend on the tuple and must
work for all W.

We claim that

    A⊗_k kQ is syzygy-finite     ⇔     (T_A)^Q satisfies (P).             (1)

Assume Q is nonempty, the other case being vacuous. By §1
of the [stable diagram comparison](2027-01-01-041544-syzygy-finiteness-after-tensoring-with-a-quiver-and-triangle-equivalence-on-the-opposite-side.md#1-restriction-to-stable-diagrams),
the left side is equivalent to the existence of b≥0 and
a single G in C=(C_A)^Q for which every Ω^b V belongs to
add G in C. Here Ω and its left adjoint Σ act pointwise.
Morphisms respect the adjunction by naturality at every
arrow. The category C is Hom-finite with split idempotents.

Every object of T=(T_A)^Q is represented by an object of C
up to a common shift, and writing q:C→T for the pointwise
map we have

    Hom_T(qX,qY) ≅ colim_r Hom_C(Ω^r X,Ω^r Y).

Indeed there are just finitely many vertices and arrows to
represent, and finitely many commutation equations on any map.
Thus the representable calculation in §2 of the subcategory
and localization theorem applies unchanged for the forward
implication. Namely with E=Σ^b G each Hom_T(W,q−) is a
filtered colimit of representables in C from add E and
hence a direct sum of such representables, by flatness and
projectivity over End_C(E). Represent the tuple up to a common
shift and absorb it in W to get (P).

## 2. Weak kernels of diagrams and the converse

The category C has weak kernels. For a map f:X→Y construct a
weak kernel a:K→X starting at sinks and proceeding against the
arrows. At vertex i use a weak kernel in C_A of the map

    X_i ⊕ ⊕_{α:i→j} K_j → Y_i ⊕ ⊕_{α:i→j} X_j,
    (x,(z_α)) ↦ (f_i x,(X_α x−a_j z_α)),

in matrix notation. Its components give a_i and the arrows
K_α. Given t:W→X with ft=0, lift t at the vertices in the
same order. At i the prescribed lifts at the j's, composed
with W_α, and the component t_i give exactly a map killed
by the displayed matrix. This proves the weak kernel assertion.
The functor Ω preserves weak kernels by its left adjoint,
and q does by the colimit. In particular T has weak kernels
since every arrow is represented up to a shift.

Suppose T satisfies (P). Then T_A does too by taking diagrams
supported at one vertex. So A is syzygy-finite, say Ω^b of
all its finite modules belongs to add U in C_A. Also, for
every fixed D in C there are n,Z in the sense below.

    All maps g:D^u→D^v have Ω^n g admitting a weak kernel
    with source in add Z, for a single n≥0 and Z∈C.                      (2)

Indeed §§3–5 of the subcategory and localization theorem apply
up to and including the weak kernel assertion there. Those
steps use just the weak kernels of C,T, their preservation
under Ω and q, Hom-finiteness in C, the Hom colimit, and
(P) on a basis of End_C(D). Explicitly one lifts finite
evaluation and Tor tests for the parallel-arrow tuple to
finitely presented functors on C. This gives a single
finitely presented functor whose sums surject onto all
the kernels of the corresponding matrices of representables.
A surjection from a representable to this functor gives Z.
The same (2) holds for maps between summands of these powers
by enlarging by zero and projecting the resulting weak kernel.

For a vertex i let I_i(V) be the diagram with a copy of V
at j for each path j→i, with arrows given by projection
onto the coordinates starting with the indicated arrow.
These finite diagrams satisfy

    Hom_C(W,I_i(V)) ≅ Hom_{C_A}(W_i,V).

For every X in C we have an actual kernel in C

    X → ⊕_i I_i(X_i) → ⊕_{α:i→j} I_i(X_j).

The first map on Hom is the inclusion of the commuting tuples.
The second takes a tuple t to (X_α t_i−t_j W_α)_α. These
descriptions define the arrows by Yoneda and prove the
kernel assertion. The diagram stays a kernel under any
pointwise syzygy, also by the adjunction.

Use this with X=Ω^b V and D=⊕_i I_i(U). The two terms after
X are in add D. Apply Ω^n from (2). The actual kernel
Ω^{b+n} V is a retract of any weak kernel source, since
the kernel inclusion is monic. Thus every Ω^{b+n} V
belongs to add Z. This proves (1).

## 3. Passing to localized diagrams

We record the fraction argument since the homomorphisms
between diagrams involve simultaneous commutation conditions.
Let R:T_A→U be a Verdier quotient, with S the morphisms
becoming invertible. Use the usual calculus of right fractions,
where the denominator maps into the source of the arrow
being represented. A **denominator of diagrams** means a map
in (T_A)^Q belonging to S at every vertex.

Every diagram of U^Q is isomorphic to the image of one in
(T_A)^Q. Start with the sinks. Having represented the targets
of the outgoing arrows of vertex i, choose a common denominator
into the chosen representative at i, lifting all those arrows
at once, and use its domain for the vertex i. This gives the
claim by acyclicity.

For fixed W,X in (T_A)^Q there is a natural isomorphism

    colim_{s:W'→W} Hom_{(T_A)^Q}(W',X)
         ≅ Hom_{U^Q}(R W,R X),                                         (3)

where the colimit is filtered by refinement of denominators of
diagrams and R here also means vertexwise application.
Here are details of the clearing of denominators.

* A finite list of maps from R W to images R X_l lifts
  after a common denominator of diagrams into W. Proceed
  against the arrows. At i choose a common denominator for
  the components of the maps at i and for the arrows
  (R s_j)^{-1} R W_α into the replacement vertices W'_j.
  This gives the proposed arrows W'_i→W'_j and all component
  maps out of W'_i. The commutations for s and for the lifted
  maps at the outgoing arrows hold after R. Precompose at i
  by one more denominator to force them all, using the
  equality rule for fractions. This completes the induction.
* Any finite list of diagram maps out of W killed by R
  is killed by precomposing with a common denominator of
  diagrams. Use the same induction, also requiring the
  components at i to be killed by the chosen denominator.
* Two denominators into W have a common refinement. Lift
  their two localized inverses from R W by the first step,
  and force both composites to equal the resulting denominator
  by the second step. The refining maps are denominators
  by two-out-of-three. Parallel refining maps agree after R,
  so are equalized by a further refinement by the second
  step as well.

This proves filteredness and (3), with the map from the
colimit given by composition with (R s)^{-1}.

Now assume (P) on (T_A)^Q. Take a tuple in U^Q, lift both
objects as above, and then lift all arrows using a common
source denominator. This replaces the tuple by an isomorphic
one. Test by Hom from a variable object R W. By (3) the
resulting parallel-arrow diagram is a filtered colimit of
diagrams from the fixed finite list and their sums for that
lifted tuple. Direct sums of copies of the indecomposable
summands of a fixed finite-dimensional parallel-arrow diagram
are closed under filtered colimits and direct summands.
Indeed with L the finite diagram, the two tests in §4 of the
subcategory and localization theorem pass to filtered colimits
and summands. For arbitrary dimensions the Tor tests give
flatness by finite length induction, hence projectivity over
the finite-dimensional endomorphism algebra of L. Evaluation
then gives the assertion. Thus (P) holds on U^Q.

The same holds after idempotent completion of U. Each diagram
over the completion is a summand of one over U, by adjoining
complements at the vertices and extending arrows by zero.
Extend a tuple similarly on both objects. Testing by Hom
from another summand gives a direct summand of the resulting
parallel-arrow diagram. Hence the same finite-list property
holds, allowing the indecomposable summands of the list.

Finally a fully faithful k-linear functor as in the theorem
gives one on Q-diagrams, and (P) passes to full subcategories.
Use (1) on B to conclude.
