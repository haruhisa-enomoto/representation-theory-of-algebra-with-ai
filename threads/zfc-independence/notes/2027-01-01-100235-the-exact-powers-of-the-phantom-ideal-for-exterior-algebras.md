# The exact powers of the phantom ideal for exterior algebras

Date: 2027-01-01T10:02:35+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

For a finite-dimensional self-injective algebra A write Φ for the
ideal in the stable category of **all** left modules consisting of
maps that are zero stably after precomposition by every map from a
finite module. Equivalently each restriction to a finite submodule
factors through a projective, with no compatibility required. Call
these phantom maps. Use the least m≥1 with Φ^m=0 as nilpotency index.
For a field k put

    b(k)=n+1 if max(ℵ₀,|k|)=ℵ_n for n finite, and ∞ otherwise.

For every field and every r≥1, the nilpotency index for the
exterior algebra on r generators is

    1 + min(r−1,b(k)).                                                (1)

This includes k[(C₂)^r] in characteristic two. For the group algebra
of any finite group in characteristic p>0, every d≥1 with

    d ≤ b(k),     p-rank ≥ d + ceil(d/(p−1))

gives Φ^d≠0. Here p-rank is the largest rank of an elementary abelian
p-subgroup. In characteristic two it suffices instead that p-rank ≥d+1.


Consequently, for **any** finite group of 2-rank at least four over
an algebraically closed field of characteristic two of cardinality
the continuum, every composite of three phantom maps factors through
a projective exactly under CH. The analogous sufficient ranks for
odd p are five for p=3 and four for p≥5. One can use an algebraic
closure of 𝔽_p((t)). For the exterior algebra on four letters over
ℂ itself the two possible indices are exactly three and four.

There is also an acyclic version. On the vertices 0,…,d take the
d+1 exterior arrows at each step as in the
[extension calculation](2027-01-01-100115-one-short-exact-sequence-that-splits-exactly-under-ch.md#2-a-finite-algebra-and-its-representations),
without the two extra sources. For d≥1 the largest length of a
nonzero product in ordinary Ext of pure short exact sequences
is min(d,b(k)). The phantom ideal in the unbounded derived category
of all modules, now tested on perfect complexes, has index
1+min(d,b(k)).

The general upper bounds for group algebras have classical antecedents.
See [Benson–Gnacadja, *Phantom maps and purity in modular representation
theory I*, §§2–4](https://matwbn.icm.edu.pl/ksiazki/fm/fm161/fm16113.pdf)
for purity, phantom maps and the cardinality bound. We include the
arguments needed here. The countable case of the restricted Yoneda
method also occurs in the [earlier acyclic-complex calculation](../../representation-at-infinity/notes/2027-01-01-055719-countable-acyclic-complexes-from-the-ordinary-opposite-singularity-category.md).
The lower bound here uses actual pure extensions that remain nonzero
on forgetting purity.

## 1. A common upper bound

For each of the stable and derived categories take a skeleton C of the
indicated finite tests, closed up to isomorphism under finite sums,
shifts and cones. In the derived case take bounded complexes of
finitely generated projectives. In the stable case use the usual
triangles from short exact sequences, with suspension given by
embedding into an injective and taking the cokernel. Finite modules
have finite such terms. These objects are compact, by the finite
Hom calculations (for stable Hom quotient by maps through finite
projectives). They detect zero objects. In the derived case test
shifts of A. In the stable case vanishing gives Ext¹(S,X)=0 for
all simples S by syzygy, hence X injective by finite length and
the ideal criterion. Projectives and injectives agree also for
arbitrary modules over these Frobenius algebras.

Suppose b(k)=n+1 is finite. The total number of morphisms of C is
at most ℵ_n. The restricted functor h_X=Hom(−,X)|C has pd ≤n+1
in additive functors Cᵒᵖ→Ab. Here are details of the bound.

* A contravariant cohomological functor H is a filtered colimit of
  representables over its elements. Sums give common successors,
  and a cone on the difference coequalizes parallel arrows because
  H is exact on triangles. Evaluation or Yoneda gives the colimit.
* For a filtered category of size ≤ℵ_n any colimit of a diagram of
  projectives has pd ≤n+1. In the countable case take a cofinal
  sequence, and use the telescope. To construct it, include each
  object in turn and dovetail all requests to coequalize pairs of
  arrows from a common object to stages already chosen, advancing
  first to the current stage. This makes every comma category
  nonempty and connected. For n>0 exhaust the indexing category
  continuously by filtered subcategories of size ≤ℵ_{n−1} in
  ℵ_n steps. At each successor close under composition and witnesses
  to filteredness in countably many rounds. Write K_i for the kernel
  of the sum of the projectives in the stage onto their stage
  colimit. These kernels increase continuously inside the total
  direct sum and exhaust the total kernel, since the colimit
  relations are finitary. By induction each has pd ≤n.
  The key point is that the successive quotients have this same
  bound even if the maps between the stage colimits are not monic.
  Write P_i
  for the sum at stage i and F_i=P_i/K_i. Filter the total kernel
  by the K_i. In P_{i+1}/K_i=F_i⊕(P_{i+1}/P_i) the kernel of the
  surjection to F_{i+1} is K_{i+1}/K_i. Both source and target
  have pd ≤n, so this kernel has pd ≤n too. Thus the total kernel
  has pd ≤n by transfinite extension closure, giving the claim.
* For arbitrary H exhaust it by a continuous filtration with
  cohomological successive quotients of total size ≤ℵ_n. In the
  current quotient include a chosen element and close under group
  operations, functoriality and preimages for exactness at every
  consecutive pair in a triangle, repeating countably many times.
  A subfunctor so formed is cohomological and its quotient is
  cohomological by the long exact sequences. Take inverse images
  to continue the filtration, exhausting a well-order of all
  elements. At limits use exactness of filtered unions. Apply the
  preceding bound and transfinite extension closure as in
  [the cardinality argument](2027-01-01-100115-one-short-exact-sequence-that-splits-exactly-under-ch.md#1-a-particular-linear-equation).

Now take a triangle P→X→X'→ with P a coproduct of tests and
h_P→h_X onto, using all test maps. The map X→X' is phantom and
every phantom from X factors through it. The functor h_{X'[-1]}
is the kernel by exactness also on shifted tests. Iterate. Once
h_X is projective, X is a retract of a coproduct of tests. Indeed
the corresponding idempotent of h_P lifts uniquely to P by Yoneda
and the coproduct property. Split it (triangulated categories
with countable coproducts are idempotent complete). Its image
maps to X by an isomorphism on all tests, hence isomorphically.
Thus b(k)+1 phantoms compose to zero.

The same cardinal calculation on finite modules gives the usual
pure projective bound, but the following direct observation suffices.
A pure short exact sequence is one for which all maps from finite
modules to the quotient lift. Its connecting morphism is phantom
in both categories. For the derived category a map from a bounded
finite projective complex to a stalk module factors on the level
of chain maps through the cokernel of the preceding differential,
which is finite. This proves the lifting. Products correspond to
composites of the shifted connecting maps.

## 2. Length bounds

For the exterior algebra on r letters, the top radical power J^r
is the simple socle. Split off copies of the regular module until
J^r kills the remainder. Explicitly lift a basis of J^r X through
multiplication by the top wedge. The resulting free module embeds
since the map is injective on its essential socle, and splits by
injectivity. The remainder has a filtration of length r with
semisimple factors. No phantom can be nonzero out of a sum of
finite modules. Inductively r phantoms vanish out of the filtered
object, since the first factors through the quotient by the bottom
layer in the stable category.

On the line algebra, filtration by vertices works for all complexes
and gives the analogous bound d+1. Each successive subquotient is
a complex over k at one vertex and splits in the derived category
as a coproduct of shifts of that simple. The simples are perfect by
acyclicity. In particular the ordinary Ext bound also follows.

## 3. Reaching the bound

Let m≥1 with m≤b(k), and use R=k[t₁,…,t_m]. There exists a flat
localization V with Ext^m_R(V,R)≠0 by
[the constant term argument](2027-01-01-100115-one-short-exact-sequence-that-splits-exactly-under-ch.md#1-a-particular-linear-equation).
For m=1 and any field, including finite fields, one can take
V=k(t). Take the functional on k[t,t⁻¹] prescribed on
t^{-j}, j≥1, by 1 and on nonnegative powers by 0, and extend it to
k(t). The recurrence forces h(1)=−(1+t+…+t^{j−1}) modulo t^j for
every j, impossible.

Every m-extension class of V by R can be written as a product
of m pure short exact sequences. Use a free resolution of V
and push out at the last step. All syzygies are flat, a short
exact sequence ending in a flat module is pure, and a pushout
retains purity. Exact functors below take these sequences to
pure sequences. Indeed each functor is tensor with a bimodule
on R-modules, and taking a further tensor with any right module
tests purity by associativity.

Use F_0 from the line calculation, first with d=m. It induces
the isomorphism on Ext from (2) there. To check the map itself,
the Hom identification in degree zero is the original functor.
The complex computing the target Ext is naturally (2), also
on connecting maps in the second variable, so universality of
ordinary Ext gives the assertion. Thus an m-fold product survives.
For a longer line use only the first m+1 vertices and the first
m+1 arrows, taking the other actions zero. Restricting to those
vertices and arrows gives an exact left inverse. This proves the
acyclic assertions.

For the exterior algebra on m+1 generators forget the grading.
The same projective resolution continues forever, with the
same differential. In degree r the Hom complex has all exterior
degrees j from 0 to m and the differential is (2), sending
(r,j) to (r+1,j+1). The summand j=r is the original Hom complex
for the line. The map of Ext groups is injective. Alternatively
lift the extension using the displayed graded resolution and
then forget degrees. Any ungraded bounding cochain would have
a degree-preserving component bounding the same class. For
more generators let the unused generators act by zero and
restrict back. Nonzero positive Ext classes are precisely
nonzero maps to shifts in the stable category. This proves (1).

## 4. Elementary abelian groups in odd characteristic

In characteristic p write m as a sum of l=ceil(m/(p−1)) positive
parts of size at most p−1, and let a(i) be the block of i. For

    A=k[z₁,…,z_l,y₁,…,y_m]/(z_a^p,y_i^p),
    T=k[z₁,…,z_l]/(z_a^p),

send an R-module U to G(U)=T⊗U with y_i acting as z_{a(i)} t_i.
This exact functor again preserves purity. The algebra is the group
algebra of the elementary abelian group of rank m+l via generators
minus one.

Resolve G(U) with copies of A⊗U indexed by nonnegative multi-indices
α, in degree |α|. In direction i use alternating powers 1,p−1 of

    D_i = y_i−z_{a(i)}t_i

acting on these copies, power 1 for α_i odd, with the usual tensor
signs. The augmentation is substitution. This is exact since the
change of variables translating y_i by −z_{a(i)}t_i on polynomials
with coefficients in U is an invertible k-linear change, respecting
the truncated powers and conjugating multiplication by y_i to D_i.
Before the change this is the tensor of the elementary one-variable
periodic resolutions with T⊗U.

Compare to G applied to the Koszul resolution of U. On a squarefree
index with support I send a generator u to the corresponding wedge
with coefficient ∏_{i∈I} z_{a(i)} times 1⊗u. On other indices
use zero. Extend A-linearly. The map lifts the identity and commutes
with differentials. In a squarefree direction the operator after
substitution is z_{a(i)} times the Koszul difference. If a repeated
index can land at a squarefree index, it uses power p−1 and the
remaining product already contains that z factor, so gives zero.

In top degree m the image of a cochain f:U→R on (1,…,1) therefore
has coefficient f at ∏ᵢ z_{a(i)}, a nonzero monomial. Every
coboundary on that index has coefficient in the image of (1) of
the extension calculation, since all outgoing differentials there
use power one. Thus the map on Ext^m into G(R) is injective. This
gives the promised phantom product.

Finally induction from a subgroup preserves phantoms by adjunction
using the right adjoint description of induction for finite groups.
Restriction preserves projectives, and restriction after induction
contains the identity naturally via the subgroup coset summand.
Thus the product remains nonzero over the larger group.
