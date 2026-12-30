# What the two projections remember about an ideal

Date: 2026-12-29T21:19:19+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. Every ideal has two readings

In an essentially small idempotent complete Hom-finite extriangulated
category C over a commutative Artinian ring with bilinear extensions,
write D(J) for the targets of deflations in an ideal J and S(J)
for the sources of inflations in J. Ideals are additive two-sided
ideals. Write [X] for factorization through a full additive family X,
closed under summands and isomorphisms. Products are written in
composition order.

Take a biclosed hull B in C with AR–Serre duality and enough
projectives P and injectives N of finite type. Use the [two
projections](2026-12-29-210055-constructing-the-ideal-from-a-graded-object.md#2-one-symmetric-operation)

    L,R : B → V = B/[N],       L = π⁺,       R = τπ⁻.

Here π⁻ kills P and τ is AR translation. V has the relative
structure of that note. Both projections are full and dense.
L preserves deflations, and R preserves inflations. For **any**
ideal K of V put

    A = L⁻¹K,     H = R⁻¹K,      W = A ∩ H.

Then

    D(W) = L⁻¹D(K),                S(W) = R⁻¹S(K).                 (1)

Indeed take a deflation in K ending in LX. Lift the realizing
extension to the relative structure in B, using X as last term.
We get a deflation d ending in X whose image is in K, since the
realizations agree up to isomorphism downstairs. Precompose d with
a deflation from a projective. Its L-image remains in K and its
R-image is zero. The converse uses preservation of deflations.
Dualize for S, using the [relative equivalence by AR
translation](2026-12-29-204326-deleting-a-boundary-from-a-two-sided-ideal.md#2-the-ingredients-inside-the-hull).

Extending an arbitrary ideal of B by generation in C leaves the
two families unchanged. For a deflation in the extension write
it as h w g with w in the old ideal, using direct sums. By
cancellation h w is a deflation and so is h. Thus its target
lies in B and h w is an old ideal map. Use the dual argument
for inflations. This also handles zero maps.

**Consequence.** Throughout the [graded
construction](2026-12-29-210055-constructing-the-ideal-from-a-graded-object.md#3-one-fixed-category-of-inputs)
one can simply intersect inverse images and extend from the hull.
This gives the correct two families, including at intermediate
stages. No approximation or generation by special maps is needed
for this purpose.

## 2. Annihilating extensions

AR duality gives a perfect pairing of 𝔼_B(Y,X) with V(LX,RY).
Thus ideals K in V correspond, with order reversed, to additive
subbifunctors F of 𝔼_B by

    F(Y,X) = K(LX,RY)ᗮ.

Indeed the pairing is natural, both functors are full and dense,
and double orthogonals give back the original submodules by
finite-length duality. In the reverse construction the orthogonals
are invariant under all changes of representatives, since even
the isomorphisms and their inverses lift as maps.

For f:X→Y in B the two tests are

    Lf ∈ K   ⇔   f_* F(−,X) = 0,
    Rf ∈ K   ⇔   f^* F(Y,−) = 0.                                  (2)

For the first test pair with all maps LY→RZ. Their composites
with Lf must belong to K, and one can choose an isomorphism
LY→RZ. The second test is dual. Thus W is the ideal annihilating
F in both variables. No closure axiom for F is required.

For example D(W) consists of the Y such that every map p→Y from
a projective kills F(−,p) by pushforward. Indeed a deflation in W
lifts all these maps. Conversely apply the test to a projective
deflation and use that its R-image is zero.

## 3. A square-zero difference

Suppose K is canonical in V in the sense of [claim
176](../CLAIMS.md#176-two-sided-ideals-as-common-parameters-in-the-ambient-category).
In particular its two families are finite. Denote by I the
canonical lift in B, and put T=D(W), U=S(W). Then

    W² ⊆ I ⊆ W,       W(U,−) = I(U,−),       W(−,T) = I(−,T).        (3)

In fact the [lift formula](2026-12-29-210055-constructing-the-ideal-from-a-graded-object.md#2-one-symmetric-operation)
is

    I = [T] H = A [U].

Also A⊆[T] since K factors through D(K). Lift the factorizations
by fullness and absorb the error through N⊆T. Likewise H⊆[U].
Consequently W²⊆AH⊆I, and the two equalities follow by using
the identity at the indicated endpoint. Every inflation and
every deflation in W already belongs to I. In particular W has
both approximation properties of I, since in the minimal
systems all the incoming targets are in T and all the outgoing
sources in U. Generation by the inflations or by the deflations
can fail.

Here is an example over any field. Take representations of

    1 ─a→ 2 ─b→ 3,       c : 1→3,       ba=0.

Write Pᵢ,Nᵢ for the indecomposable projectives and injectives.
Both P₁ and N₃ have one-dimensional spaces at all three vertices.
For P₁ the nonzero arrows are a,c and for N₃ they are b,c,
all identities. The map

    f : N₃ → P₁,           f₂=1,  f₁=f₃=0

is in W for K=0. But I=[N][P] does not contain f. Indeed all
maps from N₃ to P₂ and P₃ vanish by c and b. Those to P₁
are multiples of f. All maps from N₁ and N₂ to P₁ vanish by
c and a, and every map P₁→N₃ kills vertex 2 by a. Thus every
composite N₃→p→i→P₁ with p projective and i injective is zero.

For finiteness, the quotients of sums of injectives have b
surjective since this holds on N₁,N₂,N₃. They also have the
map (a,c) from vertex 1 to im a ⊕ im c surjective, since this
holds on the injectives and is preserved by quotients. Split
off the kernel of (a,c) and split the source according to the
two images. In vertex 2 choose a basis of im a, extend to ker b
and lift a basis of vertex 3 adapted to im c. With corresponding
bases at vertex 1 these are sums of finitely many types. Thus
D(I) is finite, equivalently D(0) downstairs is finite by (1).

## 4. A finite list of source and target objects

Take any sequence of d hulls as in the graded construction, with
the same hypotheses on the boundaries, AR duality and finiteness
at the end. Write G for the ideal obtained by the intersections
alone as in §1, and I for the canonical one. Define two additive
families E,F in the original category by the same procedure.
At depth zero both families consist of zero. At each step use
the families E′,F′ obtained in V to put

    E = {x in B | Rx ∈ E′},        F = {y in B | Ly ∈ F′}.         (4)

Thus E collects the projectives of each successive hull, lifting
back through R. Similarly F collects its injectives through L.
Both lists are finite up to additive closure. They are specified
entirely by the hulls.

**Theorem.** Write Q and Sub for deflation and inflation closure.
Then

    S(I) = S(G) = Sub E,             D(I) = D(G) = Q F,
    G ⊆ [E] ∩ [F],                   G^(d+1) ⊆ I ⊆ G.              (5)

The canonical ideal I is generated by the following maps just
between the two lists. Use the **canonical** ideal K computed at
the next stage.

    x → y,      x in E,  y in F,      Rf ∈ K.                     (6)

On these maps one can equally well test Lf ∈ K. This replaces
both the test for being an inflation and the test for being a
deflation. At d=0 take the zero ideal.

**Proof.** The first line of (5) follows from (1) by induction.
For example a deflation from F′ to Ly lifts to a deflation in B
from a member of F to y, and the converse uses preservation. All
computations can be made in B and extended to C.

Write G′ for the ideal obtained by intersections in V. Inductively
G′⊆[E′]∩[F′]. Lifting gives R⁻¹G′⊆[E] and L⁻¹G′⊆[F], since
P⊆E and N⊆F. Thus G⊆[E]∩[F]. For d≥1 a product of d members of
G has R-image in K by induction. Postcomposing with one further
member of G puts the result in [T]R⁻¹K=I, since F⊆T. In passing
to C, maps between consecutive internal factors can be absorbed
into them by fullness of B. The inclusion I⊆G is immediate.

Finally K is generated on the source side by E′ and on the target
side by F′ by induction. Thus H=R⁻¹K is generated on the source
side by E. Lift the generators and absorb errors through P. This
says H=H[E], so I=[T]H=I[E]. Likewise I=[F]I. Therefore

    I = [F] I [E].

For x in E⊆U and y in F⊆T the identities in §3 say exactly
that either test in (6) gives I(x,y). This finishes the induction.

In particular the quotient functor C/I → C/G reflects isomorphisms,
since the kernel is nilpotent. One can recover the canonical ideal
from the two finite lists and (6) even in infinite type.

## 5. The category seen by the two projections

There is an additive description of B/W for arbitrary K. Take a
second deletion from V and write L₁,R₁ : V → V₁ for its two
projections. There is a natural identification

    R₁ L ≅ L₁ R.

Indeed the relative boundary
calculation
gives P_V=LP, N_V=RN, with AR translation induced by τ. Both
composites are τ on the further quotient by [P]+[N]. Let Z be
V₁ modulo the sum of the images of K by R₁ and L₁. These images
are ideals by fullness and density. Both composites from B to Z
are the quotient by A+H. To see this, the common projection to
V₁ has kernel [P]+[N]⊆A+H, and A,H have precisely the indicated
images.

Thus B/W is equivalent to the category of triples

    (X,Y,φ),     X,Y in V/K,       φ : R₁X ≅ L₁Y in Z,

with pairs of maps commuting with φ. The equivalence sends x to
(Lx,Rx) with the indicated natural identification. For canonical
K, B/I therefore maps fully and densely onto this category with
square-zero kernel.

Here is the elementary argument for any two ideals A,H of B.
Use B/A, B/H and their common quotient B/(A+H). Compatible
maps lift, since any two lifts differ by a sum a+h and one can
subtract a from the first and add h to the second. The kernel
is A∩H.

For objects remove the indecomposable summands killed in each
of the two respective quotients. An indecomposable is killed
by A+H exactly when killed by at least one ideal, by locality.
The surviving types stay distinct and indecomposable. Indeed on
a sum with no killed summand the kernel on endomorphisms is in
the radical, as is seen on the diagonal blocks modulo the radical.
Hence any isomorphism on the common surviving summands lifts to
an isomorphism in B. Identify those summands by this lift and
take their sum with the summands surviving on just one of the
two sides. This realizes the triple including the prescribed φ.

## Canonical implications

The joint annihilator of an extension subbifunctor suffices at
each step for the two families. The extra maps form a nilpotent
ideal modulo the canonical answer. For the canonical ideal itself
one projection on maps between two finite lists suffices, with
no closed family supplied. The two projections of a map or object
have a precise compatibility condition in the next quotient.
