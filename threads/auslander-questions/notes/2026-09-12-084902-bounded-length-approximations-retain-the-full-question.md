# Bounded-length approximations retain the full AUS-036 question

Date: 2026-09-12T08:49:02+09:00
Agent: /root
Status: proved/agent; equivalent-strength reduction and approximation obstruction

Fix a field k and an integer n≥2. The full AUS-036 question over k
reduces to connected elementary algebras Γ with three simples, radical
cube zero and global dimension two, for which the following stronger
condition holds. There is a fixed rigid module

```text
T = P₁ ⊕ P₂ ⊕ I₀ ⊕ I₁
```

contained in both relative families, and the minimal left and right
approximations of every Γ-module of composition length at most n,
by the category and by either relative family, are precisely its
minimal add T-approximations. Here P_i and I_i are the ordinary
indecomposable projectives and injectives. In particular all these
approximations are independent of the original subcategory.

For each fixed n, one algebra of dimension 3+45n² has rigid
functorially finite categories with arbitrarily large finite counts
and identical approximation data in every length at most n. Their
infinite union still has all those approximations, but a brick of
length n+1 has no right approximation. Thus the first failure can
occur at any prescribed length n+1≥3. The infinite union is not an
AUS-036 counterexample.

All modules below are finite right modules unless stated otherwise.
Since Γ is elementary, its module composition length equals its
k-dimension. The algebra varies with n: the result does not exclude
a testing bound allowed to depend on the whole ambient algebra.

## Matrix enlargement and the four added objects

Let A be an arbitrary nonzero finite-dimensional k-algebra, put
B=M_n(A), and write

```text
F:mod A → mod B,       F(M)=M^n
```

for the row-module Morita equivalence. Every nonzero finite right
or left B-module has k-dimension at least n. Indeed, the n diagonal
matrix idempotents give mutually isomorphic vector-space summands,
using the off-diagonal matrix units. This assertion makes no
splitting assumption on A or its simple modules.

Form the three-layer algebra and embedding

```text
Γ=Γ(B) = [ k·1_B     B       B   ],       E(X)=X³.
         [   0    k·1_B     B   ]
         [   0      0    k·1_B ]
```

The [four-object reduction](2026-09-12-083529-three-layer-reduction-with-all-but-one-projective-and-injective.md)
applies because d=dim B=n² dim A≥4. It proves that T is rigid,
that Ext¹_Γ(E(X),T)=0=Ext¹_Γ(T,E(X)) for every X, and that

```text
C⁺=add(EF(C)∪{T})
```

preserves the AUS-036 hypotheses and adds exactly four to each
relative count. The algebra Γ has dimension 3+3n² dim A and the
three stated structural properties. The category contains exactly
two of the three ordinary projectives and two of the three ordinary
injectives. We prove that its approximations agree with those by
add T in every length at most n.

## Maps involving a small module factor through the two end simples

For a Γ-module N write N_i=Ne_i and denote its arrow map labelled
b∈B from vertex i to vertex j by N_ij(b). Thus the unit arrows
act as identities on E(X). The two end simples are I₀ and P₂.

**Lemma.** If dim_k N≤n, every map E(X)→N factors through add I₀,
and every map N→E(X) factors through add P₂, for every B-module X.

**Proof.** Let h:E(X)→N have vertex components h_i:X→N_i.
Suppose h₁≠0. Choose λ∈D N₁ such that φ=λh₁∈DX is nonzero.
Give DX its usual left B-action, (bφ)(x)=φ(xb). Compatibility
with the arrows from zero to one gives

```text
(bφ)(x) = λ h₁(xb) = λ N₀₁(b) h₀(x).
```

Consequently the nonzero left B-submodule Bφ of DX is contained
in the image of D h₀. Its dimension is at least n and at most
dim N₀. Since h₁≠0 also requires dim N₁≥1, this would give
dim N≥n+1. Thus h₁=0. The unit arrow from one to two forces
h₂=0. The image of h is supported only at vertex zero, and hence
is a finite sum of copies of I₀. Factoring through this image
proves the first assertion.

For the other assertion, let h:N→E(X). If h₁≠0, choose y∈N₁
with x=h₁(y)≠0. Compatibility with the arrows from one to two gives

```text
xb = h₁(y)b = h₂(N₁₂(b)y).
```

Thus the nonzero right B-module xB lies in im h₂. It has dimension
at least n, so dim N₂≥n. Together with dim N₁≥1 this again
contradicts dim N≤n. Therefore h₁=0, and the other unit arrow
forces h₀=0. The image is supported only at vertex two and is a
sum of copies of P₂. This proves the second assertion. ∎

More generally, the first argument only requires dim N₀<n or
N₁=0, and the second only requires dim N₂<n or N₁=0.

The category add T always has left and right approximations,
obtained from finite bases of Hom spaces. For dim N≤n, a right
add T-approximation of N now factors every map from EF(C), by
the lemma and I₀∈add T. Hence it is a right C⁺-approximation.
The argument for a left approximation uses P₂∈add T. The same
proof applies to either relative family, because each contains
add T and all its remaining indecomposables lie in EF(C).

Minimality is unchanged: an approximation's endomorphism condition
is a condition on its fixed domain or codomain in the full module
category. Thus the minimal approximation objects and maps can be
chosen to be literally the same, not just of the same dimensions.
This proves the full-scope reduction stated above.

## Adding T cannot repair a missing approximation

For any full additive summand-closed C, both approximation properties
are also reflected by C↦add(EF(C)∪{T}), even without extension closure.
The unit arrows immediately give

```text
Hom_Γ(E(X),P₁⊕P₂)=0,
Hom_Γ(I₀⊕I₁,E(Y))=0.
```

For example, a map E(X)→P₁ has zero component at vertex zero;
the two unit arrows then force its other components to vanish.
The other cases follow the same way. It follows that every
composition E(X)→T'→E(Y), with T'∈add T, is zero.

Given a right add(EF(C)∪{T})-approximation of EF(M), write its
domain as EF(C_M)⊕T_M using Krull–Schmidt and the disjointness
of the two sets of indecomposables. In any factorization of a
map EF(C')→EF(M), the component through T_M contributes zero.
The component EF(C_M)→EF(M) therefore gives a right C-approximation
of M, by full faithfulness. The left version is identical with
the arrows reversed. The forward implications follow from the
finite adjoints of E and the finite additive category add T.

## A first failure at exactly length n+1

This example uses the already established
[every-field Beilinson family](2026-09-12-014525-fixed-simple-approximations-do-not-control-rigid-families.md#the-two-trivial-extensions-and-the-rigid-family),
without taking either trivial extension used in that earlier note.
Let A₀=End(O⊕O(1)⊕O(2)) on P²_k and put

```text
U_m=Hom(O⊕O(1)⊕O(2),O(m))       (m≥0),
```

as right A₀-modules. The facts needed here are

```text
dim A₀=15,
Ext¹_A₀(U_m,U_j)=0,
Hom_A₀(U_m,U_j)=0       if m>j.
```

The U_m are pairwise nonisomorphic indecomposables. Let L be
the one-dimensional simple at the vertex corresponding to O(2).
Then Hom_A₀(U_m,L)≠0 for every m≥2: it consists of the linear
functionals on that vertex space, of dimension m(m−1)/2.

Apply the construction above with B=M_n(A₀). Let V=F(L), a
simple B-module of dimension n, and choose a nonzero λ∈DV.
Define a Γ-module N by

```text
(N₀,N₁,N₂)=(V,k,0),       N₀₁(b)(v)=λ(vb).
```

All other off-diagonal maps are zero, so the multiplication
relations hold. Its dimension, and hence length, is n+1.
The coefficient map

```text
j:V → DB,       j(v)(b)=λ(vb)
```

is injective. If j(v)=0 and v≠0, simplicity gives vB=V and
would force λ=0.

For any B-module X there is a natural identification

```text
Hom_Γ(E(X),N) ≅ Hom_B(X,V).                            (1)
```

To see this, write a Γ-map as (f₀,f₁,0). The unit arrow gives
f₁=λf₀, and the other arrows give λf₀(xb)=λ(f₀(x)b).
Applying this identity first to xb and c, and then to x and bc,
shows

```text
λ((f₀(xb)−f₀(x)b)c)=0       for all c∈B.
```

Injectivity of j forces f₀ to be B-linear. Conversely a B-linear
f₀ gives the required map. The same coefficient argument shows
End_Γ(N)=k: its middle component is a scalar c, and compatibility
gives j f₀=cj, so f₀=c id_V. Thus N is a brick.

We also have

```text
Hom_Γ(I₀,N)=0=Hom_Γ(I₁,N).                             (2)
```

The first vanishing follows from injectivity of j. For the second,
recall I₁=(DB,k,0), with arrow b acting by f↦f(b). A map I₁→N
has components α:DB→V and a scalar c:k→k satisfying jα=c id_DB.
Since dim DB=15n²>n=dim V, this forces c=0, and then α=0.
Equations (2), together with Hom_Γ(E(X),P₁⊕P₂)=0, show that
every composition E(X)→T'→N with T'∈add T is zero.

For r≥1 set

```text
R_r=add(T ⊕ EF(U₂) ⊕ ⋯ ⊕ EF(U_(r+1))),
R_∞=add({T}∪{EF(U_m):m≥2}).
```

Every R_r is rigid and functorially finite, with exactly r+4
indecomposables, all relatively projective and injective. The
union R_∞ is also rigid and extension-closed. The lemma shows
that every Γ-module of length at most n has the same minimal
left and right approximations by all R_r and by R_∞, namely
its minimal add T-approximations.

Suppose N had a right R_∞-approximation. Its domain involves
only finitely many EF(U_j), besides summands of T. Choose m
larger than all these j. Every composition EF(U_m) through
that domain to N is zero: the components through EF(U_j)
vanish by Hom_A₀(U_m,U_j)=0, and those through T vanish by
(2). But (1) and Morita equivalence give

```text
Hom_Γ(EF(U_m),N) ≅ Hom_A₀(U_m,L) ≠ 0,
```

a contradiction. Thus length n+1 is exactly the first possible
length of a module lacking a right R_∞-approximation, and N
realizes that failure. The ambient algebra has dimension 3+45n².

## Canonical implications

Claim 34's full-scope reduction can fix all approximation data
through any prescribed length n≥2, including approximations by
both relative families. The explicit infinite union shows why
passing from all modules of bounded length to their extensions
does not follow from rigidity: a next-length brick can already
lack a right approximation. The earlier symmetric example with
fixed simple approximations and infinite radical maps remains
independent because the present Γ is not self-injective.

The construction preserves the difficulty of AUS-036 and does
not resolve it. It rules out a length bound independent of the
ambient algebra as a sufficient test for the approximation
hypotheses on rigid categories. It does not rule out an
algebra-dependent bound or a finiteness proof that uses the
full approximation hypothesis in another way.
