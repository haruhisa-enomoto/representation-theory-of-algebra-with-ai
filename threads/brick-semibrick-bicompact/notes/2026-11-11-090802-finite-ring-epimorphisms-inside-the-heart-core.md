# Finite ring epimorphisms inside the finite-length heart part

Date: 2026-11-11T09:08:02+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

All algebras and modules are finite-dimensional over a field k, and
modules are right modules. A wide subcategory is full and closed under
kernels, cokernels and extensions. A ring epimorphism means an
epimorphism in the category of unital k-algebras; it need not be a
surjection of vector spaces.

## A finite construction inside a wide subcategory

**Proposition.** Let M be a faithful A-module in a wide subcategory W
of mod A. There is an injective ring epimorphism A -> E such that

```text
A subset E subset End_End_A(M)(M)^op,
dim E <= (dim M)^2,
M extends to an E-module,
every finite-dimensional E-module restricts to an object of W.
```

The construction uses kernels and cokernels, without taking extension
closures or passing to infinite-dimensional algebras. If B is the
displayed double centralizer, at most dim B-dim A strict dimension
decreases are needed.

### The initial double centralizer belongs to W

Represent endomorphisms of the underlying vector space of M by matrices
acting on the right, so ordinary composition is reversed. The algebra
B consists of matrices commuting with R=End_A(M). The given action
embeds A into B because M is faithful.

As a right A-module, End_k(M) with action f*a=(m |-> f(m)a) is a
direct sum of dim M copies of M. For each r in a k-basis of R, the
commutator map on End_k(M) is A-linear: r commutes with the A-action.
Their joint kernel is B_A. Since W is closed under finite sums and
kernels, B_A belongs to W.

More generally, if a finite algebra Q containing A has Q_A in W, then
every finite right Q-module belongs to W after restriction. Indeed it
has a finite presentation Q^p -> Q^q -> X -> 0, whose cokernel can be
taken in mod A. This argument does not require A -> Q to be a ring
epimorphism or restriction from Q to be full.

### Contracting the algebra

Starting from B_0=B, define

```text
delta_r: B_r -> B_r tensor_A B_r,
delta_r(b)=b tensor 1 - 1 tensor b,
B_(r+1)=ker(delta_r).
```

This kernel is a unital subalgebra containing A. For closure under
multiplication, if x tensor 1=1 tensor x and y tensor 1=1 tensor y,
then, using the outer B_r-bimodule actions,

```text
xy tensor 1 = x tensor y = 1 tensor xy.
```

The map delta_r is A-bilinear. In particular, for a in A,

```text
delta_r(ba)=b tensor a - 1 tensor ba = delta_r(b)a.
```

The tensor product is a finite right B_r-module, so its restriction
belongs to W whenever (B_r)_A does. Taking the kernel proves inductively
that every (B_r)_A belongs to W. Consequently all finite B_r-modules
belong to W as well.

The dimensions decrease whenever the subalgebra changes, and every B_r
contains A. Therefore the chain stabilizes after at most dim B-dim A
strict decreases. Let E be a stable term. Every e in E satisfies
e tensor 1=1 tensor e in E tensor_A E. It follows that multiplication

```text
mu:E tensor_A E -> E
```

is an isomorphism with inverse e |-> 1 tensor e: every x tensor y equals
1 tensor xy. This also directly proves that A -> E is a ring epimorphism.
If two algebra maps f,g:E -> Q agree on A, the balanced linear map
x tensor y |-> f(x)g(y) takes e tensor 1=1 tensor e to f(e)=g(e).

Restriction mod E -> mod A is fully faithful. For an E-module X,
associativity of tensor products and mu give X tensor_A E=X; apply
tensor-restriction adjunction. The action of B on M restricts to E,
and all the required assertions follow.

No assertion that E is hereditary, tilted, or homological is part of
the proposition. Taking subalgebras of the original double centralizer
does not preserve those properties.

## Application to a bicompact torsion pair

Let (T,F) be bicompact in mod A, with finite canonical lower and upper
semibricks D={D_i} and U={U_j}. Let

```text
H=F*T[-1],              G=direct-sum(D_i,U_j),
L={finite-length objects of H},
W={ordinary A-modules whose H-cohomology lies in L}.
```

Assume G is faithful. The
[finite-length heart-core theorem](2026-09-08-094239-finite-length-heart-core-is-wide.md)
says that W is wide and

```text
thick(G) = {bounded complexes with H-cohomology in L},
W=thick(G) intersect mod A.
```

In particular G belongs to W. Apply the proposition with M=G and write
E for the resulting finite algebra and C=E/A. The initial double
centralizer need not be tilted for this construction: neither A in F nor
d_k A in T is assumed here.

**Theorem.** The labels D,U define a functorially finite torsion pair
(T_E,F_E) over E. Restriction is full and exact on ordinary modules,
preserves these torsion decompositions, and induces an exact faithful
functor H_E -> H taking each simple to the corresponding canonical
simple. Every restricted E-module belongs to W. Furthermore,

```text
C_A in T,                 d_k(_A C) in F,
C tensor_A C=0,
C tensor_A E=0,           Hom_A(E,d_k(_A C))=0,
(T,F) functorially finite <=> C belongs to W.
```

Thus the obstruction C and its left dual already lie in the two
ordinary adjoint kernels. There is no preliminary descent to the kernels.
The condition C in W remains unproved in general.

### The pair over E

The labels are E-modules. Fullness of ordinary restriction preserves
their semibrick Hom conditions. There is no nonzero E-module X with

```text
Hom_E(D,X)=0=Hom_E(X,U),
```

because its restriction would be a nonzero module in F intersect T.
The common-orthogonal criterion therefore makes
(T_E(D),F_E(U)) a torsion pair. To see the criterion here directly,
take the torsion decomposition of an object of D^perp relative to
({}^perp U,F_E(U)); its {}^perp U part lies in the common orthogonal
and must be zero. This gives D^perp=F_E(U). The pair is bicompact,
with canonical semibricks D,U.

Restriction sends its two halves into T and F by the defining quotient,
submodule and extension closures. It preserves torsion decompositions
and is t-exact for the HRS hearts. On the hearts it is exact and
conservative, hence faithful. Each H_E-object has two ordinary
cohomology modules that restrict to W, so its image has finite length
in H. A strict chain of subobjects remains strict under an exact
faithful functor. Thus every H_E-object has finite length. The
length-heart criterion proves functorial finiteness over E.

The canonical simple sets agree under restriction by their semibrick
descriptions. Fullness on H_E, or extension-closedness of its image in
H, is not needed and is not asserted.

### The cokernel and its two kernels

For every upper label U_j, fullness gives

```text
Hom_A(E,U_j)=Hom_E(E,U_j)=U_j.
```

Restriction along A -> E is evaluation at 1 and identifies this space
with Hom_A(A,U_j). Applying Hom_A(-,U_j) to 0 -> A -> E -> C -> 0
gives Hom_A(C,U_j)=0. Since T={}^perp U, C belongs to T.

Each lower label D_i is an E-module, so D_i tensor_A E=D_i. Tensoring
A -> E -> C -> 0 gives D_i tensor_A C=0. By finite-dimensional duality,
Hom_A(D_i,d_k(_A C))=0 for all i; hence d_k(_A C) belongs to F.
It follows that C tensor_A C=0.

Since E tensor_A E=E, the same right-exact tensor sequence in the other
variable gives C tensor_A E=0. Duality then gives
Hom_A(E,d_k(_A C))=0. These are precisely the induction and coinduction
kernel conditions. These kernels are contained in T and F, respectively:
an object of the first has no maps to any U_j, and an object of the
second receives no maps from any D_i, by the adjunctions.

Finally E belongs to W. If C belongs to W, the triangle A -> E -> C
places A in thick(G), and hence in W. A wide subcategory containing A
contains every finite A-module by finite free presentations. Therefore
W=mod A and the pair is functorially finite. The converse follows
because W=mod A for a functorially finite pair. Equivalently,
C[-1] must have finite H-length.

### The degree-one Tor sequence after contraction

The two long exact Tor sequences, using E tensor_A E=E, give

```text
0 -> Tor_1^A(E,E) -> Tor_1^A(C,C) -> C -> 0,
Tor_i^A(C,C) = Tor_i^A(E,E)                  for i>=2.
```

These are bimodule maps and isomorphisms. The Tor groups with E on both
sides are finite E-bimodules in each degree, so their right restrictions
belong to W. Thus the residual condition is again

```text
Tor_1^A(C,C) in thick(G) <=> C in thick(G).
```

The construction makes the kernel membership and ordinary fullness
automatic, but does not remove this degree-one condition. In particular,
being a ring epimorphism does not mean being a homological epimorphism.

## Ordinary simple modules still detect failure

This gives a finite list of necessary obstructions, although it does
not yet decide their heart lengths. If the original pair is not
functorially finite, then each of

```text
ker(- tensor_A E),       ker Hom_A(E,-)
```

contains an ordinary simple module of infinite shifted or unshifted
H-length, respectively.

First consider F. If all ordinary simple modules belonging to F have
finite H-length, let l be the maximum of those lengths (use l=0 if
F=0). Induction on ordinary composition length gives

```text
length_H(Y) <= l length_A(Y),                    Y in F.
```

For the induction, take a nonzero proper submodule K of Y and put
Q=Y/K. Both K and fQ are in F and have smaller ordinary length. The
H-exact sequence

```text
0 -> tQ[-1] -> K -> Y -> fQ -> 0
```

shows that length_H(Y) is at most length_H(K)+length_H(fQ), which
gives the bound. Every relative T-simple is a quotient of a lower
label with kernel in F. Its shift consequently has finite H-length.
Finite relative-simple filtrations then show that H is a length
category. Contrapositively, failure forces an ordinary simple S in F
of infinite H-length.

If Hom_A(E,S) were nonzero, evaluation Hom_A(E,S) -> S would be monic,
since Hom_A(C,S)=0. It would therefore be an isomorphism of ordinary
modules. Then S would restrict from an E-module and belong to W,
a contradiction. Hence S lies in the coinduction kernel.

Apply the same argument to the opposite algebra with its dual pair
to obtain an ordinary simple T-module of infinite shifted H-length
in the induction kernel. Thus it suffices to prove finite H-length
for the ordinary simple modules in either one of these two kernels.
There are only finitely many candidates; determining their H-length
is still an open step, not a finite algorithm established by this note.

## Canonical implications

The construction reduces a faithful bicompact pair to a finite injective
ring epimorphism A -> E with dim E <= (dim G)^2, whose target pair is
functorially finite and whose cokernel lies in the residual induction
kernel. It works without the regular-module hypotheses used for the
tilted boundary theorem. By the existing faithful-boundary reduction,
every minimal Asai counterexample admits this form.

The new general wide-subcategory proposition and this application are
recorded as Claim 180. No claim that E=A, that its ordinary restriction
image is extension-closed, or that C has finite H-length has been proved.
The full campaign goal remains unresolved.
