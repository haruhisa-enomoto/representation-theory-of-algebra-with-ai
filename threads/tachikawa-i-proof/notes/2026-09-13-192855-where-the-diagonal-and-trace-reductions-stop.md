# Where the diagonal and trace reductions stop

Date: 2026-09-13T19:28:55+09:00
Agent: /root
Status: proved/agent deductions from the cited approximation identities;
universal Tachikawa I remains open

Let A be finite-dimensional over an arbitrary field k and D=Hom_k(-,k).
Modules are finite left modules unless a side is specified. This note
closes the attempted deduction of tensor-injectivity from the extra
bimodule Ext vanishing in [the diagonal comparison](2026-09-13-191531-diagonal-approximations-and-the-canonical-tor-kernel.md).
It records an obstruction to that deduction, not a counterexample to
the full hypotheses and not an additional resolution claim.

## 1. The precise cancellation under the full hypothesis

Assume Ext_A^{>0}(DA,A)=0. Choose a left projective approximation
g:DA->Q, put K=ker g and U=coker g, and form the complex

    T=[DA -> Q], in degrees -1,0.

The approximation property and the full Ext hypothesis imply

    Hom_D^b(A)(T,A[n])=0 for every n>0.

Indeed the triangle DA->Q->T->DA[1] gives the assertion in degree one
by surjectivity of Hom(Q,A)->Hom(DA,A), and in higher degrees by
Ext_A^{>0}(DA,A)=0.

The cohomology truncation triangle is

    K[1] -> T -> U -> K[2].                           (1)

Applying derived Hom into A gives

    Ext_A^1(U,A)=0,
    Ext_A^{p+2}(U,A) = Ext_A^p(K,A)  for all p>=0.     (2)

For p=0, the right side means Hom_A(K,A). The isomorphisms are the
connecting maps induced by the two-extension

    xi=[0 -> K -> DA -> Q -> U -> 0] in Ext_A^2(U,K).

Thus they are actual transgressions: for p=0, a map phi:K->A is sent
to the pushout phi_*xi. They are not separate vanishing assertions.
This is precisely the mechanism already proved in
[homological-implications:96](../../homological-implications/notes/2026-09-09-203857-evaluation-kernels-and-projective-approximation.md),
now applied to the complex occurring in the diagonal route.

In particular, if B=A tensor_k A^op and f:A->P is a monic left
add(B)-approximation, then Q=P tensor_A DA and

    T = C tensor_A^L DA,       C=coker f,
    K = Tor_1^A(C,DA),         U=C tensor_A DA.

The identity

    RHom_B(C,B)=RHom_A(T,A)

does not identify Ext_B(C,B) with Ext_A(U,A). The former vanishes in
positive degrees, whereas (2) describes how the latter compensates for
the Tor kernel. Discarding K[1] in (1) would discard exactly the term
that has to be eliminated. If Hom_A(K,A) is nonzero, then (2) even
forces xi to be nonzero, so (1) cannot be replaced by a split triangle.
No hypothetical algebra satisfying the full assumptions and K!=0
has been constructed here.

## 2. For a local algebra, the first diagonal embedding is already decisive

Let tau_L be the trace of the left module DA in A. By claim 1, every
left add(B)-approximation f:A->P has kernel

    J={a in A : a tau_L=0}.

If A is local and not self-injective, then tau_L is a proper ideal and
therefore tau_L is contained in rad A. To justify properness, if
tau_L=A then finitely many maps DA->A combine to a surjection
(DA)^r->A. This splits because its target is projective, and makes A
injective as a summand of an injective module.

The nonzero right socle of A annihilates rad A on the right. Hence

    soc(A_A) is contained in J, and J!=0.              (3)

Every map A->a finite B-projective factors through f. Consequently a
non-self-injective local A has no embedding of its regular bimodule
in any finite B-projective. Conversely self-injectivity gives
tau_L=A and thus J=0. We have proved, without any Ext hypothesis,

    A local:  A embeds in a finite A^e-projective
              if and only if A is self-injective.     (4)

Thus a hypothetical local counterexample to Tachikawa I necessarily
belongs to the nonmonic branch of claim 1. Working only with a monic
diagonal approximation cannot address that branch. Proving monicity
from the full hypothesis would itself settle the local case; monicity
is not a harmless preparatory assumption.

This is an elementary consequence of the trace-kernel formula, not a
claim of novelty over the dominant-dimension interpretation in
Cruz--Marczinzik, arXiv:2508.18398v2, already cited in the comparison
note. No new catalog entry is needed for these route-specific
consequences of existing claims.

## 3. What the commutative trace sources do and do not supply

The catalog was checked first. The following versioned sources were
then fetched with tools/fetch_arxiv.py --source-only:

- Hailong Dao, Toshinori Kobayashi and Ryo Takahashi, *Trace of canonical
  modules, annihilator of Ext, and classes of rings close to being
  Gorenstein*, [arXiv:2005.02263v2](https://arxiv.org/abs/2005.02263v2).
  Local source: references/items/arxiv/2005.02263v2/source/arxiv-source.tex.
  Lines 794-819 give the type-two canonical-module/transpose comparison.
  Its explicit hypotheses include generic Gorensteinness, and its proof
  uses a canonical ideal containing a regular element.
- Justin Lyle and Sarasij Maitra, *Annihilators of (co)homology and their
  influence on the trace Ideal*,
  [arXiv:2409.04686v1](https://arxiv.org/abs/2409.04686v1).
  Local source: references/items/arxiv/2409.04686v1/source/ngpaper.tex.
  Lines 562-603 give trace calculations for positive-grade ideals;
  lines 656-703 give dual free-summand criteria using depth and a
  deeply faithful dual. Those extra hypotheses have not been obtained
  for DA in the present setting.

These are source-scope checks, not certifications of all the papers'
results. In a commutative Artinian local ring, generic Gorensteinness
already means that the ring is Gorenstein, since its unique prime is
its maximal ideal and localization there changes nothing. More
generally, embedding DA into a projective module would itself solve
the target by splitting. The cited canonical-ideal embedding cannot
be silently supplied in the finite-dimensional problem.

The existing derivative of Auslander--Green, *Trace quotient modules*,
Illinois Journal of Mathematics 32 (1988), 534-556, was also consulted
for its opening definitions and construction results. Those portions
concern quotients of modules by traces, not an Ext-transport theorem
for the algebra quotient A/tau. No such transport theorem was
established in this investigation.

## Remaining obstruction

The full hypothesis controls derived Hom of T, but (2) shows why this
alone does not control its negative cohomology K. The monic diagonal
branch additionally excludes every non-self-injective local algebra
before the hypothesis is used. A continuation must prove the missing
embedding or control the nonmonic trace kernel directly; it cannot
assume monicity, ordinary-tensor exactness, or Ext descent to A/tau.
This stratum does not move the universal conjecture closer to a proof
by a new vanishing theorem. It makes those proposed reductions precise.

No computation data files or algebra-engine runs were produced.
