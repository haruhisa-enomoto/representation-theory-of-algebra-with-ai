# Intrinsic Hom functors of prospective cones

Date: 2026-09-16 04:13:07 JST
Agent: Codex (`/root`)
Status: proved/agent. No general realization theorem is claimed.

## 1. Statement and scope

Let C be an essentially small k-linear extriangulated category and
let f:A→B. In the category Mod C of additive k-linear functors
Cᵒᵖ→Mod k, put

```
Q_f = coker[C(-,A) → C(-,B)],
K_f = ker[E(-,A) → E(-,B)].
```

A prospective cone Z of f must have a restricted representable functor
H_f fitting into 0→Q_f→H_f→K_f→0. The
[preceding note](2026-09-16-040004-successor-cones-and-second-extensions.md#4-the-hom-functor-of-a-new-cone-is-an-extension-not-a-direct-sum)
showed that this extension need not split. This note constructs its
isomorphism class in the following generality.

**Theorem.** If C is Hom-finite, there is a distinguished class
ξ_f∈Ext¹_Mod C(K_f,Q_f), constructed solely from (C,E,s), such that:

1. In every full E-preserving extriangulated enlargement C⊂C' in
   which f becomes an inflation, the Hom–E sequence of any conflation
   A→B→Z represents ξ_f after restriction to C.
2. In particular, every triangulated realization F:C→T and every
   triangle FA→FB→Z→FA[1] give a representative
   H_f(Y)=T(FY,Z) of ξ_f.
3. If f is already an inflation with specified cone Z∈C, the class is
   represented by C(-,Z) with its specified boundary maps.
4. For a commutative square (a,b):f→f', the induced maps q:Q_f→Q_f'
   and k:K_f→K_f' satisfy q_*ξ_f=k*ξ_f'.

Neither Ext-finiteness nor enough projectives or injectives is required.
Uniqueness here is uniqueness of an extension class, not uniqueness of
an isomorphism between its representatives. Part 4 is not a choice of
functorial cones.
The target need not be k-linear: its restricted Hom functors acquire
their k-actions by precomposition with the scalar endomorphisms from C.

If there is a single inflation i:A→I killing all of K_f under
E(-,i), the same conclusion for this f, including the explicit model
below and comparison with enlargements, holds without Hom-finiteness.
In particular, enough injective objects supply explicit models for all f.

## 2. Effacing a finite piece and constructing its extension

For any inflation i:A→I, complete the inflation (f,i) to a conflation

```
A --(f,i)→ B⊕I --(u,v)→ D --δ⇢.
```

Here (f,i) is an inflation by factoring a split graph map followed
by the direct sum of i and an identity. Define

```
K_i = ker[E(-,A) --(f_*,i_*)→ E(-,B)⊕E(-,I)],
H_i = coker[C(-,I) --v_*→ C(-,D)].
```

The Hom–E sequence gives

```
0 → Q_f → H_i → K_i → 0.                       (2.1)
```

For clarity, injectivity on Q_f does not assume that i is monic.
If u b=v c, exactness at C(Y,B⊕I) gives
(b,−c)=(f a,i a) for some a:Y→A, and hence b=f a.
The boundary out of H_i is induced by δ, which vanishes on v.
Its image is K_i by the same Hom–E sequence.

Let L⊂K_f be any finitely generated subfunctor. Choose generators
η_j∈L(Y_j), combine them into η∈E(⊕Y_j,A), and realize η by
A→I→⊕Y_j. The resulting inflation i kills every generator, so
L⊂K_i. Pulling (2.1) back to L defines an extension class

```
ξ_{f,L} ∈ Ext¹_Mod C(L,Q_f).                    (2.2)
```

This class is independent of all choices. If i:A→I and j:A→J
both kill L, the inflation (i,j):A→I⊕J kills L too. The projections
of B⊕I⊕J onto B⊕I and B⊕J give, by (ET3), morphisms between
the three augmented conflations. They induce morphisms of (2.1),
equal to the identity on Q_f and to the inclusions on the kernels.
After pulling back to L they are isomorphisms of extensions, by the
short five lemma. The same argument compares different realizations
of a fixed augmented inflation.

If L⊂L'⊂K_f are finitely generated, choose an inflation killing L'.
Using it to compute both classes gives

```
ξ_{f,L} = ξ_{f,L'}|_L.                         (2.3)
```

Thus every essentially small k-linear extriangulated category has
this compatible family of finite-piece cone classes, whether or not
it is Hom-finite or realizable.

## 3. Comparison with any actual cone

Suppose C⊂C' is full and E-preserving, and let A→B→Z be a
conflation in C' whose first map is f. It gives an extension

```
0 → Q_f → H_Z → K_f → 0,
H_Z = C'(-,Z)|_C.                             (3.1)
```

Compare the augmented conflation of Section 2 with this conflation,
using id_A and the projection B⊕I→B. Axiom (ET3) supplies d:D→Z,
compatible with both extension classes. It satisfies d v=0 and
d u=(B→Z). Therefore it induces a morphism from (2.1) to (3.1)
which is the identity on Q_f and the inclusion K_i→K_f on the right.
It follows that (2.1) is isomorphic to the pullback of (3.1) to K_i.
In particular, (3.1)|_L represents ξ_{f,L} for every finite piece L.

This proof uses only (ET3) and Hom–E exactness, not a pre-existing
ambient triangulated category. It also proves the old-cone comparison
by taking C'=C.

If a single inflation i kills all of K_f, then K_i=K_f and (2.1)
already gives a distinguished global class. The choice-independence
argument applies to the whole K_f, and every (3.1) is isomorphic to it.
When C has enough injectives, choose i:A→I with I injective: then
E(-,I)=0, so the explicit model is

```
H_f = coker[C(-,I) → C(-,D)].                 (3.2)
```

The object D and both maps in this presentation belong to the original C.

## 4. Gluing extension classes with finite-dimensional values

**Lemma.** Let C be an essentially small k-linear category, Q∈Mod C
have finite-dimensional values, and K∈Mod C be arbitrary. Restriction
gives a bijection

```
Ext¹_Mod C(K,Q) → lim_L Ext¹_Mod C(L,Q),       (4.1)
```

where L ranges over finitely generated subfunctors of K.

**Proof.** Work on a small skeleton and choose bases of all vector
spaces involved. Every extension splits as vector spaces at each
object, so it can be described with middle values Q(Y)⊕K(Y).
For g:Y→Z its action has block form

```
H(g) = [ Q(g)  c_g ]
       [  0    K(g) ],
```

where c_g:K(Z)→Q(Y). Additivity, k-linearity, identities, and composition
give linear equations in the coefficients of the c_g. For h:X→Y,
the composition equation is

```
c_{g h} = Q(h)c_g + c_h K(g).                 (4.2)
```

An isomorphism of extensions inducing identity on Q and K has block
form [1 b_Y; 0 1]. It relates two systems c,c' by

```
c'_g − c_g = b_Y K(g) − Q(g)b_Z.             (4.3)
```

Each coefficient equation uses finitely many variables. Finite
dimensionality of Q(Y) ensures that arbitrary solutions in those
coefficients really specify Q(Y)-valued linear maps: no unexpressed
finite-support condition on output coordinates is needed.

For surjectivity, start with a compatible family of extension classes
on the finite L. Choose representatives and pointwise splittings,
with systems c^L. Introduce variables c_g on K and variables b^L_Y
on every L. Impose (4.2), the linearity and identity equations, and
(4.3) identifying c|_L with c^L for every L.

Every finite selection of these equations has a solution. Indeed,
take a finitely generated subfunctor M containing all the finitely
many L named in that selection and all the finitely many input vectors
appearing in the selected cocycle equations. A representative of the
given class on M restricts to the prescribed classes on those L, so
isomorphisms of extensions provide the required b^L. Extend its
individual linear maps arbitrarily to complements in the corresponding
K(Y) when assigning the finitely constrained global variables.

A finitely solvable family of scalar linear equations has a simultaneous
solution. One elementary proof views the equations as finitely supported
rows: finite solvability makes their prescribed right-hand sides a
well-defined linear functional on the span of the rows. Extend that
functional to the free vector space on the variables, and evaluate it
on the basis vectors. This gives a global c and hence an extension
restricting to every prescribed class.

For injectivity, suppose c and c' represent extensions whose restrictions
to every finite L are isomorphic. The equations (4.3) for a single
global family b_Y are again finitely solvable: finitely many input
vectors generate an L, on which an isomorphism is already available.
The same linear-equation argument supplies a global isomorphism.
This proves (4.1). ∎

There is also a short independent homological check of this lemma.
Write (−)^∨=Hom_k(−,k) pointwise and put N=Q^∨, a left C-module.
The finite-dimensional-value hypothesis gives Q≅N^∨. Tensor–Hom
adjunction on projective resolutions and exactness of k-duality give

```
Ext¹_Mod C(K,N^∨) ≅ Tor¹_C(K,N)^∨.
```

Tor¹_C(-,N) commutes with filtered colimits: compute using a fixed
projective resolution of the left module N, and use exactness of
filtered colimits of vector spaces. Duality turns this colimit into
a limit, giving precisely (4.1). In fact this check proves the lemma
whenever Q is the pointwise k-dual of some left C-module, without
requiring finite-dimensional values.

The lemma does not assert that isomorphisms are unique, or that arbitrary
choices of local isomorphisms glue compatibly. It constructs some global
isomorphism when the extension classes agree locally.

## 5. Proof of the theorem and compatibility with squares

If C is Hom-finite, Q_f has finite-dimensional values. Apply Section 4
to the family (2.2)–(2.3) to obtain a unique global extension class ξ_f.
The comparison in Section 3 proves assertions 1–3 of the theorem.

For assertion 4, let (a,b):f→f' be a commutative square and take a
finitely generated L⊂K_f. Its image L'⊂K_f' under a_* is finitely
generated. Choose inflations i:A→I killing L and j:A'→J killing L'.
The inflation (i,j a):A→I⊕J kills L, and projection onto J compares
it with j through a. Together with b this gives a square between the
augmented inflations. Axiom (ET3) then induces a morphism of the
corresponding functor extensions, over q and the map L→L'.
Consequently

```
(q_*ξ_f)|_L = (k*ξ_f')|_L.
```

Injectivity in (4.1), now with coefficient functor Q_f', proves
q_*ξ_f=k*ξ_f'. In particular there exists a morphism between any
representatives of these extension classes over the specified endpoint
maps. No compatible choice of all such morphisms is asserted.

For f=0:A→B, one may use the split sum of B with a conflation
A→I→J to see that the class is split: H_f≅C(-,B)⊕E(-,A).
For an old inflation the class instead recovers the actual old cone,
including the nonsplit example from the preceding note.

Applying the theorem to Cᵒᵖ also determines the extension class of
the covariant functor Y↦T(Z,FY[1]) for every ambient cone Z of Ff.
Its end functors are

```
coker[C(B,-) → C(A,-)],
ker[E(B,-) → E(A,-)].
```

With enough projectives an explicit model is obtained from a deflation
p:P→B and a conflation W→A⊕P --(f,p)→B:

```
[Y ↦ T(Z,FY[1])] ≅ coker[C(P,-) → C(W,-)].
```

## 6. The remaining realization gap

This constructs functors and their extension classes, not objects in
an extriangulated enlargement. In particular:

- Restricted representable functors need not detect all new objects or
  morphisms. For example a nonzero injective A has proposed successor
  profile E(-,A)=0 but its successor must retain End(A).
- A profile isomorphism does not supply all morphisms between two new
  cones or show that proposed compositions and conflations satisfy the
  axioms. Strict functorial choices of cones are not required by the
  target question and are not claimed here.
- The already observed invisible negative morphisms remain necessary;
  retaining only natural transformations of the visible profiles can
  lose them.

For arbitrary k-linear C without Hom-finiteness, (2.2)–(2.3) still
give an intrinsic compatible family. Every realization requires this
family to lie in the image of the restriction map (4.1) with Q=Q_f.
Failure of that lifting would be a nonembedding obstruction to every
triangulated target, not merely to a chosen negative structure.
No such failure has been constructed. It cannot occur under the theorem's
Hom-finiteness hypothesis, or when a single inflation kills all of K_f.

## Canonical implications

- The nonsplit functor-extension step is now constructed, up to extension
  equivalence, for Hom-finite k-linear input without finiteness assumptions
  on E or the number of objects.
- Enough injectives give the explicit old-object presentation (3.2),
  without Hom-finiteness; enough projectives give the dual presentation.
- The remaining enlargement problem is representability in a suitable
  new category, retention of invisible maps, and satisfaction of the
  extriangulated axioms, not an arbitrary choice of the individual
  cone-profile extension classes in the covered setting.
