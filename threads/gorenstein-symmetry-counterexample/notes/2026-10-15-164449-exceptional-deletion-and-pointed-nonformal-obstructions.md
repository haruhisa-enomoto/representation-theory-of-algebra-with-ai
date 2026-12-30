# Exceptional deletion and pointed nonformal obstructions

Date: 2026-10-15T16:44:49+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: the pointed simple-left crossed family of claim139, over every field.

## 1. Setup and conclusions

Use traversal-order paths and the notation of the
[pointed-family note](2026-10-15-155654-rank-one-complexes-and-pointed-simple-negative-rows.md):

    S=k(0 --a_0,...,a_(m-1)-->1 --b-->2 --c-->0)/(ca_i), m≥1,
    a=a_(m-1), B=S/(ab), L=the left simple at2,
    M=kx⊕ky⊕(L⊗N), h(x)=ab, h(y)=abc,
    xc=y, cx=n, cy=nc, n∈Ne_2,
    E=(M→S), A=[[S,S],[M,S]].

The left radical kills L⊗N, whose right action is the given right
B-action on N. The remaining primitive radical actions vanish. All
modules and algebras are finite-dimensional over the field k.

Three additional restrictions now hold.

1. If c:Ne_2→Ne_0 is an isomorphism, BOTH ordinary regular dimensions
   are finite exactly when b:Ne_1→Ne_2 is also an isomorphism. Every
   other input in this branch has BOTH dimensions infinite, for every
   point n. In particular every nonformal input with invertible c is
   excluded in both orientations.
2. If N has e_2B as a direct summand, then id(A_A)=∞, independently
   of n and of the complementary summand. The left regular dimension
   is not classified by this assertion.
3. Either finite regular side requires

       dim Ne_0=dim Ne_1,  or  dim Ne_0=dim Ne_1+2.          (1)

These are theoretical statements; no bounded resolution computation
is used in their proofs. No counterexample is established.

## 2. Deleting an exceptional object preserves either finite-dual condition

Here is the categorical fact needed below. Let T be a proper dg algebra
and X an exceptional object of Perf(T), on either consistently chosen
module side. Exceptional means RHom_T(X,X)≃k. Suppose a proper dg
algebra C models the Verdier quotient by thick(X). Then

    DT perfect on either chosen side ⇒ DC perfect on that side. (2)

The assertion concerns each side separately; it does not assume that
either Serre functor is an equivalence.

Indeed, properness makes both RHom_T(X,-) and D RHom_T(-,X) finite
k-complexes on perfect objects. They give the right and left adjoints
to the inclusion of thick(X)≃Perf(k). The two orthogonal complements

    U={Y:RHom_T(Y,X)=0}, V={Y:RHom_T(X,Y)=0}

both model the quotient and hence are equivalent. The inclusion of U
has a right adjoint: it is the first term in the triangle obtained from
the left projection onto thick(X). Dually, the inclusion of V has a
left adjoint. A right Serre functor on Perf(T) restricts to U by applying
that right adjoint after the ambient functor. A left Serre functor
restricts to V by the corresponding left adjoint. Transfer across
U≃V gives both separate implications for the quotient.

For a proper dg algebra, existence of the relevant one-sided Serre
functor on perfect modules is exactly perfection of its dual on the
corresponding side: derived tensor with the dual represents the dual
Hom pairing, and the opposite category gives the other condition.
This proves (2). In particular, two nonperfect duals in the exceptional
quotient force two nonperfect duals in T.

## 3. The invertible-c branch has a formal exceptional quotient

Assume c:Ne_2→Ne_0 is an isomorphism. Work first with LEFT E-modules.
Right multiplication by c gives a map of perfect dg modules

    Ee_2 --c--> Ee_0.                                      (3)

In degree zero, S e_2→S e_0 is injective, with cokernel the simple at0.
Its bases are respectively

    e_2,b,a_i b;       e_0,c,bc,a_i bc.

In degree minus one, (3) is the isomorphism

    kx⊕Ne_2 → ky⊕Ne_0,  x↦y, z↦zc.

Consequently the cone X of (3) is quasi-isomorphic to the ordinary
left simple at0. Applying RHom_E(-,X) to (3) gives

    RHom_E(Ee_0,X)=k,  RHom_E(Ee_2,X)=0,
    RHom_E(X,X)=k.

Thus X is exceptional. Put e=e_1+e_2. Since
RHom_E(Ee_i,X)=0 for i=1,2, the objects Ee_1,Ee_2 lie in U from
Section 2. Together with X they generate Perf(E), by (3). They
therefore generate U. Its dg model, on the same left-module convention,
is the actual corner

    C=eEe=T⋉(L'⊗N')[1],
    T=k(1 --b-->2), L'=the left T-simple at2,
    N'=N(e_1+e_2).                                        (4)

This corner has zero differential: the primitives x,y have left vertex0
and disappear. Its negative product is zero, and its left radical action
is zero. The point n introduces no hidden operation into (4); this is
an actual dg subalgebra and the full endomorphism model of the displayed
perfect generators. Both dual-finiteness conditions for E descend to C
by Section 2.

The outer-product theorem, claim54, classifies the two tests for (4).
The left resolution

    0→Te_1 --b--> Te_2→L'→0

shows that RHom_(T-left)(L',T)≃S'_1[-1], where S'_1 is the right
simple at1. It is exceptional. Consequently either dual of C is
perfect exactly when

    b:N'e_1→N'e_2 is an isomorphism,  or  N'≅S'_1.          (5)

The first alternative is derived-tensor vanishing. The second is the
exceptional-object alternative of claim54, with the harmless shift
accounted for. It means a SINGLE copy of S'_1.

If b is not surjective, N'e_2 is nonzero and the second alternative in
(5) is impossible. Both duals of C, hence of E, are nonperfect.
If b is surjective, every point n lies in (Ne_1)b, so E is formal by
claim139. Also ca_i=0 and surjectivity of c imply Na_i=0. The formal
finite-side sequence from claim139 now reduces to the requirement that
b be injective as well as surjective. Thus it proves two finite sides
exactly when b is an isomorphism, and two infinite sides otherwise.
This also disposes of the exceptional alternative N'≅S'_1 in (5).

Finally gl.dim S=2, so claim88 transfers these precise finiteness
statements from E to A. This proves conclusion1.

For comparison with coefficient decompositions, every N in this branch
has the form

    N≅(e_1B)^t ⊕ (e_2B)^r ⊕ S_1^s.                      (6)

Indeed all a_i act by zero, c identifies the spaces at2 and0, and
putting the single remaining linear map b into rank normal form gives
(6). The finite case is exactly r=s=0. A nonformal point requires r>0.
Thus (6) is classified in every multiplicity, not just for one added
simple or projective module.

## 4. An e_2B summand always forces right regular infinity

Return to arbitrary N. Write e_i for the upper vertices of A and f_i
for the lower ones. Denote the diagonal bridge e_i→f_i by g_i, and
the lower copies of a_i,b,c by A_i,B,C. Inflate right B-modules along
the quotient A→B supported on the upper vertices; write a bar for
this inflation. Put Q=bar(e_2B). There are minimal projective-cover
sequences

    0→T_2→e_2A→Q→0,
    0→bar N→f_2A→T_2→0,                                (7)

where T_2 has basis g_2,g_2C, supported at f_2,f_0. The second cover
sends the generator to g_2. Its kernel is precisely the upper copy of
N, since f_2A has upper part N and lower part e_2S. Therefore

    Ω_A² Q≅bar N.                                        (8)

If e_2B is a summand of N, Q recurs as a summand of its second syzygy.
This proves pd Q=∞, but an additional Ext calculation is needed to
deduce a regular injective dimension.

Suppose N≠0. Applying Hom_A(-,A) to the first sequence of (7) gives

    Ext_A¹(Q,A) ≅ Hom_A(T_2,A)/(Ae_2)g_2.                (9)

Via the second cover in (7), Hom_A(T_2,A) is the subspace of Af_2
annihilating N. It is exactly rad(Af_2): every radical path ending at
f_2 kills N, whereas the identity at f_2 acts as the identity. This
radical column has the upper paths (Se_2)g_2 and the lower paths

    B, A_0B,...,A_(m-1)B.

The image (Ae_2)g_2 contains every displayed upper path and exactly
the lower line k A_(m-1)B, because xg_2=A_(m-1)B and Ng_2=0.
Hence

    dim_k Ext_A¹(Q,A)=m.                                (10)

When Q is a summand of Ω²Q, additivity of minimal syzygies and dimension
shifting give dim Ext_A^(2r+1)(Q,A)≥m for every r≥0. This proves
id(A_A)=∞ over every field, for arbitrary complementary N and arbitrary
point n. No statement about id(_A A) follows from this argument alone.

## 5. The integral Euler test leaves only two dimension patterns

Put n_i=dim Ne_i. The Euler matrix of the dg projectives is

    D = [ m      m      m-1   ]
        [ 1      1      1     ]
        [ 1-n_0  -n_1   1-n_2 ],
    δ=det D=1+n_1-n_0.                                   (11)

If DE is perfect on the right, each Euler vector of an indecomposable
dual is an integral combination of projective Euler vectors. For δ≠0
this requires D^t D^(-1) integral. The opposite condition requires
D^(-1)D^t integral. These requirements are equivalent: the two matrices
are inverse transposes and have determinant one.

Direct inversion in (11) gives the last column

    (D^t D^(-1))_*,2 = ((m-1)/δ,(m-1)/δ,(m-2)/δ)^t.      (12)

The consecutive integers m-1,m-2 are coprime, including m=1. Thus
either finite dual forces δ=±1.

For δ=0, the matrix has rank two. Its rational right kernel is Q(1,-1,0),
whereas every nonzero left kernel vector has nonzero third coordinate.
The row and column spaces therefore differ, so neither family of dual
Euler vectors lies in the projective span. Both duals are nonperfect.
Together with (12) and claim88 this proves (1). The calculation is over
the rational Euler lattice and is independent of the field of A.

## Canonical implications

Strengthen claim139 with the complete invertible-c classification, the
one-sided obstruction from an e_2B summand, and the necessary numerical
patterns (1). The former bounded P2-plus-S1 probe is now excluded over
every field by Section 3; P2 plus either projective e_0B or e_1B is
already excluded by δ=0. Do not leave those inputs as unresolved prefixes.

The nonformal simple core with arbitrary additional N remains open in
general. For a nonformal e_2B core, the right regular dimension is now
always infinite; a possible finite left side must have noninvertible c
and satisfy (1). The unrestricted additional module remains part of the
problem. These restrictions supply no finite asymmetric side and do not
close the counterexample campaign.
