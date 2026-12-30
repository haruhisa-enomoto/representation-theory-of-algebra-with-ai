# Tensoring with torsionless modules

Date: 2026-09-07T21:40:14+09:00
Agent: codex

Status: proved/agent. The tensor-additivity target remains open; the result
below proves its zero-level second-factor case and a stronger modulewise
sub-derived bound. No numerical computation or publication-novelty claim.

## Target and scope

Ruoyu Guo, *Symmetry of Derived Delooping Level*, Algebras and Representation
Theory 28 (2025), 1125–1137, [arXiv:2406.00253v2](https://arxiv.org/abs/2406.00253v2),
asks in the final Question, part (2), whether the finite-global-dimension
condition in his tensor theorem can be replaced by equality of opposite
Findim with ordinary or derived delooping level. The exact source is
`references/items/arxiv/2406.00253v2/source/Submission_v3.tex`, lines 590–596;
the preceding corollaries are at lines 561–582.

The thirty-third union allocation selects the following proposed extension:
for nonzero split finite-dimensional k-algebras A,B, suppose

    q-dell A = Findim A^op = m < infinity for every q>=1,
    ddell B = Findim B^op = n < infinity.

Must ddell(A tensor_k B)=Findim((A tensor_k B)^op)=m+n?
This preserves the first factor's published hypothesis and enlarges the
second factor as proposed by Guo. The unrestricted equality of derived
delooping levels under tensor products is a stronger question.

We prove the selected assertion when n=0, while weakening the first-factor
hypothesis to sub-ddell A=Findim A^op. Positive n remains unresolved here.
The source's part (3), concerning an infinitely deloopable module factor,
was already answered in Claim 71; it is not allocated again.

## Module theorem

All modules in the delooping arguments are finite right modules. Let A,B
be finite-dimensional algebras over any field k. A module is torsionless
if it embeds into a finite projective module. Write sdd(X)=sub-ddell X.
For ordinary degree one the source definition is

    sdd(X) = inf { dell(Y) : X embeds into Y }.

The independently proved comparison, imported in Claim 41, is
ddell X<=sdd X. It has full Artin scope; this note uses its field case.

**Theorem.** If N is a torsionless right B-module, then for every finite
right A-module M,

    ddell_(A tensor B)(M tensor N)
      <= sdd_(A tensor B)(M tensor N) <= sdd_A M <= dell_A M.

**Proof.** Choose an embedding N→Q with Q finite projective over B.
For any embedding M→Y, tensoring these embeddings over k gives
M tensor N→Y tensor Q. The exact functor - tensor Q preserves projectives
and sends any projective resolution over A to a projective resolution over
A tensor B. Schanuel's lemma identifies its syzygies with the corresponding
minimal syzygies up to projectives. It also preserves split retractions.
Consequently

    dell_(A tensor B)(Y tensor Q) <= dell_A Y.

The definition of sdd gives the desired upper bound by taking its infimum
over Y. The outer inequalities are the ordinary comparison and the identity
embedding. Infinite values require no additional argument. QED.

Only a single projective embedding of N is used. Thus at ordinary degree
one the infinite-delooping hypothesis of Claim 71 can be weakened to
torsionlessness. Its all-positive-degree assertion remains distinct:
the inequality q-ddell<=q-sub-ddell is false in general for q>1, so the
present argument does not extend that part of Claim 71.

For clarity, the ordinary comparison used here can be checked without any
extension-closure assertion about derived delooping. If X→Y and dell Y=a>0,
put Z=Y/X. Double rotation gives an exact sequence

    0 → Omega Y direct-sum P → Omega Z direct-sum Q → X → 0

with P,Q projective. The middle term is torsionless, and
2-dell(Omega Y)<=a-1. This is a derived certificate of value a. If a=0,
both Y and its submodule X are torsionless. This verifies precisely the
comparison needed above.

## Preservation at algebra level

**Theorem.** Let A,B be nonzero split finite-dimensional k-algebras and
suppose ddell B=0. Then

    sdd(A tensor B) = sdd A,
    ddell A <= ddell(A tensor B) <= sdd A.

**Proof.** The condition ddell B=0 means that each simple right B-module
is torsionless: a value-zero derived certificate has length zero and says
exactly dell S=0. Take basic Morita representatives. Exact Morita
equivalences preserve all the defining certificates, and the tensor
products of the equivalence bimodules give the corresponding equivalence
of tensor-product algebras. We may therefore assume both algebras basic.

Their simples have dimension one, and the simples of A tensor B are
precisely S tensor T for simple S over A and simple T over B. The module
theorem supplies the upper bounds after taking suprema over S,T.

For the lower bounds, restriction from A tensor B to A is exact and
preserves finite projectives, since A tensor B is finite free as an
A-module. By Schanuel's lemma it preserves syzygy certificates up to
projectives, so it cannot increase either dell or ddell. Restricting an
embedding into a module of bounded dell similarly cannot increase sdd.
Moreover, the restriction of S tensor T is exactly S because dim_k T=1.
Thus each simple S has its invariants bounded by those of S tensor T.
Taking suprema proves the two lower bounds. QED.

This proof does not assume that the numerical ddell of an arbitrary direct
summand is bounded by that of its ambient module. Basic reduction and the
one-dimensional simples avoid that unnecessary assertion.

**Corollary.** If, in addition, sdd A=Findim A^op=m<infinity, then

    ddell(A tensor B) = sdd(A tensor B)
      = Findim((A tensor B)^op) = m.

Indeed, the standard comparison gives ddell A=m. The previous theorem
then gives ddell(A tensor B)=sdd(A tensor B)=m. To check the opposite big
finitistic dimension, any arbitrary left A-module X of finite projective
dimension has X tensor B of the same projective dimension over A tensor B.
Tensor its finite projective resolution for the upper bound; restriction
to A, which gives a nonzero finite direct sum of X, gives the lower bound.
Thus Findim((A tensor B)^op)>=Findim A^op. The reverse bound follows from
Findim<=ddell. This argument retains arbitrary-module Findim scope.

The selected tensor-additivity question follows when n=0, since its stronger
first-factor hypothesis already forces sdd A=Findim A^op=m.

Every split local algebra B satisfies ddell B=0: its unique simple embeds
in the nonzero socle of the regular module. In particular, for every split
algebra A of finite global dimension d and every split local algebra B,

    ddell(A tensor B) = sdd(A tensor B)
      = Findim((A tensor B)^op) = d.

Here Findim A^op=sdd A=d follows from the standard inequalities and
dell A<=gldim A. No self-injectivity or finite-global-dimension condition
is imposed on B. When B is nonsemisimple local the tensor product has
infinite global dimension, so the conclusion is not a finite-global-
dimension computation in disguise.

## Another bound and the remaining obstruction

A direct tensoring of certificates also yields the following useful bound.
For finite right modules M over A and N over B with pd_B N=n<infinity,

    q-ddell_(A tensor B)(M tensor N)
      <= (n+q)-ddell_A M + n,       q>=1.

If a=(n+q)-ddell M is finite, choose a certificate with terms C_i and
(i+n+q)-dell C_i<=a-i, of length at most a. Tensor it with a projective
resolution Q_j of N of length n. In total degree i+j every term is
C_i tensor Q_j. Tensoring with Q_j preserves projectives and delooping
certificates, and

    (i+j+q)-dell(C_i tensor Q_j) <= a-i <= a+n-i-j.

The augmented total complex is exact over k. Its length is at most a+n,
and these are exactly the conditions for a derived certificate of value
a+n. This proves the bound.

This argument uses projectivity of Q_j. Replacing the second resolution
by an arbitrary derived-delooping certificate yields tensor terms for
which Claim 71 supplies derived bounds, whereas the definition requires
ordinary delooping bounds. Certificates for separate terms cannot simply
be spliced without compatible lifts of the differentials. No such
construction or numerical bound is established here.

Also, Claim 70's gap-one algebra has ddell B=2 and Findim B^op=1. It fails
the second-factor premise of the selected question. Its tensor powers
cannot refute that question merely by exhibiting or suggesting a gap.
General tensor additivity and unbounded ddell–Findim gaps remain open.

## Literature and verification

The local source catalog, owning claims, and prior tensor note were checked
before this attack. Public arXiv histories checked on this date still end
at Guo v2 and Guo–Igusa v2. The latter's source `GIrevise3.tex`, lines
567–615 and 731–748, supplies the invariant definitions. The ordinary
comparison is [paper-conjecture-resolutions:9](../../paper-conjecture-resolutions/CLAIMS.md#9-derived-delooping-is-bounded-by-sub-derived-delooping),
whose [proof](../../paper-conjecture-resolutions/notes/2026-08-13-042003-derived-versus-sub-derived-delooping.md)
was reread and audited above.

The current forward-citation command was

    uv run python tools/reference_citations.py arxiv:2406.00253v2 --json > data/homological-implications/torsionless-tensor/guo-citations.json

OpenAlex completed its single record, Guo's *Homological invariants of
left and right serial quiver algebras*, already screened in the preceding
tensor note. Semantic Scholar returned HTTP 429, so the combined audit is
incomplete. Focused public searches did not locate an exact matching result.
The tensor-additivity remark in Barrios–Lanzilotta–Mata, *Delooping levels*,
arXiv:2410.16422v1, source line 962, concerns ordinary delooping; it does
not supply the derived assertion selected here and is not used as evidence.

The authoring-agent check covered actual projective embeddings, stabilization,
the ordinary-degree restriction, basic Morita reduction, the classification
of tensor-product simples in split scope, and arbitrary-module Findim.
There was no independent-agent or owner proof audit and no algebra computation.

## Canonical implications

Add Claim 73 and retain Claim 71, whose positive-degree scope is independent.
Allocation 33 is partial, with its positive-level second-factor case open.
The union remains at 26 resolutions: fourteen positive and twelve negative.
The separate Happel–Unger correction to AUS-027 adds no allocation.
