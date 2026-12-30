# Finite restriction gaps force cosyzygy dimensions to diverge

Date: 2026-10-15T01:31:26+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: finite-dimensional subalgebras of self-injective algebras and the
strict finite-gap test for Frobenius unitizers. Bounded-size cosyzygies
cannot provide that gap, even when they are nonperiodic. A specified
35-dimensional flag with growing source cosyzygies has both regular
dimensions infinite. The size restriction is a
necessary restriction on that construction, not a proof of GSC for all
unitizers or all algebras built from the excluded modules.

## 1. Finite projective dimensions are bounded at each fixed module size

Let A be a fixed finite-dimensional algebra over an arbitrary field k.
For every integer d≥0 there is a finite integer b_A(d) such that

    dim_k W≤d and pd(W_A)<∞  ==>  pd(W_A)≤b_A(d).     (1)

The bound may depend on A and d. No bound independent of d is asserted.

Here is a proof with the needed field and finiteness conventions.
Extend scalars to an algebraic closure K. For every finite A-module W,

    pd_A W=pd_(A⊗K)(W⊗K).                           (2)

One inequality follows by extending a projective resolution. For the
other, Ext between finite A-modules commutes with extension of scalars:
compute it through a projective resolution with finite terms. If the
extended module has projective dimension at most s, faithful scalar
extension makes Ext_A^(s+1)(W,Z)=0 for every finite A-module Z. Hence
pd_A W≤s. This also treats infinite projective dimension in (2).

Now work over K, keeping A⊗K fixed. For a fixed vector-space dimension
t, module structures on K^t form an affine variety Rep_t(A⊗K), defined
by the unit and multiplication equations for a fixed basis of A⊗K.
It is noetherian. Put S=(A⊗K)/rad(A⊗K). The loci

    U_s={W∈Rep_t(A⊗K): Ext^(s+1)(W,S)=0}
       ={W: pd W≤s}                                (3)

are open. The second equality follows from a minimal projective
resolution: Hom(-,S) has zero differentials on that resolution, and a
nonzero finite projective has a nonzero map to S.

For completeness, openness does not require choosing projective covers
uniformly over the variety. Use the ordinary bar resolution of W.
In each fixed degree its free terms have fixed vector-space dimensions,
and its differentials have entries polynomial in the matrices specifying
W. After applying Hom(-,S), the cohomology dimension is a fixed vector
space dimension minus the ranks of two consecutive differentials. It
is upper semicontinuous. Its zero locus is therefore open, proving (3).

The increasing sequence U_0⊂U_1⊂⋯ stabilizes by noetherianity. Equivalently,
its union is an open, hence quasi-compact, subspace and is covered by
finitely many of the U_s. Thus the finite projective dimensions on
Rep_t(A⊗K) have a finite upper bound. Taking the maximum for 0≤t≤d
and using (2) proves (1).

The semicontinuity ingredient is standard. A checked primary statement
is Grzegorz Bobiński and Jan Schröer, *Generically τ-regular irreducible
components of module varieties*, [arXiv:2502.13709v2](https://arxiv.org/abs/2502.13709v2), Section 3:
`source/TauRegComp_2026.tex`, lines 1196–1217, states upper
semicontinuity of Ext dimensions and projective dimension on module
varieties. The algebraically closed, finite-dimensional bound-quiver
setting is specified at lines 1016–1064. The argument above supplies
the scalar-descent and fixed-size consequence required here.

## 2. Restricting a self-injective coresolution

Let A⊂R be a unital inclusion of finite-dimensional k-algebras, with R
self-injective. Suppose

    r=pd(R_A)<∞,
    s=pd(Y_A)<∞

for a finite RIGHT R-module Y. Let Y_i=Ω_R^(-i)Y, with Y_0=Y, be the
actual successive cosyzygies in a minimal R-injective coresolution.
If s>r, then

    pd((Y_i)_A)=s+i for every i≥0,                  (4)
    dim_k Y_i→∞ as i→∞.                             (5)

Indeed each short exact sequence

    0→Y_i→I_i→Y_(i+1)→0

has I_i∈add(R_R), hence pd((I_i)_A)≤r. If pd((Y_i)_A)=s+i>r,
the projective-dimension inequalities give pd((Y_(i+1))_A)≤s+i+1.
Choose a finite A-module Z with Ext_A^(s+i)(Y_i,Z)≠0. Dimension
shifting across I_i gives

    Ext_A^(s+i+1)(Y_(i+1),Z)
      ≅Ext_A^(s+i)(Y_i,Z)≠0.

This proves equality and inductively gives (4). It applies to the
actual restricted modules, without replacing the coresolution by an
A-projective resolution.

For any fixed d, (1) and (4) imply

    s+i>b_A(d)  ==>  dim_k Y_i>d.

This proves (5). In particular, even a bounded-size INFINITE SUBSEQUENCE
of the cosyzygies contradicts s>r. No periodicity hypothesis or finite
ground field is needed.

## 3. Consequence for the Frobenius unitizer test

Use the [Frobenius trace convention](2026-10-15-003150-symmetric-unitizer-exclusion-and-the-frobenius-trace-test.md):
R is Frobenius, τ(ab)=τ(bν(a)), 0≠X⊂R is a right ideal, and

    A=k·1_R+Ann_left,R(X),       Y=ν^(-1)(X),
    p=pd((k_ε)_A),              q=pd(Y_A).

Its actual trace sequence gives pd(R_A)≤p whenever p is finite.
Consequently a strict finite-gap input

    p<q<∞                                           (6)

forces BOTH

    dim_k Ω_R^(-i)Y→∞,
    dim_k Ω_R^(-i)X→∞.                              (7)

For the second assertion, Y≅X^ν as right R-modules. This exact twist
preserves dimensions, injective envelopes and minimal cosyzygies. The
projective direct summand of X disappears after the first minimal
cosyzygy, so (7) is a restriction on its projective-free part.

Conversely, if the cosyzygies of X have a bounded-size infinite
subsequence and p,q are finite, Section 2 gives

    q≤pd(R_A)≤p.                                    (8)

This excludes (6), but (8) alone does not decide the opposite regular
dimension. An algebra with nonperfect augmentation is also outside
this strict-gap argument. These distinctions prevent the necessary
restriction from becoming an unwarranted GSC assertion.

## 4. Quantum line modules cannot provide this gap

For the quantum exterior algebra

    B=k⟨x,y⟩/(x²,y²,xy+qyx),       q,λ∈k^×,

the ideal N_λ=(x+λy)B has dimension two, and its actual minimal
cosyzygy sequence is

    0→N_λ→B→N_(qλ)→0.                              (9)

For example, B/N_λ has basis 1,y, with x acting by -λ times the
y-action; this is the displayed N_(qλ). All cosyzygies have dimension
two, even when q has infinite order and the modules are nonperiodic.

There is an equally explicit cyclic-cover version. Let S_n(q), n≥3,
have vertices i modulo n, arrows x_i,y_i:i→i+1, and relations

    x_i x_(i+1)=y_i y_(i+1)=0,
    x_i y_(i+1)+q y_i x_(i+1)=0.

It is Frobenius, with projectives P_i=e_iS of dimension four and
socle at vertex i+2. The ideal

    N_(i,λ)=(x_i+λy_i)S

has one-dimensional components at i+1 and i+2. Direct quotienting gives

    0→N_(i,λ)→P_i→N_(i-1,qλ)→0.                    (10)

Thus its minimal cosyzygies still have dimension two. Any fixed finite
sum of these modules, with arbitrary projective additions, has bounded
minimal cosyzygy dimensions. A fixed Morita equivalence preserves this
boundedness: it and its inverse are given by finite bimodules and bound
vector-space dimensions by fixed constants.

It follows that no unitizer whose ideal corresponds under Morita
equivalence to such a sum can satisfy (6), regardless of the retained
projectives, nontrivial Nakayama permutation, or order of q. In particular,
passing from the local quantum exterior source to these cyclic covers
does not repair the strict-gap mechanism.

Tensoring (9) with a projective-injective module over a fixed
self-injective algebra also preserves bounded cosyzygy sizes. This
includes the source of [claim114](2026-10-15-010936-orbit-cutting-unitizers-with-finite-augmentation-and-two-infinite-regular-sides.md).
That earlier family has the stronger conclusion that both regular
dimensions are infinite; the present argument extends only its
strict-gap exclusion to arbitrary bounded-size sources.

## 5. An explicit source with growing cosyzygies

The size restriction can be met without enlarging the field. Let κ∈k^×
and put

    B=k⟨x,y⟩/(x²,y³,xy-κyx).

Its normal basis is x^r y^s, 0≤r<2, 0≤s<3. Consider a first-quadrant
complex with one copy u_(i,j)B for each pair i,j≥0, total degree i+j.
Set ε_j=1 for odd j and ε_j=2 for positive even j, and use differential

    d(u_(i,j))=u_(i-1,j)x
               +u_(i,j-1)(-κ^(-ε_j))^i y^(ε_j),    (11)

omitting a term when its index is negative. The x-direction squares
to zero, and consecutive y-exponents sum to three. The two mixed
terms cancel because xy^(ε_j)=κ^(ε_j)y^(ε_j)x. Hence d²=0.

For fixed i the y-direction has zero positive homology and zeroth
homology B/yB. This follows either from its six basis elements or from
freeness over the left k[y]/(y³) subalgebra; all displayed scalar
coefficients are nonzero. The induced x-complex on B/yB≅k[x]/(x²)
has homology k in degree zero and zero otherwise. The first-quadrant
spectral sequence therefore shows that the total complex, augmented
to the simple k, is a projective resolution. All entries are radical,
so it is minimal. Its degree-t term has t+1 copies of B.

Give both x and y degree one. Equation (11) is graded after placing
u_(i,j) in internal degree

    i+3 floor(j/2)+(j mod 2).

It consequently lifts to the finite cyclic cover S_n of B for every
n≥4. The cover has vertices modulo n, arrows x_i,y_i:i→i+1,
relations x_i x_(i+1)=0, y_i y_(i+1)y_(i+2)=0, and
x_i y_(i+1)=κ y_i x_(i+1). It has dimension 6n, all projectives have
dimension six, and its Frobenius Nakayama permutation sends P_i to
P_(i-3). This is nontrivial for n≥4. Its Loewy length is four.

The lifted resolution of each simple has t+1 indecomposable
projectives in degree t. The opposite algebra has the same construction
with reversed grading and κ inverted. Dualizing its minimal projective
resolution gives a minimal injective coresolution of a right simple L,
with t+1 injectives in degree t. If d_t=dim Ω_(S_n)^(-t)L, then

    d_0=1,       d_(t+1)=6(t+1)-d_t,
    d_(2u)=6u+1,       d_(2u+1)=6u+5.                (12)

These dimensions tend to infinity. The ideal soc(P_0) is such a simple
and embeds in a single projective type, so its envelope does not force
the complement in the unitizer construction to have Nakayama-stable
support. For instance n=4, the old source P_0⊕P_1^2⊕P_3^2 and the
mixed source soc(P_0)⊕P_2^2 together have total envelope-plus-old
projective S_4^2. This gives an actual mixed ideal in M_2(S_4) cutting
the Nakayama orbit and satisfying the growth requirement.

This supplies a permissible source, not either required finite
resolution over its unitizer. The particular four-cycle flag just
specified is closed by the following calculation with its actual modules.

## 6. The first growing-source flag has two infinite regular sides

Keep S=S_4 and N=soc(P_0), with arbitrary κ∈k^×. For the reduced old
source E=P_0⊕P_1⊕P_3 define

    A_0=F(S,N,E),       Q=P_2^2,
    A=F(S,N⊕Q,E),      C=P_0/N,
    H(Y)=Hom_S(E⊕C,Y), V=H(P_2).

The unreduced old source of Section 5 gives a 71-dimensional unitizer
inside M_2(S), and A is its 35-dimensional basic algebra. Its
source-to-target Hom-dimension matrix, with order 0,1,3,f, is

    [ 1  1  2  5 ]
    [ 2  1  2  4 ]
    [ 1  2  1  5 ]
    [ 0  1  2  5 ].                                 (13)

The old-old entries count the normal monomials of degrees 0,1,2,3,
whose dimensions are 1,2,2,1. For maps from the new flag, quotient
P_0 by its socle. This kills Hom(C,P_0) and leaves all other
Hom(P_0,P_i), giving the last row and its stated scalar endomorphism.

The [projective-addition splitting](2026-10-15-005457-nakayama-support-and-weakly-symmetric-unitizers.md)
uses self-injectivity, not a trivial Nakayama permutation. It identifies
the actual algebra with

    A=A_0⋉({}_εk⊗V^2).                              (14)

The original A_0 multiplication is retained. Since P_0 is old,
the right augmentation over A_0 has the minimal resolution
0→a_0A_0→fA_0→k_ε→0. In particular its positive self-Ext groups vanish.

We compute Ext^1_(A_0)(V,k_ε). The source maps P_3→P_2 given by x_2,y_2
induce the actual minimal A_0-projective presentation

    0→H(K)→(a_3A_0)^2→V→0,
    K=ker[P_3^2 --(x_2,y_2)→ P_2].                  (15)

Their source image is rad(P_2). Old projectives lift through its cover.
Every map C→P_2 factors through P_3^2, since the products of its
degree-one maps span the degree-two monomials xy,y². This proves
surjectivity after H. The two generators of V at old vertex 3 make
the cover minimal.

In vertex order 0,1,2,3,

    dimvec K=(2,3,2,0),       dim Hom_S(C,K)=2.       (16)

The first identity subtracts dimvec rad(P_2) from dimvec P_3^2.
The second uses Hom(P_0,K)=K e_0 and K e_3=0, so every such map
kills N and factors through C.

None of these two maps C→K factors through E. For P_0 this follows
from Hom(C,P_0)=0; for P_3 it follows from K e_3=0. A map C→P_1
lands in soc(P_1) at vertex 0. Every map P_1→K kills this socle:
its length-three action passes through vertex 3, where K is zero.
Finally fA_0f=k. Thus the new-vertex top of H(K) has dimension two.
Applying Hom(-,k_ε) to the minimal presentation (15) proves

    dim Ext^1_(A_0)(V,k_ε)=2.                        (17)

The [split bar formula](2026-10-15-000832-projective-flag-additions-and-unbounded-augmentation-self-extensions.md)
applies to (14). The two copies of V contribute four independent
degree-one Tor classes, whose suspended words give

    dim Ext_A^(2r)(k_ε,k_ε)≥4^r,       r≥1.          (18)

Hence the augmentation has infinite projective dimension on both
sides. The left assertion follows from the same scalar Tor groups,
or field duality, without a claim that arbitrary module Ext groups
are unchanged by passing to the opposite algebra.

Both regular dimensions can now be decided. The source Nakayama
functor sends P_3 to P_0, and both are retained. Nakayama duality and
restriction to M=N⊕P_2^2 give an actual right A-module sequence

    0→a_0A→I_3→(k_ε)^5→0,                          (19)

where I_3 is right A-injective. The exponent is
dim Hom_S(M,P_0)=1+2·2=5. Equation (18) makes I_3 have infinite
right pd. Dualizing (19) gives a left projective middle term and
left injective quotient; the infinite left augmentation pd makes that
quotient have infinite pd too. Therefore

    id(_A A)=id(A_A)=∞.                              (20)

Morita invariance gives the same conclusion for the 71-dimensional
unitizer. These are structural proofs for every field and nonzero κ;
no bounded QPA prefix is used to infer infinity. Growing cosyzygies and
the correct Nakayama support alone still do not supply a finite side.

## Canonical implications

A remaining Frobenius finite-gap source must have cosyzygy dimensions
tending to infinity, in addition to its mixed projective parts and
the Nakayama-support restriction. Nonperiodicity without dimension growth
is insufficient. The cyclic quantum line modules do not supply that
growth, so extending their finite-gap probes has no expected value.

Section 5 supplies explicit sources with growing cosyzygies, but Section 6
closes the specified 35-dimensional flag by repeated augmentation
self-extensions and actual injective sequences. The general unitizer
route, possible mechanisms not using (6), and the separate dg and
corrected-counit routes are not resolved. No computational claim or
data/ file is produced by this proof.
