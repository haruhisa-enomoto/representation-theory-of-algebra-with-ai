# Mixed ordinary mutation cycles and finite-rank corrections on a phantom

Date: 2026-10-10T00:01:52+09:00
Agent: /root/adjoint_construction; assembled by /root.
Status: `proved/agent` for the arguments, not independently audited or
owner-checked. Root independently supplied the same extension to finite
split sums in section 5; that extension has joint constructing provenance.
This note gives an ordinary transfer extension, two exclusions, and an
ordinary realization of the tensor-permutation construction. It does not
give a GSC counterexample.

## 1. An arbitrary finite word has explicit ordinary tests

Let B be ordinary finite-dimensional of finite global dimension. A mutation
stage at an ordinary exceptional left module Z has return R_Z[1], where

    R_Z = Cone(Id→Z tensor_k D RHom(-,Z))[-1].

Its ordinary realization is the two-vertex line of claim30, with
O_Z=(B→Z tensor DZ) and T_Z=B tensor W_1. In the paper-left convention
the line arrow alpha satisfies alpha=e_1 alpha e_0; W_1 has right resolution
e_0 C→e_1 C, e_0↦alpha. The auxiliary object J_Z^R(ker A_Z) lies in
thick(Z) and is killed by that mutation stage.

An equivalence stage is an ordinary bimodule L for which L tensor_B^L -
is a derived equivalence. Use the dummy auxiliary algebra E=B, O=L, T=B.
Its auxiliary defect is zero. Both DB (the Serre stage) and a twisted
regular bimodule for an algebra automorphism are allowed.

Take any finite cyclic word of these stages. No semiorthogonality or
distinctness among its exceptional modules is required. Denote the
unshifted stage functors in traversal order by Q_1,...,Q_t and put

    W = Q_t ... Q_1.

For a mutation at position i, set

    Y_i  = Q_t ... Q_(i+1)(Z_i),
    Y'_i = Q_1^R ... Q_(i-1)^R(Z_i).                 (1)

Empty products are identities. The suppressed [1] shifts at mutation
stages change only suspensions, not any mortality statement. The same
ordinary cyclic square-zero construction as claim30 gives an algebra
Lambda_word satisfying exactly

    id((Lambda_word)_(Lambda_word))<infinity
       iff W^a Y_i=0 for every mutation i, at one common a;

    id(_(Lambda_word) Lambda_word)<infinity
       iff (W^R)^b Y'_i=0 for every mutation i, at one common b.    (2)

For the right test the actual stage counit cones generate thick(Z_i) at
the output of stage i. The left test uses the actual unit cones at the
input, again generating thick(Z_i). Transport to the chosen starting
component gives (1). Every intervening partial traversal has bounded
length. The auxiliary object at a mutation-source component lies in
thick(Z_i); it is killed immediately in the forward direction and is
covered by the unit-cone condition in the reverse direction. This proves
(2) without assuming that the full word is a projector.

For c equivalence stages each of dimension dim B, and s mutation stages,

    dim Lambda_word = (4c+6s) dim B + sum_i (dim Z_i)^2,
    number of simples = (2c+3s) number_of_simples(B).               (3)

The formula generalizes by replacing the contribution dim B of O=L by
dim L for a differently sized ordinary tilting bimodule. Construction,
multiplication, and the two-sided auxiliary argument are in the [ordinary stage construction](2026-10-09-233740-ordinary-cyclic-transfer-of-exceptional-projectors.md)
and canonical claim30. Here the exceptional modules may come from unrelated
collections, and equivalence stages may be interspersed arbitrarily.

## 2. A mutation-only word is symmetric

Suppose there are no equivalence stages. Put C=thick(all Z_i). Both W and
W^R preserve C, since each right or left mutation changes an object by
cones on sums of suspensions of its Z_i. Descending induction on the right
mutation triangles shows that the Y_i generate C. Ascending induction on
the left mutation triangles shows that the Y'_i generate C. Thus (2) becomes

    right finite iff W^a C=0,
    left finite iff (W^R)^b C=0.                                  (4)

If W^a C=0 and Y belongs to C, then (W^R)^aY belongs to C and

    Hom(X,(W^R)^aY)=Hom(W^aX,Y)=0

for every X in C and every suspension. Taking X=(W^R)^aY proves it is
zero. The converse is identical. Thus arbitrary finite mutation-only
words satisfy GSC, including mixed collections with nonzero cyclic Ext.

There is a stronger obstruction when C is not admissible. The natural
map W^a→Id has cone in C. If W^a C=0, the preceding paragraph also gives
(W^R)^a C=0, so W^a X belongs to {}^perp C for every X. The triangle
W^aX→X→C_X then identifies W^a as the right projection onto {}^perp C;
it supplies an admissible decomposition with component C. Consequently,

    nonadmissible C implies both dimensions in (4) are infinite.   (5)

One-sided admissibility in this smooth proper setting supplies the other
side by Serre duality. A mixed word must therefore use an equivalence
stage in a substantive way to escape this obstruction.

## 3. A concrete second ordinary collection and a nonsmooth block

Use the rational 25-dimensional Liu–Shen source and ordinary exceptional
triple E,F,G from the cotilting construction note. Let S be its Serre
functor and let N=N_E be the ordinary module with

    S^(-1)E=N[-2],       dim_vector N=(2,5,12),       dim N=19.

This module and the following Ext data are the completed rational source
calculation, not a new independent audit. Its manifest is
`results/gorenstein-symmetry-counterexample/liu-shen-inverse-serre.md`.
Besides the original Ext²(E,F)=k^5, Ext²(E,G)=k^31, Ext²(F,G)=k^7,

    RHom(E,N)=k[-2]^100,
    RHom(F,N)=k[-2]^23,
    RHom(G,N)=k[-2]^4.

Serre duality and S N=E[2] give

    RHom(N,E)=k[-2],       RHom(N,F)=RHom(N,G)=0.                  (6)

All four modules are exceptional individually. Hence the derived
endomorphism algebra of E direct_sum F direct_sum G direct_sum N has
semisimple degree-zero part k^4 and radical only in degree two. Its radical
has the seven arrow multiplicities

    E→F:5, E→G:31, F→G:7,
    E→N:100, F→N:23, G→N:4, N→E:1.

It is formal with radical square zero. In a strictly unital minimal A∞
model, a product on n>=2 radical inputs has degree 2n+2-n=n+2>=4,
where cohomology is zero. Inputs involving an identity vanish for n>2.
This proves formality, rather than just identifying its graded Ext groups.

Let C=thick(E,F,G,N). This category is not smooth and is not admissible
in D^b(B). Indeed its formal endomorphism algebra is K direct_sum V with
K=k^4, |V|=2 and V²=0. In the reduced bar complex for
K tensor_(K⊕V)^L K all differentials are zero, and the terms
V tensor_K ... tensor_K V are nonzero at arbitrarily long lengths because
of the E↔N cycle. Their total degrees are unbounded. Thus the finite
augmentation module K is not perfect: otherwise its derived tensor with
the finite module K would be bounded and finite-dimensional. A smooth
proper dg algebra makes every finite-total-cohomology module perfect, so
this algebra is not smooth. An admissible subcategory of the smooth proper
ambient category would be smooth, giving the contradiction.

Applying (5), the mutation-only word

    W_0=R_G R_F R_E R_N

therefore gives an explicit ordinary algebra of dimension1055 and36 simples
with both regular injective dimensions infinite. This is a useful finite
counit obstruction supplied by the cyclic Ext block. Nonadmissibility
alone does not decide a word with an interspersed Serre stage.

## 4. A substantive mixed word and its first actual image

Put

    Pi=R_G R_F R_E,       P'={}^perp thick(E,F,G),
    j':P'→D,             r'=(j')^R,       Pi=j'r',
    X=r'N,               W=Pi R_N S.

We identify X with its image j'X when writing ambient expressions.
It is nonzero: under the equivalence S:P'→P of the preceding construction,
it becomes jrE[2], the nonzero seed computed by the cotilting strand.
That seed has self-Ext dimensions 1,100,239,140 in degrees0,3,4,5.

The word has one Serre stage and four mutation stages. Formula (3) gives
an ordinary algebra Lambda_mix of dimension1155 and42 simples. The actual
transported tests are

    right finite iff W^a C=0,
    left finite iff (W^R)^b(S^(-1)C)=0,                          (7)

where C is the nonsmooth category in section3. The forward transported
seed from the N stage is precisely X.

The actual mutation triangle gives a useful initial calculation. Since
S N=E[2], RHom(E,N)=k[-2]^100, and Pi E=0,

    W(N)=X[3]^100.                                             (8)

Likewise, for the ordinary modules N_F=S^(-1)F[2] and N_G=S^(-1)G[2],
the same calculation gives W(N_F)=X[3]^23 and W(N_G)=X[3]^4.
The reversed placement is not a new word: Pi S R_N=Pi R_E S=Pi S,
because S R_N=R_E S and Pi R_E=Pi.

Section6 proves all powers of W on X are nonzero, so (8) is not the only
nontermination evidence for this candidate.

## 5. Finite split-rank corrections cannot kill objects in a phantom

Let P be a proper k-linear enhanced triangulated category with a Serre
functor and identically zero Euler pairing. Let A be an exact autoequivalence. Suppose
an exact functor U fits into an actual triangle of functors

    U → A → direct_sum_i X_i tensor_k D RHom(-,B_i),              (9)

with finitely many fixed objects X_i,B_i. Then U is conservative. The same
is true for its right adjoint, if the adjoints involved exist. The map in
(9) can be nonsplit; the asserted split structure is only the displayed
finite sum on the right.

To prove conservativity, suppose UY=0 and set V_i=D RHom(Y,B_i).
Then AY is isomorphic to direct_sum_j X_j tensor V_j, hence

    V_i = direct_sum_j H_ij tensor V_j,
    H_ij = D RHom(A^(-1)X_j,B_i).                              (10)

Every H_ij has Euler characteristic zero. Its finite total cohomology
dimension M_ij is therefore even. Taking total dimensions d_i of V_i in
(10) gives d=M d. A matrix all of whose entries are even has no eigenvalue
1 over Q: det(I-M) is odd and therefore nonzero. Thus d=0 and all V_i=0;
the isomorphism for AY then gives Y=0.

For the right adjoint, properness and the Serre functor express each term
X_i tensor D RHom(-,B_i) as X_i tensor RHom(C_i,-) for a fixed C_i.
Its right adjoint is C_i tensor RHom(X_i,-). Taking right adjoints in (9)
gives a triangle

    direct_sum_i C_i tensor RHom(X_i,-) → A^(-1) → U^R.

If U^R Y=0, substitution produces the same finite system with even total
Hom dimensions, and hence Y=0. This proves the adjoint assertion.

The argument also covers a triangle with the finite split-rank term on
the other side of an equivalence, by shifting or rotating the triangle.
It does not cover a genuinely coupled complex of rank-one functors whose
value has no displayed direct-sum decomposition. Euler characteristic zero
does not force the total dimension of the cohomology of such a coupled
complex to be the sum of the channel dimensions used in (10).

For A=S_P, Serre duality identifies H_ij=RHom(B_i,X_j), the form first used
for the mixed word. The phantom hypothesis K_0(P)=0 implies the required
zero Euler pairing. No numerical census or field-specific calculation is
used in this lemma.

## 6. Both sides of the1155-dimensional word are infinite

Restrict W from section4 to P'. Its actual mutation triangle is

    U → S_(P') → X tensor_k D RHom_((P'))(-,B_0),
    U=r' R_N S j',       B_0=r'S^(-1)N.                        (11)

The coefficient identity uses
RHom_D(S j'Y,N)=RHom_(P')(Y,r'S^(-1)N). The first middle term is
r'S j'=S_(P'). Since P' is equivalent to the nonzero phantom P, its Euler
pairing vanishes. Section5 proves that both U and U^R are conservative.
Therefore

    W^n X != 0 for every n>=0.                                 (12)

The forward transported seed X in (7) proves that the right regular
injective dimension of Lambda_mix is infinite.

For the opposite side write f=r' R_N S, so W=j'f and

    W^R=f^R r',       r'f^R=U^R.

Since U^R is conservative, f^R is conservative too. For n>=1,

    (W^R)^n = f^R (U^R)^(n-1) r',

so its kernel is exactly ker(r')=thick(E,F,G), independently of n.
The backward transported seed category S^(-1)C contains
S^(-1)E=N[-2], whose r'-image is X[-2]!=0. Thus this seed survives every
adjoint power, proving that the left regular injective dimension is also
infinite. This closes the concrete mixed candidate by actual all-power
nonvanishing, not by a bounded resolution computation.

The same method rules out single additional exceptional-mutation
corrections of a Serre equivalence on a phantom whenever their restriction
has the form (11). Finite split sums are covered by section5. A future
word must produce genuinely coupled correction terms or another mechanism.

## 7. Positive ordinary transfer of finite tensor-permutation stages

The following source construction is due to `/root/regular_ext_construction`,
used here without independent audit. Its full argument is in
[2026-10-10-000152-finite-cyclic-phantom-couplings.md](2026-10-10-000152-finite-cyclic-phantom-couplings.md).
On B_N=A25^(tensor N), let Pi_1 be the
phantom projector on the first factor, and let sigma cyclically permute
the N factors. Then F=Pi_1 sigma has actual counit Pi_1→Id, its N-th power
is the product of the N commuting phantom projectors, and both adjunction
defects die after N iterations. The exponent is sharp as established in
that constructing note. This gives arbitrarily long finite transients as
N varies, not unbounded finite lifetimes for one fixed N.

It has an explicit ordinary realization using section1. Conjugate all
factors by S^(-1), which commutes with sigma, so the first-factor projector
is the ordinary-module mutation block R_G R_F R_E. Tensor each of its three
ordinary line stages by A25^(tensor(N-1)). Its coefficient bimodule is

    (Z tensor DZ) tensor A25^(tensor(N-1)),

not (Z tensor A25^(tensor(N-1))) tensor its whole k-dual. Thus this is
the tensor extension of the proven stage, not an assertion that Z tensor
A25^(tensor(N-1)) is exceptional over k. All evaluation and auxiliary
identities tensor through exactly.

Use the ordinary invertible twisted-regular sigma-bimodule as a fourth,
equivalence stage. A full cycle realizes F[3], up to the stated simultaneous
conjugation. Its two ordinary regular tests are exactly those of F, because
the three mutation stages form the ordered first-factor projector block.
The resulting ordinary algebra has

    dimension = 644 * 25^(N-1),
    number of simple modules = 11 * 3^N,

and both regular injective dimensions are finite by the source construction.
This is a positive enlargement with arbitrarily large finite transient
lengths. It does not refute GSC or identify an infinite limit with an
ordinary finite-dimensional algebra.

## Canonical implications

Claim30 now applies to arbitrary finite mutation/equivalence words.
Mutation-only words satisfy GSC. The displayed1055- and1155-dimensional
algebras have both regular dimensions infinite. The finite split-rank
lemma is a reusable boundary for inner-phantom corrections.
