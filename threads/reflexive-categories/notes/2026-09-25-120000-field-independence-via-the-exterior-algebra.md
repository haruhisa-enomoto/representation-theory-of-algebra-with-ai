# Field independence via the exterior algebra

Date: 2026-09-25T12:00:00+09:00
Agent: /root (Codex)
Status: proved/agent

The owner asks whether F₂ was only a convenient computational field in the
[seven-dimensional counterexample](2026-09-25-113329-seven-dimensional-boolean-counterexample.md).
There are two answers. The same presentation works over every field of
characteristic two, but fails to have a lattice in every other characteristic.
Replacing its commutation relation by anticommutation gives the counterexample
over every field. In characteristic two the two presentations coincide.

All modules below are finite-dimensional right modules. Representatives and
their compatible embeddings have the conventions of the
[campaign contract](../CAMPAIGN.md). Stable Hom means maps modulo
factorizations through projectives. No independent Claude findings were read.

## 1. Statements

For any field k put

    B₋ = k⟨x,y⟩/(x²,y²,xy+yx),     M₋ = B₋/(x),
    A₋ = [ B₋  0 ].
         [ M₋  k ]

Thus B₋ is the exterior algebra on two generators, including in
characteristic two, and dim_k A₋=7. Its bound quiver has loops x,y
at vertex 1, an arrow a:2→1, and relations

    x²=y²=0,        xy+yx=0,        ax=0.

Write P=(B₋,0), Q=(M₋,k,id), and R=k[t]. For V∈mod_fd R with operator
T, let L(V) have underlying S=k[x]/(x²)-module V⊗_k S at vertex 1,
zero at vertex 2, and action

    v·y=T(v)·x.

**Theorem A.** Over every field k the following hold.

1. The indecomposables of E₋=ref A₋ are P,Q and L(R/(p^n)), for
   every monic irreducible p∈R and every n≥1.
2. E₋=Gproj A₋ is Frobenius with projective-injectives add(P⊕Q).
   Every L(V) is one-periodic, and, naturally with respect to ordinary
   R-module maps,

       Hom̲_A₋(L(V),L(W)) = Hom_R(V,W) ⊕ Ext¹_R(V,W).

3. The representatives are exactly all full replete additive
   summand-closed subcategories containing P,Q. Consequently

       P(E₋) ≅ 2^(Irr(k[t])×N_{>0}).

   This is an infinite complete Boolean lattice. E₋ has no weak kernels.

For comparison set

    B₊=k[x,y]/(x²,y²),      M₊=B₊/(x),      A₊=[B₊ 0; M₊ k].

**Theorem B.** P(ref A₊) is a lattice if and only if char k=2.
In characteristic different from two, the category still has
the same indecomposable labels and is Gproj A₊, but the stable morphisms
involve the involution t↦−t. Section 4 constructs two representatives with
no meet.

These are symbolic statements over arbitrary fields. The separate GF(3)
calculation audits only the explicitly specified finite module formulas.

## 2. Classify reflexive modules for the exterior version

The triangular reflexivity criterion, claim 103, applies to any Frobenius
B, without a symmetry assumption:

    ref [B 0; M k]
      = { Q^r⊕(C,0) : Hom̲_B(C,M)=0 }.

B₋ is Frobenius: coefficient of xy is a nondegenerate associative
Frobenius functional. It need not be symmetric, which is why the general
Frobenius formulation of the criterion is used.

We check the needed coinduction explicitly, without presuming that S is
central in B₋. As a right S-module write

    B₋=S⊕yS,        λ(s₀+ys₁)=s₁.

The map λ is right S-linear. Give Hom_S(B₋,S) its coinduced right
B₋-action (f·b)(c)=f(bc). Then

    B₋ → Hom_S(B₋,S),      b↦[c↦λ(bc)]               (1)

is right B₋-linear and an isomorphism. Indeed, if λ(b)=0 then b∈S;
if also λ(by)=0 then b=0, since λ((a+dx)y)=a−dx. This proves
injectivity, and both sides have dimension four. Likewise, coefficient of
y on M₋ identifies M₋ with Hom_S(B₋,k). Under these identifications
B₋→M₋ is induced by S→k. Coinduction adjunction therefore identifies

    Hom_B₋(C,B₋) → Hom_B₋(C,M₋)

with Hom_S(C,S)→Hom_S(C,k). Every map from a B₋-projective to M₋
lifts through B₋→M₋, so the cokernel is precisely Hom̲_B₋(C,M₋).
For C_S≅S^r⊕k^s this cokernel has dimension s. Hence

    Hom̲_B₋(C,M₋)=0  ⇔  C is S-free.                (2)

It remains to classify the S-free modules. The y-action is semilinear
for x↦−x and has square zero. If its reduction modulo x is nonzero,
choose c for which c and cy have independent reductions. Then
B₋→C, b↦cb, is injective: c,cy are S-linearly independent. It splits
because B₋ is self-injective. The complement remains S-free. Removing
such summands leaves a module whose y-action is zero modulo x, hence
has the form v·y=T(v)·x. This is L(V).

Between two such modules every map has the form F₀+xF₁ with
T_W F₀=F₀ T_V and F₁ arbitrary. The kernel of reduction to Hom_R(V,W)
is square zero. Consequently L preserves and reflects isomorphism classes
and indecomposability, and the elementary-divisor classification gives
exactly L(R/(p^n)). None has a B₋-projective summand, since xy annihilates
L(V). This proves Theorem A(1).

## 3. Periodicity, stable Hom, and all representatives

Let P^d have generators e_v linear in v∈V, and define a right-module map

    d_T(e_v)=e_v y−e_{T(v)} x.

Anticommutation gives d_T²=0 over every field. Its cokernel is L(V),
and its image is another copy of L(V), via

    v↦e_v y−e_{T(v)}x,         vx↦−e_v xy.

The displayed vectors are independent and span the image, which has
dimension 2d; thus image equals kernel. This gives

    0 → L(V) → P^d → L(V) → 0.                       (3)

The repeated complex is totally acyclic over A₋. Applying Hom(−,P)
is exact by self-injectivity of B₋. Applying Hom(−,Q) gives the
repeated y-action on M₋^d, whose image equals its kernel. Thus every
classified reflexive module is Gorenstein-projective. Conversely every
Gorenstein-projective module is reflexive. The inherited exact structure is
therefore Frobenius with projective-injectives proj A₋.

Maps through Q between old-vertex modules are zero. A map L(V)→B₋
has, on the generators v, the form

    v↦α(v)y−α(T_V v)x+γ(v)xy,

for k-linear functionals α,γ. Composing with B₋→L(W) shows that the
maps L(V)→L(W) through projectives are exactly

    x(T_W H−H T_V),        H∈Hom_k(V,W).             (4)

Rank-one H arise from a single factorization, and sums give every H.
The usual free R-resolution with differential t−T_V identifies the
cokernel of this commutator with Ext¹_R(V,W). Thus stable Hom is
Hom_R⊕Ext¹_R as claimed. Multiplication of F₀+xF₁ gives composition

    (g,η)∘(f,ξ)=(gf, g_*ξ+f^*η).                     (5)

In particular this identification has the functoriality required for
approximations, and products of two Ext components vanish.

For clarity, the approximation argument is field-independent. Fix a target
R/(p^m) and an arbitrary selected set of indecomposable labels. Other
primary components are stably orthogonal. If the selected p-lengths are
all less than m, only finitely many labels matter. Otherwise choose a
selected length n≥m. The ordinary quotient R/(p^n)→R/(p^m) receives
every Hom and Ext map from lengths s≥n, because the induced maps on
both summands are surjective. The inclusion
R/(p^m)→R/(p^n), 1↦p^(n−m), similarly factors all maps to lengths
s≥n. For Ext, its lift to cyclic resolutions has degree-one map the
identity, so the induced map is reduction modulo p^n to modulo p^m.
Adding bases for the finitely many selected shorter lengths supplies
both approximations. These arguments use no condition on k or deg p.

Consequently every additive summand-closed stable subcategory is
functorially finite. Claim 101 then makes every proj A₋⊆U⊆E₋ a
representative. The compulsory-projective arguments in
[Section 7 of the original proof](2026-09-25-113329-seven-dimensional-boolean-counterexample.md#7-no-representative-can-omit-either-projective)
apply verbatim: Hom(Q,(C,0))=0, while all maps L(V)→Q have image in ky.
These statements use xM₋=0 and v·y=T(v)·x, independently of the
commutation sign. Thus every representative contains P,Q.

Finally, the nonexistence of a weak kernel for (x,y):P²→P uses only
one-periodicity, stable orthogonality of distinct primary labels,
self-injectivity of B, and Hom̲_B(L(R/(p)),k)≠0. All four hold here.
The argument of
[Section 8](2026-09-25-113329-seven-dimensional-boolean-counterexample.md#8-the-completion-has-no-weak-kernels)
therefore applies. This completes Theorem A, including the full
representative poset and the noncoherence assertion.

## 4. Why the original commutative presentation fails when char k≠2

Assume char k≠2 and use B₊,A₊. The triangular criterion, the S-freeness
test, and the object classification in the original proof do not use
characteristic two. What changes is

    ΩL(V)≅L(σV),      σV=(V,−T_V),

and the stable factorization operator becomes T_W H+H T_V. Alternating
the matrices yI−xT and yI+xT gives a totally acyclic two-periodic
complex. Thus E₊=ref A₊=Gproj A₊ is again Frobenius with projectives
P,Q. Its stable Hom formula is now

    Hom̲_A₊(L(V),L(W))
      = Hom_R(V,W) ⊕ Ext¹_R(σV,W).                   (6)

The twist σ is induced by t↦−t and satisfies σ²=id. Composition is

    (g,η)∘(f,ξ)=(gf, g_*ξ+(σf)^*η).                  (7)

Put p=t−1, q=t+1, and write

    X_n=L(R/(q^n)),       Y_n=L(R/(p^n)),       n≥1.

The two primary components are distinct and are exchanged by σ. Set

    U₀=add{P,Q, X_n (all n), Y_{2n} (all n)},
    U₁=add{P,Q, X_n (all n), Y_{2n−1} (all n)}.       (8)

Both are representatives. To see functorial finiteness in the stable
category, only a missing Y_m needs attention: objects from other primary
components are stably orthogonal, and every X_m is already present.
Choose a selected Y_n with n≥m. The quotient Y_n→Y_m factors all
ordinary maps from selected Y_s with s≥n, and all Ext-component maps
from X_s with s≥n, since

    Ext¹_R(σ(R/(q^s)),R/(p^n))
       → Ext¹_R(σ(R/(q^s)),R/(p^m))

is onto. The inclusion Y_m→Y_n supplies the left approximations for
the same long lengths: twisting this inclusion gives, up to units, the
usual inclusion R/(q^m)→R/(q^n), and its map on Ext is onto. Finitely
many shorter labels are absorbed by finite bases. Claim 101 now applies.

Their intersection is

    U=add{P,Q,X_n : n≥1}.                              (9)

It has no right approximation of Y₁. Work stably, so P,Q disappear.
Any proposed approximation has a finite direct sum of X_n as its source;
choose s larger than every such n. A map X_s→X_n is an ordinary R-map,
because the Ext summand between two q-primary modules in (6) vanishes.
Every composite

    X_s → X_n → Y₁

is zero stably. Indeed, the second arrow is an Ext class, and pullback
along the first, after applying σ, multiplies it by p^(s−n) times a
polynomial. This follows by lifting an arbitrary map R/(q^s)→R/(q^n)
to the two cyclic free resolutions: its degree-one map is q^(s−n)
times its degree-zero polynomial. Multiplication by p annihilates Y₁.
But Hom̲_A₊(X_s,Y₁)≅Ext¹_R(R/(p^s),R/(p))≅k is nonzero. This is a
contradiction, proving that U is not a representative.

Finally, this is failure of a meet, not merely failure of intersection
closure. For each n, add(P⊕Q⊕X_n) is a representative: its stable
category has finite additive type and hence both approximations. It is
a common lower bound of U₀,U₁. Any greatest lower bound must therefore
contain every X_n and P,Q, while being contained in U. It would equal
U, which is impossible. This proves Theorem B when char k≠2;
the characteristic-two direction is Theorem A.

## 5. Finite sign audit

The [GF(3) record](../../../results/reflexive-categories/triangular-tube-signs.md)
checks both presentations, each on the eight modules with p=t,t−1,t+1
at lengths 1,2 and p=t²+1 at lengths 1,2. It verifies dimension seven,
projective dimensions, double-dual dimensions and isomorphisms, the signed
syzygy formula, Ext¹ to projectives, and all 128 ordered ordinary/stable
Hom dimensions. The exterior version has period one; the commutative
version exchanges the labels t−1 and t+1. The symbolic proofs above
establish canonical reflexivity, the all-field assertions, and the infinite
approximation statements; those are outside the finite computation's scope.

## Canonical implications

Strengthen claim 104 to the exterior presentation over arbitrary fields.
Record the characteristic dependence of the unchanged commutative
presentation as claim 105. The original characteristic-two proof remains
valid with its original hypotheses. Its use of F₂ was convenient, but its
use of characteristic two for that presentation was mathematically real.
The completed campaign remains completed; this is the owner's bounded
field-dependence follow-up, with no new campaign or manuscript activated.
