# The stable tests at a common limit as graded modules modulo finite dimension

Date: 2026-12-24T15:16:09+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

There is a simple case of the
[two leading ranks](2026-12-24-150806-the-leading-rank-of-ext-on-a-pair-of-maps.md)
where we can describe every stable test, every map, and the
exact sequences at the limit. The answer also has a description
using only representations of a Kronecker quiver. In particular
one sees exactly how the large subobjects in
[the general theorem](2026-12-24-151257-large-subobjects-in-the-category-seen-at-the-common-limit.md)
can fail to split.

## 1. Statement

Take a field k, an integer m≥3 and the local symmetric algebra
Γ with basis 1,x₁,…,x_m,s, products x_i x_j=δ_{ij}s and s
killing the radical on both sides. Denote the simple by T.
The functional reading s symmetrizes Γ. The radical cube is
zero. Use

    λ=(m+√(m²−4))/2,           E=k⟨y₁,…,y_m⟩/(∑ y_i²),     |y_i|=1.

Use graded right modules over E. Denote by qgr E the category
of finitely presented graded modules modulo finite-dimensional
ones, with degree-zero maps. We prove the following.

* On the stable category of finite Γ-modules the finitely
  presented covariant functors modulo size zero along T[n]
  as n→∞ form the abelian category

      𝒟 ≃ qgr E,                U_i=Hom_st(T[i],−) ↦ E(−i),

  where [1]=Ω^{−1} on stable modules and E(−i) has generator
  in degree i. The size normalized at U₀ is

      m(F)=lim_{n→∞} dim F(T[n])/dim E_n.

  Here and below m(F) denotes the size and m without an
  argument is the given integer. The discarded category
  consists exactly of tests eventually zero there. The T[n]
  have a normalized Hom limit. The dual assertion holds for
  contravariant tests and the forward syzygies of T.
* Equivalently the objects are tails of diagrams of vector
  spaces M_n with m arrows M_n→M_{n+1}, whose row of arrows
  out of m copies of M_{n+1} is the cokernel of the column
  from M_n and this column is injective. One pair of
  consecutive spaces sufficiently far along determines all
  subsequent terms. Maps and first extensions are precisely
  those of the m-arrow Kronecker representations at any
  common sufficiently late pair.
* This category is Hom-finite, hereditary, has no simple
  objects and has no proper nonzero Serre subcategory. The
  size above is the **unique** nonnegative additive size
  normalized at U₀. The ordered Grothendieck group with
  order unit is

      (ℤ + λ^{−1}ℤ, usual order in ℝ, 1).

  In particular the common profiles from T in the two
  directions are extreme in the projective-free slice.
  We have

      Hom_𝒟(U_i,U_j)=E_{i−j},              E_t=0 for t<0.

  Thus U_i remains a brick. The category has indecomposables
  even though it has no simple object, and its center is k.

This applies in particular for arbitrarily large numbers
of loops in the one-socle construction. No large lower
bound on m is needed here.

## 2. The one relation and finite presentation

Use product in Ext in path order, so postcomposing along
positive shifts of T gives a right action. Then

    Ext^*_Γ(T,T) ≃ E.

Indeed the word proof in [§3 of the map calculation](2026-12-24-150806-the-leading-rank-of-ext-on-a-pair-of-maps.md#3-a-word-complex-for-the-two-arguments)
applies here with no old letters. The degree-one duals of
the x_i are cycles, and the differential of the dual of s
is minus the displayed relation. The projection eliminating
this last letter is a quasi-isomorphism: after scalar extension
take a hyperbolic pair for the form so the leading term of
the relation is y₁ y₂, with no overlap with itself. The
filtration contracting those pairs is exactly the proof
there, valid for m≥3. The projection is defined over k
before the change of basis, so the result holds over k.
Concatenation gives Yoneda product as in
[the test calculation](2026-12-24-151257-large-subobjects-in-the-category-seen-at-the-common-limit.md#2-evaluation-and-multiplication).
In particular u_n=dim E_n counts words avoiding that pair.
It satisfies

    u₀=1,      u₁=m,        u_{n+2}=m u_{n+1}−u_n.                     (1)

There is a free resolution of the trivial left E-module

    0 → E(−2) → E(−1)^m → E → k → 0

with maps w↦(w y_i)_i and (w_i)↦∑ w_i y_i. The composition
is zero. Injectivity of the first follows by appending y₃
in the changed basis, which never rewrites a normal word.
The last image is clear and (1) proves exactness in the
middle. There is a symmetric resolution on the right.

Every graded right module bounded below with finite pieces
has a minimal graded free resolution, by lifting homogeneous
bases modulo positive degree in each kernel. Its length is
at most two, by tensoring with k and the displayed left
resolution. Write a module M as vector spaces M_n with
right actions by the m letters. The three spaces in the
tensor calculation at total degree n+2 are

    M_n ─ψ_n→ M_{n+1}^m ─φ_{n+1}→ M_{n+2},                             (2)

using the column and the row of arrow maps. If M is finitely
presented the last two positions are exact for n≫0 since
its generators and relations occur in finitely many degrees.

The first position is then also exact for n≫0. Indeed if
v∈ker ψ_n is nonzero late enough, each tuple with v at
one position and zeros elsewhere is in ker φ_n, so lifts
to a vector in M_{n−1} whose images under the arrows are
precisely that tuple. These m vectors are independent.
Each has at least m−1 zero images under the arrows, so
one can repeat the lifting in those positions. The
resulting vectors are independent, by independence of
the preceding vectors separately in each coordinate.
Going back to a fixed late index forces the dimension
there to be at least m(m−1)^{h−1} for a gap h, impossible
for arbitrarily large h. Thus the minimal resolution has
finite final term too.

This proves graded coherence in the needed form. In detail,
the kernel of a map of finite graded free modules is
finitely generated by applying this result to its cokernel:
compare the two finite presentations by splitting the
pullbacks along the free surjections, twice, or cancel
scalar entries to reach minimal generators and relations.
It is then finitely presented by applying the same kernel
assertion to its generators mapping into a free module.
For a map of finitely presented modules, lift it on a
finite free presentation and adjoin the relations of the
target to the lifted map. Projection of the resulting
finitely generated kernel gives the preimage of the kernel
in the presenting free module. Quotient by the source
relations proves finite presentation of the kernel.
Cokernels and extensions are finitely presented by
combining generators and relations. Thus the category
is abelian. Finite-dimensional graded modules belong to
it by the resolution of k and their filtrations, so
truncation retaining degrees ≥n preserves finite
presentation. In qgr E a map is a map on such a tail,
up to eventual equality, by the definition of Serre
quotient. Discarding finitely many degrees removes any
finite-dimensional kernel or cokernel of a denominator.

## 3. Equivalence on stable tests

For a stable test F take the graded tail F(T[n]) with
the action of E by postcomposition on the arguments of
F. For U_i this gives E(−i) in high degrees. For any
representable it is finitely presented on a sufficiently
late tail. Indeed filter the representing module by simples
and use the long exact sequence of stable maps to T[n].
At each step the new tail is an extension of a kernel by
a cokernel between tails already treated, with shifts.
These are maps of graded modules, using the connecting
arrow by precomposition and the product convention of §2.
Thus §2 applies. It applies again to the image presentation
of any F. Since F(T[n]) is evaluated pointwise, the
resulting functor to qgr E is exact.

For a finite presentation the free resolution of §2
shows that the dimension at n is eventually an integer
linear combination of the u_{n−i}. Their ratios to u_n
converge to λ^{−i}. If the sum of limiting terms is
zero then only a multiple of λ^{−n} remains in the exact
formula by (1), so the dimensions are eventually zero.
This proves the size assertion and identifies the kernel.
The functor on 𝒟 is exact and faithful. In particular
stable map ranks on any fixed arrow have such limits.
For ordinary Hom use the induction on length by connecting
maps in [§4 of the subobject calculation](2026-12-24-151257-large-subobjects-in-the-category-seen-at-the-common-limit.md#4-the-center-and-the-extremal-sizes).
Taking the regular module reads ordinary dimension.
This dimension is at least u_n, since stable maps from
T to T[n] have dimension u_n. The ordinary limit after
normalization therefore exists as asserted.

Every finite matrix between sums of E(−i) with homogeneous
entries of the requisite degrees lifts to a map of sums
of U_i by Yoneda. Hence presentations give essential
surjectivity. To verify fullness, take a map between
the graded tails associated to F,G. Choose high generators
of the source tail, elements of F(T[i]) with i large.
They give a map of a finite sum of U_i onto F in 𝒟,
since this is surjective in high evaluations. Their images
in G(T[i]) give a map from the same sum to G. On the
kernel of the first map the second is zero by faithfulness
and the given tail map. Thus it descends to F. This proves
the equivalence.

## 4. The Kronecker calculation

Conversely a diagram on the tail in which (2) is short
exact from the start is finitely presented after extending
by zero in earlier degrees. It is a graded module since
φψ is the relation. The last two exactness statements
say its generator and relation spaces vanish in all high
degrees by the same Tor test. Thus every such diagram
is allowed.

One pair of consecutive spaces V,W forms a Kronecker
representation with column V→W^m. The next one is

    W → coker(V→W^m)

with the m coordinate inclusions followed by the
projection. A map on two adjacent spaces respecting the
arrows uniquely extends forwards by cokernels, and
uniquely backwards along those exact sequences by kernels.
Consequently high pairs compute the Hom spaces in 𝒟.
Moreover the class of pairs for which all subsequent
sequences have injective columns is extension closed in
Kronecker representations. A short exact sequence of
pairs at such a step with injective outer columns has
injective middle column and exact sequence of cokernels,
by the kernel-cokernel sequence. Iterate. The corresponding
statement backwards holds for extensions of pairs with
surjective outer rows, using the kernels. These operations
are inverse on the indicated extensions, by the same
short exact sequences.

It follows that the Yoneda Ext¹ in 𝒟 between two objects
is that of their Kronecker representations at any
sufficiently late common pair. In one direction realize
the extension of pairs along the forward tail as just
described. In the other direction a short exact sequence
in 𝒟 is represented by a short exact sequence in all
sufficiently late degrees by the tail description. If
necessary bring it back to the chosen common pair by
the preceding kernel construction. The same procedure
on maps preserves equivalence of extensions.

For a product of two extensions take all terms at a
common late pair. Kronecker representations are hereditary
by the two-term quiver resolution. Thus the first extension
of the shared object by the left endpoint extends across
the inclusion of the shared object in the next middle
term. This new extension of pairs gives one in 𝒟 by
the preceding argument, so the product is zero there
as well. This proves heredity.

## 5. Line objects, size and order

A graded map on a tail of E to E of any fixed degree
extends uniquely to the entire free module. Indeed suppose
it is given on indices ≥n. For u in degree n−1 take the
tuple of the given values on u y_i. The sum of their
right products by y_i is zero. Thus there is a unique
w with these values equal to w y_i by exactness of
the free resolution on the left in §2, including in
degrees below zero. Set the value at u to w. This
extends the map by one degree since the y_i generate
the algebra. Iterate. This gives exactly the stated
formula for Hom between U_i. A natural endomorphism
of the identity therefore acts on U_i by scalars.
Nonzero maps between consecutive U_i force the same
scalar, and every object is a quotient of sums of U_i.
This proves the center assertion.

Every nonzero F admits for all sufficiently large p an
injection of U_{p+1} into a **fixed** finite sum of copies
of F. Here one needs only the single mark calculation,
valid for m≥3. More explicitly write F as the image
associated with a map f:M→N of stable modules. Over a
finite extension providing the hyperbolic pair, its
evaluation at T[p] has dimension asymptotic to
m(F)u_p with m(F)>0. In the notation of
[the cut construction](2026-12-24-150806-the-leading-rank-of-ext-on-a-pair-of-maps.md#4-cutting-at-a-marked-letter),
it maps to H^p(P(M,T)/E_M) with bounded kernel,
since E_M has bounded dimension per degree. Pick a
class x with nonzero image. Inserting the single mark y
after x gives an injection on all subsequent evaluations
by the cut with prefix degree p: the right endpoint is
T, so there is no quotient there, and this cut gives
the chosen nonzero image tensored with the full right
factor. Earlier cuts have shorter prefix in cohomology
and later cuts have longer prefix. This gives the
injection by Yoneda. Restrict scalars as in
[§3 of the subobject proof](2026-12-24-151257-large-subobjects-in-the-category-seen-at-the-common-limit.md#3-a-common-sequence-of-subobjects)
to obtain it into the fixed finite multiple over k.
No estimate using a large number of loops occurs here.

This excludes simples by the size argument in that
proof. Every nonzero Serre subcategory must contain all
sufficiently late U_i, hence is the whole category since
every object is a quotient of sums of such U_i by high
generation.

The Grothendieck group is generated by the classes of
the U_i by finite free resolutions. The resolution of k
gives

    [U_i]=m [U_{i+1}]−[U_{i+2}].

So [U₀],[U₁] suffice, with no further relation since
λ is irrational and size takes values 1,1/λ on them.
Each positive value in the group is realized. Indeed
write it for large n as

    A_n λ^{−n} − B_n λ^{−n−1}.

Here A_n,B_n are integers, eventually positive with
B_n/A_n→1/λ. This follows by the recurrence
(A_{n+1},B_{n+1})=(m A_n−B_n,A_n) with a positive
coefficient on the λ-eigenvector since the value is
positive. For large n embed B_n copies of U_{n+1}
in A_n copies of U_n by a nonzero linear letter and
take the cokernel. For injectivity, left multiplication
by y_i is injective even before scalar extension.
If y_i w=0, the tuple supported at i with entry w is
of the form (y_j v)_j by the right free resolution.
Then y_j v=0 for j≠i. After the change to hyperbolic
coordinates, their span contains a nonzero letter
combination with no first coordinate since m≥3.
Left multiplication by it is injective by normal words,
so v=0. This proves the claim on the positive cone.

Finally a nonnegative additive size has values
a λ^{−i}+b λ^i on U_i by the group recurrence. Since
U_{i+1} embeds in U_i, the values are nonincreasing.
Thus b=0 and normalization forces a=1. The proof of
extremality by stable tests in the subobject theorem
now applies without the large loop bound. The profiles
lie on the indecomposable boundary since T is simple,
its shifts are stably indecomposable and their sizes
grow without bound.
