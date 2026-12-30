# Paths detected by large mixed products at a fixed top

Date: 2026-12-29T20:10:12+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use a finite-dimensional basic algebra A over an algebraically
closed field, J=rad A, and left modules. Fix any module X and any
set of vertices I. For i∈I put

    U_i=e_i(X/JX),           H_i=Ext¹_A(S_i,X).

For a class p∈B_{ji}=e_j(J/J²)e_i, with i,j∈I, the mixed
products define a linear map

    μ_p:H_i→U_j,       u μ_p(h) = ⟨p, u_* h⟩    (u∈U_j*),

where the pairing is with Ext¹_A(S_i,S_j) and * denotes
vector-space duality. For example using an embedding X⊂D with D
injective, represent h by a map S_i→D/X. For a lift y∈e_i D
of the value on a generator, one has

    μ_p(h)=p y mod JX.

Indeed the boundary giving the extension is restriction to J e_i
of the map from A e_i given by y. The formula is independent
of the representative for h since J kills S_i, and independent
of the lift of p since J² y⊆JX.

## Paths

Write c=ext¹_A(X,X), b=∑_{i,j∈I} dim B_{ji}. There are
subspaces H_i′⊆H_i of codimension at most b(c+b) each such
that for

    B′_{ji}= B_{ji} / {p: μ_p(H_i′)=0}

the following hold.

* Each nonzero class p in B′_{ji} acts with rank greater than
  c+b on H_i′. All removed arrows have rank at most b(c+b)
  on H_i.
* The associated graded algebra gr_J A surjects onto the
  path algebra of the quiver Q on I with arrow spaces B′_{ji}
  from i to j, by the indicated projections on vertices and
  arrows. In particular Q is acyclic and its path lengths are
  strictly less than the Loewy length of A.

To choose H_i′ successively restrict H_i to the kernel of any
μ_p having nonzero rank at most c+b on the current space. This
decreases the total dimension of the surviving arrow spaces
each time. Thus the process terminates with the asserted bounds.

For the path assertion fix h∈H_i′ and a functional u∈U_i* with

    h u = 0    in Ext¹_A(X,X)

by pullback along the map X→S_i designated by u. There is an
endomorphism d of the injective D such that d on X modulo X
is the chosen representative of h times u. Indeed this composite
to D/X lifts across D by the zero boundary, and the lift extends
to D by injectivity. For every p∈J, p d takes X into X and JX
into JX. Its map on the top of X is

    μ_{p_{ji}}(h) u : U_i → U_j

on the indicated blocks, zero on input vertices other than i.
Here p_{ji} denotes the (j,i) arrow component of p; the same
formula makes sense also for output vertices outside I.
Also p d acts by zero on the top when p∈J².

Now prescribe a path of vertices i₀,…,i_m in I along nonzero
arrow spaces, and nonzero linear functionals λ_l on
B′_{i_l,i_{l−1}} for 1≤l≤m. Start with a nonzero functional
u₀ on U_{i₀}, assuming this space is nonzero for the moment.
Given u_{l−1}, we may choose h_{l−1}∈H′_{i_{l−1}} with

    h_{l−1} u_{l−1}=0,

such that evaluation p↦μ_p(h_{l−1}) is injective on the
indicated arrow space. Indeed the first condition costs at
most c dimensions. The kernel of each nonzero arrow acting
on the remaining space has codimension greater than b. The
projective incidence over the arrow space therefore misses a
nonempty open set. Choose u_l on U_{i_l} so that

    u_l μ_p(h_{l−1})=λ_l(p).

This continues along the whole path. Let d_l be the lift at
the l-th arrow just constructed, associated to h_{l−1},u_{l−1}.

For any length-m product p_m⋯p₁ of arrows, apply

    p_m⋯p₁ d_m⋯d₁ = (p_m d_m)⋯(p₁ d₁)

to a vector of X at i₀ with u₀-value one, project to the top
and test by u_m. The answer is the product of the prescribed
λ_l on the arrow components along this path. Products of more
than m radical elements followed by the same d_m⋯d₁ give zero
modulo JX: leave the extra factors on the left. If U_{i₀}=0
one can instead start with a lift y∈e_{i₀}D representing an
arbitrary h₀∈H_{i₀}′ giving the injective evaluation, without
the condition at the initial vertex. Omit d₁ and apply
p_m⋯p₁d_m⋯d₂ to y. The first p₁ carries y into X and the same
calculation holds. This latter proof works for either initial
case.

Every relation modulo J^{m+1} in degree m therefore projects
to zero on all the indicated path tensors. Varying the λ_l
gives the required factorization of the path-algebra map
through gr_J A. Only the graded quotient is asserted here. For
any subquiver of Q having no path of length three the corresponding
path algebra is a quotient of A itself, after choosing arrow
lifts in A and linear projections on the retained arrows.
Indeed a relation starts in degree at least two, its quadratic
part dies by the graded assertion, and the longer terms vanish
in the subquiver.

## A bound on the ordinary two-layer module

Suppose now the full module category supported on I is E-finite.
Then the separated quiver of Q is a disjoint union of Dynkin
diagrams, with each component containing at most one of the two
copies of any vertex. Use source vertices i⁺ and sink vertices j⁻
and put all the arrows i⁺→j⁻ induced by Q. To prove the second
assertion first, a shortest path joining any two copies of the
same vertex projects to a cycle in the undirected graph of Q,
with no other repeated vertices. Parallel arrows and loops are
already excluded by the two-arrow quotient and the path assertion,
respectively. Orientations alternate on this cycle except at
the vertex where the two copies meet. Thus the cycle subquiver
has no directed path of length three. Its hereditary path algebra
is a quotient of A supported on I, contradicting the hereditary
Dynkin criterion for E-finiteness. With no repeats, every
connected component of the separated quiver is a subquiver
of Q of directed path length at most one. Apply the same
criterion.

Here one may see the needed hereditary criterion directly.
For an acyclic quiver and any dimension vector v, take the
ordinary projective resolutions

    ⊕_{a:i→j} P_j⊗k^{v_i} → ⊕_i P_i⊗k^{v_i}

of its representations. E-finiteness gives an open presilting
orbit for maps of these projectives, by integral coverage
and adding common identities. Injective maps are a nonempty
open subset by these resolutions. A representative in both
has rigid cokernel of dimension vector v. Thus the Tits
quadratic is strictly positive at every nonzero nonnegative
integral v. The ordinary Dynkin classification of the symmetric
quiver form now gives the assertion, equivalently by the null
vectors of the affine subdiagrams. This also explains why the
oriented cycle subquiver used above is excluded even if it
has no directed cycle.

Assume that H_i is identified with Hom_A(S_i,D/X) for i∈I,
as happens when none of these simples occurs in the socle
of X and D is its injective envelope. Put X⁺ for the preimage
in D of the sum of these isotypic socles of D/X. When the top
of X is supported on I as well the module

    X⁺/JX

is controlled by the preceding separated quiver. More precisely
it is the direct sum of modules from one finite list and an
additional module of dimension bounded in terms of A and c.
The list and bound are independent of X whenever c is bounded.

Indeed X⁺/JX is the two-layer representation with source spaces
H_i, sink spaces U_j and arrows μ_p. Use any vector-space splitting
at the vertices. After restricting to H_i′ on the sources,
the representation factors through the separated Dynkin quiver
just proved. Each B_{ji} with i≠j has dimension at most one by
the ordinary two-arrow quotient. Loops act trivially on the
restricted sources by the path assertion. Thus only finitely
many such Dynkin diagrams and their ordinary incidences are
needed, even as X varies. By finite representation type of
Dynkin quivers use their finitely many indecomposables.
The images of all arrows on the removed source complements
span bounded-dimensional subspaces in the sink spaces. In the
decomposition into the fixed indecomposables, these subspaces
are contained in direct summands of bounded total dimension.
Indeed on each isotypic component take the span in its multiplicity
space of all coefficient vectors of a bounded basis of the
indicated subspaces. Removing these bounded summands and the
source complements leaves all other summands unchanged. This
proves the claim for the separated representation, and hence
for the module by taking the direct sums of the two layers
at each vertex.

## Application to late genuine stages

Use a sufficiently late genuine stage S over the original
[minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
and pass to its basic algebra A. Take I the positive simple
vertices. The quotient supported on I is E-finite by the
ordinary equal-class test: all these modules are in t and
restriction is fully faithful there into the original class K.
This uses the [equal-class characterization](2026-11-18-120607-equal-composition-classes-characterize-all-wide-approximation.md).
For a long label X of either sign, its top is supported on I
and the socle avoids I by the label property. Its self-extension
space over S has bounded dimension, since restriction is injective
on these extensions by the sign of the source or target and
the old infinitesimal trace is injective at the label. Thus
the asserted bound applies. For negative labels use also
the dual assertion on the socle by taking the opposite stage.
In that case the pure negative quotient is E-finite by the same
argument with the target sign and all stage modules restricting
into K.
