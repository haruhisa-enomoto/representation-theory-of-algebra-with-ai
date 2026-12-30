# Ordinary placement of the whole tilting block with its disk category

Date: 2026-10-10T03:13:20+09:00
Agent: /root/cotilting_construction
Status: proved/agent, not independently audited or owner-checked.
No QPA computation or new data file is used.

## General placement theorem

Let k be a perfect field, A a finite-dimensional k-algebra of finite
global dimension, and B an admissible subcategory of Db(A-mod) with a
tilting generator T. Thus T is perfect, RHom(T,T) is concentrated in
degree zero, and thick(T)=B. Represent T by a bounded projective complex
in degrees -n,...,0, where n>=1. Contractible summands may be removed,
but minimality is not needed for the following assertions.

Let L_n be the radical-square-zero line with n+1 vertices, let
Gamma=A tensor L_n, and let M_T be the ordinary Gamma-module recording
the actual terms and differentials of T. If

    D=direct_sum_(i=0)^(n-1) D_i(A),       H=D direct_sum M_T,

then:

1. H is an ordinary selforthogonal Gamma-module with pd(H)<=n.
2. The exceptional totalization quotient a:Db(Gamma)->Db(A) has kernel
   thick(D), and thick(H)=a^(-1)(B).
3. E=End_Gamma(H)^op has finite global dimension. Removing the disk
   idempotent gives a homological epimorphism
   E -> End_Db(A)(T)^op.
4. Inflating DH to T(Gamma) and taking
   R=End_(T(Gamma))(T(Gamma) direct_sum DH)
   gives an ordinary algebra with both regular injective dimensions
   finite. Its mirror return Q satisfies Q^2=0.

The proof is uniform in n. The disk projective resolution used in(3)
below proves positive Ext equals homotopy-category Hom for degreewise-
projective complexes, and proves pd<=n. Totalization has right adjoint
the terminal stalk and left adjoint the initial stalk shifted by -n;
its kernel consists of the disk category. The quotient triangle proves
the preimage assertion. That preimage is admissible, so over the stated
perfect field it is smooth proper; its ordinary end algebra therefore
has finite global dimension. Maps factoring through disks are exactly
null-homotopic maps. The quotient/right-adjoint argument of section4
proves homologicality with the actual quotient action.

For the final assertion, let L_B be the left projection onto B^perp.
The mirror theorem gives the actual return

    Q=a^R L_B a S_Gamma.

On L_n, the Serre image of the terminal simple projective is the
preceding projective disk. It is killed by a for every n>=1. Hence
a S_Gamma a^R=0 and Q^2=0; the right adjoint is likewise nilpotent,
so both complete regular-side seed tests terminate. The companion
[placed block mirror is nilpotent](2026-10-10-031320-ordinary16994-mirror-has-two-finite-sides.md) supplies the actual two seeds
and their maps in the concrete example; the same derivation applies
with these general symbols.

The perfect-field assumption is a convenient sufficient hypothesis
for the smoothness implication. No arbitrary-field extension of that
argument is silently assumed. The result does not say that H generates
Db(Gamma): if B is proper, thick(H) is proper as well. It is an ordinary
placement and a symmetric finite mirror construction, not a GSC
counterexample or a single-interface realization of the original
nonnilpotent phantom return.

## 1. Explicit source complexes

Use the rational A25, E,F,G and the tilting object

    T=T_E direct_sum T_F direct_sum Z,       Z=G[2],

of the proper admissible block B0=thick(E,F,G), constructed in
`threads/gorenstein-symmetry-counterexample/notes/2026-10-10-023119-ordinary1383-exceptional-block-and-self-return.md`.
Its ordinary endomorphism algebra C has dimension1383 and global dimension2.
Keep the original nonzero phantom P0={}^perp B0 and its projector Pi0.
These are existing constructing inputs; no independent audit is made.

The saved projective resolutions of E,F,G have multiplicities

    E: P3^12 -> P2^10 -> P1^3,
    F: P3^3  -> P2^3  -> P1,
    G: P3    -> P2^2  -> P1.

Their maps and augmentations are in
`data/gorenstein-symmetry-counterexample/liu_shen_phantom_seed_maps.json`.
Using the two actual universal extensions defining T gives a bounded
projective representative with the following total terms:

    degree -4: P3^43;
    degree -3: P2^86 direct_sum P3^18;
    degree -2: P1^43 direct_sum P2^18 direct_sum P3^12;
    degree -1: P1^6 direct_sum P2^10;
    degree  0: P1^3.                                    (1)

The individual summands have projective terms T_F=7G[2]+F[1] and
T_E=5T_F+E, with the actual extension blocks in their differentials.
For T_F the additional blocks are lifts P3^3->P1^7 representing the
seven Ext^2(F,G) classes. For T_E they are lifts P3^12->P1^5
representing the five Ext^1(E,T_F) classes. These are genuine degree-one
blocks in the cone differential; none is discarded. All differential
entries are radical maps between vertex projectives, so the complexes
are minimal. Their total A-module dimensions are31,256,1406, respectively;
the sum in(1) has dimension1693.

## 2. Ordinary complex modules over a finite line

Let L be the ordinary radical-square-zero line

    0 -> 1 -> 2 -> 3 -> 4,

with all paths of length two zero, in the left-module representation
convention. Set Gamma=A tensor_k L. Then dim(Gamma)=25*9=225 and
gl.dim(Gamma)<=6. An ordinary Gamma-module is precisely a length-five
cochain complex of ordinary A-modules with square-zero successive maps.

Place the five terms (1) at vertices0,...,4, preserving their actual
differentials, and call the resulting ordinary module M_T. Its three
direct summands encode T_E,T_F,Z. Let D_i(P) be the disk P --Id--> P
at consecutive vertices i,i+1. For projective A-modules P these are
projective Gamma-modules. Put

    D=direct_sum_(i=0)^3 D_i(A),       H=D direct_sum M_T. (2)

Thus D has12 indecomposable summands and dimension200; H has total
dimension1893. The three summands of M_T are indecomposable: their
minimal complexes have local homotopy endomorphism rings, and the
ideal of null-homotopic endomorphisms is radical for a minimal bounded
projective complex. None is a disk summand.

Here is the precise positive-Ext calculation. For complexes X,Y in
the interval, with X degreewise projective over A,

    Ext^q_Gamma(X,Y)=Hom_K(A)(X,Y[q])       for q>0.       (3)

One direct proof uses the projective surjection whose domain is the sum
of disks D_i(X^i), i<4, and the terminal stalk X^4. Its kernel has terms
X^(i-1) at vertices i>=1 with differential -d_X, and zero at vertex0.
It is the truncated shift of X. The Hom cokernel gives chain maps
modulo chain homotopies, proving q=1. Repeating this explicit resolution
proves(3): all its syzygies remain degreewise projective, and discarded
terms beyond the interval cannot map to Y[q]. In particular pd_Gamma(X)<=4.

Since T has no nonzero-degree self-Hom, (3) gives

    Ext^q_Gamma(M_T,M_T)=0 for q>0.

The same formula gives Ext^q(M_T,D)=0 because disks are contractible;
the Ext groups with D in the first argument vanish by projectivity.
Therefore H is an ordinary selforthogonal module of projective dimension
at most4. Negative derived Hom vanishes because it is an ordinary module.

## 3. The quotient functor and the entire added defect

Let W be the right simple L-module at vertex4. Define

    a=(A tensor W) tensor_Gamma^L - : Db(Gamma)->Db(A).

Its right-projective resolution traverses vertices0,...,4 in degrees
-4,...,0. Consequently a(M_T)=T, with the original degrees(1), and
a kills every disk. Its right adjoint is

    a^R(X)=S_4 tensor X,

where S_4 is the terminal left simple, and a a^R=Id. Its left adjoint is

    a^L(X)=S_0 tensor X[-4],

because RHom_(L^op)(W,L)=S_0[-4]. Both identifications respect the
evaluation maps. The complete kernel is

    ker(a)=thick(D).                                     (4)

Indeed the disk projectives together with the terminal projectives
generate Db(Gamma), and the displayed projective resolution identifies
the Verdier quotient with Db(A). Equivalently, the unit triangle to
a^R a has all its kernel terms in the disks. The ordinary algebra of
the disk category is A tensor the four-vertex radical-square-zero line,
of dimension175 and finite global dimension.

The image of the ordinary H embedding is exactly

    B_Gamma=thick(H)=a^(-1)(B0).                         (5)

For a proof, the counit/unit quotient triangle changes an object Y by
an object of ker(a) when replacing Y by a^R aY. Applying it to M_T
shows a^R(T) belongs to thick(D,M_T). Thus the latter contains a^R(B0)
and every object whose image under a lies in B0. The converse is immediate.

The category(5) is admissible: its complementary orthogonal is the
fully faithful image a^L(P0). Thus it is smooth and proper, and proper
inside Db(Gamma). Since H is selforthogonal, derived Morita theory
identifies B_Gamma with Perf(End_Gamma(H)^op). Smoothness proves this
ordinary endomorphism algebra has finite global dimension.

This is an ordinary placement of the entire block with the added disk
category retained. It does not identify M_T's chain endomorphisms with
C: null-homotopic maps are present until the disk quotient is taken.

## 4. An explicit finite homological epimorphism

Write E_Gamma=End_Gamma(H)^op, and let e select D. Then

    E_Gamma / E_Gamma e E_Gamma = C                       (6)

up to the fixed opposite convention. On the M_T corner, maps factoring
through disks are exactly null-homotopic chain maps, so its quotient
is End_K(T); the disk vertices disappear. Thus(6) is an actual algebra
quotient, not just an equality of Grothendieck groups.

It is a homological epimorphism. One proof keeps track of the quotient
functor q:B_Gamma->B0: it sends the generator H to T, hence sends the
regular E_Gamma module to the regular C module. For its fully faithful
right adjoint q^R, adjunction gives

    Hom(E_Gamma,q^R(C)[n])=Hom(C,C[n]),

zero for n!=0. Thus q^R(C) is the ordinary module C with its action
through(6), and q^R agrees with derived restriction along(6) on the
generator and hence on perfect modules. Its full faithfulness is
precisely the homological-epimorphism condition. The kernel is the
explicit disk category(4), with12 simple classes; no phantom kernel
is being claimed for(6).

## 5. Dimension of the ordinary end algebra

The dimensions in this section follow from the explicit projective terms
and selforthogonality; no End algebra is expanded computationally.
The A-projective dimensions are18,6,1, and dim Hom_A(P_i,A)=1,5,19.
Thus

    dim End(D)=175,
    dim Hom(D,M_T)=43+534+894+168=1639,
    dim Hom(M_T,D)=772+361+56+3=1192.

For the complex in(1), the negative chain-Hom spaces have dimensions

    dim Hom^-1(T,T)=9874, dim Hom^-2(T,T)=1505,
    Hom^-3(T,T)=Hom^-4(T,T)=0.

These use dim Hom_A(P_i,P_j), in source-row order,

    [[1,0,0],[4,1,0],[13,5,1]].

All negative derived Hom groups vanish, so the null-homotopy image in
degree zero has dimension9874-1505=8369. Consequently

    dim End_Gamma(M_T)=1383+8369=9752,
    dim E_Gamma=175+1639+1192+9752=12758.                 (7)

The construction is specified by ordinary modules, their actual chain
maps and ordinary composition. Its15 indecomposable projectives match
the15 indecomposable summands of H. No claim of a derived equivalence
between E_Gamma and Gamma follows from that count: (5) is proper.

## 6. The full phantom return is transported, not yet ordinary-realized

Let j0:P0->Db(A), r0=j0^R, and define j_Gamma=a^L j0.
Its right adjoint is r_Gamma=r0 a, so the right projector is

    Pi_Gamma=a^L Pi0 a.

Serre duality gives S_Gamma a^L=a^R S_A, hence a S_Gamma a^L=S_A.
Therefore the complete return is transported exactly:

    Pi_Gamma S_Gamma Pi_Gamma
      =a^L (Pi0 S_A Pi0) a.                             (8)

The added kernel disks in(4) have not vanished from the ordinary
factorization problem. Formula(8) and the homological epimorphism(6)
do not furnish a single ordinary bimodule factorization of this return
with all dual-regular auxiliary defects killed. The companion mirror
calculation instead proves that the retained disk category makes the
most direct ordinary two-corner return tensor-nilpotent, with both
regular sides finite. It does not preserve the desired nonnilpotent
phantom return. A more coupled single interface remains to be constructed.

## Canonical implications

Claim48 supplies a general ordinary placement theorem for admissible
tilting blocks over a perfect field. The whole exceptional block admits an ordinary selforthogonal placement
with every disk-kernel summand retained and a homological quotient onto
its ordinary1383-dimensional model. This supplies a reusable ordinary
placement method; the complete phantom-return factorization remains open.
