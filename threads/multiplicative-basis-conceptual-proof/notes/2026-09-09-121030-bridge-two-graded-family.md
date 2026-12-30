Date: 2026-09-09T12:10:30+09:00
Agent: Codex /root

# A graded family for A(4,4,2)

Proved/agent; independently audited. Let A have loops a,c at vertices 1,2,
one arrow b:1→2, and relations a⁴=c⁴=0, ab=bc, a²b=0.
Its corners are R_4,R_4,L_2, so dim A=10 and A is distributive by the
corner-chain criterion. Work over an algebraically closed field of arbitrary
characteristic. This note proves representation infinity directly; minimality
and absence of corrected detectors require separate arguments.

For each λ∈k define a Z-graded A-module M_λ. At vertex 1 its spaces in
degrees 2,3,4,5 have dimensions 2,3,2,1; at vertex 2 its spaces in degrees
0,1,2,3 have dimensions 1,2,3,2. All other spaces are zero. The loops raise
degree by one and b preserves degree. Use H=k² with basis e_1,e_2.
The degree-2 source space and degree-3 target space are both H.
The degree-3 source space is H⊕k s, and the degree-2 target space is H⊕k t.

The nonzero maps on the square are

a_2:H→H⊕k s, v↦(v,0);
b_2:H→H⊕k t, v↦(v,0);
b_3:H⊕k s→H, (v,z)↦v;
c_2:H⊕k t→H, (v,z)↦v.

Thus b_3 a_2=c_2 b_2=id_H, proving the sole nontrivial commuting square.
The incoming target arm is k→k²→H⊕k t, where the first map sends
1↦(1,0), and the second sends (u,v)↦u(e_1+t)+v e_2.
The outgoing source arm is H⊕k s→k²→k, with maps

(v_1,v_2,z)↦(v_1−z,v_2−z),   (u,v)↦λu−v.

All unspecified b-maps are zero. Every product of four loop maps is zero
by the support. Every a²b or bc² product is zero: a² followed by a
nonzero b would have to begin in source degree 0 or 1, both absent; the
equivalent target path ends in degree 4 or 5, both absent. Thus these
are A-modules. Their total length is 16 and their matrices depend
polynomially on λ.

## Graded Hom spaces

Consider a degree-zero map M_λ→M_μ. The four square maps force the
maps on the two H spaces to be the same h, and the maps on H⊕k s and
H⊕k t to have block forms diag(h,α) and diag(h,β).

The incoming arm forces preservation of the line k(e_1+t) and the plane
span(e_1+t,e_2) in H⊕k t. Consequently h(e_1)=βe_1 and h(e_2)=γe_2.
The first outgoing arm has kernel k(e_1+e_2+s), so its preservation
forces h(e_1+e_2)=α(e_1+e_2). Thus α=β=γ=κ and h=κ id_H.
All maps along the arms are then scalar κ because their displayed maps
are injective or surjective. The final outgoing map gives

κ(λ−μ)=0.

Therefore Hom_gr(M_λ,M_μ)=0 for λ≠μ, and End_gr(M_λ)=k for every λ.
No exclusion of λ=0 or λ=1 is needed. The three lines used to force the
common scalar remain distinct in characteristic two.

## Forgetting the grading

Here is an elementary finite-grading argument; no covering theorem is used.
Each ungraded A-map is the sum of its homogeneous components, since a,c,b
are homogeneous and the grading has finite support. The homogeneous degrees
of such maps belong to [−3,3]. Let D=End_A(M_λ), so D_0=k.

If x∈D_d and y∈D_(−d), d≠0, then yx∈D_0. A nonzero value would be
a scalar identity, making x invertible on the finite-dimensional module.
But a homogeneous endomorphism of nonzero degree is nilpotent by bounded
support. Thus yx=0. It follows that projection D→D_0=k is an algebra
homomorphism, with kernel K=⊕_(d≠0) D_d.

This ideal is nilpotent. In a nonzero word of homogeneous nonzero-degree
elements, every partial degree sum must lie in [−3,3]. If a partial sum
repeats, the intervening subword has degree zero. Such a nonempty word
has first factor of nonzero degree, so it cannot be a nonzero scalar
identity: if it were, that first factor would be invertible, contrary
to nilpotence. Thus the subword would be zero. A nonzero word therefore
has distinct partial sums, including zero, and has length at most six.
Hence K⁷=0. Consequently D is local and M_λ is indecomposable.

If an ungraded isomorphism f:M_λ→M_μ existed, decompose f and its inverse
g by degree. In (g f)_0=Σ_d g_(−d) f_d, a nonzero term with d≠0 would
be a scalar identity of M_λ, making f_d an isomorphism. A homogeneous
isomorphism of nonzero degree cannot exist between these two modules:
they have the same bounded nonempty graded dimension support. All those
terms are therefore zero, leaving g_0 f_0=id. Thus f_0 would be a
graded isomorphism, impossible when λ≠μ. The ungraded modules M_λ are
pairwise nonisomorphic.

This directly proves representation infinity of A(4,4,2), including in
characteristic two. It does not by itself verify minimality or the proposed
universal detector counterexample.
