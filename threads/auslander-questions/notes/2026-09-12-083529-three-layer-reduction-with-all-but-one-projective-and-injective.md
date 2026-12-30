# The three-layer reduction can include all but one projective and injective

Date: 2026-09-12T08:35:29+09:00
Agent: /root
Status: proved/agent; equivalent-strength reduction, not a resolution

A [matrix enlargement](2026-09-12-084902-bounded-length-approximations-retain-the-full-question.md)
strengthens the fixed-simple conclusion to fixed minimal approximations
of all modules through any prescribed length n≥2. It also gives a
rigid infinite union whose first missing right approximation occurs
at a brick of length n+1. The construction below is its input.

Over every field, the full AUS-036 question reduces to connected
elementary algebras Γ with three simples, radical cube zero and
global dimension exactly two, and subcategories containing exactly
two of the three indecomposable ordinary projectives and exactly
two of the three indecomposable ordinary injectives. The four
specified objects belong to both relative families. All minimal
left and right approximations of the three ordinary simples are
fixed, independently of the original subcategory.

The reduction applies to arbitrary extension-closed functorially
finite subcategories, not only to rigid ones. Each relative count
increases by four. The missing projective and injective cannot
simply be adjoined: there are explicit nonzero cross-Ext¹ groups
already with the four added objects.

Use finite right modules and D=Hom_k(−,k). Let A be a unital
finite-dimensional k-algebra of dimension d≥3, and put

```text
Γ = [ k·1_A    A       A   ],       E(M)=M³.
    [   0    k·1_A    A   ]
    [   0      0    k·1_A ]
```

The [original three-layer proof](2026-09-11-231611-three-layer-reduction-and-the-self-injective-boundary.md)
establishes that E is an exact fully faithful wide embedding
with both finite-module adjoints. It preserves both approximation
properties, extension closure and the two relative families.
It also gives dim Γ=3+3d and gl.dim Γ≤2. The simple at vertex
zero has a nonzero second projective in its minimal resolution,
of multiplicity d²−d, so gl.dim Γ=2 in the present range.

Write P_i=e_iΓ and I_i=D(Γe_i). Define

```text
T = P₁ ⊕ P₂ ⊕ I₀ ⊕ I₁.
```

**Theorem.** The module T is rigid and, for every finite A-module M,

```text
Ext¹_Γ(E(M),T)=0=Ext¹_Γ(T,E(M)).                         (1)
```

Consequently, for every AUS-036 subcategory C⊆mod A,

```text
C⁺ = add(E(C)∪{T})
```

is extension-closed and functorially finite, and

```text
P(C⁺) = add(E(P(C))∪{T}),
I(C⁺) = add(E(I(C))∪{T}).                               (2)
```

Here T has four pairwise nonisomorphic indecomposable summands,
none in the essential image of E. Thus both counts increase by
exactly four, including the case of infinite counts.

## The first-extension calculation toward projectives

For a finite A-module M, form two ordinary free A-module
presentations, without imposing minimality:

```text
0 → K → M⊗_k A ─μ→ M → 0,
0 → L → K⊗_k A ─μ_K→ K → 0,
```

where μ(m⊗a)=ma and μ_K(v⊗a)=va. The kernel K of the
first sequence inherits its right A-action from M⊗_k A.
These give the following projective Γ-resolution:

```text
0 → L⊗_k P₂ → K⊗_k P₁ → M⊗_k P₀ → E(M) → 0.           (3)
```

Indeed, the kernel of the last map has vertex spaces (0,K,K),
with the arrows from vertex one to vertex two given by the
right A-action. The preceding map is the identity at vertex
one and μ_K at vertex two; its kernel is (0,0,L).

Applying Hom_Γ(−,P₂) to (3) immediately gives
Ext¹_Γ(E(M),P₂)=0. For P₁, a degree-one cochain is a linear
functional λ:K→k. It lies in the kernel of the next differential
exactly when

```text
K⊗_k A → A,       v⊗a ↦ λ(v)a
```

vanishes on L. Equivalently, it factors through an A-linear
map β:K→A with β(v)=λ(v)1_A. Such a map is zero when d>1:
if λ(v)≠0, A-linearity would put the whole right ideal A
inside the line k·1_A. Therefore

```text
Ext¹_Γ(E(M),P₁)=Ext¹_Γ(E(M),P₂)=0.                      (4)
```

The same resolution gives a useful exact description of the
defect for the remaining projective:

```text
0 → Hom_k(M,k) → Hom_A(K,A)
  → Ext¹_Γ(E(M),P₀) → 0.                               (5)
```

The first map restricts the A-linear map m⊗a↦α(m)a to K.
It is injective: if the restriction vanishes, the map factors
through an A-linear M→A with image in k·1_A, which must be
zero by the same argument. A cochain β:K→A is in the kernel
of the next differential precisely when it is A-linear, since
β(v)a must factor through μ_K. This proves (5).

Writing m=dim_k M and applying Hom_A(−,A) to the first free
presentation gives the numerical identity

```text
dim Ext¹_Γ(E(M),P₀)
  = m(d−1) − dim Hom_A(M,A) + dim Ext¹_A(M,A).            (6)
```

For example, taking M=A gives d(d−2). More generally, if A is
Frobenius, (6) is m(d−2) for every M. Thus for a Frobenius
input with d≥3, adjoining P₀ to a nonzero rigid image always
destroys rigidity.

Transposing the triangular presentation and reversing the three
vertices identifies Γ(A)^op with Γ(A^op). Duality sends E(M)
to E(DM), and sends I₀,I₁ to P₂,P₁ respectively. Applying
(4) on that side therefore gives

```text
Ext¹_Γ(I₀,E(M))=Ext¹_Γ(I₁,E(M))=0.                      (7)
```

Ordinary projectivity and injectivity give the other directions
in (1). It remains to check that T itself is rigid.

## The four added objects are mutually rigid

Only Ext¹_Γ(I_i,P_j), with i=0,1 and j=1,2, need checking.
All the other ordered pairs have an ordinary projective in
the first variable or an ordinary injective in the second.
The relevant vertex spaces are

```text
P₁=(0,k,A),    P₂=(0,0,k),    I₀=(k,0,0),    I₁=(DA,k,0).
```

For P₁ the arrow labelled b from one to two is t↦tb.
For I₁ the arrow labelled a from zero to one is f↦f(a).
Every composite of these two sorts of arrows depends on
the product ab∈A, by the defining relations of Γ.

An extension of I₀ by P₂ has zero middle vertex. Its maps
from zero to two must vanish because every c∈A is a product
c·1. Thus it splits.

For an extension of I₀ by P₁, write its new arrow maps as
u:A→k and w:A→A. The relation is u(a)b=w(ab). Taking a=1
and b=1 gives u(a)1=u(1)a. Since d>1, u=0 and then w=0,
so the extension splits.

For an extension of I₁ by P₂, a possible new arrow from one
to two is a functional v:A→k. The relation forces
f(a)v(b)=f(ab)v(1) for all a,b and f∈DA. Taking a=1 gives
v(b)1=v(1)b, so v=0 and the extension splits.

Finally consider an extension of I₁ by P₁. After splitting
the underlying vector spaces at vertex one, write its arrows as

```text
f ─a→ (f(U(a)),f(a)),
(s,t) ─b→ sb+tV(b),
```

for linear maps U,V:A→A. The arrow labelled c from zero to
two is some linear map W(c):DA→A. Compatibility with products
says

```text
f(U(a))b + f(a)V(b) = W(ab)(f).
```

Using b=1 to eliminate W and identifying Hom_k(DA,A) with
A⊗_k A, this is equivalent to

```text
U(a)⊗b + a⊗V(b) = U(ab)⊗1 + ab⊗V(1)                  (8)
```

for every a,b∈A. Put a=1 and project to
(A/k·1)⊗_k(A/k·1). One obtains

```text
overline(U(1))⊗overline(b)
  = overline(b)⊗overline(V(1))    for every b.
```

Since dim(A/k·1)≥2, both fixed vectors are zero. Indeed, if
the first were nonzero, choose a vector independent of it and
apply a functional that kills the first and not the chosen
vector. This forces the second vector to vanish and then
forces the first to vanish as well.

Write U(1)=u1 and V(1)=v1, with u,v∈k. The a=1 instance
of (8) then yields a functional λ:A→k such that

```text
U(a)=λ(a)1−va,       V(a)=λ(a)1−ua,       λ(1)=u+v.
```

Substitution into (8) gives

```text
λ(a)1⊗b + λ(b)a⊗1 − (u+v)a⊗b − λ(ab)1⊗1 = 0.         (9)
```

Projection onto (A/k·1)⊗(A/k·1) first gives u+v=0.
Projection onto A⊗(A/k·1) then gives λ(a)1⊗overline(b)=0
for every a,b, so λ=0. Thus U=u·id and V=−u·id.
The change of splitting (s,t)↦(s−ut,t) removes both maps.
This proves Ext¹_Γ(I₁,P₁)=0 and hence rigidity of T.
The calculation works in every characteristic.

## Preservation and the two missing objects

Finite sums of approximations by E(C) and by add T give both
approximations by C⁺. Equations (1) and rigidity of T make
every extension between its objects a direct sum of an extension
in E(C) and split extensions involving T. Hence C⁺ is
extension-closed. The same vanishings prove (2).

Every indecomposable summand of an image object again belongs
to the image of E, and therefore has all three vertex spaces
of the same positive dimension. Each summand of T has a zero
vertex space, so the two sets of indecomposables are disjoint.
The four summands of T are pairwise nonisomorphic. The remaining
ordinary modules P₀=(k,A,A) and I₂=(DA,DA,k) belong to neither
set. Thus C⁺ contains exactly the two stated ordinary projectives
and exactly the two stated ordinary injectives.

There is also an obstruction independent of the input category:

```text
dim Ext¹_Γ(I₀,P₀)=d−1,
dim Ext¹_Γ(I₂,P₂)=d−1.                                 (10)
```

For the first identity, use 0→rad P₀→P₀→I₀→0.
The module rad P₀ has spaces (0,A,A), with right multiplication
along the arrows, so Hom_Γ(rad P₀,P₀)≅End_A(A) has dimension d.
The image of End_Γ(P₀)=k has dimension one. The long exact
sequence gives the result. Duality gives the second identity.
Thus adjoining either missing ordinary module to add T already
loses rigidity, and the four objects cannot all remain relatively
projective and injective after that enlargement.

To cover an input algebra of any positive dimension, first
replace A by A×k×k and embed its modules as the first direct
factor. This preserves all hypotheses and both relative families
and ensures d≥3. The construction above then proves the
full-scope equivalence stated at the start. No small-dimensional
classification assumption is needed.

## Every simple approximation is fixed

Let S_i be the ordinary simple at vertex i. We have S₀=I₀
and S₂=P₂, so both belong to C⁺ and to both its relative
families. Their identity maps are minimal approximations in
both directions.

The middle simple S₁ has no maps to or from any image object:

```text
Hom_Γ(E(M),S₁)=0=Hom_Γ(S₁,E(M)).
```

For the first vanishing, compatibility with the unit arrow from
zero to one forces the middle component to be zero. For the
second, use the unit arrow from one to two.

Among the four summands of T, only P₁ maps nontrivially to
S₁, and only I₁ receives a nonzero map from S₁. Both Hom
spaces are one-dimensional. Consequently the following table
gives the minimal approximations by C⁺, by P(C⁺), and by I(C⁺):

| Simple | Minimal right approximation | Minimal left approximation |
|---|---|---|
| S₀ | id:S₀→S₀ | id:S₀→S₀ |
| S₁ | projective cover P₁→S₁ | injective envelope S₁→I₁ |
| S₂ | id:S₂→S₂ | id:S₂→S₂ |

Minimality at S₁ follows also from End_Γ(P₁)=k=End_Γ(I₁).
These objects and maps depend only on Γ, not on C. Thus even
this fixed collection of simple approximations retains the
full relative-finiteness problem, rather than merely allowing
unbounded finite examples.

## Canonical implications

Claim 34's three-layer restriction may now require the category
to contain all but one ordinary projective and all but one
ordinary injective, while retaining the full strength of
AUS-036 over each field. The transfer adds four to each relative
count. Equations (5)–(6) identify the obstruction at the remaining
projective, and (10) prevents simply adjoining either missing
object while keeping the same relative families. The simple
approximations of the category and of both relative families
are the fixed maps in the table above.

The full finiteness assertion is still unproved. The construction
does not make C⁺ resolving or coresolving and does not supply a
finite generator for either full relative family. This is an
analytic refinement of the existing reduction, with no numerical
computation, new data files, new literature extraction or manuscript
change.
