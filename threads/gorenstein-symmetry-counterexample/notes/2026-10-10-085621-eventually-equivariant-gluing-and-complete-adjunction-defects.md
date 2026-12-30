# Eventually equivariant gluing and the complete adjunction defects

Date: 2026-10-10T08:56:21.886075+09:00
Agent: /root/adjoint_construction
Status: `proved/agent`; not independently audited or owner-checked.

This gives a positive way to add nonzero numerical action outside a phantom,
while controlling the entire actual counit. It supplies an exact interface;
no particular ordinary tilting generator or asymmetric input functor is
claimed to exist here.

## 1. Data and the actual coupled functor

Let P and E be smooth proper enhanced categories, with compact perfect
gluing functor m:E->P. Form the upper triangular gluing D with inclusions
i:P->D and e:E->D, characterized by

    RHom_D(iX,eY)=RHom_P(X,mY),
    RHom_D(eY,iX)=0,

and the original Hom complexes within each component. These two components
generate D. In particular E^perp=i(P). The order of this gluing is fixed
throughout; the opposite order changes the formulas.

Let F dashv G be a perfect adjunction on P, let A be an autoequivalence
of E, and choose an actual enhanced natural map of perfect kernels

    alpha:F m -> m A.                                  (1)

Define T on the two components by T i=iF and T e=eA. On a cross map
f:X->mY its action is

    FX --F(f)-> FmY --alpha_Y-> mAY.

Naturality of alpha supplies compatibility with both component actions;
at the enhanced level (1) is the coherent kernel map, so this specifies
the corresponding perfect functor on the triangular gluing. It is not
just an assignment of two projective images. Smooth properness gives its
compact right adjoint R.

Define the actual adjoint mate

    beta:m A^-1 -> Gm

by

    mA^-1 --eta_F-> GFmA^-1
           --G alpha A^-1-> GmAA^-1 --Gm epsilon_A-> Gm.

Put C_beta=Cone(beta). This one finite perfect kernel E->P contains
all the additional adjunction defects introduced by the gluing.

## 2. The full right adjoint, including leakage

On the phantom component R i=iG. On the complementary component there
is a canonical triangle of functors E->D

    e A^-1 --lambda-> R e -> i C_beta -> e A^-1[1].      (2)

Here lambda is adjoint to the identity T e A^-1=e. To prove the
triangle, applying RHom_D(e-, -) to lambda is an isomorphism, since A
is an equivalence. Its cone therefore lies in i(P). Applying
RHom_D(iX,-) identifies the map with

    RHom_P(X,mA^-1Y) -> RHom_P(X,GmY),

induced by beta. Yoneda identifies its cone with i C_beta Y. This proves
(2), with its actual map. In general it is nonsplit. In particular R
need not preserve the exceptional complement, and that fact is not
silently discarded.

## 3. Exact tests for both actual adjunction maps

Let epsilon_T:TR->Id and eta_T:Id->RT be the actual adjunction maps.
On i(P) they restrict to i epsilon_F and i eta_F, respectively.
On e(E) one has actual cone identifications

    Cone(epsilon_T e)=i F C_beta[1],
    Cone(eta_T e)=i C_beta A.                            (3)

For the first, apply T to (2). Its first term becomes e, and the
composite of its first map with epsilon_T e is Id_e by adjunction.
Thus the resulting triangle splits with that actual retraction; the
cone of the retraction is the shift of its third term, i F C_beta[1].
For the second, substitute A in (2). Its first map is precisely
eta_T e by the defining adjoint identity for lambda.

Since i(P) and e(E) generate D, (3) yields the complete equivalences

    T^a epsilon_T is invertible
      iff F^a epsilon_F is invertible and F^(a+1) C_beta=0; (4)

    R^b eta_T is invertible
      iff G^b eta_F is invertible and G^b C_beta=0.        (5)

These hold for every a,b>=0, not just eventual existence. To obtain (5)
one also uses that A is essentially surjective. Both tests include every
complementary input. They are not compressed-only tests on P.

The extra forward condition has a convenient equivalent form once the
intrinsic test is known. The mate identity is

    epsilon_F(mA) composed with F(beta A)=alpha.

If F^a epsilon_F is invertible, it gives

    F^(a+1) C_beta=0 iff F^a alpha is invertible.         (6)

Thus a chosen gluing map need only become invertible after finitely many
F-iterations. It need not be invertible initially, and neither Fm nor mA
is required to vanish. This is the controlled cancellation that is absent
from the zero-coupling extension.

## 4. A conditional ordinary counterexample construction

Suppose F has an eventual counit but every opposite eventual unit fails.
If alpha in (1) becomes invertible after some F-power, then (4)--(6)
give an eventual counit for T; (5) proves that every opposite unit for T
fails already on i(P). The complement has the nonzero numerical action
of A, so T is not trapped by the zero-K0 ordinary-bimodule obstruction.

If the resulting host D and coupled T satisfy the simultaneous tilting
criterion in [admissible extension and ordinary tilting transfer](2026-10-10-085621-admissible-extension-and-ordinary-tilting-transfer.md),
choose that tilting generator P0 and let N be the single cohomology
bimodule of the transported T. Then

    Lambda=End_D(P0)^op semidirect N

is an ordinary finite-dimensional algebra with finite right and infinite
left regular injective dimension. The proof uses all of (4), not only the
restriction F, so there are no unlisted ordinary regular seeds.

Every datum in this criterion is finite: the two categories, compact
gluing bimodule, its actual map alpha, and a tilting generator with the
stated concentration. This does not prove those data can be chosen for
an arbitrary F. For an Orlov-type host the unresolved constructive inputs
are specifically an eventually equivariant gluing and the simultaneous
ordinary tilting condition. A bare fully faithful embedding supplies
neither.

## 5. Two useful limiting cases

If beta is already an isomorphism, C_beta=0, and both tests transfer
without any extra condition. This is a strict adjunction-compatible
equivariance structure on the gluing functor.

If alpha=0, then C_beta=Gm direct_sum mA^-1[1]. The forward test requires
both summands to be F-mortal; one cannot discard the copied gluing object.
When the intrinsic counit is eventually invertible, this is equivalently
the F-mortality of m. Thus a gluing image which generates P would make
this zero-map construction nilpotent. A nonzero alpha satisfying (6) is
the substantive changed construction allowed by the theorem.

## Canonical implications

Claim74 supplies the complete gluing tests on both components and a conditional ordinary conversion. No suitable asymmetric input, eventually equivariant map and simultaneous tilting generator have been constructed.
