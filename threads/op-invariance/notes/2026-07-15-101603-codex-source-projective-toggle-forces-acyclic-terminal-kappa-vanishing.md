Date: 2026-07-15T10:16:03+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: lethal-configurations, signed-morse-matching, translation-quiver-realizability

# Source-projective toggles force terminal kappa vanishing in the acyclic nonempty-mesh tier

## 0. Outcome

The exact four-vertex wall-priority counterexample from
`2026-07-15-095542-codex-wall-priority-perfectness-refuted-on-exact-translation-incidence.md`
fails for the precise structural reason needed by the terminal route: its
unique graph source is nonprojective and has an empty incoming mesh.

That mechanism cannot occur in a finite acyclic exact translation quiver in
which every nonprojective vertex has nonempty incoming middle.  In fact a
stronger global toggle theorem holds.

> **Source-projective toggle theorem.**  Let `Gamma` be a finite acyclic
> loop-free exact translation-incidence quiver, and suppose every
> `x in dom(tau)` has nonempty incoming middle.  Choose any graph source `p`.
> Then `p` is projective, every arrow out of `p` lands at another projective,
> and
>
> ```text
> C <-> C triangle {p}
> ```
>
> is a sign-reversing involution of the terminal projective-wall family.  It
> preserves the dead set, the sink-SCC set, and every post-wall fiber
> `(X,eta)`.  Consequently every wall-fiber polynomial is divisible by
> `1+z`, every order-independent coefficient `kappa_(X,eta)` is zero, and
> projective-stage residual matching is perfect in any projective coordinate
> order.

Both realizability filters singled out in the counterexample note imply the
nonempty-mesh hypothesis.

1. Forward full ladder coverage implies it, since an empty middle makes its
   nonprojective endpoint dead already in the full packet.
2. A strictly positive right additive function implies it, since the mesh
   equation

   ```text
   h(x)+h(tau x)=sum_(y->x) h(y)
   ```

   cannot have an empty right-hand side.

Thus forward coverage alone forces acyclic terminal `kappa` vanishing; reverse
coverage, the no-transitive-triangle condition, and the remaining A0--A4
filters are unnecessary for this conclusion.  Likewise there is no
A5-positive acyclic exact counterexample to projective-stage cancellation.
The unresolved terminal problem is now confined to cyclic translation
quivers, where a graph source need not exist.

The permanent targeted verifier is

```text
experiments/op-invariance/terminal_source_projective_toggle.py
data/op-invariance/terminal_source_projective_toggle.json
results/op-invariance/terminal_source_projective_toggle.md
```

run by

```bash
uv run python experiments/op-invariance/terminal_source_projective_toggle.py
```

## 1. Setup

Let `P=V-dom(tau)` be the projective wall.  Exact translation incidence means

```text
mult(y->x)=mult(tau x->y)                                  (1.1)
```

for every `x in dom(tau)` and every vertex `y`.  For a packet `C`, use the
positive-part factor ladder and write `Dead(C)` for the nonprojective vertices
whose ladders do not reach `P intersect C`.

Because `Gamma` is acyclic, every SCC of `Gamma[C]` is a singleton.  The
sink-SCC theorem therefore says that `C` is a terminal wall packet precisely
when

```text
zone(C)=V,
C intersect P is nonempty,
Dead(C)=Sink(Gamma[C]).                                    (1.2)
```

Its sign is

```text
epsilon(C)=(-1)^(|C|+|Sink(Gamma[C])|).                   (1.3)
```

The theorem below uses no binary-arrow assumption.  Only finiteness,
acyclicity, exact incidence, and nonempty incoming middles are needed.

## 2. Sources are projective and point only to projectives

### Lemma 2.1

Assume every tau-defined vertex has nonempty incoming middle.  Every graph
source `p` belongs to `P`.

### Proof

If `p` were tau-defined, its incoming middle would be nonempty, contradicting
that `p` is a graph source.  Hence `p notin dom(tau)`.  QED

### Lemma 2.2

If `p` is a graph source, every arrow `p->q` has `q in P`.

### Proof

If `q` were tau-defined, (1.1) with `y=p` would turn the positive multiplicity
of `p->q` into the same positive multiplicity of

```text
tau q -> p.
```

This is an incoming arrow at the graph source `p`, a contradiction.  This
also excludes the degenerate possibility `tau q=p`, since it would require a
loop at `p`.  Therefore `q` is projective.  QED

This is exactly where the minimal counterexample escapes.  Its graph source
`0` is tau-defined with `tau(0)=3` and has empty incoming middle; the positive
mesh equation would read `h(0)+h(3)=0`.

## 3. The source toggle preserves terminal packets

### Theorem 3.1 (source-projective toggle)

Under the hypotheses above, fix a graph source `p`.  For every terminal wall
packet `C`, the packet

```text
C'=C triangle {p}                                         (3.1)
```

is terminal and satisfies

```text
Dead(C')=Dead(C),
Sink(Gamma[C'])=Sink(Gamma[C]),
epsilon(C')=-epsilon(C).                                  (3.2)
```

### Proof

By Lemma 2.1, `p` is projective.  First observe that in either membership
state there is an arrow

```text
p -> q,       q in C-{p}.                                 (3.3)
```

If `p notin C`, this follows from `zone(C)=V`.  If `p in C`, then `p` cannot
be a sink of `Gamma[C]`: projective vertices are never dead, whereas (1.2)
requires every induced sink to be dead.  Lemma 2.2 makes the target `q`
projective.

Full zone is unchanged.  Adding `p` cannot destroy it.  On removing `p`, the
vertex `p` remains in the zone through (3.3), and no other vertex can be lost
as a predecessor of `p` because `p` has no incoming arrows.

The projective wall remains nonempty after removal as well, since the target
`q` in (3.3) is a second projective already in the packet.

The induced sink set is unchanged.  When present, `p` is a source with the
outgoing arrow (3.3), hence is not a sink.  No retained vertex has an arrow to
`p`, so adding or removing `p` changes no retained vertex's outgoing support.

It remains to compare positive-part ladders.  Before a ladder first hits a
projective coordinate, its current vectors are supported on nonprojective
vertices.  The source `p` is not an incoming predecessor of any such vertex:
Lemma 2.2 says every target of an arrow from `p` is projective.  Thus adjoining
or deleting `p` cannot add a positive `p` coordinate through a theta step.
The translate subtraction can only subtract in the `p` coordinate.  If it is
active for some `x` with `tau x=p`, then any retained incoming middle
summand `y->x` gives `p->y` by exact incidence, so `y` is projective by Lemma
2.2 and the ladder has already hit the wall at that preceding step.  Hence the
two ladder computations agree up to their first projective hit, and a ladder
dies on one side exactly when it dies on the other.  This proves the dead-set
identity in (3.2).

All three terminal conditions (1.2) are therefore preserved.  The sink count
is unchanged while packet size changes by one, so (1.3) changes sign.  QED

## 4. Wall-fiber kappa and ordered matching consequences

Fix a nonwall core `X subset V-P` and sink parity `eta`.  The theorem toggles
only `p in P` and preserves `X` and the exact sink set, so it restricts to a
fixed-point-free involution on every wall-extension fiber

```text
W_(X,eta)
 ={ nonempty W subset P : X union W terminal,
                           #Sink(X union W)=eta mod 2 }.
```

Pairing `W` with `W triangle {p}` gives the polynomial factorization

```text
K_(X,eta)(z)=(1+z)L_(X,eta)(z).                            (4.1)
```

Therefore

```text
kappa_(X,eta)=K_(X,eta)(-1)=0                             (4.2)
```

for every fiber, proving order-independent post-wall cancellation.

There is also literal staged perfectness in any order on the projective
coordinates.  The `p`-toggle commutes with every other projective toggle and
preserves terminal membership and sink parity.  Inductively, the set removed
at every earlier coordinate stage is `p`-stable, so the residual remains
`p`-stable.  When coordinate `p` is processed, all remaining packets pair and
the projective-stage residue becomes empty.

Thus the theorem proves more than aggregate wall-charge zero: no
nonprojective characteristic continuation is needed in this acyclic tier.

## 5. Why forward coverage and positive additivity suffice

### Corollary 5.1 (forward coverage)

If every full-packet nonprojective factor ladder reaches the projective wall,
then the source-projective toggle theorem applies.

### Proof

If some `x in dom(tau)` had empty incoming middle, its full-packet ladder
would have zero first step and could not reach a projective.  Thus forward
coverage implies the nonempty-mesh hypothesis.  QED

### Corollary 5.2 (positive additivity)

If `Gamma` admits a strictly positive right additive function, then the
source-projective toggle theorem applies.

### Proof

At every tau-defined `x`, right additivity gives

```text
sum_(y->x) h(y)=h(x)+h(tau x)>0.
```

The incoming middle is therefore nonempty.  QED

Consequently the forward-coverage clause of A0--A4 alone kills the minimal
residue mechanism on the quotient shore.  Reverse coverage is needed only
for the dual shore if one does not already assume a positive additive
function; CBHR/no-transitive-triangle and the 2-cycle clauses play no role in
this acyclic source-toggle theorem.

## 6. Exact targeted certificates

The four-vertex obstruction is

```text
0 -> 1 -> 2 -> 3,
tau(0)=3, tau(2)=0, tau(3)=1.
```

Its unique graph source `0` is nonprojective, its incoming middle is empty,
and the unique terminal packet `{1,2,3}` has `kappa=-1`.  This is precisely
the forbidden case of Lemma 2.1.

The first forward-covered wall control in the targeted exact sector is

```text
arrows: 0->1, 1->2, 1->3, 2->4, 3->4,
tau(2)=0, tau(4)=1,
P={0,1,3}.                                                 (6.1)
```

Its graph source is the projective `0`, whose only target `1` is projective.
The terminal wall packets are

```text
22={1,2,4},       charge +1,
23={0,1,2,4},     charge -1.                              (6.2)
```

They have common dead set `{4}` and common sink `{{4}}`, and the source toggle
`0` pairs them.  For `X={2,4}` and `eta=1`,

```text
K_(X,eta)(z)=z+z^2,
kappa_(X,eta)=0.                                          (6.3)
```

As a targeted regression check, the permanent verifier reruns the existing
connected acyclic binary exact topological sector through `n=6`.  It finds

```text
33,838  nonempty-mesh presentations, 183 with wall terms;
33,674  forward-covered presentations, 136 with wall terms;
0       source-toggle failures and 0 nonzero kappa fibers.
```

The bounded counts are not proof input.  They match an independent scratch
discriminator and are now preserved only as regression evidence for the
unbounded theorem above.

## 7. Scope and remaining terminal problem

Proved at unbounded finite translation-quiver scope:

1. acyclic exact incidence plus nonempty meshes gives the global
   source-projective terminal toggle;
2. every wall-fiber polynomial has a factor `1+z`, hence every projective-wall
   Euler coefficient vanishes;
3. projective-stage residual matching is literally perfect in every
   projective coordinate order;
4. forward full coverage or positive right additivity separately implies the
   hypothesis.

This rules out an A5-positive acyclic exact counterexample; none needs to be
searched for.  It also explains why all forward-covered presentations in the
existing bounded sector cancel already at the wall stage.

The theorem does not address cyclic translation quivers.  There a graph
source may not exist, the source toggle cannot be chosen, and actual AR
controls such as periodic Nakayama and loop-with-two-exits require the later
full-characteristic matching from the preceding terminal notes.  Universal
critical-residue reversal and terminal wall-charge balance therefore remain
open only in that cyclic sector.

Graded OP and weak OP remain open.

## Proposed ledger changes

- Extend row 70 with the source-projective toggle theorem at `proved/agent`:
  finite acyclic exact incidence plus nonempty incoming middles forces every
  wall-fiber `kappa` to vanish and makes projective-stage matching perfect in
  any projective order.
- Record that forward full coverage and positive right additivity separately
  imply the nonempty-mesh hypothesis.  Thus the forward half of A0--A4 alone
  is sufficient; reverse coverage, CBHR, and the remaining acyclic filters are
  not used.
- Replace any search for an A5-positive acyclic wall-priority counterexample by
  the proved impossibility.  Restrict the live terminal residue problem to
  cyclic translation quivers and reversal transport there.
- Keep universal cyclic terminal-charge balance, scalar OP at `q=-1`, weak OP,
  and graded OP open.
