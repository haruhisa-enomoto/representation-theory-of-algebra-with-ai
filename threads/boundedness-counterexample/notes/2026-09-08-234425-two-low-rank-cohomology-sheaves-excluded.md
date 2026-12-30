# Two-cohomology objects: rank-two duality obstruction

Date: 2026-09-08T23:44:25+09:00
Agent: /root/phantom_presilting; trace-translation proof independently proposed and audited with /root
Status: proved/agent, independently audited by /root; no global Boundedness resolution.

## Exact result

Let X be a smooth projective surface over an algebraically closed field of
characteristic zero. There is no nonzero presilting object P of class zero
whose only nonzero cohomology sheaves are two torsion-free sheaves of rank
at most two.

The field restriction is only used below in an elementary proof that a
rigid torsion-free sheaf is locally free. The vector-bundle argument itself
works over any field. The two cohomology sheaves may initially occupy
arbitrary distinct degrees a<b. If their parities agree, class zero is
already impossible by positivity of the two Hilbert polynomials. If
their parities differ, their classes are equal. When b-a>1 the object
splits by Ext^{>2}=0. Presilting then forces Ext^q(A,B)=0 for q>=0,
by taking self-Hom degree b-a+q>0, and the same Euler contradiction
below applies.

In particular this excludes every two-cohomology phantom candidate with
torsion-free rank-one or rank-two cohomology, including all direct sums of
two line bundles and all unstable rank-two vector bundles obtained by
mutation or otherwise.

## Rank-two vector bundles with the same determinant

First suppose H^{-1}(P)=A and H^0(P)=B are vector bundles of rank two.
Class zero gives [A]=[B], in particular det A is isomorphic to det B.
The natural rank-two wedge pairing gives

    A^vee ~= A tensor (det A)^-1,
    B^vee ~= B tensor (det B)^-1.

Consequently

    A^vee tensor B ~= B^vee tensor A.

Their cohomology yields vector-space isomorphisms

    Ext_X^q(A,B) ~= Ext_X^q(B,A), for every q.

The highest edge of the surface hyper-Ext spectral sequence identifies

    Hom(P,P[3]) ~= Ext_X^2(A,B).

Presilting therefore forces Ext^2(A,B)=0 and hence Ext^2(B,A)=0. The
Postnikov class k in Ext^2(B,A) is zero, so P splits as A[1] direct-sum B.

If this split object were presilting, then Ext^{>0}(A,A)=0 and

    Ext^q(A,B)=Hom(A[1],B[q+1])=0 for all q>=0.

Thus chi(A,B)=0, whereas [A]=[B] gives

    chi(A,B)=chi(A,A)=dim End(A)>0,

a contradiction. In the phantom setting one can instead note that its
closure under direct summands would put the nonzero sheaf B in the
phantom, which is already impossible.

For rank one, equality of K_0 classes implies that A and B are the same
line bundle. The same argument applies directly. For a common rank at
most two, equality of ranks follows automatically from [A]=[B].

## The proposed split rank-two numerical family

For A=O(M) direct-sum O(M+D) and
B=O(M+L) direct-sum O(M+D-L), the determinants agree automatically.
The second-Chern-character equality is L^2=D.L. None of these choices
can produce a nonzero class-zero presilting object by an adjacent
second-extension class, regardless of the divisor values or the ranks
of the individual Yoneda maps.

Concretely the four line-bundle differences between A and B occur as
the two opposite pairs L,-L and D-L,L-D. Reversing A,B gives the same
multiset, so the vanishing of Ext^2(A,B) forces the entire space in
which the connecting class would lie to be zero. This verifies the
rank-two argument directly in the proposed line-bundle notation.

## A common self-duality extension

The same proof works in any rank when there is one line bundle N with

    A^vee ~= A tensor N,  B^vee ~= B tensor N.

Indeed their two tensor-Hom bundles are then isomorphic. This statement
does not assert that general higher-rank equal-class bundles admit such
a common self-duality.

## Rigid torsion-free sheaves are locally free: a characteristic-zero proof

Let F be torsion-free on a smooth projective surface and suppose it is
not locally free. Its double dual E=F^{vee vee} is a vector bundle and
Q=E/F is a nonzero finite-length sheaf. Choose a point p in its support,
with length l=length(Q_p)>0, and work in the completed smooth local ring
k[[x,y]]. Trivialize E there. The quotient Q_p is a finite-dimensional
k-vector space with commuting nilpotent coordinate operators X,Y,
together with r generators specifying the surjection k[[x,y]]^r -> Q_p.

Put D=k[t]/(t^2). Keep the same D-free vector space Q_p tensor D and
the same generating vectors, but let x act by X+tI and y by Y. The
operators commute and are nilpotent, so this defines a finite quotient

    E_D -> Q_D

near p. It is surjective by Nakayama over D. Keep the quotient unchanged
at all other support points. Since the new operators are nilpotent of
bounded order, Q_D and the quotient map factor through a finite
infinitesimal neighborhood of p. They descend from the completion to
that neighborhood and extend by zero to X_D. Hence this is an honest
global quotient of E_D, not merely a formal object.

Both E_D and Q_D are D-flat; therefore the kernel F_D is D-flat and is
a first-order deformation of F.

We check that an isomorphism of kernel deformations would induce an
isomorphism of quotient deformations. Write R=D[[x,y]]. The commuting
matrices

    U=xI-X-tI,  V=yI-Y

give the matrix Koszul resolution

    0 -> R^l --(-V,U)--> R^{2l} --(U,V)--> R^l -> Q_D -> 0.

To check exactness, U is injective by formal monic division and its
cokernel is D[[y]]^l; V acts injectively on that cokernel by the same
argument. Nilpotence of X+tI and Y makes the formal division legitimate.
The transpose operators satisfy the same statement, so dualizing this
resolution shows

    Hom_R(Q_D,R)=Ext_R^1(Q_D,R)=0.

Consequently dualizing 0->F_D->E_D->Q_D->0 identifies F_D^vee with
E_D^vee, and taking a second dual identifies F_D^{vee vee}=E_D.
These identifications are natural, and hold globally as well. The
constant deformation has the same property.

If F_D were isomorphic to the constant deformation, taking double
duals would extend that isomorphism to E_D and induce an isomorphism

    Q_D ~= Q tensor D.

On the selected local summand, trace(x) for the translated quotient is
trace(X)+l*t, while for the constant quotient it is trace(X). These
cannot be equal in characteristic zero. Module isomorphisms preserve
this trace. Thus F_D is a nontrivial first-order deformation, proving

    F not locally free implies Ext_X^1(F,F) != 0.

The trace proof also works whenever the characteristic does not divide
the length of one chosen local quotient. No general positive-
characteristic extension is claimed from this argument alone.

## Applying local freeness to the phantom criterion

On a smooth surface the column p=1 of the hyper-Ext spectral sequence
survives. Therefore a presilting object has rigid individual cohomology
sheaves. If its two cohomology sheaves are torsion-free, the preceding
lemma makes both vector bundles. Their K_0 equality gives common rank
and determinant; ranks one and two are excluded above.

The remaining two-cohomology cases include positive-rank sheaves with
torsion subsheaves, pure torsion sheaves, and vector bundles of rank at
least three without common self-duality. Longer cohomology sequences
also remain open. This does not prove presilting absence in the whole
phantom or resolve Boundedness.

## Source check

The local-freeness statement is classical. A directly matching source
is Coskun--Huizenga, *Existence of semistable sheaves on Hirzebruch
surfaces*, arXiv:1907.06739, Proposition 6.4(1), which states the stronger
bound ext^1(F,F)>=ext^1(F^{vee vee},F^{vee vee})+2 length(F^{vee vee}/F)
for a torsion-free sheaf on a smooth surface, and explicitly concludes
that rigid sheaves are locally free. It cites Mukai and Gorodentsev.
The exact source is
`references/items/arxiv/1907.06739v2/source/HirzebruchExist.tex`,
lines 988--996, in particular the general-surface hypothesis at 991
and the inequality and local-freeness conclusion at 993. The paper's
complex-surface setting is stated at line 231. The source was fetched
and cataloged by `uv run python tools/fetch_arxiv.py 1907.06739v2 --source-only`.
The preceding v1 was also fetched before the version check completed;
both originals are preserved and the evidence locator uses v2. No PDF
was extracted or rendered. The elementary proof above independently
suffices for the characteristic-zero assertion used here.

## Canonical implications

Claim 79 excludes the stated low-rank torsion-free case of the
[surface criterion](2026-09-08-234425-surface-cohomology-and-postnikov-criterion.md).
Any remaining geometric witness must evade at least one of the two-sheaf,
torsion-free and rank-at-most-two hypotheses. The full classical goal stays
open. No computation was used.
