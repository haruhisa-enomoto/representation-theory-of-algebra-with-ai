# Idempotence, dual annihilation and the truncation obstruction

Date: 2026-09-09T20:05:07+09:00
Agent: /root/fresh_gsc_route; finalized and independently checked by /root; independent audit by /root/fresh_nakayama_route
Status: proved/agent symbolic consequences and a checked generic countertest;
no vanishing theorem and no GSC resolution
Audit: /root/fresh_nakayama_route independently checked Sections 1--3,
including all bimodule orders, unbounded tensor-duality, the truncation
window and the exact projective dimensions of the finite right modules.

Let A be a finite-dimensional algebra over any field. The canonical starting
category uses right modules. Put

    T=DA, n=pd(T_A)=id(_A A)<infinity,
    U=RHom_right-A(T,A),
    F=- tensor_A^L T, G=RHom_right-A(T,-).

The A--A actions on U are target-left multiplication on A and source-right
precomposition using the left A-action on T. The counit complement L is
the object of GSC claim 13. The present test asks whether its genuine
bimodule multiplication and canonical dual annihilation force H^(>0)L=0.

## 1. The exact bimodule identities

Right perfection of T gives natural tensor evaluation

    G(X)=X tensor_A^L U.

The unit on A, with the actual canonical action, gives

    T tensor_A^L U = RHom_right-A(T,T) = A.                (1)

Here the equality is in D(A--A), not just after forgetting actions.
Define

    K=U tensor_A^L T,
    K --evaluation--> A --eta--> L --> K[1].              (2)

The two maps K tensor_A^L K -> K induced by evaluation are isomorphisms:
use (1) on the middle T tensor U and the two adjunction triangle identities.
Consequently tensoring (2) on both sides gives

    K tensor_A^L L=0=L tensor_A^L K,
    L tensor_A^L L=L.                                    (3)

The unit eta supplies the standard idempotent localization monad
X -> X tensor_A^L L. Thus (3) concerns the actual counit complement;
it is not an arbitrary imposed tensor identity.

The same triangle identities give the more specific annihilations

    T tensor_A^L L=0,       L tensor_A^L U=0.              (4)

For the first, T tensor K -> T is the counit evaluated at F(A)=T;
the second is the corresponding unit/counit identity applied to U.

The canonical k-dual of T is the regular LEFT A-module. Derived
tensor-Hom duality therefore turns the first equality in (4) into

    RHom_left-A(L,A)=0.                                  (5)

This is regular duality on the LEFT. It is different from
G(L)=RHom_right-A(T,L)=0, although both hold for this same bimodule.
For (5), a bounded finite right-projective resolution of T is enough
to compute D(T tensor_A^L L)=RHom_left-A(L,DT); DT=A.
The isomorphism remains valid for unbounded L.

For an arbitrary finite-pd exceptional right module M, the analogous
argument gives RHom_left-A(L,DM)=0. Replacing DM by A is precisely
an additional canonical input here.

## 2. What finite injective dimension actually gives on truncations

Forget the right action and regard L as a left A-complex. Its cohomology
is finite-dimensional in every degree and bounded above, by claim 13.
These facts are unaffected by changing the side on which it is viewed.

For every integer s, put B_s=tau^(>=s)L. This is a bounded complex with
finite-dimensional cohomology. The exact truncation triangle is

    tau^(<=s-1)L --> L --> B_s --> tau^(<=s-1)L[1].

Using (5) gives

    RHom_left-A(B_s,A)
        = RHom_left-A(tau^(<=s-1)L,A)[-1].               (6)

Because the low part belongs to D^(<=s-1), its dual belongs to
D^(>=1-s). Hence (6) gives the lower bound 2-s. On the other hand,
B_s belongs to D^(>=s), and A has left injective dimension n; a
bounded injective resolution of A in degrees 0,...,n gives the upper
bound n-s. Therefore

    RHom_left-A(B_s,A) belongs to D^[2-s,n-s].            (7)

This is an exact finite window. It does NOT say that the dual is zero.
In particular, when n=2 it may have one nonzero cohomology group,
in degree 2-s, for each s.

If c=sup H*(L) and Q=H^c(L), then B_c=Q[-c]. Formula (7) specializes to

    Hom_left-A(Q,A)=Ext_left-A^1(Q,A)=0,                 (8)
    Ext_left-A^i(Q,A)=0 for i>n.

At n=2 only Ext_left-A^2(Q,A) remains. For the canonical n=2 top
Q=Ext_right-A^2(T,A) tensor_A T, (8) agrees with the target-side
grade-two condition already proved in the 04:54 canonical note.
It is not an additional source-side vanishing.

Equation (6) locates the truncation error exactly. A finite upper
truncation need not inherit the full orthogonality of L. Its remaining
regular dual is supplied by the omitted tail, shifted by one. The
finite injective dimension bounds the width of this remaining dual;
it supplies neither its zero value nor disappearance of the tail.

## 3. The all-degree obstruction visible in a minimal complex

There is a useful general consequence of (5) which does not use
idempotence. Suppose a nonzero X belongs to D^-(A-mod), all its
cohomology is finite-dimensional, and RHom_left-A(X,A)=0. Choose a
minimal bounded-above complex P of finite left projectives representing
X. Such a complex is obtained from the usual finite projective covers
and removal of contractible summands. If c=sup H*(X), its last nonzero
term is P^c: a higher terminal nonzero term with zero cohomology would
force a surjective radical differential onto a projective, impossible
in a minimal complex.

The complex

    V=Hom_left-A(P,A)

is therefore a bounded-below, acyclic, minimal complex of finite right
projectives, with first nonzero term V^(-c). It computes the derived
dual because P is K-projective. Duality on finite projectives preserves
the radical condition on differentials.

No later term V^(-c+r) can be zero: exactness followed by the radical
condition would then force all earlier terms, including V^(-c), to
be zero. For r>=0 define

    N_r=coker[V^(-c+r-1) -> V^(-c+r)],

where the term preceding V^(-c) is zero. Exactness gives a minimal
finite projective resolution

    0 -> V^(-c) -> ... -> V^(-c+r) -> N_r -> 0.

Its first term is nonzero and all maps are radical, so

    pd_right-A N_r=r.                                   (9)

Thus this nonzero bounded-above regular-orthogonal object already
forces the RIGHT little finitistic dimension to be infinite. The
modules N_r are finite-dimensional; this is not merely a big-module
conclusion.

For the canonical L, (9) reproduces the side and the unbounded finite
projective dimensions already known from the right cosyzygies. Finite
LEFT self-injective dimension bounds the LEFT finitistic dimension;
it does not contradict the RIGHT modules in (9). A proposed
boundedness argument must address this side explicitly.

This observation does not assert that all bounded-above orthogonal
objects are zero, or that an arbitrary finite module is detected by its
regular derived dual. Either claim would require additional input here.

## 4. A genuine idempotent localization with positive cohomology

The generic lemma "a derived idempotent localization with bounded,
degreewise finite cohomology has no positive cohomology" is false.
The following existing finite-pd exceptional-module fixture tests the
actual multiplication, rather than just an unrelated tensor module.

In this subsection only, use LEFT modules for the algebra

    A=k(1 --alpha--> 2 --beta--> 3)/(beta alpha),
    M=S_1, E=End_A(M)=k.

The finite projective resolution 0 -> P_3 -> P_2 -> P_1 -> M -> 0
gives pd M=2 and Ext^(>0)(M,M)=0. Its dual has only degree-two
cohomology Delta=S_3 as a right module. Put

    Q=M tensor_k Delta,
    K'=M tensor_k^L RHom_A(M,A)=Q[-2],
    K' --> A --> L' --> K'[1].

Finite-projective evaluation gives
RHom_A(M,A) tensor_A^L M=k. Consequently the exact counit argument
of Section 1, with the left-module order, gives

    L' tensor_A^L L'=L'.

Nevertheless

    H^0(L')=A, H^1(L')=Q!=0, and no other cohomology,
    Q tensor_A^L Q=Q[2].                                (10)

Thus the ordinary tensor square and first self-Tor of Q vanish,
while its second self-Tor is Q. Even finite global dimension of A
and bounded amplitude of L' do not turn idempotence into top-degree
vanishing. No infinite tail is needed for this generic countertest.

The missing canonical condition is exactly important: M is not DA,
and the corresponding dual annihilation has target DM, not the whole
regular module. The example is not a GSC counterexample and does
not refute a statement retaining (5).

The multiplication check was independently supplied by
/root/fresh_nakayama_route. The previously audited maps and Tor groups are in
`threads/homological-implications/notes/2026-09-09-175548-finite-projective-dimension-and-the-top-evaluation-term.md`,
Sections 4--5. The present agent checked the identification of both
counit-induced multiplication maps and the cone cohomology.

## 5. Exact scope of the outcome

The canonical identities (1)--(5) use the full DA actions. The finite
truncation window (7) and the explicit finite-pd right modules (9)
show what regular dual annihilation currently yields. They give no
contradiction to the allowed one-sided finite injective dimension.

The generic multiplication shortcut is decisively refuted by (10).
The stronger canonical assertion retaining (5), degreewise finite
cohomology, and the finite upper bound has not been proved or refuted.
Replacing L by a finite truncation loses (5) exactly as in (6).
No claim that the negative tail is necessarily infinite is made:
even that would require a further conservativity or amplitude result.

The classical vanishing target remains open.

## Canonical implications

GSC claim 102 records the actual bimodule identities, left regular dual
annihilation and finite truncation window. Claim 13 remains the exact
identification of the positive cohomology with right cosyzygy self-Ext.
The new identities do not prove that those groups vanish. Root checked the
full argument and the side of the finite-pd witnesses; the independent
Nakayama audit covers all bimodule orders, tensor-duality and truncation
shifts. The generic positive-cohomology example fails the canonical regular
dual condition and is not a Gorenstein-symmetry counterexample.
