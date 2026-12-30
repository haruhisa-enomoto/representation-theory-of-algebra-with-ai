# Semi-Gorenstein-projective freeness of all finite replicates

Date: 2026-09-09T17:06:42+09:00
Agent: /root; /root/fresh_gsc_route; /root/fresh_arc_route; /root/fresh_nakayama_route
Status: proved/agent
Provenance: /root supplied the stabilized boundary-rank argument;
/root/fresh_gsc_route supplied the universal syzygy-map induction.
/root/fresh_arc_route independently audited the full induction and
/root checked the maps, sides, duality and thresholds. The bounded
literature comparison is due to /root/fresh_nakayama_route.

## 1. Setting and assertions

Over an arbitrary field k, let A have basis 1,a,b,c,w0,w1, with
ac=ba=w0 and bc=ca=w1, all other products of radical generators zero.
Write J=rad A, W=J^2, and S=soc(_A DA). Then

    J^3=0,     W!=0,      J b=0,
    soc(_A A)=kb direct_sum W,
    bJ=W,      S=D(A/J)=k1*,      J^2 DA=S.             (1)

For m>=0, let C_m be the finite replicated algebra with A at vertices
0,...,m and DA in each adjacent lower position; products of two
adjacent DA blocks are zero. In particular C_0=A. Let P_j=C_m e_j.
For j<m, P_j has A at j and DA at j+1, and is projective-injective.
The last projective P_m is A concentrated at m. We use finite left
modules and ordinary minimal projective resolutions; no internal
grading hypothesis is needed for the following assertions.

We prove:

    For every C_m-module U and n>=m+1, every map
    Omega_Cm^n U -> P_m has image in J P_m.             (2)

Consequently, right multiplication by b on the target P_m gives

    Ext_Cm^n(U,P_m) b=0 for all U and n>=m+1.           (3)

Combining (3) with the boundary-rank argument proves:

    Every finite left semi-Gorenstein-projective C_m-module
    is projective, for every m>=0.                    (4)

Here semiGP means Ext_Cm^i(X,C_m)=0 for every i>0. The right-module
counterpart is not asserted; A is not identified with A^op.

## 2. Base case of the universal map assertion

For n>=1, a minimal A-syzygy Omega_A^n U lies in J A^r and is
annihilated by J^2. A map from it onto A is impossible, since J^2 A=W
is nonzero. Any left ideal of the local algebra A containing an element
outside J is all of A. Therefore every map Omega_A^n U->A has image
inside J. This proves (2) for m=0.

In particular every cocycle computing Ext_A^n(U,A) has its values in
J, and multiplying on the right by b kills the cocycle itself. The
base assertion is thus stronger than mere vanishing of the induced
map on cohomology.

## 3. Induction on the number of replicated steps

Assume (2) for R=C_(m-1), where m>=1. Put e=e_0+...+e_(m-1), and
take a minimal C_m-projective resolution P_* of U, with differential
d_n:P_n->P_(n-1). Let

    Z=Omega_Cm^n U=im d_n,              n>=m+1.

Write alpha for the multiplicity of P_(m-1) in P_(n-1), and beta for
that of P_m. At the last vertex,

    (P_(n-1))_m=(DA)^alpha direct_sum A^beta.

Minimality gives Z contained in rad_Cm P_(n-1). The last-vertex part
of this radical is (DA)^alpha direct_sum J A^beta. Using (1),

    J^2 Z_m is contained in S^alpha.                  (5)

We show next that

    S^alpha is contained in DA Z_(m-1).               (6)

Restriction by e is exact. It sends P_j, j<m, to the corresponding
R-projective and P_m to zero. The restricted resolution eP_* is a
minimal R-projective resolution of eU: all surviving matrix entries
remain radical. In particular eZ=Omega_R^n(eU).

Let L=R e_(m-1), the last projective of R. One has

    Hom_R(R e_j,L)=0 for j<m-1.

Indeed the degree-j component of L is zero. Therefore
Hom_R(eP_(n-1),L) is the right A-free module A^alpha, and the
differential induced by e d_n is the map

    delta_n:A^alpha -> A^gamma                       (7)

obtained from the penultimate A-diagonal coefficient block of d_n;
gamma is the multiplicity of P_(m-1) in P_n.

The kernel of (7) consists of maps eP_(n-1)->L that factor through

    eP_(n-1)/im(e d_n) = Omega_R^(n-1)(eU).

Since n-1>=m, the induction hypothesis over R says that all such maps
have image in J L. Thus, under the displayed free-module identification,

    ker delta_n is contained in J^alpha.              (8)

Dualize (7) over k. The image of

    D delta_n:(DA)^gamma -> (DA)^alpha

is the annihilator of ker delta_n. By (8) it contains
D(A^alpha/J^alpha)=S^alpha. On free projectives, D delta_n is exactly
the action of the penultimate diagonal block of d_n on its DA parts.
Its image is DA Z_(m-1). To see the last equality without any flatness
assumption, multiply im d_n at vertex m-1 by DA. The A-components of
the source P_(m-1) summands supply all of (DA)^gamma; components from
P_(m-2) already belong to DA and are killed by a second DA action.
No other source projective contributes. This proves (6).

Now let f:Z->P_m be any C_m-map. Its last-vertex component f_m:Z_m->A
kills DA Z_(m-1), because the target has no component at m-1.
Together, (5) and (6) imply f_m(J^2 Z_m)=0. Its image is consequently
annihilated by J^2, so it cannot equal A. Locality forces its image
to lie in J. This proves (2) at m and completes the induction.

For (3), a degree-n Ext class can be represented by a map
Omega_Cm^n U->P_m. By (2) its values lie in J, so postcomposition
with right multiplication by b kills the representing map, using
J b=0. Passing to the usual quotient by extendible maps gives (3).

## 4. SemiGP-freeness of every C_m

The base C_0=A is left semiGP-free. The [base-algebra note](2026-09-09-165909-semi-gorenstein-projective-freeness-of-the-duplicated-algebra.md) gives the independent 2/3 Betti contraction proof
and the stronger checked Ringel--Zhang two-Ext detector on both sides.

Assume C_(m-1) is left semiGP-free, and let X be semiGP over C_m.
In a minimal resolution P_* write beta_n for the multiplicity of
the final projective P_m. Since Hom_Cm(P_j,P_m)=0 for j<m, the exact
positive cochain complex Hom_Cm(P_*,P_m) has terms A^{beta_n} and
the duals of the final A-diagonal blocks as differentials.

As in the [C_1 calculation](2026-09-09-165909-semi-gorenstein-projective-freeness-of-the-duplicated-algebra.md), J b=0 implies

    beta_n<=beta_(n-1) for every n>=1.

The sequence stabilizes at t, and its sufficiently late diagonal
blocks are b B_n+W_n, where B_n is an invertible scalar t-by-t
matrix and W_n has entries in W. For the homological A-diagonal
complex G_* at the final projectives, it follows that

    H_n(G_*)=J A^t / im d_(n+1),
    rank_k(b:H_n(G_*)->H_n(G_*))=2t                  (9)

at all sufficiently large indices. Indeed im d_(n+1) projects
isomorphically onto (kb)^t modulo W^t and is disjoint from W^t,
while bJ=W. This retains all W perturbations.

Restrict P_* to R=C_(m-1). It is an R-projective resolution of
V=eX. Let T_* be its A-diagonal free complex for the last projective
L=R e_(m-1). It need not be an A-projective resolution of a module;
we do not make that assertion. At vertex m of the original resolution
there is a short exact sequence of complexes

    0 -> DA tensor_A T_* -> (P_*)_m -> G_* -> 0.       (10)

For n>=2, exactness of the middle complex in positive degrees gives

    H_n(G_*) = H_(n-1)(DA tensor_A T_*).

Since Hom_R(R e_j,L)=0 for j<m-1, duality identifies the right-hand
side precisely as

    H_n(G_*) = D Ext_R^(n-1)(V,L).                    (11)

Formula (3), applied to R, says the right side is annihilated on
the left by b whenever n-1>=m, that is, whenever n>=m+1.
Comparing with (9) at a sufficiently large index gives t=0.

Hence a sufficiently late syzygy Y of X has its entire remaining
projective resolution in add(P_0 direct_sum ... direct_sum P_(m-1)).
The [exact induction equivalence](2026-09-09-165909-mixed-self-extensions-and-infinite-replicated-tails.md)
identifies Y=C_m e tensor_R V' for a semiGP R-module V'. By the
induction hypothesis V' is projective, so Y is projective over C_m.
Thus X has finite projective dimension. A finite-pd semiGP module
is projective, since a positive final minimal projective differential
cannot become surjective onto its nonzero dual projective. This
proves (4).

## 5. Scope and sharpness

The bound in (3) is uniform in U and its dimension. For C1 it is
sharp: embed P1=(0,A) into Q^3=(A^3,(DA)^3) using the injective-envelope
map x |-> (x b*,x w0*,x w1*), and let V be the cokernel. The minimal
resolution 0->P1->Q^3->V->0 gives

    Ext_C1^1(V,P1)=End_C1(P1)=A

as a right A-module, and its b action is nonzero. This is the earlier
counterexample to all-positive annihilation, now consistent with
the proved eventual bound. No optimality claim is made for m>1.

For the Tachikawa host B=T(A), every forward infinite minimum-width
tail would give a nonprojective semiGP module over some C_m. Assertion
(4) excludes all such forward tails, with no module-dimension bound.
The finite-plateau theorem leaves a backward infinite minimum-width
tail as the separate possibility. Its dual lies over replicated
algebras of A^op. That opposite-side step is not supplied here.

No computation or data artifact is used in these symbolic proofs.

## 6. Checked literature boundary

The base-algebra theorem is already a consequence of Ringel--Zhang,
*Gorenstein-projective modules over short local algebras*, JLMS 106(2)
(2022), 528--589, DOI 10.1112/jlms.12577, arXiv:1912.02081v6. The
base note gives the exact source locators and the stronger two-Ext result.

The following directly relevant transfer theorems were also checked:

- Pu Zhang, *Monic modules and semi-Gorenstein-projective modules*,
  arXiv:2208.05690v1, local `source/arxiv-source.tex`, lines 953--962:
  the semi-Gorenstein-projective-free triangular transfer requires
  finite-pd/torsionless bimodule hypotheses and, for its freeness
  conclusion, projectivity on the indicated side.
- Xiu-Hua Luo and Shijie Zhu, *Separated monic correspondence of cotorsion
  pairs and semi-Gorenstein-projective modules*, arXiv:2210.17231v2,
  local `source/arxiv-source.tex`, lines 846--857, proposition labelled
  `matrixring lwg_prop`: both one-sided bimodule projective dimensions
  are required to be finite.
- Nan Gao, Pu Zhang and Shijie Zhu, *Weakly Gorensteinness of tensor
  algebras and Morita algebras*, arXiv:2512.16072v1, local
  `source/2025GZZ.tex`, lines 1814--1832 and 1920--1953: the semi-GP
  triangular transfer requires both bimodule sides projective. The
  more flexible compatibility result has only a GP-free conclusion.

All local paths in this list are under
`references/items/arxiv/<versioned-identifier>/`. The module DA here has
infinite projective dimension on both sides: finite-pd modules over a
local Artin algebra are projective, whereas the indecomposable injective
DA is not the regular module, whose socle is nonsimple on both sides.
Neither side of DA is torsionless, since an embedding of that injective
into a projective would split. Thus those inspected results do not imply
even the C_1 assertion here. This is a bounded antecedent check, not a
certification of novelty for the all-replicated theorem. It also supplies
no right-module transfer.

## Canonical implications

All finite left semi-Gorenstein-projective modules over every C_m are
projective, over every field. The universal boundary-map lemma and its
uniform Ext-annihilation bound make the induction possible; the degree-one
counterexample for C_1 remains valid and proves its delay is necessary.
The full proof is proved/agent and independently audited.

Combined with the mixed self-extension theorem, every hypothetical
nonprojective self-orthogonal bigraded module on B=T(A) has a backward
infinite tail of globally minimum DA width. Its minimum-width indices
form exactly a left infinite half-line: finite components are impossible,
and a right infinite component would be the excluded forward tail.
The minimum is at least two by the base theorem on right A-modules.
Right-module semi-Gorenstein-projective-freeness of the replicated
algebras is not proved here. The full Tachikawa II conjecture and its
unrestricted assertion on this host remain open. No allocation or
resolution count changes, and no computation data was produced.

The [opposite-algebra proof](2026-09-09-170933-the-symmetric-host-is-not-isomorphic-to-its-opposite.md) excludes identifying the replicates, or the characteristic-two symmetric host, with their opposite algebras to remove this side distinction.

## Subsequent refinement

The [general socle theorem](2026-09-09-173121-a-two-sided-socle-criterion-for-tachikawa-ii.md) extends this left replicated result to a larger short-local class and proves Tachikawa II for trivial extensions when its two side conditions hold. For this original base, the separate [right C_1 proof](2026-09-09-173121-the-b-action-detects-right-projectivity.md) improves the remaining backward minimum to three.
