# IG caps and regular-orthogonal syzygy mixtures

Date: 2026-10-09T20:53:00+09:00
Agent: /root/cotilting_construction
Status: proved/agent

The triangular-cap descent and simultaneous-mutation arguments were
constructed by /root/cotilting_construction.
These constructing arguments have not been independently audited or
owner-checked. They do not establish a Gorenstein-symmetry counterexample.

All algebras are finite dimensional over an arbitrary field. Modules in this
note are left modules, and D denotes field duality. Endomorphism rings are
given their conventional composition unless an opposite is displayed.

## A triangular envelope cannot absorb a bad corner when the cap is IG

Let C and B be algebras, M a finite C-B-bimodule, and

    T = [[C,M],[0,B]].

Assume C is Iwanaga--Gorenstein. If id(_T T) is finite, then

    pd(M_B) < infinity,    id(_B B) < infinity.

In particular, triangular enlargement of a two-infinite-side algebra by an
Iwanaga--Gorenstein corner leaves both regular injective dimensions infinite.
This includes semisimple and finite-global-dimension caps, with arbitrary M.

Proof. A left T-module is (X,Y,u:M tensor_B Y -> X). The embedding
i(X)=(X,0) sends C-projectives to T-projectives. Hence every i(P), P
C-projective, has finite injective dimension if the left regular T-module
does. Since C is IG, pd(_C DC) is finite. Its finite projective resolution
therefore shows that i(DC) has finite injective dimension over T.

The coinduced injective corresponding to DC is

    J=(DC, Hom_C(M,DC),evaluation)=(DC,DM,evaluation).

There is a short exact sequence

    0 -> (DC,0) -> J -> (0,DM) -> 0.

Consequently (0,DM) has finite injective dimension. The functor
j(Y)=(0,Y) sends B-injectives to T-injectives, and the corresponding
Ext groups on pairs j(Y),j(Z) equal the B-Ext groups: one can apply j to
an injective B-resolution of Z. It follows that id(_B DM) is finite,
equivalently pd(M_B) is finite.

Restriction to the B-component is exact. Every restricted T-injective is
a summand of a finite sum of DM and DB, so has finite B-injective
dimension. Restrict a finite injective resolution of the left regular
T-module. Its B-component is B. A finite exact sequence whose terms have
finite injective dimension gives finite injective dimension to its first
term. Thus id(_B B) is finite.

The other regular side always detects the corresponding bad corner without
an IG hypothesis: passing to T^op exchanges C and B, and the projective
embedding of modules supported on the first corner gives
id(B_B)<=id(T_T). More explicitly, for left modules supported on C,

    Ext_T^i((X,0),T)=Ext_C^i(X,C direct_sum M),

so finite id(_T T) always implies finite id(_C C). Apply this observation
to T^op for the right-side assertion. Together these facts prove the
two-infinite-side conclusion whenever the other corner is IG.

No uniform bound, projectivity of M, or finitistic-dimension assumption on
the bad corner was used.

## A non-triangular candidate from an SNC-simple, and why it still fails

Let A have both regular injective dimensions infinite, and let S be a
nonzero simple left A-module with

    Ext_A^i(S,A)=0 for every i>=0.

The existing infinite-dominant-dimension endomorphism witnesses supply such
an S: choose the socle of a nonprojective indecomposable injective.
Put N_m=Omega_A^m S and R_m=End_A(A direct_sum N_m)^op.
Then every R_m has both regular injective dimensions infinite.

For m=0, Hom_A(S,A)=0 identifies the endomorphism ring with a triangular
algebra having corners A and End_A(S)^op. The latter is a division algebra,
hence IG. The preceding envelope theorem gives two infinite sides.

For each m>=1, the sequence

    0 -> N_m -> P_(m-1) -> N_(m-1) -> 0

is add(A)-split: the surjection is a right add(A)-approximation, and
Ext_A^1(N_(m-1),A)=Ext_A^m(S,A)=0 makes the injection a left
add(A)-approximation. Hu--Xi's theorem gives a derived equivalence between
R_m and R_(m-1). Thus all R_m are derived equivalent to R_0.

Source-matched input: Wei Hu and Changchang Xi, Almost D-split sequences
and derived equivalences, arXiv:0810.4757v1,
references/items/arxiv/0810.4757v1/source/arxiv-source.tex,
lines 791--807, Corollary labelled selinjsysygy / cor3.6. Its hypotheses
are precisely a torsionless module and a left add(A)-approximation into a
projective; no selfinjectivity hypothesis is used for the first assertion.

Finiteness of each regular injective dimension separately is invariant under
derived equivalence. One formulation for left regular injective dimension is

    K^b(proj A) contained in K^b(inj A)

inside D^b(A-mod). Derived equivalences preserve both of these intrinsic
subcategories (equivalently, use the standard two-sided tilting complexes
given by Hu--Xi). Apply the same argument to the opposite equivalence for
the other side. Therefore both infinite dimensions transfer from R_0 to R_m.

The m=1 construction was initially credible because its feedback is genuine:
dualizing 0->N_1->P_0->S->0 gives N_1*=P_0*, a projective right A-module,
whereas N_1 itself has infinite projective dimension. Here S has infinite
pd because a nonzero module of finite positive pd has nonzero top regular
Ext, and a nonzero projective has nonzero regular Hom. Thus one of the
ordinary idempotent restriction tests ceases to apply. The derived mutation
shows why that escape is insufficient.

The same proof works for any finite X satisfying Ext_A^{>=0}(X,A)=0
provided End_A(X) is IG.

## All finite mixtures of the orthogonal simple's syzygies are excluded

In fact, for any finite list of nonnegative integers n_1,...,n_t, the ring

    End_A(A direct_sum Omega^{n_1}S direct_sum ... direct_sum Omega^{n_t}S)^op

has both regular injective dimensions infinite.

Proof by induction on the number of distinct syzygy degrees. Multiplicities
are irrelevant up to Morita equivalence, and projective summands may be
absorbed into add(A). Let r be the minimum degree. Apply Hu--Xi repeatedly
to the projective presentation of the direct sum of *all* nonregular
summands. The needed Ext^1 against A vanishes by dimension shifting, so
this simultaneously subtracts r from every degree and preserves derived
equivalence. It does not shift summands independently and needs no
cross-Ext approximation condition.

The resulting generator is A direct_sum S direct_sum Y, where Y is a
sum of positive syzygies of S. Every positive syzygy embeds in a finite
projective, and Hom_A(S,A)=0; therefore Hom_A(S,Y)=0 as well. Consequently
its endomorphism algebra is triangular with corners End_A(S)^op and
End_A(A direct_sum Y)^op. The latter has two infinite regular dimensions
by induction, and the former is a division algebra. The triangular-cap
theorem then proves the claim.

The same induction works for a fully regular-orthogonal module X with IG
endomorphism algebra: Hom(X,Omega^d X)=0 follows in exactly the same way.
The finite list can be arbitrarily long and the gaps arbitrary.

## What remains a construction requirement

A finite-id envelope of the existing two-infinite-side examples must have
genuine feedback which does not reduce by add(A)-split mutation to an IG
triangular cap. Finite direct sums of the fully regular-orthogonal module's
syzygies cannot supply that feedback when its endomorphism algebra is IG.

Non-split extensions between distinct syzygies are not covered by the
finite-direct-sum theorem. A concrete next algebra would have to use such
an indecomposable extension, or drop a regular summand, and calculate its
ordinary endomorphism ring and dual-regular resolution. Merely enlarging
the number of syzygy summands cannot change the outcome. No surviving
candidate with a certified finite regular injective dimension was found.


## Canonical implications

Record the IG-cap descent and its exclusion of every finite mixture of
nonnegative syzygies of a fully regular-orthogonal module with IG
endomorphism algebra. The hypotheses do not cover arbitrary nonsplit
extensions or deletion of regular summands.
