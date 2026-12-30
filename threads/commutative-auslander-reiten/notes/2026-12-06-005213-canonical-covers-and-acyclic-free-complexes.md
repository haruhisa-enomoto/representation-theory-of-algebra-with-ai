# Canonical covers preserve ARC over Artinian TAC coefficients

Date: 2026-12-06, 00:45 JST.
Agent: /root/artinian. Constructing proof, not independently audited or owner-checked.

Let (A,m,k) be ANY commutative Artinian local ring. Let I=E_A(k)
and D=Hom_A(-,I) be Matlis duality of finite A-modules. The canonical
cover T=A⋉I is Artinian local Gorenstein: DT=A⊕I as a T-module via
the perfect I-valued pairing (x,y)↦the I-component of xy, using
End_A(I)=A. The same D on finite T-modules is their Matlis duality.
Assume A satisfies (tac), meaning that the A-dual of every acyclic
complex of finite free A-modules is acyclic. Then ARC(T) iff ARC(A).
Moreover every counterexample over T yields a nonfree totally reflexive
self-orthogonal A-module U extracted from a diagonal resolution column.
No field or equal-characteristic hypothesis is needed.

## A finite-sum form of relative grading

Let (A,m,k) be Henselian Noetherian local, R a finite nonnegatively graded
algebra with central R₀=A, s the maximum internal degree of R, and M a
finite rigid R-module. Some finite direct sum M^a has a finite integer
grading over R. For arbitrary local A the same holds after completion.

Use the formal intertwiner H at t=1 from [the relative grading argument](2026-12-06-003748-free-idealizations-and-relative-gradings.md), so
H(1)=1 and Hρ(a)=t^j ρ(a)H for homogeneous a∈R_j. It lives in
E[[t−1]]=E⊗_A A[[t−1]], E=End_A M a finite A-module. These equations
are a finite system of A[t]-linear equations on E[t] since R is finite
over central A. The (t−1)-adic completion of Noetherian A[t] is flat, so
H=Σ f_b(t−1)H_b(t) where H_b generate the kernel of the polynomial
system and f_b are power series with coefficients in A. Then
H₀(t)=Σ f_b(0)H_b(t) is a polynomial intertwiner with H₀(1)=id.
The determinant of its induced matrix on M/mM is a polynomial nonzero at 1.

Choose q̄ in an algebraic closure of k avoiding its finitely many roots
and of multiplicative order larger than s·dim_k M/mM. There are infinitely
many possible elements since we exclude only the finitely many roots of
T^h−1 for 1≤h≤s·dim_k M/mM. It lies in a finite extension of k.
Lift this extension to a finite free local extension A' using monic lifts
of irreducible polynomials in a generator tower. Each special fiber is
a field and A' remains Henselian. Choose any lift q of q̄. Nakayama
makes H₀(q) an automorphism of A'⊗M. Using a minimal generating set and
the determinant trick, choose a monic annihilator for H₀(q) with invertible
constant term; its degree can be chosen dim_k M/mM. Enlarge by another
finite free local extension A'' so the residue field splits its reduction.
Hensel factorization and CRT split A''⊗M into summands for distinct nonzero
residual eigenvalues λ. The relation H₀(q)ρ(a)=q^jρ(a)H₀(q) maps the
λ-summand to the q̄^jλ-summand, zero if that eigenvalue is missing. On
a component with a different residual eigenvalue, the original annihilating
factors evaluated at H₀(q) and q^{-j}H₀(q) have coprime reductions.

Infinite q̄-orbits admit integer coordinates. If q̄ has finite order N,
each of its orbits has at most dim_k M/mM occupied positions. Because
N>s·dim_k M/mM, at least s consecutive positions are empty in that
cyclic orbit: otherwise N≤s times the number of occupied positions.
Cut the cyclic numbering in this gap; a step of length 0≤j≤s cannot
cross the whole gap between two occupied positions. Thus all nonzero
actions raise integer degree by j. Restrict the resulting grading back
to R. As A'' is finite free over A, its underlying R-module is M^a.
The zero module and s=0 are immediate.

## The tail selection

By the finite-sum rule a T-counterexample yields a graded one over A.
Shift it to weights [0,d], call it X, and put (DX)_p=D(X_{d−p}).
A nonfree summand cannot become free on taking a finite direct sum.
Since Ext_T^{>0}(X,X) dualizes to Tor^T_{>0}(X,DX)=0, the end-weight
Tor formula of [the end-weight calculation](2026-12-06-002121-tor-at-the-end-weights-of-a-canonical-cover.md), which holds over every Noetherian local A,
applied to (X,DX), shows that one member has a minimal projective
resolution with generators in [0,d−1]. Replace X by DX if needed;
duality preserves self-Ext and freeness because T is Gorenstein.
Width zero is already impossible for nonzero X by the same formula.
Let P denote the confined minimal graded T-free resolution, and put
F_j=(A⊗_T P)_j for j=0,…,d−1. All complexes use lower homological
indices; superscript * denotes ordinary A-dual.

## The diagonal complexes resolve totally reflexive modules

For every j there is a termwise split exact sequence of A-complexes

    0→I⊗F_{j−1}→P_j→F_j→0,

where P_j is the component of weight j and nonexistent F_j are zero.
At the top P_d=I⊗F_{d−1} resolves X_d. Thus D applied to this
component, that is (F_{d−1})*, is exact in positive cochain degrees.

In general, if F is a bounded-below chain complex of finite free A-modules
in degrees ≥0 and F* is exact in positive degrees, prolong the exact
rightward coresolution beginning in ker(F₀*→F₁*) by a free resolution
of this kernel. The splice C is acyclic and (tac) makes C* acyclic.
Both C and C* are totally acyclic complexes of finite free modules.
The portion of C* with positive homological indices agrees with F.
Consequently F resolves U=H₀(F), a cycle of C* and a totally reflexive
A-module, and F* resolves U* in degree zero.

Apply this fact to F_{d−1}. Once F_j resolves U_j, the displayed
short exact sequence and H_{>0}(P_j)=0 show that I⊗F_{j−1} also
has no positive homology (the potentially incoming homology from F_j
one degree higher is zero). Dualizing by D makes F_{j−1}* exact in
positive cochain degrees. Induction gives finite totally reflexive U_j
for all the columns. For each j, I⊗F_j resolves I⊗U_j, since its
dual F_j* is acyclic in positive degrees. In particular U_j is a
coefficient module, not just a derived complex.

## Through two different coefficient modules

For any such totally reflexive U,V over the TAC ring, one has

    Ext_A^{>0}(U,V)=0 ⇒ Tor^A_{>0}(U,V*)=0
                      ⇒ Ext_A^{>0}(U,I⊗V)=0.

Choose free resolutions K,G of U,V* respectively. Reflexivity and
Ext_A^{>0}(V*,A)=0 identify G* with V in the derived category.
The A-dual of the bounded-below complex K⊗G computes RHom_A(U,V);
each term is a finite sum of finite free modules (totalize in lower
homological degrees). Under the first hypothesis this dual complex
is exact in positive cochain degrees. The splicing argument just
given yields that K⊗G is exact in positive homological degrees.
For the second implication use I⊗V ≅ D(V*) by finite Matlis
duality, then D Tor_i(U,V*) ≅ Ext_A^i(U,D(V*)).
This is the two-module variant of Lyle's self-pair splicing proof
(arXiv:2610.00022v1, source/tacar.tex, lines 456–466).

## Induction on the internal degree of maps

For a fixed integer h, take weight h of the endomorphism complex
Hom_T(P,P). Projection to free generators modulo I is a surjective
map of complexes to ⊕_p Hom_A(F_p,F_{p+h}). The kernel is
⊕_p Hom_A(F_p,I⊗F_{p+h−1}); a map in it has image in I·P and
kills I·P of the source. Both actions by the off-diagonal part of
the differential thus vanish on the kernel. Degreewise surjectivity
follows by lifting the matrix blocks over A⊂T. The complex Hom_T(P,P)
computes the ordinary self-Ext of X, with finitely many possible
internal shifts since P has bounded weight width. Hence its
weight-h cohomology is zero in positive cohomological degrees.

As all the diagonal and I-twisted complexes are now resolutions,
the long exact sequence gives, for every n≥1, an injection

    ⊕_p Ext_A^n(U_p,U_{p+h})
        → ⊕_p Ext_A^{n+1}(U_p,I⊗U_{p+h−1}).

For h<−(d−1) all pairs on the left are empty. Induct upward on h.
Vanishing of all positive Ext_A between pairs of index difference h−1
and the two-module result make the right side zero. This proves

    Ext_A^{>0}(U_p,U_q)=0   for all p,q.

The U_j additionally have Ext_A^{>0}(U_j,A)=0 by total reflexivity.
If ARC(A) holds, each U_j is free. Then its minimal free resolution F_j
has zero positive terms, hence so does P. This makes X free.
Conversely, an ARC witness U over A is totally reflexive: splice the
dual of its resolution by the same (tac) argument. The cross implication
with U=V gives Ext_A^{>0}(U,I⊗U)=0. Matlis duality also gives
Tor_{>0}^A(I,U)=0 from Ext_A^{>0}(U,A)=0. Thus T⊗_A U has a
T-free resolution induced from an A-free resolution and self-Ext
Ext_A^*(U,U)⊕Ext_A^*(U,I⊗U). All positive groups vanish. This module
is nonfree since reducing to A recovers U, and T is Gorenstein.
This proves the equivalence.

## Square-zero thickenings with free kernel

Constructing argument: /root/artinian, 2026-12-06. No independent audit.
Let R→A be any surjection of commutative Noetherian local rings with square-zero
kernel I≅A^r for r≥2. No section or common coefficient field is assumed.

For any finite M with Ext_R^{>0}(M,R)=0, necessarily Ext_R^{>0}(M,A)=0:
apply Hom_R(M,-) to 0→A^r→R→A→0. The groups E_i=Ext_R^i(M,A)
satisfy E_i≅E_{i+1}^r for i>0, so their finite generator counts are divisible
by all powers of r. Let P be a minimal R-free resolution and F=A⊗_R P.
Then F*=Hom_A(F,A) is an exact rightward complex above cochain degree 0.
By Ω_R A≅A^r, its homology in chain degree n≥1 is
H_n(F)≅Tor_1^R(A,M)^{r^{n-1}}.

Either of the following criteria gives Tor_1^R(A,M)=0.

* A satisfies (tac), meaning that every acyclic complex of finite free modules
  has acyclic dual. Prolong the positively exact complex F* on the left by a free
  resolution of the kernel of F₀*→F₁*. The resulting acyclic complex has acyclic
  dual. This agrees with the positive tail of F, forcing H_{>0}(F)=0.
* A is Artinian local of length L and type t with (r+1)t>L. Write b_n=rank P_n.
  Exactness and minimality of F* give t b_n≤(L−t)b_{n-1} for every n≥1: the
  previous image contains soc(F_n*) and the preceding map kills soc(F_{n-1}*).
  Length H_n(F)≤L b_n then grows strictly more slowly than r^n, unless
  Tor_1^R(A,M)=0.

In either case all Tor^R_{>0}(A,M) vanish. If M also has zero positive
self-Ext, the proof in [the free idealization proof](2026-12-06-003748-free-idealizations-and-relative-gradings.md) with 0→(M/IM)^r→M→M/IM→0
now applies verbatim: M/IM satisfies both ARC conditions over A and is free
iff M is free. In particular ARC(A) implies ARC(R) under either condition.
If every acyclic finite free complex over A is contractible, even the
regular-target hypothesis by itself forces M free: the acyclic splice of F*
is contractible, so the original minimal rightward tail has no nonzero
positive free term, forcing P_i=0 for i≥1.

## A trivial tangent direction with the other parameters active

Let B=k⊕b be a finite-dimensional split local radical-square-zero algebra,
r=dim b≥2; let R be a finite flat split local commutative B-algebra with
fiber A. If some nonzero coefficient subspace V of b is trivial in the
multiplication deformation, choose a splitting b=W⊕V such that
R=S⋉J where S is a (possibly nonsplit) deformation over k⊕W and
J≅A⊗_k V, viewed as S-module through S→A. Equivalently the v components
of the usual square-zero multiplication cocycle A⊗_k A→A⊗ b are
coboundaries and can be gauged away. A linear functional in the kernel of
the map b*→HH²(A) suffices. This applies always when r>dim HH²(A).

Give J weight one and S weight zero. The upper column of the (reversed)
dual Y=D_k R as R-module is F₁(Y)≅Cone(J⊗^L_S D J→D S). This follows
from 0→J⊗F₀→P₁→F₁→0 and the fact that P₁→Y₁=D S, F₀→D J are
resolutions. This cone cannot vanish: the dual of the degree-zero action
J⊗D J→D S is the homothety S→End_S(J), whose kernel contains the
nonzero W-part of S when W≠0. If W=0 its target is Mat_r(A), so again
it is not an isomorphism. Now for a finite graded R-module X with
Ext_R^{>0}(X,R)=0 apply the end-weight Tor formula to (X,Y). The
positive Tor vanishing and surviving top column of Y force F_d(X)=0
and bound all R-free generator weights in [0,d−1]. As R is graded-free
over B with an A-basis lift in S of weight zero, this resolution restricts
to a graded B-free resolution whose generator weights are bounded.
A nonfree finite graded B-module has a nonzero semisimple first syzygy;
successive syzygies of each simple summand contain words of arbitrary
length in any chosen basis element of V (weight 1). Their generator
weights are unbounded, contradicting the bound on Tor^B(k,X) from
the confined resolution. Thus X is B-free.

For an ordinary ARC candidate rigidity makes a multiple gradable, so
it too is B-free. The paired Ext reduction in existing claim 21 sends it to a
nonfree ARC fiber module. Conversely a fiber witness lifts over B by the
Ext² obstruction vanishing and paired Ext ascent (existing claim 76 proof).
This proves ARC(R) iff ARC(A) for this nonsplit class.

## Tensor coefficients from a connected graded algebra

Let B be finite dimensional connected positively graded commutative, and suppose
every acyclic complex of degreewise finite free B-modules is contractible. Let A be
any finite-dimensional split commutative local algebra over the same k and
R=A⊗_k B. Then ARC(R) iff ARC(A). For a finite graded X with positive
Ext_R(X,R) zero, put K=X⊗^L_A DA. Tensor associativity with DR=DA⊗DB and
finite linear duality give RHom_B(K,B)≅RHom_R(X,R) (as k-complexes).
K is bounded below and degreewise finite, so its minimal B-free resolution
F has finite free terms. The dual F* is rightward exact above degree zero.
Splice with a free resolution of its first kernel. The resulting acyclic
complex is contractible; positive free terms of F* must be zero because
the tail is minimal. For precision: its cycles are projective, so each
term is the direct sum of its preceding image and succeeding image. The
minimal outgoing differentials have no nonzero projective direct-summand
image (it would be split in the next term); this kills the positive tail.
Thus K is a finite free B-module in degree zero. Its graded reduction
K⊗^L_B k is supported in finitely many weights. By the interchange
of the two derived tensor factors this is (X⊗^L_B k)⊗^L_A DA. In each
weight X⊗^L_B k is a finite-type bounded-below A-complex; derived tensor
with DA detects its nonzeroness over local A (homology infimum or
derived Nakayama). Hence Tor_i^B(X,k) is supported in uniformly bounded
weights. In any graded minimal B-resolution lower generator weights
strictly increase, forcing finite B-pd; Artin locality gives B-freeness.
For a B-free ARC module, a free R-resolution P reduces to an A-free
resolution, and Hom_R(P,X), Hom_R(P,R) each have free B-terms and zero
positive cohomology. Splicing as above splits the rightward tails (remove
contractibles to make them minimal first), so reduction to k preserves
their vanishing. Thus X/bX satisfies ARC over A and is free iff X was
free. A multiple of any rigid module over k is gradable. The converse comes
from scalar extending A-witnesses by B.

## A Cohen–Macaulay coefficient ring

The constructing agent also obtained the following consequence. If x is regular on a local Noetherian ring A satisfying (tac), then B=A/(x) satisfies (tac). Given an acyclic complex C of finite free B-modules, cover it degreewise by a sum of contractible disks on finite free A-modules, with only finitely many disks at each degree. In the exact sequence K→P→C the kernel is acyclic and has finite free terms since each term of C has A-projective dimension at most one. Dualizing termwise gives a short exact sequence from the contractible P* through K* to Ext¹_A(C_•,A)=Hom_B(C,B), with the induced dual differential. Since K* is acyclic by (tac), the last complex is acyclic too.

Let A be complete Cohen–Macaulay with canonical module ω and satisfying (tac). A system of parameters is a regular sequence on both A and A⋉ω. Killing it reduces the canonical module to the injective hull over the Artinian parameter quotient. The established regular-element ARC equivalence for complete rings, applied in turn to both rings, now gives ARC(A⋉ω) iff ARC(A).
