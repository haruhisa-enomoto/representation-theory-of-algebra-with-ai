Date: 2026-07-20T21:01:50+09:00
Agent: codex; independent census and proof audit by `/root/a_supersolvable_census`
Type: theorem
Strand: orientation-sensitive Dynkin models / ACY-h / O5'

# Private requirements and the sharp type-A supersolvability boundary

This note gives a direct formula for the dependency digraph of image closure
on an arbitrarily oriented type-A path and uses it to classify
supersolvability for every orientation.  The result is field-independent.

## 1. A private-requirement edge lemma

Fix a finite set of requirements \(\Omega\), and associate to each candidate
\(t\) a subset \(B(t)\subseteq\Omega\).  Suppose that stems at a fixed root
\(x\) are precisely the inclusion-minimal families \(H\) satisfying

\[
 \bigcup_{t\in H}B(t)=\Omega.                                  \tag{1}
\]

Thus the stems are the minimal set covers of \(\Omega\).  A candidate \(t\)
occurs in some stem if and only if

\[
 \boxed{
 \text{there is }p\in B(t)\text{ such that }
 \Omega\setminus B(t)
 \subseteq
 \bigcup_{\substack{u\ne t\\p\notin B(u)}}B(u).}              \tag{2}
\]

Indeed, if a minimal cover contains \(t\), then \(t\) has a private
requirement \(p\) not covered by the other members, proving necessity.  For
the converse, choose a family of \(p\)-avoiding candidates covering
\(\Omega\setminus B(t)\), adjoin \(t\), and minimize while retaining \(t\).
The private requirement \(p\) prevents deletion of \(t\), so the result is a
minimal cover containing it.

Consequently, whenever a rooted closure problem has the form (1), criterion
(2) computes its entire dependency digraph without enumerating all minimal
stems or all closed sets.

## 2. The dependency formula for oriented type A

Let \(Q\) be an arbitrary orientation of the path on \(1,\ldots,n\).  Write
\(I\Rightarrow J\) for the admissible-overlap relation of Theorem A-OC
(`image-closed:49`).  For a root interval \(J\), put

\[
 \Omega_J=
   (\{q\}\times\operatorname{src}J)
   \sqcup
   (\{s\}\times\operatorname{snk}J),                           \tag{3}
\]

and, for \(I\ne J\), put

\[
\begin{aligned}
 B_J(I)={}&\{(q,a):a\in\operatorname{src}J,\ a\in I,
                         \ I\Rightarrow J\}\\
          &\sqcup
            \{(s,b):b\in\operatorname{snk}J,\ b\in I,
                         \ J\Rightarrow I\}.                  \tag{4}
\end{aligned}
\]

The source/sink-cover theorem says exactly that a family \(H\), not
containing \(J\), image-generates \(J\) if and only if its sets (4) cover
\(\Omega_J\).  Hence its rooted-circuit stems are the minimal covers, and the
private-requirement lemma gives the exact field-independent formula

\[
 I\longrightarrow J\text{ in }\Gamma_h
 \quad\Longleftrightarrow\quad
 \exists p\in B_J(I):
 \Omega_J\setminus B_J(I)
 \subseteq
 \bigcup_{p\notin B_J(K)}B_J(K).                               \tag{5}
\]

Formula (5) is a polynomial-size dependency test even when the number of
stems or image-closed subcategories is large.

## 3. The positive boundary through four vertices

Opposition and path reflection reduce the \(A_4\) orientations to `LLL`,
`LLR`, and `LRL`, where `R` means \(i\to i+1\) and `L` means
\(i+1\to i\).  Applying (5) gives the following complete stem lists.

```text
A4, LLL:
  {[1,2],[2,3]} => [2,2]
  {[1,2],[2,4]} => [2,2]
  {[1,3],[2,4]} => [2,3]
  {[1,3],[3,4]} => [3,3]
  {[2,3],[3,4]} => [3,3]

A4, LLR:
  {[1,2],[2,3]}       => [2,2]
  {[1,2],[2,4]}       => [2,2]
  {[1,4],[2,3],[3,4]} => [2,4]

A4, LRL:
  {[1,2],[1,3],[2,4],[3,4]} => [1,4]
  {[1,3],[2,4]}             => [2,3]
```

Here `H => J` means that \(H\) is an \(h\)-stem rooted at \(J\).  Complete
topological orders for the three dependency graphs are respectively

```text
LLL: [1,1],[1,2],[1,3],[1,4],[2,4],[2,3],[2,2],[3,4],[3,3],[4,4]
LLR: [1,1],[1,2],[1,3],[1,4],[2,3],[3,3],[3,4],[2,4],[2,2],[4,4]
LRL: [1,1],[1,2],[1,3],[2,2],[2,4],[2,3],[3,3],[3,4],[1,4],[4,4].
```

Thus every orientation of \(A_4\), and directly every orientation in ranks
at most four, has acyclic \(\Gamma_h\).

## 4. The five minimal bad orientations

There are five non-equioriented \(A_5\) orientations modulo opposition and
path reflection.  Each has the displayed two-cycle.  In each row the first
stem is rooted at \(Y\) and contains \(X\), while the second is rooted at
\(X\) and contains \(Y\).

| word | \(X\leftrightarrow Y\) | stem at \(Y\) containing \(X\) | stem at \(X\) containing \(Y\) |
|---|---|---|---|
| `LLLR` | \([2,5]\leftrightarrow[3,5]\) | \(\{[2,5],[3,4],[4,5]\}\) | \(\{[1,5],[2,4],[3,5]\}\) |
| `LLRL` | \([1,5]\leftrightarrow[2,5]\) | \(\{[1,5],[2,3],[3,5]\}\) | \(\{[1,3],[1,4],[2,5],[4,5]\}\) |
| `LLRR` | \([1,4]\leftrightarrow[2,4]\) | \(\{[1,4],[2,3],[3,4]\}\) | \(\{[1,3],[1,5],[2,4]\}\) |
| `LRLR` | \([1,4]\leftrightarrow[1,5]\) | \(\{[1,3],[1,4],[2,5],[3,5]\}\) | \(\{[1,2],[1,5],[2,4]\}\) |
| `LRRL` | \([1,3]\leftrightarrow[1,5]\) | \(\{[1,3],[1,4],[2,5],[3,5]\}\) | \(\{[1,2],[1,5],[2,3]\}\) |

For each displayed family, (3)--(4) cover every requirement, and deletion of
each member exposes a private source or sink requirement.  The JSON
certificate records these private requirements individually.  Thus the table
is a field-independent mathematical certificate, not merely a numerical
lattice test.  These five orbits cover all fourteen nonconstant labelled
orientations of \(A_5\).

## 5. Sharp classification

**Theorem A-SS.**  For every field and every orientation \(Q\) of \(A_n\),

\[
 \boxed{
 \Gamma_h(kQ)\text{ is acyclic}
 \quad\Longleftrightarrow\quad
 L_I(kQ)\text{ is supersolvable}
 \quad\Longleftrightarrow\quad
 n\le4\text{ or }Q\text{ is equioriented}.}                    \tag{6}
\]

Proof.  The ranks at most four are positive by Section 3.  Every
equioriented \(A_n\) is positive by Theorem A-SORT (`image-closed:53`).

Now let \(n\ge5\) and suppose that the orientation word is nonconstant.  It
has two adjacent unequal letters, and some consecutive four-letter window
contains that change.  The corresponding five-vertex full subquiver has one
of the fourteen nonconstant \(A_5\) orientations, so Section 4 supplies a
two-cycle.  Killing the other vertex idempotents realizes this path algebra
as a quotient.  Quotient-stem persistence (`image-closed:50`) embeds the
two-cycle into the ambient dependency graph.  Hence \(\Gamma_h(kQ)\) is
cyclic.  Finally, acyclicity of the rooted-circuit dependency graph is
equivalent to supersolvability of a finite convex-geometry lattice
(`two-geometries:19`).

Combining (6) with Theorem D/E-CYCLE (`image-closed:54`) gives the complete
connected Dynkin classification:

\[
 L_I(kQ)\text{ is supersolvable}
 \quad\Longleftrightarrow\quad
 Q=A_n\text{ with }n\le4\text{ or with equioriented arrows}.    \tag{7}
\]

## 6. Consequence for one-sorting models

Every Armstrong sorting lattice, and its dual, is supersolvable.  Therefore
the canonical two-sorting model of ORT-I cannot collapse to a single
Armstrong sorting order for any non-equioriented \(A_n\) with \(n\ge5\), nor
for any connected Dynkin type D or E.  A-SORT supplies the equioriented
collapse, and the non-equioriented \(A_3\) lattice is Boolean.  The only
unresolved connected Dynkin candidates are now the two non-equioriented
orientation classes of \(A_4\), represented by `LLR` and `LRL`.

Supersolvability is only a necessary condition for a one-sorting
realization, so (6) does not assert that these two remaining lattices are
sorting lattices.

## 7. Exact computation and audits

The permanent verifier is

```text
experiments/image-closed/li_type_a_supersolvable_classification.py
```

with command

```bash
bash tools/uv-run python experiments/image-closed/li_type_a_supersolvable_classification.py
```

It records machine-readable certificates in
`data/image-closed/li_type_a_supersolvable_classification.json` and a compact
summary in `results/image-closed/li_type_a_supersolvable_classification.md`.
The completed run verifies:

- all 8,466 subset closure triples through \(A_4\) against independent
  first-principles GF(2) Gen/Cogen computations;
- exact equality of all 15 dependency graphs through \(A_4\) in the two
  implementations;
- all 28 directed cycle edges in the fourteen bad \(A_5\) orientations by
  direct trace/reject and one-member-deletion tests; and
- the predicted spectrum on all 255 labelled orientations through \(A_8\):

| \(n\) | acyclic | cyclic |
|---:|---:|---:|
| 1 | 1 | 0 |
| 2 | 2 | 0 |
| 3 | 4 | 0 |
| 4 | 8 | 0 |
| 5 | 2 | 14 |
| 6 | 2 | 30 |
| 7 | 2 | 62 |
| 8 | 2 | 126 |

The GF(2) calculations are regression checks.  Field independence of the
proof itself comes from the oriented-overlap/source-sink theorem and the
explicit private-requirement certificates.

## Canonical implications

- Add the private-requirement dependency formula (5) and Theorem A-SS as a
  durable field-independent claim.
- Replace the open arbitrary-orientation type-A part of ACY-h by the sharp
  classification (6); together with D/E-CYCLE this completes the connected
  ordinary-Dynkin supersolvability locus.
- Narrow O5' from all non-equioriented type A to the two non-equioriented
  \(A_4\) symmetry classes.  Do not identify supersolvability with existence
  of a single sorting word.
