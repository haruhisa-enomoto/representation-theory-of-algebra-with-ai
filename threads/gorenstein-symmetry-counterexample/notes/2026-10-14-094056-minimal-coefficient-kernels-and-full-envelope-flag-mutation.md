# Minimal coefficient kernels and full-envelope flag mutation

Date: 2026-10-14T09:40:56+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: actual finite module constructions and ordinary flag algebras. No
one-sided finite regular dimension or GSC counterexample is obtained.

## 1. A minimal relative cover constructs the projective-free coefficient

This makes the projective-free input of the
[preceding checkpoint](2026-10-14-082943-fourfold-augmentation-congruences-and-positive-coefficient-obstructions.md)
more concrete. Work with LEFT modules over a finite-dimensional symmetric
algebra R. Let U have no projective direct summand, let g:U→Y be an actual
module map, and set C=coker g with quotient π:Y→C.

Take a minimal projective cover q:Q→C and lift it to a map ℓ:Q→Y, so
πℓ=q. Define

    h=(g,ℓ):U⊕Q→Y,       F=ker h.                    (1)

The map h is onto. Indeed ℓ covers the quotient C and g covers its kernel.
The construction retains a short exact sequence with its actual maps,
not only its stable Euler class.

We claim F has no projective summand. Over a symmetric algebra a module
has no projective summand exactly when soc(R) annihilates it. To see the
nontrivial direction, a nonzero action of an indecomposable-projective
socle gives a map Re_i→M nonzero on its essential simple socle. The map is
injective and splits because Re_i is injective. This detects a projective
summand. The assertion extends across the finitely many projective types.

For (u,z) in F, applying π to h(u,z)=0 gives q(z)=0. Minimality gives
ker q⊂rad Q, so the Q-projection of F is in rad Q. Now soc(R) kills both
U and rad Q. It therefore kills F, proving the claim.

In the stable category, the triangle of (1) is the fiber triangle of the
same map g:U→Y, since Q is projective. Replacing Q by any other projective
term giving a surjection U⊕Q'→Y yields the same stable fiber. Over a
self-injective finite-dimensional algebra stable isomorphism identifies
projective-free parts by Krull--Schmidt. Thus (1) is precisely the
projective-free part of the original kernel construction, up to an actual
module isomorphism. No choice of a numerical Cartan correction is involved.

### Application to the source coefficient

Take R=E_0^e, U=U_(H_1)⊕U_(H_2), and the actual twist maps

    g=(g_(H_1),g_(H_2)):U→Y.

The twists fix vertices. They are projective-free as E_0-bimodules:
soc(E_0^e)=soc(E_0)⊗soc(E_0)^op annihilates a twisted regular bimodule,
since soc(E_0) lies in rad(E_0) and its square is zero. Here E_0 has no
semisimple block. Formula (1) therefore produces F_min directly.

Y, U and Q are projective on each E_0-side. The exact sequence (1) splits
separately on those sides, so F_min is also projective on each side. Its
maps to the two branches are the restrictions of the coordinate
projections U⊕Q→U_(H_i). These are the maps to use in rebuilding Λ, S and N.

It is important to cover coker g, not merely to take a minimal cover of Y.
The two twist maps may already supply some of the top of Y.

## 2. Computing H_min needs a top quotient, not a decomposition of F

Use the all-free finite representative Y from the preceding note, so

    dimmat Y=-4T+t T·11^t·T                           (2)

for an integer t. Let Q_0 be the four-by-four matrix of multiplicities in
the projective cover Q in (1), using projectives E_0 e_i⊗e_j E_0. Then

    dimmat F_min=2T+T Q_0 T-dimmat Y
                =6T+T(Q_0-t·11^t)T.

Consequently

    H_min=Q_0-t·11^t.                                (3)

The entry (Q_0)_(i,j) is the corresponding dimension of top_(E_0^e)(C).
It can be obtained from the actual top map of g:

    top C = coker(top U --top g--> top Y).            (4)

Since each U_(H_i) has bimodule top supported on the four diagonal simple
types, the image in (4) is diagonal. Its rank at each such type is at most
two. Off-diagonal components of top Y are unchanged. The ranks still
require the ACTUAL maps g_(H_i); the nonzero evaluation at X_0 does not
by itself determine their maps on bimodule tops.

This gives a finite, action-preserving way to calculate the coefficient
class needed for the ninth-cosyzygy input. Neither Q_0 nor H_min for the
full two-factor source has yet been calculated here.

## 3. Do not replace the factors by stable representatives before tensoring

There is a relevant construction boundary. The full source uses

    I=E_0⊗_(C_0⊗C_0)^L E_0,

obtained by tensoring the two actual one-factor induction complexes BEFORE
taking a stable bimodule representative.

External tensor product does not in general descend to the two separate
stable module categories. If P is nonzero projective over a finite algebra
A and V is nonprojective over B, then P⊗_k V is not projective over A⊗B:
restriction to B of a projective A⊗B-module is projective, whereas its
restriction here is a nonzero direct sum of copies of V.

Thus replacing one factor by a stably isomorphic module discards a
projective-factor correction whose tensor with the other factor can remain
nonperfect. Taking two one-factor stable modules and a final cosyzygy is
not a justified substitute for Y. The full tensor complex, including its
mixed projective-factor terms and attaching maps, must be retained when
using (3)--(4). Smaller factor complexes can still be used to construct
that actual total complex.

## 4. A full-envelope flag has an explicit tilting complex

The following strengthening is independent of self-orthogonality of a
source witness. Let S be finite-dimensional symmetric over k, let 0≠M be
a finite RIGHT S-module, and let

    0→M --i--> J --π--> C→0

be its injective-envelope sequence. Let e be an idempotent such that

    J∈add(eS).                                       (5)

Use the ordinary flag algebra

    B_flat=[[S,0],[M,k]],
    U=(eS,0)⊕(J,k,i),       F=End_(B_flat)(U).

Let a,f be the F-idempotents selecting the old and new summands,
respectively. Put E=eSe and let k_ε be the RIGHT augmentation simple.
All multiplication conventions are composition, as in the earlier flag
notes.

There is an actual exact sequence of right F-modules

    0→K→fF→k_ε→0,
    K=Hom_(B_flat)(U,(J,0))∈add(aF).                  (6)

The injection is induced by (J,0)→(J,k,i); the quotient records the scalar
on the new k-component. The membership in add(aF) uses exactly (5).
Hence pd(k_ε)≤1 and Ext_F^1(k_ε,k_ε)=0.

Also Hom_F(k_ε,aF)=0. A potential such map is represented at the new
component of aF by a map gπ:J→eS with g:C→eS. Annihilation by all old-to-new
maps v:eS→J says gπv=0 for every v. Those maps generate J under (5), so
gπ=0 and then g=0.

Applying Hom_F(-,aF) to (6) gives, with the actual restriction map,

    Ext_F^1(k_ε,aF)
      =coker(Hom_S(C,eS) --(-)π--> Hom_S(J,eS))
      =Hom_S(M,eS)≅D(Me).                            (7)

The last equality is symmetric trace duality and is natural for the
left E-action. Exactness of the restriction onto Hom_S(M,eS) uses
injectivity of eS over S.

In cohomological grading form the two-term perfect object

    T_flag=aF⊕k_ε[-1].                               (8)

The computations above show Hom(T_flag,T_flag[r])=0 for r≠0:
the only cross-Hom from k_ε[-1] to aF is (7), in degree zero; all Hom from
aF to shifts of k_ε vanish because k_ε a=0. Sequence (6) shows that (8)
generates every projective F-module. It is therefore a tilting complex,
with its actual ordinary end algebra

    End(T_flag)=[[E,D(Me)],[0,k]].                    (9)

The dg endomorphism algebra of a finite projective model of (8) has
cohomology only in degree zero. Its degree-zero truncation gives the
ordinary algebra in (9), so the tilting equivalence does not require an
unrealized dg-to-ordinary step.

## 5. Both regular dimensions of these flags are determined

A derived equivalence of finite-dimensional algebras preserves separately
the finiteness of the two regular injective dimensions. Here is the
relevant reason, rather than an appeal only to two-sided Gorensteinness.
It preserves perfect complexes and bounded complexes of injectives.
The latter follows from the natural duality

    D Hom(P,X)=Hom(X,νP)

for a perfect P, where νP=D Hom(P,A); transporting this representing
property transports the bounded injective category. The two finiteness
conditions are respectively the inclusions

    K^b(inj A)⊂K^b(proj A),
    K^b(proj A)⊂K^b(inj A).

Thus both inclusions, separately, are preserved.

Write V=Me and consider the upper triangular algebra T=[[E,DV],[0,k]]
from (9). E is symmetric. Its new-vertex injective is

    I_f=(V,k,evaluation),

and there is an actual injective-envelope sequence

    0→(0,k)→(V,k,evaluation)→(V,0)→0.                (10)

The embedding X↦(X,0) of right E-modules is exact and preserves injectives;
using such an injective resolution also shows that the injective dimension
of (V,0) over T equals that of V over E.

If V is nonprojective, it has infinite injective and projective dimensions
over symmetric E. Sequence (10) makes the new projective (0,k) have
infinite right injective dimension. For the other side, restriction to E
sends every right T-projective to an E-projective. Its value on I_f is V,
so I_f cannot have finite right projective dimension. Hence

    V nonprojective ==> id(_T T)=id(T_T)=∞,
                         id(_F F)=id(F_F)=∞.          (11)

Under (5), V is projective if and only if M is projective, equivalently
M=J. For the only nontrivial implication, suppose Me is projective over
E. Its inclusion in Je splits. A complementary E-idempotent of Je lifts
to an S-idempotent of J, since J∈add(eS). Restriction identifies
Hom_S(M,J) with Hom_E(Me,Je), by symmetric trace duality for targets in
add(eS). The lifted idempotent therefore kills M. Essentiality of M in J
forces it to be zero. Thus Me=Je. Now Ce=0; but C is a quotient of the
eS-generated module J, so C=0 and M=J.

If M=J, the flag is directly the ordinary lower triangular algebra

    [[E,0],[Je,k]],

with its nonzero right E-projective coefficient. Its two regular injective
dimensions are exactly one. For the upper triangular opposite, (10) has
injective cokernel, giving the right bound one. The old injectives have
length-one projective resolutions induced from their E-projectives, and
the new injective has one because V is E-projective; this gives the left
bound one. The new projective in (10) is not injective when the coefficient
is nonzero, so the algebra is not self-injective. Both bounds are sharp.

We obtain the complete statement

    J∈add(eS), M≠0:
      M projective     ==> regular dimensions (1,1);
      M nonprojective  ==> regular dimensions (∞,∞).  (12)

The exact value one in the first case comes from the displayed triangular
flag, not from asserting that a derived equivalence preserves numerical
injective dimensions.

## Canonical implications

The projective-free coefficient in the ninth-cosyzygy input can be built
by the minimal cover (1) of the actual cokernel of the two twist maps.
Its required correction matrix is (3), determined by the top quotient (4).
The full two-factor calculation is still missing; one-factor stable
representatives cannot replace it.

For the cosyzygy flags in the preceding checkpoint, every n≡2 modulo 3
has J_n∈add(eS) and a nonprojective M_n. Formula (12) now proves BOTH
regular infinities for that stratum. This strengthens the former handed
findim guard by an explicit tilting complex and injective sequence; it is
not a reversal of the handed finitistic-dimension implication. It does
not settle the n=9 input, whose envelope has an omitted projective type.

No finite side or GSC counterexample is established. All new results here
have agent-proof provenance. Exploratory one-factor finite-field QPA
calculations were kept in scratch and are not used as evidence for these
proofs or for the full source over F₂(q).
