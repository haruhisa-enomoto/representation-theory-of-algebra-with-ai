# A regular-target obstruction for square-zero extensions with mixed kernels

Date: 2026-10-27T18:42:41+09:00
Agent: /root/structural_route; integrated by /root.
Status: `proved/agent`, except for the explicitly identified literature
boundary. No independent audit or owner check has been performed. No
novelty claim is made.

The parent assigned idealizations by the Jørgensen–Şega coefficient
modules as a way to leave the finite-free coefficient interface. The
argument below closes the mixed idealizations by a stronger condition:
eventual regular-target Ext vanishing alone forces freeness. It does not
claim this for every idealization or for the original coefficient ring.

## General criterion

Let `(A,m,k)` be a commutative Artinian local ring. Let V be a finite
A-module such that

    m²V=0,    r=length_A(mV) > t=dim_k(V/mV).

Let p be a positive integer. Let R be any commutative Artinian ring
with a square-zero ideal J and R/J=A, such that

    J≅A^p direct_sum V as A-modules.

The A-action on J is well-defined because J²=0. No ring section A→R
is assumed. The idealization A⋉J is one instance. Let M be any finite
R-module. Then

    Ext_R^n(M,R)=0 for all sufficiently large n
      implies M is free over R.                              (1)

The assertion includes mixed characteristic. No grading, reflexivity,
coefficient freeness of M, or self-Ext hypothesis is used. In particular R
satisfies ARC, and R has no nonfree module with all positive
regular-target Ext groups zero.

### The exact Ext recurrence

Since J is nilpotent and A is local, R is local with the same residue
field. Both A and V are regarded as R-modules through the quotient R→A.
The given A-module decomposition of J is automatically R-linear, since
J²=0. Thus there is an R-module sequence

    0 → A^p direct_sum V → R → A → 0.

Fix N such that the regular-target groups in (1) vanish for all n≥N.
The long exact sequence gives, for every n≥N, an isomorphism

    Ext_R^n(M,A)
       ≅ Ext_R^(n+1)(M,A)^p direct_sum Ext_R^(n+1)(M,V).   (2)

All these modules have finite length. Put

    a_n=length_R Ext_R^n(M,A),
    c_n=length_R Ext_R^n(M,V).

Then (2) gives the exact numerical recurrence

    a_n=p a_(n+1)+c_(n+1)    (n≥N).                       (3)

Since p≥1, the nonnegative integer sequence a_N,a_(N+1),… is
nonincreasing, and hence eventually constant. If its eventual value is
a, (3) becomes `a=p a+c_(n+1)`. Thus c_n=0 for all sufficiently large
n; if p≥2, its eventual a is also zero. Consequently

    Ext_R^n(M,V)=0 for all sufficiently large n.             (4)

This is the step that uses the free A-summand of the idealization ideal.
It requires no additive or algebra section A→R.

### A two-layer target forces decreasing Betti numbers

Take a minimal free resolution P of M over the local ring R, and write
`P_n=R^(β_n)`. Every differential has entries in

    rad R is the inverse image of m under R→A.

On V the ideal J acts by zero and m² acts by zero. The cochain
differential in `Hom_R(P,V)` therefore kills `(mV)^(β_n)` and factors
through the top of its source. In particular,

    (mV)^(β_n) ⊆ ker(d^n),
    length_R im(d^(n−1)) ≤ t β_(n−1).

For every sufficiently large n, (4) identifies this kernel with that
image. Since finite modules annihilated by J have the same length over A
and R, and rad_R V=m_A V, it follows that

    r β_n ≤ t β_(n−1).                                    (5)

The hypotheses imply `0<t/r<1`. Iterating (5) gives

    β_(n+s) ≤ (t/r)^s β_n

for all large n and all s≥0. Thus the integer sequence β eventually
vanishes. The module M has finite projective dimension over the
Artinian local ring R and is therefore free. For completeness, a
nonzero last term in a positive-degree minimal free resolution would
map injectively by a matrix in rad R, but that matrix kills the
nonzero socle of that free module; this is impossible. This proves (1).

## Application to the Jørgensen–Şega coefficient input

Use the coefficient ring B and module L from the existing
[End/Ext note](2026-10-27-135032-endomorphisms-and-self-extensions-of-the-nonreflexive-input.md).
The inputs used here, without a new audit, are

    length B=8,    H_B(t)=1+4t+3t²,    m_B³=0,
    H_L(t)=2+6t,   m_B²L=0,
    dim_k top L=2, dim_k rad L=6.

For every p,q≥1, set

    R_(p,q)=B ⋉ (B^p direct_sum L^q).

Taking V=L^q gives `t=2q`, `r=6q`. More generally the same conclusion
holds for every commutative square-zero extension of B with kernel
B^p⊕L^q, including all nonsplit extension classes. Hence every finite R_(p,q)-module
with eventual regular-target Ext vanishing is free. Equivalently, every
nonfree module over one of these rings has nonzero Ext into the ring in
arbitrarily high degrees. This excludes any induced, coinduced, kernel,
cokernel, semidualizing, or other module construction over these fixed
rings from producing a nonprojective regular-Ext-orthogonal input.

These rings really are nonflat over B, since L is nonfree. Their lengths
are `8(1+p+q)`. The radical formula is

    (rad R)^n = m_B^n direct_sum m_B^(n−1)J   (n≥1).

In the mixed case its third power is the nonzero module
`0 direct_sum (m_B²)^p`, and its fourth power is zero. Thus the proof is
not an application of the radical-cube-zero theorem to the final ring.

The argument also applies when L^q is replaced by any finite V with
`m_B²V=0` and radical length strictly larger than top dimension. In
particular it applies to every normalized nonzero filtered L-module
whose recorded layers are `(2h,6h)`. It also applies to the corrected
pure-cone coefficient module with layers `(24,72)` reported by
`/root/canonical_engineering` in the present task: the only inputs needed
are those layers and m_B²V=0. The coefficient-module calculation is linked below; no new computation
or audit of it was performed in constructing this idealization proof.

## Exact boundary cases

### No free summand in the idealization ideal

For `R=B ⋉ L^q` with q≥1 the displayed radical formula gives
`(rad R)³=0`. Every finite R-module therefore satisfies the ARC
implication by Huneke–Şega–Vraciu, Theorem 4.1(1): four consecutive
vanishings of `Ext_R^i(M,M direct_sum R)` in degrees i≥2 force
freeness. This is `proved/literature`, using the source checked earlier
in this campaign:

    references/items/arxiv/1409.1141v1/source/arxiv-source.tex
    lines 145–151, 281–283, 1112–1119, and 1225–1229.

The exact primary source is [arXiv:1409.1141v1](https://arxiv.org/abs/1409.1141v1),
Craig Huneke, Liana M. Şega and Adela N. Vraciu, *Vanishing of Ext and
Tor over some Cohen–Macaulay local rings*, Illinois J. Math. 48 (2004),
295–317, [DOI](https://doi.org/10.1215/ijm/1258136185).
The arXiv title omits “some.” The theorem has no field or Gorenstein
hypothesis. This paragraph does not assert that regular-target vanishing
alone suffices when p=0.

### No nonfree summand in the idealization ideal

For `R=B ⋉ B^p`, the conclusion of (1) is false: this ring is
`B tensor_k C` with `C=k ⋉ k^p`, and `R tensor_B L` is nonfree with
all positive regular-target Ext zero. Indeed tensoring a B-free
resolution of L with the B-free ring R preserves exactness, and

    Ext_R^n(R tensor_B L,R)
       ≅ Ext_B^n(L,R)=Ext_B^n(L,B)^(p+1)=0    (n>0).

Nonfreeness follows by tensoring a hypothetical free R-module
isomorphism with B along R→B; it would make L free over B. This
example is already in the finite-free coefficient setup and its
positive self-Ext survives induction, since

    Ext_R^n(R tensor_B L,R tensor_B L)
       ≅ Ext_B^n(L,L)^(p+1).

For p=1 the ring is `B[t]/(t²)`, covered by the previously recorded
relative complete-intersection reduction. No additional all-module
claim for p≥2 is needed for the nonflat route and is made here.

## Relation to the existing interfaces

The augmentation module B already fails first regular-target Ext in
the mixed idealizations by the recorded formula

    Ext_R^1(B,R)
      ≅ Hom_B(J,Ann_B J) direct_sum End_B(J)/B.

That formula is in
[the idealization comparison](2026-10-27-100904-tor-independent-quotient-realization.md).
The present argument strengthens this construction-level failure to
every finite R-module and does not require a semidualizing assumption
on J. It also differs from the earlier nonfree square-zero folding
example, which concerns an action family over a different idealization
and excludes self-orthogonality rather than every regular-orthogonal
input.

The new result is the exact recurrence (2) followed by the decreasing
Betti-rank argument. The initial idealization route was assigned by the
parent; the parent suggested formulating its V-generalization and
pointed out the corrected pure-cone application. The proof and the
mixed-characteristic length formulation were constructed here. Root then
observed that no section was used; /root/structural_route supplied the
full nonsplit generalization, now included in the criterion and proof. This proof uses no new native computation.

## Canonical implications

Every square-zero extension with this mixed kernel admits no nonprojective module
with the required regular-target vanishing. The conclusion is independent
of self-Ext and applies to all module constructions over these rings, in
all dimensions and also in mixed characteristic. It does not impose a
campaign-wide restriction on other nonflat extensions or other kernels.

Coefficient evidence: [the corrected-cone restriction](2026-10-27-184241-coefficient-structure-of-the-corrected-cone.md).
