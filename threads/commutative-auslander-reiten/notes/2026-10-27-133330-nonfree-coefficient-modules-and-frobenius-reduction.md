# Nonfree coefficient modules: a stronger exclusion and the next input

Date: 2026-10-27 13:33:30 JST
Agent: /root/canonical_engineering; promoted by /root
New arguments are `proved/agent`, without independent audit or owner
checking. Literature results are identified separately. No counterexample
has been constructed, and no finite computation was run in this task.

## 1. The radical-square-zero coefficient family is closed for all modules

Let B be a commutative Artinian local k-algebra with residue field k,
maximal ideal n satisfying n^2=0, and r=dim_k n>=2. Let R be a finite
free commutative local B-algebra with residue field k and an R-linear
Frobenius isomorphism

    R ~= Hom_B(R,B).

Write R0=R/nR. Then ARC holds for R if and only if it holds for R0.
This is an all-module statement. It strengthens the earlier result for
modules assumed free over B, and in particular applies to the proper
semidualizing 174-dimensional family.

First, every finite nonfree B-module N has a nonzero first syzygy
Omega N=k^b, b>0: it lies in n times a minimal free cover. Applying Hom
to `0->n->B->k->0` gives

    dim_k Ext_B^1(k,B)=r^2-1.

Indeed Hom_B(n,B)=Hom_k(k^r,n) has dimension r^2, and restriction
Hom_B(B,B)->Hom_B(n,B) has one-dimensional image, given by scalar
multiplication on n. Dimension shifting therefore gives

    dim_k Ext_B^2(N,B)=b*(r^2-1)>0.                 (1)

Frobenius adjunction, applied to an R-free resolution, gives for every
finite R-module M

    Ext_R^i(M,R)=Ext_B^i(M,B).                     (2)

Thus regular-target vanishing even in degree two forces M to be B-free.

For such M, the prior minimal-Hom-complex argument applies. Let
M0=M/nM and let e_i=dim_k Ext_R0^i(M0,M0). The complex Hom_R(P,M)
of finite free B-modules has a minimal free model D with rank D^i=e_i.
If its positive cohomology vanishes, then for every i>=1 the minimal
differentials induce isomorphisms

    D^i/nD^i -> nD^(i+1),

so e_i=r*e_(i+1). Infinite divisibility forces every positive e_i to
vanish. Conversely, if every positive e_i vanishes, D is concentrated
in degree zero and M is self-orthogonal over R. This is the earlier
proved argument, now applicable to every ARC candidate by (1).

Also M is R-free iff M0 is R0-free. One direction is immediate. For the
other, lift a fiber basis to a map R^a->M; reduction is an isomorphism,
so Nakayama makes the map surjective. Its source and target are B-free
of equal rank, hence it is an isomorphism. The Frobenius structure reduces
to one on R0, so R0 is Gorenstein. It follows that every nonprojective
ARC witness over R restricts to a nonprojective witness on R0.

For the converse, let N be an ARC witness over R0. It lifts to a B-free
R-module; here is the required simultaneous deformation argument. Choose
a unital B-module identification R=R0 tensor_k B and write its
multiplication as the original multiplication plus a normalized correction
mu with values in R0 tensor n. Associativity says mu is a Hochschild
2-cocycle. If rho is the action on N, the obstruction to correcting it
is rho(mu), a 2-cocycle in the normalized bar cochain complex computing
Ext_R0(N,N) tensor n. Since Ext_R0^2(N,N)=0, there is a normalized
1-cochain nu satisfying

    rho(a)*nu(b)-nu(ab)+nu(a)*rho(b)=rho(mu(a,b)).

The corrected action rho+nu on N tensor B is an exact representation:
all products of two correction coefficients vanish because n^2=0.
This solves every coefficient direction simultaneously. No separate
commutativity condition on the action is missing, since the displayed
identity represents the given commutative multiplication of R.

Call the lifted module M. Fiber self-orthogonality gives self-orthogonality
over R by the minimal-Hom argument. Equation (2) gives the regular-target
vanishing, because M is B-free. Nonfreeness is preserved by reduction.
This establishes the converse and the stated equivalence.

The elementary syzygy observation in (1) is also recorded in
Jorgensen--Sega, arXiv:math-0410257v2, source
`references/items/arxiv/math-0410257v2/source/arxiv-source.tex`, lines
263--269. The Frobenius-fiber equivalence and its combined all-module
application above are the agent argument.

## 2. One or several monogenic steps cannot repair a nonfree input

The following explicit engineering proof is useful even though the ARC
equivalence itself is subsumed by known regular-element invariance.
Let B be any commutative Artinian local ring and

    R=B[t]/(p(t)),

where p is monic and its reduction modulo the maximal ideal is t^d.
Then ARC(R) is equivalent to ARC(B). In particular the statement permits
nonfree coefficient modules and mixed-characteristic Artinian B.

Put P=B[t]. For an R-module M let N denote its underlying B-module and
let f be the nilpotent B-linear action of t. There is an exact sequence
of P-modules

    0 -> P tensor_B N --(t-f)--> P tensor_B N -> M -> 0.       (3)

The map is injective by its monic leading coefficient. Derived adjunction
identifies Ext_P(P tensor N,M) with Ext_B(N,N). The endomorphism induced
by t-f is the commutator ad_f of target and source actions. Thus (3)
gives an exact sequence

    Ext_B^(n-1)(N,N) --ad_f--> Ext_B^(n-1)(N,N)
      -> Ext_P^n(M,M) -> Ext_B^n(N,N) --ad_f--> Ext_B^n(N,N).

The left and right actions of f commute and are nilpotent, so ad_f is
nilpotent in every degree. If M is self-orthogonal over R, the
change-of-rings spectral sequence for the regular element p gives
Ext_P^n(M,M)=0 for n>=2: its E2 page has only the two rows q=0,1 and,
by the assumed vanishing, only the column of degree zero remains.
Consequently ad_f is surjective on every positive Ext_B group. A
surjective nilpotent endomorphism forces the group to be zero.

The coefficient-of-t^(d-1) functional makes R Frobenius over B, so
regular-target vanishing also descends by (2). If B satisfies ARC, N is
B-free. For this free N, set A(t)=t*I-f and let Q(t) be the polynomial
matrix defined by

    (t*I-f)*Q(t)=Q(t)*(t*I-f)=p(t)*I,

obtained by dividing p(t)*I-p(f) by t*I-f. Both A and Q are injective
over P. Reduction modulo p gives an exact two-periodic R-free resolution
of M. Indeed Av=pw=AQw implies v=Qw over P, and the other kernel/image
identity follows similarly. Hence Omega_R^2 M is isomorphic to M.
Ext_R^2(M,M)=0 splits the corresponding length-two extension and makes
M projective. This proves ascent of ARC.

For descent, induce a putative B witness N to R tensor_B N. Since R is
B-free of rank d, adjunction identifies each self-Ext and regular-target
Ext with d copies of the corresponding B group. Projectivity of the
induced module would imply projectivity of N by restriction and direct
summands. Thus a B witness induces an R witness.

Iterating the argument closes towers of these commuting-operator steps.
More generally, a finite Artinian relative complete-intersection ring
`B[[t1,...,te]]/(f1,...,fe)` has ARC iff B when the f_i form a regular
sequence. This broader equivalence is a literature consequence of
regular-element invariance for complete local rings: compare the regular
sequences (f_i) and (t_i) in the same complete ring.

Exact source: Shinya Kumashiro, *The Auslander--Reiten conjecture for certain
non-Gorenstein Cohen--Macaulay rings*, arXiv:1906.02669v3, Proposition 2.1,
source `references/items/arxiv/1906.02669v3/source/arxiv-source.tex`, lines
497--506. It states equivalence under a regular-element quotient when the
ambient local ring is complete, and attributes the ingredients to
Christensen--Takahashi and Huneke--Leuschke. No novelty claim is made for
the monogenic or relative-CI ARC equivalence.

## 3. A genuine nonfree coefficient input remains available

For any finite free Frobenius extension B->R, equation (2) holds without
assuming M B-free or reflexive. Moreover the adjunction identifies the
R dual with the B dual, including its induced R action and evaluation
map. Applying it again gives the double-dual comparison. Therefore a
finite R-module is totally reflexive over R iff its restriction is
totally reflexive over B. Modules with only one-sided regular-target
vanishing need not be totally reflexive, and this distinction persists.

An explicit coefficient input outside the closed radical-square-zero
case is the Jorgensen--Sega algebra over k=F_2(alpha), where alpha is
transcendental and therefore has infinite multiplicative order,

    B=k[v,x,y,z]/(v^2,z^2,xy,vx+alpha*xz,vy+yz,vx+y^2,vy-x^2).

It has dimension eight, Hilbert function (1,4,3), and type three. Let

    L=coker [[v,y],[alpha*x,z]],

using the source's column-matrix convention. This is Tr(M1) in that
paper. It is nonreflexive and satisfies Ext_B^i(L,B)=0 for every i>0;
its dual has nonzero regular-target Ext in every positive degree.
These are checked source statements, not newly inferred from a finite
calculation. The source locators are arXiv:math-0410257v2, lines 297--320
for B, 426--445 for the transpose differentials, and 483--544 for L and
the all-degree theorem.

Extend the known GF(2) canonical cover to k, call the resulting
58-dimensional algebra G, and form R=G tensor_k B.
It is Frobenius over B and has type three and dimension 464. Equivalently,
it is a canonical-factor extension of S29 tensor B by D(S29) tensor B,
whose kernel is proper semidualizing. Every R action on a finite direct
sum of L, or on a finite iterated B-module extension of such sums, has
automatic regular-target vanishing. Direct sums of L are nonfree;
for an iterated extension, nonfreeness must be checked separately.
Whenever the underlying B-module is nonfree, the resulting R-module is
nonprojective, since R-projectivity would force B-projectivity.
A nonreflexive input remains outside the totally reflexive subcategory
after giving it an R action.

This is a next input, not a counterexample. Trivial G action and induction
from B do not solve the self-Ext condition; the latter simply tensors the
existing self-Ext groups. A useful action must involve a non-complete-
intersection algebra and at least two genuinely interacting commuting
operators. The one-operator construction above cannot accomplish this.
No action with all positive self-Ext zero has been found.

There is a precise all-degree test for a proposed action
theta:G->End_B(N). Choose an R-free resolution P of N, which is also a
B-projective resolution. Apply the G Hochschild bar construction to the
complex Hom_B(P,N), with its source and target G actions. The resulting
first-quadrant double complex gives

    HH^p(G,Ext_B^q(N,N)) => Ext_R^(p+q)(N,N).                (4)

To see the other filtration, for each P_i the higher Hochschild groups
of Hom_B(P_i,N) vanish: P_i is induced and free as a G module, and the
bar adjunction identifies these groups with its positive G Ext. The
degree-zero row is Hom_R(P,N), proving the abutment in (4). In particular
HH^1(G,End_B(N)) injects into Ext_R^1(N,N). The first worthwhile test of
a proposed theta is therefore vanishing of this relative first-extension
space, before attempting all higher transgressions in (4).

This explicitly separates the solved regular-target comparison from the
unresolved cancellation problem. It supplies no automatic cancellation of
the coefficient self-Ext groups.

## Source and work record

The local catalog was searched before public discovery. The two sources
used above were already present. A focused web search confirmed relevant
primary-source locations; no source was fetched or modified. No new native algebra calculations or data files were produced. The regular-target vanishing of the nonreflexive input is a checked all-degree source theorem; the proposed action and self-Ext cancellation remain open.
