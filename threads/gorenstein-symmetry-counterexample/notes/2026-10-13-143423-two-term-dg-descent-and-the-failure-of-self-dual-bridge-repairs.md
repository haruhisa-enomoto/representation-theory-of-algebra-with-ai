# Two-term dg descent and the failure of self-dual bridge repairs

Date: 2026-10-13T14:34:23+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: finite-dimensional ordinary Morita contexts from a symmetric
self-orthogonal source, with arbitrary compatible reverse bridges. The
necessary asymmetric dg input is not constructed. GSC remains unresolved.

## 1. Source, conventions, and result

All modules are finite right modules unless specified otherwise, k is any
field, and D=Hom_k(-,k). Use a finite-dimensional symmetric S with a nonzero
self-orthogonal right module N having no projective summands. Put

    G=S direct_sum N,       Gamma=End_S(G),
    W=Hom_S(G,S),           p in Gamma selecting S.

Thus Gamma p=G, pGamma=W, and pGamma p=S. These source hypotheses are
available over k=F_2(q,H_1,H_2) from the source of claim80. That source is
inherited at its recorded evidence status, not re-audited.
For any finite S--Gamma bimodule V and compatible pairings, form

    A=[[Gamma,G],[V,S]].

Write e,f for its upper and lower identities. The pairings are determined
by phi:V->W as in claim80. Set

    M=Vp,       h=phi|_(Vp):M->S.

Compatibility gives m h(n)=h(m)n for all m,n in M. Define the two-term
nonpositive dg algebra

    E_h^0=S,       E_h^(-1)=M,       d(m)=h(m),
    M M=0,         S-actions those of the bimodule M.          (1)

The crossed identity is exactly the Leibniz condition on two degree-minus-
one elements. In particular no projectivity of M on either side is needed
to define (1).

**Theorem.** If id(_A A) is finite, then

    D E_h is perfect as a RIGHT E_h-module,
    D E_h is NOT perfect as a LEFT E_h-module.                (2)

Thus this entire changed-reverse-bridge route must already contain an
asymmetric proper dg algebra of amplitude [-1,0]. If h is injective,
B=S/h(M) is itself an ORDINARY GSC counterexample, in the same orientation:

    id(_B B)<infinity,       id(B_B)=infinity.                 (3)

More generally, if E_h is formal as a dg algebra, the ordinary square-zero
algebra (S/h(M)) semidirect ker(h) is already a GSC counterexample in the
same orientation. In particular, an injective h with an independently known
GSC-symmetric quotient cannot repair the source. None of these asymmetric
inputs is asserted to have been realized by this theorem.

## 2. The actual dg corner and triangular model

Let u:fA->pA be the map represented by 1 in pAf=S, and let

    K=Cone(u),

with fA in degree -1 and pA in degree zero. The dg endomorphism complex
End_A(K) has terms

    degree -1: M,
    degree  0: S direct_sum S,
    degree  1: S.

Its differentials are

    m |-> (h(m),h(m)),        (a,b) |-> a-b.                  (4)

A harmless simultaneous convention change can change the displayed signs.
The diagonal copy of S together with M is a dg subalgebra isomorphic to
E_h. Its inclusion is a quasi-isomorphism: the quotient complex is the
isomorphism (S direct_sum S)/diag(S)->S in degrees zero and one.

Moreover Hom_A(K,eA) is contractible. Its two nonzero terms both identify
with G, and the differential induced by u is the identity. In the other
direction,

    L=Hom_A(eA,K)=Cone(phi:V->W),                            (5)

with V in degree -1 and W in degree zero. It retains its actual left E_h
and right Gamma actions through the subalgebra above.

The object eA direct_sum K generates perf A: eA contains pA and the cone
triangle recovers fA. Its endomorphism dg algebra is quasi-isomorphic to

    T=[[Gamma,0],[L,E_h]].                                  (6)

Indeed, first omit the contractible block Hom_A(K,eA) to obtain a triangular
dg subalgebra; its inclusion is a quasi-isomorphism on each matrix block.
Then restrict the lower diagonal from End_A(K) to E_h. This is again a dg
subalgebra and a quasi-isomorphism, leaving the other three complexes
unchanged. Consequently perf A and perf T are dg Morita equivalent.

This construction identifies the ACTUAL corner and off-diagonal kernel.
It is not a replacement based only on the cohomology dimensions of K.

## 3. A one-sided dual-perfection lemma for triangular dg algebras

We record the elementary lemma used on (6). Let Gamma and E be proper dg
algebras, let L be a proper E--Gamma dg bimodule, and form

    T=[[Gamma,0],[L,E]].

Right T-modules are triples (X,Y,alpha), with X a right Gamma-module,
Y a right E-module, and alpha:Y tensor_E^L L->X. The representables and
dual representables are

    P_Gamma=(Gamma,0),       P_E=(L,E),
    I_Gamma=(D Gamma,D L),   I_E=(0,D E).                    (7)

The structure map of I_Gamma is the actual evaluation
D L tensor_E^L L->D Gamma; the suppressed maps of P_E and I_E are the
identity and zero, respectively.

**Lemma.** If D T is perfect as a right T-module, then D E is perfect
as a right E-module. If also D E is perfect as a LEFT E-module, then
D Gamma is perfect as a right Gamma-module.

**Proof.** Both objects I_Gamma and I_E in (7) are right-perfect under the
hypothesis. Restriction to the E component preserves perfect objects,
since it sends P_Gamma to zero and P_E to E. This proves right perfection
of D E.

Left perfection of D E implies

    E belongs to thick(D E) in the right E-derived category: (8)

apply field duality to a finite construction of the left D E from left
E. The inflation functor Y|->(0,Y) is exact. Since (0,D E) is already
perfect over T, (8) makes (0,E) perfect over T. The triangle

    (L,0) -> (L,E) -> (0,E)

then makes (L,0) perfect over T.

For precision, a perfect T-object supported only at Gamma is perfect over
Gamma. The exact derived functor

    (X,Y,alpha) |-> Cone(Y tensor_E^L L -> X)

takes P_Gamma to Gamma and P_E to zero, and takes (X,0) to X. Hence it
sends perfect objects to perf Gamma. Applying it to (L,0) proves that
L is right Gamma-perfect.

Now restriction to the Gamma component also preserves perfect objects:
it takes the two representables to Gamma and L, both perfect. Applied
to I_Gamma it proves right Gamma-perfection of D Gamma. QED.

The same argument gives an exact finite-side test, useful if E is not
Gorenstein on both sides. Namely, D T is right-perfect if and only if all
four conditions hold:

    D E in perf E,                 D L in perf E,
    D E tensor_E^L L in perf Gamma,
    Cone(D L tensor_E^L L -> D Gamma) in perf Gamma.         (9)

Here perf E means RIGHT perfect modules, and the last map is the actual
evaluation. To see both directions, for each I in (7) use the triangle

    (Y tensor_E^L L,Y) -> (X,Y) ->
        (Cone(Y tensor_E^L L->X),0).

For I_E the final Gamma object is (D E tensor_E^L L)[1]; for I_Gamma it
is the last object in (9). The first term is perfect exactly when the
specified Y is perfect, for the implications being used here. The exact
Gamma functor above and E restriction prove necessity; induction and
inflation on representables prove sufficiency.

## 4. Descent for the ordinary source bridge

For a proper dg algebra B, D B is right-perfect precisely when perf B has
a right Serre functor, given by - tensor_B^L D B. This follows from the
natural finite-perfect duality

    D Hom(X,Y)=Hom(Y,X tensor_B^L D B).

Representability for the generator gives the converse. Thus existence of
this right Serre functor, or equivalently right perfection of D B, is
invariant under the dg Morita equivalence in Section 2.

Assume id(_A A)<infinity. Then D A is right-perfect, so D T is
right-perfect for (6). Section 3 gives right perfection of D E_h.
If D E_h were also left-perfect, the same lemma would make D Gamma
right-perfect, contrary to the established source obstruction

    id(_Gamma Gamma)=infinity.                             (10)

One can obtain (10) directly from claim80 by taking V=W with its natural
pairings: the resulting context is End_S(G direct_sum S), Morita
equivalent to Gamma, and V_Gamma is projective. The inherited finite-
right-pd bridge obstruction gives both regular dimensions infinite.
This uses the existing constructing-agent result, without a new audit.
This proves (2).

If h is injective, the dg algebra map E_h->S/h(M), zero on degree -1,
is a quasi-isomorphism. Hence (2) becomes right perfection and left
nonperfection of D B for this ordinary quotient B, which is exactly (3).
In particular, if phi:V->W is an injective sub-bimodule inclusion, then
h is injective and B=S/(Vp). A successful SUBMODULE deletion would already
give a smaller ordinary counterexample at this quotient.

The result does not say that h must be noninjective in every possible
counterexample. It says that the injective case cannot create asymmetry
without already exhibiting it in the indicated ordinary quotient.

### 4.1 Formal corners also descend to ordinary counterexamples

We need the following grading fact. Let C be a finite-dimensional
nonpositively graded algebra with ZERO differential, and let Z be a finite
graded module, also with zero differential. Then

    Z is dg-perfect iff its underlying ungraded module has finite pd. (11)

Here is a proof, included to distinguish this from an unjustified general
forget-the-differential argument. The graded radical is
J=rad(C^0) direct_sum C^<0; it is also the ordinary radical. Take a minimal
graded projective resolution P_i->Z. Forgetting the grading preserves its
minimality and exactness. Its direct-sum totalization is a dg projective
resolution. To check convergence, choose an upper bound b for the internal
degrees of Z. Since C is nonpositive, the homogeneous generators of every
P_i have internal degree at most b, and after totalization at most b-i.
Thus only finitely many resolution degrees occur in any fixed total degree.

Tensoring this resolution with the semisimple degree-zero algebra C/J
kills all differentials by minimality. If Z is dg-perfect, its derived
tensor with C/J has finite-dimensional TOTAL cohomology. Hence only finitely
many P_i can be nonzero, proving finite ordinary pd. Conversely a finite
ordinary pd makes this same minimal graded resolution finite, and its
finite totalization proves dg-perfection. The proof on the other side is
identical.

Now suppose E_h is formal. Its cohomology algebra, with zero differential,
is

    C=B direct_sum K[1],       B=S/h(M),       K=ker(h),      (12)

with square-zero negative ideal. The B-actions on K are well defined:
the crossed identity shows that h(M) annihilates ker(h) on both sides.
Formality and proper dg duality transport (2) to D C. On forgetting
grading, the one-sided graded duals are ordinary dual modules, possibly
twisted by the grading sign automorphism under different standard sign
conventions; such a twist does not change finite pd. Applying (11) on
both sides shows that the ordinary ungraded algebra

    C_flat=B semidirect K,       K^2=0,                     (13)

has finite left and infinite right regular injective dimension. Thus a
formal successful corner already supplies an ordinary counterexample,
without the Gamma bridge or an additional dg-to-ordinary enlargement.
Its dimension is dim(S)+dim(M)-2 dim(h(M)), less than dim(A).

This transfer requires dg ALGEBRA formality, not merely a splitting of
the underlying cochain complex or knowledge of its two cohomology modules.
In particular it cannot be applied to arbitrary E_h by forgetting d=h.

## 5. A genuine nonzero-pairing family with a self-dual dg corner

We tested the following way to build the auxiliary finite side into the
construction. It permits arbitrary two-sided ideals I of S; put

    B=S/I,        M=I direct_sum D B,
    h(i,lambda)=i,                                      (14)

where the actions on D B factor through B. This is a crossed bimodule:
for m=(i,lambda) and n=(j,mu), both m h(n) and h(m)n equal (ij,0).
The pairing is nonzero whenever I is nonzero.

It has the explicit dg quasi-isomorphism

    E_h -> B direct_sum D B[1],                         (15)

given by the quotient S->B in degree zero and projection M->D B in
degree -1. The target has zero differential and square-zero product on
D B[1]. The kernel of (15) is the contractible complex I->I.

The target in (15) is a graded trivial extension with a nondegenerate
homogeneous Frobenius pairing, obtained from the functional
(b,lambda)|->lambda(1). Therefore its field dual is a shifted rank-one
free module on each side, up to the usual harmless graded action twists.
In particular it is perfect on BOTH sides, regardless of whether the
ordinary quotient B is itself Gorenstein. The same holds for E_h.

These crossed data really extend to an ordinary source bridge. Set

    V=M tensor_S W,
    phi(m tensor w)=h(m)w.                              (16)

Then Vp=M and the induced h is exactly (14). Compatibility follows from

    m w(g) h(m') = h(m) w(g) m'

in M, which is the crossed identity applied to m w(g) and m'. Thus (16)
and the standard formulas mu(g,v)=g phi(v), nu(v,g)=phi(v)(g) define an
actual finite-dimensional ordinary algebra A_I, not just module data.
No tensor exactness or side-projectivity is assumed in defining it.

By Section 4, A_I cannot have finite left regular injective dimension.
Its right regular dimension is infinite by the inherited coinduction
result of claim80. Consequently, for every I,

    id(_A_I A_I)=id((A_I)_A_I)=infinity.                 (17)

This is why deliberately making the new dg corner self-dual does not
solve the finite-side problem: it forces the old Gamma dual to be perfect,
which is impossible. This family is not a successful one-sided repair.

## 6. Exact remaining construction problem

A reverse bridge that genuinely creates the required finite side must
have a non-Gorenstein two-term dg corner E_h with the one-sided pattern
(2), and its actual gluing kernel L must satisfy all four tests (9).
In the injective case, its ordinary quotient already solves GSC; more
generally a formal corner yields the ordinary square-zero counterexample
of Section 4.1. The self-dual family of Section 5 is closed uniformly,
not awaiting a larger resolution computation.

The independent finite-host localization route still has its two tests
U^a tensor Delta=0 and W tensor Delta!=0 from claim85. No particular
corrected return has met them. The E_h in this note is the dg corner of
an ORDINARY bridge, not the denominator algebra of that other route.
There is no identification of those two coefficient algebras here.

No QPA calculation, bounded resolution search, or data output supports
this note; its conclusions are the displayed constructing-agent proofs.
No finite regular side or ordinary GSC counterexample has been obtained.

## Canonical implications

Add the two-term dg descent theorem as claim86 and link its ordinary
quotient/formal-corner consequences and the failed self-dual family from
the active map.
Claim80's existing obstructions remain valid, but the unclassified
nonfaithful/nonprojective-action cases now also face this exact dg dual
perfection test. The goal remains active and unresolved.
