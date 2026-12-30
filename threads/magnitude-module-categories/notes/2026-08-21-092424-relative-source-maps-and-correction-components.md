# Relative source maps remove the rejection-cancellation gap

Date: 2026-08-21T09:24:24+09:00
Agent: Codex (GPT-5)

## Scope

Retain the representation-directed primitive-deletion setup of Claims 3--6.
Thus `B=A/AeA`, `J=AeA`, `H=H_E`, and

```text
L(X)=X/JX,                    R(X)={x in X | Jx=0}.
```

For an entering arrow `M -> Y`, with `M` a `B`-module and `Y` in `H`, put
`p=tau_A^-(M)`.  Claim 4 shows that there is at most one entering arrow
starting at a fixed `M`.  Write

```text
lambda(X)=|L(X)|_oplus.
```

The purpose of this note is twofold.  First, it proves that applying `L` to
an ambient source map requires no subsequent cancellation: the resulting
map is already the minimal relative source map in `B-mod`.  Second, it turns
the remaining arrow--mesh comparison into one sharply constrained graph
obstruction.

## The idempotent quotient is a torsion-free class

The ideal `J=AeA` is idempotent.  Therefore

```text
F={X | JX=0}=B-mod,
T={X | JX=X}
```

is a torsion pair in `A-mod`.  Indeed, `Hom_A(T,F)=0`, and every `X` has the
canonical exact sequence

```text
0 -> JX -> X -> X/JX -> 0
```

with terms in `T` and `F` at the ends.  The maximal torsion-free factor is
exactly `L(X)=X/JX`.

Ringel--Vossieck's relative Auslander--Reiten theorem states that, for an
indecomposable `M` in a torsion-free class, applying the maximal
torsion-free-factor functor to the target of the ambient source map gives
the relative source map itself.  In particular, it is already minimal; see
*Hammocks*, extracted text lines 332--355.  If the resulting source map is
not epic, its cokernel is the reflected ambient translate and the resulting
short exact sequence is the relative almost-split sequence.  If it is epic,
the reflected translate is zero.

## Sourcewise arrow and mesh identities

Let

```text
M -> theta_A^-(M) -> p
```

be the ambient source sequence.  Its middle term is the direct sum of the
targets of the irreducible arrows starting at `M`.  The summands outside `H`
are already `B`-modules, while the unique possible entering summand is `Y`.
The relative theorem gives the minimal `B`-source map

```text
M -> L(theta_A^-(M)).
```

Consequently the number `c_M` of new `B`-irreducible arrows starting at `M`
is

```text
c_M=lambda(Y).                                             (1)
```

Here the right side is read as zero when there is no entering arrow.  There
is no common summand to cancel against `L(p)`.

The same theorem also gives

```text
lambda(p) in {0,1}.
```

It is one precisely when the reflected sequence is a relative almost-split
sequence.  Since the ambient translate `p` lies in `H`, that sequence is a
new `B`-mesh.  Thus, if `r_M` denotes the indicator of a new mesh starting at
`M`,

```text
r_M=lambda(p).                                             (2)
```

Summing (1)--(2) over the entering boundary gives the stronger sourcewise
form of Claim 6:

```text
c_E=sum_(M->Y in X_in) lambda(Y),
r_E=sum_(M->Y in X_in) lambda(tau_A^-(M)),
c_E-r_E=sum_(M->Y in X_in)
          (lambda(Y)-lambda(tau_A^-(M))).                  (3)
```

The dual relative sink-map theorem gives

```text
c_E=sum_(Y->M in X_out) rho(Y),
r_E=sum_(Y->M in X_out) rho(tau_A(M)).                     (4)
```

Thus the cancellation object used in the proof of Claim 6 is zero in this
idempotent torsion-pair situation.  Negative individual gradients remain
possible because a reflected middle term can vanish while the reflected
translate does not.

## The correction-component obstruction

Let

```text
C_E=K_BB-K^B
```

be Claim 5's Schur correction.  Form a bipartite multigraph `G_E` as follows.
It has a row copy and a column copy of every outside indecomposable which
occurs in a nonzero entry of `C_E`.

- For each new quotient irreducible `M -> N`, put a positive edge from the
  row copy of `M` to the column copy of `N`.
- For each new quotient mesh with `tau_B(N)=M`, put a negative edge between
  the same two copies.

Positive parallel edges are retained.  A positive and a negative edge cannot
cancel at one position: that would put `tau_B(N)` as a middle summand of its
own almost-split sequence, impossible in the representation-directed
category.  Hence the positive and negative multiplicities in `G_E` are
exactly `c_E` and `r_E`.

The negative edges form a matching, because Auslander--Reiten translation is
a partial bijection.  Consider one connected component, and let `c`, `r`,
and `v` be its positive-edge multiplicity, number of negative edges, and
number of support vertices.  If `c<r`, then necessarily

```text
v=2r,                     c=r-1,                            (5)
```

the support graph is a tree, every positive entry has multiplicity one, and
the negative matching is perfect.

Indeed, the negative matching gives `v>=2r`.  Connectivity gives at least
`v-1` distinct nonzero positions, while there are at most `c+r<=2r-1`
edges counted with multiplicity.  All inequalities must therefore be
equalities.  Conversely, a component with the structure in (5) has defect
`-1`.

It follows in particular that any component whose negative matching is not
perfect has `c>=r`.  The exact remaining directed obstruction is therefore a
finite alternating correction tree whose new-mesh edges form a perfect
matching and whose new-arrow edges form the complementary tree edges.

The existing exact directed deletion corpus has no such component.  Its
observed correction components have a negative matching covering all but one
support vertex; tree components have defect zero, and each independent cycle
contributes one positive unit.  This observation is diagnostic only.  The
proof still needed is that Iyama's finite rejection ladders, equivalently the
no-hook boundary condition, cannot close at both ends to produce the perfect
negative tree in (5).

## Canonical implications

- Strengthen Claim 6 by the sourcewise and sinkwise identities (1)--(4):
  relative source and sink maps do not require cancellation here.
- Replace the vague noncancellation issue by the exact negative alternating
  tree obstruction (5).
- Keep `c_E>=r_E`, the directed case, and the full magnitude conjecture open.

