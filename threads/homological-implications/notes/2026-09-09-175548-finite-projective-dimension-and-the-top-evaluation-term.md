# Balanced actions and the degree-two counit obstruction

Date: 2026-09-09T17:55:48+09:00
Agent: /root/fresh_nakayama_route; /root; /root/fresh_gsc_route; /root/fresh_arc_route
Status: proved/agent for the action identifications, spectral constraints and countertest; the tensor vanishing remains open
Provenance: /root/fresh_nakayama_route derived the action identifications and spectral constraints; /root supplied the three-vertex countertest and its higher self-Tor calculation. The lead and /root/fresh_gsc_route independently checked the complete argument; /root/fresh_arc_route audited the derived setup and tensor constraints.

## 1. Conventions and the actual tensor

Let T be a finite left Wakamatsu tilting A-module with pd_A T<=2.
For the derived arguments use the standard bimodule convention

    B=End_A(T),   S=Bop,   _A T_S,
    A=End_S(T).

The original obstruction is E tensor_B T, where
E=Ext_B²(T,B) has its right B-action from the TARGET B. Set

    U=RHom_A(T,A),       Delta=H²(U)=Ext_A²(T,A).

Here U and Delta have left S-actions from the SOURCE T and right
A-actions from the TARGET A. Under the Wakamatsu double-centralizer
and self-orthogonality axioms, there are natural identifications

    RHom_B(T,B) ~= RHom_A(T,A),
    E tensor_B T ~= T tensor_S Delta.                (1)

In the first line, turn the target-right-B action on the left into
a left S-action. The right A-action on the left comes from the
source T. This line is an identification with these exchanged source
and target actions, not an identification of the two regular target
actions.

Here is a concrete check. For a finite A-projective resolution P of T,
Hom_A(P,T) is a finite add(_B T)-coresolution of B. Applying
Hom_B(T,-), whose higher Ext vanishes on add(_B T), computes
RHom_B(T,B). The adjunction

    Hom_B(T,Hom_A(P_i,T)) ~= Hom_A(P_i,End_B(T))
                            = Hom_A(P_i,A)

gives the underlying right A-complex U. An endomorphism b of _A T
lifts to a chain endomorphism of P. Precomposing with this lift gives
a map of the B-coresolution restricting at B to right multiplication
by b. Under the adjunction, it is precisely the source action of b on
Hom_A(P,A). Precomposing the outside T by a in End_B(T)=A instead
becomes target-right multiplication by a on Hom_A(P,A). This verifies
both actions in (1), including their compatibility. A functorial bar
resolution gives strict commuting actions if a derived bimodule model
is wanted; the finite resolution suffices to check the induced Ext actions.

It is therefore essential not to replace the obstruction by
Delta tensor_A T. That different tensor does vanish below.

## 2. The top cohomology of an actual derived counit

Sections 2–4 use only finite projective dimension and self-orthogonality
of T. They remain valid without Wakamatsu balancedness, except for the
identification of Q with E tensor_B T in (1), which uses Section 1.

Let

    F=T tensor_S^L U,
    K -> F -> A -> K[1]                              (2)

be the fiber triangle of the derived evaluation counit. Since T is
perfect over A and self-orthogonal, tensor with T is fully faithful
from D(S) into D(A): its adjunction unit is an isomorphism on S and
then on its localizing closure, because RHom_A(T,-) preserves
coproducts. Applying RHom_A(T,-) to the counit consequently gives

    RHom_A(T,K)=0.                                  (3)

U has cohomology only in degrees 0,1,2. Resolving it over S by a
bounded-above complex of finite projectives shows that F and K have
finite-dimensional cohomology in each degree and no cohomology above
degree 2. They need not be bounded below.

The hyper-Tor spectral sequence

    E2^(-p,q)=Tor_p^S(T,H^q U) => H^(q-p)(F)

has a permanent top edge at (p,q)=(0,2). Its outgoing differentials
would have positive first coordinate, and its incoming differentials
would start above q=2. Therefore

    Q := T tensor_S Delta = H²(F)=H²(K).             (4)

Together with (1), this is exactly the previously identified
E tensor_B T. It is an actual cohomology module, not an Euler
multiplicity. In particular Q lies in Fac(add T) as a left A-module.

## 3. What the finite-pd hyper-Ext sequence forces

Compute (3) by the finite A-projective resolution of T. The resulting
hyper-Ext sequence has only three columns p=0,1,2:

    E2^(p,q)=Ext_A^p(T,H^q K) => 0.

Only d2 can be nonzero; it runs from (0,q) to (2,q-1). The finite
column width makes convergence legitimate even if K is unbounded
below. The middle column survives, so for every integer q,

    Ext_A¹(T,H^q K)=0,
    d2: Hom_A(T,H^q K) ~= Ext_A²(T,H^(q-1) K).        (5)

The second line is an isomorphism because both its kernel and
cokernel must vanish on the abutment. At the top q=2 and at q=3,
this gives

    Ext_A^{>0}(T,Q)=0,
    Hom_A(T,Q) ~= Ext_A²(T,H¹K).                     (6)

If Q is nonzero, its membership in Fac(add T) implies Hom_A(T,Q)
is nonzero. Thus the d2 in (6) is necessarily nonzero, H¹K is
nonzero, and the proposed top-edge detection is cancelled by a
specific actual Ext² group in the adjacent cohomology module.
This is an unavoidable cancellation conditional on Q nonzero,
not just a possible location for a differential.

Balancedness gives the identification (1), but the arguments here
do not give finite projective dimension for H¹K, a filtration by
known Ext-acyclic modules, or vanishing of Ext_A²(T,H¹K).
Even H¹K=H¹F is not automatic: the counit triangle gives

    0 -> coker[H⁰F -> A] -> H¹K -> H¹F -> 0.          (7)

No surjectivity of H⁰F->A is assumed. The [hereditary countertest](2026-09-09-175548-derived-evaluation-and-regular-biduality.md)
with a non-generator classical tilting module also shows why its
image must not be identified with the ordinary trace of T in A.

## 4. Additional consequences of actual finite projective dimension

Finite pd_A T gives a valid evaluation on the OTHER tensor side:

    U tensor_A^L T ~= RHom_A(T,T) ~= S               (8)

as S-bimodules. This is termwise Hom--tensor evaluation on the finite
A-projective resolution P. It does not assert F~=A.

The top two edges of the spectral sequence for (8) imply

    Tor_0^A(Delta,T)=Tor_1^A(Delta,T)=0.              (9)

Indeed q=2 is the highest row, p=0,1 admit no outgoing or incoming
differentials, and their total degrees are 2 and 1, where (8) has
zero cohomology. The degree-zero equality also follows directly from
the top-Ext right-exactness and Ext_A²(T,T)=0.

Put V=T tensor_S^L Delta, so H⁰V=Q and V is concentrated in
nonpositive degrees. By associativity and (9),

    V tensor_A^L T
       ~= T tensor_S^L(Delta tensor_A^L T)

has cohomology only in degrees <=-2. Its hyper-Tor sequence at the
top two edges consequently gives

    Tor_0^A(Q,T)=Tor_1^A(Q,T)=0.                     (10)

Apply the same argument to

    Q tensor_A^L V ~= (Q tensor_A^L T) tensor_S^L Delta.

The right side lies in degrees <=-2, while H⁰V=Q and V has no
positive cohomology. Thus

    Tor_0^A(Q,Q)=Tor_1^A(Q,Q)=0.                     (11)

These are genuine extra finite-pd constraints on the obstruction,
but do not say Q=0. The spectral sequences converge in the stated
degrees: all complexes involved are bounded above, so only finitely
many entries contribute to any fixed total degree.

One also has Hom_(Aop)(Q,A)=0 for the right A-action. If Delta is
nonzero, it is the cokernel of P1*->P2* in a finite projective
resolution of T. Hence

    Hom_(Aop)(Delta,A)=ker[P2**->P1**]=0.

As a right A-module Q is a quotient of finitely many copies of Delta,
so the same vanishing holds for Q. No general right Ext¹-vanishing
for Q is asserted.

The argument for (9)--(11) works for the top Ext Delta_n of any
finite-pd self-orthogonal T with n=pd_A T>=2: the two top edges have
positive total degrees n and n-1, so the same Tor_0,1 vanishings hold.
The clean neighboring-cohomology isomorphism (5) is specific to the
three-column, degree-two situation.

## 5. Explicit finite-pd countertest without balancedness

The root supplied the following example; all maps and groups were
independently checked here. Let A be the path algebra of

    1 --alpha--> 2 --beta--> 3,     beta alpha=0,

using left representations and P_i=Ae_i. Let T=S_1. There is a
minimal projective resolution

    0 -> P3 -> P2 -> P1 -> T -> 0,

where P3->P2 sends e3 to beta and P2->P1 sends e2 to alpha.
Thus pd_A T=2, End_A(T)=k and Ext_A^{>0}(T,T)=0.
The algebra admits its usual positive path-length grading.

Dualizing into A gives

    e1A -> e2A -> e3A,
    e1 |-> alpha,      e2 |-> beta, alpha |-> 0.

The first map is injective and the middle kernel equals its image.
The last cokernel is the right simple S_3. Thus U has only
H²(U)=S_3, and with S=k,

    F = T tensor_k S_3[-2].

Forgetting the right A-action, this is T[-2]. Its counit is the
nonzero universal Ext² class in Ext_A²(T,A)=k: under the adjunction
it is the identity of U. The fiber therefore has

    H¹K=A,    H²K=T,
    RHom_A(T,K)=0,
    d2:Hom_A(T,T)=k -> Ext_A²(T,A)=k an isomorphism.

This realizes the exact cancellation in (6), using actual finite
projective dimension and self-orthogonality. The top A-bimodule
Q=S_1 tensor_k S_3 is nonzero and satisfies (9)--(11); for example,
Tor_i^A(S_3(right),S_1(left)) is k for i=2 and zero otherwise.
Consequently

    Q tensor_A^L Q ~= Q[2],
    Tor_2^A(Q,Q)=Q nonzero,

while its Tor in degrees 0,1 and above 2 is zero. Ordinary tensor-square
zero therefore does not make the derived tensor powers vanish: the
higher self-Tor returns the same nonzero bimodule with a shift.

The failed hypothesis is balancedness: A->End_k(T)=k is not an
isomorphism. T is not faithful and cannot have an add(T)-coresolution
of A. It is therefore not Wakamatsu tilting. In particular, here
Ext_B²(T,B)=0 because B=k, so this example's nonzero Q must NOT be
identified with E tensor_B T. That identification specifically uses
the missing double-centralizer condition in (1).

The example shows that finite pd, self-orthogonality, positive
gradings, the top Tor vanishings and an actual acyclic hyper-Ext
sequence do not remove the cancellation on their own. A proof for
Wakamatsu tilting must exploit the balanced bimodule condition beyond
the action identification already used above.

## Outcome

The Wakamatsu tensor vanishing E tensor_B T=0 is not proved or
refuted. The completed discriminator is the action-correct top
cohomology description (4), the forced nonzero d2 (6) if the tensor
survives, and the explicit finite-pd nonbalanced model of that
cancellation. No additional finite-pd or filtration control of H¹K
was obtained. No algebra-engine computation or data output was produced, and no
publication-novelty assertion is made.

## Canonical implications

For the [earlier syzygy identity](2026-09-09-173121-self-orthogonal-cancellation-and-a-degree-two-obstruction.md),
the unresolved tensor is now identified with the top cohomology of an
actual derived counit fiber. A nonzero value forces the explicit adjacent
d₂ cancellation, even though the top term has vanishing ordinary tensor
square and first self-Tor. The countertest retains finite projective
dimension but fails balancedness, so it is not a Wakamatsu counterexample.
Claim 88 records the reusable constraints. No allocation or resolution is added.
