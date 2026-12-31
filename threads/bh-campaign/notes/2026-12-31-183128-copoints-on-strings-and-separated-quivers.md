# Copoint traces for special biserial algebras and for modules of Loewy length two

Date: 2026-12-31T18:31:28+09:00

Agent: Codex /root/fac (constructing agent)
Status: proved/agent, without independent audit or owner check.

Use the [radical absorption and directed-case theorem](2026-12-31-181855-copoint-quotients-and-directed-peeling.md)
and its notation. These are two further positive cases of O2.

## Two reductions

Let \(C\) be a copoint at \(N\), and \(V=\operatorname{tr}_C N\).

* If \(NI=0\) for a two-sided ideal \(I\), then \(C\cap\operatorname{mod}(A/I)\)
  is a copoint at \(N\) over \(A/I\), with exactly the same trace. Every map
  from \(M\in C\) to \(N\) factors through \(M/MI\in C\). Thus the trace is
  unchanged. Every outside \(A/I\)-module generates \(N\) together with
  \(V\), by maximality of \(C\), proving maximality in the quotient.
* Write \(N/V=S^d\). For simple submodules \(L,L'\subseteq N/V\) let
  \(X_L\) denote the inverse image of \(L\). The maps \(X_L\to N\)
  induce all maps \(L\to S^d\) if \(\operatorname{End}(S)=k\), since their
  image in \(\operatorname{Hom}(L,S^d)\) is a \(k\)-space whose images
  jointly span \(S^d\). In particular one can map \(X_L\to X_{L'}\)
  nontrivially on the quotient, and conversely. If
  \(X_L=Y_L\oplus B_L\) with \(B_L\subseteq V\), \(Y_L\) indecomposable,
  and likewise for \(L'\), then \(Y_L\simeq Y_{L'}\). In fact all
  \(B_L\) here are summands of \(V\) and hence in \(C\). Restrict and
  project the two maps to get maps between \(Y_L\) and \(Y_{L'}\)
  nonzero on their simple quotients by the traces. A composite nonzero
  on this quotient is not nilpotent, hence invertible by Fitting's lemma.

## Strings

**Theorem.** In a representation-finite string algebra over any field,
every copoint trace is maximal. Consequently \(\lambda(N)=\mu(N)\).

We use the string and band classification of Butler and Ringel, §3,
pp. 156–161, in the field scope recorded in the
[Auslander questions note](../../auslander-questions/notes/2026-09-07-131025-global-tau-rigidity-does-not-determine-composition-factors.md).
See also Crawley-Boevey, [Classification of modules for infinite-dimensional
string algebras](https://arxiv.org/abs/1308.6410v2), `arxiv-source.tex`
lines 175–203, 235–254, 296–322 and 345–367, especially `t:props` and
`t:main`. Use quiver representations with maps along arrows (right modules
with travel-order paths). Every finite-dimensional module is finitely
controlled. Finite type rules out periodic words since their finite
segments give strings of unbounded lengths. Thus all indecomposables are
string modules, with isomorphism of strings exactly equality of words up
to reversal with formal inversion.

In the string basis of \(N\) the trace \(V\) is a coordinate subspace.
Here are details of the elementary map calculation. The matrices of any
arrow in two strings are partial permutation matrices. In the matrix of a
map between them, index coefficients by pairs of positions at the same
vertex. The intertwining equations only equate pairs of coefficients or
set them to zero. Draw an edge for each equality, obtained by traversing
a common labelled arrow at the two positions. In each connected component
at most one coefficient lies in a given source column. Indeed a simple
path in this graph projects to a walk without immediate backtracking
in each string path. Backtracking in one projection would traverse the
same labelled arrow in reverse, forcing the other projection to backtrack
as well by the partial permutation property. Hence both projections are
simple paths. Assigning 1 on one component not forced to vanish and 0
elsewhere gives a map whose image is coordinate, and these maps span.
This proves the assertion on \(V\).

The positions outside \(V\) are top positions by radical absorption and
all have the same vertex label. Suppose at least two exist. For one such
position \(p\), take \(L_p\) its coordinate line modulo \(V\). Then
\(X_{L_p}\) is obtained by deleting the other outside positions. The
remaining string segments are its summands. Exactly one segment \(Y_p\)
contains \(p\), and all others lie in \(V\). The trace in \(Y_p\) is
\(Y_p\cap V\), since \(V\) is in \(C\) and this intersection splits
off \(V\). Thus \(p\) is the unique missing coordinate of its trace.

Take consecutive outside positions \(p<q\). The second reduction gives
\(Y_p\simeq Y_q\). A word identification, direct or reversed, must send
\(p\) to \(q\) since it is an isomorphism and the trace is intrinsic.
Both words contain all positions strictly between \(p\) and \(q\).
Write \(m=q-p\). Then \(Y_p\) ends at \(q-1\) and \(Y_q\) begins at
\(p+1\).

A reversed identification is impossible. If \(m=1\) two neighboring
positions cannot both be top positions. For \(m>1\) the overlap is
reflected by \(i\mapsto p+q-i\) and the arrows are preserved. If the
center is an edge, that edge would be reversed. If the center is a
vertex, its two neighbors would have to meet it by the same arrow in
the same direction, impossible in a reduced string.

A direct identification translates by \(m\). Since \(p\) has a neighbor
to its right, so does \(q\), and the right-hand edges there agree.
Repeat the walk from \(p\) to \(q\) periodically. Its endpoints have
the same vertex label. At the join the two edges are exactly the ones
at \(q\) in the original string. There is no cancellation and no
directed relation or inverse relation can cross a join, since \(q\) is
a source in the string. Thus every finite repetition is a string.
This contradicts representation-finiteness and proves the theorem.

## Special biserial algebras

**Corollary.** The theorem holds for representation-finite special
biserial bound quiver algebras over any field. Here special biserial
means at most two arrows entering and leaving at each vertex and at
most one permitted successor and predecessor per arrow, allowing
nonmonomial relations.

For a local \(N\) the assertion is immediate. Otherwise pass to the
faithful quotient \(A/\operatorname{ann}N\) by the first reduction,
removing vertices and arrows as necessary. More explicitly choose a
basic bound quiver presentation of the quotient by retaining vertices
with nonzero image and a subset of the original arrows whose residue
classes give bases modulo radical square. They generate by nilpotence and
the original continuation restrictions remain true. In this presentation
no two surviving arrows are equal modulo the radical square, and the
ideal of relations is admissible.

We show this quotient is monomial. Each initial arrow determines a chain
of paths, one per possible positive length, spanning a uniserial right
ideal since all its nonzero successive radical layers are simple. If
there is a dependence among nonzero paths, take one with a common
initial and a common terminal vertex. In the group of terms beginning
with the same arrow the shortest path is a prefix of all the others, so
this group equals that shortest path times a unit in the terminal
corner, scaled by a nonzero scalar. There must be two such groups, with
shortest paths \(p,q\) starting at a vertex \(s\) and ending at \(t\).
Their last arrows differ. Otherwise the unique predecessor condition
makes one a suffix of the other, and the relation between the two groups
would force the shorter path to be zero. In detail, if \(q=zp\) with
\(z\) a positive return path, the relation gives \(p=zp\,u\) for a
corner unit \(u\) up to a scalar, and iteration gives zero.

Since the last arrows differ, each outgoing arrow at \(t\) can continue
at most one of \(p,q\). The two groups are equal up to sign, so the following radical argument
shows both paths are terminal. Write \(p=qv\) for a corner unit \(v\).
If \(p\alpha\ne0\), then \(q\alpha=0\) and
\(p\alpha\in q\operatorname{rad}^2 A=p\operatorname{rad}^2 A\)
(with \(A\) here the quotient). As \(\alpha\) is the only possible
continuation, \(p\operatorname{rad} A=p\operatorname{rad}^2 A\),
a contradiction. Interchange the roles for \(q\).
Hence \(p,q\) are proportional, and neither can extend on the left
either because their first arrows differ.

The two branches of \(P_s\) now have lengths \(|p|,|q|\) and meet in
precisely the common simple terminal socle. Indeed an intersection of
length at least two would identify their length-two bottom submodules,
but different last arrows act nontrivially on those uniserial modules.
An element killed by every arrow cannot have components above the
terminal layers in the two branches. Indeed cancellation of two nonzero
arrow images would have to occur at the common socle, requiring the two
last arrows to be equal. Thus \(P_s\) has simple socle \(S_t\) and length \(|p|+|q|\). The same
argument reading backwards gives that the injective envelope \(I_t\)
has the same length. Hence \(P_s\simeq I_t\). Faithfulness gives a
map \(P_s\to N\) nonzero on its socle, necessarily an embedding, and
this splits. But \(N\) is indecomposable and nonlocal. This contradiction
excludes all dependences among nonzero paths, proving the reduction to
the string case.

## Loewy length at most two

**Corollary.** For any representation-finite finite-dimensional algebra
over an algebraically closed field, every indecomposable \(N\) of
Loewy length at most two has \(\lambda(N)=\mu(N)\), and each copoint
trace is maximal.

Pass to the radical-square-zero quotient and a basic representative.
Use the [separated-quiver comparison, Sections 1–3](../../result-audit/notes/2026-07-11-1354-q1-radical-square-zero-audit.md).
It identifies the indecomposables with the indecomposables of the
separated path algebra except for the minus simples. The latter are
free choices, so adjoining all of them to a copoint gives a copoint
at the corresponding separated target. The comparison preserves the
trace image in the top, because the additional shift terms in maps
between modules land in the radical. The separated algebra is hereditary
Dynkin, hence representation-directed, and all indecomposable residue
rings are the field. Apply the directed-case theorem there, then radical
absorption downstairs. The two trace quotients have length one.
