# Auxiliary Ext comparison and the precise dual-tail obstruction

Date: 2026-09-08T17:39:16+09:00
Agent: codex; proof by /root/gsc_n2, independently audited by /root
Status: proved/agent; publication novelty not checked.

Use the notation and horseshoe constructions of
[the canonical defect note](2026-09-08-173026-canonical-horseshoe-defect-and-repair.md).
In particular pd_A T=2 for the right module T=D(A), S=Omega T,
G=A direct-sum S, Gamma=End_A(G) with ordinary composition, and
H=Hom_A(G,-) with its right Gamma-action by precomposition.
Write X=H(U_2), where U_j=Omega Z_j.

The correct projective-dimension bound is pd_A U_2<=2. The kernel L
of the corrected approximation in the previous note satisfies pd_A L<=1.
One must not replace the former bound by one.

## 1. The defect as an actual Gamma-module

Put E=Ext_A^1(G,A), with its natural right Gamma-action. Then the
critical horseshoe sequence gives an exact sequence of right Gamma-modules

    0 -> H(U_1) -> H(E_2) -> X -> E -> 0,                (1)

whose first two nonzero terms are projective.

Here the vector-space description of the defect can be upgraded to a
Gamma-module description. Every summand of G is torsionless. For a
torsionless module C, every map C->I to an injective lifts through any
epimorphism V->I: embed C in a projective P, extend the map to P using
injectivity, and lift P->I using projectivity. Consequently an exact
0->K->V->I->0 induces an isomorphism Ext^1(C,K)->Ext^1(C,V).
Use this on the two rows in the defect diagram of the previous note.
The resulting identification

    Coker Hom_A(C,q_2) = Ext_A^1(C,A)

is natural for ALL maps of torsionless modules C. Setting C=G proves
(1) with its Gamma-action; no lifting of endomorphisms of S to T is needed.
The module E is nonzero, since its S-coordinate is Ext_A^2(T,A).

Let C_0=Coker[H(U_1)->H(E_2)]. Then pd_Gamma C_0<=1 and

    0 -> C_0 -> X -> E -> 0.                             (2)

Thus X and E are isomorphic in D_sg(Gamma). In particular one has finite
projective dimension exactly when the other does. For i>=3,

    Ext_Gamma^i(X,Gamma) = Ext_Gamma^i(E,Gamma).           (3)

The equality follows from (2), using pd C_0<=1 in the first variable.
It does not identify finite projective dimension with projectivity.

If GSC holds then U_2 belongs to add(S), so X is projective and (1)
is a projective resolution of E of length at most two. The converse
does not follow from (1) alone.

## 2. The exact missing map for dual exactness of the tail

For j>=3 the previous note proves that

    0 -> H(U_(j-1)) -> H(E_j) -> H(U_j) -> 0             (4)

is exact, with projective middle term. Full faithfulness of H identifies
its obstruction to exactness after Hom_Gamma(-,Gamma) with

    D_j(G)=Coker[Hom_A(E_j,G)->Hom_A(U_(j-1),G)].         (5)

For any module N the cover diagram gives

    D_j(N)
      = Coker[Ext_A^1(I^(j-1),N)->Ext_A^1(Z_(j-1),N)]
      = Ker[Ext_A^2(Z_j,N)->Ext_A^2(I^(j-1),N)].          (6)

For the first equality, quotient Hom(U_(j-1),N) by restrictions from
P_(j-1). That quotient is Ext^1(Z_(j-1),N). Restrictions from E_j
induce exactly the pullbacks of extensions from I^(j-1), by naturality
of the projective-cover diagram. The second equality is the usual long
exact sequence of 0->Z_(j-1)->I^(j-1)->Z_j->0.

For j>=3, (5) is Ext_Gamma^1(H(U_j),Gamma). It is the precise unknown
dual exactness map, rather than a claim that the dual complex is exact.

Let P_T->T be its projective cover, with kernel S. Since T is injective,
Ext_A^2(-,S)=Ext_A^2(-,P_T), naturally. Formula (6) therefore gives

    D_j(G)=D_j(A) direct-sum D_j(P_T).                   (7)

Since P_T belongs to add(A), the canonical tail is dual-exact if and
only if, for every j>=3, the map

    Ext_A^1(I^(j-1),A) -> Ext_A^1(Z_(j-1),A)             (8)

is onto. Equivalently the map on Ext^2 in (6), with N=A, is injective.
Finite pd of T does not supply this surjectivity. The groups concern
Ext into the RIGHT regular module, whose injective dimension is unknown.

## 3. A two-row derived-adjunction comparison

The functor H is fully faithful: restriction to the summand A of G
identifies H(M)e_A with M and recovers every map. Its left adjoint is
the exact idempotent restriction functor - tensor_Gamma G, because
the left Gamma-module G is Gamma e_A. Consequently H carries injective
A-modules to injective Gamma-modules.

Take an injective A-resolution J^bullet of A. The complex H(J^bullet)
has Gamma-injective terms and cohomology

    H^0=H(A), H^1=E, H^q=0 for q>=2,

because pd_A G<=1. Adjunction identifies
Hom_Gamma(X,H(J^bullet)) with Hom_A(U_2,J^bullet).
The cohomology truncation triangle therefore gives the following exact
comparison, with all maps the induced natural edge or connecting maps:

    0 -> Ext_Gamma^1(X,H(A))
      -> Ext_A^1(U_2,A)
      -> Hom_Gamma(X,E)
      -> Ext_Gamma^2(X,H(A))
      -> Ext_A^2(U_2,A)
      -> Ext_Gamma^1(X,E)
      -> Ext_Gamma^3(X,H(A)) -> 0.                       (9)

The final zero uses pd_A U_2<=2. It continues as isomorphisms

    Ext_Gamma^(p+2)(X,H(A)) = Ext_Gamma^p(X,E), p>=2.   (10)

No preservation of projective dimension under H is asserted. In fact
(9)--(10) explicitly retain the higher auxiliary Ext groups that such
a false preservation argument would discard.

There is also a reduction from the full target Gamma to H(A).
The cover 0->S->P_T->T->0 stays exact under H, since G is torsionless
and T injective. Its last term H(T) is Gamma-injective. Furthermore X
is torsionless over Gamma by the canonical tail (4). Thus every map
X->H(T) lifts through H(P_T), and the long exact sequence gives

    Ext_Gamma^i(X,H(S)) = Ext_Gamma^i(X,H(P_T)), i>=1.   (11)

Since H(P_T) belongs to add(H(A)) and
Gamma=H(A) direct-sum H(S), it follows that

    Ext_Gamma^{>0}(X,Gamma)=0
       iff Ext_Gamma^{>0}(X,H(A))=0.                   (12)

Equations (9)--(12) are exact comparisons, not new vanishing theorems.

## 4. The periodic auxiliary example already has total acyclicity

The nine-dimensional example from claim 85 is

    A=k(1 --a1,a2--> 2 --b,c--> 3)/(a1*c,a2*c-a1*b).

Use its modules R=(0,2,2), b=1, c a nilpotent Jordan block, and
M=(0,1,1), b=1,c=0. There is an exact nonsplit sequence

    0 -> M --i--> R --p--> M -> 0.                      (13)

Replace G by its basic additive generator A direct-sum R; this leaves
the relevant assertions Morita equivalent. The earlier note proves
that (13) remains exact under H and gives a nonprojective period-one
Gamma-module Y=H(M).

In fact (13) is also exact under Hom_A(-,G). Maps M->P_2 and M->P_3
are zero. Every map M->P_1 lands in rad P_1=R, and Hom(M,R) is
one-dimensional, generated by i. Restricting id_R to M spans it, so
Hom(R,P_1)->Hom(M,P_1) is onto. The same argument proves surjectivity
Hom(R,R)->Hom(M,R). These checks establish the required surjectivity
for G=A direct-sum R.

The same Hom(-,G) surjectivity holds after restricting G to the basic
generator R direct-sum P_2 direct-sum P_3 of add(Omega T); its summands
were among those just checked. The earlier Hom(G,-) exactness holds for
both choices. Therefore the bi-infinite periodic projective resolution
of Y obtained from (13) is totally acyclic for both endomorphism algebras. The module Y is Gorenstein-projective and
nonprojective, although pd_A M=1. This works over every field.

Thus even a totally acyclic auxiliary coresolution, all positive Ext
vanishing into Gamma, and finite projective dimension of the original
A-module do not force auxiliary projectivity in general. Canonicality
must add something stronger. For the actual U_2 in this example,
U_2=R^6 and X is projective, so this is not a GSC counterexample.

## 5. What remains

The new exact defect E concentrates the issue: X=E in D_sg(Gamma),
and the high Ext comparison is (10). It does not make E a known
finite-projective-dimension module. Even proving dual exactness (8)
would not by itself prove that X is projective, as the distinct periodic
example demonstrates for the general proposed mechanism.

Two sufficient ingredients would be finite pd_Gamma E and
Ext_Gamma^{>0}(X,Gamma)=0: (2) would make pd_Gamma X finite, and the
usual nonvanishing in top finite projective dimension would force X
to be projective. Neither ingredient is established here in general.
Consequently this bounded continuation gives no resolution of GSC.

## Canonical implications

The auxiliary defect and canonical module have the same singularity-category
image, but neither is shown to have finite projective dimension over Gamma.
The exact dual-tail condition concerns Ext into the right regular module;
finite projective dimension of D(A)_A does not establish it.

The periodic example strengthens claim 85: its auxiliary module is already
Gorenstein-projective. Thus total acyclicity is also insufficient as a
replacement for the unproved canonical membership in add(Omega D(A)).
The lead checked the generator adjunction, truncation comparison, and the
Hom(-,G) calculation in the periodic example. No computation is needed.
