# Source rank obstruction and the eight-cycle finite side

Date: 2026-10-15T03:27:49+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: a source-rank obstruction for ordinary flags, and an all-field
classification of the specified eight-cycle family. No GSC counterexample.

Changing the seven-cycle retention does produce an actual finite regular
side: the single-source eight-cycle algebra below has global dimension
eight for every nondegenerate source line. Both regular dimensions are
therefore eight. Repeating the source instead forces a syzygy summand to
return, for every source subspace and every multiplicity at least two.
The distinction is proved using the actual source maps, not numerical
resolution prefixes.

## 1. A rank bound on a source-derived syzygy

Let S be a finite-dimensional self-injective k-algebra, N a nonzero finite
right S-module, J=I_S(N), and E a finite projective right S-module. Write

    B_flat=[[S,0],[N,k]],
    G=(E,0)⊕(J,k,i),       A=End_(B_flat)(G),
    T=E⊕J/N,              H(Y)=Hom_S(T,Y).

Multiplication in A is ordinary composition; H(Y) is a right A-module
by precomposition. The new idempotent f selects (J,k,i), and ε:A→k is
its scalar augmentation. Decompose the envelope as

    J=⊕_i P_i^(m_i),       m_i≥1,

where the P_i are pairwise nonisomorphic indecomposable projectives.
The new flag summand has local endomorphism ring with residue field k.
Indeed an endomorphism with nonzero new scalar restricts to an
automorphism on N; essentiality then makes its S-component injective
and hence invertible. An endomorphism with zero scalar kills N and is
nilpotent by Fitting decomposition and essentiality. Thus fA is the new
indecomposable projective. The corner fAf need not equal k. Put F_i=H(P_i).

For a finite right S-module Y let

    t=dim_k Hom_A(H(Y),k_ε),       a_i=dim_k Hom_S(P_i,Y).

Then the minimal syzygy satisfies

    Ω_A H(Y) contains ⊕_i F_i^(max{m_i t-a_i,0})
    as a direct summand.                                      (1)

To prove this, a minimal projective cover of H(Y) is induced by a
B_flat-map from (Q,0)⊕(J,k,i)^t to (Y,0), with Q∈add(E). Write
d:Q⊕J^t→Y for its S-component and Z=ker d. The A-module kernel is
H(Z). Indeed a map from (J,k,i) to the B_flat-kernel with nonzero new
scalar would, after inclusion into the cover, have a component to one
new summand that is an automorphism. That would put a projective direct
summand in the kernel of the minimal cover. Every such scalar is
therefore zero, and the map factors through J/N. Maps from old summands
are simply maps to Z. This identifies the whole kernel, with its action.

For each i, the P_i-isotypic part of J^t consists of m_i t maps P_i→Y.
Their k-linear span has dimension at most a_i. A scalar change of basis
of P_i^(m_i t) makes at least m_i t-a_i columns zero when this number
is positive. These changes can be made in all isotypic parts at once.
The resulting copies of P_i split off Z, even with Q present. Applying
H proves (1). These scalar changes are valid without assuming End_S(P_i)=k.
They are used only to split the S-kernel and need not preserve the
individual flag summands in the projective cover.

In particular, if F_i≠0 and H(Y) occurs as a direct summand of Ω_A^d F_i
for some d≥0, then

    m_i t>a_i  ==>  Ω_A^(d+1)F_i contains F_i
               ==> pd((F_i)_A)=∞.                            (2)

The augmentation sequence is

    0→⊕_i F_i^(m_i)→fA→k_ε→0.                               (3)

Thus (2) also forces infinite right augmentation pd. A finite right
augmentation requires m_i t≤a_i at every source-derived summand in
the syzygies of F_i, for each nonzero F_i. No Nakayama-stability or
division-ring assumption on the source endomorphisms is used.

## 2. The eight-cycle family

Fix any field k and q∈k×. Let S have vertices Z/8 and two arrows
x_i,y_i:i→i+1, with relations

    x_i x_(i+1)=0,
    y_i y_(i+1)y_(i+2)=0,
    x_i y_(i+1)+q y_i x_(i+1)=0.

Paths multiply left to right. Put P_i=e_iS. Its normal basis is
1,x,y,xy,y²,xy², with starting index i understood. The functional
that is one on the eight socle paths xy² and zero elsewhere is
Frobenius. The right Nakayama functor takes P_i to P_(i-3).

Take

    E=P_1⊕P_2⊕P_3⊕P_4⊕P_7,       J=P_0^m,
    soc J⊂N⊂rad² J,               dim_k N=2m,

and form A as in Section 1. Equivalently, N is any m-dimensional
subspace of the 2m-dimensional degree-two component, together with
the whole m-dimensional socle. In particular J is its injective
envelope, and fAf=k. Use Q_i=H(P_i)=e_iA, Q_f=fA, T_i for the old
right simples, and F=H(P_0).

The classification is:

- For m≥2, both augmentation projective dimensions and both regular
  injective dimensions are infinite, for EVERY such subspace N.
- For m=1, write N=span{a xy+b y²,xy²}, with (a,b)≠(0,0).
  If b≠0, A has global dimension eight and both regular injective
  dimensions eight. If b=0, both augmentation projective dimensions
  and both regular injective dimensions are infinite.

Every algebra in this family has dimension 21+6m, Cartan determinant
one, and Loewy length four. In the order (1,2,3,4,7,f), its matrix of
Hom dimensions from flag summands to flag summands is

    H_flag =
       [1 0 0 0 2 2m]
       [2 1 0 0 1 2m]
       [2 2 1 0 0  m]
       [1 2 2 1 0  0]
       [0 0 0 1 1  0]
       [0 0 0 0 m  1].                                      (4)

The right Cartan matrix is its transpose. In particular the row lattices
agree. The entry m in the last row follows from the perfect pairing
between degree-one maps P_0^m→P_7 and degree-two vectors in J:
annihilating the chosen m-dimensional subspace imposes m independent
linear conditions on a 2m-dimensional space. All the other entries
follow immediately from the normal basis. Summing (4) gives 21+6m;
its determinant expands to one. Radical maps have positive source
degree, so rad⁴ A=0. The retained chain 1,2,3,4 composes to a nonzero
socle path, giving rad³ A≠0.

## 3. The common initial augmentation resolution

All the following are minimal RIGHT syzygies. The actual source maps
give

    Ω_A³ F ≅ T_4²⊕T_7²,       Ω_A T_4 ≅ T_7.                 (5)

Here are the maps and ranks, including the cubic relation that becomes
visible when P_3 is retained. The cover of F is induced by

    P_1²→P_0,          (x_0,y_0).

The next cover is induced by

    P_2²⊕P_3→P_1²,
    (x_1,0), (y_1,q x_1), (0,y_1 y_2).                        (6)

After applying H, its kernel W has components of dimensions two at 3
and four at 4, and zero at the other retained and new vertices.
Its two top generators at 3 can be taken as

    (x_2,0,0),       (q^(-1)y_2,x_2,0).

Their products span two dimensions at 4. The two additional top
generators at 4 can be taken as

    (0,y_2²,-q³x_3),       (0,0,y_3),

where y_2² denotes y_2 y_3. Thus the cover of W is Q_3²⊕Q_4².
Its kernel has dimensions two at 4 and two at 7. Its component at 4
lies in the positive-degree part of the P_3² source, whereas its
component at 7 is the socle of P_4². The arrow 4→7, of source degree
three, therefore acts by zero on this kernel. It is T_4²⊕T_7²,
proving the first assertion of (5). The second follows directly from
Q_4 having top T_4 and radical T_7.

None of these source kernels has a component at vertex 0. Hence no
new-component Hom space appears, and the calculations hold for every N
in Section 2. Together with (3), they give

    Ω_A⁴ k_ε ≅ T_4^(2m)⊕T_7^(2m).                            (7)

## 4. Every repeated source is excluded

Put Y=rad_S P_7. Then rad_A Q_7=H(Y). The new component of H(Y)
has dimension m, and no old radical map has image in that component:
Hom_S(J/N,P_i)=0 for i=1,2,3,4, while the old component at 7 of
rad Q_7 is zero. Therefore its new top multiplicity is exactly m.
On the other hand

    dim Hom_S(P_0,Y)=2.

The rank bound (1) gives

    Ω_A² T_7 contains F^(m²-2)        when m≥2.                (8)

Combining (5) and (8),

    Ω_A⁵ F contains F^(2(m²-2)).                              (9)

Thus F and k_ε have infinite pd. More precisely, rad Q_7 has new top
m, so (7) and (9) give, for every r≥0,

    dim Ext_A^(5+5r)(k_ε,k_ε)
       ≥ 2m² [2(m²-2)]^r.                                   (10)

This also proves infinite LEFT augmentation pd, since field duality
identifies its self-Ext dimensions with those of the right augmentation.
The argument does not choose graph coordinates on the source subspace.

## 5. The nondegenerate single source has global dimension eight

Assume m=1 and N=span{a xy+b y²,xy²}, with b≠0. The map

    P_0→P_7,            ℓ=a x_7+q b y_7

annihilates N. Its image has dimensions 1,2,1 in successive source
degrees and its kernel is exactly N. Because b≠0, the images of
ℓ x and ℓ y span the degree-two component of P_7. Consequently the
induced map Q_f→rad Q_7 is the minimal cover, giving

    Ω_A² T_7 ≅ H(N).                                        (11)

The cover Q_2→H(N) comes from multiplication by a xy+b y². Its
source kernel has degree-one generator a x-b q^(-2)y. The nonzero
y coefficient makes its two next products independent. At the retained
vertices 3 and 4, the induced module is exactly Q_3, and no other
retained or new component is present. Hence

    0→Q_3→Q_2→H(N)→0,        pd H(N)=1.                      (12)

The module H(N) is not projective, since its top is at 2 and it has
smaller dimension than Q_2. Thus (11)--(12), (5), and (3) yield

    pd T_7=3,     pd T_4=4,     pd F=7,     pd k_ε=8.          (13)

The radicals of Q_3,Q_2,Q_1 have composition factors respectively
among {T_4}, {T_3,T_4}, and {T_2,T_3,T_4}. Successive short exact
sequences give pd T_3≤5, pd T_2≤6 and pd T_1≤7. All simple modules
therefore have pd at most eight, while (13) attains eight. This proves
gl.dim A=8. For a finite-dimensional algebra of finite global dimension,
both regular injective dimensions equal the global dimension, so they
are both eight. In particular the two sides cannot separate here.

## 6. The remaining single source also has two infinite sides

Assume m=1 and b=0; scale a to one, so N=xy S. The cover of
rad Q_7 is induced by

    d:P_0⊕P_1→P_7,          d=(x_7,y_7 y_0).

The P_0 term is the new flag summand and the P_1 term supplies the
missing y² component. It is minimal, and Section 1 identifies
Ω_A² T_7 with H(Y), Y=ker d. Its old components at 1,2,3,4 have
dimensions 1,3,3,1. A minimal cover is induced by P_1⊕P_2² with
columns

    (x_0,0),       (y_0²,-q²x_1),       (0,y_1).               (14)

The module W=Ω_A H(Y) has dimensions 1,3,4 at 2,3,4. Its source
kernel has a degree-two top generator (x_1,0,0), whose products span
one dimension at 3. Two further top generators at 3 are

    (-q^(-2)y_1²,x_2,0),       (0,y_2,-q³x_2).

Their products, together with those of the first generator, span only
three of W's four dimensions at 4. The missing generator can be
taken as (0,0,y_2²). Thus W has minimal cover

    Q_2⊕Q_3²⊕Q_4.

Its kernel has a one-dimensional component at 7, the socle of the
Q_4 summand. Minimality makes the kernel component at 4 have zero
coordinate in the top of that Q_4 summand. All the other source
coordinates at 4 have positive degree and are killed by the degree-three
map from 4 to 7. There are no other supported vertices mapping into or
out of this component. It therefore splits off as T_7. We have proved

    Ω_A⁴ T_7 contains T_7.                                  (15)

Since rad Q_7 has new top one, (7) and (15) imply
Ext_A^(5+4r)(k_ε,k_ε)≠0 for every r≥0. Both augmentation dimensions
are infinite in this case as well.

## 7. Detecting both regular infinities

In either infinite case, Nak_S(P_2)=P_7 is retained and
dim Hom_S(P_2,N)=m. Projective Nakayama duality identifies the right
injective I_2 with Hom_S(E⊕J,P_7), with its actual flag action. Taking
the quotient by the maps annihilating N gives the exact sequence

    0→Q_7→I_2→k_ε^m→0.                                    (16)

Surjectivity follows because P_7 is injective and
dim Hom_S(N,P_7)=m. Infinite right augmentation pd makes I_2
nonperfect, so id(_A A)=∞. Dualizing (16) gives

    0→{}_εk^m→D I_2→D Q_7→0.

Here D I_2 is left projective and D Q_7 is left injective. Infinite
left augmentation pd makes D Q_7 nonperfect, so id(A_A)=∞.
This completes the all-field classification in Section 2.

## 8. Discovery diagnostics and the next construction

Disposable QPA 0.2.1 probes over Q, with q=2, suggested the finite
single-source case and checked the retained-support dimensions. The
written arguments above are the evidence for the all-field statements;
no computational certificate is used by the theorem.

The scratch directory is
.research-scratch/gorenstein-symmetry-counterexample/2026-10-15-frobenius-unitizers/.
The existing proper_radical_flag.py produced the eight-cycle line-1
bound-10 diagnostic: all right simples terminated, with dimensions
7,6,5,4,3,8, and both regular dimensions were eight. The line-0
bound-12 diagnostic did not terminate; (15)--(16), rather than that
prefix, prove its infinities. Earlier changed seven-cycle retentions
were also probed, but their unresolved prefixes are not promoted here.
No data/ output was produced.

A separate disposable coupled_envelope_flag.py now constructs a source
with envelope P_0⊕P_1, generated inside it by

    (t xy+b y²,x),       (0,y),       (b,t)≠(0,0).

It contains both socles and has dimension six; its new flag corner is
k. This changes the source types and couplings rather than repeating P_0.
The bound-four probes with retained support {2,3,6,7}, at (b,t)=(1,1)
and (0,1), and support {4,5,6,7}, at (1,1), establish no finite regular
side. Extending the first case to bound ten also establishes neither
regular side finite. They remain disposable diagnostics, not infinity proofs or
canonical candidates. Their Hom matrices show which retained supports
pass the integral Cartan test. No general exclusion of these coupled
envelopes is proved here.

## Canonical implications

The repeated-source rank test (1)--(2) applies before computing long
resolutions and supplies a new necessary inequality for finite
augmentation. The specified eight-cycle family is now fully decided:
its single nondegenerate source gives two finite regular dimensions,
while every repeated source and the degenerate single source give two
infinite ones. Varying its multiplicity or degree-two subspace cannot
produce GSC asymmetry. A continuation must alter the source types,
the actual source maps, or another part of the construction.
