# The b-detector on diagonal complexes and adjacent corners

Date: 2026-09-09T22:06:58+09:00
Agent: /root/fresh_nakayama_route; lead audit by /root
Status: proved/agent for the explicit calculations and exact corner identities; the all-width right semi-Gorenstein-projective assertion remains open.
Audit: /root and /root/fresh_arc_route independently checked the full proof, including all corner actions and differential ranks.
Provenance: this agent derived the diagonal-complex test and the adjacent action mismatch. /root independently checked the scalar-a differential, its dual, its tensor complex and their ranks before this note was frozen. No computation engine is used.

## 1. The actual replicated resolution

Work over any field. The intended Tachikawa host uses characteristic two. Let A have basis 1,a,b,c,w0,w1, with

    ac=ba=w0,   bc=ca=w1,

and every other product of two radical basis vectors zero. Write J=rad A and W=J^2. Thus Jb=0 and bJ=W.

Let R=C_m(A) be lower triangular, with A on vertices 0,...,m, DA in adjacent lower blocks and zero products of consecutive DA blocks. Use RIGHT modules, and put Q_i=e_i R. The projective Q_i has A at i and DA at i-1 when i>0; Q_0 is A at vertex zero.

For a minimal right projective resolution P_* of a finite R-module M, let G_i be the homological complex of right A-free modules formed by the diagonal Q_i multiplicities and diagonal differential blocks. Write G_{m+1}=0. At each vertex i there is an exact sequence of complexes

    0 -> G_{i+1} tensor_A DA -> P_* e_i -> G_i -> 0.       (1)

The off-diagonal differential maps the A part into the DA part, so the displayed DA part is a subcomplex. Consequently, for n>=1,

    H_{n+1}(G_i) = H_n(G_{i+1} tensor_A DA).               (2)

These are right A-module isomorphisms, including the right b action. In particular G_m is an actual A-projective resolution of M e_m. The other G_i generally are not resolutions.

Put G_i^*=Hom_{Aop}(G_i,A), a left A-free cochain complex, and let G_{-1}=0. Applying Hom_R(-,Q_j) gives the exact sequence

    0 -> D G_{j-1} -> Hom_R(P_*,Q_j) -> G_j^* -> 0.       (3)

If M is semi-Gorenstein-projective, the middle complex is exact in positive degrees. Hence, for n>=1,

    H^n(G_j^*) = D H_{n+1}(G_{j-1}).                      (4)

The natural duality D(G_j tensor_A DA)=G_j^* shows that (4), together with (2), does not provide a second independent vanishing assertion at the intermediate corners.

At the initial corner, G_0^* is exact in positive degrees. The boundary argument of HI claim 85 applies unchanged: a cycle in G_0 is a map from a cokernel of a differential of G_0^* to A. Positive exactness identifies that cokernel with a submodule of J times a free left A-module. It is annihilated by J^2, so every such map has image in J. Therefore

    H_n(G_0)b=0 for n>=1,
    H_n(G_1 tensor_A DA)b=0 for n>=1.                     (5)

When m=1, G_1 is a resolution, and the exact Tor detector in HI85 forces M e_1 to be projective. For m>1, substituting G_1 into that module detector is not justified.

## 2. A minimal free complex for which the extended detector fails

Let G_n=A for every n>=0 and let each positive differential be

    d_n:A -> A,     r |-> a r.                           (6)

This is a right A-linear minimal complex since a^2=0. Direct multiplication gives

    im L_a = span(a,w0),
    ker L_a = span(a,b,w0,w1).

Thus, for every n>=1,

    H_n(G)=span([b],[w1]),
    [b]c=[w1],    H_n(G)b=0.                             (7)

In particular G neither becomes exact nor terminates.

Under Hom_{Aop}(-,A), the differential (6) becomes right multiplication by a on the left regular module. Since

    im R_a = ker R_a = span(a,w0,w1),

G^* is exact in every positive degree.

Set alpha=1*, xi=a*, eta=b*, zeta=c*, u=w0*, v=w1* in DA. On DA, left multiplication by a is given by

    a xi=alpha,    a u=eta,    a v=zeta,

and is zero on alpha,eta,zeta. Its image and kernel are both span(alpha,eta,zeta). Hence

    H_n(G tensor_A DA)=0 for every n>=1.                 (8)

This is stronger than eventual annihilation by b. Therefore the assertion

    eventual b-annihilation of H(G tensor_A DA)
    forces termination of a minimal free complex G

is false, even when the A-dual complex is exact. The module-resolution hypothesis of HI85 is essential. This calculation does not assert that G occurs as a diagonal of an actual semi-Gorenstein-projective replicated module.

## 3. The natural next corner fails the actual compatibility condition

The scalar example has a specific adjacent-corner test. Let K_n=A for every n>=0, with differential r |-> b r. Since

    im L_b = ker L_b = span(b,w0,w1),

K is an actual minimal right A-projective resolution of A/bA.

Left multiplication by b on DA sends eta to alpha and kills all other displayed basis vectors. In every positive degree, the tensor homology

    H_n(K tensor_A DA)

has basis [xi],[zeta],[u],[v]. Its nonzero actions on the top generators, modulo the boundaries k alpha, are

    [u]a=[zeta],   [u]b=[xi],
    [v]b=[zeta],   [v]c=[xi].                           (9)

In particular the right b action has rank two in every positive degree. Its image is span([xi],[zeta]).

Suppose one attempts to fill adjacent diagonal complexes in a finite replicated resolution by taking r copies of G at a nonterminal corner and s>0 copies of K at the next corner. Formula (2) would require, in every sufficiently large degree,

    H_{n+1}(G^r) = H_n(K^s tensor_A DA).                (10)

Dimensions would first force r=2s. Even with that choice, (7) and (9) contradict (10): the left side is annihilated by b, whereas the b action on the right side has rank 2s. Thus the natural scalar construction cannot be completed by this actual adjacent module resolution. The obstruction uses the A-module structure, beyond Euler dimensions.

## 4. Scope of the remaining problem

Equations (1)--(5) retain the exact corner constraints of an actual minimal replicated resolution and its dual. The example (6)--(8) defeats a direct complex-valued extension of the base detector. Equations (9)--(10) also rule out its simplest adjacent completion; they do not rule out general matrices, varying multiplicities or more intermediate corners.

No nonprojective right semi-Gorenstein-projective C_m(A)-module is constructed here, and right freeness for every m is not proved. Accordingly this is a refinement of the existing HI85 detector boundary, not a class theorem or a classical-conjecture resolution. It is distinct from the previously proved failure of a split or stable split in the second variable of Ext: the present calculation concerns the actual first-variable diagonal complexes entering Tor.

Canonical antecedents used: HI85, `threads/homological-implications/notes/2026-09-09-173121-the-b-action-detects-right-projectivity.md`; the opposite-side guard and all-width left theorem are in `2026-09-09-170642-semi-gorenstein-projective-freeness-of-all-finite-replicates.md`. No new literature claim, allocation, computation data or novelty assertion is made.

## Canonical implications

This strengthens the scope boundary of HI85: its [module Tor detector](2026-09-09-173121-the-b-action-detects-right-projectivity.md)
does not extend to arbitrary diagonal free complexes. The actual
adjacent-corner compatibility is necessary and fails for the tested
completion. The [all-width left theorem](2026-09-09-170642-semi-gorenstein-projective-freeness-of-all-finite-replicates.md)
and the [failure of the other-variance Ext injection](2026-09-09-175548-the-replicated-extension-obstruction-persists-in-every-degree.md)
remain separate. General matrix differentials on the right are unresolved.
