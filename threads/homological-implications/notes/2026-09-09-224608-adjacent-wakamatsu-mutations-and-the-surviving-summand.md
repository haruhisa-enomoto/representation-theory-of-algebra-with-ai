# Adjacent Wakamatsu mutation and the surviving Fitting corner

Date: 2026-09-09T22:46:08+09:00
Agent: /root/fresh_arc_route; lead audit by /root
Audit: /root and /root/fresh_gsc_route independently checked the full proof.
Status: proved/agent for the mutation formulas and precise generation criterion; the positive-offset Wakamatsu branch is not eliminated.
Conventions: finite left modules over a finite-dimensional algebra A over any field k. Cohomological shifts are used in triangulated categories.

## 1. The actual regular tail and its quotient

Let T be Wakamatsu tilting with pd_A T=n finite. Assume its minimal Hom_A(-,T)-exact add(T)-coresolution of A does not terminate. Use HI104's notation

    0 -> K_i -> T_i -> K_(i+1) -> 0,
    K_0=A,
    pd_A K_i=i+c for i>=n.

This test concerns c>0. Fix i>=n+1 and put X=K_i, Z=K_(i+1). Both modules have finite projective dimension and belong to both positive Ext-perpendiculars of T. The same holds for every extension of X and Z. Write eta for the displayed short exact sequence and put

    Q=End_A(X)/[add(T)],
    H^q=Ext_A^q(X,X), q>0.

Then Q is nonzero, H^c is nonzero and H^q=0 for q>c. Maps factoring through add(T) act trivially on each H^q from either side. Thus H^q is a Q-bimodule, with left action on the target and right action on the source.

Use the actual triangulated quotient

    R=per(A)/thick(T),

and write x for the image of X. Its morphisms satisfy

    End_R(x)=Q,
    Hom_R(x,x[q])=Ext_A^q(X,X), q>0.                 (1)

The same statements hold for all the finite-pd modules in the two T-perpendiculars that occur below. The regular finite coresolution segment gives A in thick(T direct_sum X), so x is a classical generator of R. This retains the regular initial object; an arbitrary nonregular finite module has not been substituted.

Here is the exact source justification for (1), including its applicability. Iyama--Yang, *Silting reduction and Calabi--Yau reduction of triangulated categories*, arXiv:1408.2678v3, arxiv-source.tex lines 1037--1067, defines the quotient and the subfactor of the two perpendiculars. Lines 1153--1162 state that degree-zero morphisms modulo add(T), and all positive morphisms without any quotient, map bijectively to the Verdier quotient; lines 1165--1220 give the proof. Their hypotheses (P1) and (P2) hold here: add(T) is functorially finite in the Hom-finite category per(A), and maps in sufficiently high positive degree between any fixed bounded projective complexes vanish in both directions. No assertion that T has a tilting complement is used. Lines 1224--1287 give the compatible triangulated structure. The local catalog was checked before this source was read.

## 2. Every reverse adjacent extension and its top self-Ext

Since the preceding module K_(i-1) belongs to T^perp, minimality implies that X has no nonzero direct summand in add(T). Indeed such a summand of the cokernel would lift and split off from T_(i-1), contradicting left minimality of K_(i-1)->T_(i-1).

Dimension shifting and the two perpendiculars identify

    Ext_A^1(Z,X)=Q.

More explicitly, the connecting map End_A(X)->Ext_A^1(Z,X) sends a map a:X->X to the pushout a_*eta; its kernel consists exactly of maps factoring through add(T). Given alpha in Q, choose a representative a and let

    0 -> X -> E_alpha -> Z -> 0                     (2)

represent a_*eta. All these are genuine short exact sequences of finite modules. Their middle terms have finite projective dimension and both T-perpendicularities. The canonical connecting map identifies the image of Z with x[1] in R, and (2) gives

    image(E_alpha) ~= Cone(alpha:x->x)              (3)

up to the harmless sign in rotating a triangle.

For arbitrary alpha, the exact top-degree formula is

    Ext_A^(c+1)(E_alpha,E_alpha)
       ~= H^c / (alpha H^c + H^c alpha),
    Ext_A^q(E_alpha,E_alpha)=0 for q>c+1.            (4)

This is an equality of vector spaces with the actions displayed explicitly, not an assertion that the quotient is naturally a Q-bimodule for arbitrary alpha.

For completeness, (4) also has a direct module proof. The source long exact sequence of (2), together with eta, identifies

    Ext_A^(c+1)(E_alpha,X)=H^c/(H^c alpha).

The map Ext_A^c(Z,Z)->Ext_A^c(E_alpha,Z) is surjective because Ext_A^c(X,Z)=Ext_A^(c+1)(X,X)=0. The target connecting map then has image alpha H^c modulo H^c alpha. Its cokernel is Ext_A^(c+1)(E_alpha,E_alpha), since Ext_A^(c+1)(E_alpha,Z)=0. This proves (4). In particular the argument still works when c=1: it uses the displayed surjection in degree one and never assumes that a degree-zero Hom group vanishes.

## 3. The cone calculation including a rigid surviving corner

We need the same formula when a Fitting corner has no positive self-Hom at all. The following elementary triangle calculation treats that case without replacing stable degree zero by ordinary endomorphisms.

Let y be an object of a k-linear triangulated category with finite-dimensional morphism spaces. Suppose

    Hom(y,y[q])=0 for q>d,
    V=Hom(y,y[d])!=0,
    d>=0.

For u:y->y and F=Cone(u), the two long exact sequences of its defining triangle give

    Hom(F,F[d+1]) ~= V/(uV+Vu),
    Hom(F,F[q])=0 for q>d+1.                        (5)

To check all indices, first apply Hom(y,-) to y->y->F->y[1]. It gives Hom(y,F[d])=V/uV and Hom(y,F[q])=0 for q>d. Applying Hom(-,F[d+1]) then makes Hom(F,F[d+1]) the cokernel of right multiplication by u on V/uV. This proves (5), including d=0. It requires no assumption about negative morphisms.

If u is nilpotent, the quotient in (5) is nonzero. Left and right multiplication by u commute and are nilpotent operators on the nonzero finite-dimensional space V. Regard V as a module over k[s,t]/(s^N,t^N) for a sufficiently large N. Nakayama's lemma says V/(s,t)V is nonzero. Thus a nonzero object with a highest nonnegative self-Hom degree acquires a positive self-Hom one degree higher after taking the cone of a nilpotent endomorphism.

## 4. The exact Fitting-corner answer

Apply the ordinary finite-dimensional Fitting decomposition to the chosen endomorphism a of X. It decomposes X as

    X=X_e direct_sum X_f,

with a invertible on X_e and nilpotent on X_f. Its image in R gives the Fitting decomposition for alpha. Equivalently there are complementary commuting idempotents e,f in Q, with alpha_e invertible and alpha_f nilpotent. The ideal [add(T)] lies in rad End_A(X), because X has no add(T) summand, so nonzero direct summands of X do remain nonzero in R.

On the original top bimodule H=H^c, decomposing into the four e/f blocks gives

    H/(alpha H+H alpha)
       ~= fHf/(alpha_f fHf+fHf alpha_f).             (6)

Every block with left e is killed by alpha H, and every block with right e is killed by H alpha, since the relevant action is invertible. The remaining two actions are commuting nilpotents. Consequently

    H/(alpha H+H alpha)=0  iff  fHf=0.              (7)

This tests the original degree c+1. To find the actual highest degree after mutation, if X_f!=0 put

    c_f=max {q>=0 : Hom_R(x_f,x_f[q])!=0}.

This is defined, since degree zero contains an identity; it lies between zero and c. The nilpotent-cone calculation gives the exact stronger statement

    highest positive self-Ext degree of E_alpha = c_f+1,
    Ext_A^(c_f+1)(E_alpha,E_alpha)
      ~= H_f^(c_f)/(alpha_f H_f^(c_f)+H_f^(c_f) alpha_f) !=0,

where H_f^q=Hom_R(x_f,x_f[q]). In degree zero this is fQf, rather than End_A(X_f). Positive Ext is identified with quotient-category Hom by (1). The invertible Fitting summand has zero cone and contributes nothing.

The generation question is also exact:

    thick_R(image E_alpha)=thick_R(x_f).             (8)

One inclusion follows because Cone(alpha_f) is built from x_f. For the reverse inclusion, if alpha_f^N=0, successive octahedral triangles put Cone(alpha_f^N) in thick(Cone alpha_f); the former cone is x_f direct_sum x_f[1]. This proves (8).

In particular, if X_f=0, the image of E_alpha is zero. Since E_alpha belongs to the two perpendiculars, (1) forces E_alpha in add(T). If X_f!=0, E_alpha has a nonzero positive self-Ext group. Thus no reverse adjacent extension (2) is a new nonzero rigid object in the relative category, for any finite-dimensional algebra and any alpha.

If Q is local, its endomorphism alpha is either invertible or nilpotent. Thus the only possibilities are E_alpha in add(T), or c_f=c and a nonzero self-Ext in degree c+1. For nonlocal Q, the apparent lowering of the original top degree can only come from discarding an invertible Fitting summand; the nilpotent operation on the surviving corner raises its own highest degree by one.

## 5. What is still needed to lower the positive-offset branch

Equation (8) avoids an unjustified conclusion from deleting a proper summand. A proper summand X_f might still generate the entire quotient; that is an actual thick-generation question. No independence of presilting classes in K_0, no inference from the number of summands, and no admissibility assumption is used here.

For the proposed mutation to preserve the regular generation condition, x_f must still generate R. If it does, then T direct_sum X_f already generates per(A). Its highest positive self-Ext degree is c_f before mutation, while the middle term E_alpha has degree c_f+1. Thus any improvement comes from a lower-degree generating direct summand already present in X, not from cancellation of its top extension by (2).

If such a generating X_f is fully self-orthogonal, T direct_sum X_f is an actual tilting object represented by a finite-pd module. Its add(T)-coresolution is obtained from the tail by taking the corresponding summand. Here is a direct justification of that passage. Minimal left add(T)-approximations are additive: after applying Hom_A(-,T), they are precisely the projective covers of the finite modules Hom_A(-,T) over End_A(T), and projective covers preserve finite direct sums. Thus minimal approximations of X_e and X_f have direct sum isomorphic to the chosen minimal approximation of X. Each is monic, since the known embedding of the summand into T_i factors through its approximation. Their cokernels split the original cokernel Z. Repeating at each stage decomposes the entire minimal coresolution into the two corresponding summands; Hom(-,T)-exactness is retained at every step. In particular no closure of a noncanonical infinite limit under an idempotent is being assumed.

The argument of HI104 now applies: the tilting equivalence transports T to a projective Wakamatsu module, and nontermination gives the specified right ARC counterexample. This describes an actual sufficient construction for reaching the ARC branch. The existence of such a generating rigid summand is not proved.

The remaining positive-offset problem is therefore not resolved by an arbitrary reverse adjacent extension, including a universal one. These mutations have now been computed with their actual extension classes, their two module actions, their finite-pd and perpendicular hypotheses, and their exact surviving generator. A different successful step would have to produce a generating object beyond this cone construction, or establish the missing lower-degree generating summand. No Wakamatsu counterexample or classical resolution is asserted. No engine run or data output was produced.

## Canonical implications

HI106 records the exact adjacent-extension formula and its surviving
Fitting summand. HI104 supplies the regular-tail and ARC reduction.
The positive-offset branch remains open; no rigid generating summand
has been obtained.
