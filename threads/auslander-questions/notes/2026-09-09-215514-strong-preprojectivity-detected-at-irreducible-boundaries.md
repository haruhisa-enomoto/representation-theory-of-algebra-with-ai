# Strong preprojectivity detected at irreducible boundaries

Date: 2026-09-09T21:55:14+09:00
Agent: /root

Status: proved/agent for the factorization and criterion below. AUS-051
remains unresolved; this is a reduction, not a resolution or a claim of
publication novelty.

Let A be an Artin algebra. Work with finite left A-modules. Write P for
the indecomposables in the finite layers of the Auslander–Smalø
preprojective partition and P_∞ for its residual layer. Thus
“preprojective” refers to the partition, not just to translates of
projectives. Put t(M)=tr_{P_∞}(M).

For a preprojective module M, Auslander–Smalø's Theorem 9.1(i)–(ii)
identifies t(M) with the intersection of the finite-layer traces and
shows that t(M) belongs to add P_∞. In particular, an indecomposable
preprojective M is strongly preprojective precisely when t(M)⊆rad M.

## A factorization of the residual trace

**Proposition.** Let M be indecomposable and preprojective, and put
T=t(M). Decompose T=⊕_j X_j into indecomposables. For each X_j choose
a minimal left almost split map a_j:X_j→E_j, and take their direct sum
a:T→E. Decompose E=E_P⊕E_∞ according to the partition and write
a=(a_P,a_∞). The inclusion i:T→M has a factorization

    i = f_P a_P u,

where f_P:E_P→M is a homomorphism and u is an automorphism of T.
Every component of a_P from an X_j to an indecomposable summand Y of
E_P is an irreducible monomorphism X_j→Y.

**Proof.** The assertion is empty when T=0. Otherwise each X_j belongs
to P_∞. Its inclusion into M is not split: a splitting would make X_j
an indecomposable summand of the preprojective M. Consequently i
factors through a, say

    i = f_P a_P + f_∞ a_∞.

By the definition of trace, the image of f_∞ is contained in T. Thus
f_∞=i h for a map h:E_∞→T, giving

    i(1_T − h a_∞) = f_P a_P.

The map a_∞ belongs to the categorical radical. Indeed its matrix
entries are components of left almost split maps from indecomposables.
Since this radical is an ideal, h a_∞ belongs to rad End_A(T), the
Jacobson radical of the finite-module endomorphism ring. Hence
1_T−h a_∞ is invertible. Taking u to be its inverse proves the
factorization.

Each indicated component of a_P is irreducible by minimal left almost
splitness. An irreducible map between finite indecomposable modules is
monic or epic. It cannot be epic here: an epimorphism X_j→Y with
X_j∈P_∞ would give t(Y)=Y, contradicting preprojectivity of Y.
Therefore it is monic. ∎

This uses the same left almost split factorization mechanism as
Auslander–Smalø's Proposition 5.9 and Coelho's Theorem 3.2(a)⇒(b).
The radical-endomorphism inversion keeps the whole trace inclusion,
rather than only detecting a predecessor outside P.

## A single irreducible witness

**Corollary.** The following conditions on A are equivalent:

1. Every preprojective module is strongly preprojective.
2. Every irreducible map X→Y with X∈P_∞ and Y∈P has image contained
   in rad Y.

If a particular indecomposable preprojective M is not strongly
preprojective, a map violating condition 2 can be chosen with X an
indecomposable summand of t(M) and Y a summand of the middle term of
the almost split sequence starting at X. In particular, length X≤length M.

**Proof.** Condition 1 implies condition 2 because every map from P_∞
into Y has image in t(Y).

Conversely, suppose condition 2 holds. In the proposition, it gives
a_P(T)⊆rad E_P. Every A-module homomorphism carries the module
radical into the radical, so

    i(T) = f_P a_P u(T) ⊆ f_P(rad E_P) ⊆ rad M.

Thus M is strongly preprojective. The same argument, contrapositively
for a specified M, supplies a component of a_P whose image is not
contained in the radical of its target. Its source is one of the X_j.
Such an X_j cannot be injective: its inclusion into M would split.
Consequently its minimal left almost split map begins an almost split
sequence, as asserted. ∎

The sources and targets of a violating map are necessarily nonsimple X
and nonprojective Y. To see the first assertion, a simple submodule of
an indecomposable nonsimple Y is contained in rad Y: otherwise some
map Y→S to a simple module restricts to an isomorphism on that
submodule and splits its inclusion. For the second, every proper
submodule of an indecomposable projective is contained in its unique
maximal submodule. These are structural restrictions, not bounds on
the number of possible witnesses.

## What remains in AUS-051

AUS-051 assumes that there is no irreducible map from P to P_∞.
The corollary turns its conclusion into the assertion that every
irreducible map in the opposite direction has radical image. This is
an exact remaining question; the corollary has not proved it.

Under the AUS-051 hypothesis, a violating map X→Y would moreover
satisfy τY∈P_∞. Indeed Y is nonprojective, and the almost split
sequence ending at Y supplies an irreducible map τY→X. If τY
belonged to P, that would be a forbidden map to P_∞. Also
τ⁻¹X∈P: the sequence starting at X supplies Y→τ⁻¹X, so the same
hypothesis applies. Thus both adjacent meshes, as well as the image
of X→Y in top Y, matter in a prospective counterexample.

Coelho's component theorem does not close this gap. Its relevant
condition is that predecessors of preprojectives are preprojective;
this is equivalent to the component containing only preprojectives
and to zero residual trace there. AUS-051 permits incoming maps from
P_∞, and asks only for containment of the trace in the radical.
The 2015 paper's P-discreteness condition instead forbids arrows
descending between distinct finite partition layers. Neither
condition should be substituted for the stated hypothesis.

## Source checks

- M. Auslander and S. O. Smalø, *Preprojective modules over Artin
  algebras*, Journal of Algebra 66 (1980), 61–122: Proposition 5.9,
  printed pp. 95–96; Theorem 9.1(i)–(ii), printed p. 110; and the
  question after Theorem 10.8, printed p. 121. Local identity:
  [AUS-F066](../CORPUS.md#aus-f066). Theorem 9.1 was checked against
  the original PDF image, page 50, after consulting the existing
  derivative text.
- F. U. Coelho, *Components of Auslander-Reiten quivers with only
  preprojective modules*, Journal of Algebra 157 (1993), 472–488:
  Definition 1.1 and Theorem 1.2, printed p. 473; the factorization
  argument in Theorem 3.2, printed pp. 476–477. The local derivative
  is `references/derived/text/coelho-components-only-preprojective.ocr.txt`.
  Definition 1.1 and Theorem 1.2 were also checked against the original
  PDF image, page 2.
  These readings identify the method and the stronger component
  hypothesis; the proposition above has its own complete proof.
- F. U. Coelho and D. D. da Silva, *On the postprojective partitions
  and components of the Auslander-Reiten quivers*,
  [arXiv:1505.03549v1](https://arxiv.org/abs/1505.03549v1): local TeX
  `references/items/arxiv/1505.03549v1/source/arxiv-source.tex`, lines
  175–186 for traces, 375–404 for P-discreteness, and 465–468 for the
  stronger component condition. No current-openness or exhaustive
  citation-coverage claim is made.

The two Coelho Benson originals were prepared through the repository
helper and entered in the reference catalog; neither original was
modified. No numerical computation or `data/` output supports this
analytic result.

## Canonical implications

Add the boundary criterion to the Auslander claim catalog and link it
from AUS-051. The union campaign remains active and unresolved, with
the entire parallel classical pool excluded. Its current structural
route studies AUS-051 after the derived-class mutation route reached
diminishing returns. This checkpoint adds no numbered allocation or
resolution.
