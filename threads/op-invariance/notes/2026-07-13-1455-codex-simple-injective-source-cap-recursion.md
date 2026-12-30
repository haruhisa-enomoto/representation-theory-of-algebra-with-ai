Date: 2026-07-13 14:55 JST
Agent: codex
Type: proof

# A simple-injective source cap multiplies both OP profiles by `[3]_q`

## 0. Outcome

There is a natural two-sided recursive theorem behind the matched rows in
the four-vertex fork example.

Let `B=kQ/I` be a split basic finite-dimensional algebra, use finite-
dimensional **right** modules, and let `v` be a source of `Q`.  Adjoin a new
source `0` and one arrow

```text
a:0 -> v,
```

retain the relations `I`, and impose

```text
a beta=0                    for every arrow beta:v->w.       (0.1)
```

Write the resulting algebra as `Cap_v(B)`.  Equivalently, the new
indecomposable projective `P_0` has radical the simple injective `B`-module
`S_v`, and that radical is annihilated by `rad B`.

> **Source-cap recursion theorem.**  If `B` is representation-finite, then
> `A=Cap_v(B)` is representation-finite and there are ranked-lattice
> isomorphisms
>
> ```text
> L_Q(A) isomorphic to L_Q(B) x C_3,
> L_S(A) isomorphic to L_S(B) x C_3.                       (0.2)
> ```
>
> Consequently
>
> ```text
> R_Q(A;q)=[3]_q R_Q(B;q),
> R_S(A;q)=[3]_q R_S(B;q),                                (0.3)
> ```
>
> and `A` satisfies OP if and only if `B` satisfies OP.

The two prefix rows are different:

```text
Q row: (S_0,P_0),             S row: (S_v,P_0).           (0.4)
```

Thus this is an honest matched quotient/submodule peel.  It is not a
restatement of OP for `A`: the residual algebra `B` has exactly two fewer
indecomposables, and the two lattice products in `(0.2)` are proved
independently of any profile equality.

The theorem gives a class beyond Nakayama and linearly oriented type `A`.
For example, start with any Dynkin algebra `B=kQ`, choose a source `v`, and
cap it.  Then OP for `B` gives OP for the connected usually nonhereditary
algebra `Cap_v(B)`.  Taking `Q` of type `E_6`, with its trivalent vertex `v`
a source and with an inward turn on a longer arm, gives an example whose
new Gabriel graph has a vertex of degree four and another vertex of
indegree two.  It is therefore neither Nakayama, a quotient of a Dynkin
path algebra, nor in the in-degree-one branch class, while the theorem gives

```text
R_Q(A;q)=R_S(A;q)=[3]_q P_{W(E_6)}(q).                    (0.5)
```

The proof is elementary but is exactly the kind of whole-row cancellation
suggested by Iyama's rejection machinery: the common projective-injective
`P_0` is one-point rejectable, while the uniform enumerative factor appears
only after adjoining the appropriate neighboring simple on each side.

## 1. Right-module convention and the indecomposable decomposition

A right module over a bound quiver is written as a representation in the
displayed arrow direction.  Thus an `A`-module `M` consists of a `B`-module
`N`, a vector space `M_0`, and a linear map

```text
f=M_a:M_0 -> N_v
```

whose image is contained in

```text
K(N)=intersection_(beta:v->w) ker(N_beta).                (1.1)
```

Since `v` is a source, the right `B`-module `S_v` is injective: there are no
nontrivial paths ending at `v`.  The subspace `K(N)` is precisely the
largest submodule of `N` supported at `v`, hence is a sum of copies of
`S_v`.  Injectivity splits it.  Therefore

```text
N isomorphic to S_v^r direct_sum N',        K(N')=0.      (1.2)
```

The relation `(0.1)` says that `f` lands in the first summand.  After bases
are chosen, the linear map `M_0 -> k^r` is a direct sum of identity, kernel,
and cokernel blocks.  As an `A`-module this gives

```text
M isomorphic to
N' direct_sum P_0^t direct_sum S_0^u direct_sum S_v^s.    (1.3)
```

Here `P_0` is the representation `k --1--> k` on `0->v`, with all outgoing
maps from `v` zero.  Since `S_v` is already a `B`-module, `(1.3)` proves

```text
ind A = ind B disjoint_union {S_0,P_0}.                   (1.4)
```

In particular, representation-finiteness is preserved and exactly two
indecomposables are added.  This argument is valid over any field for which
the displayed split bound-quiver presentation is used.

## 2. The quotient row, including direct sums

The only nonzero factor relation inside the two new coordinates is

```text
P_0 ->> S_0.                                               (2.1)
```

There is no nonzero map from `S_0` or `P_0` to an inflated `B`-module.  For
`P_0`, commutativity at `a` forces the component at `v` to be zero once the
target has zero component at `0`; the assertion for `S_0` is immediate.
Conversely, a direct sum of inflated `B`-modules has zero component at `0`
and cannot surject onto either new module.

These observations include arbitrary direct sums.  If an indecomposable
factor target lies in `ind B`, every map from the new row has zero image.
If the target is `P_0`, covering its vertex-`0` component requires a
`P_0` summand; `S_0` has no nonzero map to `P_0`.  If the target is `S_0`,
it is generated exactly by `S_0` or `P_0`.

Hence every quotient-closed fiber over `L_Q(B)` consists of exactly

```text
empty,             {S_0},             {S_0,P_0}.          (2.2)
```

Union with these prefixes proves the first isomorphism in `(0.2)`.  This is
also the simple-top row theorem of
`2026-07-13-0930-codex-rejective-row-multiplier-and-chain-counterexample.md`
in its cleanest two-object form: the only indecomposables containing `S_0`
are the local modules `S_0,P_0`.

## 3. The submodule row and the direct-sum kernel audit

The S row is

```text
H={S_v,P_0},                    S_v -> P_0.               (3.1)
```

Put

```text
U=ind B minus {S_v},            V={S_0} union U.          (3.2)
```

We first record the injective-simple cancellation inside `mod B`.

### Lemma 3.1

The coordinate `S_v` is an independent Boolean factor of `L_S(B)`:

```text
L_S(B) isomorphic to L_S(add U) x C_2.                    (3.3)
```

#### Proof

If `S_v` embeds into a direct sum of objects of `U`, injectivity makes the
embedding split, contradicting Krull-Schmidt.  Conversely, suppose an
indecomposable `X in U` embeds into

```text
Y direct_sum S_v^r,             Y in add U.               (3.4)
```

The kernel of the projection `X -> Y` is a submodule of `S_v^r`.  If it is
nonzero, then `X` contains `S_v` as a submodule.  This inclusion splits
because `S_v` is injective, forcing the indecomposable `X` to be `S_v`, a
contradiction.  Thus the projection to `Y` is already monic.  This proves
the direct-sum-safe Boolean product.  QED.

Now consider maps from an inflated `B`-module `X` to `P_0`.  Every such map
has image in the radical `S_v` of `P_0`; the source has zero component at
`0`.  Thus, for `X in U`, an alleged monomorphism

```text
X -> Y direct_sum S_v^p direct_sum P_0^q,
Y in add V,                                                   (3.5)
```

can be viewed as a map to `Y direct_sum S_v^(p+q)`.  As in Lemma 3.1, the
kernel of its projection to `Y` would give an `S_v` submodule of `X`.
Hence the projection is monic and the row does not help cogenerate `X`.
For `X=S_0`, there are no maps from `S_0` to either `S_v` or `P_0`, so the
same conclusion is immediate.

In the other direction, neither row object is forced by `V`:

* an embedding of `S_v` into a sum of `U`-objects would split in `mod B`,
  and there is no map `S_v -> S_0`;
* if `P_0` embedded into a sum of `V`-objects, restriction to its radical
  would embed `S_v` into a sum of `U`-objects, again impossible.

Finally, the submodules of `P_0` are exactly `0,S_v,P_0`.  In a monomorphism
from `P_0` to a direct sum of row objects, some `P_0` coordinate must be
invertible; and a monomorphism from the simple `S_v` has a monic row
coordinate.  Thus arbitrary direct sums create no internal relation beyond
the prefix chain.

We have proved that every S-closed fiber over `V` is precisely

```text
empty,             {S_v},             {S_v,P_0}.          (3.6)
```

Therefore

```text
L_S(A) isomorphic to L_S(V) x C_3.                        (3.7)
```

This is a simple-socle row, but it is slightly sharper than the
composition-exclusive dual criterion in the 0930 note: other `B`-modules
may contain `S_v` as a composition factor.  What makes the row independent
is that `S_v` is injective in `mod B`, so it cannot occur as a submodule of
an indecomposable outside the row.

## 4. Identification of the different residual coordinate set

The Q residual is literally `ind B`.  The S residual `V` instead replaces
`S_v` by `S_0`.  These are different coordinate sets, as already seen in
the four-vertex audit.

The replacement nevertheless preserves the ranked submodule-closure
lattice.  Inside `V`, the coordinate `S_0` is completely free: inflated
`B`-modules have zero vertex-`0` component, no such module embeds into a
sum using `S_0`, and `S_0` does not embed into their sum.  Hence

```text
L_S(V) isomorphic to L_S(add U) x C_2.                    (4.1)
```

Comparing `(4.1)` with Lemma 3.1 gives a concrete rank-preserving
isomorphism

```text
L_S(V) isomorphic to L_S(B):
replace the free coordinate S_0 by S_v.                   (4.2)
```

Combining `(3.7)` and `(4.2)` proves the second isomorphism in `(0.2)`.
The two polynomial identities `(0.3)` and the OP equivalence follow by
cancellation of the nonzero polynomial `[3]_q` in `Z[q]`.

This residual identification is the substantive two-sided matching datum.
Merely finding equal-length prefix rows would not prove it.

## 5. The four-vertex branching control

Take

```text
B=k(1->2, 1->3),              v=1.                       (5.1)
```

Then `Cap_1(B)` is

```text
0 -> 1 -> 2,                 1 -> 3,
```

with both paths starting at `0` killed.  The theorem gives

```text
Q row: (S_0,P_0),             S row: (S_1,P_0),
R_Q(A;q)=R_S(A;q)=[3]_q[2]_q[3]_q[4]_q.                  (5.2)
```

This agrees with the independent exact Horn/direct-sum audit in
`2026-07-13-0933-codex-non-nakayama-prefix-peel-independent-audit.md`.
That audit explicitly includes the essential S-side multi-source rule

```text
{M_12,M_13} => P_1
```

coming from `P_1 -> M_12 direct_sum M_13`; it lies wholly inside the
residual and therefore does not disturb the row product.  The full profile
is

```text
(1,4,9,14,16,14,9,4,1).                                  (5.3)
```

The example is connected and non-Nakayama because
`rad P_1=S_2 direct_sum S_3`.

## 6. Iyama/rejective interpretation and scope

The relevant source is O. Iyama, *Rejective subcategories of artin algebras
and orders*, in the searchable TeX

```text
references/items/papers/iyama-rejective-subcategories/source/CHAIN.tex.
```

The exact points are:

* right/left rejective means monic-right/epic-left approximation
  (`CHAIN.tex`, lines 519--525);
* right rejective is factor-closed and left rejective is submodule-closed,
  with the right approximation constructed from the sum of **all** images
  (`CHAIN.tex`, lines 534--538);
* a one-point complement is two-sided rejectable exactly at a
  projective-injective (`CHAIN.tex`, lines 669--675);
* complete total one-sided rejective chains exist under very broad closure
  hypotheses (`CHAIN.tex`, lines 838--846).

In the source cap, `P_0` is projective-injective, so Iyama identifies its
one-point rejection canonically.  But the profile factor is not obtained by
treating that one rejection as an independent `[2]_q` toggle.  The exact
rows are the two-object chains `(0.4)`, and their uniform fibers require the
direct-sum image/kernel arguments above.  This is consistent with the
`kA_2` counterexample in the 0930 note: cosemisimple rejectivity alone does
not imply any multiplier.

The theorem is a genuine recursive class constructor.  It may be iterated
at any source of the current algebra; each cap adds two indecomposables and
one factor `[3]_q`.  Starting from any already proved OP algebra yields a
new proved OP algebra.  No assertion is made that every rejective row, every
one-point extension, or every simple-injective extension has this form:
the radical-killing relation `(0.1)` is load-bearing.

## Proposed ledger changes

None without owner instruction.  The source-cap recursion theorem is
`proved/agent`; the four-vertex control is independently audited in the
0933 note.  General OP remains open.
