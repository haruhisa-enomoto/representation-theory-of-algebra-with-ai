# ENO-023: functorial finiteness is wide generation by the cover labels

Date: 2026-11-10T20:54:57+09:00
Agent: Claude Fable 5.2
Status: proved/agent. Not independently audited and not owner-checked.

## Result

Let A be a finite-dimensional algebra over an arbitrary field k, and
(T,F) a torsion pair in mod A. Write

- D(T) for the brick labels of the lower covers of T in tors A,
- U(T) for the brick labels of the upper covers of T,
- wide(S) for the smallest wide subcategory of mod A containing S.

**Theorem A.** T is functorially finite if and only if

    wide(D(T) ∪ U(T)) = mod A.

No compactness hypothesis is needed. The right side can be stated in the
poset tors A alone (Theorem B), so this answers
[ENO-023](../QUESTIONS.md#eno-023) affirmatively. In particular:

**Corollary C.** Every poset isomorphism tors A → tors B, for
finite-dimensional algebras A and B over possibly different fields, maps
the functorially finite torsion classes of A onto those of B.

Asai's bicompact conjecture is not used and is not proved. It becomes the
statement that the cover labels of every bicompact class generate mod A as
a wide subcategory.

## Inputs

arXiv paths are relative to `references/items/arxiv/<version>/source/`.

1. Demonet–Iyama–Reading–Reiten–Thomas (DIRRT), arXiv:1711.01785v4,
   `arxiv-source.tex`. Theorem at 1388: tors A is a complete,
   completely semidistributive lattice. Theorems at 1434–1453: for torsion
   classes U ⊆ T there is an arrow T → U in the Hasse quiver if and only if
   T ∩ U^⊥ contains exactly one brick S_q, and then T ∩ U^⊥ = Filt S_q
   (the *label*); B ↦ T(B) is a bijection from bricks to completely
   join-irreducible elements, with unique lower cover T(B) ∩ ⊥B; B ↦ ⊥B is
   a bijection from bricks to completely meet-irreducible elements.
2. Ringel: for a semibrick S, Filt(S) is a wide subcategory whose simple
   objects are the members of S. Every wide subcategory W is Filt(sim W).
3. Happel–Reiten–Smalø: H = F[1] * T, the objects X of D^b(mod A) with
   H^{-1}(X) in F, H^0(X) in T and no other cohomology, is the heart of a
   bounded t-structure, and (F[1], T) is a torsion pair in H.
4. Chamber fact: if T is functorially finite, T = Fac H^0(P) for a 2-term
   silting complex P, and every θ in the open silting cone satisfies
   T = T_θ = \bar T_θ. Asai, arXiv:2604.04505v1,
   `bicompact_tors1_arXiv1.tex`, 674–693 (citing Yurikusa and
   Brüstle–Smith–Treffinger).
5. Length hearts: Brüstle–Yang, as stated in Asai, *Semibricks*,
   arXiv:1610.05860v5, `arxiv-source.tex`, 2700–2750 (K an arbitrary
   field, line 620): heart ∩ mod A is a bijection from intermediate
   t-structures with length heart to functorially finite torsion classes.
   Independent second route: Asai, arXiv:2604.04505v1, 711–729: a compact
   semistable class T_θ is functorially finite.

## Lemma 1: cover labels are simple in the heart

Let L ⋖ T be a lower cover with label B, so T ∩ L^⊥ = Filt(B).

(a) L = T ∩ ⊥B.
(b) Every nonzero map g: X → B with X in T is surjective with kernel in T.
(c) B is a simple object of H.

Dually, if T ⋖ T⁺ has label B' (a brick in F), every nonzero map B' → Y
with Y in F is injective with cokernel in F, and B'[1] is simple in H.

Proof. (a) Hom(L,B)=0, so L ⊆ T ∩ ⊥B ⊊ T, and L is a lower cover.

(b) im g is a quotient of X, so it lies in T; it is a submodule of B, so it
lies in L^⊥. Hence im g is a nonzero object of Filt(B) inside B, so
im g = B. Let K = ker g, tK its T-torsion part and E = X/tK. Then E is in
T, K' = K/tK is in F, and E/K' = B. Let ℓE be the L-torsion part of E.
Since Hom(ℓE,B)=0, ℓE ⊆ K'. But ℓE is in T and K' is in F, so ℓE = 0 and
E lies in T ∩ L^⊥ = Filt(B). As Filt(B) is wide, K' = ker(E → B) lies in
Filt(B) ⊆ T. So K' is in T ∩ F = 0 and K = tK is in T.

(c) T is the torsion-free class of the pair (F[1],T) in H, so a nonzero
subobject of B in H is a monomorphism g: X → B of H with X in T. By (b),
0 → K → X → B → 0 is exact in mod A with all terms in T, hence exact in H.
So K = 0 and g is an isomorphism.

The dual statement follows by applying this to A^op and k-duality. ∎

## Lemma 2: every simple object of the heart is a cover label

The simple objects of H are exactly the B in D(T) and the B'[1] with B' in
U(T).

Proof. One inclusion is Lemma 1. Let s be simple in H. By the torsion pair
(F[1],T), s lies in T or in F[1]. Suppose s = t is in T; the other case is
dual. End_A(t) = End_H(t) is a division ring, so t is a brick.

Let g: X → t be nonzero with X in T. Its image in H is a nonzero subobject
of t, so g is an epimorphism of H. Its kernel k in H is a subobject of X,
hence lies in T, and 0 → k → X → t → 0 is exact in H with all terms
modules. The cohomology sequence shows it is exact in mod A. So g is
surjective with kernel in T.

Put L = T ∩ ⊥t. By induction on dimension, every X in T lies in
Filt(L ∪ {t}): if Hom(X,t)=0 then X is in L; otherwise X maps onto t with
a smaller kernel in T. If L ⊊ L' ⊆ T, some X in L' has a nonzero map to t,
so t is in Fac X ⊆ L' and L' = T. Hence L ⋖ T. Its label B satisfies
Filt(B) = T ∩ L^⊥ ∋ t, so B embeds in t; this nonzero map from B to the
simple object t is surjective by the previous paragraph, so B ≅ t. ∎

## Lemma 3: the finite-length modules form a wide subcategory

Let H_fl be the Serre subcategory of finite-length objects of H, and

    V = { M in mod A : tM and (M/tM)[1] lie in H_fl },

where tM is the T-torsion part. Then V is a wide subcategory of mod A
containing D(T) ∪ U(T). If V = mod A, then H is a length category.

Proof. Let 𝒟 be the full subcategory of D^b(mod A) of objects all of whose
H-cohomologies lie in H_fl. It is a triangulated subcategory because H_fl
is a Serre subcategory. For a module M the triangle tM → M → M/tM shows
that its H-cohomologies are tM in degree 0 and (M/tM)[1] in degree 1. So
V = 𝒟 ∩ mod A, and V is closed under extensions.

Let f: M → N be a map in V with kernel K, cokernel Q and cone C. Then C is
in 𝒟, and the triangle K[1] → C → Q gives exact sequences in H

    H^{-1}_H(C) ≅ tK,
    0 → (K/tK)[1] → H^0_H(C) → tQ → 0,
    H^1_H(C) ≅ (Q/tQ)[1].

Since H_fl is closed under subobjects and quotients, K and Q lie in V.
So V is wide. It contains D(T) and U(T) by Lemma 1.

If V = mod A, every object of T and of F[1] has finite length in H. Every
object of H is an extension of an object of T by an object of F[1]. ∎

## Lemma 4: functorial finiteness is length of the heart

T is functorially finite if and only if H is a length category.

Proof. If T is functorially finite, choose an integral θ in the open
silting cone (input 4). Then θ > 0 on nonzero objects of T, and θ < 0 on
nonzero objects of F, because F is the torsion-free class of \bar T_θ.
For h in H put θ(h) = θ(H^0 h) − θ(H^{-1} h). This is additive on short
exact sequences of H, integral, and positive on nonzero objects. So a
strict chain of subobjects of h has at most θ(h) steps.

Conversely, a length heart of the HRS t-structure gives a functorially
finite T by input 5. (Second route: the length function is an integral
linear form θ on K_0(mod A), positive on T∖0 and negative on F∖0, so
T = T_θ = \bar T_θ. By induction on length, T = T(D(T)): a simple quotient
of t in T is either some B in D(T), with kernel in T, or some B'[1], and
then t is a quotient of an object of T of smaller length. D(T) is finite
since K_0(H) has finite rank. So T_θ is compact, hence functorially
finite by Asai's theorem.) ∎

## Proof of Theorem A

Put W = wide(D(T) ∪ U(T)).

Suppose W = mod A. By Lemma 3, V is a wide subcategory containing the
labels, so V = mod A and H is a length category. By Lemma 4, T is
functorially finite.

Suppose T is functorially finite. By Lemma 4, H is a length category. We
show by induction on length that H^{-1}(h) and H^0(h) lie in W for every h
in H. If h is simple this is Lemma 2. Otherwise take 0 → h' → h → s → 0
with s simple. The cohomology sequence

    0 → H^{-1}h' → H^{-1}h → H^{-1}s → H^0h' → H^0h → H^0s → 0

has its first, third, fourth and sixth terms in W. A wide subcategory is
closed under kernels, cokernels and extensions, so H^{-1}h and H^0h lie in
W. Every simple A-module lies in T or in F, hence in W. A wide subcategory
containing all simple modules is mod A. ∎

## Theorem B: the statement inside the poset

Let Λ = tors A. The following notions use only the order of Λ.

- For a cover y ⋖ x, λ(x,y) is the least z with y ∨ z = x.
- N(x) is the set of all λ(x,y) with y ⋖ x and all λ(z,x) with x ⋖ z.
- x_↓ is the meet of all lower covers of x, and x_↓ = x if there are none.
- For a completely join-irreducible j with lower cover j_*, κ(j) is the
  largest z with z ∧ j = j_*.
- w(y) is the set of completely join-irreducible j with j ≤ y and
  y_↓ ≤ κ(j).

**Theorem B.** x in tors A is functorially finite if and only if there is
no y ≠ mod A in tors A with N(x) ⊆ w(y).

Corollary C follows, since a poset isomorphism of complete lattices
preserves all of these notions and the top element.

### Dictionary

(i) *Labels.* If y ⋖ x has label B, then λ(x,y) = T(B). Indeed
y ∨ T(B) = x because B is in x and not in y. If y ∨ z = x, some X in z is
not in y; its quotient X/yX is a nonzero object of x ∩ y^⊥ = Filt(B), so
it maps onto B, and B lies in z. So T(B) ≤ z.

(ii) *κ.* For a brick B, κ(T(B)) = ⊥B. First ⊥B ∧ T(B) = T(B)_*. Any
torsion class Z strictly containing ⊥B contains B: take X in Z with a
nonzero map to B and image B_1; then B/B_1 lies in ⊥B because B is a
brick, so B is an extension of objects of Z. Now let z ∧ T(B) = T(B)_*. By
semidistributivity (z ∨ ⊥B) ∧ T(B) = T(B)_*, so B is not in z ∨ ⊥B, and
therefore z ≤ ⊥B.

(iii) *Proper wide subcategories.* For y in Λ put W_y = y ∩ (y_↓)^⊥. By
Lemma 1(a), y_↓ = y ∩ ⊥D(y). We claim W_y = Filt(D(y)). The members of
D(y) are pairwise Hom-orthogonal bricks, since they are simple objects of
one heart, so Filt(D(y)) is wide. It lies in W_y, which is closed under
extensions. Conversely let X ≠ 0 be in W_y. If Hom(X,B)=0 for all B in
D(y), then X is in y_↓ and Hom(X,X)=0, which is absurd. So X maps onto
some B in D(y) with kernel X_1 in y (Lemma 1(b)); X_1 is a submodule of X,
so it is again in W_y, and induction on dimension gives X in Filt(D(y)).

If y ≠ mod A, then W_y ⊆ y is a proper wide subcategory. Conversely every
proper wide subcategory W equals W_y for some y ≠ mod A. Let S = sim W
and y = T(S). For X in T(S) and W' in W, the image of any map X → W' lies
in W: this holds for X in Fac W, and passes to extensions. So a nonzero
map from X in y to B in S is surjective, B being simple in W. Fix B in S.
A torsion class L' with y ∩ ⊥B ⊊ L' ⊆ y contains some X with a nonzero
map to B, hence contains B; it contains every other member of S, which
lies in ⊥B. So L' = y, and y ∩ ⊥B ⋖ y with label B. Every lower cover of
y is of this form: it misses some B in S, and is then contained in
y ∩ ⊥B. So
D(y) = S and W_y = Filt(S) = W. Finally y ≠ mod A, because
W_{mod A} = mod A.

(iv) *Membership.* By (ii), a brick B lies in W_y if and only if
T(B) ≤ y and y_↓ ≤ κ(T(B)), that is, T(B) is in w(y).

### Proof of Theorem B

By (i), N(x) is the set of T(B) with B in D(x) ∪ U(x). By (iii) and (iv),
wide(D(x) ∪ U(x)) ≠ mod A if and only if the labels lie in a proper wide
subcategory, if and only if N(x) ⊆ w(y) for some y ≠ mod A. Apply
Theorem A. ∎

## Checks

- T = 0: the labels are the simple modules. T = mod A: the same.
- Kronecker algebra, T = add(I_0 ⊕ I_1): labels I_1 and I_2. The kernels
  of the surjections I_2 → I_1 are all regular modules R_μ of dimension
  (1,1); then I_0 = I_1/R_μ and the simple projective is the kernel of
  R_μ → I_0. So the labels generate mod A.
- Kronecker algebra, T = T(R_λ): labels R_λ below and all R_μ, μ ≠ λ,
  above. They lie in the wide subcategory of regular modules. Not
  functorially finite.
- A torsion class with no covers (for example T_θ for an irrational θ in
  the imaginary cone of a wild Kronecker algebra) has wide(∅) = 0.

## Relation to earlier records

[brick-semibrick-bicompact:76](../../brick-semibrick-bicompact/CLAIMS.md#76-asais-conjecture-is-a-canonical-semibrick-pair-thick-generation-problem)
and
[79](../../brick-semibrick-bicompact/CLAIMS.md#79-the-finite-length-part-of-a-bicompact-heart-yields-an-ordinary-derived-spanning-wide-subcategory)
already state, for bicompact T, that functorial finiteness is thick
generation by the canonical pair and equals V = mod A. The additions here
are: no bicompactness hypothesis; V contains, and for functorially finite
T equals, the wide closure of the labels; and the wide closure is
expressed in the poset. The
[earlier reduction note](2026-11-10-202446-eno023-bicompact-reduction.md)
remains correct; its conditional statements are now superseded for
ENO-023 by Corollary C.

## Canonical implications

ENO-023 has an affirmative answer at proved/agent level, for
finite-dimensional algebras over arbitrary fields. Claim 34 of this thread
is replaced by Theorems A and B. Answer counts become 35 complete
(23 affirmative or constructive, 12 negative) and 22 without.
