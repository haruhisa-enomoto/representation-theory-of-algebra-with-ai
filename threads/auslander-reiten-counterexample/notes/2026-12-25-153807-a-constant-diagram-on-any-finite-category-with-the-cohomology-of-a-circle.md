# A constant diagram on any finite category with the cohomology of a circle

Date: 2026-12-25T15:38:07+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Take a field k with a unit of infinite multiplicative order.
The following are inputs for the [tensor cube](2026-12-25-153639-a-tensor-cube-with-a-source-and-a-sink.md).
Choose one object as a base point.

* Any connected finite acyclic quiver with as many arrows
  as vertices. For example take two parallel arrows, any
  acyclic orientation of an undirected cycle, or attach
  arbitrary trees to such a graph.
* Any finite poset whose order complex has over k the
  cohomology of a circle. For instance take the nonempty
  faces of any finite triangulation of a space with this
  cohomology. The order complex is then its barycentric
  subdivision.
* More generally take any finite category 𝒟 whose objects
  admit an ordering strictly increased by each nonidentity
  arrow. Assume its nerve has k-cohomology k in degrees
  zero and one and zero otherwise.

There is no representation to find. Use **the constant
line** on 𝒟. One integer on each arrow, additive under
composition, records the winding around the free
generator in homology. All algebras and modules below
are finite-dimensional, using left modules. The result
violates the ordinary Auslander–Reiten conjecture.

## 1. All the data for the algebra

Start with the quiver example. Put the integer 1 on
one edge of the cycle, 0 on every other arrow, and add
along paths. Choose q of infinite multiplicative order,
for example 2 in characteristic zero. For the general
category use the integers and q of §§2–3. Write c(a)
for the integer on a.

Use the algebra B whose representations consist of

* a diagram Y of vector spaces on 𝒟, with an endomorphism
  d_i at each object such that

      d_i²=0,           Y(a) d_i = q^{c(a)} d_j Y(a)         (a:i→j),

* a vector space at a new source s mapping to the space
  of Y at the chosen base point,
* a vector space at a new sink t receiving a compatible
  family of maps p_i from all the Y_i, meaning

      p_j Y(a)=p_i,              p_i d_i=0.

There is no condition on the image of the source
map under d at the base point. Morphisms commute with
all the indicated maps. The injective L at t has k
everywhere, all diagram, source and sink maps the
identity and all d_i zero. Write E for the same
representation with its sink set to zero.

Here is the rest of the recipe in full. Use the cube
D=B⊗B⊗B, so the three families of operators commute.
Take N=L⊠L⊠E, with k at every triple of objects except
where the last object is t. Define F on any D-module by

1. setting to zero everything where the first two
   coordinates are both t,
2. in the last coordinate gluing a copy of E for
   each vector at s, by the pullback

       Y ×_{S⊗Y_s} (E⊗Y_s),

   where S is the line supported at s. Keep the
   other two actions throughout.

Use Γ, the ordinary algebra of arrows F(Y)→Z between
D-modules. For the quiver take n=6. In general take

    n = 3 max(2, longest chain length in 𝒟),

counting nonidentity arrows. The module over Γ is the
inclusion in any nonsplit sequence

    0 → F(ΩⁿN) → Z → Ω^{n+2}N → 0

with source entry ΩⁿN. There is one line of choices
of extension class. All nonsplit choices are isomorphic
as arrows. This gives a nonprojective module K with

    Extⁱ_Γ(K,K⊕Γ)=0                   for all i>0.

The remaining sections verify the hypotheses. In
particular, the algebra uses only the original
diagram, a twisted differential, a source and sink,
tensor product and the two indicated operations.

## 2. The elementary quiver calculation

Write C=k𝒟, using the path category in the quiver case.
Let X be the constant line. For u∈k* write X_u for the
line with maps u^{c(a)}. These are twists of X by
the automorphisms on C sending a to u^{c(a)}a.

For the quiver take a spanning tree excluding the
distinguished edge. To calculate Hom and Ext¹ between
X_u and X_v we use the standard map

    ⨁_{vertices} k → ⨁_{arrows} k,
    (f_i) ↦ (u^{c(a)} f_j − v^{c(a)} f_i)_{a:i→j}.

Its kernel is Hom and its cokernel is Ext¹, by the
ordinary projective presentation of a representation.
On the tree the equations simply identify all f_i.
The last equation is (u−v) f=0. The matrix is square,
so at u=v there is a line in both degrees, and at
distinct parameters both groups vanish. The projective
dimension is one. This proves everything required
of the X_u. In this case one may skip §3.

## 3. The calculation for general diagrams

The nerve has a vertex for each object, an edge for each
nonidentity arrow, and an r-simplex for each composable
string of r nonidentity arrows. Internal faces compose
adjacent arrows. Use the finite simplicial chain complex
with the alternating signs. The constant line X has a
projective resolution in which such a string ending at
j contributes the projective C e_j in degree r. Use
these face maps, using the final arrow for the last
face. Indeed at an object i we have strings followed by
an arrow into i, possibly an identity. This is the
normalized augmented complex of the category over i,
contracted by appending the terminal identity at i,
with the last-face sign and zero for a degenerate
string. The resolution is finite by the ordering.

Applying Hom into X yields the cochains of the nerve.
Applying Hom into X_u gives matrices of the same sizes
over k, with entries Laurent polynomials in u with
integer coefficients before base change. Only the last
face uses the changed coefficient. For background on
the two ingredients compare [the projective resolution
by strings](2026-12-16-182844-the-ordinary-and-singular-cohomology-of-a-map-into-the-parameter-sphere.md#2-the-action-on-cochains)
(proved/agent) and for posets [Iovanov–Koffi,
arXiv:1702.03356v5](https://arxiv.org/abs/1702.03356v5),
arxiv-source.tex lines 790–800 on multiplicative
cocycles.

### Choosing the integers

The nerve is connected. Its integral first homology
has free rank one. In characteristic zero this follows
immediately from the ranks. In characteristic p, use
the integral chain complex in Smith normal form. A
torsion summand in first homology of order divisible
by p would give a nonzero second homology class
modulo p, since its relation becomes zero. Hence
there is none, and the rank is again one from the
first Betti number. More explicitly one may first
split the map from edges onto the subgroup of
boundaries of vertices, then use Smith normal form
on the incoming map to the cycle group.

Take a surjection of integral first homology onto ℤ.
It is represented by integers c(a) on the edges, by
extending from cycles using the same splitting. It
kills boundaries of triangles, exactly additivity
under composition. Put zero on identity arrows.
There is a closed walk of total weight 1, reading
edges with the opposite sign when going backwards.
Indeed the cycles of a connected graph are generated
by closed walks based at the chosen object, by a
spanning tree.

It follows that Hom_C(X,X_u)=0 whenever u≠1. A map
is determined by propagation from the base point
and transport around that walk multiplies by u.

### Choosing one scalar for every nonzero time

In each differential of the cochains choose a minor
attaining its rank at u=1. Take the product f of
these minors, using 1 at rank zero. It is an integral
Laurent polynomial nonzero at 1 over k. If f(u)≠0
the ranks are no smaller. In particular there is
still no cohomology above degree one. As the Euler
characteristic is zero, absence of Hom now gives

    Extⁱ_C(X,X_u)=0            for all i≥0 if u≠1 and f(u)≠0.

There are only finitely many exceptional parameters.
Starting with a unit of infinite order, pass to a
power beyond the absolute values of the finitely many
nonzero bad exponents. Call the result q. Then the
display holds at **all** q^m with m≠0. Equivalently
the X_{q^i} are pairwise perpendicular in all degrees.

There are two useful direct choices.

* In characteristic zero take q=1+l for any prime l
  not dividing the nonzero integer f(1). Even for
  negative m we have f(q^m)≠0 by reduction modulo l
  in the integers with q inverted. If the nerve also
  has the cohomology of a circle modulo 2, then q=3
  works. Indeed every rank modulo 2 then equals the
  rational rank by the equality of Betti numbers and
  the dimensions of the cochain spaces. Choose the
  minors to attain the ranks modulo 2.
* In positive characteristic **any** unit of infinite
  order works. Each nonzero power is transcendental
  over the prime field, as every nonzero element of
  a finite field has finite order. So f cannot vanish
  there.

## 4. The two tests on the differential

Let σ mean twisting by a↦q^{c(a)}a. Let R be the algebra
of the Y with d in §1. It is exactly the algebra of
[one twisted differential](../../representation-at-infinity/notes/2026-12-25-151939-one-twisted-differential-also-on-a-hereditary-subcategory.md#2-both-tests-from-one-projective-resolution)
on C, since d:σY→Y has precisely the displayed
commutation rule. Take M=X with d=0. The formulas
(3),(4),(6) there give

    [M,M]=k·1 ⊕ k·x,       |x|=1,
    h(M)≤pd_C X,           I_R(M,M)=0

in the notation of the cube theorem. In fact forward
times test maps from X_{q^m} to X, while the reverse
times test maps from X to X_{q^m}. Both give zero for
m>0 by §§2–3.

The base point gives a line of M. The two additional
vertices of §1 are exactly the [source and sink
construction](2026-12-25-153639-a-tensor-cube-with-a-source-and-a-sink.md#5-making-b-from-a-module-with-a-line).
Its hypotheses therefore hold with b=max(2,pd_C X),
and the stated indices are sufficient. The new
counterexample is obtained by the cube over this B.

These arguments require an infinite-order unit for the
initial motion. Nothing in the later operations depends
on the arithmetic of k. In particular they use the same
degree-three class and the same two columns in all
characteristics. We make no claim that this particular
family works over an algebraic extension of a finite
field.
