# Vertex detection and all ordinary ideal returns on the rational phantom

Date: 2026-10-10T06:50:47+09:00
Agent: /root; constructing proof by /root/adjoint_construction
Constructing agent: `/root/adjoint_construction`.
Status: `proved/agent`; not independently audited or owner-checked.
No new computation. The ordinary bridge application uses the
constructing-agent bridge and complete-seed interface supplied by
`/root/cotilting_construction`, without independently auditing them.
Their stable scratch locators in the neighboring `cotilting/` directory
of this session are
`2026-10-10-063836-ordinary-bimodule-shortcut-and-complete-return-tests.md` and
`shortcut-kernel-forward-seeds-and-radical-ideal-survivor.md`.

## 1. Inputs, conventions, and scope

Let A be the ordinary rational25-dimensional Liu–Shen algebra. Use left
modules and paper-left path multiplication: its vertices are1,2,3, its
four arrows a_i:1→2 satisfy a_i=e2 a_i e1, and its five arrows b_j:2→3
satisfy b_j=e3 b_j e2. All seven relations are quadratic from1 to3.
In particular, the full convex subcategories on1,2 and2,3 are ordinary
four- and five-arrow Kronecker algebras, respectively.

Write B0=thick(E,F,G) and P=B0^perp, with inclusion j and adjoints

    l ⊣ j ⊣ r.

The existing source result gives K0(P)=0. The ordinary exceptional
modules E,F,G have dimension vectors

    E=(3,2,1), F=(1,1,1), G=(1,2,4).

Their formal minimal enhanced endomorphism category is

    H=R⊕J, R=k³, J²=0, |J|=2,

with forward arrow multiplicities5,31,7. These source inputs are recorded
in `cotilting/phantom-projector-and-filtration.md` in the
`2026-10-09-reset-realization` scratch session and in the canonical
phantom-projector evidence. The already established exact Serre
concentrations are

    S_A E=M_E[2], S_A F=M_F[2], S_A G=M_G[2],
    dim M_E=(119,50,12), dim M_F=(28,12,3), dim M_G=(6,3,1).

These are inherited computational inputs, not new computations or an
audit of their proof. Their exact construction and certificate are in
`2026-10-09-phantom-return/cotilting/higher-serre-return.md` and its
`higher_serre_modules.json`.

For an ordinary two-sided ideal I⊆rad A, the functor studied here is

    U_I=l (I⊗_A^L−) j : P→P.                              (1)

Its actual compact right adjoint is

    U_I^R=r RHom_A(I,−) j.                                (2)

All these enhanced functors have compact kernels because A is a finite
dimensional algebra of finite global dimension. In the new ordinary
bridge the parameter is F=D_k I, so D_k F=I and the return is U_I[4].
The shift does not change kernels or mortal-object filtrations.

The main conclusion is: if both e2 I e1 and e3 I e2 are nonzero, then
both(1) and(2) are conservative. If either arrow component is absent,
(1) factors through Perf(k). These are statements about actual functors,
not their Euler matrices.

## 2. A pure-fiber detection lemma

Let H=R⊕J be the formal dg category above. Suppose an enhanced exact
functor v:Perf(H)→Perf(k) has nonzero values on all three representables,
each concentrated in the same cohomological degree. Then v is
conservative.

Indeed represent v by the corresponding right A-infinity H-module and
pass to its minimal model. Its underlying graded fibers are concentrated
in one common degree. A minimal module operation with n≥1 radical
inputs has degree1−n. Since each radical input has degree2, such an
operation would raise the module degree by n+1>0, so it vanishes. Strict
unitality deals with identity inputs. The minimal module is therefore
a shifted direct sum of the three augmentation simples, each with
positive multiplicity. This is a statement about the enhanced module,
not just vanishing of the degree-two maps on its cohomology.

Consequently v(X)=0 implies R⊗_H^L X=0. As a right H-module, J is a
finite sum of shifted augmentation simples, because J²=0. The triangle
J→H→R shows H∈thick(R) as right modules. Tensoring that finite
construction with X gives X=H⊗_H^L X=0.

Apply the lemma to each vertex restriction e_v on B0. Its three fibers
are e_v E,e_v F,e_v G, all nonzero in degree0. Hence

    e_v|B0 is conservative, for v=1,2,3.                   (3)

Apply it again to e_v S_A|B0, using the inherited M_E,M_F,M_G above.
These three fibers are again sincere and concentrated in a common
degree. Thus

    e_v|S_A B0 is conservative, for v=1,2,3.               (4)

Since ker l=B0 and ker r=S_A B0, we obtain in particular

    l is conservative on objects supported at2,3;
    r is conservative on objects supported at1,2.          (5)

For example lS1≠0: S1 is nonzero and misses vertex2, so(3) excludes
S1∈B0. No inverse-Serre calculation is needed for this consequence.

## 3. Source and sink restrictions detect every phantom object

Both e1j and e3j are conservative on P.

For e1, suppose e1jX=0. The full derived subcategory supported at2,3
is the convex Kronecker subcategory, so jX splits as the direct sum of
its ordinary cohomology modules with shifts. Each of those summands
belongs to the thick, idempotent-complete category P. But a nonzero
ordinary module has a nonzero ambient K0 class, whereas every P-object
has zero ambient class because K0(P)=0. Thus all the cohomology vanishes.
The proof for e3 is identical on the convex subcategory1,2.

The hereditary splitting is essential here. This argument does not
assert that an arbitrary zero-class complex is zero.

Root supplied the following further construction argument. The middle
restriction e2j is conservative as well. If e2jX=0, ordinary truncations
put jX in thick(S1,S3). Its only nonidentity derived maps are
Ext²(S1,S3)=k^7. Shifting one generator identifies this enhanced
two-object category with the derived category of the ordinary
seven-arrow Kronecker algebra. Every nonzero object consequently has a
shifted indecomposable hereditary-module summand whose class is nonzero
in the free group on the shifted generators. The ambient classes
[S1],[S3] are independent, so that summand still has nonzero ambient
class. It cannot belong to P. Hence e2j is conservative. This additional
root lemma is not needed for the radical-ideal proof but gives detection
at all three vertices for subsequent ordinary bimodule constructions.

## 4. Actual forward and reverse ideal calculations

Put p=dim_k(e2 I e1), q=dim_k(e3 I e2). Since I is contained in the
radical, e1 I=0 and I e3=0.

If p>0, the only right support of e2 I is vertex1. As a right module,

    e2 I≅(e1 A)^p,

and e1 A=k e1 is right-projective. Hence for every X∈P,

    e2(I⊗_A^L jX)≅(e1 jX)^p.                            (6)

The tensor in(6) is supported at2,3. For X≠0, section3 makes(6)
nonzero, and(5) then makes its l-image nonzero. Therefore

    p>0 ⇒ U_I is conservative.                            (7)

Dually, if q>0, the left module I e2 has only vertex3 support and

    I e2≅(A e3)^q=S3^q.

This is left-projective. The actual vertex of the Hom right adjoint is

    e2 RHom_A(I,jX)=RHom_A(I e2,jX)≅(e3 jX)^q.            (8)

The whole Hom object is supported at1,2 because I e3=0. Section3 and
the r statement in(5) now prove

    q>0 ⇒ U_I^R is conservative.                          (9)

In particular, if p,q>0 both adjoints have zero kernel at every positive
power. This includes I=rad A and any mixed radical ideal with a nonzero
component in each of the two arrow spaces. No choice of the quadratic
path subspace or its relations changes the detector calculations(6),(8).

## 5. The one-channel branches

If p=0, I has only left/output vertex3 support, so there is an actual
bimodule factorization

    I=S3⊗_k(e3 I).

If q=0, I has only right/input vertex1 support, so

    I=(I e1)⊗_k(e1 A).

Both give factorizations of U_I through Perf(k). This includes rad²A
and also the single-arrow-direction ideals; it is stronger than only
noting the output support of rad²A.

For clarity, a factorization U=b a through Perf(k) gives the scalar
coefficient Omega=a b(k). If Omega=0 then U²=0 and (U^R)²=0.
If Omega≠0, tensoring by any positive power of this finite nonzero
k-complex is conservative. The kernel filtrations of U and U^R
therefore stabilize at their first powers. This uses the actual
factorization and its adjunction, not a numerical rank-one argument.

The existing complete bounded-factor-transfer lemma can consequently
be applied whenever the whole ordinary construction has the specified
return U_I. It retains the complete ordinary unit/counit seeds; it does
not identify them with the intrinsic tests of U_I by assumption.

## 6. Exact scope in the six-vertex bridge

The constructing bridge input places F=D_k I on d0→i and gives the
return U_I[4]. Its evaluation defect

    C_F=Cone(F⊗_A^L D_k F→DA)

must remain in the full forward seed. Conservativity in(7) alone says
that a nonzero projected seed cannot die. It does not prove that the
seed is nonzero, nor does it decide either ordinary regular dimension
without the complete seed formula.

The separate calculation by `/root/cotilting_construction` has supplied
the following additional input, with its own proof being recorded:
for the OTHER evaluation

    eta:D_k F⊗_A^L F→DA,
    Ctilde=Cone(eta),

the full projected forward seed category contains

    l(Ctilde⊗_A^L DA).

For radical I, F⊗_A^L A e1=D_k(e1 I)=0, hence

    Ctilde⊗_A^L A e1=DA e1=S1.

Section2 gives lS1≠0. Since DA generates Perf(A), the displayed
compulsory seed cannot be zero. Combined with(7), this proves an
infinite RIGHT regular dimension when p>0, conditional on that
complete-seed calculation. Its provenance is separate from the
vertex-detection proof here.

For p,q>0, both return kernel filtrations are already trivial by(7),(9).
For either one-channel branch both are uniformly bounded by section5.
Thus the previously established whole-construction factor transfer,
once the bridge's exact factorization is recorded, makes its two
complete regular tests equivalent. This is the appropriate extra
ingredient for a GSC conclusion; forward conservativity alone is not.

The preceding sections concern radical ideals. The following constructing
continuation extends the return classification to every two-sided ideal,
using the additional ratio mechanism proposed by `/root`.

## 7. Positive vertex ratios on the exceptional block

Section2 gives more than separate vertex conservativity. For any Y∈B0,
choose its enhanced H-model Z and put

    V_T=(augmentation simple at T)⊗_H^L Z, T=E,F,G.

These are finite k-complexes. The same three complexes occur in all
vertex fibers, because each vertex module is the corresponding weighted
semisimple augmentation module. Thus

    e1Y≅V_E^3⊕V_F⊕V_G,
    e2Y≅V_E^2⊕V_F⊕V_G^2,
    e3Y≅V_E⊕V_F⊕V_G^4.                                  (10)

Suppose e2Y≅(e1Y)^4. Take total cohomology dimensions
d_T=dim_k H*(V_T). Equation(10) implies

    10 d_E+3 d_F+2 d_G=0.

Each d_T is nonnegative. Hence all V_T vanish, and section2 gives Y=0.
This argument uses an isomorphism of actual finite vertex complexes;
it does not replace their unsigned dimensions by Euler characteristics.

Likewise, for Y'∈S_A B0, the three common augmentation complexes W_T,
with the harmless common shift from S_A T=M_T[2], give vertex
multiplicities

    e2Y': (50,12,3),       e3Y': (12,3,1).

If e2Y'≅(e3Y')^5, total dimensions again yield

    10 dim H*(W_E)+3 dim H*(W_F)+2 dim H*(W_G)=0.

Therefore

    Y∈B0 and e2Y≅(e1Y)^4 ⇒ Y=0;
    Y'∈S_A B0 and e2Y'≅(e3Y')^5 ⇒ Y'=0.                 (11)

The use of common augmentation complexes is essential: sincerity alone
would not justify either ratio exclusion.

## 8. Every nonradical ideal has two conservative adjoints

For an arbitrary ideal I, if its image in A/rad A contains the i-th
simple diagonal factor, then e_i I e_i≠0. Since e_i A e_i=k e_i,
this forces e_i∈I itself. Thus the following classification does not
assume that I is homogeneous or generated by selected arrows.

First suppose I contains e1 but neither e2 nor e3. Its actual right
rows satisfy

    e1 I=e1 A,
    e2 I=(e1 A)^4,

where the four a-arrows give the second isomorphism. These are
right-projective modules. For Y=I⊗_A^L jX, therefore,

    e1Y=e1jX,       e2Y=(e1jX)^4.                         (12)

If U_I X=0, then Y∈B0. Equations(11),(12) force Y=0 and then
e1jX=0, hence X=0. So U_I is conservative.

For its right adjoint put Z=RHom_A(I,jX). Since e3∉I, I e3=0,
so Z is supported at1,2. Since e1∈I, I e1=A e1, and the actual
first vertex is

    e1Z=RHom_A(A e1,jX)=e1jX.                             (13)

If U_I^R X=rZ=0, section2 gives Z=0, and section3 gives X=0.
Thus U_I^R is also conservative.

Now suppose I contains e3 but neither e1 nor e2. Then e1 I=0,
so I⊗_A^L jX is supported at2,3; and e3 I=e3 A gives its third
vertex e3jX. Sections2–3 show that U_I is conservative.

For Z=RHom_A(I,jX), the actual left columns are

    I e2=(A e3)^5,       I e3=A e3.

They are left-projective, so

    e2Z=(e3jX)^5,       e3Z=e3jX.                         (14)

If rZ=0, then Z∈S_A B0. The second implication of(11) forces Z=0;
then section3 gives X=0. This proves reverse conservativity too.

Every remaining nonempty idempotent pattern either contains e2 or
contains both endpoints e1,e3. In either case I contains all the
a- and b-arrows and hence all of rad A. Therefore A/I is semisimple,
including the zero quotient if I=A.

For completeness the actual triangle in that case is

    U_I → Id_P → ⊕_{i in J} lS_i⊗_k D RHom_P(−,rS_i),     (15)

where J is the set of surviving quotient vertices. It comes by tensoring
the short exact bimodule sequence I→A→A/I with j and applying l;
the ordinary semisimple bimodule is
A/I=⊕_{i in J} S_i⊗_k D S_i. The tensor-duality identification supplies
the displayed map, not an unspecified split-rank correction.

The established split-rank lemma makes the first functor in(15) and
its right adjoint conservative. One can see its kernel argument directly.
If X were killed, then X is isomorphic to the displayed finite sum.
Write d_i=dim H*(D RHom(X,rS_i)). Substitution gives d=M d, where
every entry of M is the total dimension of a Hom complex between
phantom objects. Such an entry is even because the Euler pairing on P
vanishes. Thus det(Id−M) is odd and in particular nonzero, forcing d=0
and X=0. Applying the same argument to the adjoint finite-rank functor
gives the reverse statement. If J is empty, (15) simply says U_I=Id.

Consequently every ideal I not contained in rad A has both U_I and
U_I^R conservative. Together with sections4–5, every two-sided ideal
has uniformly bounded mortal-object filtrations on both sides; the
nonradical ideals have no nonzero mortal object at all.

## 9. Full ordinary scope and the two infinite-side corollary

This section assembles constructing inputs from three agents; it is not
an independent audit. The six-vertex bridge and its complete seed
formula are `/root/cotilting_construction`'s input. The vertex and ratio
proofs are the present continuation, with the ratio design and case
classification proposed by `/root`. The complete bounded-transfer
criterion is the existing campaign theorem.

The bridge has a fixed nonzero reverse seed category

    r S_A^(-1)(B0),

as recorded in sections4–5 of
`../cotilting/2026-10-10-063836-ordinary-bimodule-shortcut-and-complete-return-tests.md`.
For every nonradical ideal the
reverse return is conservative by section8, so this seed survives and
the LEFT regular dimension is infinite. The bounded-transfer theorem
makes the two complete ordinary tests equivalent, so the RIGHT regular
dimension is infinite as well.

For a nonzero radical ideal with p>0, section6 proves right infinity.
For q>0, section4 and the fixed reverse seed give left infinity. Both
return kernel filtrations are bounded, so either conclusion gives two
infinite sides. Finally, if p=q=0 but I≠0, then

    I≅S3⊗_k k^s⊗_k e1A, s>0.

Now U_I=lS3⊗_k(e1j)^s is conservative: lS3≠0 by section2, e1j is
conservative by section3, and tensoring nonzero finite k-complexes
cannot give zero. The compulsory forward seed of section6 survives
again. This proves two infinite sides for this final nonzero branch.

For I=0 the compressed return vanishes. The bridge's full factorization
then has a nilpotent whole return (the intermediate Q has Q²=0), so
both complete regular tests terminate. No exact finite dimension is
asserted.

Subject to the recorded complete bridge interface, the conclusion is
therefore: F=D_k I gives two infinite regular dimensions for EVERY
nonzero two-sided ideal I of A25, and two finite regular dimensions
for I=0. This includes I=A. It makes no assertion about arbitrary
ordinary bimodules, different projection categories, or other algebras.

## Canonical implications

For the ordinary shortcut with F=DI, every nonzero two-sided ideal I of the rational A25 gives two infinite regular injective dimensions. I=0 gives two finite sides, with no numerical value asserted. Arbitrary non-ideal bimodules remain outside this classification.

The constructing inputs are now durable: [ordinary bridge and full two-sided tests](2026-10-10-063836-ordinary-bimodule-shortcut-and-complete-return-tests.md), [complete kernel forward seeds](2026-10-10-065047-all-shortcut-kernel-seeds-and-the-ordered-evaluation-defects.md), and [bounded factor transfer](2026-10-10-052351-ordinary-triangular-encoder-and-bounded-coefficient-transfer.md), section8. This joint corollary preserves the separate proof provenance and has not been independently audited.
