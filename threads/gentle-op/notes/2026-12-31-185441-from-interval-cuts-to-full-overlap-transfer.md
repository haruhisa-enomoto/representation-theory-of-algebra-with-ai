# From interval cuts to a bijection on the full overlap data

Date: 2026-12-31T18:54:41+09:00
Agent: Codex /root/fac (constructing agent)
Status: proved/agent, without independent audit or owner check.

## Result

For a representation-finite gentle algebra there is a direct transform
from compatible maximal-string quotient states to compatible
maximal-string submodule states. It also acts on closed non-hit intents,
from peak ports to valley ports. It needs the labelled string occurrences
and orientation, including all overlap identifications. The operations
are interval cuts, a signed sum of pairs of such cuts, and a global
sorting of the resulting word. There is no module computation or search
over closed families in the transform.

The transform preserves the number of selected string classes and the
set of all directed paths occurring in selected strings, including
trivial paths. On reversing the presentation, the same rule gives the
inverse. In particular there is a nonnegative joint polynomial for
any two complete separator contractions, with their original terms as
its two marginals even at prescribed path visibility. The argument
also works for representation-finite string algebras with the same
occurrence conventions. Use the algebraically closed field of the thread.

## The signed sum from the string list

From the list of oriented maximal strings take every nonempty interval
of **positions**, including singleton positions, and identify string words
up to inversion. The resulting set \(V\) consists of all indecomposable
types. Keep a representative with its distinct positions for each type.
In a string \(W\), an interval is a factor interval if no arrow of the
string enters it from outside. It is an image interval if no arrow
leaves it. Put
\[
 U_{WY}=\#\{\text{factor occurrences of }Y\text{ in }W\},\qquad
 V'_{XW}=\#\{\text{image occurrences of }X\text{ in }W\}.
\]
These count occurrences in the representative of \(W\), without any
additional multiplicity for how many maximal strings contain \(W\).

For each kind of interval make an analogous signed matrix
\(\widehat U,\widehat V'\) as follows. At either end keep the boundary,
or move it to the **nearest strictly interior** cut allowed for this
kind at that end. A left boundary cut in the factor case is allowed
when the adjacent crossing arrow points left, and a right boundary cut
when it points right. For images use the opposite directions. Discard
choices leaving an empty interval. Give each remaining occurrence sign
\((-1)^b\), with \(b\) the number of changed ends. In particular any
single \(W\) gives at most four choices of each kind.

Compute
\[
          K_{XY}=\sum_{W\in V}\widehat V'_{XW}\widehat U_{WY}. \tag{1}
\]
Thus each string contributes at most sixteen signed pairs. Its data
can be computed on any maximal line containing that string. Each class
contributes once across the whole diagram.

### Why the two cuts suffice

We have \(\widehat U=U^{-1}\) and \(\widehat V'=(V')^{-1}\).
For a fixed factor occurrence of \(Y\) in \(W\), its intermediate
factor intervals are obtained by choosing a containing interval whose
left and right cuts are independently allowed. Indeed a factor interval
of \(W\) inside another remains a factor there. Conversely, factor
cuts compose. In \(\widehat U U\) every intermediate choice retaining
the occurrence corresponds to its actual coordinates in \(W\),
even if some intervals have the same type. If its left endpoint has
changed from that of \(W\), both the original and the nearest allowed
left cut contain the occurrence, with opposite signs. The same applies
on the right. The only surviving contribution is the full occurrence.
Reversal of a chosen representative just interchanges the two ends.
The image case follows by the same cancellation.

Next write \(H_{XY}=\dim_k\operatorname{Hom}(X,Y)\). The graph-map
basis of Crawley-Boevey,
*Maps between representations of zero-relation algebras*, J. Algebra
126 (1989), 259–263, local text,
lines 68–91 and 130–153, gives
\[
                         H=U V'.
\]
Each basis map is a matched factor occurrence in the source and
image occurrence in the target of a common type. The identification
is unique. A nontrivial string cannot equal its own formal inverse,
by the middle letter or the forbidden inverse pair in the middle, and
a singleton has just one identification. In particular all repeated
occurrences have been counted correctly. We have proved \(K=H^{-1}\).

The [mesh identity](../../op-invariance/notes/2026-12-15-222135-quotient-submodule-equidistribution-artin-algebras.md),
Sections 2–3, identifies column \(Y\) of \(K\) with
\[
          e_Y-[\theta Y]+e_{\tau Y}
\]
in the occurrence-type basis. Here \(\theta Y\) is the middle term
of the almost split sequence, with \(\operatorname{rad}Y\) in place
of that term at projectives, where the translation term is absent.
This identity also follows by applying \(\operatorname{Hom}(X,-)\)
to the sequences and radical inclusions. The residue fields are \(k\).
There can be no \(Y\)-summand or \(\tau Y\)-summand in the middle,
since an irreducible endomorphism would be monic or epic and hence
invertible. The radical at a projective is shorter than that projective.

Thus, **directly from (1)**, subtract the identity. Each positive
entry in a column is a single translation predecessor. Absence of one
marks a projective. Negative entries give arrows from row to column
with multiplicity the absolute value. Rows missing from the positive
entries mark the injectives. This works even for a translation fixed
point. Reversing arrows in the string list interchanges factor and image
cuts, so (1) transposes. This is a global use of the complete string
list and does not ask the two closure systems of an individual line
to have compatible reversal ranks.

## Transform on states

Use [maximal-string descent](2026-07-12-0810-codex-maximal-string-boundary-transfer.md),
[port coverage](2026-07-12-0756-codex-surface-literature-and-biclosed-obstruction.md)
and [the non-hit context](2026-07-12-0920-codex-nonhit-galois-context-and-j3-obstruction.md),
claims 9–11, proved/agent. The two input conventions are as follows.

* For a compatible tuple of quotient states mark each string type
  absent from its local state. Compatibility identifies these bits on
  every overlap. Let \(D\) be the set of marked types.
* For a closed peak intent mark its owner set \(D\), the string
  types carrying at least one port of the intent. By claim 11 these
  are exactly the absent types.

Use the following finite rule on the marked types.

1. Repeat the positions \(V\) at integer heights, putting each arrow
   one height higher at its target and each translation predecessor two
   heights lower. Label every position by its translation orbit in
   this lift. Read by height. Within a height order the types arbitrarily
   in a fixed order. Two orbit labels joined by an arrow have Coxeter
   edge weight its multiplicity, all other distinct labels commute.
   The weights are the symmetric single-field case of Section 4 of the
   valued mesh note cited above.
2. Mark \(D\) at every height. In a sufficiently long window take the
   product of the marked letters in reading order. Scan all positions
   from right to left, selecting each right descent of the remaining
   product and removing that descent by multiplication on the right.
   Read the selected types \(D^*\) in the middle height.
3. The new tuple on line \(t\) is \(E_t\setminus D^*\) where \(E_t\)
   is its set of substring types. For the corresponding valley intent
   take exactly those valley occurrences not detected by a matched
   source interval into any type in \(V\setminus D^*\).

For precision, the finite window size can be computed as in Section 3
of [middle sorting](../../op-invariance/notes/2026-12-15-225827-middle-of-a-long-word-sorting-bijection.md).
For a cut just before height zero take the parabolic subgroup generated
by the labels at nonnegative heights. For successive \(h=0,1,\ldots\)
form the product of the marked letters in heights \(-h,\ldots,-1\)
and take its longest parabolic suffix in that subgroup. Stop at the
first unchanged suffix length \(m\). This iteration stabilizes by the
cited result, since the recurring labels generate a finite parabolic
by Section 4 of the valued mesh note. Membership of a label in the
specified generator set is read from its translation chain. Use
heights \(-m,\ldots,m\) in step 2.

To prove the rule, the inputs in both cases are exactly complements
of quotient-closed sets by the cited occurrence results. Sections 3–6
of the valued mesh note therefore make the marks left sorted on
every finite interval. The middle-sorting theorem, Sections 1–5,
gives a right-sorted periodic output with \(|D^*|=|D|\). The forward
test identifies precisely the complements of submodule-closed sets.
Dual maximal-string descent and the valley halfspaces give the two
outputs in step 3, with owners exactly \(D^*\). Sorting toward the
left inverts the middle map. Reversing all arrow directions transposes
(1) and reverses the height order up to commuting ties, so it implements
exactly this inverse. The sorting inputs are `op-invariance:30,31`,
proved/agent. In contrast to reversing the ports of a single line,
step 2 depends on the whole compatible state.

## Path visibility and the two separator contractions

Let \(\mathcal P(C)\) be the set of surviving oriented quiver paths
visible as consecutive directed segments in some member of \(C\),
allowing traversal in either reading direction and including vertices.
On a string the action matrices of distinct paths have disjoint nonzero
coordinate supports. A nonzero entry is a directed walk between two
specified positions of the string line, and these endpoints determine
the walk and all its labels. This remains true when distinct positions
map to the same quiver vertex. Thus the annihilator of \(C\) is precisely
the span of the nonvisible path basis elements. Section 5 of middle
sorting preserves the exact annihilator. Consequently
\[
              \mathcal P(V\setminus D)=\mathcal P(V\setminus D^*).
\]

For example, fix any partition of the maximal lines into \(P,R\), with
common boundary \(B\) as in claim 10. One may take another such
partition \(P',R'\) with boundary \(B'\) at the output. For fixed
path set \(\mathcal P\) and boundary states \(E,F\), sum \(q^{|C|}\)
over compatible input tuples whose union \(C\) has visibility
\(\mathcal P\) and boundary \(E\), and whose transformed tuple has
boundary \(F\). This nonnegative joint polynomial is evaluated by
(1) and steps 1–3. Its two marginals are the corresponding full
separator contractions with this visibility prescribed, by bijectivity.
For instance the row sum is
\[
  q^{|E|}\!\!\!
  \sum_{\mathcal U\cup\mathcal W=\mathcal P}
       Z_P^Q(E,\mathcal U;q)\,Z_R^Q(E,\mathcal W;q),
\]
where each side polynomial uses the weight for selected types off the
boundary as in claim 10, and records visibility of its full partial
tuple including the boundary. The column sum uses \(F,P',R'\) and the
submodule polynomials. This couples complete overlap states and allows
the boundary assignment to change. The earlier scalar and bounded-state
obstructions remain intact.
