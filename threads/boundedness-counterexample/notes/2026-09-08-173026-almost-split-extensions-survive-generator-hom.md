# Almost split self-extensions survive every generator embedding

Date: 2026-09-08T17:30:26+09:00
Agent: codex; argument by /root, independently audited by /root/boundedness_construction
Status: proved/agent; publication novelty not checked

## General surviving almost split extension

Let A be a finite-dimensional k-algebra and V a finite generator of right
A-modules, so A∈add(V). Put B=End_A(V), with ordinary composition, and
F=Hom_A(V,-), valued in right B-modules by precomposition.

If M is an indecomposable nonprojective A-module and M∉add(V), then its
almost split sequence

```text
0 → τM → E → M → 0
```

is Hom_A(V,-)-exact and becomes a nonsplit sequence of B-modules. In
particular,

```text
Ext_B¹(F(M),F(τM)) ≠ 0.
```

To prove exactness, every map V→M is a non-retraction: a retraction would
make M a direct summand of V. The right almost split property therefore
makes every such map factor through E→M. Applying Hom_A(V,-) gives the
asserted short exact sequence.

The functor F is fully faithful because A∈add(V). When A is itself a
summand of V, restriction of a B-linear map F(X)→F(Y) to the idempotent for
A gives an A-linear map X→Y. Compatibility with all maps A→V forces its
action on F(X) to be composition with that map. For a general generator,
apply this argument to a sufficiently large finite direct sum of V
containing A as a summand; the matrix-algebra Morita equivalence gives the
same fullness statement for F. Thus a splitting after F would give a
splitting of the original almost split sequence, which is impossible.

Consequently, if τM≅M, the following are equivalent:

```text
F(M) is rigid;
F(M) is projective;
M∈add(V).
```

Only the implication from rigidity to membership uses τM≅M. Membership
gives projectivity because F identifies add(V) with proj-B.

## Quantum exterior corollary, with no restriction on the generator

Let k be any field, let q≠0, and use finite right modules over

```text
R = k<x,y>/(x²,y²,yx+qxy).
```

For any scalar c∈k write C_c=R/(x+cy)R. With basis u,v, its actions are

```text
ux=-cv, uy=v, vx=vy=0.
```

The minimal right projective presentation of C_c is

```text
R --[r↦(x+cy)r]--> R → C_c → 0.
```

Both projectives have rank one: (x+cy)R has basis x+cy,xy and simple top.
Identifying Hom_R(R,R) with the LEFT regular module by evaluation at 1,
the dual presentation map is s↦s(x+cy). Therefore

```text
Tr(C_c) = R / R(x+cy), as a LEFT module.
```

The left ideal R(x+cy) has basis x+cy,xy; the latter lies in it because
y(x+cy)=-qxy and q≠0. The quotient has basis ū=1̄,v̄=ȳ, with
xū=-cv̄, yū=v̄, and xv̄=yv̄=0. On its k-dual, the ordered RIGHT-module
basis v̄*,ū* consequently has the same action matrices as C_c. Thus

```text
τC_c = DTr(C_c) ≅ C_c
```

for every q≠0 and every c∈k, including c=0 and q=±1. These modules are
indecomposable (their endomorphism rings are dual numbers) and nonprojective.
The module C_∞=R/yR is handled identically, using left quotient R/Ry and
bases 1̄,x̄. It is also fixed by τ.

Hence for ANY finite generator V of right R-modules, with B=End_R(V),
every C_c absent from add(V), for c∈k∪{∞}, has

```text
Ext_B¹(Hom_R(V,C_c),Hom_R(V,C_c)) ≠ 0.
```

The generator can contain arbitrary R-modules; adding more, longer, or
orbit-related modules cannot remove this almost split self-extension
unless C_c itself enters add(V), making its image projective.

## Canonical implications

Changing the generator, even by adding longer or orbit-related modules,
cannot make a missing tau-fixed indecomposable rigid under Hom(V,-).
The result uses an actual almost split self-extension and controls first
Ext exactly; it is independent of any finite diagnostic.

For the quantum exterior construction a new self-orthogonal induced
module must therefore come from an indecomposable not fixed by tau.
The assertion concerns modules in the image of Hom(V,-); it is not a
Boundedness theorem for every module over End(V).
