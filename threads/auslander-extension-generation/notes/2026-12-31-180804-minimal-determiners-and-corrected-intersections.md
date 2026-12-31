# Minimal determiners, corrected intersections and Kronecker coordinates

Date: 2026-12-31T18:08:04+09:00
Agent: Codex (constructing agent)
Status: proved/agent, without independent audit or owner check

Use finite-dimensional left modules for a finite-dimensional k-algebra A,
over an arbitrary field. Write Sub Q for the submodules of finite sums of Q,
and use Hom-orthogonals. In [Claims 8–9](2026-10-23-100924-auslander-coordinates-for-finite-torsion-classes.md)
F_C consists of functorially finite torsion classes T whose minimal left
T-approximation of A is left C-determined. Three applications below use
the ordinary left Auslander bijection. No priority claim is intended.

## 1. A determiner can be read from the torsionfree class

**Theorem.** If C has s distinct indecomposable summands up to isomorphism,

    F_C = { ^⊥Q : Q in add C and Sub Q is extension-closed },
    |F_C| ≤ 2^s.

One may take Q basic, including zero. For a fixed T in this family the
unique irredundant basic cogenerator of T^⊥ is also the minimal left
determiner of its approximation of A. Here irredundant means that no
summand embeds into a finite sum of the others. In particular the
determiners can be found among summands, without enumerating subspaces of
C or first constructing all the Auslander inverses. The bound is sharp
for semisimple algebras with C the sum of the simples.

First suppose F=Sub Q is extension-closed and Q belongs to add C.
Put p(X)=⋂_{h:X→Q} ker h. Then X/p(X) belongs to F by using a basis of
maps. If b:p(X) → Q is any map, X/ker b is an extension of X/p(X)
by im b and thus belongs to F. Since p(X) is the smallest submodule
with quotient in F, b=0. Hence p(X) belongs to T=^⊥Q and p is its
torsion radical, with F=T^⊥. Put U=p(C). The rule

    p(X) = {x : h(x) ∈ U for all h:X → C}

holds by naturality in one direction and by Q ∈ add C in the other.
By the left Auslander bijection take the minimal left C-determined map
f:A → B with coordinate Hom(A,U) in Hom(A,C). Its composites into X
are exactly the maps A → p(X) viewed in X. Indeed the Hom-image
condition yields this by determination, as in Claim 8. In particular f
lands in p(B). The induced map to p(B) factors through f since
p(p(B))=p(B). Thus a composite B → p(B) → B fixes f and is invertible
by left minimality. Therefore B=p(B), f is a left T-approximation and
T is functorially finite by the pushouts of Claim 8 and the torsion
radical. This argument also works for Q=0.

Conversely take T ∈ F_C, U=t_T(C), N=C/U and q:C → N. Claim 9 gives
T^⊥=Sub N and Claim 8 gives finitely many maps h_i:N → C such that

    (q h_i)_i : N → N^r

is monic. Discard redundant summands of N until a basic irredundant
cogenerator Q remains. In particular N embeds into Q^d for some d.
For any indecomposable summand L of Q, restricting the last display
and composing with copies of this embedding gives an embedding

    L → C^r → Q^{rd}.

Some component to a copy of L must be invertible. Otherwise all such
components are in rad End(L). Replace every output copy of L by a fresh
copy of this same embedding, leaving the other outputs unchanged. After
enough iterations all components to L vanish by nilpotence of the radical.
The composite is still monic, contrary to irredundancy. The invertible
component factors through C, so L is a summand of C. This proves the
formula and the bound.

The same argument shows that Q belongs to the additive closure of
**any** finite cogenerator Q' of Sub Q: embed L into copies of Q', then
each copy of Q' into copies of Q. Hence Q is unique up to isomorphism.
The two directions show that C determines the approximation exactly
when Q belongs to add C, as claimed. In particular an arbitrary torsion
class T is functorially finite iff T^⊥ has a finite cogenerator, using
Auslander's first theorem for the forward implication.

## 2. Correcting intersections by successive Auslander approximations

Start more generally with **any** finite Q, without assuming that Sub Q is
extension-closed. Set

    T = ^⊥Q,    p(X) = ⋂_{h:X→Q} ker h,    p⁰(X)=X,
    pⁿ⁺¹(X)=p(pⁿ(X)).

These are iterates on submodules. Equivalently pⁿ⁺¹(X)=pⁿ(p(X)).
The fixed class of p is T. On each finite X the descending chain
stabilizes at t_T(X), since every submodule of X in T lies in every
iterate. The least n with pⁿ(X)=0 is exactly the minimum number of
layers of a filtration with factors in Sub Q, taking infinity if needed.
One direction uses the successive quotients by p. For the other, a
filtration of length n places p(X) in its penultimate submodule, so one
can induct. In particular T^⊥ is the union of those finite layers.

Obtain f:A → B from the zero coordinate of the left Q-bijection. By
Claim 8 and its pushout construction this gives maps g_X:X → B_X
whose composites X → Y are exactly the maps landing in p(Y). No
idempotence of p is needed for this step. Starting with f₀=1_A, define

    f_n:A → M_n,      f_{n+1} = left minimization of g_{M_n} f_n.

Then the maps A → Y factoring through f_n are exactly Hom(A,pⁿ(Y))
inside Hom(A,Y). For the induction, factor a map into pⁿ(p(Y)) first
via f_n with codomain p(Y), then factor M_n → p(Y) → Y via g_{M_n}.
The reverse inclusion follows from naturality, or by reading the same
factorization backwards. Left minimization preserves these images.

**Stopping theorem.** For each n≥0 the following are equivalent.

1. f_n and f_{n+1} factor through each other.
2. M_n belongs to T, equivalently Hom(M_n,Q)=0.
3. pⁿ=t_T on every finite module.
4. Every module in T^⊥ has a filtration with at most n factors in Sub Q.

Equality of consecutive images at all targets is equivalent to mutual
factorization by taking the maps themselves. Evaluation at 1 ∈ A
identifies that equality with pⁿ=pⁿ⁺¹, hence with (3). If (3) holds,
factor f_n into t_T(M_n) and then back via f_n, exactly as in §1.
Minimality gives (2). Conversely (2) puts all composites in t_T, and
t_T is always contained in pⁿ. Finally (3) implies (4) by the layer
description. For the converse apply (4) to X/t_T(X) and use naturality.

A stop occurs **iff T is functorially finite**. At a stop f_n is its
minimal left approximation, with pushouts yielding the other left
approximations. Conversely, if T is functorially finite, §1 gives a
finite cogenerator N of T^⊥. Its filtration needs at most length(N)
layers since the chain drops strictly until zero. Every member of
Sub N satisfies the same bound by naturality. Indeed the stopping
index equals the layer length of N. This is a positive certificate,
without a claim that failure to stop after some prescribed number of
steps decides non-finiteness.

Now take a finite family T_i of functorially finite torsion classes.
Choose a common C by Auslander's first theorem and take Q to be the
sum of the minimal determiners from §1. Then

    ⋂ T_i = ^⊥Q,      p(X) = ⋂ t_{T_i}(X).

The map f is equally the inverse for the **intersection** of the
coordinates t_{T_i}(C) under the left C-bijection. Indeed the composites
of either inverse at every Y are the maps landing in p(Y), so their
minimal representatives are isomorphic. Thus the recursion starts from
exactly the problematic intersection of ideal approximations and corrects
it whenever an ordinary approximation exists. In the type A₂ example
in §5 of the earlier note, p is zero on both simples and sends P to its
simple radical. Thus p²=0 and the second step replaces (0,i):A → P by
A → 0, as required.

## 3. A complete family of infinite-type examples

Take the Kronecker quiver with two arrows from 1 to 2. Write R_d for
the homogeneous forms of degree d in k[x,y], zero in negative degrees,
and take

    P_j = (R_{j−1} ⇉ R_j)       (multiplication by x and y),   j≥0.

Thus A=P₀ ⊕ P₁ as a module. Take a finite subset J of the nonnegative
integers and C=⊕_{j∈J}P_j. Then F_C has exactly |J|+1 elements. They
form the chain consisting of mod A and the classes ^⊥P_m for m ∈ J,
the latter decreasing with m. Their coordinates are respectively C and

    U_m = ⊕_{j∈J, j>m} P_j.

Indeed Hom(P_i,P_j)=R_{j−i} by multiplication. For i=0 this is
evaluation on 1 at vertex 2. For i>0 the images of the monomial basis
at vertex 1 satisfy y v_l = x v_{l+1}, forcing a common multiplier by
coprimality, and vertex 2 is then determined. Thus each P_j is
indecomposable, their submodule closures are nested by the resulting
embeddings, and no P_j with j>m maps nontrivially to P_m.
The Euler formula for the hereditary quiver gives Ext¹(P_m,P_m)=0
since m²+(m+1)²−2m(m+1)=1. Hence Ext¹(L,P_m)=0 for any L ∈ Sub P_m
by heredity. Given an extension of N by L in Sub P_m, extend an
embedding of L into copies of P_m across the middle term and adjoin the
composite to N and its embedding. This embeds the middle term too.
Section 1 now gives precisely the list above, and the Hom formula
computes and distinguishes its coordinates.

One may also see directly how the finite torsion-part candidates are
filtered. For Hom(U,C/U)=0 the projections preserve U. If a component
in P_j is nonzero and proper, its quotient is nonzero with dimension at
vertex 2 at most that at vertex 1. Indeed every nonzero submodule of
P_j has strictly larger dimension at vertex 2. For source space W≠0,
xW+yW has dimension at least dim W+1, since xW=yW would make W stable
under multiplication by y/x, impossible in a finite-dimensional space
of forms. The assertion for W=0 is immediate. Every nonzero submodule of
a sum of P_j also has this strict inequality by projecting successively
onto each summand. Therefore this nonzero quotient cannot embed in any
power of C, so test (ii) of Claim 8 fails. If all components are zero
or full, full invariance forces an upper segment by the Hom formula.
These are precisely the listed coordinates, all of which pass.

Here are the actual **inverse maps**. For m ∈ J put n=m+1. On P_i,
i=0,1, use

    u_i : P_i → P_n^{n−i+1}

with components multiplication by all monomials of degree n−i in
descending x order. The inverse for U_m is u₀ ⊕ u₁. For the top
coordinate it is 1_A.

To verify the formula, let d=n−i. There is an exact sequence

    0 → P_i → P_n^{d+1} → P_{n+1}^d → 0.

The first map is u_i and the second takes successive pairs (a,b) to
ya−xb. The common-multiplier calculation gives the kernel in each
degree and dimensions imply surjectivity, including d=0.
For completeness, for any Y=(V ⇉ W) with arrows a,b we have

    D Ext¹(P_s,Y) ≅ Hom(Y,P_{s−2})        (s≥2).

Indeed in the two-arrow Hom complex the coboundaries are pairs
(a v_l−w_l, b v_l−w_{l+1}) for 1≤l≤s. Eliminating the w_l leaves
the cokernel of (v_l) ↦ (b v_l−a v_{l+1})_{l<s}; this computes
extensions by the usual vertexwise splitting and change of splitting.
Its dual kernel consists of φ₁,…,φ_{s−1} in DW satisfying φ₁b=0,
φ_l b=φ_{l−1}a for 2≤l<s, and φ_{s−1}a=0. These are precisely the rows
of the vertex-2 map to P_{s−2}, with vertex-1 rows φ_l a for l≤s−2.

Consequently if Y ∈ ^⊥P_m then Ext¹(P_{n+1},Y)=0. Every map from P_i
to Y extends across u_i, and P_n itself belongs to ^⊥P_m. The sum is
left minimal since End(P_n)=k and its components, viewed as maps out
of A, are linearly independent. It is therefore the required inverse
by §1. This computation is analytic over every field.

## Canonical implications

The minimal-determiner description, exact stopping criterion and explicit
Kronecker family address the three recorded applications. The older
torsion-part estimate remains useful for the entire candidate set.
No new thread, computation or manuscript is involved.
