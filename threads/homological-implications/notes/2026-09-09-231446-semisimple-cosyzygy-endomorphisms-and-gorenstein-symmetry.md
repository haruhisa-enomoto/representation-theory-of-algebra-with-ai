# Semisimple degree-one tails and simultaneous cosyzygies

Date: 2026-09-09T23:14:46+09:00
Agent: /root/fresh_arc_route
Status: proved/agent Wakamatsu-to-ARC construction and unconditional full-rank/GSC class consequences; no full classical resolution
Provenance: this agent proposed the simultaneous-shift test. /root observed that the canonical tensor-square vanishing supplies its hypotheses when c=1 and the relative endomorphism ring is semisimple. This agent checked the actual module construction, extended the observation from split to arbitrary semisimple rings, and supplied the proof below. /root then identified the unconditional full-rank specialization, including the injective-cogenerator GSC case; its K0 and module-side argument was independently checked here.

## 1. Exact statement

Let A be finite-dimensional over any field k, let T be a finite left Wakamatsu tilting module with pd_A T=n finite, and suppose its minimal regular add(T)-coresolution does not terminate. Use HI104's notation

    0 -> K_i -> T_i -> K_(i+1) -> 0,
    K_0=A,
    pd_A K_i=i+c for i>=n.

Assume c=1 and that

    Q=End_A(K_i)/[add(T)]

is semisimple for one, hence every, sufficiently late i. No splitness hypothesis on Q is needed.

Then there is an explicit finite-pd module Y, obtained by replacing selected isotypic summands of K_i with their first minimal add(T)-cosyzygies, such that

    V=T direct_sum Y

is a classical tilting module. Its add(T)-coresolution gives a projective Wakamatsu module

    P=Hom_A(V,T) over Gamma=End_A(V)^op,

which is not a generator. As a right module over

    S=End_A(T)^op,

P is nonprojective and satisfies

    Ext_(Sop)^{>0}(P,S direct_sum P)=0.                (1)

Thus this countercase of WTC would give an actual ARC counterexample over S. Equivalently, ARC for S excludes a nonterminating semisimple c=1 tail. Together with HI104's c=0 branch, when pd_A T<=2 and Q is semisimple, ARC for S implies that T is tilting.

There is also an unconditional consequence. If T already has as many nonisomorphic indecomposable summand types as A has simple modules, the actual tilting module V cannot have an additional summand type. Hence the nonterminating c=1 semisimple case is impossible. Applied to T=DA as a right A-module, this proves the Gorenstein symmetry conclusion whenever the canonical nonzero top would have c=1 and End_A(C_n)/[injectives] is semisimple. In particular, for n=id(_A A)<=2, semisimplicity of that relative endomorphism ring implies id(A_A)<infinity. These assertions hold over every field, and are class results rather than resolutions of GSC or WTC in full.

## 2. The actual top tensor and the directed support

Fix i>=n+1 and put X=K_i. The two positive T-perpendicularities hold for X and all subsequent cokernels. Minimality, applied to the preceding short exact sequence, removes every add(T) summand of X. Consequently the ideal of add(T) factorizations lies in rad End_A(X).

Let

    C=per(A)/thick(T), x=image(X),
    H=Hom_C(x,x[1])=Ext_A^1(X,X).

HI104--105 and the checked Iyama--Yang comparison give

    End_C(x)=Q,
    H!=0,
    Hom_C(x,x[q])=0 for q>=2,
    thick_C(x)=C.                                    (2)

The actual ordinary-origin localization is essential to the next step. With B=A^op there is a genuine dg homological epimorphism B->R, whose degree-zero cohomology is Q and whose top cohomology H^1(R) is H, with precisely its displayed Q-bimodule actions. Since R tensor_B^L R=R and R has cohomology in degrees <=1,

    H tensor_B H=0.

This follows directly from the top cohomology of the derived tensor: for bounded-above complexes the cohomology in degree two is the ordinary tensor of the two degree-one cohomologies. Its identification uses the actual multiplication, not only a formal graded algebra. Since both B-actions are restrictions of the Q-actions, there is a surjection

    H tensor_B H -> H tensor_Q H,

even if B->Q is not surjective. Hence

    H tensor_Q H=0.                                  (3)

Write Q as its product of simple Artinian blocks Q_a. Decompose X into the corresponding actual isotypic summands X_a; these block idempotents come from the ordinary summand projections. Put x_a=image(X_a) and

    H_ba=Hom_C(x_a,x_b[1])=e_b H e_a.

For any intermediate block a, the tensor of a nonzero right Q_a-module with a nonzero left Q_a-module is nonzero. Indeed matrix Morita equivalence reduces this to nonzero vector spaces over a division algebra. Equation (3), decomposed by the central block idempotents, therefore says

    H_ba!=0 and H_ad!=0 cannot both hold.              (4)

If an arrow a->b denotes H_ba!=0, there is no composable pair of arrows, including a repeated loop. Thus the set of sources and the set of targets are disjoint. In particular no block has a positive self-extension. This argument works with nonsplit division algebras too; it does not use a scalar trace over k.

## 3. Constructing the replacement modules

Set s_a=1 if a is the target of any arrow, and set s_a=0 otherwise. An isolated block is assigned zero. Equation (4) ensures that every nonzero H_ba has

    s_a=0, s_b=1.                                    (5)

If s_a=0, let Y_a=X_a. If s_a=1, take its minimal left add(T)-approximation

    0 -> X_a -> T_a -> Y_a -> 0.                      (6)

These are actual monomorphisms. The known embedding of X_a into T_i factors through its approximation, forcing its kernel to be zero. Minimal approximations preserve finite direct sums: applying Hom_A(-,T) identifies them with projective covers of the corresponding finite End_A(T)-modules, and projective covers are additive. Thus (6) is a summand of the original sequence for X. Its cokernel is a summand of K_(i+1). In particular Y_a has finite projective dimension and both T-perpendicularities. The same splitting works at every later stage of the minimal coresolution.

In C, the image of Y_a is x_a[s_a]. Put Y=direct_sum_a Y_a. For q>0,

    Ext_A^q(Y_a,Y_b)
      =Hom_C(x_a,x_b[q+s_b-s_a]).                    (7)

Here the positive Ext comparison applies because both modules are perfect and belong to the two perpendiculars. Write d=q+s_b-s_a. Since s_a,s_b lie in {0,1}, d>=0. Every possibility gives zero:

* If d>=2, use (2).
* If d=1 and H_ba were nonzero, (5) would imply d=q+1>=2, a contradiction.
* If d=0, then q=1, s_a=1 and s_b=0. Thus a and b are distinct blocks, and Hom_C(x_a,x_b)=e_b Q e_a=0 by semisimplicity.

There is no use of any vanishing of negative Hom groups; they cannot enter (7). Thus Y is fully self-orthogonal. The two perpendicularities also give both positive cross-Ext vanishings with T.

Replacing a summand by a shift does not change the thick category it generates together with the other summands. Hence the images of the Y_a still generate C. Equivalently T direct_sum Y generates per(A), as follows either directly by reversing (6) one summand at a time or by the quotient correspondence. Since V=T direct_sum Y is a finite-pd module, is self-orthogonal in every nonzero derived degree, and generates per(A), it is a classical tilting module.

## 4. Transporting the complete coresolution and the ARC witness

Each Y_a has its actual add(T)-coresolution as a summand of the original tail. Together with the split coresolution of T, these give a Hom_A(-,T)-exact add(T)-coresolution of V. All its cokernels belong to V^perp: for each summand Y_a and its l-th relative cosyzygy Y_(a,l), target dimension shifting gives

    Ext_A^q(V,Y_(a,l))=Ext_A^(q+l)(V,Y_a)=0, q>0.

Thus the classical tilting equivalence RHom_A(V,-) sends the entire sequence to an exact sequence of actual modules beginning at the regular Gamma-module and with all terms in add(P). It remains Hom_Gamma(-,P)-exact. Therefore _Gamma P is projective Wakamatsu.

It is not a generator. Otherwise full faithfulness on add(V) would imply V in add(T); then A would belong to thick(T), contradicting the nonzero quotient in (2).

For clarity, the sides in (1) are the same as in HI104. End_Gamma(P)=End_A(T), so its opposite ring is S. The right S-module P is a generator: its summand Hom_A(T,T) identifies with the right regular S-module, with right action given by postcomposition. Balanced Wakamatsu duality supplies Ext_(Sop)^{>0}(P,P)=0 and Gamma=End_(Sop)(P). The regular S summand then supplies Ext_(Sop)^{>0}(P,S)=0. If P were projective as a right S-module, it would be a progenerator, and ordinary Morita theory would make _Gamma P a generator, already ruled out. This proves the nonprojective ARC witness (1).

## 5. The unconditional full-rank and GSC consequences

Write r for the number of simple A-modules up to isomorphism. An ACTUAL classical tilting module V has exactly r nonisomorphic indecomposable summand types. Indeed the derived equivalence restricts to

    per(A) ~= per(End_A(V)^op).

Their Grothendieck groups are free on the indecomposable projective types. The first has rank r, while the second has rank equal to the number of indecomposable types of V, since those correspond to the indecomposable projectives of its endomorphism algebra. This proves the equality. It is not an independence assertion for arbitrary presilting objects or their Grothendieck classes.

Consequently, if T already has r types, the constructed V=T direct_sum Y forces every summand of Y to lie in add(T). But Y has nonzero image generating C, contradicting (2). Thus no nonterminating c=1 semisimple tail exists for a full-rank T. The c=0 construction in HI104 has the same consequence without a semisimplicity assumption. In particular a full-rank finite-pd Wakamatsu module with pd_A T<=2 and semisimple relative tail endomorphism ring must be tilting.

For GSC, now let A denote the algebra in the right-module canonical setup, put

    n=pd(DA_A)=id(_A A)<infinity,
    C_n=the n-th right regular cosyzygy of A.

Apply the preceding theorem with LEFT base algebra A^op and Wakamatsu module T=DA_A. This is the injective cogenerator, so it has exactly as many nonisomorphic indecomposable types as A has simples. Its minimal add(T)-coresolution is precisely the right regular injective coresolution, and add(T) consists of all finite injectives. Hence the relative ring is

    End_(right A)(C_n)/[injectives].

If the canonical localization R is nonzero, the existing GSC amplitude theorem gives 1<=c<=n-1; its positive cohomology is Ext_(right A)^{>0}(C_n,C_n). If c=1 and the relative ring is semisimple, the full-rank contradiction just proved rules out R!=0. Thus R=0, the injective cogenerator is tilting on the right, and the canonical GSC equivalence gives id(A_A)<infinity.

One can state the all-n criterion without referring to an unknown nonzero top: if the relative ring is semisimple and Ext_(right A)^q(C_n,C_n)=0 for every q>=2, then GSC holds for A. For n<=2, the higher vanishing follows from the canonical amplitude bound, so semisimplicity alone is the additional hypothesis. No conclusion is claimed for a nonsemisimple relative ring or a surviving top c>=2.

The canonical identifications and amplitude used here are GSC claims 13 and 103, together with the already established localization criterion. The unconditional step is the actual tilting construction plus the rank argument above, not an application of conjectural ARC.

## 6. Exact remaining scope

The simultaneous construction is different from the reverse adjacent extensions of HI106. It preserves each isotypic generator summand and shifts only the target types; no summand is cancelled and no cone of an endomorphism is used.

The mechanism depends on two precise features: c=1 restricts the positive morphisms to one degree, and semisimplicity removes every distinct-block degree-zero morphism that could turn positive after the unequal shifts. With a nonzero radical in Q, a map from a shifted target to an unshifted source can become a degree-one self-map of the new sum. Neither tensor-square vanishing nor the current trace assertions have removed those maps. When c>=2, larger shifts can also expose formerly negative morphisms. No corresponding general reduction is asserted.

The existing tensor-Kronecker example already rules out replacing semisimplicity by only the currently available coefficient vanishings. In `threads/gorenstein-symmetry-proof/notes/2026-09-09-102418-a-derived-tensor-return-without-the-canonical-dual-coupling.md`, sections 1--4, S=K tensor K over C and E=(DK)_sigma tensor (DK)_sigma satisfy HH_0(S,E)=HH_1(S,E)=0 and Tor_0^S(E,E)=Tor_1^S(E,E)=0, yet eEe=C at every one of the four primitive vertices. Thus those coefficient conditions alone do not even extract a zero diagonal corner over a general nonsemisimple ring. The cited construction does not realize the canonical Wakamatsu localization or its full dual coupling, as its section 6 explicitly records. It is an existing scope guard, not a new counterexample or a refutation of WTC.

This gives a new concrete countercase restriction: assuming ARC for S, a positive-offset Wakamatsu tail with c=1 must have nonsemisimple Q. The same restriction holds unconditionally for full-rank T, including the GSC injective cogenerator. The multi-type nonsemisimple branch remains open. The current canonical state and source catalog were checked; the proof uses HI104--105 and the already source-matched Iyama--Yang comparison, not a new literature resolution.

## Canonical implications

HI107 records the simultaneous-cosyzygy construction, its conditional ARC
witness and the unconditional full-rank consequence. The GSC specialization
excludes a semisimple relative endomorphism ring when the only possible
positive self-Ext degree is one. It does not settle the nonsemisimple case
or the full classical conjecture. No computation data was produced.
