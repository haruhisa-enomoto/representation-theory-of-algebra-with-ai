# Enlarging a finite hull by deleting components of inflations

Date: 2026-12-29T06:58:27+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the hypotheses of the
finite-size AR question.
Thus C is idempotent complete, essentially small and Hom-finite
over a commutative Artinian base, with bilinear extensions, enough
projectives and injectives, and AR–Serre duality. Write Q,S,H
for closure under deflation targets, under inflation sources and
under both operations. A list denotes its full additive closure,
including isomorphic copies and summands. Sizes count indecomposable
types. In a conflation we also call the last term the cone of
the inflation, without assuming the inflation monic.

Let U be finite S-closed with B=Q(U) finite. Thus B is closed both
ways. Suppose K is indecomposable outside B and satisfies the
following condition.

**Deletion condition.** Given any inflation

    V → K^s ⊕ U₁,                  U₁ in U,

one can retain a subset of the s components into K and all the
components into U₁, and append a map to another object of B, so
that the resulting map is an inflation with cone in B. The subset
may be empty.

**Theorem.** Inside H(B,K) there are S-closed families containing B
at every finite size from |B| up to the size of H(B,K).

The point of the condition is that the discarded K components
are arbitrary. We will not need them to factor through the retained
components. This matters in the extriangulated setting.

## 1. Relative deflations

Call a conflation relative when its first arrow is a left
B-approximation. For the deflation d this says precisely that
C(l,d) is surjective for l whose AR translate is a generator of B
modulo injectives. This is the
[AR approximation test](2026-12-28-234037-one-more-object-over-a-finite-subcategory-closed-both-ways.md).
Thus the relative deflations compose. Relative inflations compose
directly by the approximation property. Use Qᵦ for closure under
relative deflation targets. One step from sums suffices, since
split epimorphisms are relative. The class of relative extensions
is stable under pullback or pushout by the condition of vanishing
under pushout to B.

We use the following elementary rule. In a conflation

    A ─(f,g)→ L ⊕ M ─(u,v)→ N,

if g is an inflation, then u is an inflation with the same cone.
Factor the first arrow as the split graph into L ⊕ A followed
by 1 ⊕ g. The composition axiom gives the claim, since the
quotient projection for the graph is (1,−f). The rule also has
a dual. We use the Hom and extension sequences, and the composition
axioms, in the conventions of
Nakaoka–Palu, source lines 324–373, 730–741 and 1238–1251.

## 2. Reversing a presentation up to summands from B

Put Q₁=Qᵦ(B,K). We show that for each relative deflation

    d:K^s ⊕ B₀ → Z,                    B₀ in B,

there is a relative conflation

    K^r ─j_Z→ Z ⊕ B₁ → B₂              B₁,B₂ in B,                    (1)

where the component to Z factors through **the given d**. This
includes r=0. We keep this factorization for §3.

Write the first map for d as (x,u):Y→K^s ⊕ B₀. We may assume
u alone is a left B-approximation. Indeed append such an
approximation to (x,u). It factors through the original first
arrow by relativity, so a change of basis just adds an identity
component on the deflation. In this description the component
to Z of the enlarged deflation still factors through the original
d. Absorb the new summands into B₀ and Z provisionally.

Take a deflation e:U₁→B₀ with U₁ in U. Complete (u,−e) to

    V ─(q,a)→ Y ⊕ U₁ ─(u,−e)→ B₀.

Here q is a deflation by the dual rule of §1. The map (xq,a)
is an inflation. Indeed appending uq=ea gives an inflation by
composition, then cancel. By the deletion condition, for a choice
of t of the K components and a map w:V→B₃ with B₃ in B,

    V ─(x_t q,a,w)→ K^t ⊕ U₁ ⊕ B₃

is an inflation with cone in B. Here x_t denotes the projection of
x to the selected components. Complete the other inflation

    V ─(q,a,w)→ Y ⊕ U₁ ⊕ B₃ ─(h,b,c)→ B₁.

In fact B₁ belongs to B. Precompose the deflation by q ⊕ 1 ⊕ 1.
Since hq=−ba−cw the result factors through (b,c). By cancellation
(b,c) is a deflation. Also u factors through h since (u,−e,0)
kills the first map. In particular h is a left B-approximation.

The map (x_t,h):Y→K^t ⊕ B₁ is an inflation with cone in B.
To verify it, append x_t q to (q,a,w). By subtracting x_t times
the Y component, the resulting cone is B₁ ⊕ K^t with the map
on Y equal to (h,−x_t). Now apply the rule of §1, deleting the
Y component. The preceding use of the deletion condition gives
the assertion, up to a sign.

Append h also to (x,u). It factors through u. The new cone is
Z ⊕ B₁, with component to Z given by d on the old summands.
On deleting the remaining r=s−t copies of K, the first map
(x_t,u,h) has cone in B since u factors through h. By the rule
of §1 the restriction of the new deflation to K^r gives (1).
Every map K^r→B extends across this restriction. Correct it on
the B₁ summand using the left approximation h so it kills the
first arrow, then use weak exactness. This proves relativity.
Restoring the original Z in case of an initial enlargement merely
adds the provisional summands to B₁ and retains the factorization
assertion.

## 3. A single replacement of K

Consider all relative conflations

    K ─j→ L ─p→ B₄            with L in Q₁ and B₄ in B.              (2)

Fix a generator b of B. For the extension δ of (2), consider

    D_j = ker(𝔼(b,K) → 𝔼(b,L)) = im(C(b,B₄) → 𝔼(b,K)),

with the first map induced by j. These are submodules of a finite
length module by AR duality. The collection contains zero and
is directed by inclusion. To combine two such conflations take
their direct sum and push out along addition K ⊕ K→K. The
new middle is in Q₁ since it is a relative deflation target of
the sum of the middles. In detail, composing the inclusion of
the kernel of addition with the two first arrows and using the
composition axiom gives this deflation. Its first map is still
a left B-approximation. The new extension has both original
components, proving directedness.

Choose (2) attaining the maximum D_j and take j left minimal,
removing any redundant summand of L. The remaining middle is
in Q₁, the new cone is a summand of B₄ and the kernel is unchanged.
Maximality also applies with b replaced by any object of B, by
sums and summands.

We claim that every f:K→L extends across j. Push δ out along
f to form a relative conflation

    L ─i→ N → B₄.

Here N is in Q₁. Indeed the graph construction gives a conflation
K→L ⊕ L→N with first arrow (j,−f) up to sign, a left
B-approximation. This follows by factoring that arrow through
the split graph to K ⊕ L, then j ⊕ 1, and using the composition
axiom. The composite ij is again of type (2). Its cone is an
extension of B₄ by B₄, which splits since it is the pushout
of the second extension along p and i is a left B-approximation.

Now p_* f_* δ=0 since pf maps to B and j is a left
B-approximation. By the extension sequence,

    f_*δ = j_*β                 for some β in 𝔼(B₄,K).

Since i_* f_*δ=0, the class β is killed by ij, hence by j by
maximality. This proves f_*δ=0 and gives the required extension.

It follows that for a single indecomposable L₀ outside B we have

    Qᵦ(B,L) = add(B,L) = add(B,L₀).                                (3)

Indeed for Z in the left side take a relative deflation onto Z
from copies of L and B and precompose by a relative deflation
from K and B since L belongs to Q₁. Use (1) for this composite.
Each map K→L or K→B extends across j. Thus j_Z factors through
j^r, by the factorization assertion of §2. Indeed its component to
Z factors through the chosen composite, hence through the sums
of L and B, and its other component has target in B.

Conversely j^r factors through j_Z. For each component of the
extension of (1) in 𝔼(B₂,K), push out along the corresponding
projection K^r→K. Its middle is in Q₁ by the same split
projection argument as for addition. It is therefore of type
(2), so the component is killed by j. By weak exactness this
gives the other factorization. The case r=0 just says Z belongs
to B. The two inflations have the same left minimal part by
mutual factorization. Hence Z ⊕ B₁ is a sum of L^r and a
summand of B₂, by uniqueness of completion and minimality of j^r.
Now L has an indecomposable summand L₀ outside B, since K inflates
into L. Take Z=L₀. In the decomposition of L₀ ⊕ B₁ we must have
r>0. Comparing the summands outside B gives r=1 and shows that
L is the sum of L₀ and an object of B. This proves (3). We keep
the possible B summands of L in the inflation from K.

## 4. Returning to ordinary inflation closure

For clarity, the argument for
[a finite subcategory closed both ways, §§2–3](2026-12-29-063227-filling-sizes-and-returning-through-a-finite-subcategory.md)
works with just (3) in place of ordinary Q-closure, giving a
bijection with **S(B,L)** on objects. We spell out the points
that use closure.

Take T=add(B,L₀) and use the module W on T testing relative
deflations by injectivity, namely D C(p₀ ⊕ l,−)|T where p₀
is projective deflating onto a generator of T and l is as in
§1. Any X in S(T) has a conflation X→T₀→T₁ with relative
deflation by appending a left B-approximation. By (3) the last
term belongs to T. Every inflation L₀→T' in T splits, since
otherwise iterating a radical inflation would put L₀ in B.
Hence maps X→L₀ extend over T₀. Indeed append such a map to
X→T₀. This is still a left B-approximation, so its cone is
in T by (3). The pushout along the map to L₀ therefore splits
by the assertion about inflations of L₀. Thus X→T₀ is a left
T-approximation. Relative deflations between B objects split.
No radical deflation from T onto L₀ exists even without relativity,
since iteration would put L₀ in Q(B)=B.

Consequently the two socle conditions of the
[shift theorem](2026-12-29-063227-all-finite-sizes-with-prescribed-projective-shifts.md)
hold and the two-term objects correspond additively and
bijectively to S(T) via first terms. In lifting an inflation
into a chosen family, append a left B-approximation to its
source and compose the inflation with the presentations.
The resulting first deflation is relative, so its target lies
in T by (3). The other factor passes the test by the composite.
Thus the triangle of the composable maps proves ordinary
S-closure as in the cited argument. The shift theorem gives
all finite sizes from |B| up to the size of S(T), retaining
B. If S(T) is finite we can continue by
[filling in its own hull](2026-12-29-063227-filling-sizes-and-returning-through-a-finite-subcategory.md#1-filling-an-interval).
This hull is H(B,K), since K inflates into L and L belongs to
Q(B,K). This proves the theorem. Over a nonlocal base apply
the argument in the factor of K, retaining the other parts of B.

## 5. A direct case of the deletion condition

Suppose T₀ and add(T₀,K) are finite Q-closed families differing
by one indecomposable and B=H(T₀) is finite, with K outside B.
Then the theorem applies with U=B. Indeed B=S(T₀). Given an
inflation into K^s ⊕ B₀, compose with an inflation of B₀ into
T₀. Its cone is in add(T₀,K). No radical deflation from this
list onto K exists by iteration and Q-closure of T₀. Hence the
matrix of the deflation to the K summands of the cone is onto
on the K multiplicity spaces modulo the radical. Select as
many copies of K in the middle giving an isomorphism onto those
summands by projection. Split off that block. More explicitly,
make the restriction on the selected copies the standard inclusion
by target operations, and remove the other entries of those rows
by a shear into the selected copies. The projection of the first
map to the remaining summands is unchanged. It is an inflation
with cone in T₀. Undoing the initial inflation of B₀ gives an
inflation by cancellation with cone inflating into that member
of T₀ by the composition axiom. This cone belongs to B, as
required.
