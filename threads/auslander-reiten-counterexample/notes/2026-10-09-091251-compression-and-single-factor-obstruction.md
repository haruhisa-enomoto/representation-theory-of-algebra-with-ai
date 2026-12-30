# Reducing the Tachikawa construction before materializing it

Date: 2026-10-09T09:12:51+09:00
Agent: /root
Status: proved/agent for the reductions and obstruction; verified-computationally for the stated finite resolution prefix

## Scope and present conclusion

The owner wants smaller-dimensional algebras on which Python QPA can perform
realistic checks. A finite indexed description with an enormous underlying
vector space does not meet that computational objective.

This note gives reductions that preserve the existing construction, an exact
small Python QPA computation measuring the first saving, and an obstruction
to simply deleting one tensor factor. It does not claim to have computed a
small final ARC or Tachikawa counterexample. The reduced connecting bimodule
and its dimension remain uncomputed. No GAP computation is used.
The new mathematical arguments are constructing-agent proofs, not independently
audited or owner-checked; the inherited counterexample proof retains its
existing evidence level.

Use the notation of the
[indexed rational construction](2026-10-09-085342-indexed-tachikawa-quivers-over-q.md):
C has dimension 10, T=C⋉(DC)_beta has dimension 20, E=T⊗T has dimension 400,
B=C⊗C, and R=E^e has dimension 160000. All mathematical modules are left
modules; the computation uses QPA's right enveloping-module convention.

The counterexample has a triangular algebra and symmetric extension

    Lambda(F)=[[E,0],[F,E]],       A(F)=Lambda(F)⋉D Lambda(F).

Thus

    dim Lambda(F)=800+dim F,
    dim A(F)=1600+2 dim F.                         (1)

With this E fixed, reducing F is the direct way to reduce the final algebras.
This route cannot give a symmetric algebra of dimension below 1600. The
eight-vertex count in the earlier note was not a dimension bound or a
certificate of practical computability.

## 1. Replace the bar resolution by a minimal bimodule resolution

Let P_C be a minimal C-bimodule projective resolution of C. The external
tensor product total complex P_C⊗_Q P_C is a B-bimodule projective resolution
of B. Replace the previous bar complex by

    K=E⊗_B Tot(P_C⊗_Q P_C)⊗_B E.                   (2)

Comparison of bimodule projective resolutions gives a homotopy equivalence
with the induced bar complex. Consequently (2) represents the same
E⊗_B^L E. Its homology above degree four is zero, by the already proved
side projective-dimension bounds. The module

    N=coker(K_6→K_5)

is projective on both E-sides by the same sidewise homotopy argument as in
the original construction, and represents (E⊗_B^L E)[−5] in the stable
category of R. Thus only the prefix through P_C,6 is needed for this step.

Python QPA over Q with q=2 computes the following prefix:

| Degree | dim P_C,n | Projective multiplicities (ee,ef,fe,ff) | dim ker d_n |
|---:|---:|---|---:|
| 0 | 52 | (1,0,0,1) | 42 |
| 1–6, each separately checked | 84 | (1,1,1,0) | 42 |

The kernel dimension vector in all seven cases is (16,10,10,6).
The certificate checks projectivity, exactness at the augmented module and
degrees 0 through 5, and minimality of differentials 1 through 6.
It makes no assertion of periodicity or of constant ranks beyond degree 6.
The [certificate manifest](../../../results/auslander-reiten-counterexample/minimal-seed-bimodule-prefix.md)
records the program, invocation, local data path, versions and exact checks.

The projectives of C at e,f have dimensions 6,4 on either side; those of
T have dimensions 12,8. Hence induction multiplies every projective-bimodule
dimension by four. Write a_0=208 and a_n=336 for the checked degrees 1≤n≤6.
The dimensions of the terms in (2), inferred from these multiplicities, are

    dim K_n=sum_(i+j=n) a_i a_j.

| n | Induced minimal-resolution term | Previous bar term |
|---:|---:|---:|
| 0 | 43,264 | 160,000 |
| 1 | 139,776 | 16,000,000 |
| 2 | 252,672 | 1,600,000,000 |
| 3 | 365,568 | 160,000,000,000 |
| 4 | 478,464 | 16,000,000,000,000 |
| 5 | 591,360 | 1,600,000,000,000,000 |
| 6 | 704,256 | 160,000,000,000,000,000 |

The large modules in this table were not constructed. The left column is
an arithmetic consequence of the certified small projective multiplicities.
The saving is substantial, but 704,256-dimensional matrix modules over R
are still too large to call a realistic completed QPA construction without
further reduction and memory measurements.

## 2. Use minimal injective envelopes for the four cosyzygies

Starting with N in Section 1, form four successive cokernels of injective
envelopes over R, instead of embeddings into Hom_Q(R,N). Since R is
Frobenius, every such envelope is projective. Each embedding splits as a
map of left E-modules and as a map of right E-modules: the source is
projective, hence injective, on each side. Its cokernel is again
projective on each side.

The resulting Y represents the same stable object (E⊗_B^L E)[−1]. Remove
any R-projective summands as well. Such a replacement preserves all stable
Hom groups and the existence of the evaluated lifts used in the proof.
An R-projective bimodule tensors X to an E-projective module, so the
replacement also preserves the evaluated stable calculations.

This removes an artificial factor of 159999 in dimension at each of the
four full coinduction steps of the original indexed recipe. It does not
assert that a minimal envelope has any particular small dimension; that
dimension must still be computed.

## 3. Make the kernel using only the necessary projectives

Take normalized lifts g_2:U_2→Y and g_4:U_4→Y, with
U_H=E_(sigma_H), as in the earlier construction. Put

    g=(g_2,g_4):U_2⊕U_4→Y,       C_g=coker g.

Let p:P→C_g be its projective cover over R. Lift p through the quotient
Y→C_g to a map l:P→Y; projectivity of P gives such a lift. Then

    (g,l):U_2⊕U_4⊕P→Y

is onto. Its kernel F' is projective on both E-sides. In the stable category
of R it gives the same triangle

    F'→U_2⊕U_4→Y→F'[1]

as the previous kernel with the free summand R⊗_Q Y. In particular, it
preserves the two branch maps and all their evaluated stable identities.

Finally split F'=F_min⊕P' with P' R-projective and F_min having no such
summand. Use F_min, and the transported class v:X→F_min⊗_E X, in the
triangular construction. The removed summand evaluates to a projective
E-module. Thus the stable Hom spaces and comparison maps in the triangular
complete-resolution calculation are unchanged. Side projectivity is also
unchanged. The same constructing-agent proof gives a nonprojective
Gorenstein-projective triangular module, complete self-Ext concentrated in
degrees −1,0, and the symmetric transfer.

This is preservation of the counterexample construction, not an assertion
that the two triangular algebras are Morita equivalent. For fixed stable
lift data, the projective-free representative is unique up to isomorphism
by Krull–Schmidt. The finite choice of lifts may still affect its size.

Before removing P', the dimension is

    dim F'=800+dim P−dim Y.                         (3)

Equations (1) and (3) give an immediate numerical check once these three
smallest representatives have been computed. No such final number is
claimed by the seed-resolution computation.

## 4. Why simply replacing E=T⊗T by T fails in this construction

There is a tempting more drastic change: keep only one copy of T, its
simple X=s, and the same two-branch triangular construction. The following
calculation shows a remaining one-dimensional Ext^1 for that direct
substitution, even assuming suitable bimodule lifts are available.

Write H^a=stableHom_T(s,s[a]), where [1] is cosyzygy. The seed gives
H^(3m)=Q for m≥0, H^(-3m−1)=Q for m≥0, and zero in the remaining degrees.
Let J=T⊗_C^L s, and let Y_1 be the single-factor analogue of Y. Then
Y_1 s=J[−1] in the stable category, and the coefficient triangle is

    s[2]→J→s --tau→s[3].

For W^a=stableHom_T(s,Y_1 s[a]), its long exact sequence gives

    W^(-1)=Q,       W^0=Q,       W^3=0.             (4)

For example W^(-1) lies between H^0=Q and H^(-2)=0, with the preceding
H^(-3)=0; W^0 identifies with H^(-1), and W^3 lies between H^4 and H^2.

Let w:s→Y_1 s represent a nonzero class in W^0, and let
beta:s→s[−1] generate H^(-1). Then

    w[−1] beta=0.                                  (5)

Here is a direct Serre-duality justification. The Nakayama functor fixes s,
so its Serre object is S(s)=s[−1]. If f:S(s)→V satisfies f beta≠0,
the perfect Serre pairing supplies h:V→S(s) with nonzero trace of
h f beta. Since End(S(s))=Q stably, h f is a nonzero scalar identity.
Thus f is a section. But w[−1] is not a section: otherwise s would be
a summand of Y_1 s, contradicting W^3=0 and H^3=Q. This proves (5).
The Serre functor used is Omega nu, as in the earlier Frobenius proof;
the source statement is Dugas, arXiv:1003.4960v2, Section 2, local
`source/arxiv-source.tex` line 145.

Now suppose the two evaluated lifts are both normalized to w and set
V^a=stableHom_T(s,F_1 s[a]). In the stable triangle

    F_1 s→s²→Y_1 s→F_1 s[1],

the map (H^(-1))²→W^(-1) is zero by (5). Its long exact sequence gives

    0→Q→V^0→Q² --(1,1)→Q→0,

so dim V^0=2. Choose the connecting v with projection (1,−1).
The triangular comparison in degree zero is

    Delta^0:Q²→V^0,       (a,b)↦(a−b)v,

of rank one. Its degree-one source is (H^1)²=0. Consequently the
complete-resolution comparison sequence yields

    Ext^1_(Lambda_1)(Z_1,Z_1)=coker Delta^0=Q.       (6)

Thus this exact single-factor substitution fails to produce even a rigid
module. This is an obstruction to that substitution, not a nonexistence
theorem for counterexamples over T or for other small constructions.

The two tensor factors in the working construction move the extra W-group
from degree −1 to degree −3. That gap is essential to the current
degree-zero surjectivity argument.

## Practical direction and canonical implications

The next meaningful size question is the dimension of the projective-free
bimodule F_min after Sections 1–3, before forming a triangular algebra or
an endomorphism algebra. The relevant simplifications preserve the stable
counterexample argument; numerical feasibility remains unestablished.
At implementation level, matrices between sums of projectives can be kept
as matrices of algebra elements rather than eagerly expanding every term
into a large matrix module, when the selected QPA operation supports it.
This is a representation choice, not a replacement module algorithm.

A substantially smaller diagonal algebra would require a new construction
of the stable lift data, or a different seed that creates the needed gap.
The tensor-factor calculation above identifies a concrete obstruction that
such a new construction must overcome. Deleting vertices or passing to a
quotient has no established preservation theorem for this witness.

The existing counterexample claims retain their scope and evidence level.
The finite prefix is an internal computational ingredient, not a new
all-degree claim. The present boundary is that safe compression mechanisms
and their first quantitative saving are established, while a small final
algebra suitable for realistic QPA checks has not yet been produced.
