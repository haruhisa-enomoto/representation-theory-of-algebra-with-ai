# Projective framings and degenerations in Wang's question

Date: 2026-09-11T19:48:49+09:00
Agent: /root
Status: proved/agent; partial result and obstruction, not a resolution

## Target

The free-pivot campaign returns to the previously recorded allocation 48:
Qi Wang's critical-to-strict conjecture for one-point extensions. The
source is *On bricks of one-point extension algebras*,
[arXiv:2608.00395v1](https://arxiv.org/abs/2608.00395v1), locally
`references/items/arxiv/2608.00395v1/source/3._main-arxiv-v1.tex`.
The conjecture is at lines 1299–1301; the definitions are at lines
145–183 and 645. The original version and citation audit are in the
[allocation note](2026-09-11-084421-local-nakayama-one-point-extensions.md).

Over an algebraically closed field k, let Λ=B[E], with finite-dimensional
right modules. A mixed module is M=(N,W,η), where
η:W→Hom_B(E,N). For a mixed brick, η is injective and its image has
scalar stabilizer in End_B(N). Write

```text
l = dim W,    h = dim Hom_B(E,N),    r = dim End_B(N).
```

The pair is critical if r−1=l(h−l), and strict if r−1<l(h−l).
Wang asks whether brick-infiniteness forces a realized strict pair when
B is brick-finite and only finitely many indecomposable B-modules X
satisfy Hom_B(E,X)≠0. The latter condition is E-visible finiteness.

The result below assumes E projective. The campaign target retains the
full scope, including nonprojective E. Neither this restriction nor the
auxiliary obstruction below is a new pool target or a completed allocation.

## Proper degenerations force strict pairs

Suppose E is projective and a mixed brick has old part N. If there is a
B-module N' of the same dimension vector such that N is a proper
degeneration of N', then Λ has a realized strict pair with old part N'
and the same new-vertex dimension l. Here a proper degeneration means
that the orbit of N lies in the closure of the orbit of N', and N is
not isomorphic to N'. No E-visible-finiteness assumption is needed for
this assertion.

We may assume B basic, with fixed primitive idempotents e_i. Write
E=⊕_i(e_iB)^{a_i}. On the variety Rep_B(d) of modules with fixed
vertex spaces, the framing space is the fixed vector space

```text
Hom_k(k^l, ⊕_i (k^{d_i})^{a_i}).
```

Indeed Hom_B(e_iB,N)=Ne_i. Thus the variety of triples with these
dimensions is a product of Rep_B(d) with that affine framing space.
Its brick locus is open: endomorphisms are the kernel of a matrix whose
entries are regular functions of the module and framing coordinates,
and the minimum possible kernel dimension is one.

The triple M lies in the closure of the product of the orbit of N'
with the framing space. Its open brick neighbourhood therefore meets
that product. Choose a mixed brick M' in the intersection. Projectivity
gives h'=h, while a proper orbit degeneration gives r'<r. Admissibility
of M now yields

```text
r'−1 < r−1 ≤ l(h−l).
```

This is the required realized strict pair. In particular, in the absence
of strict pairs every old part of a mixed brick admits no proper
degeneration from another B-module of the same dimension vector.

## Consequences for summands of the old part

Continue to assume E projective and no realized strict pair. If X and Y
are two indecomposable summands occurring in the old part N of a mixed
brick, then

```text
Ext^1_B(X,Y)=Ext^1_B(Y,X)=0
```

when X and Y are nonisomorphic. If X occurs at least twice, then
Ext^1_B(X,X)=0 as well.

To prove this, a nonzero extension of Y by X has a nonsplit middle
term Z which degenerates to X⊕Y. This is obtained by multiplying the
off-diagonal extension cocycle by a parameter t: the nonzero fibers
are isomorphic to Z, and the zero fiber is X⊕Y. The degeneration is
proper. In fact, if Z were isomorphic to X⊕Y, applying Hom_B(Y,−)
to the extension and comparing dimensions would make the map to
End_B(Y) surjective; lifting the identity would split the extension.
Taking a direct sum with the remaining summands of N still gives a
proper degeneration. Properness after taking the direct sum follows
from Krull–Schmidt cancellation. The preceding result would then
produce a realized strict pair, a contradiction. The argument also
applies to two copies of one indecomposable.

Assume now E-visible finiteness, and list the visible indecomposables
as X_1,...,X_t. Every summand of an old part of a mixed brick is visible:
an invisible summand receives no framing and splits off from the triple.
Write N=⊕ X_i^{m_i}. We have proved

```text
m_i m_j>0, i≠j  ⇒  Ext^1_B(X_i,X_j)=0;
Ext^1_B(X_i,X_i)≠0  ⇒  m_i≤1.
```

Consequently

```text
dim Ext^1_B(N,N)
 = sum_{i: m_i=1} dim Ext^1_B(X_i,X_i)
 ≤ C := sum_{i=1}^t dim Ext^1_B(X_i,X_i).
```

The equality includes zero contributions from rigid summands.
Thus only rigid visible types can have unbounded multiplicities in a
hypothetical counterexample with projective E.

## Relative and ordinary self-extensions

For any mixed brick M=(N,W,η) with projective E, restriction to B fits
into an exact sequence

```text
0 → End_Λ(M)
  → End_B(N) ⊕ End_k(W)
  → Hom_k(W,Hom_B(E,N))
  → Ext^1_Λ(M,M)
  → Ext^1_B(N,N)
  → 0.
```

The middle map sends (f,g) to f_*η−ηg. One can verify the sequence
directly by extensions of triples. An extension that splits on the old
module and on W is specified by an off-diagonal framing, modulo changes
of these splittings; its classes are exactly the displayed cokernel.
Every old extension lifts to an extension of triples: the map
W⊗E→N lifts along the epimorphism from its middle term because W⊗E
is projective, and the new-vertex vector-space extension splits.
This also proves surjectivity of the final restriction map.

For a brick, the cokernel dimension is

```text
l h − r − l² + 1 = l(h−l)−r+1.
```

Thus a critical brick has Ext^1_Λ(M,M)≅Ext^1_B(N,N). In the absence
of strict pairs, the constant C above bounds ordinary self-extension
dimensions of all mixed bricks. This is a bound on self-extensions,
not on their dimensions or number.

## Critical does not imply rigid

The failure already occurs for B=k[t]/(t²), E=B. Present Λ by vertices
0,1, an arrow a:0→1, a loop t at 1, and relation t²=0. It has basis
e_0,e_1,a,t,at and dimension five. Let M have one-dimensional spaces
at both vertices, a=1 and t=0. It is a brick. Its old part is the
simple B-module S, and l=h=r=1, so the pair is critical.

Nevertheless Ext^1_Λ(M,M)=k. Explicitly, put k² at both vertices of Z,
let a be the identity and let t be the nonzero square-zero matrix J
with J(e_1)=e_2 and J(e_2)=0. The lines k e_2 give a submodule M,
and the quotient is M. The resulting self-extension is nonsplit:
its restriction to vertex 1 is the nonsplit B-extension with middle
term B. Its extension dimension is one by the exact sequence above
and the elementary calculation Ext^1_B(S,S)=k.

This example works in every characteristic. In particular critical
mixed bricks need not be τ-rigid, since τ-rigidity implies vanishing
of ordinary self-extensions. The finite-Grassmannian orbit argument
cannot be substituted into the theorem about almost all bricks being
τ-rigid. The example belongs to the already resolved local-Nakayama
family in Claim 25; it is not a counterexample to Wang's conjecture.

## Remaining gap and campaign handoff

For projective E, unbounded multiplicities remain possible only among
mutually Ext-orthogonal rigid visible types. This does not bound their
multiplicities or force a strict pair. Bounded self-extension dimensions
do not give the missing finiteness statement. For nonprojective E, the
product description of the framing variety fails: Hom_B(E,N) can change
dimension, so a framing at a special fiber need not lift along a
degeneration. Both gaps remain open.

The preceding screen of Auslander question AUS-012 supplied no new
resolution or allocation. Yin–Zhang's result in arXiv:1107.3865v1
assumes a hereditary base; it does not compute representation dimension
for T_2(Z/p^n Z) or for T_2(k[t]/(t^n)). No extension to mixed
characteristic has been proved here.

## Canonical implications

Record the projective-framing restriction as Claim 46 and identify
allocation 48 as the current attack. Preserve allocation 53's configuration
results and open status. The renewed free goal remains active and
unachieved, with all owner exclusions and free pivots unchanged. Counts
remain 56 allocations / 40 historical resolutions, or 55 / 39 excluding
disputed allocation 55. Correct the remaining stale current-completion
assertions in the ARS ledger and active record. No computation or data
artifact was produced for this proof.
