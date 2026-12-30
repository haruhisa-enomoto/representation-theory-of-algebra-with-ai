# One more object over a finite subcategory closed both ways

Date: 2026-12-28T23:40:37+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use [the AR hypotheses](../CLAIMS.md#114-equidistribution-with-full-hull-under-ar-duality)
with an arbitrary commutative Artinian base. Use Q,S,H for deflation
closure, inflation closure and the common hull respectively. Count
present indecomposable isoclasses.

## 1. Changing the direction of one enlargement

**Theorem.** Let B be finite and closed both ways. Suppose a lies
outside B and T=add(B,a) is deflation-closed, with a indecomposable.
There is an indecomposable L outside B such that add(B,L) is
inflation-closed. It lies in H(T) and can be taken in a conflation

    L → a^s ⊕ b → c,          s>0,    b,c in B.                     (1)

In particular the conclusion retains the whole of B. There is
a dual assertion.

It suffices to prove this over a local base, working in the component
of a and retaining all the other components of B. The decomposition
uses [central idempotents](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md#6-consequences-for-counting).

Take p projective deflating onto a generator of T and l representing
the inverse AR translate of a generator of B modulo injectives.
On T take the contravariant module

    W = D Hom(p ⊕ l,−)|T.

A map in T passes the injectivity test on W exactly when it is a
deflation whose conflation begins with a left B-approximation.
Indeed lifting from p is the deflation test by cancellation, and
lifting from l is equivalent under AR duality to killing the
extension by pushout along every map from the first term to B.
See [the presentation test, §1](2026-12-27-172101-a-torsion-class-detects-one-sided-hulls.md#1-presentations-and-the-quotient)
with just B in the approximation condition.

Any such deflation between objects of B splits. Its first term
belongs to B by inflation closure, and the approximation then
splits the inflation. Hence the socle of W restricted to B has
every simple of B. Otherwise take a map to the missing vertex
whose components generate all radical maps in B to that vertex.
The kernel on W is the socle at the missing vertex, so this
would be a radical split epimorphism.

Also the socle over T contains the simple at a. Otherwise the
same construction gives a radical deflation from T onto a.
Replace its a-summands repeatedly using that deflation. The
a-components eventually vanish by nilpotence of the radical of
End(a). Cancel these zero components to get a deflation from B
onto a, contradicting deflation closure of B. In particular W is
sincere. Apply [the splitting theorem with prescribed shifts](2026-12-28-234037-adjoining-a-splitting-complex-to-prescribed-projective-shifts.md)
in the projective category T. Its differential f has source
a^s ⊕ b and target c as in (1), and completing it gives (1).
The first term L has no nonzero summand from B. Such a summand
would split off the inflation by the left approximation condition,
giving the corresponding shifted summand of f, impossible by
indecomposability and s>0. Also L≠0 since the differential is
radical with nonzero source.

To prove closure take any inflation Y→L^m ⊕ b₁ with b₁ in B.
Append a left B-approximation Y→b₂. This is still an inflation,
by the split graph map followed by the original inflation plus
an identity. Compose with the copies of (1) and the identity on
b₁ ⊕ b₂. The composition axiom gives a factorization

    a^(sm) ⊕ b^m ⊕ b₁ ⊕ b₂  ─g→  w  ─h→  c^m

by deflations, whose composite is f^m with zero columns added.
Here w is in T by deflation closure. The first term of g is Y
and its inflation is a left B-approximation by construction.
Thus g passes the W test. So does h, since the composite does.
The triangle of the two composable maps, viewed as complexes,
has ends g,h and middle f^m plus shifts from B. By splitting,
g is a sum of copies of f and such shifts up to contractible
terms. Passing to its conflation gives Y in add(B,L). Here we
use that minimal complexes are unique up to chain isomorphism
and contractible terms add only identity maps, as in
[the lift from complexes](2026-12-27-190605-two-choices-beyond-the-objects-forced-by-zero.md#1-lifting-a-family-from-the-homotopy-category).

Apply this also to a single nonzero indecomposable summand of L.
It must contain L as a summand because L has no B-summand. Thus
L is indecomposable. Its inflation into an object of T gives the
hull assertion.

## 2. The first two free choices in arbitrary cardinality

**Corollary.** Write r=|ind Q(0)|. If r is finite, the two total
counts agree at every n≤r+2, with no cardinality assumption. For
infinite r both sides are empty in finite size.

Again work over a local base with residue field k and put
κ=max(ℵ₀,|k|). The result through r+1 and the matching contributions
of functorially finite hulls are [claims 114 and 117](../CLAIMS.md#117-a-finite-algebra-detects-the-hulls-represented-on-only-one-side).
Suppose there is a deflation-closed T at r+2 with a hull not
functorially finite. Write μ for the total inflation count at r+2.
By [claim 119](../CLAIMS.md#119-two-choices-beyond-zero-and-lifting-from-complexes)
there are κ mutually compatible inflation labels, so μ≥κ.

For each such T the [two-vertex construction](2026-12-27-190605-two-choices-beyond-the-objects-forced-by-zero.md#2-two-surviving-vertices)
and [descent to the local base](2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md#6-consequences-for-counting)
give T₀=add(Q(0),b) deflation-closed, T=add(T₀,a). There are at
most μ possibilities for T₀, as follows.

* If H(T₀)=T₀, then §1 puts T₀ inside an inflation-closed family
  of size r+2.
* Otherwise H(T₀) is functorially finite since T₀ has size r+1.
  Match T₀ by the hull-preserving bijection at that size and extend
  the matched family by one in the same hull using
  [claim 121](2026-12-27-203506-extending-a-family-and-extending-a-weight.md#1-no-size-gaps-above-a-finite-input-in-its-own-hull).

In either case the families at r+2 have only finitely many subsets,
and the matching in the second case is injective. This proves the
bound on T₀.

Finally the two-vertex construction supplies a conflation with
middle a positive sum of a, last term in T₀, and first term one
of the κ compatible inflation labels for T. That label occurs in
some inflation-closed family at r+2 by pairing it with another of
the labels. Hence there are at most μ choices of these first
terms over all T together. Given T₀ its objects give only countably
many possible last terms up to isomorphism. For fixed ends there
are at most κ possible extensions by AR duality and Hom-finiteness.
Consequently there are at most μ possibilities for a as well.

This bounds all one-sided deflation inputs by μ. Since μ is
infinite the common functorially finite part can be added without
exceeding μ. A strict discrepancy with the deflation side larger
is impossible, including when it has no one-sided inputs. Apply
the dual argument for the reverse direction. Convolve the local
counts over the finitely many base factors. Forced sizes add and
every factor uses at most two free choices.

## Canonical implications

This removes the size restriction on the one-choice count from the
comparison through two free choices. The prescribed-label argument
of [claim 124](2026-12-28-231726-keeping-a-specified-label-when-two-choices-are-free.md)
still gives a stronger simultaneous compatibility assertion under
its additional hypothesis. The first possible discrepancy is now
at three free choices.
