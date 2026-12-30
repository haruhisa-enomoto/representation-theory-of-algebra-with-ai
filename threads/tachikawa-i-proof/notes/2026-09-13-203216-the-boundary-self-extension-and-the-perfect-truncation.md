# The boundary self-extension and the perfect truncation

Date: 2026-09-13T20:32:16+09:00
Agent: /root
Status: proved/agent; universal Tachikawa I remains open

Let A be finite-dimensional over any field k, W=DA, and assume
Ext_A^{>0}(W,A)=0. Use finite left modules unless a side is given.
Let L_i=Omega_A^i W, E=W*, K=ker(W->W**), and
X_m=(L_(m+1))* for m>=1, where * denotes regular duality.
Write ...->P_1->P_0->W->0 for the minimal left projective resolution.
This note continues Claim 3, not a new conjecture campaign.
For right complexes, Hom_D means morphisms in D^b(mod A^op),
and Hom_K means morphisms in K^b(proj A^op).

The initial vanishings from Claim 3 are

    Ext_(Aop)^i(X_m,A)=Ext_(Aop)^i(X_m,X_m)=0
                                      for 0<i<m,
    Ext_(Aop)^m(X_m,A)=K.

The question here is whether that increasing vanishing range gives
a finite perfect presilting object or forces its boundary to vanish.

## 1. The actual finite complex and its two cohomology modules

Define the right projective complex

    F_m=[P_0* -> P_1* -> ... -> P_m*]

in degrees -m,...,0. Exactness of the regular dual resolution gives
H^(-m)(F_m)=E, H^0(F_m)=X_m, and no other cohomology. Its canonical
truncation triangle is

    E[m] -> F_m -> X_m -> E[m+1].                   (1)

The inclusion in degree -m is the actual dual augmentation
E=W*->P_0*. We must retain it when comparing module Ext with
self-maps of F_m.

Set Z=L_(m+1). As proved directly in the preceding note,

    Ext_A^t(Z,L_r)=0  for t>0 and 0<=r<=m+1.        (2)

Since F_m is projective, its last Hom-complex cohomology is

    Hom_D(F_m,X_m[m])
      = coker[Hom_(Aop)(P_1*,X_m)
                          -> Hom_(Aop)(P_0*,X_m)]
      = coker[Hom_A(Z,P_1)->Hom_A(Z,P_0)]
      = Hom_A(Z,W).                                (3)

The middle equality is regular-duality adjunction. For the last
equality, (2) with r=1 makes Hom(Z,P_0)->Hom(Z,W) surjective,
and (2) with r=2 makes Hom(Z,P_1)->Hom(Z,L_1) surjective.
Both statements apply when m=1 as well.

## 2. The exact boundary self-Ext

Apply Hom_D(-,X_m[m]) to (1). Negative Ext between modules vanishes,
so the resulting sequence begins

    0 -> Ext_(Aop)^m(X_m,X_m)
      -> Hom_D(F_m,X_m[m]) -> Hom_(Aop)(E,X_m).     (4)

There is a natural adjunction

    Hom_(Aop)(W*,Z*) = Hom_A(Z,W**).

Under this identification and (3), the last map in (4) is

    Hom_A(Z,W) -> Hom_A(Z,W**)

induced by evaluation W->W**. Indeed the dual of E->P_0* is
P_0->W**, and this is the augmentation P_0->W followed by
evaluation. Hence

    Ext_(Aop)^m(X_m,X_m) = Hom_A(L_(m+1),K)         (5)

as k-vector spaces. This determines the first degree not covered
by the earlier self-orthogonality statement. It does not assert
that this group is always nonzero.

Using K=D(A/tau_R), where tau_R is the trace of the right module
DA in A, finite tensor-Hom duality gives the further description

    Ext_(Aop)^m(X_m,X_m)
      = D((A/tau_R) tensor_A L_(m+1))
      = D(L_(m+1)/tau_R L_(m+1)).                   (6)

Thus the group vanishes precisely when tau_R L_(m+1)=L_(m+1).
This support condition is not established by the Tachikawa
hypothesis. If A is local and not self-injective, tau_R is a
proper ideal contained in rad A; Nakayama's lemma and nonzero
L_(m+1) make (6) nonzero. In that hypothetical local case the first
nonzero self-Ext is exactly degree m. This is a conditional
description, not an exclusion of a local counterexample.

## 3. The perfect complex has a larger unavoidable self-map group

Apply Hom_D(F_m,-) to (1) shifted by m. The two outer terms
Hom_D(F_m,E[2m]) and Hom_D(F_m,E[2m+1]) vanish: Hom(F_m,E) is
concentrated in degrees 0,...,m, and m>=1. Consequently (3) gives

    Hom_K(F_m,F_m[m]) = Hom_A(L_(m+1),W),
    dim_k Hom_K(F_m,F_m[m]) = dim_k L_(m+1).        (7)

The last equality uses the full injective cogenerator:
Hom_A(U,DA)=DU for every finite left U. These are positive-degree
self-maps in the ordinary homotopy category of finite projectives,
not merely maps in a relative quotient.

In any hypothetical non-self-injective Tachikawa algebra, every
L_(m+1) is nonzero, by Claim 2. Therefore none of these F_m is
presilting. Their positive self-map obstruction even grows beyond
every fixed dimension. The same conclusion holds for the ordinary
left truncations [P_m->...->P_0], by regular duality and shift.

In fact the perfect-complex calculation is independent of the
Tachikawa hypothesis. For any finite-dimensional A, put
T_m=[P_m->...->P_0] in degrees -m,...,0. The triangle
L_(m+1)[m]->T_m->W->L_(m+1)[m+1] gives
Hom_K(T_m,T_m[i])=Hom_D(T_m,W[i]) for i>0, since the outer
Hom terms have shifts greater than m. Injectivity of W makes the
complex Hom(T_m,W) exact in degrees 1,...,m-1; its degree-m
cohomology is Hom_A(L_(m+1),W). Regular duality, followed by shift,
gives the same positive self-map dimensions for F_m. Thus F_m
always has zero positive self-maps below m, and is presilting
exactly when Omega_A^(m+1) DA=0, equivalently pd_A DA<=m.
Growing initial vanishing for these perfect complexes therefore
does not distinguish a Tachikawa algebra from an arbitrary algebra.

In particular, the initial self-orthogonality of X_m does not give
the full positive self-map vanishing needed for its perfect truncation.
Equation (4) explains the difference: module Ext only keeps the
maps into K, whereas the top self-maps of the perfect complex see
all maps into W. Adding other direct summands cannot remove the
nonzero self-map of an existing summand F_m. A different cone or
mutation would need a new argument, not just a completion theorem
whose presilting hypothesis has not been met.

## 4. Scope of the progress

This computation follows the increasing vanishing range through
its first unresolved degree and through the actual finite perfect
complex. The results are the exact identities (5)--(7), not a new
vanishing theorem. Neither K=0 nor a bound for the canonical family
has been proved. The straightforward perfect-truncation route to
presilting completion has a specified nonzero obstruction.

All arguments are symbolic. There were no algebra-engine runs,
new literature claims, new data files, or manuscript edits.

Dependencies: [Claim 3's proof](2026-09-13-201200-reversed-betti-prefixes-and-the-delayed-evaluation-defect.md)
for the exact dual resolution and (2); Claim 2 for nonzero and growing
canonical syzygies; homological-implications:99 for the trace formula
used only in (6).

## Canonical implications

The boundary self-Ext of X_m is exactly the trace-quotient test (6).
The perfect truncation has the larger group (7), which is nonzero
in every hypothetical counterexample. The growing initial
vanishing range therefore does not by itself supply the
presilting hypothesis for a finite-complex completion argument.
