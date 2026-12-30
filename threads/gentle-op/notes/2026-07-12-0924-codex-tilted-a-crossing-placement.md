Date: 2026-07-12 09:24 JST
Agent: codex
Type: proof

# The two-axis family is already tilted of Dynkin type `A`

## Outcome

The two-parameter crossing family proved OP-positive in
`2026-07-12-0816-codex-two-axis-crossing-identity.md` is not merely a
shape-defined family somewhere among iterated tilted algebras.  Every member
is a **tilted algebra of Dynkin type `A`**.  Consequently the earlier formula
gives a nontrivial infinite tilted-`A` theorem:

```text
R_Q(A_{m,n};q)=R_S(A_{m,n};q)

 = [m+n+2]!_q
   ( [m+3]_q[n+3]_q
     -q^4[m+1]_q[n+1]_q
     +q^3[m+2]_q[n+2]_q )                 (0.1)
```

for all `m,n>=1`.  Here `A_{m,n}` has `m+n+3` simples, so it is tilted of
type `A_{m+n+3}`.

This placement is also diagnostically sharp.  At `m=n=1`, (0.1) is the
non-palindromic crossing profile.  Thus quotient-closed profiles of tilted
type `A` need not be palindromic, and a fixed-root-window/inversion-trace
model cannot prove the full tilted class.  Conversely, the minimal adjacent
crossing tree of the 08:40 notes is **not** tilted: one of its four-vertex
directed paths has two consecutive zero relations, exactly Assem's forbidden
`G_4` configuration.  It remains iterated tilted of type `A`.

The named target

```text
all tilted algebras of Dynkin type A
```

therefore sits strictly between the positive family (0.1) and the repeated-
boundary obstruction.  No proof for that full named class is claimed here.

## 1. Exact source criterion

Ibrahim Assem, *Tilted algebras of type `A_n`*, Communications in Algebra
10 (1982), 2121--2139, gives a necessary and sufficient bound-species
criterion.  The local extracted text is

```text
references/derived/text/assem-tilted-algebras-type-An.txt:38-88
```

and the diagrams omitted by plain-text extraction are retained in

```text
references/derived/pages/tilted-algebras-of-type-An_p2.png
references/derived/pages/tilted-algebras-of-type-An_p3.png.
```

Over an algebraically closed field, the relevant clauses say:

1. the underlying graph is a tree;
2. all relations are zero relations of length two;
3. every vertex has at most four neighbors;
4. a four-valent vertex has two arrows in and two arrows out, with the two
   crossed length-two compositions zero;
5. a three-valent mixed vertex has the displayed single zero turn; and
6. there is no full path `G_t`, `t>=4`, having a zero relation at both ends
   oriented in the same direction along the path and no intervening relation.

The same paper states that clauses 1--5 (its `(a1)`--`(a6)`, with the local
diagrams counted separately) characterize iterated tilted type `A`; the last
`G_t` exclusion is precisely the extra tilted condition.  This distinction
is visible in the extracted source at lines 81--88.

## 2. Placement of `A_{m,n}`

Recall the presentation

```text
x --a--> v --c_1--> ... --c_m--> c_m,
y --b--> v --d_1--> ... --d_n--> d_n,

a d_1=0,                 b c_1=0.                    (2.1)
```

There are no other relations.  We check Assem's clauses directly.

- The underlying graph is a tree on `m+n+3` vertices.
- The presentation is split and both relations in (2.1) have length two.
- Only `v` is four-valent.  It has incoming arrows `a,b`, outgoing arrows
  `c_1,d_1`, zero crossed composites `a d_1,b c_1`, and live straight
  composites `a c_1,b d_1`.  This is exactly the displayed four-valent
  configuration on source page 2.
- Every remaining vertex has degree at most two.
- A simple path cannot contain both zero relations: doing so would require
  passing through `v` twice.  Hence no forbidden `G_t` occurs.

Assem's theorem therefore identifies `A_{m,n}` as tilted of type
`A_{m+n+3}`.  Combining this with the direct-sum-audited proof of (0.1) in
the 08:16 note proves the announced infinite tilted-`A` subclass theorem.

## 3. The named first-contact failures

### 3.1 Non-palindromicity occurs inside tilted `A`

For `m=n=1`, (0.1) has coefficient vector

```text
(1,5,14,30,51,71,83,82,69,49,29,14,5,1).             (3.1)
```

The complementary coefficients in degrees `3` and `10` are `30` and `29`.
Thus tilted type `A` does not force palindromicity.  In particular the
fixed-positive-root-window construction ruled out abstractly in
`2026-07-12-0905-codex-heart-mutation-and-root-trace-obstruction.md`
already fails on a tilted algebra, not only after several iterated tilts.

### 3.2 Adjacent crossings cross the tilted/iterated boundary

In the adjacent-crossing tree use the path

```text
1 --a--> v --e--> w --h--> 6,

a e=0,                   e h=0.                       (3.2)
```

This is Assem's `G_4`: two consecutive length-two zero relations oriented
the same way.  Hence the algebra fails the last tilted clause.  It still
satisfies the iterated-tilted clauses, as already recorded in the gentle-tree
classification note.

This explains why the repeated full-`A3` boundary in the 08:40 notes is a
natural first obstruction just outside tilted type `A`.  It does **not**
complete a tilted-`A` proof: hereditary `1->2<-3` itself lies in the tilted
class and already has the six-state rank mismatch of the 08:20 note.  The
absence of `G_t` removes one obstruction but does not manufacture the global
cancellation.

## Proposed ledger changes

- Record (0.1) as a proved/agent infinite subclass theorem **inside tilted
  algebras of Dynkin type `A`**, using Assem's exact characterization for the
  named placement.
- Add the non-palindromic `A_{1,1}` profile as a warning that tilted-`A`
  quotient profiles are not fixed-root-window traces.
- Refine the named frontier to all tilted type `A`; record that the adjacent
  crossing is excluded by the precise `G_4` condition, but that the
  hereditary fork still forbids a bounded linewise gauge.
