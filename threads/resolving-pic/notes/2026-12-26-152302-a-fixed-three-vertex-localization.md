# One three-vertex algebra and its finite-dimensional universal localizations

Date: 2026-12-26T15:23:02+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

There is a **single** finite-dimensional complex algebra Λ, defined over
the rationals, with the following properties.

* Its quiver has three vertices and arrows only from 0 to 1 and 1 to 2.
  Its relations are homogeneous quadratic. In particular the radical has
  cube zero and the global dimension is at most two.
* Every finitely presented rational algebra, extended to ℂ and taken
  up to a matrix algebra, is a universal localization of Λ at a single
  map σ of finite projectives. The map can vary. Even its sizes need
  not be bounded.
* Every signed discrepancy for resolving PIC over ℂ occurs in a
  functorially finite, summand-closed, extension-closed full subcategory
  E of mod Λ, closed under kernels of epimorphisms, with a projective
  generator in its inherited exact structure. Its objects have equal
  dimensions at the three vertices. In every dimension vector they
  form an open locus. More precisely, E is resolving in the wide
  subcategory cut out by inverting σ, and inside that subcategory one
  condition Ext¹_Λ(−,G)=0 suffices.

Here universal localization means making the indicated map of left
projectives invertible by extension of scalars, universally among unital
algebra maps. A full subcategory is called wide if it is closed under
kernels, cokernels and extensions. The reduction to a fixed algebra will
use open subcategories **without requiring** Λ to belong to E. The
positive grading theorem for resolving subcategories of mod Λ therefore
does not settle this question.

## A fixed list of generators and equations

First work with a finitely presented ℂ-algebra R, allowed to be infinite
dimensional. We construct R by a fixed list of generators and relations
with integer coefficients. A finite word w of length d≥1 will specify
three further polynomials which have to act invertibly. The resulting
category of left modules, including infinite modules, is exactly the
category of solutions to a list of relations in two generators encoded
by w, with the underlying vector space repeated d times.

Use the following finite alphabet of instructions. A letter has three
fields.

1. Start the word at 1, multiply on the left by x, or multiply on the
   left by y.
2. Reset a sum to zero, keep it, add the current word, or subtract the
   current word.
3. Test that the updated sum is zero, or make no test.

Every finite list of noncommutative polynomials in two variables with
integer coefficients can be tested. For each polynomial first use a
start and a reset, and for each signed monomial use a start and then
the variables from right to left. Add or subtract at the final letter
of that monomial, keeping the sum at the other letters. Repeat
monomials for the absolute values of their coefficients. Test the sum
at the end of the polynomial. Constant monomials just use a start. An
empty list can be encoded by a single start and reset.

The first generators of R are e,j,h with equations

    eje=e,     jej=j,     [h,e]=e,      [h,j]=−j,      h p=0,
    p=1−ej.

Here p is an abbreviation. Next take x,y commuting with e and j, and
a family of pairwise orthogonal idempotents b_a summing to 1, one for
each letter a, commuting with h. Two more generators z,u commute with h.
For each letter define the following polynomials according to its fields.

    Z_a = 1, x e z j, or y e z j,
    U_a = 0, e u j, e u j + z, or e u j − z,

in the order just specified. Impose the relations

    b_a (z−Z_a)=0,       b_a (u−U_a)=0,
    b_a u=0  if a asks for a test.

This finishes the definition of R and uses no input word.

For w=(a₀,…,a_{d−1}) put q_s=e^s p j^s. Invert the actions of

    Σ_{s=0}^{d−1} q_s,        j + e^{d−1}p,        Σ_{s=0}^{d−1} q_s b_{a_s}.     (1)

We describe all R-modules N meeting these three conditions. The first
forces N to be spanned by e^s pN for 0≤s<d. Each space consists of
eigenvectors of h with eigenvalue s together with zero, by the equations
for h, so the sum is direct. Write N_s for these spaces. The operators
e and j shift up and down, with zero at the respective ends. The
idempotent p is the identity at level zero and kills the other levels
since pe=0. The second invertibility says that j from each positive
level to the preceding one and e^{d−1} from level zero to the last
are isomorphisms. On each positive level ej=1, so e and j are mutually
inverse between consecutive levels. This includes the case d=1 with
no consecutive levels. It follows that q_s is exactly the projection
to N_s. The third invertibility forces b_{a_s} to be the identity at
level s, since its restriction there is an invertible idempotent.
All other b's vanish there.

Thus N is naturally d copies of M=N₀ via the maps e^s. The operators
x,y are the same operators on each copy, since they commute with e,j,
hence also with p. The level equations for z and u uniquely prescribe
their diagonal entries in succession. The first letter is read with
previous entries zero. At every later step e z j and e u j read the
previous entries. For words encoding polynomial lists the equations
with tests are precisely those polynomials evaluated on M. Conversely
a module for the presented algebra gives this R-module by the specified
formulas. A morphism is determined on level zero and is any map there
commuting with x and y. This is an exact equivalence, with no finite
dimension assumption.

## Passing to a fixed acyclic algebra

Replace the presentation of R once and for all by a finite quadratic
presentation, allowing linear and constant terms. For each longer
monomial introduce generators for its partial products with their
defining quadratic equations. This changes neither the algebra nor
its module category. For the resulting generators g use arrows

    0 → 1     labelled c₁, g₁ for all g,
    1 → 2     labelled c₂, g₂ for all g.

Define Λ by the relations g₂ c₁=c₂ g₁ and the homogenizations of the
quadratic equations using g₂ f₁ for gf, c₂ g₁ for g and c₂ c₁ for 1.
This is one finite-dimensional algebra as stated. The radical of a
vertex projective is supported strictly later, proving the dimension
bound on projective resolutions of simples.

Inverting the two c's identifies all three spaces and recovers exactly
the R-modules. In this description the conditions (1) can also be
imposed by inverting maps of projectives. In detail, for any polynomial
on N use one variable v for the input and introduce variables for the
successive partial evaluations of its monomials, with equations
v_new−g v_old=0. Use the polynomial output as the last row. This is a
square matrix of constants and linear forms, and elimination of the
additional variables shows that its invertibility is equivalent to
invertibility of the polynomial. This works even on infinite-dimensional
spaces. Replace 1 by c₁ and g by g₁. The matrix then acts from copies
of the space at 0 to copies of the space at 1, hence is Hom_Λ(σ',−)
for a map σ' between the corresponding sums of vertex projectives.
Take σ to be the direct sum of these three maps and the maps for the
two c's.

Write B for the ℂ-algebra presented by the tested polynomials. The
wide class W of modules inverting σ is now equivalent to Mod B, with
the underlying vector space repeated 3d times. W is wide by the exact
functors represented by the two projectives in σ. The equivalence is
restriction along a map

    Λ → Mat_{3d}(B)

after the standard matrix Morita equivalence. Indeed all prescribed
arrow maps are matrices of elements of B on those 3d copies. This map
inverts σ by testing Hom into arbitrary modules. To see universality,
let Λ→L invert σ. The regular left L-module restricts into W, so its
Λ-action extends uniquely to the matrix algebra, by the equivalence
and full faithfulness. In particular isomorphic extensions with a
specified underlying identification agree. Every right multiplication
on L commutes with this action by fullness. Thus the action comes
from a unique map of algebras into L, as required.

Finally every finitely presented nonzero unital rational algebra D
is generated up to matrices by two elements. Take n sufficiently large
and a diagonal matrix with distinct rational entries. Its polynomials
give the diagonal matrix units. In a second matrix put 1's around a
directed cycle, and put a finite generating list of D in other entries,
one per position. Multiplication by the matrix units isolates all these
entries, and the cycle gives all matrix units. The matrix algebra is
finitely presented using the matrix units and a copy of the original
presentation in one corner. To present it on the chosen two generators,
adjoin them with their definitions, add the identities expressing the
old generators as polynomials in them, and eliminate the old generators.
Clear denominators. Applying the construction proves the universal
localization assertion, with B=Mat_n(ℂ⊗_ℚ D).

## Retaining the signed discrepancy

We spell out the field reduction because an arbitrary complex algebra
need not have a rational form. Given a complete resolving pair over
ℂ we may use a basic algebra and basic core. Use a
[finite certificate](2026-10-21-031616-finite-completeness-certificates.md)
for the pair. The data needed for existence with the same two counts
satisfy finitely many polynomial conditions over ℚ. For example, use
bases for the algebra, modules and maps, including splittings witnessing
the exact sequences on vector spaces, the filtration flags and the
summand data. Specify a nilpotent radical with split quotient and
primitive idempotent lifts. For projectivity use summand splittings from
finite free modules. For the required Ext¹ vanishings impose the ranks
computing surjectivity of Hom from the chosen projective presentation
term onto Hom from its kernel. The Hom dimensions themselves are matrix
rank conditions. For the endomorphism algebra of the core prescribe a
basis of the solution space to its Hom equations and a nilpotent ideal
with quotient a product of the specified number of copies of the field.
These conditions keep both counts and the simple labels in the
certificate. Rank equalities use a nonzero minor and the vanishing of
larger minors, with an inverse for the nonzero minor. This is the split
case of the certificate construction, with no Galois permutation needed.

A complex solution to this finite system gives one over the algebraic
numbers by the Nullstellensatz. The certificate then uses a number
field K. In the chosen embedding K→ℂ its scalar extension gives the
same signed discrepancy by the certificate. Take D to be the underlying
rational algebra of the algebra over K. Then ℂ⊗_ℚ D is a finite product
over all embeddings of K in ℂ. Use the obtained resolving pair in the
chosen factor and just the projectives as resolving category in every
other factor. This preserves the discrepancy, as does passing to
matrices.

For this finite-dimensional B the matrix algebra in the localization
is finite dimensional. Thus the restriction embedding has both adjoints
on finite modules, by tensor and Hom, so W in finite modules is
functorially finite. Composing with approximations inside W proves
functorial finiteness of the image E of the resolving category. The wide
property gives extension and epimorphism-kernel closure and the inherited
exact structure. By the [simple approximation criterion](2026-12-26-110518-simple-approximations-and-deleting-core-simples.md#one-orientation-suffices-for-existence),
there is a fixed G in W such that E consists exactly of the objects in
W with Ext¹_W(−,G)=0. This is the ambient Ext¹ by extension closure.
The invertibility locus is open on every fixed dimension vector with
equal entries, and is empty on the others. The Ext¹ condition is open
as well, for instance by the first terms of the vector-space bar
resolution, whose cochains have constant dimensions and differentials
polynomial in the action matrices. All the required assertions follow.

## A hereditary variant with one brick testing exactness

If one allows a relative exact structure there is also a fixed hereditary
ambient algebra. In this variant there is no need to change coefficients.
Use the three-arrow Kronecker quiver with arrows c,x,y. Over ℂ any
finite-dimensional algebra is Morita equivalent to a finite-dimensional
algebra B generated by x,y, by the matrix construction above. Represent
B-modules with c the identity and x,y the given actions. This is fully
faithful, and there are again adjoints on finite modules by the map to
Mat₂(B). With the exact structure transported from B, a sequence in the
image is exact precisely when it is exact on the two spaces.

Let H₀ be the representation of the regular left B-module. On any X
where c is invertible, Hom(H₀,X) injects into the first space of X by
evaluation at 1. Indeed, after identification using c, this is the
space of maps of free-algebra modules from the quotient B. Equality of
dimensions holds exactly when the defining relations act by zero on
all vectors of X. Thus the image is closed under those extensions in
the ambient quiver category which are Hom(H₀,−)-exact. Every exact
sequence of objects of the image passes that test.

One may even use a single brick H in place of H₀. For distinct scalars
t let Y_t have dimension (1,1) and arrows (0,1,t). These are mutually
Hom-orthogonal bricks, with zero Hom in both directions to every
representation where c is invertible. Further,

    Ext¹(H₀,Y_t) ≅ B*

as a space with the precomposition action of End(H₀). To see this,
write an extension with off-diagonal entries three linear forms on B.
The change of splittings at the second vertex kills the c-entry
uniquely, then the change at the first kills the x-entry uniquely,
leaving the y-entry. This description commutes with precomposition.
Take one distinct t for each vector of a basis of B* and one more
for the sum of the basis. Form the extension

    0 → ⊕ Y_t → H → H₀ → 0

using these classes. Every endomorphism preserves the first term by
Hom-orthogonality. Its action on H₀ must preserve all the chosen lines
on the dual space and act on them by the corresponding scalars on Y_t.
Hence the actions are a common scalar. There is no remaining map from
H₀ to the first term, proving the brick assertion. On the whole locus
where c is invertible, Hom(H,−) agrees naturally with Hom(H₀,−).

Consequently the resolving category in B is realized as a functorially
finite full subcategory closed under kernels of epimorphisms and under
extensions in the exact structure tested by Hom(H,−), with its original
exact structure and counts. Arbitrary ambient extensions need not
preserve the relations on x and y.

## Canonical implications

Resolving PIC over ℂ is equivalent to equality of the two boundary
counts for the indicated E over this fixed Λ. The converse implication
from general resolving PIC to equality for functorially finite
extension-closed subcategories with a projective generator follows by
the [dualizing realization](2026-10-08-201702-dualizing-exact-equivalences.md).
No homological epimorphism property was used or obtained. Higher Ext
over the localization can persist in arbitrarily high degrees despite
the projective resolution bound over Λ.
