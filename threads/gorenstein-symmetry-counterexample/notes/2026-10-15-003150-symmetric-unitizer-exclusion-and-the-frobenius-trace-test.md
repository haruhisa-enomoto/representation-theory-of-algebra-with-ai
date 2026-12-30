# Symmetric unitizer exclusion and the Frobenius trace test

Date: 2026-10-15T00:31:50+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: all ordinary symmetric-source flags and all unitized left
annihilators of right ideals in finite-dimensional symmetric algebras.
They satisfy Gorenstein symmetry. A corrected finite-gap test is then
given over a Frobenius ambient algebra, retaining its Nakayama twist.
No successful Frobenius input or GSC counterexample is constructed.

The [source-kernel theorem](2026-10-14-233958-source-kernels-exclude-the-finite-gap-flag.md),
[source-cokernel theorem](2026-10-15-001142-source-cokernels-close-the-opposite-regular-side.md),
and [split projective-addition theorem](2026-10-15-000832-projective-flag-additions-and-unbounded-augmentation-self-extensions.md)
are used at their recorded constructing-agent evidence levels. This note
does not independently audit them.

## 1. Completing the symmetric flag exclusion

Let S be a finite-dimensional symmetric k-algebra, let M≠0 be a finite
right S-module, and let 0→M→J→C→0 be its injective-envelope sequence.
For any idempotent e use the ordinary flag

    A=F(S,M,e)
     =End_([[S,0],[M,k]])((eS,0)⊕(J,k,i)).            (1)

Both regular injective dimensions of A are simultaneously finite or
simultaneously infinite. If finite, both are at most one. More precisely:

- If M is nonprojective and Me≠0, both are infinite.
- If M is nonprojective and Me=0, either finite regular dimension forces
  A to be self-injective.
- If M is projective, put B=eSe and V=Me as a right B-module. If V=0,
  A is self-injective. If V≠0 is B-projective, both regular dimensions
  are one. If V is not B-projective, both are infinite.

The first assertion is the conclusion of Section 7 of the source-cokernel
note, including arbitrary projective summands in M. The other two cases
are supplied below. No splitness, basicness, self-orthogonality, or
next-envelope hypothesis is imposed on S or M.

### 1.1 Zero retained support over an arbitrary field

The [invisible-source argument](2026-10-14-063036-unitized-annihilators-and-a-specified-proper-flag-candidate.md)
was recorded for a split basic S. Here its elementary socle argument also
works without those assumptions.

Assume M is nonprojective and Me=0. For each primitive retained source
projective Q, its simple top does not occur in soc M. Since S is
symmetric, Q therefore does not occur in J. A nonzero element of

    e_i soc(S) e_i

is annihilated by the old diagonal radical on the left. Every map Q→J
kills its essential simple socle; otherwise the map would be injective
and split, contradicting Q∉add(J). Thus the same element, placed in the
old corner of A, belongs to the left socle of A. The existence of such
an element uses soc(e_iS)≅top(e_iS); it does not require that simple to
have k-dimension one.

There is also a nonzero map C→M: after splitting off the projective part
of M, use a common simple type in top C=top I_S(M_nonproj) and soc M.
Its composite z:J→C→M→J is nonzero and lies in fAf, where f is the
new vertex. It satisfies (rad A)z=0 because every scalar-zero new
endomorphism and every map from the new vertex to an old vertex kills M.
Consequently the left socle of A contains every simple type. This part
of the argument only needs (soc M)e=0; it gives findim_R(A)=0 under
that weaker hypothesis, and the nonzero z makes the right augmentation
nonprojective and hence of infinite pd.

The right socle is also sincere. The natural symmetric Hom pairing gives

    D(e_iA)≅Ae_i,       D(Ae_i)≅e_iA

for retained primitive vertices: Me=0 makes the restriction-to-M term
in the retained injective sequence zero. The old right simples therefore
occur in the right socles of their projective-injective modules.
Let I=Ann_right,A(eA). It is nonzero because it contains z. We have eI=0,
and duality with D(eA)≅Ae gives Ie=0 as well. Thus I=fIf, and its nonzero
right socle supplies the new right simple.

Sincerity of the left socle prohibits a finite minimal right projective
resolution of positive length: a nonzero vector with prescribed left
primitive support, annihilated by rad A, is killed by the last radical
differential, contradicting its injectivity. The opposite argument uses
the right socle. Hence

    findim_R(A)=findim_L(A)=0.                         (2)

Either finite regular injective dimension then forces the corresponding
dual regular module to be projective. Finite-dimensional one-sided
self-injectivity is two-sided, giving the second case of Section 1.

### 1.2 Projective sources are triangular

If M is projective, J=M and C=0. The four actual flag corners give

    A=[[B,0],[V,k]],       B=eSe,       V=Me.           (3)

The corner B is symmetric. If e=0, (3) is just k; below assume B≠0.
The right augmentation has its actual presentation

    0→(V,0)→(V,k,id)→(0,k)→0.                       (4)

The first component embedding identifies right B-projectives with the
old right A-projectives. Thus the augmentation has pd one when V≠0
is projective, and infinite pd when V is not projective, since B is
self-injective. This augmentation is also the right injective dual to
the left projective Af. Hence nonprojective V forces id(_A A)=∞.

For the opposite side, D(fA) is a left injective whose old component is
the left B-module DV. Restriction to that component sends every left
A-projective to a B-projective. Finite pd of D(fA) would therefore
force finite B-pd of DV, and hence B-projectivity of V by symmetry.
So nonprojective V forces id(A_A)=∞ too.

If V is projective, both regular dimensions are at most one. On the
right, the injectives have an old projective submodule and a sum of
copies of the augmentation as quotient. On the left, their old components
are projective B-modules; the usual triangular projective presentation
then has a kernel supported at the new vertex, which is projective.
For V≠0 the augmentation in (4) has pd exactly one. Also the left module
(B,0), an injective, has the nonsplit projective presentation
0→(0,V)→Ae→(B,0)→0. Thus both dimensions equal one. For V=0, (3) is
the self-injective product B×k. This finishes Section 1.

## 2. Every symmetric unitizer is one of these flags

Let R be finite-dimensional symmetric and X≠0 a right ideal. Set

    A=k·1_R+Ann_left,R(X).                            (5)

The injective envelope J=I_R(X) embeds in R extending X⊂R: injectivity
of R extends the inclusion, and essentiality makes the extension
injective. Since J is injective it splits off R. Choose an actual
decomposition

    R=eR⊕J,          X⊂J.

Under End_R(R_R)≅R by left multiplication, the endomorphisms of R acting
on X through one scalar are precisely (5). These are exactly the four
corners of the flag F(R,X,e). This identifies the algebras with their
actual multiplication and identity, not only up to Morita equivalence.

Section 1 therefore proves

    id(_A A)<∞  iff  id(A_A)<∞,
    either finite dimension is at most one.           (6)

The case X=0 gives A=R and is harmless, though the augmentation used
below is then not defined by a unique scalar.

There is also a sharper conclusion about the former finite-gap test.
Write p=pd((k_ε)_A) and q=pd(X_A). If both are finite, then

    X_R is projective,        q≤p≤1.                  (7)

For nonprojective X, Section 7 of the source-cokernel note makes
I_X=Hom_R(R/X,X) have infinite right A-pd, using the split-off
projective-free part and the actual algebra retract. The restriction
sequence

    0→I_X→X_A→(k_ε)^a→0

would contradict this if p and q were finite. If X_R is projective,
R_A has pd at most p by 0→A→R→(k_ε)^(dim X-1)→0, so q≤p.
The triangular presentation (4), with B=eRe symmetric, makes finite p
equal to zero or one. This proves (7). Conversely, for projective X,
finite p is equivalent to projectivity of Xe over eRe, and q is then
finite as well.

Thus the symmetric unitizer finite-gap construction is closed in its
entire scope, not only for the specified Tachikawa flags.

## 3. The actual trace test over a Frobenius algebra

Let now R be a finite-dimensional Frobenius k-algebra. Fix a Frobenius
functional τ and its Nakayama automorphism ν with convention

    τ(ab)=τ(bν(a)).                                   (8)

Let 0≠X⊂R be a right ideal, L=Ann_left,R(X), and A=k·1+L, with scalar
augmentation ε. Put

    Y=ν^(-1)(X),      K=Y∩ker τ,      m=dim_k X.

There are exact sequences of RIGHT A-modules

    0→A→R→(k_ε)^(m-1)→0,
    0→K→Y --τ→ k_ε→0,
    0→K→R→DA→0.                                     (9)

For the last map use r↦[a↦τ(ra)]. This convention is important: it is
right A-linear because the dual action is precomposition by left
multiplication on A.

Here is a direct derivation retaining the twist. Nondegeneracy and the
right-ideal property give

    L={l:τ(lx)=0 for every x∈X},
    X={x:τ(lx)=0 for every l∈L}.

For y∈Y and a∈A, equation (8) gives

    τ(ya)=τ(aν(y))=ε(a)τ(ν(y))=ε(a)τ(y).

The restriction τ|Y is nonzero, since Y is a nonzero right ideal.
This proves the middle sequence in (9). The kernel of the last map
consists of those r with τ(r)=0 and τ(rl)=0 for all l∈L. By (8), the
second condition is ν(r)∈X, so its kernel is exactly K. The map is
surjective as the dual of the inclusion of left modules A⊂R under the
right-module Frobenius identification. Finally RL⊂L, dim L=dim R-m,
and k·1∩L=0 prove the first sequence and its scalar quotient action.

Consequently the corrected finite-side test is

    p=pd((k_ε)_A)<∞,
    id(_A A)<∞  iff  q=pd(Y_A)<∞.                    (10)

When finite, id(_A A)≤max{p,q+1}. If q>p, then

    id(_A A)≤q+1,       id(A_A)=∞.                   (11)

Indeed pd(R_A)≤p. Restrict an injective coresolution of Y_R, whose
terms are in add(R_R). A top nonzero Ext_A^q(Y,A) shifts across its
successive terms to nonzero Ext_A^(q+i)(Y_i,A) for all i≥0, since q>p.
These are the actual connecting maps; the same proof as the
[symmetric finite-gap argument](2026-10-14-064004-a-finite-projective-dimension-gap-would-certify-the-unitizer.md)
uses self-injectivity of R but not symmetry once (9) is correct.

For a symmetric R one may take ν=id, recovering the old test. For a
general Frobenius R, replacing Y by X is unjustified.

For example, let R be the radical-square-zero algebra of the oriented
three-cycle, with arrows a_i:i→i+1, indexed modulo three. Take
τ(a_i)=1 and τ(e_i)=0. Then ν(e_i)=e_(i+1) and ν(a_i)=a_(i+1).
For X=k a_0, the unitizer is all of R, augmented at vertex 0. But
τ(a_0e_1)=1 while ε(e_1)τ(a_0)=0. Thus τ|X is not right A-linear.
The corrected ideal Y=k a_2 is supported on the right at vertex 0,
and τ|Y is right A-linear, as (9) requires. This example does not meet
the finite-p hypothesis; it checks the indispensable handed twist.

## 4. A Frobenius finite gap requires mixed projective parts

An input for (11) must have both a nonzero projective direct summand and
a nonzero nonprojective direct summand as a RIGHT R-module.

If X_R is projective, Y_R=ν^(-1)(X)_R is projective as well. Hence
q≤pd(R_A)≤p whenever p is finite, excluding a strict gap.

Suppose instead X is nonzero and projective-free. Use the flag realization
from Section 2, now over the Frobenius R, with

    R=eR⊕J,       C=J/X,       T=eR⊕C,
    H(Z)=Hom_R(T,Z).

The right source-kernel argument extends in this setting because
P=eR⊕J is the WHOLE regular module. Specifically, X⊂rad J, so top T
contains every simple type of R. Therefore H detects every nonzero
module, with no symmetric Nakayama-permutation assumption.

For completeness, the rest of the source induction is as follows.
Represent a minimal right projective cover of H(Z) by a map
(Q,0)⊕(J,k,i)^t→(Z,0), Q∈add(eR). Its source kernel Z'⊂Q⊕J^t gives
the actual A-module kernel H(Z'): minimality forces every map from a
flag summand to the B-kernel to have zero scalar component. The same
essential-envelope argument used in the source-kernel note shows this,
and it uses only self-injectivity of R.

If H(Z) is projective, it cannot contain the new projective fA:
H(Z) annihilates I=Hom_R(T,X)≠0, whereas fA I=I. It is therefore
H(Q_0) for Q_0∈add(eR). Yoneda gives a source map Q_0→Z; detection
makes its kernel zero, injectivity of Q_0 splits it, and detection of
the complementary summand gives Z≅Q_0.

For positive finite pd H(Z), induction makes the source kernel Z'
projective. Its inclusion in Q⊕J^t splits, making the image W
projective-injective. Every map T→Z lands in W by surjectivity of the
A-projective cover. Splitting W⊂Z and detection then give Z=W,
which is projective. We have proved

    pd(H(Z)_A)<∞  ==>  Z_R projective                 (12)

for every finite Z in this full-ambient Frobenius setting.

Apply (12) to the nonprojective module Y=ν^(-1)(X). Restricting maps
R→Y to X gives an actual right A-module sequence

    0→H(Y)→Y_A→(k_ε)^b→0,
    b=dim_k P_R(X,Y),                                (13)

where P_R denotes maps factoring through projectives. Every such first
factor extends across X⊂R because projectives are injective, proving
the displayed image; A acts scalarly on X, proving its scalar action.
Finite p and q would make H(Y) have finite pd, contradicting (12).
Thus a projective-free X cannot even make both dimensions in (10)
finite. This proves the mixed-part restriction.

## Canonical implications

All symmetric-source flags, including zero retained support and projective
sources, satisfy GSC. Every symmetric unitizer is exactly such a flag,
so its proposed strict finite gap is impossible, with the quantitative
restriction (7). The degree-478 construction and its opposite were already
closed by the source-cokernel checkpoint; this note closes the whole
ambient symmetric unitizer mechanism.

Over a nonsymmetric Frobenius ambient algebra, (9)--(11) retain a possible
finite-gap construction. Its second module is the actual Nakayama-preimage
ideal, and its source ideal must have mixed projective and nonprojective
parts. These are necessary restrictions and a sufficient conditional
criterion, not an existence result or a counterexample. The dg and
corrected-counit routes remain available. No QPA calculation or data/
file was produced.
