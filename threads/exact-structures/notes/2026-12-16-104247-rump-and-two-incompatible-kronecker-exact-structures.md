# Two exact structures with no common upper bound

Date: 2026-12-16T10:42:47+09:00
Agent: Codex /root
Status: proved/agent. Rump's unrestricted Corollaries 1 and 2 are refuted. No independent audit or owner check.

The owner reported hearing of an error and an AI-generated counterexample.
No construction accompanied that report. The example below was constructed
in this session. No priority claim is intended.

## Delete one Kronecker representation

Let k be any field. In the abelian category B of finite-dimensional
representations of the quiver with two arrows α, β from 1 to 2, write

    S = (k ⇉ 0),    T = (0 ⇉ k),    M(a,b) = (k ⇉ k) with maps a,b.
    X = M(1,0),     Y = M(0,1),     Z = M(1,1).

Let A be the full subcategory of objects **not isomorphic to Z**.
In particular Z ⊕ S belongs to A. Since End(Z) = k, Z is indecomposable
and A is additive. It is k-linear, Hom-finite and essentially small.

Every object of B is a retract of an object of A. Thus any pullback
in A remains a pullback in B. Indeed, a cone from an arbitrary object
U of B extends along a retraction V → U with V in A. Solve the universal
problem on V, then restrict along the section. Uniqueness follows by
precomposing both candidates with the retraction. The same argument
works for pushouts. In particular, an ambient pullback or pushout
isomorphic to Z cannot be replaced by some other object in A. The split
projection Z ⊕ S → S has no kernel in A, so A is not weakly idempotent
complete.

## Two Quillen exact structures

On B let E₁ consist of the short exact sequences split after retaining
only β, and E₂ those split after retaining only α. Each arrow restriction
is additive and computed vertexwise, so preserves kernels, cokernels,
pullbacks and pushouts. Thus these are exact structures. More explicitly,
the deflations are epimorphisms sent to retractions and the inflations
are monomorphisms sent to sections. These conditions survive composition
and the required base changes, and split sequences qualify.

A is extension-closed for each structure. A short exact sequence with
middle Z and two nonzero ends must have subobject T and quotient S up
to isomorphism, since T is the only nonzero proper subrepresentation.
It stays nonsplit on either arrow. If an end is zero the other end is Z.
Thus neither structure constructs Z from ends in A.

Consequently each restricts to an exact structure on A, denoted by the
same symbol. In the restriction argument the base changes are extensions
of the new ends, and the kernel of a composite of deflations is an
extension of the two kernels. Dually one uses the two cokernels. See also
[Bühler, Exact Categories](https://arxiv.org/abs/0811.1480v2),
`source/exact.tex` lines 3502–3509.

The sequences T → X → S and T → Y → S with the evident inclusion and
projection belong to E₁ and E₂ respectively. Any common upper bound must
contain their direct sum, its pullback along the diagonal S → S ⊕ S,
and the pushout of the resulting inflation along addition T ⊕ T → T.
The pullback gives

    T ⊕ T → (k ⇉ k² with arrows e₁,e₂) → S,

where e₁,e₂ are the standard basis columns. The pushout replaces the
two columns by their images under (1 1), giving exactly Z. This is
impossible by the retract argument. This computation uses only the
Quillen axioms and works also in characteristic two.

More generally, for each line L in k² other than k(1,1), retain a linear
combination of the arrows whose coefficient row has kernel L. The
resulting functor to representations of one arrow still preserves the
vertexwise operations above. Its split condition excludes the sequence
through Z, and admits every sequence through M(v) for v in L. Any two
distinct such lines supply v,w with v+w=(1,1), so the same calculation
rules out a common upper bound for each pair. On a small skeleton the
union of a nonempty chain of exact structures is exact, since each axiom
uses finitely many input conflations and all base changes from a member
remain available. Zorn's lemma therefore gives at least |k| distinct
maximal exact structures. In particular both greatestness and uniqueness
of a maximal element fail.

## The exact error on page 84

Wolfgang Rump, [On the maximal exact structure of an additive category](https://doi.org/10.4064/fm214-1-5),
Fund. Math. 214 (2011), 77–87. See Definition 2 on p. 81, Propositions
1–4 on pp. 82–84 and the two corollaries of Theorem 2 on p. 84.
Local derivative `references/derived/text/rump-maximal-exact-2011.txt`,
especially lines 421–434. The displayed diagrams and inference were
checked against the Benson original, PDF pages 4, 5, 7 and 8.

Write C for selection of cokernels and P for requiring every pullback to
exist and belong to the given class. Write W = PCA for the semi-stable
cokernels in A. For Rump's pullback (3)

    B' --b--> C'
    |         |
    e         f
    |         |
    v         v
    E  --h--> F

Q(D) selects f in D such that b in D implies h in D in every such square.
For a left exact structure D, Proposition 3 gives D = QD and hence
D = PQPCD. The next inclusion in Corollary 1,

    PQPCD ⊆ PQPCA,

is false. Enlarging D strengthens the antecedent's coverage as well
as enlarging the allowed conclusions. Here is a witness even with D the
deflations of a two-sided exact structure.

Let p_U : U → S denote projection for U=X,Y,Z in B. Take

    f = p_X ⊕ 1_S : X ⊕ S → S ⊕ S,
    h = p_Z ⊕ 1_S : Z ⊕ S → S ⊕ S.

Both are maps of A. The kernel of h is T, but pulling h back along the
first inclusion S → S ⊕ S would require Z. Hence h is outside W.

Form the displayed square with these f,h. Its upper left vertex is
(X ×_S Z) ⊕ S in A. On the first summand the two arrows are the columns
(1,1) and (0,1). The projection b to X ⊕ S is split after retaining
only α, using the section given by the identity at vertex 1 and the
column (1,1) at vertex 2 on the X component, together with 1_S.
Thus b is an E₂-deflation, in particular b belongs to W. Meanwhile f
is an E₁-deflation. Taking D to be the E₁-deflations gives

    f ∈ D = PQPCD,      f ∉ QW,      f ∉ PQW = PQPCA.

The last exclusion uses the identity pullback. This disproves the very
inclusion needed, beyond the formal issue with monotonicity. It also
rules out any left exact structure containing the two deflation classes.
Indeed fb = he would be a deflation and h has a kernel, so (Q) would
make h a deflation. Equivalently apply Proposition 3. Chain unions
again give distinct maximal left exact structures.

## What survives the audit

- Theorem 1 combines a specified left and right structure. In the
  composition argument on p. 80, the first pushout follows since a map
  from D agreeing on A with a map from B differs from its composite
  through d by a map factoring uniquely through p = cok q. The second
  pushout adds the identity on B to e. Dual (Q) applies because d has
  cokernel cb. The pullback argument on p. 81 uses dual (Q) with the
  cokernel of i already given. No comparison between Q on different
  classes occurs.
- Proposition 1 uses pasting and cancellation of pullback squares. For
  the composite hg, a map killing j in its diagram kills k, hence factors
  through g. The factor kills q since p is epic, hence factors through h.
  The same proof works after base change. Proposition 2 pastes the two
  tests defining Q, and tests a factorization c=hg first on the split
  projection from ker h ⊕ dom c to dom c. Proposition 3 uses the kernel
  transported across the square. Proposition 4 applies Proposition 2 to
  factorizations after base change, where the kernel still exists.
  These arguments concern one class at a time. Theorem 2 thus still
  constructs a left exact structure. The failure comes when comparing
  its output with other structures in Corollary 1. Corollary 2 depends
  on that comparison.
- Under weak idempotent completeness the maximum exists by the separate
  stable-sequence theorem of [Crivei](https://arxiv.org/abs/1106.1606v1),
  `source/arxiv-source.tex` lines 352–355. Rump's Corollaries 3–4 use
  Theorem 3 to bypass Q in that case. The counterexample here falls
  outside that hypothesis.
- [Rump's 2015 paper](https://doi.org/10.4064/fm228-1-7), pp. 87–89
  and Corollary 2, treats the distinction between stability and
  membership in the proposed maximum, taking the 2011 existence claim
  as input. The present obstruction is incompatibility of two genuine
  exact structures. No verdict on the full 2015 example is needed.

## Canonical implications

This corrects the n=1 conclusion of the
[September audit](../../enomoto-questions/notes/2026-09-12-213900-higher-exact-structure-proof-audit.md).
ENO-051 as quantified over n≥1 is negative. The separate n≥2 argument
in enomoto-questions:8 is unaffected. The n=1 classification for ENO-050
needs a restriction on the Serre subcategories, given in the companion
[completion argument](2026-12-16-104247-serre-classification-via-the-idempotent-completion.md).
