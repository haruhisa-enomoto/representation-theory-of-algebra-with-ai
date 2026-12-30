# Complete symmetry for the pointed simple-left family

Date: 2026-10-15T17:54:29+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: all fields, every m≥1, and every coefficient and point in claim139.

## 1. Complete finiteness classification

Use the actual crossed family of
[claim139](2026-10-15-155654-rank-one-complexes-and-pointed-simple-negative-rows.md):

    S=k(0 --a_0,...,a_(m-1)-->1 --b-->2 --c-->0)/(ca_i),
    a=a_(m-1), B=S/(ab), L=the left simple at2,
    M=kx⊕ky⊕(L⊗N), h(x)=ab,h(y)=abc,
    xc=y,cx=n,cy=nc, n∈Ne_2,
    E=(M→S), A=[[S,S],[M,S]].

The left radical kills L⊗N, and its right action is the given action
on N. All other primitive radical actions vanish. The algebra A is
finite-dimensional, of dimension9m+20+dim N.

**Theorem.** Both regular injective dimensions of A are finite exactly
in one of the following two cases:

    n∈(Ne_1)b and
    0→Ne_2 --c--> Ne_0 --a--> Ne_1 --b--> Ne_2→0 is exact;  (1)

    m=1, N≅S_2, and n≠0.                                 (2)

Every other input has BOTH regular injective dimensions infinite.
In particular the whole family satisfies Gorenstein symmetry.

Here S_2 is the right B-simple at2. The finite dimensions in (2) are
not assigned numerical values by this theorem. The earlier GF(5)
calculation gives2/2 at that scope.

The formal part (1) is already proved in claim139. For a nonformal
point, its normal form is N=S_2⊕N' or N=e_2B⊕N', with n the top
generator of the first summand. The ordinary algebra then is a split
extension of the corresponding core. The new argument below excludes
ALL nonzero complements, including sincere and nonperfect ones.
The normalizing change preserves the dg type and hence both regular
finiteness conditions through claim88. Thus no ordinary isomorphism
under that change needs to be asserted.

## 2. The added coefficient splits out of an injective kernel

The following observation strengthens the split-extension results in
[the source-return note](2026-10-15-173911-nonformal-source-returns-and-sincere-complements.md).

Let R be split basic, with primitive idempotent v, and let J be a finite
R-bimodule satisfying

    e_vJ=J, rad(R)J=0, Je_v=0.

Put T=R⋉J. Assume there is a nonzero element
t∈e_v soc(_R R)e_i for some primitive i. Then J, as a right T-module,
is a direct summand of the first syzygy of D(Te_i).

Indeed t is still in the left socle of T: rad(R)t=0 and
Jt=Je_vt=0. Choose φ∈D(Te_i)e_v vanishing on Je_i and taking value1
on t. Its class in the top of D(Te_i) is nonzero, so a minimal
projective cover can use φ as one of its v-generators. The corresponding
summand e_vT maps onto φT. Its copy of J maps to zero, since

    (φj)(u)=φ(ju)=0,  j∈J,

and ju lies in J. Also there is an actual right T-module splitting

    rad(e_vT)=rad(e_vR)⊕J.                                (3)

The first summand is killed by J because rad(R)J=0, and the second is
killed by J²=0. On the radical of the whole covering projective,
project onto J in the selected column and set every other column to
zero. This projection restricts to the cover kernel and retracts the
displayed copy of J. This proves the direct-summand assertion on the
WHOLE kernel.

Consequently

    id(_T T)<∞ ⇒ pd_T(J_T)<∞.                             (4)

The split syzygy formula from the source-return note then gives
pd_R(J_R)<∞. Restriction along R→T preserves perfect right complexes,
because T_R=R_R⊕J_R has finite pd. Restricted DT contains DR as a
direct summand. Thus

    id(_T T)<∞ ⇒ id(_R R)<∞.                              (5)

There is a further necessary condition when J≠0. The exact sequence

    0→J→T→R→0

and (4) make R_T perfect. By (5), DR is perfect over R, so its
inflation is perfect over T as well. Now dualize the split-extension
sequence:

    0→DR→DT→DJ→0.

Under id(_T T)<∞ this makes DJ perfect over T. Since J is left
semisimple and supported at v,

    DJ≅(S_v)^(dim J)

as inflated right modules. Hence the right R-simple S_v must have
finite pd over T, and then finite pd over R by the split syzygy
formula. We have proved

    J≠0 and pd_R S_v=∞ ⇒ id(_T T)=∞.                     (6)

This implication uses the left-socle element t and all three displayed
conditions on J. It is not an assertion for arbitrary split extensions.

## 3. Every projective core and every nontrivial simple-core addition
has infinite left regular dimension

For either normal form in Section1, let R be the ordinary core
with N'=0. The full algebra is

    A=R⋉J, J=L_(f_2)⊗bar N',

where bars are upper inflation and f_2 is the lower vertex2. Its
kernel satisfies all conditions of Section2 with v=f_2. The point n
in the old core gives the nonzero left-socle element
t=n∈e_(f_2)R e_2. Since J is supported on the right only at upper
vertices, Je_(f_2)=0.

For the projective core N=e_2B, both regular dimensions of R are
infinite for every m≥1 by the invertible-c classification in
[the exceptional-deletion note](2026-10-15-164449-exceptional-deletion-and-pointed-nonformal-obstructions.md).
Equation (5) excludes finite left dimension after ANY addition N'.
The same note proves right infinity for the full family, independently
of the addition. This closes the entire projective-core case.

For the simple core N=S_2 and m≥2, the source-return note already
proves both regular infinities. Again (5) excludes every addition on
the left, while its periodic Ext class excludes the right side.

For the simple core with m=1, (6) still excludes every nonzero addition.
To check its remaining hypothesis without a computation, let V be the
right simple at the lower vertex f_2 and U the upper simple at2.
The radical of P_2=f_2R has the chain f_0 --x--> e_2. Its cover P_0
has kernel generated by A_i and xc, with

    (xc)g_0=A_(m-1)BC.

This is exactly the module K_3 in the seven-step resolution of U in
the source-return note. Therefore

    Ω_R² V≅Ω_R³ U.                                       (7)

The simple U has a nonprojective seven-step return, for every m≥1.
Thus pd_R V=∞, as needed in (6). In particular all nonzero additions
to the m=1 simple core have infinite LEFT regular dimension.

## 4. The one-arrow simple core with no addition has two finite sides

Take m=1,N=S_2,n≠0. Retain Q_i=e_iR and P_i=f_iR.
The right lower injectives D(Rf_j) are the images of D(Se_j) under
the exact induction functor

    F(X)=X⊗_S eR=(X,X), e=e_0+e_1+e_2.

The bridges act as identities, and the reverse action uses h. The
left S-module eR is free, and F sends S-projectives to Q-projectives.
Since gl.dim S=2, these lower injectives have pd at most2.

For the upper injectives I_j=D(Re_j), the formulas in Section5 of
the source-return note give

    I_1=bar(e_0B), pd I_1≤1,
    0→H→I_0→I_1→0, pd H≤1,
    0→P_2→I_2→I_1→0.

Thus all right injectives have finite pd, proving finite left regular
dimension.

They also generate all right projectives. The lower injectives generate
the Q_i, since the S-injectives generate D^b(mod S) and F is exact.
The sequence 0→P_0→Q_0→I_1→0 supplies P_0. The sequence for I_0
supplies H, whose cover has kernel P_1 (because m=1). Finally the
sequence for I_2 supplies P_2. Hence

    R∈thick(DR).

Applying field duality gives DR perfect on the left. The right regular
injective dimension is therefore finite too. This proves case (2).

## 5. A nonzero addition also forces right infinity in the one-arrow case

It remains to rule out a finite RIGHT side for m=1,N=S_2⊕N',N'≠0.
Let R denote the core and A=R⋉J the extension as above.

The right B-modules for m=1 are direct sums of precisely the following
seven types:

    S_0,S_1,S_2,e_0B,e_1B,e_2B,U_12=e_1B/soc(e_1B).        (8)

This list holds over every field. To see it directly, combine the arrow
maps into a nilpotent operator of degree1 on the Z/3-graded vector
space N_0⊕N_1⊕N_2. Its cube is zero, and a homogeneous Jordan-chain
basis decomposes it into interval modules. The relations ca=ab=0
allow lengths at most2 starting at0 or2, and at most3 starting at1,
which gives exactly (8).

For every type in (8) other than S_2, its upper inflation W has
a nonzero Ext_R¹(W,P_i) for i=0 or1. Here P_i are LOWER projectives,
which remain projective over A. The following table gives explicit
kernel maps representing nonzero classes:

| W | Target | Map from the kernel of its upper projective cover |
|---|---|---|
| S_0 | P_1 | g_0↦BC, a↦0 |
| S_1 | P_0 | g_1↦A, b↦x |
| bar(e_0B) | P_0 | identity on its kernel P_0 |
| bar(e_1B) | P_0 | g_1↦A |
| bar(e_2B) | P_1 | g_2↦B, g_2C↦BC |
| bar U_12 | P_0 | g_1↦A, bc↦xc |

The relations g_0x=ab, xg_2=AB and (xc)g_0=ABC verify these maps.
All maps fail to extend because the required Hom from the covering
upper projective is zero, except in the e_0B row. There, restriction
of Hom_R(Q_0,P_0) sends the lower generator only into kABC, so it
cannot extend the identity on P_0.

If N' has any such summand, the split Ext injection along R→A gives
Ext_A¹(bar N',P_i)≠0. The actual source identity

    Ω_A^7 U≅U⊕bar N'⊕Ω_A^5(bar N')

then gives Ext_A^8(U,P_i)≠0, and its U summand makes
Ext_A^(8+7r)(U,P_i) nonzero for every r≥0. Hence id(A_A)=∞.

The remaining case is N'≅S_2^r with r≥1. Write P=f_2A. Its upper
vertex2 space is k^(r+1), killed by c and g_2. The splitting formula gives

    Ω_A² U≅K_2⊕U^r,

where K_2 is the inflated core kernel, generated by u at upper vertex1
and v at lower vertex0. In Hom_A(K_2,P), u must map to zero and v
may map to any multiple of C, so this Hom space has dimension1.
Also dim Hom_A(U^r,P)=r(r+1). The preceding covering projective is
Q_0⊕P, whose Hom into P has dimension1; its restriction is nonzero
on v. Therefore

    dim Ext_A²(U,P)=1+r(r+1)-1=r(r+1)>0.                  (9)

The seven-step U summand now makes Ext_A^(2+7r')(U,P) nonzero for all
r'≥0. This proves right infinity in the last case.

Sections3–5 settle every nonformal input. Together with the formal
criterion already proved, they establish the theorem.

## Canonical implications

Replace claim139's partial nonformal restrictions by the complete
classification (1)–(2). The support, finite-pd, Euler, and invertible-c
conditions remain useful proof ingredients in their notes, but no longer
describe an open counterexample subfamily here.

The entire pointed simple-left family is closed over every field.
The sincere complements obtained by splitting a P2 submodule of e_0B,
including the dimension55 and67 scratch probes, are excluded by the
same theorem; their finite-field probes are not needed for this conclusion.

A continuation of the three-vertex construction must change the negative
LEFT module or the base/image, rather than add further right coefficients
to L_2⊗N. The GSC counterexample goal remains unresolved.
