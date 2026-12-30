# Ordered Ext elimination and the need to extract direct summands

Date: 2026-09-05T14:55:07+09:00
Agent: codex
Status: proved/agent. The four specified example computations are
verified-computationally over `GF(2)` and `Q`. No claim of novelty.

Let `A` be a finite-dimensional algebra over any field. All modules below
are finite-dimensional right modules. Put `T=D(A)_A` and suppose
`pd(T)=id(_A A)=n<infinity`. The general Gorenstein symmetry conjecture
remains open.

The previous [cotilting repair](2026-09-05-135033-cotilting-repair-and-finite-window-symmetry.md)
proves that symmetry is equivalent to the existence of a finite left
`B`-approximation of `A_A`, where `B=T^{perp>0}`. In particular an exact
`0->A->E->G->0` with `E` in `B` and `Ext^1(G,B)=0` suffices.
Here we construct such sequences under an explicit acyclicity condition,
weaken the earlier injective-resolution bounds, and isolate a concrete
obstruction to extending the same construction without taking summands.

## 1. A finite ordered construction

For a finite family `C_1,...,C_s`, put

```text
B_C = {N : Ext^1(C_i,N)=0 for every i},
h_ij = dim_k Ext^1(C_i,C_j),
e_i  = dim_k Ext^1(C_i,M).
```

Define a directed graph with an edge `j -> i` when `h_ij>0`. This
orientation records that an extension with quotient `C_j` can create an
obstruction measured by `Ext^1(C_i,-)`. A loop counts as a directed cycle.
Let `R` be the vertices reachable from some `i` with `e_i>0`, including
paths of length zero.

**Lemma 1.** If the induced graph on `R` is acyclic, there is an exact
sequence `0->M->E->G->0`, with `E` in `B_C` and `G` finitely filtered by
the `C_i` with `i` in `R`. The map `M->E` is a left `B_C`-approximation.

**Proof.** Order `R` topologically and start with `M_0=M`. At the step
for vertex `j`, take a basis of `Ext^1(C_j,M_current)` and its universal
extension

```text
0 -> M_current -> M_next -> C_j^m -> 0,
m = dim_k Ext^1(C_j,M_current).
```

The boundary map `Hom(C_j,C_j^m)->Ext^1(C_j,M_current)` is onto: the
coordinate inclusions yield the chosen basis. Acyclicity gives
`Ext^1(C_j,C_j)=0`, so `Ext^1(C_j,M_next)=0`.

For every vertex `i` already processed, `h_ij=0`, since an edge `j->i`
would contradict the order. Thus its previously zero obstruction remains
zero, by the long exact sequence. For every vertex outside `R`, the
initial obstruction is zero and there is no edge from `R` to that vertex;
the same argument preserves its vanishing. After at most `|R|` steps all
the groups vanish. The composite monomorphism has the asserted filtered
cokernel. For `N` in `B_C`, induction over that filtration gives
`Ext^1(G,N)=0`, which is exactly the lifting property needed for the
approximation. QED.

The lemma has an explicit size bound. Restrict `H=(h_ij)` and `e` to
`R`; the nonnegative integer matrix `H` is nilpotent. If `m_i` are the
actual multiplicities in the ordered construction, then

```text
m <= (I + H + ... + H^(|R|-1)) e =: b,
dim_k E <= dim_k M + sum_(i in R) b_i dim_k C_i.
```

Indeed, an extension by `C_j^m` increases any remaining obstruction by
at most `m h_ij`. Induction in the topological order proves the displayed
inequality. This supplies a finite bound for this construction, not a
bound in the cyclic case.

## 2. Apply the construction to the cogenerator syzygies

Assume `n>=1`. Choose one representative of each indecomposable summand
occurring in

```text
T, Omega T, ..., Omega^(n-1) T,
```

and call this finite family `S`. Zero modules and repeated isomorphism
classes are omitted. Dimension shifting gives

```text
S^{perp 1} = T^{perp>0} = B.
```

**Theorem 2.** Form the graph and the reachable set of Lemma 1 with
`C=S` and `M=A_A`. If the reachable graph is acyclic, then
`id(A_A)=n`. In particular acyclicity of the entire graph suffices.

**Proof.** Lemma 1 constructs a finite left `B`-approximation of `A_A`.
The repaired cotilting criterion proves that `id(A_A)<infinity`; equality
with `n` follows from equality of the two finite self-injective dimensions.
QED.

Consequently a counterexample necessarily has a directed cycle reachable
from a nonzero `Ext^1(S_i,A)`. This is a necessary condition on a
counterexample, not a sufficient one. Section 5 gives a Gorenstein algebra
whose graph has a reachable loop.

At `n=2`, the injectives themselves have no outgoing dependency edges.
Thus all possible cycles lie among the indecomposable summands of
`Omega T`; these summands have projective dimension at most one. Splitting
the syzygies is important: a decomposable syzygy can have self-extensions
arising solely from a one-way Ext between its different summands.

### Allowing further modules

The construction need not use only the original family. If every `C_i`
is a direct summand of a finite extension of members of `S`, then
`Ext^1(C_i,B)=0`. If, in addition, every member of `S` is finitely filtered
by the `C_i`, then `C^{perp 1}=B`. Lemma 1 and Theorem 2 therefore apply
to this new family too. Both conditions have finite witnesses: exact
sequences, filtrations and splittings. No symmetry hypothesis is used to
admit these extra modules.

## 3. A weaker finite condition on the injective coresolution

Write the minimal left injective coresolution as
`0->_A A->I^0->...->I^n->0`, with `n>=1`.

**Corollary 3.** Gorenstein symmetry holds if

```text
Ext_A^q(I^j,A)=0  whenever 0<=j<=n-2 and j+2<=q<=n.
```

For `n=1` the condition is empty. In particular the earlier sufficient
condition `pd(_A I^j)<=j+1` is recovered, as is
`domdim(A)>=n-1`.

**Proof.** Dualizing, let `P_j=D(I^j)` in the right projective resolution
of `T`. The hypothesis is `Ext^q(T,P_j)=0` for `q>j+1`; degrees above
`n` vanish automatically. Put `B_j=Omega^j T`. Induction along
`0->B_(j+1)->P_j->B_j->0`, starting with the injective `B_0=T`, gives

```text
Ext^q(T,B_j)=0 for q>j,  0<=j<=n-1.
```

For `a>=b`, dimension shifting now gives
`Ext^1(B_a,B_b)=Ext^(a+1)(T,B_b)=0`. Use the finite family
`B_(n-1),...,B_0` in Lemma 1. Any possible dependency moves to a strictly
smaller syzygy degree, so its graph is acyclic. Its right Ext-orthogonal
category is `B`; the conclusion follows. QED.

Equivalently, one can kill levels `n,n-1,...,1` successively with
quotients `Omega^(n-1)T,...,T`. The preceding vanishing ensures that a
killed higher degree does not return. The repaired approximation theorem
removes the earlier restriction of this extension argument to `n=2`.

## 4. Splitting a syzygy improves the earlier criterion

Take, over any field,

```text
A=k(1 --a--> 2 --b--> 3, 1 --c--> 3)/(ab).
```

Let `P_i`, `I_i`, and `S_i` denote the projective, injective, and simple
right modules at vertex `i`. The simple projective dimensions are
`2,1,0`. Direct inspection of the injective projective covers gives

```text
Omega I_1 = S_2 + S_3,
Omega I_2 = S_3,
Omega I_3 = S_2 + S_3.
```

Among `S_2,S_3`, the only nonzero first Ext is
`Ext^1(S_2,S_3)=k`. There are no dependency edges out of an injective,
so the full graph for `{I_1,I_2,I_3,S_2,S_3}` is acyclic. Theorem 2
applies.

Nevertheless `Ext^1(Omega I_3,Omega I_3)=k`. Since
`Ext^1(Omega I_i,Omega I_j)=Ext^2(I_i,P(I_j))` at `n=2`, the earlier
condition `Ext^2(T,P(T))=0` fails. Thus decomposing the correcting modules
extends the criterion beyond the vanishing condition of Corollary 3;
it also covers the example that failed the preceding projective-dimension
window. This algebra was already known to be Gorenstein from its finite
global dimension; the point here is the strict difference between the
criteria.

## 5. A genuine cycle requires more than finite extensions

Now take

```text
A=k(1 --a--> 2, 2 --b,c--> 3)/(ac).
```

It has dimension seven. The right simple projective dimensions are again
`2,1,0`, so it is Gorenstein of dimension two. Define `M` by dimension
vector `(0,1,1)` and arrow maps `b=1`, `c=0`. Its projective resolution is

```text
0 -> P_3 --c--> P_2 -> M -> 0.
```

The injective syzygies are
`Omega I_1=M`, `Omega I_2=S_3`, and `Omega I_3=S_3^2`.
Compatibility with `b=1` gives `End(M)=k`, so `M` is indecomposable.
The displayed resolution gives

```text
Ext^1(M,M)=k,
Ext^1(M,P_i)=k for i=1,2,3,
Ext^2(M,-)=0.
```

Thus `Ext^1(M,A)=k^3`, and the canonical dependency graph has a reachable
loop at `M`. Even the vanishing of all second Ext from `M` does not
remove this first-Ext obstruction.

**Proposition 4.** Put `S={I_1,I_2,I_3,M,S_3}` and `B=T^{perp>0}` for
this algebra. There is no exact `0->A->E->G->0` with `E` in `B` and
`G` finitely filtered by `S`.

**Proof.** Set `d(N)=dim_k Ext^1(M,N)`. This quantity cannot decrease
under an extension `0->N->N'->C->0` with `C` in `S`:

- If `C` is injective, use `M=Omega I_1` to identify `Ext^1(M,-)`
  with `Ext^2(I_1,-)`. The latter is unchanged by an extension with
  injective quotient, since `Ext^1(I_1,C)=Ext^2(I_1,C)=0`.
- If `C=S_3`, the sequence splits, and `d(N')=d(N)+1`.
- If `C=M`, the long exact sequence gives
  `d(N')=d(N)+1-rank(delta)>=d(N)`, since the boundary map has domain
  `End(M)=k` and `Ext^2(M,N)=0`.

Lift a filtration of `G` to `E`. Induction gives `d(E)>=d(A)=3`, whereas
`E` in `B` would give `Ext^1(M,E)=Ext^2(I_1,E)=0`, hence `d(E)=0`.
This is a contradiction.
QED.

This refutes the unrestricted finite-extension recipe, not GSC. It is
stronger than the failure of a particular order of universal extensions:
every finite filtration by the original modules has the obstruction.

### An explicit summand removes the obstruction

There is an exact sequence

```text
0 -> M -> P_1 direct-sum S_2 -> I_2 -> 0.
```

Using bases `a` and `z` at vertex 2 of `P_1 direct-sum S_2`, the inclusion
sends the vertex-2 basis of `M` to `a+z` and its vertex-3 basis to `ab`.
The quotient has dimension `(1,1,0)` with nonzero arrow `a`, so it is
`I_2`. This also checks the sequence in characteristic two.

Its middle term is an extension of two members of `S`. Taking the direct
summand `S_2` therefore proves `Ext^1(S_2,B)=0`, without assuming GSC.
Now `S_1=I_1`, `S_2`, and `S_3` form an allowed family. Every original
member is filtered by these simples, and their dependency graph is
acyclic. Lemma 1 constructs the approximation with this family.

Thus extension followed by extraction of a direct summand can succeed
where every finite extension using the original summands fails. The
unresolved general step is to control these additional modules in the
presence of cycles. No argument here proves that such a finite replacement
family always exists, and no equivalence with that stronger requirement
is asserted.

## 6. Exact computational checks

The [example verifier](../../../experiments/gorenstein-symmetry-proof/verify_ext_graph_examples.py)
uses QPA for quotient algebras, projective covers, syzygies, Ext, pushouts,
module isomorphisms, and the resulting approximation maps. It checks the
two presentations separately over `GF(2)` and `Q`, not an enumeration
of algebras. The written proofs in sections 4--5 establish the
arbitrary-field statements.

The first construction gives `E=I_2^3 direct-sum I_3^3`, of dimension
15. After the summand step, the second gives `E=I_3^4`, of dimension 16.
For both, QPA verifies the monomorphism from the regular module, the
filtered quotients, and vanishing of every required first Ext. The
size bounds from Lemma 1 are 29 and 19, respectively.

See the [computation record](../../../results/gorenstein-symmetry-proof/ext-graph-approximation-examples.md)
for the exact command, software versions, matrices and local output path.

## Canonical implications

- Strengthen the previous sufficient criterion to Theorem 2 and
  Corollary 3; the older `n=2` vanishing condition is subsumed.
- Distinguish self-extensions of a whole syzygy from cycles among its
  indecomposable summands.
- Replace the unrestricted finite-extension hope with the explicit
  obstruction in Proposition 4. Retain extension and direct-summand
  operations as a concrete route for addressing cycles.
- The campaign remains unresolved over every field.
