# Finite relation stabilization clears the retained Tor comparison

Date: 2026-10-10T09:29:27+09:00
Agent: /root/abels_tor.
Status: proved/agent; not independently audited or owner-checked.
Scope: a CHANGED finite encoder and a specified enhanced return. This is not
an eventual counit theorem on the finite host and not a GSC counterexample.


## 1. Inherited inputs and precise new conclusion

Use the Abels source R=QG, psi, H=R_psi tensor_R -, and G=Res_psi
of canonical claims73 and76. The source identities, exactness, and
projectivity on the individual sides are inherited from the constructing
agents, not independently rechecked here. Also inherit the finite diagram
rectification/denominator-clearing construction used in claim76.

The predecessor /root/adjoint_construction's scratch note
[Tor-two note](2026-10-10-091647-abels-tor-two-tail-and-counit-discriminator.md) isolates

    C=V tensor_B^L U,
    H^0(C)=R, H^-1(C)=0, H^-2(C)=T,
    sigma:H C G -> C.

Its result that H^a T is nonzero and nonperfect for every a remains intact.
The present construction does not kill T. It changes the finite presentation
by finitely many redundant relation cells, and changes the actual relation
homotopies of the return, so that its enlarged Tor tail is transported
isomorphically.

NEW CONCLUSION. There is a finite three-level ordinary encoder B' for the
same R, and a perfect finite return Q' with L'Q'=HL', for which the actual
localized counit comparison

    sigma': H C' G -> C',       C'=L'J',

is a quasi-isomorphism already at exponent zero. Thus the necessary retained
Tor test from claim76 can be met after a finite change of encoder and
coherent return. The full finite-host counit and terminal compact remainders
are NOT decided by this construction.

The enlarged C' can be chosen, in a finite free diagonal model, to be

    C' = C direct_sum (R tensor_Q R)^N[2]

for some finite integer N. No numerical bound for N is needed.

## 2. The finite derived-presentation model

Start with a finite ordinary algebra presentation

    R = Q<x_1,...,x_n>/(r_1,...,r_m).

Choose a presentation with linearly independent relation cells after the
finite quadraticization below. The [explicit Abels presentation](2026-10-10-092927-abels-primary-presentation-and-natural-filling.md) is also available; the construction needs only the inherited finite-presentation input. Let

    A = Q<x_1,...,x_n,rho_1,...,rho_m>,
    |x_i|=0, |rho_j|=-1,
    d x_i=0, d rho_j=r_j.

This is a finite semi-free dg algebra, with H^0(A)=R. It is NOT asserted
quasi-isomorphic to R. The negative homology is retained.

Here is its connection with the ordinary three-level encoder. A quadratic
presentation gives the arrows u_0,x_i^0:0->1 and u_1,x_i^1:1->2, relations

    x_i^1 u_0-u_1 x_i^0,
    homogeneous quadraticized r_j.

A cofibrant dg-category resolution of this ordinary algebra is obtained by
adding one degree-minus-one arrow from0 to2 for each independent quadratic
relation, with differential that relation. This is a resolution for an
elementary reason: no nonidentity arrow can compose before or after one of
these degree-minus-one arrows, and the relation differentials are linearly
independent. There is no further negative homology to resolve.

Derived inversion of u_0,u_1 identifies the three objects. Its degree-zero
arrow generators become x_i^0,x_i^1, and the commutation relation cells have
differential x_i^1-x_i^0. Cancel these pairs, leaving the x_i and the source
relation cells. Auxiliary generators introduced for quadraticization also
cancel with their defining relation cells. The resulting one-object dg
algebra is A. This describes the enhanced quotient, retaining all negative
homology, rather than replacing it by H^0(A).

For a completely independent quadraticized list one may use separate fresh
prefix variables for each source word: each multiplication-definition
relation has its own quadratic monomial and each terminal word relation
has its own final prefix variable. The Abels word relators and the inverse
relations are distinct. The extra cells of Section6 likewise use independent
quadratic relations. Thus no zero or duplicate linear relation is silently
counted as a cell of an ordinary algebra.

The ordinary module J(Y) for an R-module Y is right orthogonal to the two
unit-arrow cones, since those arrows act invertibly. Hence localization
identifies its derived Hom complexes with those computed using A->R.
Equivalently, derived localization is a homological epimorphism. Under this
identification the actual finite-encoder factor is

    C = R tensor_A^L R.

This is the SAME retained factor; its augmentation is not assumed invertible.

## 3. The diagonal complex and the relation-cycle edge isomorphism

For a tensor dg algebra A=T(V), the universal derivation gives the diagonal
resolution with graded terms A tensor A and A tensor V tensor A[1].
The latter is finite semi-free here: differentiation of d(rho_j)=r_j(x)
uses only the x generators. After extension on both sides to R, it gives

    C_2=(R^e)^m -> C_1=(R^e)^n -> C_0=R^e -> R ->0,       (1)

where R^e=R tensor_Q R^op. The C_1 differential is x_i tensor1-1 tensor x_i;
the C_2 differential is the noncommutative derivative of r_j. Homological
indices0,1,2 in this section correspond to cohomological degrees0,-1,-2.
This complex is exact at C_0 and C_1. Its only possible additional homology
is T=ker(C_2->C_1).

There is a canonical isomorphism

    H^-1(A) -> T,                                       (2)

which sends a closed relation word sum f_j rho_j g_j to its linearized
coefficient vector (sum bar(f_j) tensor bar(g_j))_j. Bars denote images in R.
One way to see both surjectivity and injectivity is to use the truncation
triangle tau_{<=-1}A -> A -> R, tensor on the left by R over A, and take its
first negative cohomology. Connectivity gives

    H^-1(R tensor_A^L tau_{<=-1}A)=H^-1(A)

as R-bimodules; the long exact sequence gives H^-2(R tensor_A^L R)=H^-1(A).
Using the universal-derivation resolution identifies this edge map with the
coefficient vector just displayed. In particular, every top cycle of(1)
can be represented by an ACTUAL closed degree-minus-one word in A, not just
by a putative relation identity after ordinary localization.

Every algebra endomorphism psi of R has a dg lift f:A->A: choose degree-zero
words f(x_i) representing psi(x_i), and choose f(rho_j) with differential
r_j(f(x)). Such fillings exist because the latter expressions vanish in
H^0(A). Once the x images are fixed, arbitrary closed degree-minus-one words
can be added independently to the f(rho_j).

Under the finite diagram construction these are exactly the choices of
relation homotopies for the enhanced return. Its actual sigma is the map on
R tensor_A^L R induced by f on the middle bar variables. On model(1), its
map on C_1 is the derivative of f(x); its map on C_2 is the linearized
relation filling f(rho). Changing a filling by a closed word changes just
its top column by the corresponding cycle in(2).

## 4. Finite stable comparison of partial free resolutions

The elementary lemma needed here is the following.

LEMMA. Let P and Q be complexes of finite free S-modules in homological
degrees0,...,n, augmented to the same module M and exact below degree n.
Suppose P_i and Q_i have the same finite ranks for every i. Given a chain
comparison f:P->Q inducing Id_M, there are a finite N and a chain-homotopy
equivalence

    g:P direct_sum S^N[n] -> Q direct_sum S^N[n]

whose components in degrees less than n agree with f.

PROOF. Align the augmented degree-zero surjections first. For surjections
p:P_0->M and q:Q_0->M, choose lifts f_0:P_0->Q_0 and h_0:Q_0->P_0. The matrix

    ( x,y ) |-> ( f_0 x + (1-f_0 h_0)y, x-h_0 y )

is invertible from P_0 direct_sum Q_0 to Q_0 direct_sum P_0; its inverse sends
(u,v) to (v+h_0(u-f_0 v),u-f_0 v). It carries the augmentation (p,0) to(q,0).
When n>0, implement the extra summands by adjoining contractible disks in
degrees1,0. The two augmented kernels are now identified.

Repeat on the degree-one surjections to that common kernel, adjoining disks
in degrees2,1. Continue inductively. At degree n, apply the same elementary
matrix construction to the two final surjections onto the common kernel in
degree n-1. Now the extra top summands have zero boundary: they are free
spheres in degree n. All earlier additions were disks.

The symmetric construction and equality of the original ranks imply equal
ranks N for the two final sphere summands. The resulting stabilized complexes
are chain-isomorphic after adding disks, hence chain-homotopy equivalent
after removing those disks. They still augment by Id_M.

Any two comparisons inducing Id_M are chain-homotopic through degrees less
than n: lift each difference successively through the next differential,
using projectivity and exactness below n. Apply that homotopy to the entire
map g. This makes its components below n equal the prescribed f, while
preserving its chain-homotopy-equivalence property. No claim of uniqueness
or null homotopy in degree n is used. This proves the lemma.

All lifts in this proof concern finitely many maps out of finite free modules.
The top kernels need not be finitely generated or perfect.

## 5. Application to the actual retained counit

Regard C as the S=R^e complex(1). Exactness of H and G and the ACTUAL source
counit HG->Id identify H C G as another augmented partial free resolution
of the SAME diagonal R. Its terms have the SAME ranks as those of C:

    R_psi tensor_R (R tensor_Q R) tensor_R {}_psi R
        = R tensor_Q R

with the regular two outer actions. The original comparison sigma lifts the
identity of the diagonal augmentation, by the composite-adjunction identity
from claim76. Thus the lemma with n=2 applies to

    P=H C G, Q=C, f=sigma.

It supplies a finite N and a chain-homotopy equivalence

    g: H(C direct_sum (R^e)^N[2])G
         -> C direct_sum (R^e)^N[2],                   (3)

agreeing with sigma in degrees0 and1. The difference between its old top
columns and those of sigma consists of cycles in the enlarged top kernel.
Its new columns are also top cycles, since the new source spheres have zero
differential.

Enlarge A to A'=A<z_1,...,z_N>, with |z_l|=-1 and d z_l=0, and keep its
augmentation to R. Then

    R tensor_(A')^L R = C direct_sum (R^e)^N[2].         (4)

The edge isomorphism(2) applies to A' too. Choose closed degree-minus-one
representatives of each of the finitely many correction columns of(3).
Define f':A'->A' by keeping f'(x_i)=f(x_i), adding these representatives to
the old f(rho_j), and using the representatives of the new columns as the
images of the z_l. This is a dg algebra homomorphism: the corrections and
new images are CLOSED. It induces psi on H^0(A')=R.

By the explicit linearization description in Section3, the ACTUAL bar/counit
map associated with f' is exactly g on model(4). It is therefore a
quasi-isomorphism. This supplies the stated sigma', not merely an isomorphism
between two abstract Tor modules.

## 6. Realizing the closed cells by a finite ordinary encoder

A closed degree-minus-one generator does not need to be represented by a
zero relation in the ordinary encoder. For each z_l adjoin a fresh ordinary
algebra generator y_l and the two redundant relations

    y_l=0,       y_l^2=0.

The ordinary algebra is still R. Its derived presentation has generators
eta_l,nu_l in degree-minus-one with d eta_l=y_l and d nu_l=y_l^2. The element

    nu_l-eta_l y_l

is closed. Cancel the contractible pair (eta_l,y_l). The resulting derived
presentation is precisely the old A with one free closed degree-minus-one
generator. Both relations have independent nonzero homogenizations in the
three-level encoder; none is being counted twice as a linear relation.

Use these finitely many added generators and relations, and perform finite
quadraticization for all remaining words. The resulting B' is ordinary,
finite-dimensional, and directed on three levels, hence of global dimension
at most2. Apply the established finite diagram rectification and denominator
clearing to the dg lift f'. This gives an actual bounded perfect B'-endokernel
Q' with the same one-sided evaluation identity L'Q'=HL'. Its right-adjoint
mate is the actual J'G, and its localized counit is the map of Section5.

This passage retains the prescribed higher relation data. Merely choosing
new roofs for the old return would not effect these corrections.

## 7. What this does and does not settle

The complete retained Tor comparison can be made invertible after a finite
change of the Abels encoder and its enhanced return. Nonsmoothness still
forces the enlarged Tor tail and every reset iterate of it to be nonperfect.
They are transported, not removed.

The argument is existential but finite at every step, within the owner's
unrestricted finite-construction permission. It provides no claim that the
original unspecified relation homotopies already satisfy the test, and no
claim that the new finite return has an eventual counit on all of Perf(B').
The residual finite-host defects killed by L', and the terminal witness
remainders, still require a separate construction or obstruction. Tensoring
with the phantom projector does not by itself decide them.

No module computation, QPA call, canonical edit, Git operation, or data/
output was used. The primary-source reading produced only reference extraction/rendering derivatives listed in the [presentation note](2026-10-10-092927-abels-primary-presentation-and-natural-filling.md).

## Canonical implications

Claim76 now permits a changed finite encoder and actual relation homotopies with invertible retained Tor comparison. This necessary test does not establish the full finite-host counit or mortality.
