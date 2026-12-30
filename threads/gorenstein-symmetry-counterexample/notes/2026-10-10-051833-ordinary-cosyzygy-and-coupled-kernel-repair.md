# A first ordinary cosyzygy and a coupled G-extension repair

Date: 2026-10-10T05:18:33+09:00
Agent: /root; constructing proof by /root/cotilting_construction
Constructing agent: /root/cotilting_construction
Status: proved/agent for the stated modules, equivalences and Hom groups;
not independently audited or owner-checked. The full end algebra after
the second replacement remains undecided. No new QPA computation is used.

The subsequent [full end-algebra proof and complete seed calculation](2026-10-10-052351-coupled-kernel-end-algebra-and-complete-seed-survivors.md) resolves the eligibility question left at this construction step: the coupled mirror has two infinite sides.

## 1. Eligibility of the new full80-word starting point

Use the ordinary80-word kernel generator K'_C=P65 direct_sum U15 from
[the compatible completion note](2026-10-10-051146-ordinary-kernel-replacement-and-cubic-nilpotence.md), and put

    L=A tensor K'_C, H80'=M direct_sum L.

Its ordinary end algebra has finite global dimension. Indeed decompose
H80'=H65 direct_sum (A tensor U15). The latter's ordinary Hom into H65
vanishes: its Hom into P65 vanishes at a p factor, and its Hom into M
vanishes because RHom(U15,M)=T[-4] starts in degree2. Thus the end algebra
is triangular. Its H65 diagonal has finite global dimension by the
completed selforthogonal construction. The other diagonal is End_A(A)
tensored with the finite directed end algebra of the Boolean(j,u)-words
other than j^4. Hence the full ordinary end algebra is eligible.

The lead agent's exact rational calculation gives

    dim H80'=40926, dim End(H80')=44575,
    dim mirror=191227, number of mirror simples=486.

Its complete243-column seed tests have permanent survivors on both sides.
The lead agent's compressed3-by-3 return is the A25 Serre matrix

    [[76,-61,13],[31,-24,5],[7,-5,1]],

with determinant1. The first-seed Q^2W coordinate120 is466221 and the
first reverse-seed (Q^R)^2Z coordinate0 is-4119177. The [exact arithmetic certificate](../../../results/gorenstein-symmetry-counterexample/mutated-kernel80-mirror-euler.md) records these integer identities. No finite-prefix inference is made here.

## 2. The first replacement is an actual ordinary cokernel

Write the staircase terms as X0,...,X4=T^-4,...,T^0. The standard disk
map is

    M -> D^+=direct_sum_(i=0)^3 J D_i(X_(i+1)).

At vertex0 it is d0; at each interior vertex it is the graph map
x->(x,d_i x), with fixed signs if desired; at vertex4 it is the identity.
Since d0 is injective, this is a monomorphism of ordinary modules.
Let M1 be its ordinary cokernel. In the old-line coordinates it is

    (coker d0, X2, X3, X4, 0),                   (1)

with induced differentials. Its cube module is obtained by the same
exact staircase functor, so all matrices are specified by the original
projective-complex maps and their cokernel. The actual quotient triangle
gives

    a_C(M1)=T[1].

The source module dimensions are

    dim D^+=24*534+12*894+6*168+3*54=24714,
    dim M1=15788.                                (2)

The sequence

    0 -> M -> D^+ -> M1 -> 0                     (3)

is add(L)-split. Every ordinary M->P65 map is an old-line evaluation
map and factors through a disk, while M->U15 is zero. This proves the
left approximation. All positive Ext from P65 to M vanish, and Ext1
from U15 to M vanishes, proving the right approximation by the long
exact Hom sequence. D^+ is in add(L), since all disks are in P65.

The usual two-term tilting complex attached to an add-split sequence
therefore gives derived equivalences between the ordinary end algebras
of M direct_sum L and M1 direct_sum L. It also gives a derived equivalence
of their inflated mirrors: after dualizing the sequence if necessary,
maps from the symmetric regular module lift by projectivity, and maps
to it extend by injectivity. Thus the sequence is also split with
respect to the enlarged common summand L plus the regular T(Gamma).
Both regular-side finiteness properties are preserved separately.

In particular this first replacement still has two infinite regular
dimensions. Its purpose is to expose the lowest residual obstruction
as an ordinary Ext1 class; it is not itself an asymmetric candidate.

The smaller H65^1=M1 direct_sum (A tensor P65) is selforthogonal and
generates the same admissible category as H65. This also follows directly
from(3): the left approximation kills Ext1(M1,P65); the other positive
cross groups vanish by the long exact sequences, which then identify
positive self-Ext of M1 with that of M. Its end algebra has finite global
dimension.

## 3. The exceptional first cosyzygy Z1

Let Z1 be the summand of M1 coming from M_Z, the encoded G[2]. The original
resolution of G is

    0 -> P3 -> P2^2 -> P1 -> G -> 0.

Write Omega G=ker(P1->G), of dimension11. The ordinary Z1 is the two-term
old-line module

    Omega G -> P1

at vertices0,1, with the actual inclusion, transported to the cube.
Thus dim Z1=16*11+8*18=320 and a_C(Z1)=G[3]. It is selforthogonal as a
summand of H65^1. Its end algebra is k: a chain endomorphism descends
to an endomorphism of G, and a null-homotopic one would require a map
P1->Omega G, which is zero because Omega G has zero vertex1 component.

For W=P_l tensor w, w in U15, equation(8) of the preceding note gives

    RHom_Gamma(W,Z1)=k^(G_l)[-1],
    RHom_Gamma(Z1,W)=0,                          (4)

where the dimension vector of G is(G_1,G_2,G_3)=(1,2,4).

## 4. Actual universal extensions, not an unchanged direct sum

Use a basis of Hom_A(P_l,G) to form the ordinary universal extension

    0 -> Z1^(G_l) -> Y_W -> W -> 0.              (5)

Every map in(5) can be given directly by a pullback. On the initial
subcube{1,2}^4, use the nonzero auxiliary map w->j^4 and the basis map

    P_l tensor w -> G^(G_l) tensor j^4.

Pull it back along the fixed projective cover
P1^(G_l) tensor j^4 -> G^(G_l) tensor j^4. At the first-coordinate3
slice use P1^(G_l) tensor j^3, with the arrow given by the pullback's
projection to P1^(G_l). All later staircase slices are zero. The kernel
is exactly Z1^(G_l), and the quotient is W. Hence(5) is a literal finite
ordinary cube module, with no complex substituted for an ordinary term.
For example W=P1 tensor u^4 has dimension18 and Y_W has dimension338.

The construction is the actual right mutation through the exceptional
Z1: since (4) is concentrated in degree1, the mutation cone is precisely
the ordinary middle term in(5). Right mutation is fully faithful on the
subcategory generated by A tensor U15, which is contained in Z1^perp.
Consequently the45 modules Y_W form a selforthogonal family with ordinary
end algebra isomorphic to that of A tensor U15. This end algebra has
finite global dimension. The ambient category generated together with
M1 and P65 is unchanged, by the exact sequences(5).

These new summands need not remain in the kernel of a_C: in fact

    a_C(Y_W)=G[3]^(G_l).

That controlled coupling is why(5) is more than adding more old kernel
summands.

## 5. Exactly which defects are removed and retained

The actual inclusions Z1^35->(M1)_E and Z1^7->(M1)_F give all maps from
Z1 to M1. Their Hom vector, in order E,F,Z, is(35,7,1). One direct check
uses the two-term Z1: a map from its P1 term cannot reach any P2 or P3
summand of the corresponding M1 term, and a map Omega G->P3 is zero.
Thus these inclusions exhaust the possible chain maps.

The degree-one incoming groups are

    Ext1(W,M1)=(G_l*35,G_l*7,G_l).

The connecting homomorphism induced by(5),

    Hom(Z1^(G_l),M1) -> Ext1(W,M1),

is an isomorphism, using the actual basis of Hom_A(P_l,G). Therefore

    Hom(Y_W,M1)=Ext1(Y_W,M1)=0.                   (6)

For q>=2, selforthogonality of M1 and Z1 gives

    Ext^q(Y_W,M1)=Ext^q(W,M1).                   (7)

The nonzero retained rows are explicit:

    Ext2(Y_W,M1)=(5F_l,F_l,0),
    Ext3(Y_W,M1)=(E_l,0,0),                     (8)

where F=(1,1,1) and E=(3,2,1). All other positive degrees vanish.
In particular the representative W=P1 tensor u^4 leaves dimensions
(5,1,0) in degree2 and(3,0,0) in degree3. In the other direction
RHom(M1,Y_W) is concentrated in degree zero. All positive Ext between
Y_W and the P65 family also vanish, by(5), the selforthogonality of K'_C,
and the selforthogonality of H65^1.

Thus the universal extensions genuinely remove the complete G-degree
channel, but they do not make the full new generator selforthogonal.
Finite global dimension has been proved for each diagonal family, not
yet for the full end algebra after replacement(5). The interaction with
P65 prevents simply treating that full algebra as triangular.

## 6. The mutation-equivalence boundary

The fully faithful exceptional mutation in section4 preserves the end
algebra of the Y family and the ambient thick category. It does not
by itself establish a derived equivalence of the full end rings or
mirrors. Sequence(5) is not add(H65^1)-split: applying Hom(-,M1), its
connecting homomorphism in section5 is an isomorphism onto a nonzero
Ext1 group, so maps Z1^(G_l)->M1 do not extend across Y_W. This is exactly
the missing approximation required for that add-split argument.

There is also a concrete obstruction to treating the next standard
cosyzygy of M1 as split with the new common summands Y_W. The inclusion
Z1^(G_l)->Y_W cannot factor through disks. The only possible outgoing
disk maps from Z1 factor through D0(P1), because its last nonzero term
is P1 and Hom(P1,P2)=Hom(P1,P3)=0. But
Hom(D0(P1),Z1)=Hom_A(P1,Omega G)=0 and Hom(D0(P1),W)=0, so(5) gives
Hom(D0(P1),Y_W)=0. Thus the inherited split-equivalence
argument of section2 does not automatically iterate after the coupled
repair.

Any further ordinary construction must handle the explicit F and E
groups in(8), or change the generator again with its actual maps. It
cannot infer compatibility from the preservation of thick categories
or from the homological quotient alone. No finite regular side is
claimed for the full coupled replacement in this note.

## Canonical implications

The new full80-word mirror and its first ordinary cosyzygy replacement have two infinite regular injective dimensions. The45 coupled universal extensions remove one complete Ext degree while retaining precisely two higher degrees. Their full ordinary end algebra and complete mirror tests remain open; full end-ring equivalence does not follow from the exceptional mutation.
