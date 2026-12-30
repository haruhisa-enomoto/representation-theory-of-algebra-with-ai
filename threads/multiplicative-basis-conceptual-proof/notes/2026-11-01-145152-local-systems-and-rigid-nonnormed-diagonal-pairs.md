# Local systems and rigid non-normed diagonal pairs

Date: 2026-11-01T14:51:52+09:00
Agent: Codex
Status: proved/agent; constructing-agent arguments, not independently audited
or owner-checked. No novelty claim and no computational claim.

## 1. Scope and conclusions

The preceding square-zero note identifies arbitrary commutative algebra
deformations inside diagonal deformations. This leaves open the possibility
that compatibility with compositions could rigidify a nonreduced coefficient
algebra. Here a finite monodromy action does exactly that.

Over every algebraically closed field there is a basic directed algebra A
with no normed multiplicative basis, but with an injective coassociative
cocommutative multiplicative corner diagonal Δ such that the compatible
pair (A,Δ) is rigid over every commutative local Artinian base. Its
underlying algebra also has HH²(A,A)=0. We can arrange rad(A)^4=0 and
global dimension at most three.

Thus existence of a rigid faithful diagonal pair does not characterize
normed-basis existence. Rigidity means triviality of deformations up to
isomorphism, not absence of automorphisms. The distinction matters: the
example retains a one-dimensional group of pair automorphisms.

A positive result covers all one-point extensions of incidence algebras
by local systems. They have normed bases precisely when their monodromy
representations become permutation representations after a rank-one twist.
For a finite fundamental group of order invertible in k, this is a finite
integer feasibility test on multiplicities of simple representations.
It uses the original module and its transport, not an auxiliary diagonal.
The class is proper and does not resolve the full characterization goal.

## 2. One-point extensions by local systems

Let P be a nonempty finite connected poset and B=I(P,k) its incidence
algebra, with basis b_xy for x≤y, products b_xy b_yz=b_xz, and identities
e_x=b_xx. A rank-r local system M, r≥1, consists of r-dimensional spaces
M_x and isomorphisms

    T_xy:M_x→M_y,          T_yz T_xy=T_xz,       T_xx=1.

It is a right B-module by m b_xy=T_xy(m) for m∈M_x. Form the one-point
extension

    A(P,M) = [ k  M ]
             [ 0  B ].

Write * for the new vertex. The nonzero corners are k e_*, k b_xy,
and e_*Ae_x=M_x. Two M-corners never compose; all their nonidentity
products are m b_xy=T_xy(m). These rules define every product in A.

Let |P| denote the order complex. A spanning tree in its edge graph
identifies the fibers of M. The remaining edge transports give a
representation ρ of G=π₁(|P|) on a fixed r-dimensional space. The
triangle relations T_yz T_xy=T_xz are exactly the edge-path homotopy
relations. Conversely every representation of G yields such a local
system. Changing the tree or the fiber identification changes ρ by the
usual conjugacy and basepoint identifications. This elementary description
also works over local Artinian coefficient rings.

### Theorem 2.1

The algebra A(P,M) has a normed multiplicative basis if and only if
there is a character ψ:G→k× such that ψ⊗ρ is isomorphic to a permutation
representation on a finite G-set of cardinality r.

**Proof.** A normed basis can be conjugated so that its primitive
idempotents are the displayed e_* and e_x: complete systems of primitive
idempotents in a basic algebra are conjugate, up to relabelling. The
basis then restricts to each of the displayed corners.

In the one-dimensional B-corner its vector is c_xy=s_xy b_xy, where
s_xy∈k× and s_xx=1. All products c_xy c_yz are nonzero. Multiplicativity
therefore forces

    s_xy s_yz=s_xz.

Thus s is a rank-one local system, with monodromy character ψ. The map
M_x→M_y induced by c_xy is s_xy T_xy. It sends every chosen basis
vector to zero or a basis vector. Since the map is invertible, no image
is zero and no two images coincide. Hence it is a bijection between the
two bases. Its monodromy is a permutation representation, proving necessity.

Conversely suppose ψ⊗ρ is a permutation representation. Realize ψ by a
scalar cocycle s_xy, and identify the twisted local system with the
linearization of its G-set. This supplies bases of M_x for which every
s_xy T_xy is a permutation matrix. The vectors s_xy b_xy, these M-bases,
and e_* form a multiplicative basis of A.

It is also adapted to every radical power. In B each corner is either
entirely contained in a given radical power or disjoint from it. The same
holds for M_y: a product through any chain ending at y maps a whole
M-fiber isomorphically onto M_y. Thus e_*J^n e_y is either M_y or zero,
according to whether an appropriate chain exists. Every displayed basis
therefore respects J^n. This proves normedness. □

This criterion is invariant under changes of incidence basis: they twist
ρ by a character, already allowed in the statement. Vertex permutations
and inner conjugacies also leave it unchanged. The categorical input is
the projective corner configuration and its composition maps.

### A test by representation multiplicities

Suppose G is finite and |G| is invertible in k. Let L_i represent its
simple modules, and for each subgroup H≤G up to conjugacy let a_iH be
the multiplicity of L_i in k[G/H]. For each character ψ, compute the
integer multiplicities m_i(ψ) of L_i in ψ⊗ρ. Theorem 2.1 becomes

    m_i(ψ)=Σ_H n_H a_iH for every i,       n_H∈Z_{≥0},

for at least one ψ. There are finitely many characters and subgroups,
and n_H≤r/[G:H], so the test is finite. Maschke's theorem identifies
isomorphism types with these multiplicities, and every finite G-set is
a disjoint union of transitive sets G/H. These observations prove both
directions of the test. In positive characteristic the multiplicities are
ordinary nonnegative integers, not traces reduced modulo the characteristic.
No character-valued-in-k shortcut is being used.

## 3. Coalgebra local systems and deformations of pairs

Let C be a finite-dimensional cocommutative counital coalgebra and let
ρ:G→Aut_coalg(C). Use its underlying vector-space local system in §2.
On A(P,M), set

    Δ(e_*)=e_*⊗e_*,       Δ(b_xy)=b_xy⊗b_xy,
    Δ|M_x=δ_x,

where δ_x is the transported coalgebra structure of C. This is a
coassociative cocommutative corner diagonal. Multiplicativity for m b_xy
is precisely that T_xy is a coalgebra map; all other products are
incidence products or zero. Counitality of C gives injectivity on each
M-corner, hence Δ is injective on A. All nonidentity corners are radical,
so Δ(J)⊂J⊗J. Consequently the induced biexact symmetric semigroupal
product satisfies the simple-object rules and preserves faithful objects.

Fix a commutative local Artinian k-algebra R with residue k. A marked
pair deformation has finite free corners of the same ranks, fixed vertex
identities, associative multiplication, and coassociative cocommutative
corner diagonals satisfying Δ(e_i)=e_i⊗e_i and multiplicativity. The
special fiber is the displayed pair; isomorphisms fix the identities and
induce the identity on that fiber. No corner counits are required as data.
This is the deformation convention used in the earlier normed-pair
rigidity statement.

### Proposition 3.1

The deformation groupoid of this pair is equivalent to the deformation
groupoid of C as a cocommutative coalgebra with G-action, allowing both
the coalgebra and the G-action to vary. Equivalently, it is the deformation
groupoid of the commutative unital algebra K=DC with its G-action.

**Proof.** In a deformed rank-one B-corner, write
Δ(b_xy)=u_xy b_xy⊗b_xy, where u_xy reduces to 1 and is a unit in R.
The element c_xy=u_xy b_xy is group-like. The product c_xy c_yz is
v c_xz for some v reducing to 1. Multiplicativity gives v=v². Since
v is a unit, v=1. Thus the B-subpair is canonically normalized to the
ordinary incidence subpair. Its marked corner-preserving pair
automorphisms are trivial: scaling a group-like rank-one vector by a
unit preserves its diagonal only when that unit equals its square.

Multiplication by c_xy on the M-corners is an isomorphism, because it
is one on the special fiber. Associativity gives the local-system
identities, and multiplicativity makes all these isomorphisms coalgebra
maps. A spanning tree therefore reduces the remaining data exactly to a
coalgebra C_R with G-action. Conversely these data reconstruct the pair,
and the same argument identifies all its isomorphisms.

The counit of C lifts automatically: its dual algebra is commutative
and associative with unital special fiber, and the unit-lifting proof in
the square-zero note, §3, supplies its unit. The unique unit is preserved
by G. Finite free duality gives the equivalent description using K. □

If G is finite and its order is invertible in k, deformations of its
linear representation can be normalized to the constant one. Explicitly,
for a lift ρ_R on the same free module as ρ_0 define

    U = |G|^{-1} Σ_{g∈G} ρ_R(g)ρ_0(g)^{-1}.

It is congruent to the identity and satisfies ρ_R(h)U=Uρ_0(h).
After conjugation by U, only G-equivariant algebra or coalgebra
deformations remain, modulo G-equivariant changes of coordinates.
This averaging argument applies over R, not only over a field.

## 4. A nonreduced coefficient coalgebra that becomes rigid

Choose an odd prime ℓ different from char k, and a primitive ℓth root
ζ∈k. Let G=C_ℓ and let C have basis b,a with

    δ(b)=b⊗b,           δ(a)=b⊗a+a⊗b.

Its dual algebra is k[z]/(z²). Let a generator g of G act by

    g(b)=b,             g(a)=ζ a.

This action preserves δ. We claim that the G-coalgebra is rigid over
every local Artinian R, even allowing its G-action to deform.

Normalize the action using the averaging operator. Its two free
eigenspaces then have weights 1 and ζ. Since ζ, 1 and ζ² are distinct,
equivariance and cocommutativity force every deformed diagonal to have
the form

    δ_R(b)=u b⊗b,       δ_R(a)=v(b⊗a+a⊗b),

where u,v are units congruent to 1. This assertion is valid over R:
the differences between distinct displayed roots of unity remain units,
so no coefficient of a forbidden weight can occur. Coassociativity on
a gives uv=v², hence u=v. Replacing b by ub normalizes both equations
to the original ones. This change commutes with G. It proves rigidity
over every such R, without dividing by 2.

In dual terms the finite-order symmetry forbids both coefficients of
a potential relation z²=α+βz. This is why the non-equivariant
commutative rigidity problem from the preceding note is not a barrier
to the present counterexample. We impose the symmetry through actual
compositions in A, rather than through an extra externally marked action.

## 5. A finite poset with the required monodromy

Use the finite two-dimensional Moore complex T already constructed in
the canonical-composition note, §6. For completeness its vertices are
a_i (i modulo 3ℓ), b_j (j modulo 3), and v, and its maximal simplices
are, for every i modulo 3ℓ,

    {a_i,a_{i+1},b_{i+1}},
    {a_i,b_i,b_{i+1}},
    {v,a_i,a_{i+1}}.

The b-subscripts are reduced modulo three and all faces are included.
The first two families triangulate the mapping cylinder of the degree-ℓ
covering of a circle. The third family cones off the source circle.
Thus van Kampen gives π₁(T)=⟨g | g^ℓ=1⟩, and the cellular boundary
of its two-cell is multiplication by ℓ on the circle. Consequently

    H₁(T;Z)=Z/ℓ,       H₂(T;Z)=0,       H²(T;k)=0.

Let P be its nonempty-face poset. Its order complex is the barycentric
subdivision of T, so it has the same fundamental group and cohomology.
Choose the rank-two local system with monodromy 1⊕χ, where χ(g)=ζ,
and let A=A(P,1⊕χ). Concretely choose a scalar cocycle λ_xy representing
χ and bases b_x,a_x of M_x. The only additional products beyond B are

    b_x b_xy=b_y,        a_x b_xy=λ_xy a_y.

Use the diagonal of §4 on every M_x. It is compatible because scaling
a by λ_xy is a coalgebra automorphism. Proposition 3.1 and §4 prove
that the entire vertex-preserving compatible pair is Artinian-rigid.
It follows also that every compatible formal deformation is trivial,
by successively compatible normalization, or by the displayed formulas
over complete local bases.

### Nonexistence of a normed basis

If A had a normed basis, Theorem 2.1 would give a character ψ of C_ℓ
such that ψ⊕ψχ were a two-dimensional permutation representation.
Every action of an odd-order cyclic group on a two-element set is trivial.
Thus both characters would be trivial, implying χ=1, a contradiction.
Equivalently its projective monodromy has order ℓ, while the projective
image of a two-dimensional permutation representation has order at most 2.
The argument works in every characteristic, including characteristic two.

### Size and homological bounds

The face ranks of P are 0,1,2. Adding * yields four ordered layers, and
every nonidentity corner strictly increases the layer. Hence J^4=0.
In a minimal projective resolution of a simple, each successive nonzero
syzygy moves to strictly later layers. Therefore global dimension is
at most three.

The displayed T has 3ℓ+4 vertices, 12ℓ+3 edges and 9ℓ triangles. Thus
P has 24ℓ+7 elements and 78ℓ+6 strict comparable pairs. It follows that

    dim B=102ℓ+13,          dim A=1+dim B+2|P|=150ℓ+28.

One may take ℓ=3 except in characteristic three, where ℓ=5 works.
This gives dimensions 478 and 778 respectively. These counts follow
directly from the face incidences, not a computer enumeration.

## 6. Underlying-algebra rigidity and a normed comparison

We also have HH²(A,A)=0. Here is a direct first-order proof. Work
relative to S=⊕_i k e_i; separability of S permits representatives of
all associative deformation classes that fix the identities and corner
spaces. In each B-corner a deformation has products

    b_xy b_yz=(1+ε f_xyz)b_xz.

Associativity says that f is an additive simplicial 2-cocycle on |P|.
Since H²(|P|;k)=0, rescaling b_xy by factors 1+ε h_xy removes f.
The resulting B is constant. The only other deformed products are the
M-action maps. They remain invertible and give a representation of C_ℓ
over k[ε]/(ε²). Averaging as in §3 conjugates it to the original
representation. All first-order algebra deformations are therefore
trivial. By the usual identification with HH² this proves the assertion.
The same removal order by order proves formal algebra rigidity directly.

Replace χ by the trivial character to get A_0=A(P,1⊕1). It has a normed
basis by Theorem 2.1 and still has HH²=0 by the same proof. It has the
same corner dimensions and the same displayed corner coalgebras as A.
Its primitive diagonal is not rigid: the coefficient dual numbers can
deform by z²=t, now with no nontrivial symmetry to prevent it. Its
different, basis-defined diagonal is rigid. Thus neither the local corner
coalgebras alone nor their non-equivariant deformation theory describes
the global compatible deformation problem.

## 7. Coherence and automorphism boundaries

The preceding theorem concerns compatible corner diagonals, the precise
rigidity proposal considered in the program. There is no hidden rescue
from allowing the canonical associator and symmetry of these products to
vary on a fixed directed module category. Indeed e_iAe_i=k at every
vertex. A natural endomorphism of the trilinear vector-space functor

    (M,N,L) ↦ Me_i⊗Ne_i⊗Le_i

is a scalar, by evaluation on three regular projectives. The same holds
over R, with scalars in R. Thus any natural associator compatible with
the vertex evaluations has a scalar at each vertex. Its pentagon on
the vertex-supported modules gives α_i²=α_i³, so α_i=1. With this
associator, the hexagon similarly forces each scalar multiplying the
ordinary flip to be 1.

A tensorator between two such products is given by vertex scalars.
Its effect on a corner diagonal is multiplication by the ratio of the
scalars at its endpoints. This is already realized by transporting Δ
through the corresponding diagonal inner automorphism of A: scaling a
corner by s transports Δ by s²/s=s. Thus these tensorators do not
introduce a new equivalence of diagonals beyond algebra coordinate changes.
This discussion is limited to the reconstructed products with their
vertex evaluations; it is not an assertion about arbitrary unmarked
deformations of an abelian category.

There is, however, a genuine remaining distinction. Scaling every a_x
by the same unit t, while fixing b_x and B, is an automorphism of the
pair. It gives a G_m subgroup and nonzero infinitesimal automorphisms.
The counterexample therefore refutes rigidity of isomorphism classes;
it does not refute a stronger proposal requiring both rigidity and
absence of infinitesimal pair automorphisms. A normed pair has no such
infinitesimal automorphisms, since a coalgebra automorphism must permute
its group-like basis and an identity-specializing permutation is constant.
Whether this stronger condition has sufficient independent content, or
even implies normedness, is not settled here.

## 8. Literature comparison and provenance

The local-system/monodromy correspondence follows from edge paths and
triangle relations, as proved in §2; permutation representations are
linearizations of local systems of finite sets. No novelty is claimed
for those classical mechanisms or for finite-group averaging.

Miodrag C. Iovanov and Gerard D. Koffi, *Incidence algebras and thin
representation theory*, [arXiv:1702.03356v5](https://arxiv.org/abs/1702.03356v5),
treat rank-one incidence representations by scalar cocycles and identify
their isomorphism classes with H¹. Checked source
`references/items/arxiv/1702.03356v5/source/arxiv-source.tex`, lines
98–120 for identity, 795–806 for the scalar automorphism discussion,
and 842–864 for the rank-one representation theorem and proof. Their
left-module convention reverses the displayed transport orientation;
the scalar-cocycle mechanism is the same. We use that precedent for the
rank-one twist, not as a citation for the rank-r criterion or rigidity
counterexample, whose proofs are supplied above.

Donald Yau, *Deformation bicomplex of module-algebras*,
[arXiv:0707.3640v1](https://arxiv.org/abs/0707.3640v1), Homology,
Homotopy and Applications 10 (2008), 97–128, develops simultaneous
deformation of an action and a (co)algebra. Checked source
`references/items/arxiv/0707.3640v1/source/arxiv-source.tex`, lines
127–173 for identity and scope, 871–894 for module-coalgebras,
1036–1070 for their deformations and rigidity statement. Taking the
acting bialgebra to be kG gives the same type of algebraic objects as
in §3, but not identical deformation-equivalence conventions. In the
cited definition Yau requires the first nonzero coefficient of a formal
automorphism to be a coderivation. Here arbitrary changes of coordinates
inducing the identity on the special fiber are allowed. The present proof
uses explicit averaging and weights, rather than importing a vanishing
or rigidity claim from that bicomplex. Neither that equivalence convention
nor the restriction there to one formal parameter is being identified
with the all-Artinian assertion proved here.

Focused literature searches did not identify this exact one-point
extension counterexample or the entire criterion in Theorem 2.1. This
is not an exhaustive priority audit or evidence of novelty. The topology
is reused from the thread's explicit Moore complex, with π₁ now computed
by van Kampen in addition to its previously recorded homology. No QPA
calculation or independent proof audit was performed.

## Canonical implications

- Refute the existential criterion based only on a faithful compatible
  diagonal pair being rigid up to isomorphism; strengthen the prior
  underlying-HH² counterexample to J^4=0 and global dimension at most three.
- Preserve the prior two-channel incidence HH² formula as an independent
  result, rather than deleting it when strengthening its counterexample.
- Record the rank-one-twisted permutation criterion for local-system
  one-point extensions and the equivariant deformation correspondence.
- Retain the square-zero deformation correspondence. Its commutative
  rigidity dependency is genuine but is no longer an unresolved obstacle
  to disproving the strong general rigidity converse: compatibility can
  impose a finite action and kill the allowed deformations.
- Keep the full characterization goal active and unresolved. The positive
  criterion covers invertible incidence transports; noninvertible
  compositions and general projective corner configurations remain outside
  it. The stronger formal-automorphism condition is also unproved.
