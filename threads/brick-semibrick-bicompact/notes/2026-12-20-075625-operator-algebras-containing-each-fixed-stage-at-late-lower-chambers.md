# Operator algebras containing all fixed stages at late lower chambers

Date: 2026-12-20T07:56:25+09:00
Agent: Codex, geometry discovery agent in the 20261219 discovery team.
Status: proved/agent, pending owner check.

Work over ℂ in the minimum model with B basic of rank n, strict
cut (t,f), simple target B⊂F and the stages of 2026-12-12-213539.
Use an increasing cofinal sequence of lower chambers v⊂t as in
2026-12-16-171203. In particular eventually the chambers are
classical tilting, with M the basic tilting module and B∈v^⊥,
DB∈v. Put h_v=v^⊥[1]*v. Write T_i, U_j[1] for its positive
and negative simples. All module dimensions here use the ground
field unless a basic length is specified.

Form the bipartite quiver Q with vertices i,j and arrows j→i
given by bases of Hom_B(U_j,T_i). We may discard any arrows,
retaining all vertices. Regard

    X = (U_j, T_i, f_a:U_j→T_i for the retained arrows a)

as a Q representation. Set C=End_Q X. The finite type and
uniform bounds used below are those of 2026-12-07-050200,
'Finite hereditary torsion pairs at all chambers', with the
Schur supplement of 2026-12-15-233518. The tilted realization of
the mixed Hom quiver and the quotient hearts already occur in
the former and 2026-12-07-055644-doubled*. Compare also
2026-12-13-051201 on mixed lists of cut labels. The points here
are the actual inclusions of all fixed stages, the relative signs
of the operator algebra, and the comparison with the image
algebra in F.

## Statements

For all sufficiently late v the natural operator map B→C is
injective and C has rank n. In fact every fixed stage A⊂F embeds
over B in C for all sufficiently late v. The embeddings of nested
fixed stages are compatible. Further,

    C/B∈v on the left,           D(C/B)∈v^⊥ on the left             (1)

where the second module uses the right action. Each indecomposable
C-module remains a B-brick and is either in v or in v^⊥.
B-maps among modules on the same side are C-linear. The basic
dimension of C, its number of indecomposables, and their basic
lengths are bounded in terms of n alone.

Here are two individual tests. Write

    F_i : ⊕_{a:j→i} U_j → T_i,     G_j : U_j → ⊕_{a:j→i} T_i

for the row and column of the indicated arrows. Then

    v({}_B C) = ⊕_i T_i ⊗ₖ D coker F_i,
    (v^⊥ quotient of D(C_B)) = ⊕_j U_j ⊗ₖ D ker G_j.             (2)

In particular these summands are zero precisely for the two
respective simultaneous maximality conditions, namely that all
the F_i are epic and all the G_j monic. We make no identification
of C with a subalgebra of F.

## Fixed stages and the labels

For a fixed A, eventually D(A_B)∈v. The unit M→A⊗_B M is epic
since D(A/B)∈f and M∈t. Induction takes the length-one resolution
of M to a resolution, by Tor₁^B(A,M)=0 from D(A_B)∈v. Its
cokernel M_A is tilting. Indeed Ext¹_A(M_A,M_A)=0 by adjunction
since M_A restricts into v, and one can induce the tilting
sequence of B by M with exactness by the same Tor test. The
n summands are indecomposable and distinct because the induced
classes are a basis by the projective K₀ isomorphism at a stage.
Each signed simple in the new tilted heart restricts to the
corresponding T_i or U_j[1]. Indeed the derived Hom tests against
the n summands in all shifts are preserved by adjunction, and
identify precisely the corresponding simple in the original heart.

By 2026-12-16-171203 all these modules X_l satisfy
Hom_B(X_l,D(A/B))=0 eventually. Thus every B-map from one into
an A-module is A-linear by the unit test. This gives A→C and
uniqueness and compatibility of the actions. The maps are
injective, even on each vertex separately. Indeed for each
nonzero a∈A the equality 1∈FaF holds in a finite larger stage.
The property is uniform on a by taking, for each stage S,
the closed subset of projective space ℙ(A) where SaS≠S. These
sets decrease to the empty set by simplicity of F, and have
empty member by quasi-compactness. At the resulting fixed
stage the labels admit the action eventually, proving faithfulness.

In particular by using a fixed stage all of whose simple
restrictions belong to 𝒦, all modules obtained by taking kernels
and cokernels of matrices in the arrows belong to 𝒦. Here we
use the fixed-stage test from 2026-12-12-213539 and the long
simple restrictions. Consequently the exclusion of pairwise Hom-orthogonal equal-class bricks
used in 050200 holds on the entire relevant subcategory, by
Claim 71 on 𝒦. This argument does not assume E-finiteness of B.

## Realizing the actual operator algebra

As in 050200 let Q-mod be the full subcategory of h_v obtained
by killing all other radical arrows and the radical square
of its heart algebra. Equivalently for a representation with
spaces V_l and matrices m_a, take the extension of the sum
of the shifted U_j⊗V_j by the sum of the T_i⊗V_i with ordinary
differential

    d_V = Σ_a f_a⊗m_a : ⊕ U_j⊗V_j → ⊕ T_i⊗V_i .

The full inclusion is closed under subobjects and quotients.
The induced torsion pair in Q-mod is (𝒰,𝒱), consisting of
objects going to v^⊥[1] and v respectively. Form its backward
tilt 𝒞=⟨𝒱,𝒰[−1]⟩. As recalled in 050200 this is a module category
and has an exact conservative realization r in mod B. It has rank
n by the tilt. Since Q is hereditary, each object is a direct sum
of an object of 𝒱 and one of 𝒰[−1]. The corresponding ordinary
modules are coker d_V and ker d_U respectively. The realization
preserves all Hom spaces on the same side, by fullness into h_v.

We give the identification with the concrete C to keep track
of inclusions. Let ω be the underlying vector space functor of r.
A natural operator on ω gives operators on the X_l commuting
with the indicated arrows by

    Hom_𝒞(S_j[−1], S_i)=Ext¹_Q(S_j,S_i),

where S_l are the vertex simples and the displayed maps realize
to the chosen f_a. Evaluation is injective because every object
on one side embeds as a kernel in a sum of U_j, and every object
on the other is a cokernel of maps into a sum of T_i. Here the
projections from a kernel and the maps to a cokernel are the
realizations of maps to and from vertex simples in Q-mod.
Conversely any tuple of operators commuting with the arrows acts
on those kernels and cokernels and is natural for maps on either
side. For a map U[−1]→V given by an extension in Q-mod, split at
each vertex. The off-diagonal blocks b_a of the arrow matrices
give the map on ordinary modules by

    ker d_U → ⊕ U_j⊗U_j' → ⊕ T_i⊗V_i → coker d_V,

where U_j' denotes the space of the representation U at j and
the middle matrix is Σ_a f_a⊗b_a. This is the connecting map
on ordinary cohomology of the extension of two-term complexes.
It too commutes with the operators. There are no maps in the
opposite direction. Thus C=Nat(ω,ω). A faithful exact functor
from a finite module category to vector spaces is represented by
a projective generator, by finite Eilenberg–Watts or duality.
Morita equivalence therefore identifies 𝒞 with C-mod and r with
restriction along B→C.

The assertions on indecomposables now follow from 050200 as
specified above. More explicitly the pure hereditary objects have
Q-length at most n!(2n²+1000n)^n, are Schur, and give only finitely
many possibilities on each fixed quiver. There are only finitely
many quivers since any double arrow would give the pure Kronecker
family of 050200. This yields finitely many basic module categories,
hence all the asserted uniform bounds.

## Relative signs and summands

The splitting in 𝒞 writes C=C⁺⊕C⁻ with restrictions in v and
v^⊥ respectively. Every quotient of C⁻[1] in h_v belongs to Q-mod
and to v^⊥[1], hence is the shift of a negative C-module.
For any such N the composite B→C→C⁻ induces a bijection

    Hom_B(C⁻,N) = Hom_C(C⁻,N) = Hom_C(C,N) ≅ Hom_B(B,N).

Consequently B[1]→C⁻[1] is epic in h_v by testing on its own
cokernel. Thus the ordinary cokernel of B→C⁻ is in v. The ordinary
cokernel of B→C belongs to v too, since it is an extension by
a quotient of C⁺. This proves the first half of (1). Applying
the opposite argument to the dual pair with the shifted and
unshifted simples exchanged gives its second half. Indeed the
opposite mixed quiver uses the dual maps and the opposite
operator algebra.

Projection of C onto its coordinates on the U_j has image in
a sum of copies of the U_j, hence in v^⊥. The kernel consists of
the arbitrary operators on each T_i killing im F_i. It belongs
to v, giving the first formula of (2). Applying the same argument
on the opposite side gives the second.

## The lower image algebra

Let A_v=B+v(F/B) denote the preimage algebra in F over the lower
chamber from 2026-12-13-015418. Each fixed finite stage is contained
in A_v eventually. By that construction N=τM has an induced
cotilting object W=Hom_B(A_v,N) over A_v. Its injective coresolution
is obtained by coinducing that of N, by the same Tor test there.
Hence on A_v-modules restriction preserves all derived Hom into
N from Hom into W. The cotilting pair on A_v-modules restricts to
(v,v^⊥) by the Hom and Ext¹ tests at N, and the projective K₀
isomorphism and rank n on the opposite side in the cited note
identify the summands by index. As for the fixed stage argument
using projectives, the simples in the cotilting heart restrict to
T_i and U_j[1], now by testing against the injective cogenerators
W[1] and N[1]. Their A_v-actions are unique by Hom_B(A_v/B,U_j)=0
for the U_j and by the lifted module structures for T_i as follows.
For the latter we claim uniqueness among actions obtained from
heart simples. Every lift of T_i gives an unshifted object of the
cotilted heart and has the same Hom tests into the summands of
W[1], so is isomorphic over A_v to the corresponding simple. Since
T_i is a B-brick the isomorphism is scalar on restriction. The same
reasoning works for U_j.

If one retains precisely the A_v-linear arrows, there is therefore
an algebra map

    A_v → C.

To choose the arrows of this subquiver, use bases adapted to the
A_v-linear subspaces (the Hom dimensions are at most one by
050200). Its kernel is a nilpotent ideal. Indeed the simple
objects of the cotilted heart form a basis of its Grothendieck
group, and their ordinary classes after removing shifts span the
full composition lattice of A_v. Every ordinary A_v-simple is a
composition factor of at least one of them. Thus the kernel kills
all these simples. No assertion that every B-map U_j→T_i is
A_v-linear, or that the map from A_v is onto C, is used.

## Keeping the full set of arrows

Added 2026-12-20T08:06:00+09:00, same provenance and status.

Use the full Q. In A_v take the simultaneous equalizer E of the
actions along all its arrows. Then E contains B and eventually
every prescribed stage. It is an algebra with E/B∈v and rank n.
Its action gives a map E→C with nilpotent kernel.

Indeed the deviations

    δ_a(x)=x f_a(−)−f_a(x−),       x∈A_v,

give a joint B-bimodule map

    A_v/B → ⊕_{a:j→i} T_i⊗ₖ D U_j.

Its left module image J belongs to v and is an ordinary submodule
of a sum of T_i. The inclusion is monic in h_v since the ordinary
cokernel belongs to v. Hence J is a sum of T_i and is a summand
of this target in h_v and ordinarily. To see that the kernel E/B
belongs to v, take the image of A_v/B→J in h_v. It is a summand
of J and the ordinary map factors through that summand. Ordinary
surjectivity forces it to equal J. Its h_v kernel is then in v by
the ordinary cohomology sequence, and equals the ordinary kernel.
The joint kernel indeed gives a subalgebra by the product rule.
The uniqueness of actions and fixed-stage argument above give
the eventual inclusions.

For any intermediate algebra B⊆E⊆A_v with E/B∈v the opposite
tilting proof for A_v still gives a tilting module. For clarity,
on the right D N⊗_B E is a quotient of D N by the sign condition
on E/B, and Tor₁^B(D N,E)=Hom_B(M,E)=0 by E⊂F. The induced
resolution, self-extension test by adjunction, and induced
tilting sequence therefore work as before. The n summands bound
the rank above and the factorization of projective K₀ from B to
F bounds it below by n. Thus E has rank n. For the equalizer E
the restricted actions give E→C and its kernel is nilpotent,
already by the corresponding assertion for A_v.

For any genuine stage S⊆A_v with S/B∈v we get a more explicit
description. The joint image of S/B under the same deviation map
is exactly

    ⊕_{a:j→i, f_a not S-linear} T_i⊗ₖ D U_j.                 (3)

Indeed as a left module this image is a sum of T_i, as above,
and is of the form ⊕ T_i⊗ₖ V_i for right B-submodules
V_i⊂⊕_{a:j→i} D U_j by the semibrick condition. The right image
belongs to D f⊆D(v^⊥), as do the V_i. In the opposite tilt the
D U_j are the unshifted simples. Applying the same submodule
test on the right makes each V_i a direct sum of a subset of
the D U_j in the given coordinates, since there is at most one
arrow for any pair i,j. This proves (3). In particular each arrow
lost at S has U_j∈f. Such a U_j is also a negative label at the
cut since every proper ordinary quotient belongs to v⊆t.

There is a largest genuine stage inside E with the extra condition
S/B∈v, by the stage sum rule and finite dimension. It too contains
every prescribed stage eventually. This comparison does not give
a ring map in the reverse direction. In fact there is no unital
map C→F over B, even allowing a kernel. Its image would be
contained in one genuine stage by finite dimension, and every
sufficiently long cut label would then admit a C-action. A B-brick
would have to remain indecomposable as a C-module, contradicting
the finite representation type of C.

## Mixed maps on the new simples

Write P,N for respectively positive and negative C-simples.
They are relative simples for (v,v^⊥) on restriction by (1), as
in the stage test. For instance any v-submodule of P is stable
by C since its induced module is a quotient of itself. Dually
all proper quotients of N belong to v. More generally, for every
positive C-module Y and negative C-module Z,

    Ext¹_C(Y,Z) → Ext¹_B(Y,Z)

is an isomorphism. Indeed in the backward tilt this extension group
is Hom_Q(Y,Z[1]) with the two objects viewed back in Q-mod. The
natural map is the full inclusion into h_v followed by the same
identification there. This compatibility follows directly by
applying the exact realization to the heart extension triangle.

Consequently every nonzero B-map N→P has a brick kernel or
cokernel, is monic or epic and spans the mixed Hom space. Apply
2026-12-15-233518, 'Lifting a morphism between cones', replacing
the stage signs by (v,v^⊥) and using the displayed extension
isomorphism in the only step needing an extension lift. All maps
N→P fail C-linearity unless zero. For the required 𝒦-test on
kernels and cokernels, first fix a stage A whose modules restrict
to 𝒦. There exists a larger fixed stage A' with (A/B)⊗_B A'=0,
since (A/B)⊗_B F=0 and the images of the finitely many elements
of a basis of A/B tensored with 1 already vanish in some A'.
Eventually all C-modules admit A'-actions. Every B-map between
them is then A-linear by the unit test, so all indicated kernels
and cokernels lie in 𝒦.
