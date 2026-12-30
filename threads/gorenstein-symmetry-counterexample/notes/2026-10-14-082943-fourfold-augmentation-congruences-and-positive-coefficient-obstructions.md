# Fourfold augmentation congruences and positive-coefficient obstructions

Date: 2026-10-14T08:29:43+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: the recorded symmetric source over k=F₂(q), and its actual ordinary
cosyzygy flags. No GSC counterexample or finite regular side is constructed.

## 1. Source conventions and the augmentation test

Keep the actual source, coefficient maps and conventions of the
[Cartan/flag note](2026-10-14-072344-cartan-lattices-close-the-initial-deletion-and-isolate-a-third-cosyzygy.md).
In particular E_0 has four vertices, p is its fourth vertex f⊗f, and

    T=Cartan(E_0)=16 K,
    K=[[4,2,2,1],[2,2,1,1],[2,1,2,1],[1,1,1,1]],
    K^(-1)p=(1,-2,-2,4)^t.

For the actual side-projective bimodule F_0, with dimension matrix D, we have

    D=6T+T H T,        H an integer matrix,
    B=Cartan(S)=[[2T,D^t],[D,2T]]
      =32 [[K,3K+8K H^t K],[3K+8K H K,K]].            (1)

This is a necessary equality extracted from the existing bimodule, not
permission to replace it by an arbitrary integer matrix. Let N be the
recorded basic nonprojective right S-module, M_n=Ω_S^(-n)N and J_n=I_S(M_n).
For n≥1 use the flag

    F_n=F(S,M_n,e),        e=1-p_+-p_-,

where p_+,p_- are the upper/lower copies of p. Write f for its new vertex
and k_ε for the right augmentation simple. Every component of M_n is even,
by the recorded residues modulo 16.

Let j be the vector of multiplicities of S-projectives in J_n. Its two
omitted components are

    (j_+,j_-)=(m+1,0)   if n=3m, m≥1;
               (0,m+1) if n=3m+1, m≥0;
               (0,0)   if n=3m+2, m≥0.               (2)

These are the multiplicities from the actual induced resolution, not a
choice of multiplicities for an artificial Cartan matrix.

## 2. A fourfold congruence excludes the third cosyzygy uniformly

Suppose k_ε has finite projective dimension. Its finite resolution gives
integer coefficients (α_e,α_f) expressing its dimension vector as an
integer combination of the projective rows of Cartan(F_n).

All entries of the f-column except the f-diagonal are even: they are
components of M_(n+1). The diagonal is 1+dim Hom_S(M_(n+1),J_n), which is
odd because J_n is projective and every component of M_(n+1) is even.
Therefore the f-coordinate equation forces α_f to be ODD.

The equations in the six retained coordinates are

    α_e^t B_(e,e)+α_f j^t B_(*,e)=0.

Define an eight-coordinate vector β by

    β_e=α_e+α_f j_e,       β_+=α_f j_+, β_-=α_f j_-.

Then β^t B_(*,e)=0. Divide (1) by 32 and reduce this INTEGER equation
modulo 4. Writing β=(β_upper,β_lower), the retained-coordinate equations give

    (β_upper-β_lower)^t K has its first three coordinates zero mod 4.

Since K is unimodular, that difference vector is a multiple of K^(-1)p
modulo 4. Its fourth coordinate is consequently zero modulo 4. Thus

    α_f(j_+-j_-)≡0 (mod 4).

As α_f is odd, we have proved the necessary condition

    pd((k_ε)_(F_n))<∞  ==>  4 divides j_+-j_-.         (3)

In particular the n=3 input from the preceding checkpoint has infinite
augmentation-simple projective dimension for EVERY actual H in (1).
Its two-copy p_+ column is not enough: (3) would require 4 to divide 2.
The n=4,6,7 analogues fail for the same reason. For n not congruent to 2
modulo 3, (2)--(3) leave only

    n≡9 or 10 (mod 12).                              (4)

This is an integer Cartan proof. No bound on a resolution and no numerical
experiment is used. It rules out the n=3 finite-gap strategy; it does not
uniformly decide the two regular dimensions of that algebra for arbitrary H.

## 3. Other deletions do not evade this test for n≥3

For the finite-augmentation/finite-left strategy, the six-vertex deletion
above is forced when n≥3.

First, retaining either p_+ or p_- gives both regular infinities by the
component-residue obstruction: dim M_n at those vertices is ±4 modulo 16,
while all projective S-component dimensions are divisible by 16.

Second, each of the OTHER six projective types occurs in both J_n and
J_(n+1) for n≥3. Here is a source-level reason which does not presume a
complete enumeration of their multiplicities. Over the ten-dimensional
seed C_0, its recorded minimal resolution gives

    Ext_(C_0)^r(s,L_e)=k,        r≥1.

Inflation along C_0⋉DC_0→C_0 followed by restriction along the algebra
section is the identity exact functor. It therefore splits the induced
map on Yoneda Ext, so Ext_(C_0⋉DC_0)^r(s,L_e) is nonzero for every r≥1.
The tensor-product resolution and Künneth formula show that over E_0 the
(e,f) and (f,e) target simples occur in every positive degree, and (e,e)
occurs in every degree at least two. Upper/lower restriction in the actual
triangular source places these in J_r in degrees r and r-1 respectively.
This proves the asserted common support for n≥3.

Omitting any such common type creates the actual nonzero class hπ in
L/L² from Section 3 of the preceding note. The one-dimensional strong
no-loop theorem then makes the augmentation simple nonperfect. Thus if
left regular id and right augmentation pd are both finite, e must be
exactly 1-p_+-p_-.

For n≡2 (mod 3), J_n lies in add(eS). The
[recorded handed findim argument](2026-10-14-052642-finite-global-dimension-hosts-force-a-finite-end-algebra.md)
then gives right little finitistic dimension at most two and excludes
finite-left/infinite-right regular asymmetry. The original first simple
presentation also makes k_ε have pd≤1 here. No corresponding exclusion in
the opposite orientation is inferred from the handed findim bound.

Consequently (4) is the remaining congruence range for this finite-
augmentation GSC strategy when n≥3. This statement does not classify flags
whose augmentation simple has infinite pd, or all smaller deletions at n=1.

## 4. The two omitted rational projective coefficients

We next obtain a stronger obstruction for a substantial class of actual
coefficient choices. All rational vectors here describe necessary Euler
classes; they do not stand in for module actions or resolutions.

Let N_full=D(S⊗_Λ Z), before discarding projective summands, and put
ν=T^(-1)p. The actual upper/lower tensor quotients from the preceding note
identify its dimension vector as

    dimvec N_full=B a_0,       a_0=(ν,p-ν).           (5)

The top of S⊗_Λ Z is the top of Z: DΛ lies in the radical of S. The upper
component is X_0, and the lower top is the top of Q_0=Ω^(-1)X_0, also X_0.
Thus the injective envelope of N_full has p_+S and p_-S once each and no
other summands. Positive minimal cosyzygies agree with those of N: the
only discarded summands are projective, by the stable-locality argument
in the preceding note.

Recursively choose a_(r+1)=j_r-a_r, using the actual injective envelopes.
Then dimvec M_r=B a_r for r≥1. We only need the two omitted coordinates.
Since ν_p=1/4, (2), (5) and the first envelope give

    (a_(3m))_(+,-)=((2m+1)/4,-(2m+1)/4),        m≥1;
    (a_(3m+1))_(+,-)=((2m+3)/4,(2m+1)/4),       m≥0;
    (a_(3m+2))_(+,-)=(-(2m+3)/4,(2m+3)/4),      m≥0.   (6)

The other coordinates are not suppressed in the algebra; they cancel in
the Schur-complement equation below by the actual dimension identities.

## 5. A positive symmetric coefficient class makes the augmentation nonperfect

Assume now that the INTEGER matrix H in (1), considered as a matrix over
R, is symmetric positive semidefinite. Positivity refers only to these
ordinary numerical matrices, not to an order on the field F₂(q).

Then D is symmetric, and both

    G_+=D+2T=8T+THT,
    G_-=D-2T=4T+THT

are positive definite. Let σ_+,σ_- be their Schur complements at p after
deleting their first three coordinates. Equivalently

    σ_±=1/((G_±)^(-1))_(p,p).

Strict monotonicity under positive-definite comparison and T^(-1)_(p,p)=1/4
give

    σ_+>σ_-≥16.                                      (7)

Eliminating the six retained coordinates from B gives the two-by-two Schur
matrix

    Σ=[[a,b],[b,a]],
    a=(σ_+-σ_-)/2>0,       b=(σ_++σ_-)/2>0.             (8)

This follows by taking the sum and difference of the upper and lower
coordinate blocks. The retained block B_(e,e) is invertible because the
corresponding retained blocks of G_+ and G_- are positive definite.

The actual Cartan matrix of F_n is

    [[ B_(e,e),        (B a_(n+1))_e ],
     [ (B j_n)_e^t,    1+j_n^t B a_(n+1) ]].          (9)

Eliminating its first six coordinates shows that the coefficient of the
f-projective in any rational projective expression for k_ε is

    α_f=1/s_n,
    s_n=1+(j_n)_(+,-)^t Σ (a_(n+1))_(+,-).            (10)

For n=3m, m≥1, equations (2), (6), (8) give

    s_n=1+(m+1)((2m+3)a+(2m+1)b)/4 >1.

For n=3m+1, m≥0, they give

    s_n=1-(m+1)(2m+3)σ_-/4
       ≤1-4(m+1)(2m+3)≤-11.

In either case 1/s_n is nonzero with absolute value less than one, so it
cannot be an integer. The Cartan matrix (9) is nonsingular because its
retained block and s_n are nonzero. We have proved

    H symmetric positive semidefinite,
    n≥1, n≡0 or 1 (mod 3)
      ==> pd((k_ε)_(F_n))=∞.                          (11)

Together with the handed n≡2 restriction, this closes the intended
finite-augmentation route for these coefficient classes, not merely its
first n=3 member. In the scalar-unitizer subfamily n=3m, the same proof
needs only D symmetric and D-2T positive definite: then a,b in (8) remain
positive. The bound σ_-≥16 is used for the n=3m+1 conclusion.

## 6. All-free coefficient constructions fall into this excluded class

There is an actual finite way to choose the coefficient Y representing
I[-1] using only free E_0-bimodule projectives in its compression. Indeed
E_0^e is symmetric. Every finite module both admits a finite free cover and
embeds into a finite free module. A bounded complex can be compressed into
a stable module by finitely many mapping-cone/pushout steps using these
covers and embeddings; at a cone step, include the source into a free
injective and take the cokernel of the resulting monomorphism. Retain those
maps throughout. This produces a finite module Y and a stable identification
with I[-1], with all the introduced projectives FREE over E_0^e.

Forgetting either side sends I to a perfect E_0-complex, so Y is projective
on each side. The inherited stable maps U_H→I[-1] transport along this
identification to stable maps between bimodules, and hence have actual
bimodule representatives U_H→Y. Thus this is an available ordinary
coefficient choice, not a numerical prescription for Y.

The dimension-vector Euler matrix of I is 4T, as established by the finite
source-dual resolutions in the preceding note. A free E_0-bimodule has
matrix T·11^t·T. Therefore this all-free compression gives

    dimmat Y=-4T+t T·11^t·T

for an integer t. Choose a finite free bimodule Q surjecting onto Y, of
rank q_0, and retain the actual two twist maps in the kernel construction.
Its coefficient F_0 has

    dimmat F_0=6T+h T·11^t·T,       h=q_0-t∈Z.

Projectivity on the right makes D T^(-1)=6I+h T·11^t a nonnegative integer
matrix of projective multiplicities. Its p-diagonal is 6+64h, so h≥0.
Consequently H=h·11^t is symmetric positive semidefinite. EVERY such
all-free coefficient model is excluded by (11) at all n≡0,1 modulo 3.
Adding more free bimodule summands does not evade the obstruction.

Thus merely moving from n=3 to n=9 while retaining an all-free coefficient
model is not a useful repair. A surviving scalar-unitizer input must use a
coefficient whose projective correction class is not in the positive
symmetric regime above. This is a restriction on a necessary Euler test;
it is not a sufficiency assertion for an indefinite or nonsymmetric class.

## 7. A concrete nonfree next construction, with no passing test yet

A finite way to remove the arbitrary free inflation is to split

    F_0=F_min⊕P_0

with P_0 the maximal E_0^e-projective summand, and retain F_min. This is a
finite Krull--Schmidt construction over the same field. It does not mean
that the resulting dimension matrix is an arbitrarily selected H.

Keep the actual split inclusion/projection. Restrict the two branch maps
F_0→U_(H_i) to F_min, and project the actual v_0:X_0→F_0X_0 to F_min X_0.
The difference in the branch comparisons is the retained factorization
through P_0⊗_(E_0)X_0, an E_0-projective module. Thus all the Tate comparison
maps are unchanged. The coefficient remains projective on both sides, and
the graph (v_0,j) is still a monomorphism because its j-component is one.
The inherited triangular complete-resolution and symmetric-transfer
arguments consequently apply with these actual replacements. One must
rebuild Λ, S and N from F_min; it is not valid to keep the old source algebra
while deleting only its numerical projective contribution.

For that rebuilt source the first nonexcluded scalar-unitizer degree is
n=9. Put

    e=1-p_+-p_-, M=Ω_S^(-9)N, J=I_S(M),
    P=eS⊕J, R=End_S(P), X=Hom_S(P,M)⊂R,
    A_9=k·1_R+Ann_left,R(X).                          (12)

Here J_8 has neither omitted projective type, so it lies in add(eS) and
surjects onto M. Hence P generates M, proving the actual flag-to-unitizer
identification as before. J_9 contains p_+S four times and no p_-S. R is
symmetric with seven source types. The fourfold condition (3) no longer
excludes this degree.

This input has NOT passed the full integral Cartan test. H_min has not
been calculated or proved outside the positive regime; if it is inside,
(11) excludes this choice as well. The augmentation ideal and both finite
projective dimensions remain undecided. The sufficient target is still
p=pd(k_ε right A_9)<q=pd(X right A_9)<∞ from claim99. No finite-side bound
for A_9, or any other algebra, is claimed here.

## Canonical implications

The n=3 finite-gap input cannot work: its augmentation simple has infinite
pd for every coefficient representative. For n≥3, the intended finite-
augmentation/finite-left route must retain exactly the six nondistinguished
vertices; outside the handed finite-findim stratum, only n≡9,10 modulo 12
remain. All-free coefficient constructions, and more generally the positive
symmetric class in (11), fail this route uniformly. The first scalar-unitizer
input still to test is (12), with a rebuilt nonfree coefficient and no
certified finite projective dimension. No goal task is complete.
