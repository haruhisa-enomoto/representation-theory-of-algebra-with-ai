# Boundary modules can have infinite projective dimension over E-finite algebras

Date: 2026-11-11T08:47:06+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

## Statement

There is a five-dimensional representation-finite algebra A over every
field, with a functorially finite torsion pair (T,F), nonsimple canonical
labels D,U, faithful G=D direct-sum U, A in F and d_k A in T, for which
the boundary double centralizer B has dimension seven and C=B/A has
dimension two. Both B and C have infinite projective dimension as right
and as left A-modules. Nevertheless B is hereditary, C tensor_A C=0,
and, as A-bimodules,

```text
Tor_i^A(C,C) is isomorphic to C for every i>=1.
```

Thus even E-finiteness does not supply the finite projective dimension
needed to apply Claim 35's Euler gap directly to B or C. It also does not
make the positive Tor groups eventually vanish. The torsion pair in this
example is functorially finite; this is not a counterexample to Asai.

## The algebra and torsion pair

Use finite-dimensional right modules, row actions, and traversal path
products. Let

```text
A = k(0 --b--> 1, with a loop x at 1)/(x^2).
```

A basis is e_0,e_1,b,x,bx. Write R=k[x]/(x^2). A representation is a
linear map b:V -> W, where W is a right R-module. Put

```text
U = (k -> R),       b(1)=1,
D = (k -> k),       b(1)=1, x=0,
S_1 = (0 -> k).
```

In particular U=P_0 is projective and faithful. Define T to consist of
the representations for which b is surjective. This condition is closed
under quotients and extensions. The kernel of b splits off copies of
S_0. After removing it, b is an isomorphism of vector spaces and the
classification of R-modules shows

```text
T = add(S_0, D, W_0),
W_0 = (k^2 --identity--> R).
```

Here W_0 is a self-extension of D and S_0 is a quotient of D. Hence
T=T(D). A map D -> (V -> W) is determined by an element of
ker(bx:V -> W), so F=T^perp=D^perp is exactly the class where bx is
injective. If bx is injective, the vectors b(v_i), b(v_i)x, for a basis
v_i of V, form independent free R-pairs. Their R-span splits off W:
R is self-injective, so an embedding of a finite free R-module splits.
The remaining R-module is a sum of R and k. Consequently

```text
F = add(U, P_1, S_1) = Cogen(U) = F(U).
```

The equality F=Cogen(U) uses P_1=rad(U) and S_1=soc(U). These finite
additive descriptions make the pair functorially finite. Both D and U
are bricks, so the singleton semibricks {D} and {U} are its canonical
lower and upper labels. Direct calculation gives, in order D,U,

```text
Hom dimensions = [1 0]       Ext^1 dimensions = [1 0]
                 [1 1]                          [0 0].
```

Both projectives P_0=U and P_1 belong to F. The injectives are S_0 and
W_0, so d_k A belongs to T. This verifies all the two-sided hypotheses
used in Claim 179, including the faithfulness of G.

## Representation finiteness

The algebra is gentle. Its strings, up to inversion, are the two
length-zero strings and

```text
b, x, bx, x b^(-1), b x b^(-1).
```

A string cannot pass through vertex 0 as an interior vertex, since its
only incident arrow would immediately cancel. It cannot have consecutive
x letters in either direction because x^2=0, nor switch between x and
its inverse. Thus the list is complete and there are no bands. The
seven indecomposables are S_0,S_1,P_1,D,U,V_0,W_0, where
V_0=(k -> R) has b(1)=x. In particular A is representation-finite and,
over an algebraically closed field, E-finite.

The string-and-band classification used here is the theorem attributed
to Wald--Waschbüsch in Herschend, arXiv:0902.2050v2, local source
`references/items/arxiv/0902.2050v2/source/article.tex`, Theorem `wald`,
lines 320--331. The same source explains the arbitrary-field version
at line 154; no bands occur here, so there is no field parameter.

## The double centralizer and its bimodule quotient

The only nonidentity map between the labels is the quotient h:U -> D.
Choose a basis u_0,u_1,u_2 of U with u_0 at vertex 0, u_1=b(u_0),
and u_2=u_1 x. The quotient h kills u_2 and identifies u_0,u_1 with
a basis of D. Endomorphisms of this natural representation are pairs
of endomorphisms commuting with h. With row actions, the resulting
algebra B=End_End_A(G)(G)^op is

```text
B = { [ a b c ] : a,b,c,d,e,f,z in k }.
      [ d e f ]
      [ 0 0 z ]
```

The right action embeds A into B by

```text
e_0 -> E_00,  e_1 -> E_11+E_22,
b -> E_01,    x -> E_12,    bx -> E_02.
```

The opposite in the definition of B compensates for converting ordinary
composition into row multiplication. B is the triangular algebra with
diagonal blocks Mat_2(k) and k and the standard two-dimensional
off-diagonal bimodule; it is Morita equivalent to the path algebra of A_2.
In particular it is hereditary.

Its first and second rows are each U as right A-modules, and its third
row is S_1. Thus

```text
B_A = U^2 direct-sum S_1.
```

The classes of E_10 and E_11 form a basis of C=B/A. On the right,
E_10 b=E_11 and all loop actions on the quotient vanish, so C_A=D.
On the left, e_1 acts as identity and e_0,b,x act as zero. Writing
S_1^left for the one-dimensional left simple at vertex 1 gives the
complete bimodule identification

```text
_A C_A = S_1^left tensor_k D.
```

## Infinite projective dimension and all positive Tor groups

The projective cover U -> D has kernel S_1. The projective cover
P_1 -> S_1 also has kernel S_1. This is an actual periodic resolution,
not a finite-resolution diagnostic. Since S_1 is not projective,

```text
Omega(D)=S_1,  Omega(S_1)=S_1,  Omega(B_A)=S_1,
pd_A(C_A)=pd_A(B_A)=infinity.
```

Tensor the resolution

```text
... -> P_1 --x--> P_1 --x--> P_1 -> P_0 -> D -> 0
```

with S_1^left. The degree-zero term P_0 tensor_A S_1^left is zero;
all positive-degree terms are k and all differentials are zero.
Therefore D tensor_A S_1^left=0 and
Tor_i^A(D,S_1^left)=k for every i>=1. The displayed bimodule
factorization of C now gives C tensor_A C=0 and
Tor_i^A(C,C)=S_1^left tensor_k D=C for every i>=1.

These nonzero groups also prove that _A C has infinite projective
dimension. Applying Tor(C,-) to 0 -> A -> B -> C -> 0 identifies
Tor_i^A(C,B) with Tor_i^A(C,C) for i>=2. Hence _A B has infinite
projective dimension as well. Applying the same sequence in both
variables yields Tor_i^A(B,B)=Tor_i^A(C,C) for i>=2.

There is no conflict with Claim 179: C[-1]=D[-1] is already a simple
object of the HRS heart, and every positive Tor group belongs to
thick(G). Infinite ambient projective dimension can occur entirely
inside the finite-heart-length part.

## Exact verification

The fixed verifier
`experiments/brick-semibrick-bicompact/verify_boundary_infinite_projective_dimension.py`
uses QPA over Q. It constructs the natural boundary representation and
its double centralizer, verifies the embedded regular A-module, checks
B_A=U^2+S_1 and C_A=D, verifies the periodic syzygy identities, and
checks the label Hom/Ext matrices and torsion lists. The dimensions of
Tor in degrees one through four are checked by Ext duality; the proof
above supplies every degree and every field.

Run:

```text
uv run python experiments/brick-semibrick-bicompact/verify_boundary_infinite_projective_dimension.py --write
```

The [computation manifest](../../../results/brick-semibrick-bicompact/boundary-infinite-projective-dimension.md)
records the backend and local certificate. This is agent proof development
with exact computational checks, not an independent audit.

## Canonical implications

Claim 179 retains its transfer and heart-length conclusions. Its boundary
modules cannot be assumed perfect over A, even when A is representation-finite
and both canonical labels are nonsimple. Claim 35's projective-dimension-one
Euler inequality therefore cannot be applied to B or C without a separate
construction or extra hypothesis. No full network target is settled.
