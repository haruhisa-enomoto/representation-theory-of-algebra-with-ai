# Higher-hereditary algebras throughout a d-silting mutation component

Date: 2026-09-11T16:19:56+09:00
Agent: /root; independent audit: /root/last_layer_audit
Status: proved/agent; Tomonaga's full conjecture remains open.

This proves the conjecture on the entire component of the d-silting
mutation graph containing the regular algebra. Edges are irreducible
left or right silting mutations whose endpoints remain d-silting.

Use right modules and H^i(X[s])=H^(i+s)(X). Let k be algebraically closed,
let d≥1, and let A be basic d-representation infinite. Write
F=ν^(-1)[d] and G=F^(-1)=ν[-d]. Thus F^nA is a module for n≥0.
Take an indecomposable projective P=P_i and let Q be the sum of the
other indecomposable projectives. Let f:P→Q_0 be a minimal left
add(Q)-approximation, C=cone(f), and T=C⊕Q.

Claim: If T is d-silting, then T is tilting and End_A(T) is
d-representation infinite. The same holds for any finite sequence of
irreducible left or right mutations all of whose intermediate objects
are d-silting. No assertion of connectivity is included.

The exact pre-existing target is Tomonaga, arXiv:2510.26206v2,
source lines 865–871; the previous thread locator is the note dated
2026-09-10-235938, with HI143–144. The source proves the left-mutation claim under
pd S_i<d, and its mutation criterion at 539–547 says that T is d-silting
iff Ext_A^d(S_i,Q)=0. The argument below includes both that case and
the missing case pd S_i=d.

## Uniform amplitude

For every finite A-module X and n≥0,

    F^nX ∈ D^[−d,0](A).                              (1)

Indeed a projective resolution of X has length at most d; applying F^n
to its finite projective filtration gives the bound because F^n of
every projective is a module. Thus for any bounded U∈D^≥1(A),

    F^nU ∈ D^≥(1−d)(A).                             (2)

This uses the cohomology filtration of U and (1), not t-exactness of F.
Also G sends modules into D^[0,d], by the length-d projective resolution
and the formula G=−⊗_A^L DA[−d].

## The simple recurrence

Put S=S_i. The d-silting criterion and Serre duality show that

    H^0(GS)e_j = D Ext_A^d(S,P_j)=0  for j≠i.

The quiver of A has no loops, since gl.dim A is finite. A module
supported only at i is consequently a sum of S, so H^0(GS)=S^r
for an integer r≥0. There is a triangle

    S^r → GS → U → S^r[1],   U=τ_≥1GS.             (3)

Apply F^n for n≥1. By (2), the last term before the connecting map
has no cohomology in degrees −d−1 or −d. Hence

    H^(−d)(F^nS)^r ≅ H^(−d)(F^(n−1)S).             (4)

If r>0, the right side is zero for n=1 because d≥1, and induction
gives the vanishing of every H^(−d)(F^nS). If r=0, the left side
is zero for every n≥1, so (4) gives the same conclusion directly:

    H^(−d)(F^nS)=0 for every n≥0.                   (5)

## Applying the recurrence to the mutation map

We have ker(νf)=S. To check this without conventions on quiver arrows,
apply Hom_A(−,A) to f. Its image contains every morphism P→P_j for
j≠i by the approximation property. It also contains rad End_A(P):
since A has no loops, every radical endomorphism of P factors through
the other projectives. The identity of P cannot belong to the image,
since that would make P a summand of Q_0. Thus the image is exactly
the radical, and the cokernel of

    Hom_A(Q_0,A) → Hom_A(P,A)

is the simple top of the left projective Hom_A(P,A). Duality identifies
ker(νf) with the corresponding right simple S.

Since νC is the cone of νf between injectives, let Z=coker(νf); its
ordinary cohomology gives a triangle

    S[1] → νC → Z → S[2].                          (6)

Apply F^(m+1), m≥0. We have F^(m+1)νC=F^mC[d], and (1) gives
F^(m+1)Z ∈ D^[−d,0]. The degree −d−1 cohomology of (6) therefore gives

    H^(−1)(F^mC) ≅ H^(−d)(F^(m+1)S)=0.           (7)

But F^mC is the cone of a map between the modules F^mP and F^mQ_0,
so it has cohomology only in degrees −1 and 0. Thus F^mC is a module
for every m≥0. This includes C=coker(f); in particular f is monic.
It follows that T and every F^mT are modules.

The silting module T has finite projective dimension and generates
per A, so it is a classical tilting module. Since it is d-silting,
T≥FT, hence T≥F^mT for every m≥0. Therefore

    RHom_A(T,F^mT)

has no positive cohomology; it has no negative cohomology because both
arguments are modules. Under the tilting equivalence, these are exactly
the inverse shifted Serre powers of the regular End_A(T)-module.
Its global dimension is at most d by d-siltingness. This proves
d-representation infiniteness of End_A(T).

The case r=0 is exactly pd S<d: a module of projective dimension d
has nonzero Ext^d(S,A), as seen from its minimal projective resolution.
This case is already covered by the source theorem, lines 853–863,
together with lines 549–558 identifying its order hypothesis. The
proof above includes both cases and gives the stronger assertion that
T itself and all F^mT are A-modules. The statement about arbitrary chains concerns tilting
complexes over the initial algebra; it does not assert they are modules.

## Right mutations and the whole mutation component

The opposite algebra of a d-representation-infinite algebra is again
d-representation infinite. One exact source is Herschend–Iyama–Oppermann,
*n-representation infinite algebras*, arXiv:1205.1272v1,
`source/arxiv-source.tex`, lines 456–473, Proposition
`prop.infinite_leftrightsymmetric`.

For completeness this also follows directly. For m≥1, Serre duality gives
an isomorphism of k-vector spaces

    H^r(G^m A) = D H^(d−r)(F^(m−1) A).

Thus G^m A has cohomology only in degree d. Vector-space duality exchanges
F on right modules over A^op with G on right modules over A, and
DA=νA=GA[d]. Hence

    D F_(A^op)^m(A^op) = G^m DA = G^(m+1)A[d]

is a module for every m≥0, proving the assertion.

Now put J=RHom_A(−,A): per A → per A^op, a contravariant equivalence.
It sends right mutations of A to left mutations of A^op and satisfies
JF=G_(A^op)J. For each i>0,

    Hom(T,FT[i])
      = Hom(G_(A^op)JT,JT[i])
      = Hom(JT,F_(A^op)JT[i]).

Also Hom(T,T[i])=Hom(JT,JT[i]). Thus J preserves d-siltingness.
Apply the left-mutation theorem to JT. It is tilting and its ordinary
endomorphism algebra is d-representation infinite. Since
End(JT)=End(T)^op, opposite closure proves the right-mutation result.

Inductively, suppose a current vertex M is tilting with d-representation
infinite endomorphism algebra B. The induced equivalence per A ≃ per B
sends M to B, commutes with Serre functors, preserves the d-silting
condition, and transports each irreducible mutation to the corresponding
mutation of B. The one-step result therefore applies at every edge.
This proves the theorem for the entire mutation component containing A.

## Remaining gap

The formal conjecture covers every d-silting object. The argument has
not shown that an arbitrary such object can be reached by a finite
chain of d-silting mutations. A counterexample, if one exists, must lie
outside the component containing A. More strongly, every component
containing even one tilting object with d-representation-infinite
endomorphism algebra consists entirely of such objects.

The present proof uses a single simple S with H^0(GS)=S^r. For a
simultaneous mutation at several summands, the analogous supported
module need not be semisimple or a positive sum of all the required
simples. The same recurrence therefore does not establish the general
multi-summand mutation case. Neither arbitrary mutation connectivity
nor a finite sequence avoiding non-d-silting vertices is asserted.

## Source precision, audit, and literature coverage

The target is Ryu Tomonaga, *On silting mutations preserving global
dimension*, [arXiv:2510.26206v2](https://arxiv.org/abs/2510.26206v2),
`source/On_silting_mutations_preserving_global_dimension.tex`.
Its formal conjecture is at lines 865–871, and its d-silting mutation
criterion is at 539–547. The source permits mutation at multiple
summands; the new argument above is deliberately restricted to
irreducible mutation. d-silting bounds the global dimension of the
**derived** endomorphism algebra, not merely its degree-zero algebra.
The target was already represented in the September 10
[higher-hereditary note](2026-09-10-235938-higher-hereditary-silting-persistence-and-shift-rigidity.md)
before the owner's fixed-pool restriction.

The no-loop input is the theorem for one-dimensional simples in
Kiyoshi Igusa, Shiping Liu and Charles Paquette, *A proof of the strong
no loop conjecture*, [arXiv:1103.5361v1](https://arxiv.org/abs/1103.5361v1),
`source/arxiv-source.tex`, lines 505–515, Theorem `main2`.
Every simple of the basic algebra A is one-dimensional because k is
algebraically closed. Its projective dimension is finite, so the
ordinary quiver has no loop. This justifies both the supported-module
assertion and the radical-factorization argument; the existence of
higher-degree self-extensions is compatible with this theorem.

/root supplied the left-mutation proof. /root/last_layer_audit checked
all its load-bearing steps, including the recurrence, positivity of r,
left/right module convention, kernel identification, cohomological shifts,
and transport, and supplied and checked the opposite/right-mutation
extension. /root checked that extension and the exact primary source
locators. The proof has passed this independent audit; it has not been
owner-checked, and publication novelty is unassessed.

A fresh forward-citation request was recorded by

    uv run python tools/reference_citations.py arxiv:2510.26206v2 --json

in
`data/homological-implications/tomonaga-fixed-pool-next-forward-citations.json`.
It exited with status 2: Semantic Scholar returned HTTP 429 and OpenAlex
failed to identify an exact-title target. No zero-citation conclusion
follows. The earlier same-day provider result and its three citing papers
remain available in
`data/homological-implications/tomonaga-existing-pool-forward-citations.json`;
those checked sources did not resolve the conjecture. Focused public
searches found no matching resolution, but the fresh provider coverage
is incomplete.

## Canonical implications

Claim 158 records the mutation-component theorem. The complete formal
conjecture remains open, so the renewed free goal is active and the
resolution counts do not change. Repeating finite mutation searches
inside the known component cannot refute it. No new mathematical thread,
manuscript, algebra computation, or computational counterexample was
created; the only new data output is the citation-query JSON named above.
