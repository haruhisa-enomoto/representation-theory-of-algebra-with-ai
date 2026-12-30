# Finite relative dimension closes the graph adjunctions

Date: 2026-10-24T15:40:41+09:00
Agent: `/root/geometric_orientation`; application and Q construction proposed by `/root`
Status: `proved/agent`, all fields, not independently
audited or owner-checked. `/root` identified the application of the
existing Claim 90 to the constructed incoming columns. The Hom exactness
and the separate Q approximation below are constructed by
`/root/geometric_orientation`. No new source search or computation is used.

## 1. The graph modules have relative projective dimension at most one

Keep the right Lambda-modules and actual source maps of
2026-10-24-152234-paired-projective-quotients-preserve-cartan-determinants.md and 2026-10-24-154041-three-relation-graphs-give-a-negative-fourteen-simple-algebra.md. Put

```
Mbar=(nine retained Lambda-projectives)⊕D_1⊕D_2,
Abar=End_Lambda(Mbar),       Hbar=Hom_Lambda(Mbar,-).
```

The actual sequences

```
0→P_(P_2) --g_i→ P_(E_3)→Delta_i→0,   i=u,c,d,    (1)
```

remain exact after applying Hbar. Left exactness supplies the first
two places. Surjectivity at the last place holds on each retained
projective automatically. On D_1 and D_2 it follows from the actual
chain-map calculations:

```
Hom(D_1,Delta_i)=38=42−4,
Hom(D_2,Delta_i)=35=38−3.
```

The subtracted terms are Hom(D_j,P_(P_2)), and the preceding terms
are Hom(D_j,P_(E_3)). Since the left map is injective, these exact
dimensions prove surjectivity, rather than merely an Euler identity.
Therefore (1) gives the actual projective resolutions

```
0→Hbar(P_(P_2))→Hbar(P_(E_3))→Hbar(Delta_i)→0.      (2)
```

Both projective terms belong to add(Mbar). In particular

```
pd_Abar Hbar(Delta_i)≤1.
```

The earlier singularity of Abar is the constructing result in
2026-10-24-152234-ext-orthogonal-corrections-preserve-split-survivors.md, with its exact maps in
2026-10-24-152234-paired-quotient-approximation-maps.md. It is used here with that provenance,
not independently rechecked.

Claim 90 of the canonical counterexample catalog says that if
Gamma=e B e and both gldim B and pd_Gamma(B e) are finite, then
gldim Gamma is finite. Its source is the canonical note
`2026-10-24-120559-infinite-relative-dimension-and-transport-obstructions.md`.
Apply that already established theorem to the idempotent of Mbar in

```
End_Lambda(Mbar⊕⊕_(i∈J)Delta_i),
```

where J is any subset of {u,c,d}. Its restriction module is
Abar⊕⊕_(i∈J)Hbar(Delta_i), of projective dimension at most one
by (2). Since Abar is singular, every such graph enlargement is
singular. This includes the basic fourteen-object, dimension-12148,
determinant-negative joint source.

The maps may change a particular split survivor, but the entire
adjunction remains within finite relative projective dimension.
This closes the operation independently of the more detailed joint
kernel calculations.

## 2. A concrete ordinary approximation of the common quotient Q

The following additional calculation records the common quotient
which occurs in those kernels. It does not change the preceding
closure. Write

```
X=rad_R P_2,       Xhat=H_old(X)⊂P_(P_2),
S=H_old(S_2),      L_2=Xhat/i_2P_Z.
```

Thus there are actual exact sequences

```
0→Xhat→P_(P_2)→S→0,
0→L_2→D_2→S→0.                                   (3)
```

Let b_0:P_(P_2)→P_(E_3) be the pure q_0 buffer inclusion and put

```
Q=P_(E_3)/b_0 Xhat.                               (4)
```

All three graphs restrict to b_0 on Xhat because their extra
terminal vectors are annihilated by rad_R P_2. Let pi be the
quotient map in (4). The map b_0 induces a map
bar b_0:D_2→Q since b_0 i_2P_Z⊂b_0 Xhat. Define

```
a=(pi,bar b_0):P_(E_3)⊕D_2→Q.                    (5)
```

Put Mnew=Mbar⊕Delta_u⊕Delta_c⊕Delta_d. We claim that (5) is a
right add(Mnew)-approximation.

For retained projectives every map to Q lifts through pi. For the
other objects, apply Hom to

```
0→Xhat --b_0→ P_(E_3)→Q→0.                       (6)
```

The lifting defect from an object D is the kernel of

```
Ext^1_Lambda(D,Xhat)→Ext^1_Lambda(D,P_(E_3)).       (7)
```

For D_1, the source of (7) is k, represented by j:Z→X. Maps
E_1→X kill j_1(Z), so there is no relation on this representative.
Its image b_0j is nonzero modulo the restriction image
Hom(E_1,E_3)j_1=0. Thus (7) is injective.

For D_2, the source is again k. Here Hom(P_2,X)i_2=0 because
all these maps have coefficient-row image and J^2=0. The target
class of b_0j vanishes, since it extends by b_0:P_2→E_3.
The resulting one-dimensional lifting defect is precisely supplied
by bar b_0:D_2→Q in (5).

For a graph Delta_i, identify

```
Hom_Lambda(P_(P_2),Xhat)=X e_2=J_22.
```

The restriction image Hom(E_3,X)g_i is the space B_i from
2026-10-24-154041-three-relation-graphs-give-a-negative-fourteen-simple-algebra.md:

```
B_u=k z_22(epsilon^2),
B_c=k z_22(epsilon)⊕k z_22(epsilon^2),
B_d=k z_22(epsilon^2).
```

Indeed every map E_3→P_2 lands in X, and the previously computed
restrictions therefore apply without change. Consequently

```
Ext^1_Lambda(Delta_i,Xhat)=J_22/B_i.
```

A representative a∈J_22 maps to zero in the target of (7) exactly
when b_0a=b g_i for some b∈End(E_3). But b_0a=g_i a, since the
terminal extra vector of g_i is annihilated by J_22. The actual
kernel-endomorphism computation A_ii=k·1⊕B_i therefore implies
a∈B_i. Thus (7) is injective for all three graph modules. This
proves the right approximation assertion for (5).

## 3. Its exact kernel and the common first syzygy

There is an explicit isomorphism

```
P_(P_2)⊕L_2 → ker a,
(y,[x]) ↦ (b_0y,[x−y]),       x∈Xhat.              (8)
```

The brackets in the second coordinate mean quotient modulo i_2P_Z.
The map is well defined and lands in the kernel since
pi(b_0y)+bar b_0([x−y])=pi(b_0x)=0. It is injective because b_0
is monic. Conversely, if (p,[b]) lies in the kernel, then
p+b_0b=b_0x for some x∈Xhat. Hence p=b_0(x−b), and (8) gives
the element using y=x−b. This proves surjectivity and the actual
Lambda-module decomposition, including its signs.

Let J=Hom_Lambda(Mnew,-), valued in right End_Lambda(Mnew)-modules,
and put N=J(S). The approximation (5) yields

```
0→J(P_(P_2))⊕J(L_2)→J(P_(E_3))⊕J(D_2)→J(Q)→0.  (9)
```

The second sequence in (3) is also a right add(Mnew)-approximation
at S. The only nonzero maps from the displayed summands to S are
those from P_(P_2) and D_2; the former factors through the latter.
For every Delta_i this follows directly from Hom(P_(E_3),S)=0
and its projective presentation (1). Thus

```
0→J(L_2)→J(D_2)→N→0                              (10)
```

is exact. All middle terms in (9),(10) and J(P_(P_2)) are projective.
It follows by these displayed presentations that J(Q) and N have
the same first syzygy modulo projective summands. In particular
one has finite projective dimension if and only if the other does.
No exactness of a transported infinite resolution is assumed here.

The more detailed multiplicity recurrence in the joint kernel is
the separate constructing work of the other agents. This note ends
with the finite-relative-dimension closure and the exact Q relation;
it proposes no further source modification.
