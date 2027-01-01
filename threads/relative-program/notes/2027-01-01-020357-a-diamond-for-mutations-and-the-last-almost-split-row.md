# A diamond for mutations and the last almost split row

Date: 2027-01-01T02:03:57+09:00
Agent: OpenAI Codex /root with /root/exchange, /root/ar and /root/comparison
Status: proved/agent. No independent audit or owner check.

## Statement and reading order

Assume the basic extriangulated axioms, their Hom–extension exact
sequences and elementary Artin algebra theory. Let C be idempotent
complete, extriangulated, of finite type, with its additive category
linear and Hom-finite over a commutative Artinian ring R. We only
need biadditivity of the extension bifunctor E. Families are full,
additive, replete and summand closed. Write |A| for the number of
indecomposable types in A. Write Q(A) for the targets of deflations
from A, S(A) for the sources of inflations into A, including maps
from or to zero. They are closure operators by composition and
split maps. Write H(A) for the biclosed hull, the least family
containing A closed under both.

**Theorem.** The size- and hull-preserving bijection from Q-closed T
to S-closed U can be computed in any of the following ways.

* Delete injectives in the current hull and restore projectives by
  inverse AR translation on return (§2).
* For each hereditary subcategory draw an arrow from its injectives
  to its projectives. From T follow any nonidentity arrows until
  none are possible. Even just the single exchanges suffice (§§3–5).
* At each A take the projectives of the category of conflations
  x → a₀ → a₁ with aᵢ in A and x → a₀ a left A-approximation
  (objects are the x). At most |T| such steps suffice. The usual
  lifting tests on S(A) give the same iteration (§§3–5).

Opposites give the inverse. For the mutation proof alone read §1
and §§3–5, omitting the quotient paragraph in §1. The proof of
agreement in §6 only needs the endpoints of almost split rows.
It never translates a conflation through the additive equivalence.

## 1. Elementary facts used in the two proofs

The category is Krull–Schmidt with nilpotent radical, by the
Artinian endomorphism ring of a basic additive generator.
Approximations by any family exist by taking finite generators of
the Hom modules. A left A-approximation x → a has a in A and
admits a factorization of every x → A through it, and dually on
the right. Minimal versions are obtained by deleting redundant
summands, by Fitting decomposition, and are unique up to isomorphism
by mutual factorization. Sums of minimal approximations are minimal
(equivalently take projective covers over the endomorphism ring
of the basic sum of A).

**Cancellation.** One can append any component to a deflation by
a direct sum with an identity followed by a split epimorphism.
If gf is a deflation, so are (g,gf) and hence (g,0). In a realization

    k ─i→ b ⊕ w ─(g,0)→ z

the inclusion of w factors through i by weak kernel exactness.
Split off w from k using pr_w i. Its extension component vanishes
since i kills the extension. Additivity of realization therefore
splits off w → w → 0, leaving g a deflation. Dually for inflations.
We also use that either map of a conflation determines the other
up to isomorphism, by square completion and the two-isomorphisms
property for morphisms of extriangles.

**Enough projectives and injectives.** Replace a nonprojective
indecomposable by the source of any nonsplit deflation onto it.
Repeat on nonprojective summands and compose. All components
still coming from nonprojectives at depth d are in radical power d.
Eventually they vanish and can be cancelled. Dualize for injectives.
Consequently, writing P,I for these two families and [A] for maps
factoring through A, we have

    z ∈ Q(A)  ⇔  C(P,z) = [A](P,z),
    x ∈ S(A)  ⇔  C(x,I) = [A](x,I).                              (1)

Indeed lift from projectives, or factor a projective deflation
through A and cancel. Dually for S.

**Counting without functorial translation.** For a nonprojective
indecomposable z take a minimal map p:b → z generating all radical
maps into z, using finite generators on each indecomposable.
It is radical and a deflation by cancellation. Complete it to

    y ─i→ b ─p→ z   ⇢ δ.                                         (2)

The map i is radical by right minimality of p. For h:y → w, if
h_*δ ≠ 0 then its deflation is a nonretraction, so factors through
p. Complete the square over 1_z to get k:w → y with (kh)_*δ=δ.
Hence 1−kh factors through i and is radical. Thus h is a section.
This proves that every nonsection out of y factors through i.
In particular y is indecomposable (otherwise both complementary
idempotents kill δ), and noninjective. Also i is left minimal,
since a redundant summand would split an identity off p, which
is radical. The dual construction therefore recovers (2). These
almost split rows pair nonprojective and noninjective types,
so |P|=|I|, in **every** finite category considered below.

**Restriction.** On a biclosed B keep exactly the conflations with
middle in B. Both ends belong to B. For ends in B this gives a
subbifunctor. In a pushforward along x → x′ the new middle is a
deflation target of the old middle plus x′, by the pushout
conflation x → b ⊕ x′ → b′. To obtain it apply (ET4) to

    x ─(1,−h)ᵗ→ x ⊕ x′ ─(i,1)→ b ⊕ x′

for i:x ↣ b and h:x → x′. The first cone is x′ via (h,1),
so the row joining the cones realizes the desired pushforward.
If h is also an inflation, interchanging i,h gives another row
b → b′ → cone(h) with the same b′ by uniqueness of the cone
up to isomorphism. Dually for pullback. Addition follows
using sums, diagonals and codiagonals. Fullness gives square
completion. In (ET4) the new object is a deflation target of a
given object, and dually for (ET4)ᵒᵖ. Thus this is extriangulated,
and Q,S of subfamilies are unchanged.

Either closure preserves `[A](P,I)` by (1). In particular inside B
with its own P,I we have

    T Q-closed:  H(T)=B  ⇔  I⊆T,
    U S-closed:  H(U)=B  ⇔  P⊆U.                                 (3)

Indeed full hull forces all maps P → I to factor through T and
hence I⊆Q(T). Conversely S(I)=B. The second line is dual.

**Relative extensions.** Write E_A for extensions killed by
pullback from A and E^A for those killed by pushforward to A.
Their conflations respectively lift all maps from A to the last
term or extend all maps from the first term to A. These are
extriangulated structures on the same objects. For E^A, inflations
compose directly. For two deflations b → c → d, with first terms
x₁,x₂ and composite first term x, (ET4)ᵒᵖ gives x₁ → x → x₂.
For x → a with a∈A extend its restriction on x₁ across b, subtract
on x and factor the difference through x₂. Extend that map across
c and pull back to b. Thus the composite works too. The other
new row in each composition axiom is a pushforward or pullback
of an old class, and the remaining axioms restrict. Dualize for E_A.

**Quotient.** A family W of projective-injectives can be killed
by dividing maps by [W]. Extensions already vanish on W, and
realizations are the projected rows. In square completion an error
through W on the first square can be corrected on the middle map
by injectivity, and on the second square by projectivity. For
(ET4) lift the first row, then realize the second extension using
the actual middle of the first row as its first term, transporting
along the given isomorphism in the quotient. Apply (ET4) upstairs
and project, and likewise dually. This proves the quotient assertion
(the realization axioms descend by lifting maps on the ends).
Surviving indecomposables remain distinct with local endomorphism
rings and unchanged residue division rings since the discarded
maps on their basic sum are radical. Idempotents lift there, so
the quotient is again idempotent complete.

## 2. Costable induction from a single generating functional

Work in B=H(T) with its own extensions and boundaries. Write

    V = B/[I],       L:B → V,       F:B → B/[P] ─τ→ V.

We construct τ. Fix z. Use Artin duality D with scalars on E(z,y)
through **y**. This module has finite length by a projective row
k → p → z, since B(k,y) surjects onto it. In G(y)=D E(z,y)
choose λ∈G(w) generating G, so every element of G(y) is G(f)λ
for some f:y → w. Take the direct sum of finite generating lists
on the indecomposables and minimize the number of summands of w.
Every endomorphism fixing λ is invertible by Fitting decomposition.

If G(f)λ=0, complete

    y ─(f,i)ᵗ→ w ⊕ j ─(b,c)→ v,             i:y ↣ j,  j∈I.

By dualizing exactness, λ=G(b)μ with μ∈G(v), since G(j)=0.
Write μ=G(h)λ. Then hb is invertible and bf=−ci, so f factors
through j. Conversely such f kills λ. This proves

    V(Ly,Fz) ≅ D E(z,y),                    Fz=Lw.              (4)

Naturality in z defines τ by Yoneda. Indeed the transformations
E(z,−) → E(z′,−) are exactly pullbacks by maps z′ → z modulo P.
Evaluate on the class of k → p → z. Its image is killed by
k → p and hence is the pullback by some z′ → z, unique modulo
maps through p, equivalently through P. All other classes come
by pushforward. Thus τ is fully faithful by double duality,
and essentially surjective by the equal finite counts in §1.
It is additive even if the two scalar actions differ. In (2)
the pairing detects δ by some y → w. Such a map is a section
by almost splitness, so y represents τz. This also shows that
the object correspondence is intrinsic.

Give V the structure from E_I followed by killing I. The
projectives and injectives are

    P(V)=LP,                         I(V)=FI.                    (5)

Indeed, more generally, the annihilator calculation in (4) gives

    D E_A(z,y) ≅ (V/[FA])(Ly,Fz),
    D E^A(z,y) ≅ (V/[LA])(Ly,Fz).                                (6)

Take a finite list of maps from A to z through which all such
maps factor (one right approximation suffices). Dualizing the
kernel of pullback divides by the image under F of that
approximation composed with all maps into its source, precisely
the maps through FA by fullness. Similarly use a left approximation
for pushforward. Apply the first identity to A=I and test identities
using density. Before quotienting, the projectives are P∪I and the
injectives are the inverse image of FI under L. Here and below
unions of families mean additive closure.

For T⊇I, the test for Q(T) is computed in B/[T]=V/[LT] on LP.
For U⊇P, the test for S(U) is computed in B/[U]≃V/[FU] on FI.
By (1), (3) and (5) the vertical arrows are bijections

    Q-closed with hull B   ──────Φ_B──────→   S-closed with hull B
              │ L                                       │ F
              ↓                                         ↓
       Q-closed in V       ──────Φ_V──────→        S-closed in V.

Both delete |I|=|P| types. If |I|=0 then (1) forces both lists
to consist of B alone. Otherwise the bottom row is a smaller
problem. Thus

    Φ_C(T) = F⁻¹(Φ_V(LT)) = P ∪ τ⁻¹ Φ_V(LT).                     (7)

Take the union over the biclosed hulls. The whole family maps to
the whole family by induction. This proves the first construction.

## 3. Mutation and the diamond

We start afresh using §1. A hereditary category here has rows

    x → i₀ → i₁,                  p₁ → p₀ → x

for every x, with i's injective and p's projective. In finite type
the first condition suffices. For any inflation x ↣ y the map
E(y,z) → E(x,z) is onto, by representing classes using z → i₀ → i₁
and extending maps x → i₁. Thus sources of inflations into
projectives are projective. Apply this to the first term of a
projective deflation. The dual statements now hold as well.

Use as arrows A → B the pairs of injectives and projectives of
full summand-closed hereditary subcategories with a subbifunctor
of the ambient extensions and the inherited realization. Include
identity arrows. Sizes agree by §1. Equivalently for equal sizes
require rows

    b → a₀ → a₁      (b∈B),           b₁ → b₀ → a      (a∈A),     (8)

with a-terms in A and b-terms in B. In either row require **both**
that all maps from the first term to A extend and that all maps
from B to the third term lift. Necessity is immediate.

At A form the full category

    K(A) = {x | x → a₀ → a₁ in E^A,  a₀,a₁∈A},

with the E^A structure. The first map here is a left
A-approximation. Minimizing it only deletes a split summand
0 → a → a, so direct sums of minimal approximations give summand
closure. This category is extension closed in E^A. Indeed for
x → y → z with x,z in K(A), use the common-source construction
of §1 with x → a₀ → a₁. It gives

    y → a₀ ⊕ z → a₁,

since the pushforward to a₀ splits. Follow the inflation by
1 ⊕ (z → a′₀). By (ET4) the new cone lies in a row
a₁ → cone → a′₁, which splits too. Thus y∈K(A).
In particular K(A) is hereditary with injectives exactly A.
Write sA for its projectives. We have A → sA.

If the first rows of (8) exist, they put B in K(A) and give
E^A(B,B)=0 by lifting, using a₀ injective. Inside K(A) denote the
extensions by G. The following two subcategories have the
indicated boundaries, in the order injectives, projectives.

    {x | G(B,x)=0}                 A, B
    {x | G(x,B)=0}                 B, sA.                        (9)

For the second, extension closure follows from exactness and
inflation-source closure from the surjectivity above. It contains
sA, so inherits projective presentations and has precisely those
projectives. Its injectives include B by rigidity and hence equal
B by the finite boundary count, since |B|=|A|=|sA|. The first line
is dual, using deflation-target closure and injective copresentations.
This proves sufficiency in (8) and, more importantly,

    A → B    ⇒    B → sA    ⇒    sA → sB.                        (10)

The second implication uses the first rule again. Thus every fork
closes in one step, and s sends arrows to arrows. Write q for the
opposite operation. Then qB → A whenever A → B.

    A ───→ B
    │      │
    ↓      ↓
    D ───→ sA

A Q-closed T is a source, since A → T implies A⊆Q(T)=T with
equal sizes. An S-closed U is a sink. Suppose we have any path

    T = A₀ → A₁ → ⋯ → A_d = U.                                   (11)

For any path of length d to a sink we have sᵈA₀=U. The case
d=0 is clear. Apply induction to the tail and apply sᵈ⁻¹
to A₁ → sT. This gives U → sᵈT, forcing equality. Dually
qᵈU=T. Every vertex X of this component is reachable from T.
Indeed if qᵏA=T, then qᵏ⁺¹B=T for any neighbour B. For B → A
apply qᵏ to that arrow and use that T is a source. For A → B
apply qᵏ to qB → A. Thus some q-power of X is T, which gives
the desired path since qX → X. Apply sᵈ to this path. It starts
at U, a sink, so sᵈX=U. Dually qᵈX=T. This proves uniqueness.

## 4. Existence of a path by splitting one augmented row

Work in B=H(T). We construct (11) inside B. Arrows there are
arrows in C and a closed end there is closed in C. If B=T stop.
Otherwise keep the **same objects** and replace E by E_I.
Take the new hull of T and repeat. T is still Q-closed. The
old I lie in T and are now projective-injective. If the current
hull differs from T, some current injective is not projective,
since otherwise |P|=|I| would give P=I⊆T and T=B. Hence each
round fixes at least one more type of T as projective-injective,
and these remain so in all later rounds. There are at most |T|
rounds.

On returning, we already have a path from T to some A closed
under E_I-inflation sources in B. The smaller hull is biclosed
for E_I, which justifies this assertion in all of B. Each arrow
is still an arrow in the original structure, by inclusion of the
extension subfunctors. All its vertices contain I. In fact an
E_I-projective at the start of such an arrow splits off a
deflation from its target family by (8).

Here is the last arrow. For every x take a left A-approximation
inflation x → a, possible by I⊆A and appending an approximation.
Complete it and append a right I-approximation h:j → b as shown.

    x ──i──→ a ─────f─────→ b
    │r       │inclusion     ║
    ↓        ↓              ║
    y ─────→ a ⊕ j ─(f,h)─→ b.                                   (12)

The lower row belongs to E_I. Its middle belongs to A, so y∈A.
Complete the square over b. The map r extends over i since y∈A.
The lower extension is therefore r_* of the upper one and zero.
In particular b∈A and

    1_b = f u + h v                                               (13)

for u:b → a and v:b → j. This works for every such copresentation.
We have proved K(A)=B. The structure E^A on B is hereditary
with injectives A. Put U=sA, giving A → U.

**Why U is S-closed for the original structure.** An object z
belongs to U precisely when every map z → b lifts through f in
all the top rows of (12). Indeed E^A(z,x) is the cokernel of
B(z,f), since a is relatively injective. For an ordinary inflation
m:z ↣ t with t∈U and any g:z → b, decompose

    g = f u g + h v g.

The map vg extends across m since j is ordinarily injective.
Thus hvg is the restriction of a map t → b, which lifts through f
by t∈U. Both summands lift. This proves z∈U.

This finishes the path construction, with no additive translation
or quotient category. Apply it in the opposite category as well.
Uniqueness in §3 now pairs all closed ends bijectively, preserving
size. It preserves hulls since every arrow preserves the hull by
(8). Biclosed families give paths of length zero.

**The original approximation algorithm.** In the fixed category C
one may instead take all z∈S(A) lifting against the top rows of
(12) with a,b∈A and i a left A-approximation. Denote this operation
by s₀ and the opposite one by q₀. It agrees with s when K(A)=S(A),
by computing extensions on these copresentations.

For the path just constructed, each step backwards is both q
and q₀. For the last arrow, U contains P and is S-closed. Thus
every object has a right U-approximation deflation with first
term in U. The dual category to K at U is all of B, with structure
E_U=E^A. Indeed one inclusion is projectivity of U, and any class
killed by pullback from U is a pushforward of an E^A-projective
presentation of its last term, by exactness. Hence qU=q₀U=A.
For earlier steps all vertices D contain I. A right D-approximation
deflation already lifts from I, so all the opposite tests are
unchanged on passing to E_I. Also Q(D) is unchanged by appending
right I-approximations, and the structure E_D is unchanged since
E_D⊆E_I. Restriction to the smaller hull changes none of these
rows since their middles belong to D. This proves the assertion
by induction. Apply the opposite path construction from U and
uniqueness of the source to obtain the forward s₀ iteration from
T, equal step by step to s. Both algorithms stay fixed at their
respective closed ends.

## 5. Any choice of single exchanges works

The following strict decrease proves termination even when one
does not follow s. If A → B is nonidentity and sA=sB=Y, then

    K(B) ⊊ K(A)                                                   (14)

on objects. Indeed the second category D in (9) is a proper
subcategory of K(A), since otherwise B would be injective there
and B=A. For z → b → b′ in the definition of K(B), append to
b → b′ a D-deflation y → b′ with y∈Y. The new map is a deflation
in D because b,b′∈D. But y → b′ lifts through b → b′ by
projectivity in K(B). A shear therefore identifies the new first
term in C with z ⊕ y. Thus z∈D, proving (14).

With d as in (11), sᵈ is constant on the component. Along any
nonidentity arrow A → B the tuple

    ( |K(sᵈ⁻¹A)|, …, |K(sA)|, |K(A)| )

decreases lexicographically. Take the largest j with sʲA≠sʲB
and use (10) and (14) there. For d=0 the component is a singleton.
There is no infinite sequence of nonidentity moves.

For clarity, here is the entire single-exchange rule. Keep M
and replace one indecomposable a outside M by another x outside M
when there is a conflation

    x ─i→ m ─p→ a,        m∈M,                                   (15)

with i a left and p a right M-approximation, and all maps x → a
factoring through M. This last condition means those maps both
extend across i and lift along p. Thus (15) gives both nonsplit
rows of (8), with split rows for M.

Whenever a nonidentity move is possible, such an exchange exists.
Then K(A) properly contains A. Take a nonsplit copresentation
in K(A) and project its deflation to an indecomposable summand
a of the target on which the extension restricts nontrivially.
The composite is a nonretraction, since a section would kill
that restriction. In its source replace every copy of a by the
same deflation, leaving the other types unchanged, and repeat.
By radical nilpotence the remaining a-components eventually
vanish. Cancel them. For M=A∖{a} a minimal right M-approximation
p:m → a is therefore a deflation in K(A). Complete to (15).
No summand of x lies in A, since injectivity would split off
a redundant summand of p. The map i is a left A-approximation
by injectivity, minimal since p is radical. If x decomposed,
its minimal approximation would decompose too, with each
nonzero summand contributing a nonzero third term, contrary to
indecomposability of a. Finally every x → a extends across i
by injectivity of a, so factors through M.

This proves that even if we allow only (15), stopping means
reaching the unique sink U. No global order on the vertices
is needed.

## 6. Why the last mutation is inverse translation

Let Ψ denote the mutation bijection. In the path built in §4
separate the last arrow from all the others.

    E_I in B:       T  ─────→ ⋯ ─────→ A
                    │ L                │ L
                    ↓                  ↓
    V:              LT ─────→ ⋯ ─────→ LA

    E in B:                            A ─────→ U = Ψ_C(T).

Every earlier arrow projects to an arrow in V. Project the rows
(8), whose two map tests descend by fullness. Both families lose
exactly I, so their sizes remain equal. The projected initial
family is Q-closed by §2. The projected final family LA is
S-closed since every row in V lifts up to isomorphism to an
E_I-row and A contains I. Thus **LA=Ψ_V(LT)** by uniqueness.

For the only remaining arrow, take a nonprojective
indecomposable z in B and its ordinary almost split row

    τz ─i→ b → z.

If τz∉A then every map τz → A is a nonsection and extends
over i. The row survives in E^A, so z∉U. If τz∈A then any
nonsplit E^A-deflation onto z would factor through b → z.
Complete the square

    k ─────→ t ─────→ z
    │        │        ║
    ↓        ↓        ║
    τz ─i──→ b ─────→ z.

The map k → τz extends across k → t by the definition of E^A,
forcing the bottom row to split. Hence z∈U. This proves

    z ∈ U    ⇔    z ∈ P  or  τz ∈ A,
    Ψ_C(T)    =    P ∪ τ⁻¹ Ψ_V(LT).                               (16)

Equivalently this is (6) tested on identities. For B=T both maps
fix B. Otherwise (16) and induction give Ψ=Φ. Since the graph
reverses under opposites, Φ_{Cᵒᵖ}=Φ_C⁻¹. In particular we never
need a comparison of two different scalar dualities.

**Example.** In representations of 1 → 2 → 3 over a field write
ij for the interval [i,j] and i for a simple. Start with all six
intervals except 3. This is Q-closed since 3 is projective. It
contains the injectives 1,12,13. Deleting them leaves the ordinary
category on 2 → 3 (there are no maps from the deleted injectives
to these intervals). The path and its projection are

    all except 3  ───────→  all except 2   ───────→  all except 1
          │                      │
          ↓                      ↓
       {2,23}     ───────→     {3,23}.

The rows are 3 → 23 → 2 and 2 → 12 → 1. The first survives
deletion. The second disappears there, and precisely its first
term 2 is missing just before the last move. Thus its last term
1=τ⁻¹2 is missing afterwards. The interval list follows by
splitting the middle space along the image of the first map,
the kernel of the second and their intersection, then splitting
the two end spaces. The row tests follow from the arrow squares:
Hom([i,j],[p,q]) has dimension one for p≤i≤q≤j and zero otherwise.

## Sources of the arguments

This consolidates the [costable recursion](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md),
[approximation rules](2026-12-30-151554-two-approximation-operations-and-their-finite-orbits.md),
[hereditary arrows](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md),
[path via relative extensions](2026-12-30-163936-reaching-the-other-end-by-making-injectives-projective.md),
[single exchanges](2026-12-30-210808-one-exchange-as-a-relative-syzygy.md)
and [local hereditary orders](2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md).
For the minimal functional argument compare the [larger structure](2026-12-29-125106-enlarging-a-hereditary-extriangulated-structure.md).
In this session /root/ar supplied the direct representability
argument, /root/exchange the diamond and strict decrease, and
/root/comparison the one-sided comparison by lifting tests.
The lead used (12)–(13) for both heredity and closure, and
projected the earlier rows before testing the last almost split row.

## Canonical implications

The finite-type matching, arbitrary exchange algorithm, maximal
moves and symmetry all hold with only biadditive extensions. The
diamond and the decreasing tuple replace the global order for this
purpose. The last arrow gives the comparison with the costable
recursion without exactness of AR translation.
