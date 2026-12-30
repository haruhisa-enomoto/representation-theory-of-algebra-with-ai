# Durable claims: gorenstein-symmetry-proof

### 1. Ordered Ext elimination implies Gorenstein symmetry

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over any field with
`n=id(_A A)>=1` finite. In right modules put `T=D(A)` and let `S_1,...,S_r`
represent the indecomposable summands of `T,Omega T,...,Omega^(n-1)T`.
Draw an edge `j->i` when `Ext^1(S_i,S_j)!=0`. If the vertices reachable
from a nonzero `Ext^1(S_i,A)` induce an acyclic graph, then `id(A_A)=n`.
The construction gives a finite left `T^{perp>0}`-approximation of `A`
with cokernel filtered by these summands and an explicit finite size bound.

In particular symmetry holds if the minimal left injective coresolution
satisfies `Ext_A^q(I^j,A)=0` for `0<=j<=n-2` and `j+2<=q<=n`.
This includes `pd(_A I^j)<=j+1`, hence `domdim(A)>=n-1`, and the empty
condition at `n=1`. If either self-injective dimension is zero, both are
zero. A counterexample therefore has dominant dimension at most `n-2` and a reachable cycle in the displayed graph.

Evidence:
- [2026-09-05-145507](notes/2026-09-05-145507-ordered-ext-elimination-and-summand-extraction.md),
  Lemma 1, Theorem 2 and Corollary 3, including the size bound.
- [2026-09-05-135033](notes/2026-09-05-135033-cotilting-repair-and-finite-window-symmetry.md),
  the approximation criterion and original projective-dimension window.
- [2026-07-24-110711](notes/2026-07-24-110711-gsc-holds-at-injective-dimension-one.md),
  the original low-dimensional proof.

Dependencies: 3.

### 2. Canonical cosyzygy growth and localization degree

Status: proved/agent

Statement: Let A be finite-dimensional over any field, use right modules,
and put n=pd D(A)_A=id(_A A)<infinity. Let Z_j be the j-th minimal
right cosyzygy of A, with Z_0=A, I^0=E(A_A), and pd(0)=-infinity.
For j>=n, pd Z_j<=j forces Z_j to be injective. Thus id(A_A)<infinity
iff pd Z_j<=j for some j>=n, equivalently for every j>=n.
Put T=DA, F=- tensor_A^L T, G=RHom_A(T,-), using the canonical
left A-action on T, and L=cone(FG(A)->A) for the counit. For every q>0
there are natural k-vector-space isomorphisms

    H^q(L) = Ext_A^(n+q)(Z_n,A) = Ext_A^q(Z_n,Z_n).

Consequently id(A_A)<infinity iff L=0 iff Z_n is self-orthogonal.
If id(A_A)=infinity, there is a constant c in {2,...,n-1} such that
pd Z_j=j+c for all j>=n and sup H*(L)=c. Equivalently the greatest
nonzero positive self-Ext degree of Z_n is pd Z_n-n=c.

Evidence:
- [Canonical tilting completion](notes/2026-09-09-020650-canonical-tilting-completion-excludes-the-equality-staircase.md), sections 1–2.
- [Localization and cosyzygy self-extensions](notes/2026-09-09-192536-canonical-localization-and-cosyzygy-self-extensions.md), sections 1–4.
- [The two adjoints, the internal cut and finite length](notes/2026-12-12-093211-lifting-bounded-complexes-through-a-presilting-quotient-and-excluding-degree-one.md)

Dependencies: 25.

### 3. A finite approximation of the dual regular module decides GSC

Status: proved/agent

Statement: Let `id(_A A)=n<infinity`,
`X={left M:Ext_A^{>0}(M,A)=0}`, and `Q=_A D(A)`.
Then `A` is Gorenstein if and only if `Q` has a right `X`-approximation
by a finite-dimensional module. Equivalently, its projective cover
`P(Q)->Q` is a right `X`-approximation.
Dually, with `B={right M:Ext^{>0}(D(A)_A,M)=0}`, these are equivalent
to existence of a left `B`-approximation of `A_A`, and to the assertion
that `A_A->E(A_A)` is such an approximation.
In particular any exact `0->A_A->E->G->0`, with `E` in `B` and
`Ext^1(G,B)=0`, suffices. All statements hold for every finite `n`.

Evidence:
- [2026-09-05-135033](notes/2026-09-05-135033-cotilting-repair-and-finite-window-symmetry.md), Theorem 1 and its consequences; this replaces the
  truncation argument in the earlier n=2 proof.
- Auslander--Reiten, *Applications of Contravariantly Finite
  Subcategories* (1991), Theorem 5.4(a), pp. 140--141; exact source
  check in the note. The Wakamatsu lemma and the cotilting summand
  count are also used there.

Dependencies: none.

### 4. GSC is exactly left weak Gorensteinness at finite left injective dimension

Status: proved/agent (the implication from finite right injective dimension is also Huang, Proposition 4.7).

Statement: Let A be a finite-dimensional algebra with finite left regular injective dimension. Its right regular injective dimension is finite exactly when every finite left module X with Ext_A^j(X,A)=0 for all j>0 is Gorenstein-projective.

Evidence:
- [2026-07-31-202648](notes/2026-07-31-202648-weak-gorensteinness-is-the-general-n-kernel.md),
  Lemma RZ0, Theorems RZ1 and RZ2, Corollaries RZ3 and RZ4, with the
  audit of arXiv:1808.01809v2.
- [2026-07-24-113211](notes/2026-07-24-113211-master-reduction-to-cogenerator-syzygy-depth.md),
  Theorem F, the implication (2) to (1).

Dependencies: none.

### 5. Auslander-type criterion, visibility of the failure and known classes

Status: proved/literature (Huang, arXiv:2408.05468, Theorems 4.6, 4.9,
4.10 and the ultimately-closed remark; leaves [H1, Corollaries 3, 4] and
[HT, Lemma 3.4, Theorem 2.4] not audited locally); the Auslander-condition
special case is Auslander--Reiten, *k-Gorenstein algebras and syzygy
modules* (1994)

Statement: (a) If `id(_A A)<infinity`, then `A` is Gorenstein iff
`_A A` lies in `G_infinity(m)` for some `m`, iff every indecomposable
injective in the minimal injective coresolution of `_A A` has finite
projective dimension. In particular the Auslander condition
`pd I_j<=j` along that coresolution forces GSC for `A`.
(b) Hence a counterexample with `id(_A A)=n` has an indecomposable
summand of some `E^i(_A A)`, `0<=i<=n`, of infinite projective
dimension; dually the minimal projective resolution of `D(_A A)` contains
an indecomposable projective right module of infinite injective
dimension.
(c) GSC holds for left quasi Auslander algebras; for algebras with
`_A A` in `G_infinity(m)` and `A_A` in `G_infinity(m')^op`; and for every
algebra whose two regular modules have ultimately closed injective
coresolutions, in particular algebras of ultimately closed type: finite
global dimension, radical square zero, representation-finite,
torsionless-finite, and Loewy length `m` with `A/J^(m-1)`
representation-finite.

Evidence:
- [2026-07-31-204808](notes/2026-07-31-204808-free-auslander-type-half-and-syzygy-tower-collapse.md),
  section 5, Theorem P42-3 and the visibility corollary, section 6.
- [2026-07-24-115811](notes/2026-07-24-115811-ext1-form-defect-collapse-and-counterexample-signature.md),
  section 4, the Auslander--Reiten source check.

Dependencies: 4.

### 6. GSC is a finite test on the simple modules

Status: proved/literature (Xiao-Wu Chen, arXiv:1712.04587v1, the
corollary attributed to Auslander--Reiten and Beligiannis, and the
reduction of Gorenstein global dimension to simples); assembled here

Statement: Let `A` be an Artin algebra with `id(_A A)=n<infinity`. The
following are equivalent: (1) `A` is Gorenstein; (2) every simple left
module has finite Gorenstein-projective dimension; (3) every simple left
`S` has Gorenstein-projective dimension at most `n`; (4) `Omega^n S` is
Gorenstein-projective for every simple left `S`; (5)
`Omega^n(A/rad A)` is Gorenstein-projective. Each `Omega^n S` is
semi-Gorenstein-projective, and torsionless when `n>=1`.

Evidence:
- [2026-07-31-220634](notes/2026-07-31-220634-gsc-is-a-finite-test-on-the-simple-modules.md),
  the source audit and Theorem P49-1.

Dependencies: 4.

### 7. Syzygy-finite algebras are left weakly Gorenstein

Status: proved/agent from audited Ringel–Zhang inputs (arXiv:1808.01809v2, §§2–4).

Statement: (a) If for every indecomposable nonprojective
semi-Gorenstein-projective module `M` the set `{Omega^m M: m>=0}` is
finite up to isomorphism, then `A` is left weakly Gorenstein.
(b) Every syzygy-finite Artin algebra (`Omega^d(mod A)`
representation-finite for some `d`) is left weakly Gorenstein; hence a
syzygy-finite algebra with `id(_A A)<infinity` is Gorenstein.

Evidence:
- [2026-07-31-222012](notes/2026-07-31-222012-syzygy-finite-algebras-are-left-weakly-gorenstein.md),
  Lemma P50-1, Theorem P50-2, Corollary P50-3 and the sharpness section.
- [2026-07-31-202648](notes/2026-07-31-202648-weak-gorensteinness-is-the-general-n-kernel.md),
  Corollaries RZ5--RZ7 for the torsionless-finite families.

Dependencies: 4.

### 8. One-sided finite injective dimension and finitistic dimensions

Status: proved/agent

Statement: Let A be finite-dimensional over any field with
id(_A A)=n<∞, and let Z_j be its minimal right cosyzygies.
The little finitistic dimension of finite left A-modules is at most n.
Every Z_j has finite right projective dimension, and id(A_A)<∞
iff the sequence of these dimensions is bounded. A bound pd Z_j≤d
for all j gives id(A_A)≤d. Consequently finite little finitistic
dimension on the right implies Gorenstein symmetry for A. If GSC
fails, the left little finitistic dimension is finite and the right
one is infinite, witnessed by the finitely generated Z_j.

Evidence:
- [Cosyzygy boundedness and finitistic dimension](notes/2026-07-31-232000-cosyzygy-boundedness-and-the-finitistic-dimension-of-the-opposite-algebra.md), sections 1–4.

Dependencies: 2.

### 9. Canonical cosyzygy dimensions decide GSC over every field

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over any field and
assume `id(_A A)=n<infinity`. Write `Z_i` for the minimal right
cosyzygies of `A_A`, continuing by zeros after termination.
Then `id(A_A)<infinity` if and only if `dim_k Z_i` is bounded, if and
only if it has an infinite bounded subsequence. If `id(A_A)=infinity`,
then each `pd(Z_i)` is finite, `pd(Z_i)>=i`, and `dim_k Z_i` tends to
infinity. In particular a nonzero repeat in the minimal right
cosyzygy sequence certifies `id(A_A)=infinity` over every field.

Evidence:
- [2026-09-05-135327](notes/2026-09-05-135327-cosyzygy-growth-over-arbitrary-fields.md), Theorem 2 and the self-contained uniform-dimension lemma.
- [2026-08-01-023219](notes/2026-08-01-023219-cosyzygy-dimensions-decide-gsc-over-a-finite-field.md),
  original finite-field argument.

Dependencies: 8.

### 10. GSC reduces to the strongly connected blocks of the quiver

Status: proved/agent; (a) uses Fossum--Griffith--Reiten, LNM 456,
Theorem 5.2, audited only through secondary sources

Statement: (a) Let `A=kQ/I` be a basic Artin algebra, `C_1,...,C_m` the
strongly connected components of `Q`, and `A_i=e_i A e_i` for
`e_i=sum_{v in C_i} e_v`. Then
`findim A<=(m-1)+sum_i findim A_i`, and likewise for `A^op`. If every
`A_i` has finite finitistic dimension on both sides, `A` satisfies GSC.
In particular algebras whose quiver has no oriented cycle through two
distinct vertices satisfy GSC, with `findim<=r-1` for `r` simples.
(b) If every vertex has exactly one incoming and one outgoing arrow,
`kQ/I` is Nakayama, hence satisfies GSC.
(c) A GSC counterexample contains a strongly connected block algebra with
at least two vertices, with parallel paths, and with infinite finitistic
dimension on one side.

Evidence:
- [2026-08-01-081738](notes/2026-08-01-081738-gsc-reduces-to-the-strongly-connected-blocks.md)
- [2026-08-01-080924](notes/2026-08-01-080924-directed-algebras-satisfy-gsc.md),
  Theorem P81-1 and Corollary P81-2, the case of directed quivers.
- [Structural-step check](../../results/gorenstein-symmetry-proof/p74-scc-block-triangular-gf2.md)

Dependencies: 7, 8.

### 11. Full-rank presilting objects need not be silting

Status: proved/agent

Statement: Over some finite field there is a split basic algebra B of finite global dimension with 13 simples and an exceptional sequence of length 13 in its bounded derived category with nonzero right perpendicular. The corresponding full-rank presilting object admits no silting completion.

Evidence:
- [Literature reconnaissance on phantoms](notes/2026-07-24-185218-literature-reconnaissance-phantoms-and-co-gorenstein.md),
  with arXiv:2304.08417 and the unaudited arXiv:2402.13356 fetch.
- [Finite-data specialization preserving a nonzero orthogonal witness](notes/2026-09-09-185059-finite-field-k0-zero-complements-from-an-orthogonal-witness.md)
- [Absolute Hochschild vanishing and the obstruction to every silting generator](notes/2026-09-09-213938-absolute-hochschild-homology-and-the-silting-obstruction.md),
  with Kalck's example, the finite-residue-field fact, Keller's
  Hochschild splitting and the Aihara–Iyama silting K0 theorem.

Dependencies: none.

### 12. The localization algebra and all negative cosyzygy maps

Status: proved/agent

Statement: Let A be finite-dimensional over any field with
n=pd(D(A)_A)=id(_A A)<infinity. Write C_j for the minimal right
regular cosyzygies and L for the canonical DA-perpendicular
localization of A. Put C=C_n and S=End_A(C) modulo maps through
finite injectives. Then H^0(L)=S and the nonnegative cohomology
algebra is S direct_sum Ext_A^(>0)(C,C), with Yoneda multiplication.
For every r>=0,

    H^(-r)(L)=Hom_A(C_(n+r),C_n) modulo injective factorizations.

On positive Ext, the A-actions are target pushout and source pullback
through alpha_n, where alpha_j:A->End(C_j)/[injectives] is the
canonical cosyzygy action. At negative degree -r they are target
postcomposition through alpha_n and source precomposition through alpha_(n+r).
In particular L is bounded below exactly when the displayed stable
maps vanish for all sufficiently large r. No such vanishing is asserted.

Evidence:
- [Multiplication, canonical actions and finite-stage negative degrees](notes/2026-09-09-203857-the-full-localization-algebra-and-negative-cosyzygy-maps.md)

Dependencies: 2.

### 13. The localization unit controls the first nonzero self-Tor

Status: proved/agent

Statement: Let A be an ordinary finite-dimensional algebra over any
field and A->R a dg homological epimorphism, with degreewise finite
cohomology bounded above by c>0 and Q=H^c(R)!=0. The tensor square
of the canonical projection R->Q[-c] is zero in D(A^e).
For 1<=g<=c with H^(c-1)R=...=H^(c-g+1)R=0, put P=H^(c-g)R.
Then Tor_i^A(Q,Q)=0 for 0<=i<=g, and there is an exact A-bimodule
sequence, whose last map is the sum of cohomology products,

    0 -> Tor_(g+1)^A(Q,Q) -> P tensor_A Q direct_sum Q tensor_A P
      -> H^(2c-g)R -> 0.

If g=c, Q is a direct A-bimodule summand of Tor_(c+1)^A(Q,Q), so
c+1 is its exact first nonzero self-Tor degree. In particular Tor_1(Q,Q)=0
for every c>0. For c=1, put S=H^0R and C=coker(A->S). Naturally,

    Tor_2^A(Q,Q) is isomorphic to
    Q direct_sum (C tensor_A Q) direct_sum (Q tensor_A C)

as A-bimodules; no S-bimodule splitting is asserted.
Also Ext_left-A^i(Q,D(Q_A))=0 for 0<=i<=g; these left modules have
no common nonzero summand even after finite sums.

Evidence:
- [Zero top projection, functorial bar filtration and the exact multiplication kernel](notes/2026-09-09-231446-the-localization-unit-and-the-first-nonzero-self-tor.md)
- [The full second-Tor decomposition along the two unit sections](notes/2026-09-10-124306-first-regular-ext-and-the-two-localization-defects.md), sections 5–6.

Dependencies: none.

### 14. Radical layers bound finitistic dimension and exclude all algebra dimensions through nine

Status: proved/agent

Statement: Let J=rad A for a finite-dimensional algebra over any field.
If s≥2, A/J^(s−1) is representation-finite and the submodules of sums
of left J^s have finite representation type, the left little finitistic
dimension is finite. The same holds on the right. Both are finite if
dim J^s/J^(s+1)≤1 with the same quotient hypothesis, if A/J^t is
representation-finite and J^(2t+1)=0 for some t≥1, or if dim A≤9.
Over a finite field, if the left regular injective dimension is finite and the
right infinite, the largest indecomposable summand dimension of
ΩZ_i ∩ P_i J² tends to infinity, where P_i covers the i-th right
cosyzygy Z_i and ΩZ_i is its kernel.

Evidence:
- [Radical-layer argument, dimension bound and canonical intersections](notes/2026-11-18-081400-radical-layers-and-small-algebras.md)

Dependencies: 8, 9.

### 15. The third radical quotient detects failure of Gorenstein symmetry

Status: proved/agent

Statement: Let J=rad A, n=id(_A A)<∞, S=A/J and E_i(s)=Ext^i_right-A(A/J^s,A).
Write ψ for the Igusa–Todorov function and put b=1+ψ_right(A⊕S⊕ΩS). If E_i(3)=0 for some i≥max(1,n,b), then
id(A_A)=n. In a counterexample dim E_i(2) tends to infinity over any
field, and dim E_i(3) tends to infinity over any algebraic extension of
a finite field. If A/J is separable over the base field and the right
module J³ is eventually periodic up to twisting by an algebra
automorphism, then id(A_A)=n. In a failure also Extᶦ_left-A(DA,{}_A J³) is nonzero in all sufficiently high degrees, and its dimensions tend to infinity over fields algebraic over finite fields. For the target {}_A J² its dimensions tend to infinity over every field. In particular finite injective dimension of the left module J³ suffices for symmetry under the stated finite-left hypothesis. The opposite statements exchange sides.

Evidence:
- [The opposite radical-cube target and the injection from the dual syzygy](notes/2026-12-05-093216-the-opposite-radical-cube-test-for-the-infinite-regular-resolution.md)
- [Socle layers, the regular Ext test, and periodicity up to twist](notes/2026-11-18-084145-the-third-socle-layer-and-regular-ext.md)

Dependencies: 2, 8, 9.

### 16. Gorenstein asymmetry descends to the corner of finite-grade simples

Status: proved/agent

Statement: For basic A with n=id(_A A)<∞, let e sum the primitive
idempotents of the finite-grade left simple types. Then B=eAe
satisfies id(_B B)≤n and id(A_A)=∞ implies id(B_B)=∞. A smallest
counterexample over a given field therefore has all left simples of
finite grade. Over B the generator eA is self-orthogonal with injective
dimension n and endomorphism ring A^op. For an omitted primitive e_j,
eAe_j is nonprojective with Ext_B^{>0}(eAe_j,eAe_j⊕B)=0. If f
includes precisely the finite-grade left simples of
infinite Gorenstein-projective dimension, asymmetry forces the right
little finitistic dimension of fAf to be infinite. In particular at
least two such left simples must occur. At finite left regular dimension, symmetry is equivalent to each simple S with some Extᵈ_A(S,A)≠0 for d≥2 embedding in a possibly infinite left module of finite Gorenstein flat dimension. In a failure of excess c a fixed simple quotient of the stabilized top Ext has no such embedding and has nonzero regular Ext in some degree at least c+1.

Evidence:
- [Restricting the regular resolution and the long projective resolutions](notes/2026-11-18-094020-gorenstein-symmetry-descends-to-the-finite-grade-corner.md)
- [The recovered endomorphism algebra and self-orthogonal modules](notes/2026-11-18-094735-self-orthogonal-generators-on-the-finite-grade-corner.md)
- [Simple quotients and arbitrary finite-Gorenstein-flat-dimension targets](notes/2026-12-04-223018-embeddings-of-the-simple-quotients-of-the-stabilized-top-ext.md)

Dependencies: none.

### 17. Finitistic dimension is bounded by a corner omitting one simple

Status: proved/agent

Statement: Let A be basic over any field. Let B=eAe have right little
finitistic dimension b<∞, where e omits one primitive idempotent and
e≠0. Suppose Tor_j^B(Ne,eA)=0 for j>u for every finite-pd finite right
A-module N. Put −h=inf H^*(Cone(Ae⊗_B^L eA→A)). Then the right little
finitistic dimension of A is at most b+u+2−h, so finite id(_A A) gives
symmetry. One may take u=b if Ae has finite right B-pd, or u=pd_B(eA)
if this left pd is finite. One may also take u when Ω^u_left-B(eA) is
stably periodic and Tor_j^B(Ae,eA) vanishes eventually.

Evidence:
- [The bottom cohomology class, multiple omitted vertices and periodic tensor factors](notes/2026-11-18-102215-finitistic-dimension-from-a-corner-omitting-one-simple.md)

Dependencies: 8.

### 18. Disjoint resolution endpoints and two-simple injective-resolution anatomy

Status: proved/agent

Statement: Let A be basic over any field with finite n=id(_A A)≥1,
Σ_0={v: S_v embeds in soc(_A A)} and Σ_+ its complement. In the minimal
right projective resolution 0→P_n→…→P_0→DA_A→0, P_0∈add(e_(Σ_0)A) and
P_n∈add(e_(Σ_+)A), and likewise for every summand I_j=D(Ae_j). For split
basic A with two simple types, n=id(_A A)<∞, id(A_A)=∞, Σ_0={1}, Σ_+={2},
and c=pd Z_n(A_A)−n, the minimal right cosyzygies of P=e_2A satisfy
pd Z_q(P)=q+c for all q≥n, forcing pd I^j(P)≥j+c+1 for some
0≤j≤n−1−c; in particular pd E(e_2A)=n whenever c=n−1. For any basic two-simple A over any field with id(_A A)=2,
|Σ_0|=|Σ_+|=1; labeling Σ_0={1}, Σ_+={2}, the minimal right resolution
0→(e_2A)^(v_j)→(e_1A)^(b_j)⊕(e_2A)^(u_j)→(e_1A)^(a_j)→I_j→0 satisfies
pd I_j=2 iff v_j>0 iff b_j>0 iff Ext¹_left(S_1,Ae_j)≠0 iff
Ext²_left(S_2,Ae_j)≠0. In any basic two-simple counterexample at any finite n, both local corners
B_i=e_iAe_i are non-semisimple and none of _{B_1}(e_1Ae_2),
(e_1Ae_2)_{B_2}, _{B_2}(e_2Ae_1), (e_2Ae_1)_{B_1} is free.

Evidence:
- [Disjoint resolution endpoints and two-simple injective-resolution anatomy](notes/2026-11-21-194546-disjoint-endpoints-and-two-simple-injective-resolution-anatomy.md)

Dependencies: 2, 8, 17.

### 19. Ext-dg-algebra Koszul duality for GSC and connected graded symmetry

Status: proved/agent

Statement: For any finite-dimensional basic algebra A over any field k with
S=A/rad A, projective resolution P_.→S_A, Ext-dg-algebra Γ=End_A^.(P_.),
and E=Hom_A^.(P_.,DA_A)≅D(P_.), the equivalence Φ=Hom_A^.(P_.,−):
D^b(mod-A)→perf(Γ) gives id(_A A)=sup{i: H^i RHom_right-Γ(E,Γ_Γ)≠0} and
id(A_A)=sup{i: H^i RHom_left-Γ(P_.,_ΓΓ)≠0}; when A/rad A is separable over
k, the cobar model identifies P_.≃_ΓS and E≃S_Γ. For finite-dimensional
Koszul A with dual Γ=A^! of global dimension d, id(_A A)≤n iff the
cochain complexes C_r^R: 0→Γ_r⊗_S A_0→…→Γ_(r+d)⊗_S A_d→0 have H^i(C_r^R)=0
for all i+r>n, and symmetrically for id(A_A) via C_r^L; when Γ is right
(resp. left) Noetherian, id(_A A)<∞ (resp. id(A_A)<∞) is equivalent to
Artin–Zhang χ_r (resp. χ_l) on Γ. For any locally finite connected N-graded
k-algebra Γ (Γ_0=k) whose simple k_Γ has a finite resolution of length d by
finitely generated graded free modules, dim_k Ext*_right-Γ(k_Γ,Γ_Γ)<∞ iff
Γ is two-sided AS-regular of dimension d iff dim_k Ext*_left-Γ(_Γk,_ΓΓ)<∞. For Γ₀=kʳ with finite resolutions of the augmentation on both sides in finitely generated graded projectives, if every left simple has projective dimension d, finite total right regular Ext forces regular duality to permute the simple labels on both sides up to internal shifts in cohomological degree d.

Evidence:
- [Ext-dg-algebra Koszul duality for GSC and connected graded symmetry](notes/2026-11-21-194547-ext-dg-algebra-koszul-duality-and-connected-graded-symmetry.md)
- [A common projective dimension for the left simples and the top of the last Ext](notes/2026-12-05-002937-graded-regular-ext-when-all-left-simples-have-the-same-projective-dimension.md)

Dependencies: none.

### 20. Growth restrictions on a Koszul counterexample

Status: proved/agent

Statement: Let A=⊕_(i=0)^d A_i be split basic finite-dimensional Koszul
(A_0=k^s, A_d≠0) with Koszul dual Γ=A^!, Hilbert matrix H_A(t)=∑M_i t^i,
p(t)=det H_A(−t), id(_A A)<∞, and id(A_A)=∞. Then GKdim(Γ)≥2. If Γ is right
Noetherian, then p(t) is a product of cyclotomic polynomials with
(1−t)²|p(t) and 2≤GKdim(Γ)≤ord_(t=1)p(t). More generally, over any finite-dimensional nonnegatively graded A with A₀=kʳ and one finite regular dimension, if the jth term of a finite graded module’s minimal resolution is generated in degree q+sj for all large j with fixed s>0, every positive exponential growth rate limsup βⱼ^(1/j) is an algebraic unit. This applies to the total Betti sequence and to each individual projective label, on either side.

Evidence:
- [Koszul growth, qgr(Gamma) degree-drop, tropical shift-balance, Ore invariance, and matrix idealizers](notes/2026-11-21-222338-koszul-growth-qgr-degree-drop-tropical-balance-and-ore-invariance.md)
- [Algebraic-unit growth rates of individual Betti sequences](notes/2026-12-05-083001-algebraic-unit-growth-rates-for-eventually-pure-graded-resolutions.md)

Dependencies: 19, 48.

### 21. Rank inequalities for two-simple algebras at left injective dimension two

Status: proved/agent

Statement: Let A=⊕_(i=0)^d A_i be any positively graded split basic
two-simple finite-dimensional algebra over any field k (A_0=k², J=A_(≥1))
with id(_A A)=2, only the first simple in the left regular socle, arrow counts a_1=dim(e_1A_1e_1),
b_1=dim(e_1A_1e_2), minimal resolution
0→(e_2A)^(v_j)→(e_1A)^(b_j)⊕(e_2A)^(u_j)→(e_1A)^(a_j)→I_j→0, and
s_(j,m)=dim(soc(Ae_j)∩e_1A_me_j). Then: (1) for any U⊆e_2Je_2 with
(e_2J)U=0, v_j dim U ≤ b_j dim((e_1J)U) (and u_j dim U ≤ a_j dim((e_1J)U)
if v_j=0); (2) b_j ≥ a_1a_j − ∑_(m≥1:s_(j,m)>0) min(a_1s_(j,m), dim(e_1A_(m−1)e_j)−s_(j,m−1))
and u_j ≥ b_1a_j − ∑_(m≥1:s_(j,m)>0) min(b_1s_(j,m), dim(e_2A_(m−1)e_j));
(3) if e_2A_(≥2)e_1=0 and 0≠v∈e_2A_1e_1, then v_j ≤ b_j dim((e_1J)v) and
u_j ≤ a_j dim((e_1J)v).

Evidence:
- [Universal grade-two rank inequalities and two-simple Koszul exclusions](notes/2026-11-21-222339-universal-grade-two-rank-inequalities-and-two-simple-koszul-exclusions.md)

Dependencies: 18.

### 22. Detection by a generator of the graded singularity category

Status: proved/agent

Statement: Let A be nonnegatively graded, finite-dimensional over a field, with id(_A A)<∞. If the graded singularity category of left modules has a weak generator under cohomological shifts, then id(A_A)<∞. If A₀ has finite global dimension, the converse holds with a classical generator. In the infinite case all sufficiently high internal translates of the same nonperfect graded injective are right orthogonal in every cohomological degree to any fixed finite list of objects.

Evidence: [Stable Hom, internal degree separation and generation by a finite band](notes/2026-12-04-130221-generators-of-the-graded-singularity-category-and-regular-injective-dimension.md)

Dependencies: none.

### 23. The bounded targets in the ordinary left singularity category

Status: proved/agent

Statement: If id(_A A)<∞, the objects Y of the left singularity category C with Hom(X,Y[i])=0 for every X and all i≫0 are the image of Kᵇ(inj A). They vanish as a subcategory exactly when id(A_A)<∞. A fully faithful exact functor Cᵒᵖ→D_sg(B) to the singularity category of a finite-dimensional algebra suffices for symmetry if it has a right adjoint at B/rad B.

Evidence: [The ungraded quotient and its contravariant embedding criterion](notes/2026-12-04-130221-generators-of-the-graded-singularity-category-and-regular-injective-dimension.md#the-ungraded-quotient)

Dependencies: none.

### 24. Total cohomology in perfect Serre orbits over a finite field

Status: proved/agent

Statement: Over a finite field, indecomposable bounded complexes of finite modules over a fixed finite-dimensional algebra have finitely many isomorphism classes up to shift for fixed bounds on total cohomology dimension and on the negative degrees of nonzero self-Hom. If DA is perfect on the right, each indecomposable perfect right complex is periodic up to shift under −⊗ᴸ_A DA or its iterates have total cohomology dimension tending to infinity. A right projective of infinite injective dimension must have the latter behavior. The orbit conclusion extends to fields algebraic over a finite field.

Evidence: [Separated cohomological degrees and the endomorphism filtration](notes/2026-12-04-131847-total-cohomology-in-a-perfect-serre-orbit-over-a-finite-field.md)

Dependencies: none.

### 25. Full-count presilting objects with a perpendicular generated in low degrees

Status: proved/agent

Statement: Let B be a proper connective dg algebra over any field and T a presilting object of per B. Suppose the full right perpendicular of T in D(B) has a compact generator G with Hom(G,G[j])=0 for j>1. Then T has at most as many distinct indecomposable summands as H⁰B has simple types. In case of equality T is silting. Compactness is taken inside the perpendicular.

Evidence: [The two adjoints, the internal cut and finite length](notes/2026-12-12-093211-lifting-bounded-complexes-through-a-presilting-quotient-and-excluding-degree-one.md)

Dependencies: 31.

### 26. Graded Euler pairings and the highest degrees of finite-projective-dimension modules

Status: proved/agent

Statement: If A is nonnegatively graded, id(_A A)<∞ and A₀ has finite global dimension, the graded singularity-category Euler pairing of any object with any bounded graded left injective complex is defined and zero at every internal translation. If A₀=k² and id(A_A)=∞, there are a fixed nonzero integer Δ and a fixed positive ratio ρ such that every nonzero finite graded left module of finite projective dimension contains both simples, their respective highest degrees differ by Δ and their multiplicities at those degrees have ratio ρ. After shifting the indecomposable projectives to align those degrees, the two highest vertex spaces have isomorphic positive direct-sum powers as modules for the degree-zero endomorphisms of their sum.

Evidence: [Degree bounds on syzygies, the Cartan argument and the highest surviving layers](notes/2026-12-04-132655-euler-pairings-and-degree-constraints-from-the-graded-singularity-category.md)

Dependencies: 22.

### 27. Gorenstein symmetry through dimension two

Status: proved/agent

Statement: Over every field, if either regular injective dimension of a finite-dimensional algebra A is at most two, then both are equal. At any finite left regular dimension, a classical tilting right module U with Extʲ_(right A)(DA,U)=0 for j>2 implies the same equality.

Evidence: [The dual regular module and the next tilting test](notes/2026-12-12-082341-gorenstein-symmetry-through-dimension-two-and-the-next-tilting-test.md)

Dependencies: self-orthogonal-pathologies:60.

### 28. Truncation inside the canonical orthogonal

Status: proved/agent

Statement: Let A be finite-dimensional over any field, n=id(_A A)<∞ and R its nonzero canonical dg localization, with c=sup H*(R). The internal nonnegative truncation of the free R-module has ordinary cohomology in [0,c]; its highest group is HᶜR, and its next group is a quotient of Hᶜ⁻¹R. Either the truncation is finite-dimensional in cohomology or there exists a nonzero local complex with cohomology in [0,c−2]. These assertions hold on both sides.

Evidence: [Cellular truncation and the failure of finiteness in a partial localization](notes/2026-12-04-145758-truncating-the-free-module-in-the-canonical-orthogonal.md) · [A partial perpendicular to four injectives with only infinite ordinary modules](notes/2026-12-04-145758-an-ordinary-perpendicular-to-four-injectives-with-only-infinite-modules.md)

Dependencies: 2, 12.

### 29. Positive degree cycles at every compact generator of the regular perpendicular

Status: proved/agent

Statement: Suppose id(_A A) is finite and id(A_A) infinite over any field. In every finite decomposition G=⊕Gᵢ of any compact generator in the right perpendicular of DA, draw i→j with label max{q | Hom(Gᵢ,Gⱼ[q])≠0} whenever the set is nonempty. There is a directed cycle with label sum greater than its length. In particular every such G has nonzero self-Hom in some degree ≥2, including the localized regular object. At left dimension three the latter has highest degree exactly two.

Evidence: [The two adjoints, the internal cut and finite length](notes/2026-12-12-093211-lifting-bounded-complexes-through-a-presilting-quotient-and-excluding-degree-one.md) · [The shift argument with a class hypothesis](notes/2026-12-04-151721-positive-degree-cycles-for-any-compact-generator-of-the-regular-orthogonal.md)

Dependencies: 2, 25.

### 30. Regular localization and Cartan rank under a finite group action

Status: proved/agent

Statement: For a finite group G acting by algebra automorphisms, the skew group algebra A⋊G has the same two numerical regular injective dimensions as A. If the left regular dimension is finite, every cohomology group of its canonical dg localization is the direct sum, as a vector space, of |G| copies of the corresponding group for A. For split basic A with G acting freely on its simple labels, the Cartan matrix of the basic orbit algebra is nonsingular exactly when the rational kernel of the Cartan matrix of A has zero G-invariant subspace.

Evidence: [Frobenius adjunction, the free orbit matrix and the obstruction from positive Euler functions](notes/2026-12-04-152007-cartan-rank-and-the-canonical-localization-under-finite-group-actions.md)

Dependencies: 12.

### 31. Lifting finite complexes through a presilting quotient

Status: proved/agent

Statement: Let B be proper connective, T presilting in per B and G a nonzero compact generator in its full right perpendicular J. Set d=max{a | Hom(G,G[a])≠0}. If no nonzero object of J has Hom from G supported in [0,d−2], every finite-total module over REnd(T) lifts through RHom(T,−) to a finite-total B-module, and the gluing of the standard and G-generated t-structures restricts boundedly to D_fd(B). If T has as many distinct indecomposable summands as there are simple types of H⁰B, the internal finite-total heart in J has zero Grothendieck group. For B=A ordinary and T=DA perfect, a nonunimodular injective class matrix therefore forces such a nonzero object at every G. At highest localization degree two this gives nonzero at most countable-dimensional ordinary modules on both sides satisfying the respective perpendicular tests.

Evidence: [The two adjoints, the internal cut and finite length](notes/2026-12-12-093211-lifting-bounded-complexes-through-a-presilting-quotient-and-excluding-degree-one.md) · [Countable extraction](notes/2026-12-04-152759-an-ordinary-countable-module-in-every-excess-one-regular-orthogonal.md) · [Retraction for the internal heart](notes/2026-12-12-134238-branching-and-formal-deformations-in-the-regular-perpendicular.md#the-internal-grothendieck-group)

Dependencies: none.

### 32. Reduction to algebras with a projective generator class in the injective span

Status: proved/agent

Statement: From any finite-dimensional A over a field with 1≤n=id(_A A)<∞ one can construct a finite-dimensional B over the same field with id(_B B)≤n+1, with a right projective generator class in the integral span of its right injectives and with a triangle-equivalent right regular perpendicular. If A has infinite right regular injective dimension, so does B, and the highest nonzero degree of its canonical localization is exactly one greater than that of A. Thus Gorenstein symmetry reduces to algebras satisfying the stated class condition. From a failure with finite left dimension n and excess c, each pair (n+a+b,c+b) for a,b≥0 occurs with equivalent perpendicular and Morita-equivalent top stable syzygy algebra. A single scalar sink also realizes every (n,c′) with c≤c′≤n−1 over the same field. At each fixed n≥2 symmetry for all algebras is equivalent to excluding a split simple projective right summand of Extⁿ_(right B)(DB,B) at a scalar sink attached by one indecomposable of projective dimension n. At arbitrarily large finite dimensions the entire top Ext can consist of a fixed number of copies of one simple projective right module; its left factor is fixed over the old corner and both the left big finitistic dimension and the other primitive injectives’ projective dimensions stay bounded. The dual-regular sink repeats every old stable coefficient row a degree later, while the first-cosyzygy sink preserves every row degree. The conjecture also reduces to counterexamples of least positive excess, where excess is the highest cohomological degree of the localization. In any such counterexample a path of degree-(c−1) maps between localized primitive projectives goes from a head of a degree-c map to a tail of a degree-c map, with a length-zero path allowed and c the excess.

Evidence: [The sink construction, derived adjunction and the two shifts](notes/2026-12-04-152949-transport-to-a-projective-generator-class-in-the-injective-span.md) · [Lowering the highest degree by sink extensions](notes/2026-12-04-170046-lowering-the-highest-degree-of-the-regular-localization-by-sink-extensions.md) · [Both numerical increments](notes/2026-12-04-202423-raising-the-finite-regular-dimension-at-fixed-excess.md) · [The stable functor for the dual regular sink](notes/2026-12-04-202423-a-fully-faithful-stable-functor-for-the-dual-regular-sink.md) · [The adjoint pair for the first cosyzygy sink](notes/2026-12-04-202423-the-first-cosyzygy-sink-preserves-the-stable-injective-rows.md) · [Maximal excess at fixed dimension and the ordinary right dual](notes/2026-12-04-220415-maximal-localization-degree-at-the-original-regular-dimension.md) · [Simple projective summands and a right-projective top bimodule](notes/2026-12-04-220930-projective-summands-of-the-top-regular-ext-at-one-vertex.md) · [A fixed top bimodule in unbounded regular dimensions](notes/2026-12-04-222520-a-fixed-top-ext-bimodule-in-unbounded-finite-regular-dimensions.md)

Dependencies: 2, 12.

### 33. Total regular Ext and a normalized matrix rank

Status: proved/agent

Statement: For n=id(_A A)<∞ let δ be the infimum of ∑ⱼ dim Extʲ_A(X,A)/dim X over nonzero finite left modules X, including degree zero. If id(A_A)<∞ then δ>0. If δ=0 there exists a unital map from A to a stably finite normalized rank ultraproduct of matrix algebras over the ground field which contracts the right projective resolutions of every finite injective under tensor.

Evidence: [The uniform estimate and rank ultraproduct](notes/2026-12-04-155415-finite-modules-with-small-total-regular-ext.md)

Dependencies: none.

### 34. Shorter complexes in the regular perpendicular at every positive excess

Status: proved/agent

Statement: Let A be finite-dimensional over any field, with finite left regular dimension and nonzero canonical localization of highest degree c≥2. On each side there is a nonzero local complex with ordinary cohomology in at most c consecutive degrees, represented by a bounded complex of at most countable dimension. Either there is such a complex of width at most c−2 or the infimum of total regular defect divided by total cohomology dimension on finite complexes of width at most c−1 is zero. Here the left defect is total cohomology of DA⊗ᴸ_A X and width is the largest occupied degree minus the smallest.

Evidence: [Finite hearts, truncations over a nonpositive dg algebra and countable extraction](notes/2026-12-04-160018-shorter-complexes-in-the-regular-perpendicular-at-every-positive-excess.md) · [Finite-complex estimates, compact truncations and an ordinary comparison](notes/2026-12-04-161749-finite-complex-ext-bounds-and-the-truncation-of-a-compact-object.md)

Dependencies: 28, 29.

### 35. Lowering the finite regular dimension by shifted tilting modules

Status: proved/agent

Statement: Let n=id(_A A)≥2 be finite, assume the first j<n terms of the minimal injective resolution of A_A are projective, and put V=Extⁿ_(Aᵒᵖ)(DA,A). For 1≤j<n the j-th shifted tilting algebra has finite left regular dimension between n−j and n, strictly below n exactly when the right projective cover of V is injective. It preserves finiteness of the opposite side and the highest degree of a nonzero canonical localization. The coshifted construction under the dual prefix hypothesis has the corresponding test on the left projective cover of V. Without a prefix hypothesis, End_A(DA⊕Z_j) has a right injective of projective dimension n for every j≥n, where Z_j is the j-th right regular cosyzygy.

Evidence: [Shifted algebras, the partial shift, forward-closed corners and endomorphisms of all injectives with a cosyzygy](notes/2026-12-04-160018-regular-dimensions-of-shifted-and-cosyzygy-endomorphism-algebras.md)

Dependencies: 2, 12, 16.

### 36. Vanishing in the singularity category of a complementary corner

Status: proved/agent

Statement: Let A be basic and finite-dimensional over any field, with n=id(_A A) finite and at least two. Let B=eAe be a Gorenstein corner obtained by deleting one primitive idempotent f. For n≥3, symmetry holds if Hom(N,N[q]) vanishes throughout some interval of n−2 consecutive positive degrees in the singularity category of B, where N=fAe. At n=2, for arbitrary B, the nonperfect restricted right injectives individually generate the same thick subcategory after adjoining B. In particular B has at most one block of infinite left regular dimension.

Evidence: [Nilpotent matrices and restriction to the corner](notes/2026-12-04-170802-gorenstein-corners-and-the-restrictions-of-primitive-injectives.md) · [Stable self-extensions and the elementary Frobenius case](notes/2026-12-04-171123-singular-self-extensions-and-frobenius-corners.md) · [The two-simple middle maps](notes/2026-12-04-162227-the-middle-maps-over-two-local-corners-and-two-term-presilting.md) · [The residue fibre product and a quadratic crossed product](notes/2026-12-04-172009-gluing-two-copies-of-a-corner-at-one-primitive.md)

Dependencies: 17, 18, 38.

### 37. A torsion-class interval at dimension three

Status: proved/agent

Statement: If id(_A A)=3 and some functorially finite torsion class contains DA and lies in the kernel of Ext³_(right A)(DA,−), then id(A_A)=3. The interval has such a member exactly when the kernel contains a faithful τ-rigid module. A right approximation of DA by a resolving class of modules of projective dimension at most one containing Ω²DA suffices. In contrast, even at global dimension two the analogous interval using Ext² can lack any functorially finite member and the left torsion class generated by Ext²_(right A)(DA,A) can fail functorial finiteness.

Evidence: [The dual regular module and the next tilting test](notes/2026-12-12-082341-gorenstein-symmetry-through-dimension-two-and-the-next-tilting-test.md) · [Tilting, filtration lengths and the ten-dimensional example](notes/2026-12-04-162227-torsion-classes-between-the-injectives-and-the-kernel-of-second-ext.md) · [The seven-dimensional example](notes/2026-12-04-140035-a-bounded-two-degree-object-in-the-canonical-orthogonal.md)

Dependencies: 27.

### 38. The last projective of infinite injective dimension

Status: proved/agent

Statement: Let A be finite-dimensional over any field with n=id(_A A)<∞. If thick(DA) contains all but one indecomposable summand of a basic silting generator of per(right A), then id(A_A)=n. In particular a counterexample must have at least two indecomposable right projectives of infinite injective dimension and two right injectives of projective dimension at least two. Some primitive right injective must use projectives of infinite injective dimension in two degrees of its minimal resolution at distance at least two. At c=n−1, in particular at n=3, two distinct such projectives must occur in degrees zero and n of a single primitive injective resolution.

Evidence: [Localization over a local dg algebra and the surviving terms of injective resolutions](notes/2026-12-04-164806-the-last-projective-of-infinite-injective-dimension.md) · [The two surviving endpoints](notes/2026-12-12-121937-the-negative-degrees-of-the-derived-duals-of-the-simples.md)

Dependencies: 2, 12, 18, 29.

### 39. Deleting one projective from the regular localization

Status: proved/agent

Statement: Suppose A has finite left and infinite right regular injective dimension. Let Gᵢ be the localized indecomposable projectives in a basic projective generator, and let Sᵢ be the corresponding right simple. If RHom_A(DA,Sᵢ)≠0, the Gⱼ with j≠i generate the compact localization or admit a directed cycle of nonzero maps Gₐ→Gᵦ[p] with total weight ∑(p−1)>0. The same result holds for the summands of any basic silting generator and its associated simples.

Evidence: [Relative localization, the bar construction and the two surviving vertices](notes/2026-12-04-170046-deleting-a-primitive-projective-from-the-regular-localization.md)

Dependencies: 16, 29, 38.

### 40. Maximal localization degree under a one-tilting equivalence

Status: proved/agent

Statement: If id(_A A)=n is finite and the canonical localization has highest cohomological degree n−1>0, then the localization of the endomorphism algebra of any classical tilting right A-module of projective dimension at most one has highest degree at most n−1.

Evidence: [Top-degree calculation for an arbitrary one-tilting module](notes/2026-12-04-170046-ordinary-mutations-of-a-two-simple-dimension-two-counterexample.md)

Dependencies: 2, 12.

### 41. One-vertex descent of the full regular perpendicular

Status: proved/agent

Statement: Let A be basic with finite left regular dimension, delete one primitive f, and put e=1−f≠0, B=eAe. If fAe has finite right B-projective dimension or eAf has finite left B-projective dimension, B has finite left regular dimension and asymmetry of A implies asymmetry of B. Under the second hypothesis fAe has finite right B-projective dimension and the two full regular perpendiculars are equivalent. The canonical dg algebra of B is then the corner eR_Ae with its induced B-action. Without assuming either regular dimension finite, suppose the right simple at f has finite projective dimension and no positive self-Ext. Then the left regular dimension of A is finite exactly when the left regular dimension of B and id(_B eAf) are finite. The right regular dimension of A is finite exactly when the right regular dimension of B and pd(_B eAf) are finite. If the deleted left or right projective is simple, the degree-n top left Ext of the remaining right injectives is a quotient of the restriction by tensoring down, and the comparison is an isomorphism when the right projective is simple.

Evidence: [The derived idempotent quotient and the two column modules](notes/2026-12-04-171123-one-vertex-descent-of-the-full-regular-perpendicular.md) · [Both regular dimensions for a deleted self-orthogonal simple](../gorenstein-symmetry-counterexample/notes/2026-12-04-212717-the-two-regular-dimensions-after-marking-the-penultimate-module.md) · [The retained top Ext and ordinary bidual evaluation](notes/2026-12-04-215858-top-regular-ext-after-deletion-of-a-projective-simple.md)

Dependencies: 2, 12, 17.

### 42. Removing nodes preserves asymmetry

Status: proved/agent

Statement: Let A be basic over any field with finite left regular injective dimension. If f is a sum of primitive idempotents satisfying (rad A)f(rad A)=0 and e=1−f≠0, then fAe has finite projective dimension as a right eAe-module and eAe has finite left regular injective dimension. Infinite right regular injective dimension of A passes to eAe. In particular every counterexample descends to one with no such primitive idempotents. For primitive f the same descent holds if (rad A)f(rad A) is projective on one A-side and of finite projective dimension on the other. If this ideal is right A-projective, finite left A-injective dimension of the ideal also suffices.

Evidence: [Singular evaluation, periodic simple modules and restriction to the corner](notes/2026-12-04-174839-removing-nodes-from-a-one-sided-gorenstein-algebra.md) · [The nilpotent quotient, corner lifting and the seven-dimensional example](notes/2026-12-04-181301-projective-radical-products-through-a-vertex.md)

Dependencies: 41, gorenstein-symmetry-counterexample:174.

### 43. Three consecutive silting weights exclude a strict self-embedding

Status: proved/agent

Statement: For a finite-dimensional algebra A let F be a fully faithful exact endofunctor of per A and P,Q silting generators. If some positive iterate of F takes P into a shift of the summand-closed extension product of add Q, add Q[1], add Q[2], then F is an equivalence. For the right Serre functor this implies Gorenstein symmetry.

Evidence: [The dual regular module and the next tilting test](notes/2026-12-12-082341-gorenstein-symmetry-through-dimension-two-and-the-next-tilting-test.md)

Dependencies: self-orthogonal-pathologies:60.

### 44. The Cartan kernel and unbounded Nakayama translates

Status: proved/agent

Statement: Let A be basic over any field with finite left regular dimension, C its ordinary Cartan matrix, and G the matrix of right injective classes in the projective basis. Put K=ker_ℤ C and h=corank_ℚ C. Then K₀ of the compact regular localization is K/GK. For a bounded finite regular-orthogonal complex W of nonzero vertex Euler vector, some one of its first h translates under −⊗ᴸ_A DA has unbounded cohomology.

Evidence: [The integral lattice, cohomology bounds and the comparison attaining the escape bound](notes/2026-12-04-180257-finite-nakayama-translates-and-the-integral-cartan-kernel.md)

Dependencies: 29, 33.

### 45. A single morphism space in the right singularity category

Status: proved/agent

Statement: For A finite-dimensional over any field with finite left regular dimension, put S=A/rad A and let C be its right singularity category. For every finite right M, Extⁱ(M,A) vanishes eventually if and only if Hom_C(M,S[j]) has finite dimension for some integer j. Otherwise this space has dimension ℵ₀ for every j. In particular finiteness of End_C(S) detects symmetry. Over any finite-dimensional algebra the minimal right approximation to the left S by arbitrary Gorenstein-projectives has either finite dimension or dimension at least 2^ℵ₀, and the finite case is precisely virtual Gorensteinness.

Evidence: [Stable cohomology, the regular dual and compact acyclic complexes](notes/2026-12-04-183003-a-single-morphism-space-in-the-right-singularity-category.md) · [The two adjoints and the size of the approximation](notes/2026-12-04-183003-the-size-of-a-gorenstein-projective-approximation-of-the-semisimple-module.md)

Dependencies: none.

### 46. A regular-perpendicular complex tested by all modules of small projective dimension

Status: proved/agent

Statement: Suppose n=id(_B B) is finite and id(B_B)=∞. There exists a nonzero right complex Y with cohomology in [0,n−2], with RHom_B(DB,Y)=0 and RHom_B(N,Y) supported in the same interval for every finite right N of projective dimension ≤n−1. At every n the corresponding left complex with cohomology in [−(n−2),0] has no nonzero direct summand of finite total cohomology.

Evidence: [Scalar extensions, simultaneous tests and a Kronecker comparison](notes/2026-12-04-185704-adjoining-scalar-vertices-and-testing-the-regular-perpendicular.md) · [Sink tests, support and the dimension-vector cones](notes/2026-12-04-192031-source-and-sink-tests-and-the-two-dimension-vector-cones.md) · [Projective denominators and the fixed-dimension brick family](notes/2026-12-04-195656-projective-denominators-and-families-of-regular-orthogonal-bricks.md) · [Finite sources in the whole cohomological range](notes/2026-12-05-004647-finite-sources-and-the-derived-restriction-to-a-generator-containing-all-simples.md)

Dependencies: 34.

### 47. Strongly connected algebras with universally singular graded Cartan matrices

Status: proved/agent

Statement: For every nonzero basic finite-dimensional algebra B over any field, there is a strongly connected basic algebra E over that field whose two regular injective dimensions are the respective dimensions of B raised to at least two. The radical associated graded of E has two infinite regular dimensions. For every group grading of E with homogeneous radical, neutral primitive labels and neutral semisimple quotient, the graded Cartan is singular after evaluation in every nonzero finite-dimensional representation over every field.

Evidence: [Scalar-vertex completion and the graded projective columns](notes/2026-12-04-185921-reducing-gorenstein-symmetry-to-universally-singular-graded-cartans.md) · [The symmetric five-vertex factor and an explicit filtered injective resolution](notes/2026-12-04-185921-a-minimal-injective-resolution-and-the-radical-filtration.md)

Dependencies: none.

### 48. Extremal generator degrees of graded injective resolutions

Status: proved/agent

Statement: Let A be nonnegatively graded over any field with semisimple A₀ and finite left regular dimension. At each primitive projective label in each minimal graded right injective resolution, take its largest generator degree over all the terms, with missing entries equal to −∞. If a unique permutation attains a finite maximum total in the resulting square matrix, the two regular dimensions are equal. The corresponding unique-minimum test on the smallest degrees also suffices. In a split two-label failure the largest shifts and the smallest shifts each have a common positive gap, in the same vertex ordering. The smaller gap equals the shortest degree from the first vertex to the second. A finite sequence of graded derived mutations then reaches a least-weight square-zero bimodule supported at all four corners of a dg Kronecker algebra on at least two arrows. With two arrows its left and right matrix pencils at maximal least weight are regular and have disjoint projective spectra.

Evidence: [The graded regular localization, its lowest weights and the Kronecker calculation](notes/2026-12-04-185921-the-extremal-generator-degrees-in-graded-injective-resolutions.md) · [The finite sequence of mutations](notes/2026-12-04-191259-mutating-the-least-weight-of-a-two-vertex-regular-localization.md) · [The spectra of the two matrices](notes/2026-12-04-191259-the-two-matrix-pencils-at-the-maximal-least-weight.md)

Dependencies: none.

### 49. Lowering projective dimension by tilting at the penultimate syzygy

Status: proved/agent

Statement: Let P be a finite self-orthogonal right A-module of projective dimension n≥2, S its basic penultimate syzygy, E=End(S), J=rad E and M=Ext¹(S,S). Draw i→j if eᵢ(M/MJ)eⱼ≠0. If no cycle is reachable from a right-top label of Ext¹(S,A), a classical tilting module of projective dimension at most one carries P by derived equivalence to an ordinary self-orthogonal module of projective dimension at most n−1. Starting with P=DA, a failure of symmetry must therefore reach such a module of projective dimension at least three with a reachable cycle, after at most n−3 successful changes.

Evidence: [Finite universal extensions and the two-term tilting equivalence](notes/2026-12-04-192031-lowering-the-projective-dimension-of-a-full-partial-tilting-module.md) · [The vertexwise recurrence](notes/2026-12-04-192031-source-and-sink-tests-and-the-two-dimension-vector-cones.md) · [The dual regular module and the next tilting test](notes/2026-12-12-082341-gorenstein-symmetry-through-dimension-two-and-the-next-tilting-test.md)

Dependencies: 27.

### 50. Stable endomorphisms and biduals of the first injective syzygies

Status: proved/agent

Statement: At left regular dimension two, let U=Ω(DB_B) and C its stable endomorphism algebra. If the right little finitistic dimension of C is zero then U* is reflexive. Over every field V=Ext²_(right B)(DB,B) can have arbitrarily fast exponential Betti growth on algebras with both regular dimensions two and a single stable brick type. A proper split evaluation on a first injective syzygy occurs at regular dimension three.

Evidence: [The exact obstruction over C](notes/2026-12-04-200604-stable-endomorphism-algebras-in-each-regular-ext-degree.md) · [Double Ext and finite Gorenstein-projective dimension](notes/2026-12-04-200604-double-regular-ext-and-the-first-map-between-injective-syzygies.md) · [The scalar examples](notes/2026-12-04-200604-arbitrarily-fast-betti-growth-with-a-scalar-stable-endomorphism-algebra.md) · [The repeated syzygy](notes/2026-12-04-200604-the-repeated-syzygy-of-the-regular-cosyzygies-at-a-scalar-stable-algebra.md) · [The two endomorphism constructions](notes/2026-12-04-200604-regular-dimensions-of-the-two-hosts-for-a-nonprojective-dual.md) · [The earlier construction and its triangular comparisons](notes/2026-12-04-193043-stable-endomorphisms-of-the-first-syzygy-of-the-dual-regular-module.md) · [Overlaps between primitive injective syzygies](notes/2026-12-04-202423-shared-injective-syzygies-and-the-dual-of-first-regular-ext.md) · [Split bidual evaluation over semisimple stable algebras](notes/2026-12-04-202934-high-right-syzygies-and-the-semisimple-top-regular-row.md) · [A split evaluation at regular dimension three](notes/2026-12-04-203142-split-bidual-evaluation-at-regular-dimension-three.md) · [The dual regular module and the next tilting test](notes/2026-12-12-082341-gorenstein-symmetry-through-dimension-two-and-the-next-tilting-test.md)

Dependencies: 2, 27.

### 51. Stable endomorphism algebras in every regular Ext degree

Status: proved/agent

Statement: For 2≤n=id(_B B)<∞ over any field and 1≤r<n, put Uᵣ=Ωʳ(DB_B), Cᵣ=stable End_B(Uᵣ), Wᵣ=D(_B Cᵣ) via the syzygy action, and Mᵣ=Ext¹_B(Uᵣ,B). If Extʲ_B(Wᵣ,B)=0 for 0≤j<r and Mᵣ is positive-Ext-orthogonal in the second variable to every finite right Cᵣ-module of projective dimension at most r, for every r, then id(B_B)=n. Alternatively each r may satisfy grade(Wᵣ)≥r+hᵣ with right little finitistic dimension of Cᵣ at most hᵣ. For r=n−1 alone, grade(Wᵣ)>hᵣ under that same finitistic bound excludes excess n−1. When Cₙ₋₁ is semisimple, excess n−1 occurs exactly when Hom_B(Wₙ₋₁,B)≠0. In every finite dimension, symmetry is equivalent to the absence of nonprojective modules of projective dimension one among stable summands of n-th right syzygies.

Evidence: [Injective rows, their coefficients, and convergence in the necessary degrees](notes/2026-12-04-200604-stable-endomorphism-algebras-in-each-regular-ext-degree.md) · [Direct summands of high syzygies and semisimple coefficients](notes/2026-12-04-202934-high-right-syzygies-and-the-semisimple-top-regular-row.md)

Dependencies: 2.

### 52. A finite summand of the derived tensor with the dual regular module

Status: proved/agent

Statement: Let A have finite left regular dimension and X be a nonzero left module with DA⊗_A X=0 such that tensoring with X preserves all injections of finite right projectives. If symmetry holds, DA⊗ᴸ_A X is nonzero and has no nonzero direct summand with bounded finite-dimensional cohomology. Over every finite field and for every m≥2 there is a four-vertex algebra of dimension 4m+10 and global dimension two with a rank model passing all these injection tests. Only two primitive rows of degree-one Tor survive. Their total normalized rank 7/(m+2) attains the lower bound for rank models contracting the other two rows of that algebra, and the rational matrix image has no nonzero PI quotient. For split A and a faithfully ranked von Neumann regular target R satisfying the same degree-zero and injection tests, if DA⊗ᴸ_A R is concentrated in one positive degree and its homology factors through a split Euclidean hereditary quotient, symmetry forces the rational matrix image to embed in finite matrices over k(t).

Evidence: [The summand criterion, the finite-field representations and the sharp rank bound](notes/2026-12-04-201521-two-surviving-middle-rows-in-a-finite-field-rank-model.md) · [Two-arrow representations and the supported input](notes/2026-12-04-211725-finite-rank-two-arrow-representations-in-the-derived-tensor.md) · [Split Euclidean quotients](notes/2026-12-04-211725-finite-rank-representations-of-split-euclidean-quotients.md) · [Bounded defects without a finite matrix representation](notes/2026-12-04-215638-partial-injective-tests-without-finite-matrix-representations.md)

Dependencies: none.

### 53. Upper Serre dimension and ordinary derived descent

Status: proved/agent

Statement: Let A have finite left regular dimension n≥2. Its upper Serre dimension is n exactly when every ordinary tensor power over A of the bimodule Extⁿ_(right A)(DA,A) survives. From any failure at dimension n over a field k one obtains a connected failure of the same finite dimension over k with upper Serre dimension n. Every ordinary algebra in its derived equivalence class therefore has left regular dimension at least n. The construction preserves the compact quotient by the injectives and both singularity categories. Even tensor-nilpotence permits upper Serre dimension strictly between n−1 and n. A connected transfer at dimension n+1 has infinitely many pairwise totally Hom-orthogonal sincere perfect bricks Y with νY=Y[n+1]. Killing any nonempty subfamily generates a Verdier quotient with an infinite-dimensional endomorphism space. This transfer preserves n if the injectives of projective dimension <n are jointly sincere, using νY=Y[n].

Evidence: [The top tensor, the connected construction and the Dynkin comparisons](notes/2026-12-04-205747-the-upper-serre-dimension-of-a-connected-one-sided-failure.md) · [Sincere periodic bricks and their Verdier quotients](notes/2026-12-04-211617-sincere-perfect-bricks-at-the-upper-serre-dimension.md)

Dependencies: none.

### 54. Rigidity and the transpose on the top regular Ext support

Status: proved/agent

Statement: Suppose B is basic of left regular dimension two, V=Ext²_(right B)(DB,B) and C the vertex quotient supported on the left module V. Then Ext¹_C(V,V)=0. For a minimal C-projective presentation Q₁→Q₀→V, τ-rigidity of V over C is equivalent to inclusion of the kernel in (ann_C V)Q₁. If C is hereditary and Nᵢ=Torᵢ^B(DB,C), then N₂ is projective and V≅Hom_C(N₂,C)⊕Tr_C N₁.

Evidence: [Rigidity on the support, the relation test and the hereditary restriction](notes/2026-12-04-205914-the-support-algebra-of-the-top-regular-ext-at-dimension-two.md)

Dependencies: none.

### 55. The left finitistic dimension when the penultimate injective syzygy has one stable brick type

Status: proved/agent

Statement: Let n=id(_B B)≥2 be finite and suppose the full stable endomorphism algebra of Ω^(n−1)(DB_B) is simple Artinian. A left module of projective dimension n, of arbitrary cardinality, excludes maximal excess n−1. At n=2, for the full stable algebra C, every finite-projective-dimension left module is a filtered colimit of finite modules of projective dimension ≤2 if the finite C-torsion class generated by C⊗_B DB is generated by one finite module under sums and quotients. This includes τ-tilting finite C and gives equality of the big and little left finitistic dimensions. When the stable algebra at n=2 is split semisimple with several types, the cokernel of bidual evaluation on any finite right M is the sum of the defects of the indecomposable injective syzygies X_a with multiplicities dimₖ stable Hom(M,X_a). Their additive closure is closed under biduals.

Evidence: [The top Ext on finite modules and the bidual multiplicities](notes/2026-12-04-210148-finite-projective-dimensions-on-the-finite-side-and-the-bidual-cokernels.md) · [Arbitrary-rank witnesses and source extensions](notes/2026-12-04-212923-big-and-little-finitistic-dimensions-on-the-finite-side.md) · [Ordinary bidual cokernels and the radical-square-zero comparisons](notes/2026-12-04-212923-bidual-evaluation-at-left-finitistic-dimension-one.md) · [Filtered colimits and finite submodules of arbitrary targets](notes/2026-12-04-230105-finite-targets-from-a-torsion-class-of-the-top-regular-ext.md)

Dependencies: 50, 51.

### 56. Finite-field K-theory and Frobenius traces of the regular quotient

Status: proved/agent

Statement: Let A be split basic over 𝔽_q of characteristic p, with pd(DA_A) finite. Let Q be the idempotent-completed perfect quotient by thick(DA), and G the integral projective classes of the primitive right injectives in columns. With E=K(𝔽_q), nonconnective K(Q) splits as cofib(G:Eʳ→Eʳ) plus a 1-connective p-primary spectrum. On HH₀(Q), q-th powers have stable image coker(G⊗𝔽_q) and act identically there. A normalized matrix rank contracting all the primitive injective resolutions gives a nonzero Frobenius-compatible trace on this quotient induced by a finite semisimple A-module.

Evidence: [The integral splitting, scalar maps and Frobenius traces](notes/2026-12-04-215638-finite-field-k-theory-and-traces-of-the-regular-quotient.md)

Dependencies: none.

### 57. Total regular Ext in stable tubes and across ordinary Auslander–Reiten translates

Status: proved/agent

Statement: Let A be finite-dimensional with finite left regular dimension, and put h(X)=Σᵢ dimₖ Extⁱ_A(X,A), including i=0. A nonzero finite left X with h(X)=0 has a successor τX with h(τX)>0 and a predecessor τ⁻¹X with nonzero regular Hom. Over an algebraically closed field there is ε_A>0 such that h(X)≥ε_A dim X for every indecomposable in any stable tube whose quasi-length is at least its tube rank. No nonrigid finite brick of zero total regular Ext belongs to a standard stable tube, in any representation type. In every stable unvalued ℤA∞ component the same positive lower bound holds at quasi-length at least two, apart from finitely many modules with zero total regular Ext across all such components.

Evidence: [Translate bounds, tube meshes and modules of finite endolength](notes/2026-12-04-221928-regular-ext-on-auslander-reiten-neighbours-and-stable-tubes.md) · [The finite mesh defects in stable ℤA∞ components](notes/2026-12-05-030331-total-regular-ext-in-stable-components-of-type-za-infinity.md)

Dependencies: 44.

### 58. Finite pushouts for the simple-embedding criterion

Status: proved/agent

Statement: For a finite module over a finite-dimensional algebra, successive pushouts from transposes of the d-th syzygies of the right simples give a countable universal map to a left module of projective dimension at most d. Let n be the finite left regular dimension and take d=n. Symmetry holds exactly when every left simple with nonzero regular Ext in some degree ≥2 survives the first Loewy length minus one pushouts. Every simple quotient of the stabilized top Ext in a failure dies by that step and has infinite ordinary delooping level. A finite module embedded into any module of Gorenstein flat dimension d has ordinary delooping level at most d.

Evidence: [The pushouts, their numerical obstructions and the inverse construction at finite grade](notes/2026-12-04-230105-countable-constructions-for-simple-embeddings-of-bounded-projective-dimension.md) · [The uniform bound and the first-step test](notes/2026-12-04-230105-a-loewy-length-bound-for-the-obstructing-simple.md)

Dependencies: 16.

### 59. The stabilized regular Ext groups and torsionless top Ext

Status: proved/agent

Statement: At any finite left regular dimension in a failure, let E,F be the stabilized top and penultimate right regular Ext of the right regular cosyzygies. On all left modules Y of finite Gorenstein flat dimension, Hom(E,Y)=Ext¹(E,Y)=0 and Ext²(E,Y)≅Hom(F,Y) naturally. For each simple quotient S of E, its first regular Ext is the ordinary dual of the kernel of that quotient. At any finite left dimension n≥1, a nonzero torsionless Extⁿ_A(M,A) has infinite right injective dimension. If M has grade n and its nonzero top Ext has finite right injective dimension, M splits into a summand of projective dimension n carrying this Ext and a summand of zero total regular Ext.

Evidence: [The two top rows of the spectral sequence and the finite-module criterion](notes/2026-12-04-230956-the-first-two-extensions-from-the-stabilized-top-regular-ext.md) · [Finite injective dimension, splitting and the finite-projective-dimension case](notes/2026-12-04-232808-a-top-regular-ext-of-finite-injective-dimension-and-its-grade.md)

Dependencies: 16, 32.

### 60. A fixed simple in the regular Ext of dual syzygies

Status: proved/agent

Statement: Let n=id(_A A)≥2 be finite, S a left simple with nonzero derived regular dual and no embedding in a left module of projective dimension at most n. For some 1≤r≤n and fixed left simple L, the socle of Extᵈ_(right A)((Ω^(d+r)S)*,A) contains L for every d≥n−1. At n=2, vanishing of the first right regular Ext of both (Ω²S)* and (Ω³S)* gives an embedding into a finite left module of projective dimension at most two. A mixed two-extension between the first two nonzero regular Ext groups can produce such an embedding even when every grade-two stalk misses it.

Evidence: [Derived bidual and the fixed simple](notes/2026-12-04-231528-a-fixed-simple-in-the-regular-ext-of-the-duals-of-syzygies.md) · [Two nonzero Ext degrees and the kernel of the comparison map](notes/2026-12-04-231528-using-the-first-two-nonzero-regular-ext-groups-to-embed-a-simple.md) · [The finite coefficient calculation and four-vertex example](notes/2026-12-04-231528-a-finite-coefficient-test-for-the-first-two-regular-ext-groups.md)

Dependencies: 16.

### 61. Projective regular Ext in one parity at each primitive target

Status: proved/agent

Statement: Let A be basic finite-dimensional over any field with finite left regular injective dimension. It is self-injective exactly when, for every indecomposable right projective P, each Extᵈ_(right A)(DA,P) is a projective right module under the source action and its nonzero degrees have a common parity. The parity may depend on P. Without the parity assumption, projective cohomology alone excludes left dimension two and excludes localization excess one. It still gives self-injectivity if the left summands of some positive derived tensor power of RHom_r(DA,A) are formal at all primitive source vertices. In any remaining failure some positive localization cohomology is supported on a block of H⁰ of the localization with more than one simple.

Evidence: [Dimension vectors and preservation of minimal complexes](notes/2026-12-04-232808-projective-regular-ext-in-a-single-parity.md) · [All tensor powers, the missing simple and the dimension-two case](notes/2026-12-04-235746-graded-tensor-powers-of-the-dual-regular-cohomology.md) · [Positive cohomology on a block with multiple simples](notes/2026-12-04-235746-the-right-support-of-positive-regular-localization-cohomology.md) · [A hereditary H⁰ must have at least three simple types and a nonzero nonpositive Euler vector](notes/2026-12-05-000934-hereditary-degree-zero-algebras-of-a-regular-localization.md)

Dependencies: none.

### 62. Recovering a complementary endomorphism ring at grade two

Status: proved/agent

Statement: Let A be split basic with left regular injective dimension two. Let e be complementary to a sum of labels whose left simples S satisfy Hom(S,A)=Ext¹(S,A)=0. Then A is the opposite endomorphism algebra of eA over eAe, and the second regular Ext of every module supported on those labels and its bidual evaluation are computable from a projective presentation over this endomorphism algebra.

Evidence: [Recovering the algebra, the two evaluations and the graded Cartan test](notes/2026-12-04-234604-grade-two-simple-labels-and-ordinary-endomorphism-algebras.md) · [A 25-dimensional algebra of regular dimension two with infinite projective and injective dimensions for the second Ext](notes/2026-12-04-235746-a-regular-dimension-two-algebra-with-a-rank-one-cartan-matrix.md) · [A torsionless second Ext recurring in a primitive injective syzygy](notes/2026-12-05-000934-a-torsionless-second-ext-and-its-recurrence-in-an-injective-syzygy.md)

Dependencies: 29.

### 63. First regular Ext at the left regular socle

Status: proved/agent

Statement: For basic A over a field, take e supporting its left regular socle, B=eAe, R=A/AeA and C=End_B(eA)ᵒᵖ. Right multiplication embeds A in C, and Ext¹_A(N,A)≅Hom_R(N,C/A) naturally as right modules for every left R-module N. In particular C/A≅Ext¹_A(R,A) as bimodules.

Evidence: [The finite first Ext and the cokernel of A→C](notes/2026-12-05-003812-the-endomorphism-ring-at-the-regular-socle-and-the-first-regular-ext.md)

Dependencies: none.

### 64. Gorenstein symmetry over one fixed four-dimensional local algebra

Status: proved/agent

Statement: For r≥3 and B=k⊕kʳ with square-zero radical, every finite-dimensional k-algebra H≠0 has a generator G=B⊕k⊕N with one loop identifying top N and rad N. Each regular injective dimension of End_B(G)ᵒᵖ equals 1+max(2,n) for the corresponding dimension n of H, including infinity. The construction adds two simple types and admits a homological quotient onto H. Writing f,g for its input right and left little finitistic dimensions, the output right dimension is 1+max(2,f) and the left lies in [max(2,g),1+max(2,g)]. A second construction for dim H≥2 gives the regular formula with shift two. For r≤2 all finite B-modules have endomorphism algebras of finite little finitistic dimensions. For all r, symmetry holds for G with just one nonprojective indecomposable type or Iwanaga–Gorenstein degree-zero endomorphisms in the top-and-radical grading.

Evidence: [Adding the simple, both regular dimensions and the homological quotient](notes/2026-12-05-012135-transferring-both-regular-dimensions-by-adding-the-simple-module.md) · [The fixed base, the Kronecker module and both dimension formulas](notes/2026-12-05-004647-gorenstein-symmetry-over-one-fixed-four-dimensional-local-base.md) · [The homological quotient and both finitistic dimensions](notes/2026-12-05-005042-both-finitistic-dimensions-and-the-homological-quotient-of-the-three-loop-generator.md) · [A smaller host with a variable number of loops](notes/2026-12-05-004647-transferring-both-regular-dimensions-to-a-generator-over-a-radical-square-zero-local-algebra.md) · [The two-loop bound and arbitrary finite markings](notes/2026-12-05-004647-finite-finitistic-dimensions-for-all-endomorphism-rings-over-the-two-loop-base.md) · [One indecomposable mark in every dimension](notes/2026-12-05-005736-one-indecomposable-summand-over-a-radical-square-zero-local-algebra.md) · [The degree-zero algebra and generators with one-relation summands](notes/2026-12-05-004647-the-degree-zero-endomorphisms-and-regular-dimensions-of-two-layer-generators.md)

Dependencies: self-orthogonal-pathologies:107.

### 65. Higher regular dimension for generators containing the simple base modules

Status: proved/agent

Statement: Let G be a finite left generator over a finite-dimensional B, with all simple types in its socle, and A=End_B(G)ᵒᵖ. Suppose n=id(_A A)≥3 is finite and Extⁱ_B(G,G)=0 for 1≤i<n−2. Symmetry holds if for each simple L there is an embedding L→J with J∈add G that induces zero on Extⁿ⁻²_B(G,−). In a failure the bounded left complex X testing right modules of projective dimension at most n−1 restricts at the B summand to Z[n−2], with Z nonzero and generated by Ωⁿ⁻²_B G. Its negative cohomology is that of RHom_B(G,Z)[n−2] and its zeroth cohomology embeds in Extⁿ⁻²_B(G,Z).

Evidence: [The coinduction map, the projective copresentations and the obstruction at the last degree](notes/2026-12-05-004647-finite-sources-and-the-derived-restriction-to-a-generator-containing-all-simples.md)

Dependencies: 46, 63.

### 66. Both regular dimensions when one loop identifies the top and radical

Status: proved/agent

Statement: Let B=k⊕V have square-zero radical of dimension r≥3 and let N have top and radical of the same positive dimension. If its Kronecker representation is geometrically slope-semistable, then both regular injective dimensions of End_B(B⊕N)ᵒᵖ are infinite. This includes all cases where a linear combination of the arrows is invertible after field extension.

Evidence: [The dimension equation and the Frobenius algebra for an invertible arrow](notes/2026-12-05-010602-infinite-regular-dimensions-when-one-loop-identifies-top-and-radical.md) · [Square semistable matrix spaces](notes/2026-12-05-014203-gorenstein-symmetry-for-semistable-marks-over-the-three-loop-algebra.md)

Dependencies: none.

### 67. Descent from a square-zero local generator to the endomorphisms of its marked modules

Status: proved/agent

Statement: Let B=k⊕V with V²=0 and G=B⊕N with no projective summand in N. Write T=top N, K=ker(V⊗T→rad N), and H=End⁰_B(N)ᵒᵖ for the grading by top and radical. Finite left regular dimension forces right perfection of K and T, and finite right regular dimension forces finite right injective dimension of both. Any failure of Gorenstein symmetry for End_B(G)ᵒᵖ implies one in the same orientation for H. When pd(K_H) or id(T_H) is finite, finite little finitistic dimension of H on either side gives finite little finitistic dimension of End_B(G)ᵒᵖ. If G contains the simple B-module, any failure descends to the opposite degree-zero endomorphisms of its remaining nonprojective nonsimple summands. With Λ=[[k,T],[0,H]], U=eΛ and Q=(V,rad N), the endomorphism algebra is Iwanaga–Gorenstein exactly when H is Iwanaga–Gorenstein, T and K are perfect, and either the contraction V*→RHom_H(K,T) is invertible or Q is exceptional over k with ν_ΛQ a shift of U (V,N nonzero).

Evidence: [The evaluation cones, restriction of finite resolutions and the triangular quotient](notes/2026-12-05-011026-descent-through-a-square-zero-coefficient-with-one-perfect-factor.md) · [Marking the simple as the sink projective](notes/2026-12-05-011316-testing-the-remaining-local-generators-by-kronecker-extensions.md#when-the-generator-contains-the-simple-module) · [Criterion for two finite regular dimensions](notes/2026-12-05-031821-deciding-two-sided-regular-finiteness-for-square-zero-local-generators.md) · [Uniform syzygies and descent for sums of exterior products](notes/2026-12-05-034124-uniform-syzygies-and-asymmetry-in-exterior-square-zero-extensions.md)

Dependencies: none.

### 68. Finite left dimension from Kronecker extension modules

Status: proved/agent

Statement: For the generator in claim 67 assume dim V≥2, N≠0 and N has no simple summand. Let 𝒩 be its Kronecker representation. For the B label use L_B=ker(V*⊗K→T), E_B=ker(V*⊗V→k). For each indecomposable marked X use L_X=D Ext¹_Kr(𝒩,𝒳), E_X=ker(D(rad X)⊗V→D(top X)). If every L_Y is right H-perfect and coefficient contraction induces E_Y*≅RHom_H(L_Y,T), the exact left regular dimension is 2+max_{L_Y≠0} pd_H L_Y. In particular passing these tests forces finite pd(K_H).

Evidence: [The two coefficient kernels and the projective covers of the regular evaluations](notes/2026-12-05-011316-testing-the-remaining-local-generators-by-kronecker-extensions.md) · [A 299-dimensional example with exact regular dimensions three](notes/2026-12-05-020411-a-299-dimensional-example-of-the-kronecker-test-in-regular-dimension-three.md) · [Uniform syzygies and descent for sums of exterior products](notes/2026-12-05-034124-uniform-syzygies-and-asymmetry-in-exterior-square-zero-extensions.md)

Dependencies: 67.

### 69. Semistable generators over the three-loop and four-loop local algebras

Status: proved/agent

Statement: Over any field let B=k⊕V, V²=0, and suppose that after algebraic closure every subspace T′ of T=top N satisfies dim(VT′)≥dim(rad N)·dim T′/dim T. For dim V=3 the algebra End_B(B⊕N)ᵒᵖ satisfies Gorenstein symmetry. For dim V=3 over an algebraically closed field symmetry also holds for two individually semistable indecomposable marks of different slopes. For dim V=4 every finite-dimensional input algebra is represented over its own field by such a generator with dim(rad N)=3 dim T and no simple summand in N, preserving finiteness of each regular dimension separately.

Evidence: [Semistability, matrix spaces and the small endomorphism algebras](notes/2026-12-05-014203-gorenstein-symmetry-for-semistable-marks-over-the-three-loop-algebra.md) · [Two individually semistable marks of different slopes](notes/2026-12-05-015923-gorenstein-symmetry-for-two-semistable-marks-of-different-slopes.md) · [A fixed semistable slope that realizes arbitrary inputs](notes/2026-12-05-014203-realizing-both-regular-finiteness-tests-with-semistable-four-loop-marks.md)

Dependencies: 64, 67, 68.

### 70. Cartan equations and a second regular evaluation for the Kronecker test

Status: proved/agent

Statement: Under the coefficient conditions of claim 68 let Cᵢⱼ=dim Hom_Kr(Nᵢ,Nⱼ) for basic marks and put tᵢ=dim top Nᵢ, wᵢ=dim rad Nᵢ, h=rt−w. Over ℚ the two Cartan kernels agree, t,w∈im C, and every solution Cu=t satisfies Cᵀu=εh and tᵀu=1+εr for one sign ε.

Evidence: [The Euler equations with singular Cartan matrix](notes/2026-12-05-014203-the-marked-cartan-matrix-and-the-dimensions-of-top-and-radical.md) · [The singular evaluation and the faithful late regular Ext](notes/2026-12-05-014203-the-relation-module-and-the-opposite-regular-evaluation.md) · [Exceptional coefficients and the forced contractions](notes/2026-12-05-024501-exceptional-coefficients-and-the-two-opposite-contractions.md)

Dependencies: 68.

### 71. Right regular dimension from the maps on the tops of marked modules

Status: proved/agent

Statement: For B=k⊕V with V²=0, let N be nonzero without projective summands and use T,W,K,H from claim 68. For each indecomposable X in N put R_X=Homₖ(top X,T)/Hom_Kr(𝒳,𝒩). Finite right regular dimension of End_B(B⊕N)ᵒᵖ follows if W and every R_X have finite right H-injective dimension and contraction induces (V⊗V*)/k·1≅RHom_H(K,W) and V*⊗D(top X)≅RHom_H(K,R_X), all concentrated in degree zero. Finite right regular dimension always forces finite id(T_H).

Evidence: [The opposite evaluation, its cokernels on tops and the exact dimension](notes/2026-12-05-014549-the-right-regular-dimension-from-the-maps-on-the-tops-of-kronecker-marks.md) · [Exceptional coefficients and the forced contractions](notes/2026-12-05-024501-exceptional-coefficients-and-the-two-opposite-contractions.md) · [The Nakayama translate of the induced module and the obstruction from its shifts](notes/2026-12-05-025448-a-nonperfect-factor-forces-asymmetry-in-an-exterior-square-zero-extension.md)

Dependencies: 67, 68.

### 72. Faithful high regular Ext and two classes of marked algebras

Status: proved/agent

Statement: For a generator B⊕N over a radical-square-zero local k-algebra, with N basic and without projective summands, symmetry holds if H=End⁰_B(N)ᵒᵖ has radical square zero or is left and right Kasch. It also holds when H or its opposite is triangular with a semisimple source, an arbitrary split radical-square-zero algebra at the other corner, and any intervening bimodule. With no simple mark, one may also take a hereditary source and an Iwanaga–Gorenstein target with arbitrary bimodule.

Evidence: [The regular Ext modules in both orientations and their annihilators](notes/2026-12-05-014746-faithful-high-regular-ext-and-the-graded-endomorphisms-of-the-marks.md) · [A faithful brick in all high degrees](notes/2026-12-05-015923-a-faithful-brick-in-every-high-regular-extension.md) · [Triangular extensions of split square-zero radical algebras](notes/2026-12-05-021323-gorenstein-symmetry-for-marks-triangular-over-a-split-radical-square-zero-algebra.md) · [Hereditary sources and Gorenstein targets](notes/2026-12-05-021806-hereditary-sources-over-gorenstein-corners-in-the-marked-algebra.md) · [The matrix ring epimorphism and Yoneda products](notes/2026-12-05-021323-the-matrix-ring-epimorphism-and-products-of-positive-extensions.md) · [Exceptional coefficients and the forced contractions](notes/2026-12-05-024501-exceptional-coefficients-and-the-two-opposite-contractions.md)

Dependencies: 67, 68, 70.

### 73. A pretilting module for square-zero local generator-cogenerators

Status: proved/agent

Statement: Let B=k⊕V with V²=0 and dim V≥2, and let G=B⊕DB⊕N₁ be basic with no simple summand. For the Kronecker source projective P and sink injective I put N=I⊕N₁, X=P⊕N₁, H=End(N)ᵒᵖ and E=End(X)ᵒᵖ. Under the left coefficient conditions of claim 68, M=Hom(τ⁻¹X,N) is a finite-pd self-orthogonal right H-module with End_H(M)=E and one indecomposable summand per simple H-module. If M is tilting then End_B(G)ᵒᵖ satisfies symmetry. It suffices that M be left E-perfect and the derived counit at ker(V⊗top N→rad N) be invertible. If DB is absent and claim 68 holds, the corresponding lifted resolutions for P⊕N have nonzero sink Euler characteristic for at least one label.

Evidence: [The two reflections, lifted resolutions and opposite evaluation](notes/2026-12-05-020411-a-full-size-pretilting-module-for-a-square-zero-local-generator-cogenerator.md) · [The obstruction to exactness without the injective mark](notes/2026-12-05-021806-the-sink-cohomology-of-kronecker-approximations-without-the-injective-mark.md)

Dependencies: 68.

### 74. Perfect evaluation kernels across a radical embedding

Status: proved/agent

Statement: The natural module over a finite upper triangular matrix algebra restricted to a subalgebra obtained by identifying diagonal coordinates can have arbitrarily large finite projective dimension even when its evaluation kernel is projective, over every field.

Evidence: [The comparison of trace kernels and the Serre evaluation](notes/2026-12-05-022954-perfect-evaluation-kernels-for-modules-extending-across-a-radical-embedding.md) · [Elementary argument for incidence algebras without singleton labels](notes/2026-12-05-022954-projective-resolutions-and-incomparable-positions-in-glued-incidence-algebras.md) · [Arbitrarily large finite dimensions](notes/2026-12-05-022954-unbounded-finite-projective-dimensions-with-projective-evaluation-kernel.md)

Dependencies: none.


### 75. One finite regular dimension for an exterior tensor product of modules

Status: proved/agent

Statement: For A=Λ⋉I where I is a finite direct sum of exterior products DU_i⊗ₖQ_i of nonzero finite right Λ-modules, finite left regular injective dimension forces finite left dimension of Λ and finite right projective dimension of all U_i,Q_i. Finite right dimension forces finite right dimension of Λ and finite right injective dimension of all factors. Any failure descends to Λ in the same orientation. For one summand A is Iwanaga–Gorenstein exactly when Λ is Iwanaga–Gorenstein, U,Q are perfect, and either RHom_Λ(Q,U)=0 or both are exceptional with endomorphism field k and ν_Λ Q is a shift of U.

Evidence: [Exceptional coefficients and the forced contractions](notes/2026-12-05-024501-exceptional-coefficients-and-the-two-opposite-contractions.md) · [The Nakayama translate of the induced module and the obstruction from its shifts](notes/2026-12-05-025448-a-nonperfect-factor-forces-asymmetry-in-an-exterior-square-zero-extension.md) · [The complete two-sided criterion](notes/2026-12-05-031631-when-an-exterior-square-zero-extension-is-iwanaga-gorenstein.md) · [Uniform syzygies and descent for sums of exterior products](notes/2026-12-05-034124-uniform-syzygies-and-asymmetry-in-exterior-square-zero-extensions.md)

Dependencies: none.

### 76. Perfect evaluation cones for bounded complexes

Status: proved/agent

Statement: Over any ordinary finite-dimensional R, for a finite family of bounded complexes X_i of finite right modules, the cone of the sum of the canonical evaluations ⊕_i DX_i⊗ₖX_i→DR is right-perfect exactly when DR and every X_i are right-perfect. This applies to every ordinary finite module, including faithful modules and simple injectives.

Evidence: [The ordinary module and its uniformly bounded Nakayama syzygies](notes/2026-12-05-034706-a-finite-module-with-perfect-evaluation-cone-is-perfect.md) · [Injective truncations for a family of complexes](notes/2026-12-05-034706-perfect-evaluation-cones-for-finite-families-of-bounded-complexes.md)

Dependencies: 79.

### 77. A common regular socle label in positive Ext

Status: proved/agent

Statement: For any basic finite-dimensional A, if a primitive e occurs in both regular socles, eA embeds in no Extʲ_A(M,A) for finite left M and j>0.

Evidence: [The two socles, the finite-projective-dimension test and simultaneous ordinary tensor vanishing](notes/2026-12-05-030331-simple-quotients-and-projective-submodules-in-the-regular-localization.md)

Dependencies: none.

### 78. Relative Serre duality and coefficients of finite strong global dimension

Status: proved/agent

Statement: For finite-dimensional A with finite left regular dimension, Gorenstein-projective right modules have relative Serre objects νX[−1] among the Gorenstein-injectives in D_sg(A). No nonzero enhanced fully faithful functor from per(E) into the Gorenstein-projectives intertwines this action with the Serre functor of E if E has finite global dimension and the widths of indecomposable perfect E-complexes are bounded. Independently, for such E, any finite bounded E–R-complex Q inducing a fully faithful per(E)→D_sg(R) by tensor has nonperfect right evaluation cone DQ⊗ᴸ_E Q→DR. This excludes the ordinary hereditary-coefficient construction even without its second module. Without full faithfulness, the right cone is perfect precisely when Q and DR are right-perfect if E has finite derived representation type, or if E has finite strong global dimension and R has finite right little finitistic dimension.

Evidence: [Relative Serre pairing and uniform syzygies](notes/2026-12-05-035609-relative-serre-duality-and-finite-strong-global-dimension.md) · [A uniform bound for cones on injective truncations](notes/2026-12-05-035609-a-relative-evaluation-through-an-algebra-of-finite-strong-global-dimension.md) · [The original bimodule construction](notes/2026-12-05-030849-a-hereditary-coefficient-in-the-square-zero-construction.md) · [Simultaneous retractions and perfect images](notes/2026-12-05-041425-perfect-evaluation-through-a-coefficient-of-finite-derived-representation-type.md)

Dependencies: 79.

### 79. Periodicity of a stable brick with a prescribed Nakayama translate

Status: proved/agent

Statement: Suppose id(_A A)<∞ and Q is a finite right module with Ext_A^i(Q,A)=0 for i>0 and with division endomorphism ring in D_sg(A). If the ordinary Nakayama module νQ is Q[1] in D_sg(A), then sufficiently high syzygies of Q are periodic modulo projectives and Q has positive self-Ext in every multiple of a period. For νQ≅Q[r] in the singular category there must be a nonzero singular map Q→Q[r−1].

Evidence: [Uniform syzygies and descent for sums of exterior products](notes/2026-12-05-034124-uniform-syzygies-and-asymmetry-in-exterior-square-zero-extensions.md)

Dependencies: none.

### 80. Regular dimensions after killing a Frobenius idempotent

Status: proved/agent

Statement: Let R=T/TeT, E=eTe Frobenius, Te right E-projective, eT left E-projective, and Te⊗_E eT→T injective. For a Frobenius functional λ on E let W be the right R-complex inflating to Cone(eT→D(Te)), with pairing λ(xy). Finite left regular dimension of T is equivalent to finite left dimension of R and right perfection of W. Finite right dimension of T is equivalent to finite right dimension of R and finite right injective dimension of W. For the scalar matrix extension interpolating any square-zero extension of R by DU⊗ₖQ, W is Cone(U→Q[2])[−1] for its extension class. The original square-zero algebra is the complementary corner.

Evidence: [The two dual tests and the bar representative of the extension class](notes/2026-12-05-040250-regular-dimensions-at-a-frobenius-idempotent-and-a-nonsplit-exterior-class.md)

Dependencies: none.

### 81. A simple socle extension of a Gorenstein quotient with no extensions in the return direction

Status: proved/agent

Statement: Let B be finite-dimensional Iwanaga–Gorenstein and U,T nonzero finite right B-modules over any field with RHom_B(T,U)=0. Every square-zero extension of B by DU⊗ₖT satisfies symmetry, for every class ξ∈Ext²_B(U,T). Both sides are finite exactly when U and T are B-perfect, or when ν_B T≅U[h] for h≥0, the self-Ext of T is one-dimensional in each of degrees 0 and h+1 and zero elsewhere, and ξ:U→T[2] is an isomorphism in the singularity category. Here ν_B is the derived Nakayama equivalence. For a split basic algebra with a simple two-sided socle line and simple ends U,T, without the Gorenstein assumption, finite left regular dimension implies DB∈thick(B,U,T). In this simple case, if T is B-perfect, the left dimension is finite for a class ξ exactly when the right B-injectives away from t and the middle term of the extension of U by I_t^B/T corresponding to ξ are B-perfect.

Evidence: [Arbitrary coefficient modules and the ordinary two-vertex diagram](notes/2026-12-05-084004-nonsplit-square-zero-extensions-with-orthogonal-coefficient-modules.md) · [Reduced projective resolutions and the bar class](notes/2026-12-05-041425-the-removed-socle-relation-in-projective-and-injective-resolutions.md) · [The two-sided criterion in the original algebra](notes/2026-12-05-041425-gorenstein-symmetry-for-a-socle-extension-with-no-extensions-in-the-return-direction.md) · [A finite target and realization of the individual finite side](notes/2026-12-05-051510-realizing-finite-left-regular-dimension-by-restoring-a-socle-relation.md)

Dependencies: none.

### 82. Regular Ext of rigid modules under derived equivalence to a nonnegative grading

Status: proved/agent

Statement: Suppose R over k becomes derived equivalent over an algebraic closure to a nonnegatively graded finite-dimensional algebra with degree-zero part of finite global dimension. Every nonzero rigid finite right R-module X has RHom_R(X,R)≠0 and RHom_R(DR,X)≠0, and likewise on the left. Directly in the graded presentation every nonzero graded module has a nonzero regular Ext group below a uniform bound determined by the graded Cartan matrix and the global dimension of the degree-zero part.

Evidence: [Graded Euler series and graded lifts of tilting complexes](notes/2026-12-05-042258-regular-ext-detects-rigid-modules-in-derived-classes-with-a-positive-grading.md)

Dependencies: none.

### 83. Gorenstein symmetry for socle extensions of Frobenius algebras

Status: proved/agent

Statement: A split basic finite-dimensional algebra A with radical socle ideal I and Frobenius quotient B satisfies Gorenstein symmetry whenever I is one-dimensional. For an arbitrary ideal I annihilated on both sides by rad A, symmetry also holds if B is weakly symmetric, if the source and target labels of I are fixed by the Nakayama permutation, or if a Nakayama automorphism of B lifts to an automorphism of A preserving I. It suffices that the chosen subspaces of degree-two simple extensions are invariant under a Nakayama automorphism, after removing split directions. The extensions may be nonsplit, and the field and multiplicities are unrestricted.

Evidence: [A single ideal line and any Nakayama permutation](notes/2026-12-05-042943-gorenstein-symmetry-for-every-simple-socle-extension-of-a-frobenius-algebra.md) · [Removing all outgoing socle components and deleting an orbit](notes/2026-12-05-042943-gorenstein-symmetry-for-semisimple-socle-extensions-of-weakly-symmetric-algebras.md) · [Invariant relation subspaces and distinct permutation orbits](notes/2026-12-05-043328-invariant-extension-classes-and-disjoint-nakayama-orbits.md) · [A 50-dimensional example outside invariant relation supports](notes/2026-12-05-043541-an-incomplete-nakayama-orbit-with-both-regular-dimensions-six.md)

Dependencies: 38, 41, 75.

### 84. Finitistic dimensions of socle extensions and representation dimension three

Status: proved/agent

Statement: Let I be a two-sided ideal of a finite-dimensional algebra A with (rad A)I=0. If all right A/I-modules have a short exact presentation by two members of add M for a fixed finite M, the right little finitistic dimension of A is at most 2+ψ_A(M). If I is killed by rad A on both sides and A/I is an idempotent corner of an algebra of representation dimension at most three, both little finitistic dimensions of A are finite and A satisfies Gorenstein symmetry. This includes the case repdim(A/I)≤3.

Evidence: [The syzygy estimate and the corner presentation](notes/2026-12-05-045446-finite-finitistic-dimension-for-socle-extensions-of-quotients-of-representation-dimension-three.md)

Dependencies: none.

### 85. A square-zero ideal at the left socle and loopless two-simple algebras

Status: proved/agent

Statement: For split basic A let J=rad A and let e support the left socle. If (eJe)²=0 and A/JeA is hereditary, then A satisfies Gorenstein symmetry. The hereditary condition holds if the complementary vertices have no arrows between them, including loops. In particular every algebra with separable semisimple quotient, exactly two simple types, no self-extensions in degree one at either simple, and J⁴=0 satisfies symmetry over its ground field. For a split bipartite quiver and J⁴=0 it suffices that the left socle lie in one color class. In the loopless two-vertex Koszul case the mixed quadratic dual with positive quartic determinant coefficient forces one right injective of projective dimension at most one under finite left dimension. In the split loopless two-simple case with J⁵=0 and finite positive left dimension, K=JeA satisfies K³=K²J=0, eK²=J⁴=eJ⁴e, and both A/K² and A/J⁴ satisfy symmetry. In this length-five case a single arrow in either direction suffices for symmetry at every finite regular dimension. A unique arrow leaving e suffices without any Loewy bound.

Evidence: [The ideal JeA and the two-simple argument](notes/2026-12-05-052017-the-square-zero-ideal-at-the-support-of-the-left-socle.md) · [The ordinary injective in the Koszul case](notes/2026-12-05-051622-gorenstein-symmetry-for-loopless-two-simple-koszul-algebras-of-loewy-length-four.md) · [The Hilbert matrix](notes/2026-12-05-051622-the-two-vertex-koszul-hilbert-matrix-in-graded-dimension-three.md) · [The remaining extension in Loewy length five](notes/2026-12-05-052711-two-successive-quotients-of-a-loopless-two-simple-algebra-in-loewy-length-five.md) · [The two radical sections for a single arrow](notes/2026-12-05-054205-two-radical-sections-for-a-single-arrow-in-loewy-length-five.md)

Dependencies: 8, 19, 20, 38, 41, gorenstein-symmetry-counterexample:61.

### 86. Partial marking of a matched pair of Nakayama orbits

Status: proved/agent

Statement: Let B be split basic Frobenius with soc(e_jB)=S_πj. Match a source orbit equivariantly to a disjoint target orbit j↦t_j, with exact presentations 0→S_tⱼ→e_(π⁻¹tⱼ)B→e_jB→S_j→0. Restore one nonsplit socle line j→t_j at each source in a nonempty subset H and no other lines. The extension satisfies symmetry if H is a consecutive cyclic interval or if the corner obtained by deleting the entire source orbit is Koszul. If all source simples have common period p≥3 and Extᵃ_B(S_tᵢ,S_j)=0 for marked i,j and 0≤a<p−2, both regular dimensions equal p. There are branching examples of arbitrarily high representation dimension with scattered marks and two infinite regular dimensions, including examples with all primitive corners k.

Evidence: [Interval deletion and the Cartan test](notes/2026-12-05-052414-consecutive-matched-sources-and-the-cartan-columns-of-the-contracted-corner.md) · [The contracted algebra and its degree-one Yoneda products](notes/2026-12-05-052414-products-of-simple-extensions-after-contracting-a-matched-frobenius-orbit.md) · [Periodic returns](notes/2026-12-05-052414-periodic-returns-of-the-matched-simples-and-higher-extension-degrees.md) · [Branching examples](notes/2026-12-05-052414-branching-frobenius-quotients-of-arbitrarily-high-representation-dimension.md) · [Primitive corners](notes/2026-12-05-052414-a-branching-socle-extension-with-primitive-cartan-columns-and-two-infinite-dimensions.md)

Dependencies: 38, 41, 75, 83.

### 87. The Frobenius corner at the left socle in Loewy length five

Status: proved/agent

Statement: For split basic A, let f be a loopless primitive vertex absent from the left regular socle, with (1−f)A(1−f) Frobenius. Finite left regular injective dimension implies finite right regular injective dimension over any field, at any Loewy length. More generally for R=eAe with e=1−f and N=fAe, it suffices that id(R_R) is finite, Extⁱ_(right R)(N,R)=0 for i>0, and multiplication eAf→Hom_(right R)(N,R) is onto. For two vertices with eAe=k[z]/(z²) and exactly one loop at f absent from the left socle, finite left dimension forces fAe=0 or eA≅D(Ae), and implies finite right dimension. For two vertices with a dual-number socle corner, the finite-left implication holds when A/AeA is any commutative local complete intersection or finite-dimensional local Hopf algebra with residue field k. With at most one loop at a missing f, any representation-finite Frobenius complement suffices, including every primitive truncated polynomial algebra and arbitrary radical-square-zero Frobenius cycles. In the one-loop radical-square-zero case where fAe contains every simple right corner module, finite left dimension forces the retained projectives to be injective. Every split basic loopless two-simple algebra A with radical fifth power zero satisfies Gorenstein symmetry when the left regular socle is supported on a Frobenius primitive corner eAe. If the radical fourth power is nonzero, either eA is its corresponding right injective or both regular dimensions are infinite, with infinite right projective dimensions for that injective and for the complementary right simple. Symmetry also holds at finite positive left dimension when the space of quadratic returns at the left socle vertex modulo cubic paths has dimension at most one.

Evidence: [A complete-intersection quotient of arbitrary codimension](notes/2026-12-05-072751-a-dual-number-socle-corner-with-a-complete-intersection-quotient.md) · [Frobenius corners of finite representation type](notes/2026-12-05-070319-a-one-loop-deletion-over-a-corner-of-finite-cohen-macaulay-type.md) · [Return types on radical-square-zero cycles](notes/2026-12-05-063808-one-loop-opposite-radical-square-zero-frobenius-cycles.md) · [The dual-number corner opposite a loop](notes/2026-12-05-062822-a-dual-number-socle-corner-opposite-a-loop.md) · [The last occurrence of the missing projective](notes/2026-12-05-061835-splitting-over-a-corner-of-finite-right-injective-dimension.md) · [Splitting evaluation at the last differential](notes/2026-12-05-061005-splitting-the-evaluation-at-a-loopless-vertex-outside-a-frobenius-corner.md) · [The repeated right simple in the second syzygy](notes/2026-12-05-055638-a-repeated-simple-syzygy-at-a-frobenius-socle-corner.md) · [The injective cover, Cartan divisibility and the two multiplication tensors](notes/2026-12-05-055232-three-quadratic-generators-in-the-frobenius-socle-corner.md) · [Direct projective resolutions with one quadratic return](notes/2026-12-05-055537-a-single-quadratic-return-at-the-frobenius-socle-vertex.md)

Dependencies: 10, 38, 75, 85.

### 88. Koszul algebras with two loopless vertices and radical fifth power zero

Status: proved/agent

Statement: Every split basic loopless two-simple Koszul algebra with J⁵=0 over any field satisfies Gorenstein symmetry. For path-length graded algebras with finite positive left regular dimension, the result also holds if the path-length Cartan determinant has degree at least four, or if there are exactly two arrows in each direction. Without a grading, label the left socle vertex e and the other f, and put (s,u,v,w)=(dim fJ²f, dim eJ³f, dim fJ³e, dim eJ⁴e). If ws≠uv and the right socle of fA ending at e equals fJ³e, the right little finitistic dimension is at most one. For the graded three-arrow Hilbert matrix with quadratic dimensions (5,3), cubic dimensions (3,3) and quartic dimensions (3,0), finite left dimension requires at least one right injective to lack its single-degree linear presentation. In an asymmetry the action of the forward arrows on the two final right multiplication pencils has dimension at least two and the determinant of the right pencil is zero or reducible over the algebraic closure. Over the algebraic closure a forward arrow induces an isomorphism S→U. After normalization a two-dimensional asymmetric action has a cyclic nondiagonalizable generator T and reverse multiplication factors through the ordinary product of k[T]. The remaining Jordan types are one block of size three, or a size-two block with a distinct simple eigenvalue. A three-dimensional action differs from the full diagonal algebra. Under finite left dimension the common right kernel has dimension at most one. A rank-two quadratic functional with both projective embeddings also forces symmetry. Even without a grading at these radical dimensions both right simples have unbounded regular Bass numbers.

Evidence: [The last two radical layers](notes/2026-12-05-055807-the-last-two-layers-of-a-right-resolution-in-loewy-length-five.md) · [Koszul duality and the determinant cases](notes/2026-12-05-055807-gorenstein-symmetry-for-two-loopless-simples-in-koszul-loewy-length-five.md) · [The two pencils for a positive quartic determinant](notes/2026-12-05-055807-a-positive-quartic-hilbert-determinant-in-loewy-length-five.md) · [The negative quartic determinant](notes/2026-12-05-061819-a-negative-quartic-graded-cartan-determinant.md) · [Two arrows each way](notes/2026-12-05-061819-both-regular-dimensions-with-two-graded-arrows-in-each-direction.md) · [The three-arrow presentations](notes/2026-12-05-064243-the-three-arrow-graded-injectives-cannot-both-have-linear-presentations.md) · [The scalar action and the periodic simple](notes/2026-12-05-071241-a-periodic-simple-from-the-scalar-action-in-the-three-arrow-algebra.md) · [Projective embeddings and the determinant](notes/2026-12-05-071241-a-projective-embedding-from-a-nonsingular-kronecker-pencil.md) · [Quadratic intersections at eigenvalues](notes/2026-12-05-071241-quadratic-intersections-for-a-two-dimensional-space-of-arrow-maps.md) · [The two individual Bass sequences](notes/2026-12-05-071241-the-two-individual-bass-sequences-for-the-three-arrow-dimensions.md) · [Quadratic functionals and projective embeddings](notes/2026-12-05-073854-matching-projective-embeddings-from-a-quadratic-functional.md) · [The two-dimensional action with distinct eigenvalues](notes/2026-12-05-073854-three-distinct-eigenvalues-in-a-two-dimensional-arrow-action.md) · [Existence of an invertible arrow](notes/2026-12-05-073854-an-ordinary-invertible-forward-arrow-in-the-three-arrow-algebra.md) · [The full diagonal action](notes/2026-12-05-073854-three-independent-character-actions-in-the-final-multiplication-layers.md) · [Repeated eigenvalues and the common right kernel](notes/2026-12-05-080043-quadratic-and-cubic-retractions-for-a-repeated-arrow-eigenvalue.md) · [Whole Jordan blocks in the second syzygy](notes/2026-12-05-082425-jordan-blocks-in-the-injective-resolution-and-the-factorization-of-reverse-products.md)

Dependencies: 20, 38, 85.

### 89. The self-extensions of a perfect simple and the gaps in the adjacent Tor

Status: proved/agent

Statement: For a split basic A, let f be primitive, e=1−f and L the right simple at f of finite projective dimension. If its largest nonzero self-Ext degree is p>0, then p≥2 and the adjacent groups Torᵢ^(eAe)(fAe,eAf) are nonzero in every sufficiently late interval of p−1 consecutive degrees. Eventual vanishing forces A/ᴸAeA≃k and fAe right-perfect over eAe. If L has just one positive self-Ext degree p of multiplicity m, the derived quotient is the free dg algebra on m generators of degree 1−p with zero differential. Every p≥2 and m≥1 occurs.

Evidence: [The filtered resolution, the free dg algebra and sharp ordinary examples](notes/2026-12-05-061512-a-perfect-simple-determines-the-gaps-in-the-derived-idempotent-quotient.md)

Dependencies: 41.

### 90. Deleting a vertex in the head of the top regular localization

Status: proved/agent

Statement: Suppose a basic A has finite left and infinite right regular injective dimension. For every label f in the left head of the highest cohomology of its localization at DA, put h=1−f and B=hAh. If id((pB)_B) is finite for a retained primitive p, then pA→Hom_B(Ah,pB) is onto and Ext_Bⁱ(Ah,pB)=0 for i>0. If id(B_B) is finite, f is the only head label and occurs in the right socle of hA. For split basic A every loopless head label has id(B_B)=∞. Hence the finite-left implication holds if each vertex missing from the left regular socle is loopless and its complementary corner has finite right injective dimension. Vertices with one loop are also allowed if their complementary corners are Iwanaga–Gorenstein of finite Cohen–Macaulay type. For a local Frobenius quotient with free evaluation kernel and Iwanaga–Gorenstein complement, the adjacent corner modules have nonzero Tor in arbitrarily high degrees in any failure. For a generator over a Frobenius algebra, finite right regular dimension of all ordinary deletions of one nonprojective mark also suffices. Any split basic failure admits a connected example over the same field at the same finite dimension, with bipartite quiver, arbitrarily large minimum oriented cycle length, and infinite right regular dimension after every deletion of at most b vertices, for any fixed b.

Evidence: [Crossing Tor at a free kernel](notes/2026-12-05-072751-the-regular-kernel-at-a-local-frobenius-quotient-and-the-two-restricted-resolutions.md) · [Coinduction, the left socle and deletion of ordinary marks](notes/2026-12-05-063519-deleting-a-vertex-in-the-head-of-the-top-regular-localization.md) · [Stretching arrows and joining intact sink components](notes/2026-12-05-064100-arbitrarily-long-cycles-and-infinite-corners-after-bounded-vertex-deletions.md) · [Syzygy returns for two individual marks](notes/2026-12-05-064327-individual-syzygy-returns-for-a-two-mark-frobenius-generator.md) · [One-loop deletion](notes/2026-12-05-070319-a-one-loop-deletion-over-a-corner-of-finite-cohen-macaulay-type.md)

Dependencies: 13, 38, 87.

### 91. Bounded simple Betti numbers across an idempotent

Status: proved/agent

Statement: If A has asymmetric regular dimensions and S=A/rad A, the dimensions of Tor_i^A(S,S) tend to infinity over any field. Over a finite field a bounded subsequence gives a terminating or eventually periodic bimodule resolution of A. For R=eAe and Q=A/AeA suppose every inflated right Q-simple has bounded A-Betti numbers. If Ae generates the R-simples under summands, sums and the two-out-of-three property for short exact sequences, every right A-module has bounded Betti numbers and A satisfies symmetry. Under finite left regular dimension D(eA) may be added to the generators. The generation hypothesis can be dropped under finite left regular dimension if R is Iwanaga–Gorenstein of finite Cohen–Macaulay type. For the symmetry conclusion alone, the bound on the inflated simples may be imposed only on Extⁱ_A(−,A), and a general Iwanaga–Gorenstein corner suffices if the thick subcategory generated by high syzygies of Ae and D(eA) in the stable Gorenstein-projectives is covariantly finite.

Evidence: [Regular cosyzygy growth and induction from the corner](notes/2026-12-05-065957-bounded-simple-betti-numbers-across-an-idempotent.md) · [Approximation over the finite-CM-type corner](notes/2026-12-05-070319-a-one-loop-deletion-over-a-corner-of-finite-cohen-macaulay-type.md) · [Bounded regular Ext and approximation](notes/2026-12-05-071747-bounded-regular-ext-and-approximation-over-a-gorenstein-corner.md)

Dependencies: 9.

### 92. Projective dimension and complexity over a local complete-intersection quotient

Status: proved/agent

Statement: Suppose A surjects onto a commutative local complete intersection Q of codimension c with residue field k. If a nonzero finite Q-module K is right A-perfect, so is Q. A fixed support cone V gives cx_A M=dim(V_Q(M)∩V) for every inflated M, with dim V≤c−cx_Q K. Eventual vanishing of Ext_A^i(M,Y) with M inflated gives vanishing above pd_A Q for every finite target Y. At a primitive localization head in a finite-left failure with a corner satisfying the approximation hypothesis of claim 91, the evaluation kernel must have Q-complexity at most c−2, hence must be free when c=2. For a local Hopf quotient a nonzero perfect inflated module likewise forces Q_A perfect, and a bounded resolution of the trivial module excludes this head under the same corner hypothesis. This includes quaternion group algebras in characteristic two. Over a split local Frobenius quotient with J³=0≠J² and a nonzero perfect inflated module, unbounded A-Betti numbers of the residue simple force all inflated perfect modules to be Q-free if Q_A is perfect. Otherwise, for the right simple T and h=dim J/J², ΩT≅T^d and ΩQ≅T^(d(h−d)−1) in the right singularity category, with 2≤d<h.

Evidence: [The support cone and uniform Ext bound](notes/2026-12-05-071747-the-betti-numbers-of-modules-inflated-from-a-local-complete-intersection.md) · [The Hopf module argument and the quaternion quotient](notes/2026-12-05-071747-a-perfect-inflated-module-over-a-local-hopf-quotient.md) · [Syzygy ratios over a radical-cube-zero quotient](notes/2026-12-05-074055-syzygy-ratios-for-a-perfect-module-over-a-radical-cube-zero-frobenius-quotient.md) · [The stable syzygy of Q](notes/2026-12-05-080909-stable-syzygies-of-the-regular-quotient-and-both-simples.md)

Dependencies: 38, 90, 91.

### 93. High self-extensions over a quotient of the surviving projective corner

Status: proved/agent

Statement: Let A have finite left regular injective dimension, e=1−f, S=fAf, D=fAeAf and Q=S/D. Suppose the right regular Ext of the simples outside f and Torᵢᴬ(Q,DA) eventually vanish. If D⊗_S X belongs to add(fA) on the left for every finite left S-module X, infinite right regular dimension forces a finite left Q-module B with Ext_Q^i(B,B⊕Q)=0 for i≫0 whose minimal projective terms tend to infinity in dimension. For two split basic vertices with left socle supported at e and eAe the dual numbers, both regular dimensions are finite together whenever Q is a commutative local complete intersection, a local Hopf algebra with residue field k, or a split local Frobenius algebra with radical cube zero. This covers every split local Frobenius quotient of dimension at most four. In the dual-number case with Frobenius Q and Q_A perfect, the gcd of dimensions of right Q-modules eventually Tor-orthogonal to the resulting B is indivisible by four. No tensor product of two or more Schulz point modules can occur in its stable thick subcategory.

Evidence: [The common tail and the Ext comparison](notes/2026-12-05-072751-high-self-extensions-after-restricting-the-regular-resolution-to-one-corner.md) · [The dual-number computation](notes/2026-12-05-072751-a-dual-number-socle-corner-with-a-complete-intersection-quotient.md) · [Duality over a local Hopf quotient](notes/2026-12-05-072944-eventual-self-extension-vanishing-over-a-local-hopf-quotient.md) · [The Tor index and quantum point tensors](notes/2026-12-05-073227-a-tor-divisibility-obstruction-to-quantum-point-modules-in-the-regular-resolution.md) · [Self-Ext and the four-dimensional Frobenius quotients](notes/2026-12-05-073620-eventually-vanishing-self-extensions-and-the-four-dimensional-frobenius-quotients.md) · [Euler equations at arbitrary projective dimension](notes/2026-12-05-073620-the-euler-equations-for-the-frobenius-quotient-and-dual-number-corner.md) · [Eliminating an imperfect radical-cube-zero quotient](notes/2026-12-05-081801-a-dual-number-socle-corner-with-any-short-frobenius-quotient.md) · [Both regular dimensions with the same left socle hypothesis](notes/2026-12-05-082216-both-regular-dimensions-at-a-dual-number-left-socle-corner.md)

Dependencies: 9, 38, 92, 94.

### 94. Ordinary algebras with a dual-number left socle corner

Status: proved/agent

Statement: Every two-vertex split basic algebra with left socle supported at e, eAe the dual numbers, and (1−e)Ae nonzero arises from a split local algebra Q, exact sequences 0→E→C→H→0 and 0→U→K→E→0 of right Q-modules, and an epimorphism C→U, with H nonzero and C⊕K faithful. It is a square-zero extension of the triangular algebra with diagonal k,Q and intervening module C by a single exterior product. Its algebra extension class in Hochschild cohomology identifies with the class of K in Ext¹_Q(E,U). Splitting U⊂K implies symmetry. If the triangular quotient is Iwanaga–Gorenstein, a nonsplit diagram has both regular dimensions infinite whenever the total Ext from its second coefficient to its first has dimension zero or one. Nonzero bounded return Ext over the triangular algebra forces Q_A to have infinite projective dimension. If Q_A is perfect and Q is right n-Igusa–Todorov for some n, the right little finitistic dimension of A is finite. With finite left dimension and right A-imperfect Frobenius Q, C=Q⊕C′ with C′ free of projective summands. For b=dim H and w=dim ker(C→U), b=1, w=1 or b=w=2, and (C′)^(bw)≅Q^(b+w−bw) in the right singularity category.

Evidence: [Relative finitistic dimension at a perfect quotient](notes/2026-12-05-092740-relative-finitistic-dimension-of-a-perfect-quotient-at-a-socle-corner.md) · [Bounded nonzero return](notes/2026-12-05-092740-bounded-nonzero-return-over-the-quotient-forces-unbounded-return-over-the-extension.md) · [The reconstruction and the algebra section](notes/2026-12-05-075333-reconstructing-a-dual-number-socle-corner-from-quotient-modules.md) · [The imperfect Frobenius quotient](notes/2026-12-05-075602-multiplicities-at-an-imperfect-frobenius-quotient.md) · [The regular quotient and the two simple resolutions](notes/2026-12-05-080909-stable-syzygies-of-the-regular-quotient-and-both-simples.md) · [The remaining summand of C](notes/2026-12-05-081552-a-direct-summand-of-the-crossing-module-in-the-singularity-category.md) · [The extension class and return orthogonality](notes/2026-12-05-082655-the-ordinary-extension-class-of-the-dual-number-corner.md) · [A single return extension](notes/2026-12-05-090539-the-dual-number-diagram-with-one-return-extension.md)

Dependencies: 10, 75.

### 95. Projective dimension above a simple whose syzygies reproduce with fixed multiplicity

Status: proved/agent

Statement: Suppose a right simple S of a finite-dimensional algebra has Y=ΩᴺS nonzero stably and ΩY≅Yᵈ stably, d≥1. Every right-perfect extension of sums of S by sums of S has projective dimension at most N+1+dimₖ End_st(Y). For an inflated two-layer module over a split local quotient, a matrix over a fixed semisimple algebra detects perfection. If End_st(Y) is a division algebra, perfect complexes of fixed cohomological width whose cohomology is filtered by S have uniformly bounded projective depth after placing the width in fixed degrees. Suppose S is the only simple of A/AeA, eAe is representation-finite, and each indecomposable nonprojective right eAe-module occurs in the restriction of some right-perfect A-module. Under the division hypothesis the right little finitistic dimension of A is finite, giving the finite-left implication of symmetry.

Evidence: [Uniform cancellation](notes/2026-12-05-081252-uniform-projective-dimension-for-perfect-extensions-of-two-simple-layers.md) · [Extension fibres and induction from the corner](notes/2026-12-05-081252-a-branching-syzygy-with-division-endomorphisms-across-a-corner.md) · [The matrix criterion and exact functor](notes/2026-12-05-082606-linear-matrices-for-perfect-two-layer-modules.md)

Dependencies: none.

### 96. A square-zero algebra acting on projective covers of all simple syzygies

Status: proved/agent

Statement: Suppose Ωⁿ⁺¹Sᵢ≅(ΩⁿSᵢ)ᵈ stably for all r simple right modules, with d≥2 and all singular images nonzero. Tensor with a bimodule projective on both sides induces a faithful functor from the right singularity category of (k⊕kᵈ)ʳ, using square-zero multiplication in the radicals, to the right singularity category of A, and its image generates. Every acyclic complex of finite left projectives is contractible. If a=id(_A A)<∞ and m>n, every indecomposable summand W of a minimal left r-th syzygy, r>a, satisfies dim Tor_m^A(A/rad A,W)≥d^(r−a). The Cartan cokernel is annihilated by d+1, which excludes a failure with finite-side dimension at most two. If n=0 both regular dimensions are infinite. If the combined cover P→Y of the repeating modules is a projective generator with kernel Yᵈ invariant under every endomorphism of P, it realizes a square-zero extension with regular right coefficient Eᵈ and unimodular basic Cartan matrix of E.

Evidence: [Recognizing the regular quotient and its unimodular Cartan matrix](notes/2026-12-05-092349-invariant-projective-covers-and-the-extension-class-of-a-branching-ideal.md) · [Individual injective resolutions, stable maps and double regular Ext](notes/2026-12-05-090038-square-zero-extensions-with-several-regular-copies-in-the-ideal.md) · [The bimodule, Cartan classes, and acyclic complexes](notes/2026-12-05-082606-a-square-zero-algebra-acting-on-the-projective-covers-of-repeating-syzygies.md) · [The opposite growth bound](notes/2026-12-05-082825-growth-of-every-indecomposable-summand-in-opposite-syzygies.md)

Dependencies: 10, 29.

### 97. Finitistic dimensions across a radical-square-zero Nakayama socle corner

Status: proved/agent

Statement: Let A be split basic, let e support the entire left regular socle, and suppose eAe is Nakayama with radical square zero. Put Q=A/AeA. For m=1 or 2, if the m-th Q-syzygies on a given side lie in the additive closure of a fixed finite module, every (m+1)-st A-syzygy on that side has an exact two-term presentation by a fixed additive generator, so the little finitistic dimension there is finite. In particular A satisfies symmetry for every torsionless-finite or monomial Q.

Evidence: [The trace and first quotient presentation](notes/2026-12-05-083847-lifting-presentations-at-a-radical-square-zero-nakayama-socle-corner.md) · [Second quotient syzygies](notes/2026-12-05-084122-second-syzygies-of-the-quotient-at-a-nakayama-socle-corner.md)

Dependencies: none.

### 98. Two-layer syzygies under eventual vanishing of self-extensions

Status: proved/agent

Statement: Let A be split finite-dimensional over any field and M a finite module with Extᶦ_A(M,M⊕A)=0 for i≫0. The indecomposable summands of its syzygies annihilated by (rad A)² have bounded dimension. The same bound holds for indecomposable summands whose regular dual is annihilated by (rad A)². For a left module M the Betti numbers in sufficiently high degrees with Extᶦ_A(M,{}_A (rad A)³)=0 are bounded; over a field algebraic over a finite field infinitely many such zeros imply finite projective dimension. If (rad A)³=0, M has bounded Betti numbers and, over a field algebraic over a finite field, finite projective dimension. In a finite-left, infinite-right failure the corner supported on the injective types occurring infinitely often in the right regular resolution has nonzero radical cube. Under the quotient comparison of claim 93 the quotient there also has nonzero radical cube.

Evidence: [Two-layer regular duals](notes/2026-12-05-093216-two-layer-regular-duals-of-an-ext-finite-syzygy-chain.md) · [Separated representations and their isotropic dimension vectors](notes/2026-12-05-084823-eventual-self-extension-vanishing-bounds-the-two-layer-syzygies.md)

Dependencies: 9, 93.

### 99. Finitistic dimensions of nonsplit square-zero extensions with a perfect factor

Status: proved/agent

Statement: Let A be a square-zero extension of a finite-dimensional Iwanaga–Gorenstein B by DU⊗ₖT for finite right B-modules U,T. If either coefficient is B-perfect, both little finitistic dimensions of A are finite, for any class and any return Ext. Finite left regular dimension forces U into thick(T) in the singularity category of B. If Extᴮⁱ(T,U)=0 for i≫0, either coefficient being shift-periodic there implies symmetry. Bounded return also suffices when B is split with radical cube zero over a field algebraic over a finite field. Over any finite-dimensional B, nonzero bounded Extᴮ⁎(T,U) yields unbounded Extᴬ⁎(T,U). For symmetric B and total return Ext of dimension one, every nonsplit extension has both regular dimensions infinite.

Evidence: [The last nonzero term in the return spectral sequence](notes/2026-12-05-092740-bounded-nonzero-return-over-the-quotient-forces-unbounded-return-over-the-extension.md) · [The scalar-vertex algebra, the support inclusion and the scalar return](notes/2026-12-05-085403-a-perfect-factor-in-a-nonsplit-square-zero-extension.md)

Dependencies: 80, 98.

### 100. Consecutive terms of the infinite regular resolution supported on an idempotent

Status: proved/agent

Statement: Suppose d=id(_A A)<∞ and id(A_A)=∞. For any left n-Igusa–Todorov corner C=fAf, no n+3 consecutive sufficiently late terms of the minimal right injective resolution of A belong to add D(Af). This gives lengths three for representation dimension at most three, four for a radical-cube-zero corner and five for a monomial corner. If Extᵖ_C(W,W)=0 implies pd_C W≤b for every finite left W and p≥max(1,d) is fixed, max(p,b)+2 consecutive terms at that corner are impossible at every index. For d≥1 this gives d+2 at a local Hopf corner with simple k, and 2⌈d/2⌉+2 at a commutative artinian local complete intersection.

Evidence: [Induction of a quotient presentation over a finite block](notes/2026-12-05-085632-consecutive-terms-of-the-regular-resolution-supported-on-one-corner.md) · [A single degree of self-Ext and finite generation of cohomology](notes/2026-12-05-110638-a-single-self-extension-degree-in-a-block-of-the-regular-resolution.md)

Dependencies: none.

### 101. Square-zero extensions whose ideal contains several copies of the regular quotient

Status: proved/agent

Statement: Let M²=0 in A, put E=A/M, and suppose M≅Eᵈ on the right with d≥2. Both regular injective dimensions of A are infinite if the extension splits as an algebra, or if M is projective or a generator on the left over E, or if E is split basic and M(rad E)⊆(rad E)M. If E is split basic, (rad E)M=0 and the left support is a single vertex lying on no oriented cycle of E, both dimensions are also infinite for every extension class. In the split case with M merely right-projective, let T record the right projective multiplicities in the primitive rows eᵢM, and let C be the Cartan matrix of E with rows indexed by right projectives. Either finite regular side forces im C=im Cᵀ over ℚ and every nonzero eigenvalue of T on this invariant space is an algebraic unit.

Evidence: [The nonsplit spectral obstruction with an arbitrary projective left coefficient](notes/2026-12-05-093328-reciprocal-eigenvalues-for-a-nonsplit-square-zero-extension.md) · [Arbitrary split extensions and independent nonsplit coordinates](notes/2026-12-05-092349-invariant-projective-covers-and-the-extension-class-of-a-branching-ideal.md) · [The left-generator criterion](notes/2026-12-05-092134-a-generating-square-zero-ideal-and-the-regular-dimensions-of-its-quotient.md) · [Cartan rank, the common bases and restriction to a supporting component](notes/2026-12-05-090038-square-zero-extensions-with-several-regular-copies-in-the-ideal.md)

Dependencies: 103.

### 102. Finite homological dimensions of three-layer modules from quadratic multiplication

Status: proved/agent

Statement: Let J=rad A for a split basic algebra. For J³X=0 consider the bipartite quiver representation on X/JX and J²X given by multiplication by J²/J³. If the indecomposable summands of these representations range over a fixed finite list, the finite projective and finite injective dimensions of the X are uniformly bounded. If J⁴=0 and this quiver is Dynkin, A has finite little finitistic dimensions on both sides and satisfies symmetry. For syzygies one may restrict to the actual quadratic operators on the radical of the preceding projectives and to the current top and regular socle labels. If J⁴=0, a recurring support pair in a one-sided infinite regular resolution must have infinitely many quadratic types in each of the two orientations of the same projective differential. Finite type of the relevant submodule category suffices even for certain wild quadratic quivers.

Evidence: [The two orientations and the submodule tests](notes/2026-12-05-093216-the-two-quadratic-actions-of-a-regular-differential.md) · [The pullback, effective quadratic operators and the finite-field bound](notes/2026-12-05-091730-three-layer-syzygies-and-the-action-of-the-radical-square.md)

Dependencies: 14, 15.

### 103. A generating square-zero ideal forces descent of regular asymmetry

Status: proved/agent

Statement: Let I²=0 in a finite-dimensional A over any field and E=A/I. If I is a generator of left E-modules and id(_A A)<∞, then I is an invertible E-bimodule. For any square-zero extension by an invertible bimodule, either regular injective dimension of A equals the corresponding one of E, including infinity. Thus a failure with finite left dimension descends across every left-generating square-zero ideal.

Evidence: [The syzygy summand, its annihilator and the two Ext comparisons](notes/2026-12-05-092134-a-generating-square-zero-ideal-and-the-regular-dimensions-of-its-quotient.md)

Dependencies: none.

### 104. Right finitistic dimension across square-zero ideals with projective factors

Status: proved/agent

Statement: For any square-zero extension A→E with kernel I left-projective over E, findim_right A≤findim_right E plus the number of simples. If findim_right E is finite, the same finiteness conclusion holds for I=⊕ᵢ DUᵢ⊗ₖTᵢ with right E-perfect Tᵢ whenever, for each j, all nonzero Ext_Eᵖ(Tᵢ,Uⱼ) lie in two consecutive degrees. If there is one summand the degrees are unrestricted. For a split basic algebra and a semisimple ideal on both sides, if each right simple constituent meets a left simple constituent of finite E-projective dimension in one of its last two Tor degrees, every right A-perfect X has Torᵢᴬ(X,E)=0 for i>0 and pd_A X=pd_E(X/XI). All assertions allow arbitrary extension classes.

Evidence: [The top Tor term and the regular socle](notes/2026-12-05-093328-terminal-tor-degrees-and-the-multiplicities-in-a-socle-ideal.md) · [The one-sided flat ideal](notes/2026-12-05-092619-finitistic-dimension-and-tor-for-a-square-zero-ideal-with-one-flat-side.md) · [Weighted return degrees](notes/2026-12-05-092619-the-degrees-of-return-extensions-and-finitistic-dimension.md) · [Several projective right factors and an explicit bound](notes/2026-12-05-092619-nonsplit-square-zero-extensions-with-several-projective-factors.md)

Dependencies: none.

### 105. Two consecutive Tor zeros with a radical quotient detect projective support

Status: proved/agent

Statement: Let S=R/Jˢ for J=rad R and s≥1. Vanishing of Torᵢᴿ(S,X) and Torᵢ₊₁ᴿ(S,X) for a left module X at i≥1 implies JˢPᵢ=0 and Jˢ⁻¹ΩᶦX=0 in its minimal resolution. The right module S is perfect exactly when all simple right constituents of Jˢ are perfect. If S_R is perfect for s=2 or 3, R satisfies Gorenstein symmetry in both orientations. For s=2 its finite-projective-dimension right simple labels are closed under successors. The algebra is syzygy-finite on both sides for s=2 and Igusa–Todorov on both sides for s=3. In particular over a strongly connected split basic R of infinite global dimension with J²≠0, the two regular dimensions of R⋉D(J²) are infinite.

Evidence: [Fixed presentations on both sides](notes/2026-12-05-100638-lifting-fixed-syzygy-presentations-from-a-corner-with-perfect-complementary-simples.md) · [The intersection test, simple supports and the two-layer quotient](notes/2026-12-05-094820-support-of-a-radical-power-after-two-consecutive-tor-zeros.md)

Dependencies: none.

### 106. Which finiteness properties descend across a left-projective square-zero ideal

Status: proved/agent

Statement: Let I²=0 in A and suppose I is left-projective over E=A/I. Selfinjectivity of A and finiteness of its global dimension each descend to E. Under finite left regular dimension of A, the left A-module E has eventually periodic syzygies and the coefficient is invertible on its stabilized projective support. If a stable tensor power is right E-perfect, the stabilized quotient corner also has finite left regular dimension. Finite left regular dimension descends if I is right E-perfect and some tensor power over E vanishes. Without these extra hypotheses there is a strongly connected 18-dimensional A with both regular dimensions one and a 14-dimensional E with both regular dimensions infinite, even with I left A-projective and I⊗_E I=0.

Evidence: [The stationary corner and its regular-dimension bound](notes/2026-12-05-100638-outgoing-maps-and-regular-dimension-at-the-stationary-projective-corner.md) · [The ordinary algebra, stabilized corner, and criterion for inflated modules](notes/2026-12-05-095619-which-finiteness-properties-descend-across-a-left-projective-square-zero-ideal.md)

Dependencies: 103, 104.

### 107. Lifting syzygy presentations from a corner with perfect complementary simples

Status: proved/agent

Statement: Suppose all right simples S with Se=0 have projective dimension at most q over A, and put C=eAe. If all n-th right C-syzygies admit length-m exact resolutions by the additive closure of a fixed module, all (n+q+1)-st right A-syzygies have the same property with a fixed A-module and the same m. The left-module implication holds for m=0,1 under the same assumption on right simples. Thus an Igusa–Todorov corner on either side suffices for both orientations of symmetry. In particular either corner on the labels of all infinite-projective-dimension simples of a counterexample fails the Igusa–Todorov property on both sides.

Evidence: [Induction after q+1 syzygies and the opposite projective resolutions](notes/2026-12-05-100638-lifting-fixed-syzygy-presentations-from-a-corner-with-perfect-complementary-simples.md)

Dependencies: 100.

### 108. Delooping level after removing simples of finite projective dimension

Status: proved/agent

Statement: Let C=eAe and suppose every left simple killed by e has A-projective dimension at most q. For each finite left X one has dell_A(X)≤q+1+dell_C(eX). Both right finitistic dimensions of A, little and big, are at most q+1 plus the corresponding dimension of C. The additive constant is sharp. Successive removals of left simple types of finite projective dimension in a finite-left, infinite-right failure leave corners of infinite right little finitistic dimension and infinite left delooping level, with at least two simple types and some left simple absent from the regular socle.

Evidence: [Stable retracts under induction](notes/2026-12-05-104319-delooping-level-after-removing-simples-of-finite-projective-dimension.md) · [The sharp finitistic bound and the five-dimensional example](notes/2026-12-05-110251-the-sharp-additive-constant-in-vertex-removal-for-finitistic-dimension.md)

Dependencies: 107.

### 109. Last nonzero Tor groups in a corner supporting the regular resolution

Status: proved/agent

Statement: Suppose id(_A A)<∞ and all sufficiently high terms of the minimal left projective resolution of DA lie in add(Ae). Put C=eAe and assume id(C_C)<∞. If id(A_A)=∞, there are finite left C-modules Vₕ in a single projective coresolution for which the last nonzero Torᶜ(Ae,Vₕ) is in degree h for every h≥1. These last groups are isomorphic. Thus a finite Auslander bound for the right C-module Ae gives symmetry in this orientation, in particular for a commutative artinian complete intersection or a local Hopf corner whose simple is k.

Evidence: [The coresolution and its first failure of exactness under induction](notes/2026-12-05-104605-last-nonzero-tor-in-a-corner-supporting-the-regular-resolution.md)

Dependencies: none.

### 110. Eventual self-extensions over short Gorenstein corners

Status: proved/agent

Statement: Let C be commutative local artinian Gorenstein with residue field k, radical fourth power zero and length L>8. Suppose βᵢ(k)=O(λⁱ) for λ>1 satisfying L=2(2+λ+λ⁻¹). Every finite C-module with eventually vanishing self-Ext is free. This includes every commutative standard graded Koszul Gorenstein algebra with Hilbert vector (1,r,r,1), r≥4, and the 14-dimensional Jørgensen–Şega algebra. In a finite-left, infinite-right failure, the minimal left projective resolution of DA cannot eventually lie in add(Ae) for any such corner eAe, with arbitrary adjacent bimodules. For a connected graded Koszul Frobenius corner with the same Hilbert vector and homogeneous commutation prescribed by a group bicharacter, the freeness conclusion holds for modules admitting the group grading. Without this commutation hypothesis, every finite graded module with eventually vanishing self-Ext has Hilbert polynomial divisible by that of the corner.

Evidence: [Graded Euler divisibility, the bimodule action and the three-generator boundary](notes/2026-12-05-111026-graded-modules-over-skew-commutative-gorenstein-corners.md) · [Betti growth, the derived tensor, and comparison with the regular syzygies](notes/2026-12-05-110001-eventual-self-extensions-over-short-gorenstein-corners.md)

Dependencies: none.

### 111. Isotropic limits for small regular Ext of the third radical quotient

Status: proved/agent

Statement: Suppose A is split basic with finite left and infinite right regular dimension. Put Xᵢ=Ωⁱ_left-A DA, Nᵢ=dim Xᵢ and hᵢ=dim Extⁱ_right-A(A/J³,A). Along any subsequence with hᵢ/Nᵢ→0, the limit points of the separated dimension vectors of Xᵢ/J²Xᵢ divided by Nᵢ are nonzero and pair to zero with one another in both orders under the Euler form. On a recurring support with no nonzero nonnegative isotropic real vector, including Dynkin support, hᵢ is eventually bounded below by a positive constant times Nᵢ.

Evidence: [Submodules, quotients and a rigid Kronecker family losing the backward extension information](notes/2026-12-05-110948-isotropic-limits-when-the-third-radical-quotient-has-small-regular-ext.md)

Dependencies: 9, 15, 98.

### 112. Torsion classes of the highest self-extension on both sides

Status: proved/agent

Statement: Suppose n=id(_A A)<∞, id(A_A)=∞ and the n-th right regular cosyzygy Z has pd≤n+2. Set P=Ext²(Z,Z), S=End(Z) modulo injective factorizations and let B be any finite-dimensional algebra mapping unitally to S with image containing the canonical image of A. Neither tors(P) nor the kernel of ordinary tensor with P, on either side over B, admits a left approximation of its regular module. The same holds at any finite n with B=End(Q) for a silting generator Q minimizing the highest localized self-map degree, and P that highest self-map bimodule.

Evidence: [The four changes of generator](notes/2026-12-12-094742-lowering-the-highest-degree-of-a-localization-by-a-torsion-class.md)

Dependencies: 2, 12, 29.

### 113. A single negative degree of the derived dual of the simples

Status: proved/agent

Statement: Suppose n=id(_A A)<∞ and S is the sum of the simple right modules. Put E=RHomᵣ(DA,S)≅RHomₗ(DS,A). For Y=E and for Y=A, the positive t with Hom(E,Y[−t])≠0 form the empty set in the symmetric case and exactly {1,…,c+1} in a failure, where c≥2 is the localization degree. Vanishing just at t=3 is decisive. For m≥max(n,3) and K_m=Homₗ(Ωᵐ(DS),A), every positive regular Ext of K_m vanishes in the symmetric case. In a failure the nonzero degrees among 1,…,m−1 are exactly those at least m−c−1. At n=3 symmetry is equivalent to reflexivity of all third syzygies of simple left modules.

Evidence: [The two intervals and the supports in minimal resolutions](notes/2026-12-12-121937-the-negative-degrees-of-the-derived-duals-of-the-simples.md) · [The derived bidual calculation](notes/2026-12-04-231528-a-fixed-simple-in-the-regular-ext-of-the-duals-of-syzygies.md)

Dependencies: 2, 25.

### 114. Branching and formal deformations in the regular perpendicular

Status: proved/agent

Statement: Assume finite left and infinite right regular dimension, with localization of highest degree c. Suppose the right DA perpendicular contains neither a nonzero object of width ≤c−2 nor a nonzero finite-total object of width ≤c−1. After algebraic closure the finite objects supported in [0,c] form a heart K with finitely many simple types and zero Grothendieck group. Its finite-length objects have unbounded Loewy lengths, with branching in some strongly connected component of the first-extension quiver. Yet every bounded family of complexes finite free over k[[t]] with special fibre of length l in K has Loewy length ≤l in K on reduction modulo any power of t.

Evidence: [The heart, lifting simple subobjects, and compatible extension towers](notes/2026-12-12-134238-branching-and-formal-deformations-in-the-regular-perpendicular.md)

Dependencies: 31.
