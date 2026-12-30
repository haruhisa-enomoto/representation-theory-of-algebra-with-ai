Date: 2026-09-07T15:41:30+09:00
Agent: Codex
Status: proved/agent; the normed-basis construction remains open

# Binary mesh forms and prime-field models for a fixed module category

## 1. Exact scope

Let k be algebraically closed of characteristic two. Let C be the graded
mesh category obtained from ind(mod A) for a given basic representation-
finite finite-dimensional algebra A. By the
[projective-ray comparison](2026-09-07-151801-projective-ray-comparison-without-zero-detection.md),
add C is mod A0, where A0 is the opposite of its projective corner
and A0≅k ray(A). In particular C is itself a finite module category
on indecomposables, already in homogeneous mesh form.

Let I index its residual periodic components from the exact characteristic-two
calculation. Each has one correction representative p_i of mesh-value
degree d_i=2s_i+2, at a chosen center row. These representatives are literal
paths, with coefficient one, after normalizing scalar meshes. The
[intrinsic-marking theorem](2026-09-07-150607-intrinsic-periodic-marking-in-characteristic-two.md)
gives the completed presentations

```text
B_lambda = k<<Q>> / closure(r_v−sum_i lambda_i(p_i)_v).   (1)
```

For supplied filtered categories with grading C, it previously established
the normal form (1), local integration, and invariance of the nonzero
support. The following stronger conclusions now hold.

1. Every scalar mesh coefficient of the full Q can be normalized to one.
   Independent dilations on its periodic components extend to the whole
   quiver while preserving the homogeneous mesh ideal. Consequently every
   parameter vector is equivalent, fixing objects, to its zero/one vector.
2. Every vector lambda in k^I gives a finite B_lambda with gr B_lambda=C.
   More generally, every completed higher perturbation of the quadratic
   meshes of this C retains its full associated grading.
3. Every such B_lambda is the category of indecomposables of a finite
   module category, with the same tau-sequence objects and projective and
   injective boundaries as C. Thus every binary support on this fixed C
   occurs. This does not assert that every residual abstract D/E model
   occurs in some C of the stated kind.
4. With all objects labelled, and allowing object-fixing isomorphisms
   without requiring their graded map to be the identity, the categories
   with associated grading C are classified exactly by subsets of I.
   With object permutations allowed, take the orbits under the action of
   graded automorphisms of C on these subsets.
5. The original algebra A has a split model over F2. There is a finite-
   dimensional F2-algebra A_2 with A≅k tensor_(F2) A_2. Its indecomposable
   modules are absolutely indecomposable, have residue endomorphism field
   F2, and extend bijectively to the indecomposable A-modules. The same
   statement holds for every binary form attached to this fixed C and,
   by split block enlargement, for nonbasic A.

The uniform argument for assertion 2 is a dimension comparison using the
length-two projective resolutions supplied by almost split sequences.
It is stronger and shorter in the actual module-category scope than
the earlier local Hochschild integration argument. That earlier theorem
retains its separate scope for abstract residual stable mesh categories,
which need not be module categories.

The scalar extension and independent-dilation arguments in Sections 2–3
need only a finite scalar mesh category satisfying deletion-brick. They
classify all forms which retain that grading by the supports which actually
occur. The assertion that every support occurs, and its module realization,
use the stronger module-category hypothesis of this note.

These conclusions do not yet construct a normed multiplicative basis of
the deformed projective corner. A presentation over F2 can still have
products which are sums of several basis elements. The active basis
goal therefore remains incomplete.

## 2. Normalize all scalar meshes, including the nonperiodic part

Write the given meshes as

```text
r_v = sum_(a:u->v) c_(v,a) (sigma a)a,
c_(v,a) in k*.                                          (2)
```

We seek arrow scalings mu_a and row scalings nu_v such that the
diagonal path-algebra map sends r_v to nu_v times the mesh with
every coefficient one. The equations are

```text
mu_(sigma a) mu_a = nu_v / c_(v,a).                      (3)
```

On every nontrivial periodic component, the scalar gauges in the
[Dynkin orbit proof](2026-09-07-104547-dynkin-orbit-mesh-vanishing.md),
Section 2, solve these equations. For a rooted diagram quotient the
translation-cycle lengths N_u,N_v on a parent-child edge satisfy
N_u|N_v. The product of the row scales on the child orbit is a
prescribed constant times the corresponding parent product to the
power N_v/N_u. Assign these products down the rooted orbit tree;
the edge recurrence then supplies the arrow scales. The odd even-A
fold is handled by the same recurrence advancing the residue index
by two, which visits every residue because the period is odd.
In characteristic two all canonical mesh signs are one. These
arguments require no averaging or root extraction.

We extend the resulting scales to the rest of Q. The partial mate
permutation sigma on arrows has finite cycles and finite chains.
Its cycles are exactly the arrows with both endpoints periodic:
on such arrows all mates are defined and remain periodic; conversely
sigma^2 translates both endpoints, so a sigma-cycle forces both
endpoints onto translation cycles.

All cycles have therefore already been scaled. Choose the remaining
row scales arbitrarily, say equal to one. A remaining mate chain can
be written a_0,...,a_m with sigma(a_(j+1))=a_j. Equation (3) on
this chain gives successively

```text
mu_(a_(j+1)) = nu_(target a_(j+1))
                / (c_(target a_(j+1),a_(j+1)) mu_(a_j)). (4)
```

Choose mu_(a_0)=1 and use (4). There is no terminal consistency
condition: the chain has no cyclic identification. Different chains
have disjoint arrow sets, while their shared row scales were fixed
in advance. Every term of every mesh is covered by one of these
equations. This proves scalar normalization on all of Q. Empty mesh
rows, if permitted in the abstract convention, impose no equation.

Henceforth r_v means the sum with all coefficients one. Apply the
global correction normal form in these normalized coordinates.

## 3. Extend independent component dilations

Choose arbitrary c_i in k* for the residual components; put c=1 on
all other periodic components. Set mu_a=c_i on every arrow wholly
inside component i, and nu_v=c_i^2 on its vertices. On every other
vertex choose nu_v=1. Along each mate chain choose its first arrow
scale freely and solve

```text
mu_(a_j) mu_(a_(j+1)) = nu_(target a_(j+1)).              (5)
```

The internal arrows are mate cycles, so none is an already fixed arrow
of one of these chains. The same argument as in Section 2 proves
that the resulting diagonal automorphism phi of the full completed
path algebra satisfies

```text
phi(r_v)=nu_v r_v.                                      (6)
```

Since p_i uses only internal arrows of component i,
phi(p_i)=c_i^(d_i) p_i. At its center row nu_v=c_i^2. Thus phi
induces an object-fixing isomorphism

```text
B_lambda is isomorphic to B_(lambda'),
lambda'_i = lambda_i c_i^(d_i−2).                        (7)
```

For lambda_i nonzero choose c_i^(d_i−2)=lambda_i^(-1).
Algebraic closedness supplies the root; separability is not required.
All nonzero coordinates become one independently, including when
different components are joined through nonperiodic vertices.

The intrinsic-marking theorem shows that two binary normal forms with
different supports cannot be isomorphic by an object-fixing map.
Together with existence of the global normal form and (7), this
classifies all forms that retain grading C by their support.
Section 5 proves that, in the present module-category scope, every
support does retain that grading.

For arbitrary object permutations, an isomorphism induces a graded
automorphism of C transporting its intrinsic marking. Conversely,
transport a normal form by such a graded automorphism, using its
linear arrow action on the tensor path algebra. The transported
algebra still has grading C and the transported marking. The normal
form and (7) identify it with the corresponding binary form.
Thus the stated orbit description is exact. No assertion that a
graded automorphism lifts unchanged to every deformed form is needed.

## 4. A uniform dimension argument for completed perturbations

We use the following elementary general lemma over any field F.
Let C_F=FQ/(r_1,...,r_t) be finite-dimensional and graded, with
homogeneous relations of degree at least two. Assume that the usual
arrow-prefix relation presentations of its right simple modules are
exact with zero second kernel. Equivalently, in those presentations
the relation generators give projective resolutions of length at
most two. Let f_i have strictly higher order than r_i, with the
same endpoints, and put

```text
B_F = F<<Q>> / closure(r_i−f_i).                         (8)
```

Then B_F is finite-dimensional and the natural map C_F -> gr B_F
is an isomorphism.

First, the completion upper-bound argument from Section 2 of the
[integration note](2026-09-07-144241-all-residual-mesh-coordinates-integrate.md)
applies unchanged. Leading relations give a surjection C_F -> gr B_F.
If C_F has no path degrees above L, the separated quotient filtration
stabilizes and hence is zero at L+1. Therefore B_F is finite, its
arrow ideal is its radical, and its dimension matrix satisfies

```text
H_B <= H_C entrywise,
(H_B)_(i,j)=dim_F B_F(i,j).                              (9)
```

Here is the opposite inequality. Let M_(i,j) count arrows i->j and
R_(i,j) count the displayed relations from i to j, and put
Z=I−M+R. Write P_i=B_F(i,−) for right representables. Splitting
each relation according to its first arrow gives exact sequences

```text
0 -> K_i -> direct sum_(relations i->j) P_j
          -> direct sum_(arrows i->j) P_j -> P_i -> S_i -> 0. (10)
```

We justify exactness with completed relations. Decompose a formal
path expression starting at i as sum_a a u_a and take the classes
of the suffixes u_a in B_F. This is a continuous map to a finite
direct sum of the P_j. The first-arrow suffix of a contextual
relation v(r_l−f_l)w is zero in that sum if v is nonempty, since
its suffix still contains the relation. If v is empty it is the
corresponding relation column multiplied by w. Images of the closed
ideal therefore lie in the right module generated by the relation
columns; that module is closed because it is finite-dimensional.
Conversely those columns lie in the kernel of multiplication by
the first arrows. Every kernel element lifts to a formal expression
in the closed relation ideal, which proves exactness in (10).

Taking dimension vectors in (10), with K the matrix whose ith row
is the dimension vector of K_i, gives

```text
Z H_B = I+K,
K >= 0 entrywise.                                       (11)
```

For C_F the hypothesis says its analogous K is zero, so
Z H_C=I. These are square integer matrices, hence H_C=Z^(-1).
Multiplying (11) on the left by H_C gives

```text
H_B = H_C + H_C K >= H_C.                               (12)
```

Together with (9), this forces equality of all dimensions. The
graded surjection is an isomorphism, and (11) also gives K=0.
This proves the lemma. No deformation obstruction group, overlap
test, or geometric openness theorem is used.

For the C in Section 1, the hypothesis is precisely the ordinary
almost split projective resolution. For a noninjective indecomposable
X, its almost split sequence
0->X->H->tau^(-1)X->0 yields the covariant-representable resolution
of the right simple at X. Its arrows are the first-arrow coefficients
of the mesh relation starting at X, and the leftmost representable
map is injective because H->tau^(-1)X is an epimorphism. At an
injective X, the boundary map X->X/soc X is epic and gives the
resolution of length at most one. These are exactly the arrow-prefix
presentations, with their quadratic mesh relation generators.

Thus the lemma applies to every higher mesh perturbation of this C,
including every parameter vector in (1), over any field over which
this homogeneous module category has been defined.

## 5. The perturbed category is again a module category

Let B have a completed higher mesh presentation as above. The lemma
gives gr B=C. For a nonprojective vertex v, factor its deformed
relation by last arrows:

```text
r_v−f_v = sum_(a:u->v) u_a a,
u_a = sigma a + terms of order at least two.             (13)
```

In B, let u:tau v -> direct sum_(a:u->v) u be the column of the
u_a, and let q be the map from that sum to v with components a.
Equation (13) gives uq=0. Its associated graded maps are exactly
the two maps of the almost split sequence in C.

The two representable sequences are exact in B because they are
exact in their associated grading. This filtered assertion can be
checked directly. The least-degree term of a kernel element lies
in the corresponding graded kernel, hence is the image of a term
of degree one less. Lift and subtract that image. The remaining
kernel element has larger degree; iterate until radical nilpotence
ends the process. Surjectivity onto the representable radical is
proved by the same successive lifting. Injectivity follows because
a nonzero least-degree term cannot map to zero under the injective
graded map. This argument works on both representable sides of
the pair (u,q), with the shifts given by its degree-one maps.

It follows that u is monic and left almost split, and q is epic
and right almost split, with the required weak kernel and cokernel
properties. Minimality follows from their unchanged irreducible
classes. At the projective and injective boundaries, the incoming
or outgoing arrow maps have the same injectivity or epimorphism
argument as their graded counterparts. Thus add B is a strict
tau-category with exactly the objects of all tau-sequences of C.

The positive integer length function furnished by mod A0 remains
additive on these tau-sequences, with strictly positive boundary
defects at exactly the same projectives and injectives. The already
recursively audited Iyama realization theorem, 3.3(5)->(3),(6),
applies to the finite additive category add B. It is therefore
an abelian module category. Projective-generator evaluation identifies
it with the finite module category of the opposite of its original
projective corner, exactly as in the projective-ray comparison.

In particular every binary support on this given C produces a
representation-finite projective-corner algebra. Its associated
graded module category is C. Applying the projective-ray comparison
to that algebra identifies its ray linearization with the same A0.
This is a conclusion for supports on an actual realized C, not a
realization classification for the abstract residual Dynkin models.

## 6. Descent to the two-element field

Let C_2=F2 Q/(r_v), with all mesh coefficients one. Its scalar
extension is C. Each homogeneous piece is finite-dimensional over
F2 and extends to the corresponding piece of C, so vanishing in
degrees above L descends. Thus C_2 is finite. Its arrow ideal is
nilpotent and its semisimple quotient is F2 at every object.

All the representable almost split and boundary sequences in C_2
extend to the known exact sequences of C. Exactness and injectivity
descend along the faithful field extension. Their irreducible spaces
have the same dimensions, equal to one on each arrow. Thus add C_2
is a strict tau-category with the same combinatorial length function.
Iyama realization applies over F2 as an artin base field too, giving
a finite F2 module category with the same projective labels.

For a binary vector epsilon define

```text
B_(2,epsilon) = F2<<Q>> /
               closure(r_v−sum_i epsilon_i(p_i)_v).      (14)
```

Section 4 applies over F2 and proves gr B_(2,epsilon)=C_2.
Section 5 then realizes its additive category over the opposite
projective corner A_(2,epsilon). The completed presentation is finite
with radical power L+1 zero. It can therefore be taken in the finite
truncated path algebra modulo the same relations, and scalar extension
commutes with it. Consequently

```text
k tensor_(F2) B_(2,epsilon) = B_epsilon,
k tensor_(F2) A_(2,epsilon) = A_epsilon.                 (15)
```

For the original E, the normal form and Section 3 provide an
object-fixing isomorphism E≅B_epsilon. Restricting to projectives
gives A≅A_epsilon, and hence the required F2 form of A.

The indecomposables of mod A_(2,epsilon) are precisely the objects
of B_(2,epsilon); their local endomorphism rings have residue F2.
After scalar extension these same objects have local endomorphism
rings with residue k and, by the realization of B_epsilon, give
every indecomposable of mod A_epsilon. Thus extension gives the
claimed bijection, and every indecomposable is absolutely indecomposable.
This argument uses the realized finite category directly, not an
unproved descent or Galois-cohomology assertion about all modules.

For nonbasic A, form the same rectangular block enlargement of
A_(2,epsilon) as the original split semisimple matrix sizes of A.
Its scalar extension is A. Morita equivalence transports the stated
indecomposable correspondence and residue-field assertions.

## 7. What remains for the multiplicative basis

These results remove arbitrary scalars from the entire presentation
and realize the resulting finite family. They do not choose a
transversal of the endpoint ray chains whose products remain in
that transversal or are zero. In particular, having coefficients
only zero and one in an arbitrary basis does not say that a product
has at most one nonzero coefficient.

This distinction already occurs in a simple presentation outside the
representation-finite scope. Over F2 take a central vertex o joined
in both directions to three leaves. Kill all paths of length three,
the three leaf return paths, and the sum of the three length-two
central returns. The degree-two central corner has dimension two,
and its three displayed returns are nonzero and pairwise linearly
independent. There can be no multiplicative basis containing the
primitive identities and adapted to the radical: the six arrow
classes each have dimension one, so the three return products of
their basis representatives would be three distinct basis elements
in radical degree two, with linearly dependent initial classes.
This contradicts radical adaptation. After scalar extension to k, the central local corner has
two independent radical generators, so the example is outside the
required finite representation type by the elementary two-generator
argument over the infinite field k.
It illustrates only why prime-field descent is not a basis proof.

For the present projective corners, endpoint uniseriality and
representation finiteness impose much stronger conditions. The
remaining task is to use those conditions to choose a multiplicatively
closed transversal in each binary form, including the nonzero
products whose ray product is zero. The old fold-isolation and
selector theorems have not been used to solve that task.

## 8. Dependencies and proof audit

The scalar gauges use the already proved elementary rooted Dynkin
recurrences and mate-chain decomposition. Independent dilation and
the dimension comparison are proved above. The realization step
uses the same Iyama I and realization inputs, with the same actual
recursive source closure, as Section 7 of the intrinsic-marking note
and the independent source audit. Its artin-algebra hypotheses hold
over F2 as well as over k. No new specialized theorem, openness
result, precomputed cohomology, standardness, marked-form theorem,
or computational certificate has been retained.

The lead checked the absence of fixed arrows on the mate chains,
the independent row scales in (5), the direction of both dimension
inequalities, exactness for closed relation ideals, both sides of
the filtered tau-sequences, and finite scalar extension in (15).
This is proved/agent, without a fresh independent or owner audit.

## Canonical implications

The classification of all forms with a fixed realized grading is now
binary, and every support on that grading is realized. The original
algebra and all these forms have split F2 models with all indecomposables
defined over F2. The normed multiplicative-basis goal remains active;
neither these models nor the basis of their homogeneous companion
resolve it. No manuscript is changed.
