# Short parallel paths force homogeneity

Date: 2026-07-23T04:58:42+09:00
Agent: codex
Status: proved/agent

## Outcome

There is a broad quiver-level obstruction which strictly generalizes the
two-simple `J^4=0` argument.  It applies over every field and with arbitrarily
many vertices.

Informally, if the Loewy cap is too short to contain two parallel paths of
different lengths, then every admissible relation is forced to be
path-length homogeneous.  Wilson's theorem then gives Cartan determinant one
at finite global dimension.

The useful corollaries are:

- a split basic counterexample whose ordinary quiver is bipartite must have
  `J^4 != 0`, hence Loewy length at least five;
- if the vertices admit a cyclic `m`-layering in which every arrow advances
  one layer modulo `m`, then a counterexample must have `J^(m+2) != 0`, hence
  Loewy length at least `m+3`;
- more generally, an exact short-parallel-path test can discard quivers before
  any relation-space or QPA enumeration.

This does not resolve the Cartan determinant conjecture and gives no new
restriction inside the already sharpened rank-two frontier beyond the known
Loewy-five bound.  Its main computational consequence is for searches with
three or more simples.

## Definitions

Let `Q` be a finite quiver, `kQ` its path algebra, and `R` the arrow ideal.
For vertices `x,y` and an integer `n`, write `P_n(x,y)` for the set of paths
of length `n` from `x` to `y`.

Define the degree-at-least-two parallel-path gap

```text
delta_2(Q) = min {|r-s| > 0 :
                  P_r(x,y) and P_s(x,y) are both nonempty
                  for some x,y, with r,s >= 2}.
```

Set `delta_2(Q)=infinity` if no such pair exists.

A unit-step cyclic `m`-layering of `Q` is a map

```text
lambda : Q_0 -> Z/mZ
```

such that every arrow `a:x->y` satisfies

```text
lambda(y) = lambda(x)+1 mod m.
```

For `m=2`, this is exactly a bipartition of the underlying undirected quiver:
arrows may point either way because `+1=-1 mod 2`.

## Theorem: short parallel paths

Let `I` be an admissible ideal of `kQ`, let `A=kQ/I`, and fix `L>=3` such
that `J(A)^L=0`.  Assume that, for every ordered pair of vertices `(x,y)`,
the set

```text
{n in {2,...,L-1} : P_n(x,y) is nonempty}
```

has at most one element.  Then `I` is homogeneous for path length.  Thus `A`
has the positive path-length grading

```text
A = A_0 direct_sum A_1 direct_sum ...,
A_0 = k^(Q_0),
J(A) = direct_sum_(n>0) A_n.
```

Consequently, if `A` has finite global dimension, then

```text
det C(A) = 1.
```

### Proof

Admissibility gives `I subset R^2` and identifies `J(A)` with `R/I`.
The equality `J(A)^L=0` therefore says

```text
R^L subset I.
```

Take `z in I`.  Since `I` is a two-sided ideal, every endpoint component
`e_y z e_x` also lies in `I`; hence it is enough to consider a uniform `z`,
all of whose paths run from one fixed vertex `x` to one fixed vertex `y`.
Write its finite path-length decomposition as

```text
z = sum_(n>=2) z_n,
```

where `z_n` is a linear combination of paths of length `n` from `x` to `y`.

For every `n>=L`, one has

```text
z_n in R^n subset R^L subset I.
```

It follows that the low-degree part

```text
z_<L = sum_(2<=n<L) z_n
```

also lies in `I`.  By the short-parallel-path hypothesis, at most one of
these `z_n` can be nonzero.  Thus `z_<L` is homogeneous.  Every high-degree
component already lies in `I`, so every path-length homogeneous component of
`z` belongs to `I`.  Hence `I` is a graded ideal.

The quotient inherits the path-length grading.  Because `I` is admissible,
degree zero is the semisimple vertex algebra and the positive-degree part is
exactly the radical.  Wilson's Corollary 2.3 now gives determinant one when
the global dimension is finite.  This proves the theorem.

## Gap and periodic-layer corollaries

Let `ell(A)` denote the Loewy length, the least `L` with `J(A)^L=0`.

If

```text
ell(A) <= delta_2(Q)+2,
```

then two integers in `{2,...,ell(A)-1}` differ by at most
`ell(A)-3 < delta_2(Q)`.  The theorem applies.  Therefore a split basic
finite-global-dimension algebra with `det C(A) != 1` must satisfy

```text
delta_2(Q) < infinity,
ell(A) >= delta_2(Q)+3,
J(A)^(delta_2(Q)+2) != 0.
```

This includes the general `J^3 != 0` obstruction: trivially
`delta_2(Q)>=1`, so Loewy length at most three forces homogeneity.

If `Q` is bipartite, the endpoints determine the parity of every path.
Parallel paths therefore have lengths congruent modulo two, and

```text
delta_2(Q) >= 2.
```

Hence any split basic counterexample on any bipartite ordinary quiver has

```text
J(A)^4 != 0,
ell(A) >= 5.
```

This recovers the two-simple argument because every loopless two-vertex
quiver is bipartite, but no part of the proof uses the number of vertices.

More generally, a unit-step cyclic `m`-layering makes the length of a path
from `x` to `y` congruent to `lambda(y)-lambda(x)` modulo `m`.  Thus

```text
delta_2(Q) >= m
```

and any counterexample on such a quiver must satisfy

```text
J(A)^(m+2) != 0,
ell(A) >= m+3.
```

For example, cyclically three-layered quivers cannot support a counterexample
of Loewy length at most five.

## Exact scope and limitations

1. The short-parallel-path condition is sufficient, not necessary.  If it
   fails, the ideal may still happen to be homogeneous.
2. The determinant conclusion uses finite global dimension.  There are many
   graded algebras of infinite global dimension, and the theorem makes no
   determinant assertion about them beyond Wilson's hypotheses.
3. The result is stated for admissible bound-quiver presentations and hence
   directly for split basic algebras.  No non-split descent statement is
   claimed.
4. A cyclic vertex layering by itself only supplies a finite `Z/mZ` grading,
   and `Z/mZ` is not aperiodic.  Saorin's aperiodic-monoid theorem therefore
   does not directly prove the corollary.  The Loewy cutoff is the step that
   forces an ordinary positive integer path-length grading.
5. The exponent is the sharp boundary for the automatic-homogeneity
   argument in the bipartite case.  Over `GF(2)`, the recorded
   double-Kronecker algebra with parameters `(u,v,w,p,q,r)=(0,0,0,0,0,1)`
   is bipartite, admissible, and has Loewy length five, while its completely
   reduced basis contains the genuinely inhomogeneous relation

   ```text
   bd + bcad.
   ```

   Thus replacing `J^4=0` by `J^5=0` does not force homogeneity.  That algebra
   has infinite global dimension, so it is a sharpness example for this
   mechanism, not a Cartan counterexample.

## Literature audit

The theorem above is a proved/agent synthesis.  Its determinant step is
literature-backed, but the short-parallel-path/Loewy criterion itself was not
found as an explicit theorem in the checked sources.

Primary sources checked locally and in the Benson archive:

- George V. Wilson, *The Cartan Map on Categories of Graded Modules*,
  J. Algebra 85 (1983), 390--398.  Wilson's grading convention is recorded in
  `references/derived/text/wilson-cartan-graded-modules.txt`, lines 194--200;
  Proposition 2.2 and Corollary 2.3 are at lines 545--569.  The derivative was
  prepared from the Benson original
  `[local literature archive: w/wilson_gv/the-Cartan-map-on-categories-of-graded-modules.pdf]`.
- Edward L. Green and Eduardo N. Marcos, *Graded Quotients of Path Algebras:
  A Local Theory*, J. Pure Appl. Algebra 93 (1994), 195--226.  Their
  endpoint-uniform relation convention and the statement that a path-algebra
  quotient inherits a weight grading exactly when the ideal is generated by
  homogeneous elements are at
  `references/derived/text/green-marcos-graded-quotients-path-algebras.txt`,
  lines 350--376 and 442--509.  This derivative was prepared during this task
  from the Benson original
  `[local literature archive: gr/green-marcos/graded-quotients-of-path-algebras-a-local-theory.pdf]`.
- Manuel Saorin, *Monoid Gradings on Algebras and the Cartan Determinant
  Conjecture*, Proc. Edinburgh Math. Soc. 41 (1998), 539--551.  Theorem 1.8
  requires a strongly adequate grading by an aperiodic commutative monoid;
  Corollary 1.9 recovers the positive-grading result.  See
  `references/derived/text/saorin-monoid-gradings-cartan.txt`, lines 227--267,
  prepared from
  `[local literature archive: sa/saorin/monoid-gradings-on-algebras-and-the-Cartan-determinant-conjecture.pdf]`.

Green--Marcos provide the standard homogeneous-ideal-to-quotient-grading
bridge, Wilson supplies the determinant conclusion, and Saorin explains why
a finite cyclic grading alone is insufficient for his more general theorem.
None of these sources states that a radical-power cutoff plus parallel-path
length congruences automatically makes the ideal homogeneous.  Focused local
and public searches for the bipartite and cyclic-layer formulations also did
not locate an exact primary statement.  This is evidence only about the
search performed, not a claim of priority in the full literature.  The safe
classification is: new to this repository and apparently an elementary new
corollary/synthesis, not currently `proved/literature` as an exact statement.

## Consequence for the computational frontier

The current rank-two frontier is unchanged: claim 14 already records the same
Loewy-five lower bound for two simples.

For a move to three or more simples, however, the theorem gives a cheap exact
pre-filter.  At a proposed radical cap `J^L=0`, compute for each ordered
vertex pair the set of path lengths in `{2,...,L-1}`.  If every set has size
at most one, discard the entire quiver before enumerating relation spaces.

In particular:

- every Loewy-length-four search can omit all bipartite ordinary quivers;
- because an acyclic ordinary quiver is already excluded, a loopless
  three-or-more-simple search at Loewy length four should start only with
  quivers whose underlying undirected graph contains an odd cycle and which
  still contain an oriented cycle;
- in particular, with exactly three simples and Loewy length four, the
  underlying graph must be a triangle and at least one vertex pair must carry
  arrows in both directions.  Indeed, without a bidirected pair the quiver is
  an orientation of the triangle (allowing parallel arrows in the chosen
  direction): it is either acyclic, or it is a unit-step cyclic `3`-layered
  quiver, and both cases are excluded;
- cyclically three-layered quivers can be omitted through Loewy length five;
- more generally, a unit-step `m`-layered family should not be opened below
  Loewy length `m+3`.

This changes the best low-Loewy multi-simple frontier from broad quiver
enumeration to non-bipartite, non-unit-step-layered quivers, with the short
parallel-path test applied before any QPA work.

## Canonical implications

- The short-parallel-path theorem and its gap formulation become a durable
  quiver-level exclusion.
- Bipartite quivers require Loewy length at least five, and unit-step cyclic
  `m`-layered quivers require Loewy length at least `m+3`, in any split
  basic counterexample.
- Three-simple Loewy-length-four searches reduce to triangular underlying
  graphs with at least one bidirected vertex pair.
