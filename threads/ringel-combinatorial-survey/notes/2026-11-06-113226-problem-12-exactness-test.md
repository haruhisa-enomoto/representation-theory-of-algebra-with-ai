# A finite test for exactness in Problem 12

Date: 2026-11-06T11:32:26+09:00
Agent: Codex

Status: proved/agent. The argument below is a constructing-agent proof, not
independently audited or owner-checked. It characterizes linear exact functors
from Ringel's category L. It does not settle Problem 12.

## Statement

Let k be algebraically closed and let K be the Kronecker algebra with arrows
from vertex 1 to vertex 2. Work with left representations. Let L be the full
exact subcategory of mod K consisting of modules without simple direct
summands. Write P_n for the preprojective of dimension (n,n+1), including
the omitted simple P_0, and I_n for the preinjective of dimension (n+1,n).
The other omitted simple is I_0. Use the polynomial realization of P_n,
whose arrows are multiplication by X and Y.

Let A be a finite-dimensional k-algebra. Choose finite-dimensional A-modules
U,V and A-linear maps g_0,g_1:U→V. These data prescribe a linear functor
on add(P_1⊕P_2): send P_1 to U, P_2 to V, and the two multiplication
maps f_0,f_1:P_1→P_2 to g_0,g_1.

**Theorem.** This functor extends to a linear exact functor F:L→mod A if
and only if the following single A-linear map is injective:

```text
D_g: U^4 → V^3,
D_g(u_0,u_1,u_2,u_3)
  = (g_1u_0−g_0u_1, g_1u_1−g_0u_2, g_1u_2−g_0u_3).
```

The extension is unique up to natural isomorphism respecting the prescribed
data. Equivalently, after forgetting the A-action, the Kronecker
representation (U,V;g_0,g_1) is a direct sum of P_0,P_1,P_2,P_3.
The resulting functor is faithful if and only if at least one P_1 or P_2
occurs in this decomposition.

For a basic A, one may instead decompose the pencil at each vertex of A.
The criterion is that every such decomposition uses only these four blocks;
faithfulness requires an interior block P_1 or P_2 at at least one vertex.
Here the block decomposition is a decomposition of vector spaces with two
maps; its summands need not be A-submodules.

The theorem concerns exactness and faithfulness. Neither condition includes
Ringel's control requirement or containment of a given tube. It requires
k-linearity; the survey's more general additive convention is not silently
replaced by it.

## 1. The projective presentation that tests exactness

The [preceding note](2026-11-06-110615-problem-12-tube-restrictions.md#4-the-resulting-matrix-pencil-test-in-the-linear-case)
proves that P=P_1⊕P_2 is a projective generator of L and that every object
has a projective presentation of length at most one. In particular, I_1 has
the presentation

```text
0 → P_1^4 --D_f--> P_2^3 → I_1 → 0,
```

where D_f has the displayed form of D_g, with f_0,f_1 in place of g_0,g_1.
Here is also a direct verification of this particular presentation. At
Kronecker vertex 1 its map is from four copies of k[X,Y]_0 to three copies
of k[X,Y]_1; at vertex 2 it is from four copies of k[X,Y]_1 to three
copies of k[X,Y]_2. In both cases the equations

```text
Y u_0 = X u_1,   Y u_1 = X u_2,   Y u_2 = X u_3
```

force all u_i to vanish, by coprimality of X and Y and the degree bound.
The cokernel has dimension (2,1). If e_1,e_2,e_3 label the three target
copies, its first vertex has basis represented by X e_1 and X e_2.
Its second vertex has basis represented by
X²e_1 = XY e_2 = Y²e_3. Multiplication by X and Y induces the two
coordinate projections k²→k, so this cokernel is I_1.

An exact extension F must send this conflation to an exact sequence.
Consequently D_g must be injective.

## 2. Which vector-space pencils pass the test

For any Kronecker representation Z=(U,V;g_0,g_1), a morphism P_4→Z is
determined by four vectors u_0,u_1,u_2,u_3 at vertex 1. Its compatibility
conditions are precisely D_g(u_0,u_1,u_2,u_3)=0; the map at vertex 2 is
then determined. Thus

```text
ker D_g ≅ Hom_K(P_4,Z).
```

The Kronecker classification and Hom formulas give

```text
dim Hom(P_4,P_r)       = max(0,r−3),
dim Hom(P_4,R_{λ,r})   = r,
dim Hom(P_4,I_r)       = r+4.
```

Here r≥0 in the preprojective and preinjective formulas, and r≥1 in
the regular formula. Therefore D_g is injective exactly when Z is a
direct sum of P_0,P_1,P_2,P_3. This also shows that every nonzero scalar
combination of g_0,g_1 is injective, although that weaker condition alone
would allow P_r for arbitrarily large r.

## 3. Four exact functors realize the four blocks

Define functors from L to finite-dimensional k-vector spaces by

```text
H_0(X) = Hom_K(P_2,X),
H_1(X) = X_1,
H_2(X) = X_2,
H_3(X) = Ext¹_K(I_0,X).
```

All four are exact. The first is exact because P_2 is projective in L,
and the two evaluations are exact. For H_3, the absence of a simple I_0
summand means Hom(I_0,X)=0 for X∈L: a vector in the common kernel of
the two arrows would give such a summand. The long exact sequence, together
with heredity of K, then proves exactness of H_3.

Restriction to P_1,P_2 and f_0,f_1 gives respectively the vector-space
pencils P_0,P_1,P_2,P_3. This is immediate for H_0,H_1,H_2. For H_3,
the Euler form gives dimensions 3 and 4, respectively. Each nonzero
combination of f_0,f_1 is an admissible monomorphism in L, so H_3 sends
it to a monomorphism. A pencil of dimension (3,4) with this property is
P_3: the Kronecker classification excludes regular and preinjective blocks,
and the dimension difference forces just one preprojective block.

## 4. Constructing the extension with its A-action

Put E=End_L(P)^op. Then H=Hom_L(P,−) takes values in left E-modules.
It is exact and fully faithful. Full faithfulness follows by lifting maps
through the projective presentations; their kernels and presentations are
in L. An additive linear functor on add P is equivalently an A–E-bimodule
T, with underlying left A-module U⊕V and right E-action specified by
g_0,g_1. Set

```text
F_g(X) = T ⊗_E H(X).
```

This defines an additive functor, regardless of the injectivity test. Its
value on a projective presentation is the cokernel of the corresponding
map between sums of U and V. The right exactness of tensor product ensures
this assertion; no flatness assumption is used here.

Suppose D_g is injective. Section 2 decomposes the underlying vector-space
pencil as a sum of the four blocks. After forgetting A, the cokernel
construction therefore decomposes as a sum of the four functors H_j:
Section 3 realizes each block by an exact functor, and projective
presentations determine its cokernel construction. Thus the underlying
vector-space functor of F_g is exact. Exactness of A-module sequences is
detected on vector spaces, so F_g is exact as well.

Every exact extension has these same cokernels and induced maps on lifted
projective presentations. It is therefore naturally isomorphic to F_g.
This proves sufficiency and uniqueness, without assuming that a pencil of
monomorphisms alone suffices.

## 5. Faithfulness

Both evaluation functors H_1,H_2 are faithful on L. Indeed, the images of
the two arrows span X_2, and their kernels have zero intersection in X_1.
These conditions express the absence of the two simple direct summands.
For a module morphism, either vertex component consequently determines
the other. Thus an occurrence of H_1 or H_2 in the underlying functor
implies faithfulness.

Conversely, H_0(P_1)=0 and H_3(I_1)=0, the latter because I_1 is
injective in mod K. Every functor that is a sum only of H_0 and H_3
therefore kills every morphism P_1→I_1. This Hom space is nonzero
(it has dimension two). Such a functor is not faithful. Together with
Section 4, this proves the stated faithfulness criterion.

Faithfulness does not imply control. For example, H_1 itself is faithful
and exact, but it sends all regular simple Kronecker modules to the same
one-dimensional vector space. A controlled embedding cannot do this:
Ringel's control lemma assigns distinct noncontrol indecomposable summands
to distinct source indecomposables.

## 6. The first extension in the prescribed tube

There is a further finite necessary test for realizing a prescribed tube.
Let M be its mouth. By the preceding note, a controlled exact embedding
containing the tube sends R_{λ_0,n} to its quasi-length-n member S_n.
Changing the arrow coordinates, take λ_0=0 and write

```text
0 → U --g_0--> V --p--> M → 0.
```

Choose the convention in which R_{0,2} has projective differential

```text
[ f_0  −f_1 ]
[  0    f_0 ].
```

Its image has the analogous differential with g_0,g_1 and fits into a
short exact sequence 0→M→F_g(R_{0,2})→M→0. This extension is the
pushout of the displayed U,V sequence along p g_1:U→M. To see this,
first quotient the first copy of V in its two-by-two presentation by
g_0U. The remaining relations in M⊕V are
(-p g_1u,g_0u), which are precisely the pushout relations.

Consequently its extension class is

```text
δ(p g_1) ∈ Ext¹_A(M,M),
```

where δ:Hom_A(U,M)→Ext¹_A(M,M) is the connecting map for the U,V
sequence. A proposed embedding must make this extension isomorphic to
the almost split sequence 0→M→S_2→M→0, allowing changes of the two
identifications with M. This requirement concerns the exact sequence, not
just a numerical dimension or a nonzero self-extension.

Here control justifies the almost split requirement, beyond identifying
the middle object. The space Hom_L(R_{0,2},R_{0,1}) is one-dimensional,
generated by the source projection β. If Fβ belonged to the radical
square, every image map between these objects would belong to that square:
the other source maps are scalar multiples of β, and F sends nonzero
scalar endomorphisms to automorphisms, even when it is merely additive.
Controlled maps between these two indecomposable image objects also lie
in the radical square, by the preceding note. This would leave no
irreducible map S_2→M, a contradiction. Hence Fβ is irreducible. It
factors through the right almost split map S_2→M; irreducibility forces
the intervening endomorphism of S_2 to be invertible. Thus the image
sequence is indeed isomorphic to the almost split sequence.

No converse is claimed: passing this test does not yet prove containment
of all S_n or the existence of a control class.

## 7. A necessary test for additive embeddings too

The finite tests can also exclude embeddings under the survey's additive
convention. Suppose an additive controlled exact F contains the prescribed
tube. Claim 4 identifies a source parameter λ_0 with
F(R_{λ_0,n})≅S_n for every n. Precompose by a Kronecker arrow change
to make this parameter zero, and identify the resulting P_1,P_2 with
our polynomial models. Extract U,V,g_0,g_1 from this composite functor.

The I_1 presentation uses only f_0,f_1, identities, zeros and signs.
Additivity and exactness therefore still imply that D_g is injective.
The theorem constructs a k-linear exact functor F_g with these same data.
The standard presentations of R_{0,n} likewise use only f_0,f_1,
zeros and signs (the diagonal is f_0 and the adjacent diagonal is
−f_1). Consequently

```text
F_g(R_{0,n}) ≅ F(R_{0,n}) ≅ S_n       for every n≥1.
```

Moreover F_g is faithful. If it were not, Section 5 would imply that it
kills every morphism P_1→I_1. In the presentation of Section 1, let
q:P_2^3→I_1 be the cokernel map and take
h=q∘(f_0,0,0):P_1→I_1. This is nonzero: at vertex 1 its value is the
nonzero cokernel class X e_1. Since h is specified using the same
prime-field presentation data, F_g(h)=0 would imply F(h)=0, contrary
to faithfulness of F.

Thus an additive controlled embedding as in Problem 12 necessarily yields
a k-linear faithful exact functor containing the same tube. In particular,
nonexistence of any U,V,g_0,g_1 satisfying the injectivity and almost
split extension tests obstructs even additive controlled embeddings.
This is a logical implication, not a claim that a search over bounded
dimensions is exhaustive without controlling the module families.

**Control has not been transferred to F_g.** The original additive functor
may act nontrivially on field scalars, and agreement on these presentations
does not identify its control decomposition on arbitrary source objects.
Hence this construction does not reduce the full additive controlled
question to the linear controlled question.

## Source scope and remaining problem

The Kronecker classification and formulas are the inputs already checked
in the preceding note: Auslander–Reiten–Smalø, *Representation Theory of
Artin Algebras*, Chapter VIII, Section 7, printed pp. 308–309. The
restriction to linear functors and the distinction between faithfulness
and control are essential.

For Problem 12, claim 4 still bounds the possible vectors of U,V by
3d,4d, where d=dim M. The present theorem replaces the prior unresolved
exactness condition with one injectivity test. The first tube extension
also has the explicit test in Section 6. The remaining task is to find
bounded A-module data satisfying these tests, realize the entire prescribed
tube, and establish the control decomposition, or prove that no such data
exist for a tame example. The module choices remain algebraic families,
not a finite list merely because their dimensions are bounded.

## Canonical implications

Problem 12 remains unresolved. Exactness of a candidate linear functor is
now completely characterized, so further work should not reopen that gap.
Control and realization of the prescribed tube are the remaining conditions.
This theorem is an additional reusable result; it neither subsumes the
additive statement of claim 4 nor resolves the survey question.
