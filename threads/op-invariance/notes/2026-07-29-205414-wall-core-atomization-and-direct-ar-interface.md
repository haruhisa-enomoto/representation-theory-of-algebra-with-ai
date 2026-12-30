# Wall cores atomize canonically, and death is a trace/reject boundary defect

Date: 2026-07-29T20:54:14+09:00
Agent: Codex
Type: proof and route synthesis
Strand: direct AR wall balance
Campaign: algebraically closed OP resolution

## 1. Scope

Let `Gamma` be the multiplicity-free Auslander--Reiten quiver of a basic
representation-finite algebra over an algebraically closed field.  The
combinatorial statements below hold more generally for every finite valid
translation quiver in the signed-core setting.

For a nonempty vertex set `C`, let `Dead_Q(C)` be the vertices whose factor
ladders inside `C` do not reach `P cap C`.  Let `cl_C^-(U)` be closure under
predecessors inside `Gamma[C]`, and put

```text
mu_Q(C)
 = sum_{U subseteq Dead_Q(C), cl_C^-(U)=C} (-1)^|U|.
```

The exact signed-core formula assigns `C` the deleted-size contribution

```text
mu_Q(C) x^|C| (1+x)^(n-|C union N^-(C)|).
```

The sink-SCC theorem from
`2026-07-15-091402-codex-terminal-wall-charge-sink-scc-collapse-and-a3-internal-cancellation.md`,
independently reproved in note `2026-07-15-092447`, says that

```text
mu_Q(C) != 0
```

exactly when every sink strongly connected component of `Gamma[C]` contains
a dead vertex and no dead vertex lies in a nonsink component.  In that case
`mu_Q(C)=(-1)^s`, where `s` is the number of sink components.  This theorem
was previously used only for the terminal `x=-1` charge; here it is used at
all grades through the signed-core formula.

## 2. Canonical atomization theorem

Call a Q-core `B` an **atom** when `Gamma[B]` has a unique sink SCC and
`mu_Q(B)=-1`.  Equivalently, at least one dead vertex lies in that sink SCC
and every dead vertex lies there.  Any dead vertex in the sink has
predecessor closure equal to all of `B`.

### Theorem

Suppose `mu_Q(C) != 0`, and let `S_1,...,S_s` be the sink SCCs of
`Gamma[C]`.  Define the predecessor basin

```text
B_j = {y in C : y has a directed path in Gamma[C] to S_j}.
```

Then:

1. `C = B_1 union ... union B_s`;
2. each `B_j` is predecessor-closed inside `C`;
3. `S_j` is the unique sink SCC of `Gamma[B_j]`;
4. `Dead_Q(B_j)=Dead_Q(C) cap S_j`, so `B_j` is an atom;
5. the family `{B_1,...,B_s}` is uniquely determined by `C`;
6. `mu_Q(C)=prod_j mu_Q(B_j)=(-1)^s`; and
7. the boundary support is the union of the atom supports:

```text
C union N^-(C)
 = union_j (B_j union N^-(B_j)).
```

The dual assertions hold for S-cores, using source SCCs and successor
basins.

### Proof

Every vertex of a finite condensation DAG reaches a sink, proving (1).
If `y->z` with `z in B_j`, then `y` also reaches `S_j`, proving (2).
Every component of `Gamma[B_j]` reaches `S_j`, while a different sink SCC of
`Gamma[C]` cannot reach `S_j`; hence (3).

For `y in B_j`, every predecessor of `y` inside `C` also belongs to `B_j`.
Thus the predecessor cone of `y` is identical whether computed in `B_j` or
in `C`.  Ancestor-cone locality of factor ladders therefore gives

```text
y in Dead_Q(B_j) iff y in Dead_Q(C).
```

The sink-SCC theorem for `C` places all dead vertices in the `S_i`, and only
`S_j` belongs to `B_j`.  Moreover `S_j` contains a dead vertex.  This proves
(4), and the sink-SCC formula gives `mu_Q(B_j)=-1`.

The sink components of `C` and their predecessor basins are intrinsic, so
(5) follows.  The same formula gives (6).  Finally,
`N^-(union_j B_j)=union_j N^-(B_j)`, proving (7).  Reversal gives the dual
statement.

## 3. Direct module-theoretic meaning of death

Let `K=ind A-C`, and write `[K](X,Y)` for the maps which factor through
`add K`.  For a module `X`, set

```text
t_K(X) = sum of images of maps from add K to X,
r_K(X) = intersection of kernels of maps from X to add K.
```

Let `P_i=e_iA` and `I_i=D(Ae_i)` be the projective and injective associated
with the same simple.  Evaluation gives the natural perfect pairing

```text
Hom(P_i,X) x Hom(X,I_i) -> k.
```

There are natural isomorphisms

```text
Hom(P_i,X)/[K](P_i,X)
  ~= Hom(P_i, X/t_K(X)),

D(Hom(P_i,X)/[K](P_i,X))
  ~= Hom(X/t_K(X), I_i),

Hom(X,I_i)/[K](X,I_i)
  ~= Hom(r_K(X), I_i),

D(Hom(X,I_i)/[K](X,I_i))
  ~= Hom(P_i, r_K(X)).
```

For the first line, the maps `P_i->X` factoring through `add K` are exactly
the maps whose images lie in `t_K(X)`: projectivity of `P_i` lifts such a map
through a finite evaluation epimorphism from `add K` onto the trace.  The
second line is evaluation duality.

For the third line, maps through `add K` kill `r_K(X)`.  Conversely, choose
finitely many maps from `X` to `add K` whose joint kernel is `r_K(X)`.  They
embed `X/r_K(X)` into an object of `add K`; injectivity of `I_i` extends any
map from this quotient to `I_i`, so every map killing `r_K(X)` factors
through `add K`.  The fourth line is again evaluation duality.

Consequently the ladder notions are exactly

```text
X is Q-dead in C  iff t_K(X)=X iff X in Fac(add K),
X is S-dead in C  iff r_K(X)=0 iff X in Sub(add K).
```

Thus a Q wall atom is a terminal predecessor basin in which quotient-trace
saturation occurs at the unique sink and nowhere earlier.  An S wall atom is
the dual initial basin in which the joint reject vanishes at the unique
source and nowhere later.

## 4. What this changes, and what remains

There are no genuinely higher or irregular core weights: every nonzero core
is a canonical compatible union of weight-`-1` atoms, and its sign is their
product.  Composite cores remain relevant because their predecessor basins
may overlap.  Accordingly

```text
x^|C| (1+x)^(n-|C union N^-(C)|)
```

is a union weight, not the product of the separate atom weights.  Equality of
the two one-atom generating polynomials alone therefore does not yet imply
graded OP.

The exact remaining direct-AR problem is the **wall-atom compatibility
identity**: prove that the union-weighted signed system of compatible Q atoms
whose union meets the projective wall has the same polynomial as the
source-basin system whose union meets the injective wall.  Such a system may
contain bulk atoms, but at least one atom carries the wall contact.  The
projective--injective evaluation pairing above supplies a canonical duality
of the boundary factor spaces, while the missing step is to transport the
coordinate atom and its overlap/compatibility data.  This target uses actual
trace, reject, and almost-split structure; it does not invoke covering theory,
the representation-directed Coxeter proof, or a valued lift.

## Canonical implications

- Reactivate the independently proved sink-SCC formula at all grades, as an
  input to the current signed-core route.
- Replace the vague composite wall-core problem by the canonical
  union-of-atoms compatibility identity.
- Keep the direct algebraically closed AR route focused on trace/reject wall
  atoms; arbitrary-field and arbitrary-translation-quiver generalizations
  are not prerequisites.
