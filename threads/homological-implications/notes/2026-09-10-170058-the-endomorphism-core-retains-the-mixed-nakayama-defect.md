# The endomorphism core retains the mixed Nakayama defect

Date: 2026-09-10T17:00:58+09:00
Agent: /root/fresh_nakayama_route
Status: proved/agent; full proof independently audited by /root and /root/fresh_arc_route
Scope: finite-dimensional Frobenius algebras over any field, finite LEFT modules

## 1. The actual endomorphism algebra

Let Lambda be a finite-dimensional Frobenius algebra, let
`nu=D Hom_Lambda(-,Lambda)` be its exact Nakayama autoequivalence, and let

    U=Lambda direct_sum M,
    Ext_Lambda^i(U,U)=0 for every i>0,
    A=End_Lambda(U)^op.

Write H(V)=Hom_Lambda(U,V), a LEFT A-module by precomposition, and
K(V)=Hom_Lambda(V,U), a RIGHT A-module by postcomposition. Thus
H(U) is the left regular A-module and K(U) is the right regular A-module.
For V in add U these functors identify the usual corresponding finite
projective modules. All identifications below are natural vector-space
isomorphisms, with the displayed left/right module convention; no
unverified A-bimodule identification is required.

The exact regular-Ext formulas are, for every n>=0,

    Ext_{A^op}^n(D A,A) = Ext_Lambda^n(U,nu^-1 U),        (1)
    Ext_A^n(D A,A)      = Ext_Lambda^n(nu U,U).           (2)

Applying nu^-1 to both arguments on the right of (2) identifies the
two right-hand sides. In particular TCI vanishing is equivalent on the
two sides for this particular endomorphism algebra.

## 2. An injective resolution gives formula (1)

Take an actual Lambda-injective resolution `0->U->I^0->I^1->...`.
All I^j are projective because Lambda is self-injective, and belong to
add Lambda, hence to add U. Applying H gives an exact augmented complex

    0 -> {}_A A -> H(I^0) -> H(I^1) -> ... ,             (3)

because its positive cohomology is Ext_Lambda^{>0}(U,U), which is zero
by hypothesis. Each H(I^j) is A-projective.

It is also A-injective. Nakayama duality on a projective-injective I gives
the natural RIGHT A-module identification

    D H(I)=D Hom_Lambda(U,I)
           =Hom_Lambda(nu^-1 I,U)=K(nu^-1 I).           (4)

The last module is right A-projective since nu^-1 I belongs to add Lambda.
Thus (3) is an actual projective-injective resolution of the left regular
module. In particular A has infinite dominant dimension. Dualizing it
gives an actual right A-projective resolution of D A.

For V in add U, ordinary Yoneda identifies

    Hom_{A^op}(K(V),A)=H(V).                             (5)

Use (4)--(5) term by term on that right resolution. The resulting regular
dual cochain complex is exactly

    Hom_Lambda(U,nu^-1 I^bullet).

Since nu^-1 is an exact equivalence, nu^-1 I^bullet is an actual injective
resolution of nu^-1 U. Its cohomology gives (1), in every degree including
degree zero. Formula (4) retains the Nakayama twist on the differentials;
an isomorphism of individual projective-injective objects alone would
not justify removing that twist.

## 3. The projective resolution gives formula (2)

Take an actual Lambda-projective resolution `...->P_1->P_0->U->0`.
Applying K gives an exact injective coresolution of the right regular
A-module, again because all positive Ext_Lambda(U,U) vanish. Its terms
K(P_j) are right A-projective and right A-injective: natural Nakayama
duality gives

    D K(P_j)=D Hom_Lambda(P_j,U)
             =Hom_Lambda(U,nu P_j)=H(nu P_j).           (6)

Dualizing therefore yields a left A-projective resolution of D A.
For V in add U the left Yoneda identification is

    Hom_A(H(V),A)=K(V).

The regular dual of that resolution is precisely
`Hom_Lambda(nu P_bullet,U)`. The complex nu P_bullet resolves nu U, so
its cohomology proves (2). This argument also independently gives the
infinite dominant dimension on the right; no left/right equality theorem
for dominant dimension is needed in proving (1)--(2).

If M is nonprojective, A is not self-injective. Indeed the projective
A-module H(M) embeds in H(J) for an injective envelope M->J over Lambda.
Here J belongs to add Lambda. If H(M) were injective this embedding
would split. Full faithfulness of H on add U would split M->J, forcing
M to be Lambda-injective and hence projective. Consequently a
nonprojective M together with the vanishing in (1) or (2) would give an
actual TCI counterexample. The formulas do not establish that vanishing.

## 4. Specialization to the transported full ARC witness

Now let Gamma be arbitrary, W=D Gamma, and let X satisfy

    Ext_Gamma^n(X,X direct_sum Gamma)=0 for every n>0.

Take Lambda=T_2(Gamma), e the first diagonal block, and the ordinary
transported module

    M=Lambda e tensor_Gamma X=[X; W tensor_Gamma X].

The audited two-fold transport makes M fully self-orthogonal and
preserves nonprojectivity. Its Nakayama functor swaps the two blocks and
satisfies nu^2=Id. For n>0, all terms in Ext involving the regular
Lambda summand of U disappear, since that summand is both projective
and injective. Moreover the actual induced resolution and adjunction
give

    Ext_Lambda^n(M,nu M)
      =Ext_Gamma^n(X,e(nu M))
      =Ext_Gamma^n(X,W tensor_Gamma X)
      =D Tor_n^Gamma(X*,X),                              (7)

where X*=Hom_Gamma(X,Gamma) is a right Gamma-module. The target in this
adjunction need not itself belong to the image of induction. Since
nu^2=Id, the mixed group with M and nu M reversed is the same group
after applying nu. Thus (1)--(2) specialize to

    Ext_{A^op}^n(D A,A)
      = Ext_A^n(D A,A)
      = D Tor_n^Gamma(X*,X)       for every n>0.         (8)

These are the exact same additional groups as in symmetric induction
`T(Gamma) tensor_Gamma X`. Therefore this endomorphism-algebra route
proves TCI vanishing exactly when that ordinary symmetric realization
preserves full self-orthogonality. It does not remove the previously
identified obstruction.

For symmetric Lambda, nu=Id naturally, and (1)--(2) immediately give
TCI vanishing from the self-orthogonality of U. In the two-fold algebra,
nu merely has order two. Its interchange of M with nu M cannot be
replaced by an identification with M.

## 5. Adjoining the other orbit member requires the same input

Set V=Lambda direct_sum M direct_sum nu M and A'=End_Lambda(V)^op.
Both M and nu M are fully self-orthogonal. The only possibly nonzero
positive self-Ext summands of V are

    Ext_Lambda^n(M,nu M),
    Ext_Lambda^n(nu M,M),

and nu interchanges these. Consequently

    V is fully self-orthogonal
      iff Tor_n^Gamma(X*,X)=0 for every n>0.             (9)

The generator-cogenerator dominant-dimension formula gives the stronger
precise statement. If

    q=inf{n>=1: Tor_n^Gamma(X*,X)!=0},

with inf(empty)=infinity, then

    domdim A'=q+1.                                      (10)

Thus adjoining the complete Nakayama orbit makes nu V isomorphic to V,
but it preserves infinite dominant dimension exactly under the same
missing condition. No self-orthogonality of this orbit sum has been
assumed in deriving (9)--(10).

The standard formula used only for (10) is explicitly restated in
Marczinzik, *Gendo-symmetric algebras, dominant dimensions and Gorenstein
homological algebra*, arXiv:1608.04212v2, local
`references/items/arxiv/1608.04212v2/source/arxiv-source.tex`, lines
263--268 (Mueller's theorem), with left/right equality of algebra
dominant dimension explicitly recalled at line 212. It is stated for generator-cogenerators over
arbitrary finite-dimensional algebras, not only symmetric ones. The
source uses right modules; passage to the opposite matches the present
left-module convention. Its basic/connected standing convention causes
no restriction here: dominant dimension and the formula pass through
Morita equivalence, and disconnected algebras are handled blockwise.
The regular source (1)--(8) was proved directly above and does not depend
on that source formula.

## 6. Exact stopping point

This identifies the full canonical defect, rather than a finite initial
window. A proof that it vanishes for the actual full ARC input would
simultaneously validate ordinary symmetric induction and the proposed
TCI endomorphism transport. It remains unproved. No triangular gluing
or idempotent quotient has been shown to remove these groups while
retaining the actual regular projective-injective coresolution and its
nonprojective input.

The two adjacent source-action identifications (4) and (6) are the reason
the symmetric argument works and the merely Frobenius argument retains
nu. Finite order of nu supplies equality of the two mixed directions,
not their vanishing.

Related proof:
[Cyclic symmetric completion](2026-09-10-170058-cyclic-symmetric-completion-retains-the-mixed-tor.md), independently audited
by the lead and the ARC agent. Its all-degree two-cycle example deliberately fails
full self-orthogonality and is not used as a counterexample to (9) under
the hypothetical full ARC premise.

The ARC agent independently read and audited all six sections, including
both natural Nakayama duality maps with their opposite actions, exactness
of the actual cores, both Yoneda maps on their differentials, degree zero,
the positive-degree specialization and the source-matched q+1 formula.
No correction was requested. The mathematical text was frozen at
16:56:21; the final timestamp adds only this audit metadata and the
explicit source line for dominant-dimension side symmetry.

The source catalog was checked before targeted reading of the existing versioned source. No algebra computation or data output is used. No novelty claim or classical resolution is asserted.

## Canonical implications

Claim 128 identifies the same mixed Tor family in both regular-Ext sides of the endomorphism algebra. Completing the Nakayama orbit requires exactly the same vanishing to retain infinite dominant dimension. These operations do not currently give a reduction from general Tachikawa II to Tachikawa I. For a symmetric base, the untwisted formula does give the universal implication TC1_all,k => TC2_symmetric,k over the same field; it does not give the corresponding implication for all self-injective bases.
