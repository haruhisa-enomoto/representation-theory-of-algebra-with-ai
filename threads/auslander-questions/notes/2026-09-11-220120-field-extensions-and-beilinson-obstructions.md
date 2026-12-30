# Field extensions and Beilinson obstructions

Date: 2026-09-11T22:01:20+09:00
Agent: /root

Evidence: proved/agent. These results enlarge construction obstructions;
they do not settle AUS-036. All modules are finite-dimensional left
modules, and additive subcategories are full and summand-closed.

## The original Beilinson obstruction holds over every field

Let k be any field, X=P²_k, T=O⊕O(1)⊕O(2), A=End_X(T)^op,
and P_m=Hom_X(T,O(m)) for m≥0. Use the functor
L(N)=N_(End T)⊗_(End T) T and modules R_x from the
[complex-field proof](2026-09-11-213816-beilinson-rigid-approximations-and-unbounded-finite-counts.md).
The construction, line-bundle cohomology, and Beilinson tilting
equivalence used there hold over any field: T has no positive self-Ext,
generates the derived category by the resolution of the diagonal, and
its endomorphism algebra and that resolution are defined over k.

**Theorem.** Every contravariantly finite rigid additive subcategory
R⊆mod A contains only finitely many P_m. In particular, no
functorially finite extension-closed C⊆mod A contains infinitely many
P_m as relative projectives. This holds over every field k.

**Proof.** Let N be a finite rigid A-module. For an algebraic closure
K of k, flat base change gives

```
Ext¹_(A_K)(N_K,N_K) = K⊗_k Ext¹_A(N,N) = 0,
L(N)_K = L_K(N_K).
```

These identities can be computed using finite projective terms of a
resolution, respectively a finite presentation for the tensor functor.
There is no assertion here that scalar extension preserves R or C.

Over K, the GL₃ argument in the previous note applies in every
characteristic. The group and its action on the linearized bundle T
are defined algebraically. A rigid module has an open change-of-basis
orbit: the tangent quotient is Ext¹, and its automorphism group is
the open subset of units in its endomorphism algebra, hence smooth.
The inverse image of this orbit in GL₃(K) contains an open
neighborhood of the identity. The subgroup preserving the isomorphism
class of N_K is therefore open; irreducibility of GL₃ implies that
it is the whole group. Thus L_K(N_K) is invariant up to isomorphism.

Its non-locally-free locus is a proper closed invariant subset of
P²_K. Generic freeness makes it proper, and transitivity on closed
points makes it empty. Thus L_K(N_K) is a vector bundle, possibly
zero. This argument uses neither characteristic zero nor an
uncountable field. Local freeness also descends faithfully flatly,
although it suffices to continue the argument over K.

Choose the k-rational point x=[1:0:0]. The vector bundle
F=L_K(N_K) embeds in O(b)^d for some b,d, by global generation
of a twist of its dual. Hence Hom(O(m),F)=0 for m>b. Every
composition P_m→N→R_x becomes zero over K after applying L_K,
and L_K is faithful on the particular endpoint Hom space
Hom((P_m)_K,(R_x)_K)=Hom(O(m),O_(x_K))=K. Consequently the
original composition is zero over k as well.

A right R-approximation N→R_x has rigid source N. If R contains
infinitely many P_m, one with m>b supplies a nonzero map to R_x
that cannot factor through this approximation. This is a contradiction.
The relative-projective conclusion uses contravariant finiteness of
P(C), already proved in the previous note. ∎

The finite categories add(P_0⊕...⊕P_(r−1)) likewise have exactly r
relative projectives and r relative injectives over every field. The
old argument uses only Ext¹(P_a,P_b)=H¹(O(b−a))=0 and finite Hom
bases, both valid over k. Thus the absence of an algebra-only bound
also holds over every field.

## Arbitrary transfers over uncountable algebraically closed fields

The transfer theorem of the previous note holds over every
uncountable algebraically closed field k, with k-linear functors
I:mod A→mod Γ and H:mod Γ→mod A, I fully faithful and HI≅id.

The only complex-specific step in that proof was the countable
avoidance argument. Here is its algebraic replacement. Given countably
many proper closed subsets Z_i⊊P²_k, choose a nonzero polynomial
f_i(u,v) vanishing on Z_i∩A². Choose a∈k outside the finite sets
of common zeros of the coefficient polynomials of each f_i, for all
i. These excluded sets have countable union. Then each f_i(a,v) is
a nonzero polynomial. Choose b∈k outside the countable union of
their finite root sets. The point (a,b) avoids every Z_i.

For fixed dimension, rigid Γ-modules still have open orbits and
there are only finitely many such orbits, by the finitely many
irreducible components of the representation variety. There are
therefore countably many rigid isomorphism classes in all dimensions.
Apply the avoidance argument to the torsion supports of L(H(N))
for these modules N. The torsion-free quotient embeds in a finite
sum of O(b_N), as before. Every composite I(P_m)→N→I(R_x) is
zero for m>b_N, contradicting a right rigid approximation when
infinitely many I(P_m) are present. All remaining steps and the
quotient, corner, and fully faithful exact embedding applications
are unchanged. No rigidity of H(N) is assumed.

The arbitrary-transfer assertion over finite or countable
algebraically closed fields remains unproved by this method.

## Separable algebraic extension preserves the AUS-036 hypotheses

There is also a general transport result independent of Beilinson
algebras. For an algebraic separable extension K/k, put A_K=K⊗_k A
and C_K=add{K⊗_k X : X∈C}.

**Proposition.** If C⊆mod A is functorially finite and
extension-closed, then C_K⊆mod A_K has the same properties, and

```
P(C_K) = add{K⊗_k P : P∈P(C)},
I(C_K) = add{K⊗_k I : I∈I(C)}.
```

Each relative family is finite over K if and only if its original
family is finite over k. Individual numbers of indecomposables need
not be preserved.

**Proof.** For a finite intermediate extension L/k, separability
implies that every A_L-module Y is a direct summand of
L⊗_k Res_(L/k)Y. Explicitly, a separability element
e=∑a_i⊗b_i∈L⊗_k L has ∑a_i b_i=1 and commutes with the two
L-actions. It gives an A_L-linear section y↦∑a_i⊗b_i y of
the multiplication map L⊗Res Y→Y. Also the restriction of L⊗X
is X^[L:k]. Consequently

```
Y∈C_L  if and only if  Res_(L/k)Y∈C.
```

Restriction is exact, so C_L is extension-closed. A short exact
sequence over K with endpoints in C_K, including the finite
idempotent and splitting data that express its endpoints as
summands of scalar extensions from C, descends to some finite
intermediate L. Exactness descends by faithful flatness. Its
endpoints lie in C_L, so its middle does too; extending again
proves extension closure of C_K.

For functorial finiteness, any finite A_K-module M descends to a
finite A_L-module M_L for some finite intermediate L. Write
Z=Res_(L/k)M_L. Separability shows that M is a summand of K⊗Z.
Take left and right C-approximations of the finite A-module Z.
Their scalar extensions are left and right C_K-approximations
of K⊗Z: the factorization property follows from
Hom_(A_K)(K⊗U,K⊗V)=K⊗Hom_A(U,V), first for U,V over k
and then for summands. Restricting a left approximation to the
summand M, or projecting a right approximation onto M, gives
the required approximations of M.

Base change for Ext¹ implies that K⊗P is relatively projective
for every P∈P(C). Conversely, if Y∈P(C_K), choose X∈C with
Y a summand of K⊗X and choose a relative projective deflation
P_X→X in C. Its scalar extension has kernel in C_K. The
inclusion Y→K⊗X lifts to K⊗P_X, since Y is relatively
projective. Composing with the projection K⊗X→Y shows that
Y is a summand of K⊗P_X. This proves the first equality.
Relative injectives follow by duality, using enough relative
injectives in C. Finite-dimensional k-duality commutes with
scalar extension.

It remains to justify reflection of finiteness, since scalar
extension can split indecomposables. For any additive subcategory
R, if add(K⊗R) has a finite additive generator, that generator
is a summand of K⊗T for one finite T∈R. Thus K⊗X∈add(K⊗T)
for every X∈R. Consider the composition pairing

```
Hom_A(T,X) ⊗_k Hom_A(X,T) → End_A(X).
```

After tensoring with K its image contains 1_(K⊗X), precisely
because K⊗X is a summand of a finite sum of K⊗T. Faithful
flatness applied to the cokernel of this linear map shows that
its original image contains 1_X. Expressing 1_X as a finite
sum of composites makes X a summand of a finite sum of T.
Hence R=add T. Preservation of finiteness is immediate, and
the displayed equalities give both relative assertions. ∎

In particular a counterexample over a finite field would remain a
counterexample over its algebraic closure. This does not transport
it to an uncountable field: the proposition is limited to algebraic
separable extensions. Nor does it say that every subcategory over
an algebraic closure descends to one finite ground field.

## Canonical implications

Claim 28 now excludes the original Beilinson family over every field,
and its general transfers over every uncountable algebraically closed
field. Separable algebraic extension is legitimate for transporting an
entire AUS-036 example in the stated way. General transfers over
countable fields and the fixed-infinite-radical vanishing problem
remain unresolved. The kernel argument has not supplied that vanishing.
There is no new full resolution, numerical computation, or data output.
