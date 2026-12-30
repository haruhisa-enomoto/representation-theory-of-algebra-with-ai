# Exact functors on periodic complexes and translations of the period

Date: 2026-12-26T16:07:25+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Suppose we know an exact functor F on modules. What can an exact
functor on periodic complexes do if it agrees with F on modules
placed in degree zero? The answer on extensions is particularly
simple. A period is a variable t. One can apply F to coefficients
and make an affine change of variable

    t ↦ a t + c.

Here a is an endomorphism of F and c is a self-extension of F.
Every pair occurs. Requiring acyclic complexes to go to acyclic
complexes makes a invertible. We construct representatives that
also commute with taking cycles in degree zero. This last property
controls the regular dual on a whole quiver of such functors.

The special translation t ↦ t + xy for two first extensions was
already used for ARC in the [period proof](2026-12-25-121107-changing-the-period-in-a-join-of-two-circles.md).
For period two and a product, compare also the [commuting square](2026-12-25-123731-a-commuting-square-adds-a-yoneda-product-to-a-period.md).
The question about a single functor in §§1–3 does not involve a
conjecture, a quiver of functors, or an assumption on the field.
In §§4–7 we calculate what the operation does to arbitrary diagrams.

## 1. What is classified

Work over a field k with finite left modules over finite-dimensional
algebras and k-linear functors. Write C_d(A) for the abelian category
of d-periodic complexes of A-modules, with d even and at least two.
Indices run modulo d and differentials increase the index. We keep
all chain maps. This is the module category of A⊗D where D is the
oriented d-cycle with consecutive products zero. Write S_i U for a
stalk at i and P_i U for a disk, with identity arrow from i to i+1.
Set S=S₀. Define

    Z(V) = ker(V₀→V₁),           L(V) = coker(V_{d−2}→V_{d−1}).

The functors Z and L are respectively right adjoint to S and left
adjoint to S_{d−1}. The differential gives a natural L→Z which is
invertible on every acyclic complex.

Let F:A-mod→B-mod be exact. Give exact functors T:C_d(A)→C_d(B)
a specified natural isomorphism TS≅SF. Identify functors along
zigzags of natural transformations which are the given identifications
on S. Intermediate functors here need only be exact with this same
restriction. Write Ex(A,B) for the category of exact functors with
pointwise exact sequences.

**Classification.** The equivalence classes just specified are in
bijection with

    Extᵈ_{Ex(A,B)}(F,F) ⊕ End(F).                                     (1)

Use Yoneda extensions, so the first summand is represented by an
exact sequence of exact functors with d middle terms. If (c,a) is
the class of T, then on stalks

    Ext*_{C_d(A)}(S U,S V) = Ext*_A(U,V)[t],       |t|=d,
    T(b) = F(b),      T(t_U) = c_U + a_U t_{F U}.                      (2)

Here t_U comes from splicing the disks on U. A class has a
representative preserving acyclic complexes iff a is invertible.
For every such class there is a representative preserving acyclic
complexes with

    F Z → Z T     invertible on every complex.                           (3)

The map applies T to the inclusion of the stalk of cycles. We call
a representative satisfying these two properties a lift with the
cycle property. When a=1 we call the change of period a translation.

If T lies over F with pair (c,a), and T' over G with pair (b,e),
the composite over GF has pair

    ( G(c) + G(a) b_F , G(a) e_F ).                                     (4)

In this formula b_F means precomposition with F, and G(a) acts
by pushout at the target. In particular translations of the identity
give an additive action of HHᵈ(A)=Extᵈ_{A⊗Aᵒᵖ}(A,A) by isomorphism
classes of triangle autoequivalences of

    thick{ S U | U∈A-mod }  in  Dᵇ(C_d(A)).                              (5)

No faithfulness of the whole action is asserted. A class acting
nontrivially on some U gives a nontrivial autoequivalence. Indeed
naturality of an isomorphism to the identity at S U and t_U would
give a conjugacy to t_U. The period commutes with every automorphism
of S U. In particular this applies to A the incidence algebra of a
finite poset and any nonzero class of degree d on the poset. Tensor
an extension of the constant line pointwise with the variable
representation. Evaluation at the constant line recovers that
extension. This embeds the whole cohomology group in degree d,
additively, into the group of autoequivalences in (5), each fixing
all stalks S U and the maps between them in degree zero.

### Proof of (1), (2) and (4)

An exact functor on modules is tensor with its value on the regular
module, a bimodule projective on the right. Indeed right
multiplications give the right action, free presentations give the
tensor formula and exactness gives right projectivity. This identifies
natural transformations too. Thus Ex(A,B) is the full exact category
of B–A bimodules projective over A on the right. Its Ext groups
between these objects are the ordinary bimodule Ext groups. There
are enough free bimodules, and the kernels in a free resolution
are projective on the right by splitting over A.

Over D the resolution of the simple at zero repeats the disks in
order. Its d-step extension is

    0 → S → P_{d−1} → ⋯ → P₀ → S → 0,                                  (6)

where here S and P_i have coefficient k. Splicing shows that its
Ext algebra is k[t]. Tensoring with resolutions over A gives (2)
for the groups and compositions, including mixed U,V. The even
degree of t removes the interchange sign.

More precisely, an exact T as above gives the following d-extension
in C_d(B⊗Aᵒᵖ) by applying T to (6) with variable coefficients,

    0 → S F → T P_{d−1} → ⋯ → T P₀ → S F → 0.                            (7)

Here and below a complex of functors can equivalently be evaluated
on A with all right multiplications retained. Its terms and the
successive images are projective on the right over A at each
position. Conversely such an extension gives T. Take the sum of the
middle terms as a bimodule. On the right use the maps of (7),
including the composite through S F at the break, for the action
between summands. Consecutive composites vanish and the repeated
row is exact. At each left position split that row over the right
A-action. This decomposes it into right disks with projective
coefficients, so the bimodule is right A⊗D-projective. Tensoring
takes the d disks to the given terms and a stalk S U to S F U,
first on free coefficients and then by presentations. A map of
extensions identical at the ends is precisely a transformation
identical on the specified restriction.

Yoneda equivalence in this exact category is therefore exactly the
zigzag in the statement. Its Ext is again ordinary Ext, now over
B⊗Aᵒᵖ⊗D, by the same free-resolution argument. The product formula
in degree d gives the two summands (1). Projection to the first
is evaluation at position zero. For the second, take the successive
connecting maps on the homology of the periodic complexes in (7).
The resulting map F→F is the coefficient of t. Indeed it is the
identity for (6), with the connecting-map convention lifting and
applying the differential. On the first summand, represented entirely
by stalks, the first such connecting map is zero. This also proves
the assertion by forgetting the two algebra actions, since the
map on endomorphisms is then injective.

Evaluation on U gives (2). For the first summand apply a representing
extension of exact functors to U, and for the second use (6).
Sequences of stalks give the coefficient formula. This argument
works with an additional commuting right action, in particular with
F itself as coefficient for T'. Applying it to (7) gives (4).
All natural transformations used in the zigzags induce isomorphisms
on (5), by exactness and closure under cones and summands. Composition
with the opposite translation gives the identity class by (4),
proving the action assertion.

## 2. Constructing a lift

If T preserves acyclic complexes, all middles of (7) are acyclic,
so each homology connecting map is invertible. Thus a is invertible.
Conversely, represent c in Ex(A,B) by

    0 → F → E_{d−1} → ⋯ → E₀ → F → 0.                                  (8)

We will build (7) out of (8). The construction below only uses
kernels, disks and one differential closing a complex into a cycle.

Start at V₀=S F. At step i, for 0≤i≤d−2, Vᵢ is supported in
positions 0,…,i. Its entry at zero is the i-th kernel of (8),
starting at F. Form

    Wᵢ = P₀ Eᵢ ⊕ ⨁_{j=1}^i P_j (Vᵢ)_j,         Vᵢ₊₁ = ker(Wᵢ → Vᵢ).

A map out of a disk is specified on its starting position. There
use the surjection from (8) at zero, the identity at all other
starts. This gives an epimorphism. Its kernel has the asserted
support and entry at zero for the next step. All entries are exact
functors since the sequences split on the right over A. The Wᵢ are
acyclic. The connecting maps identify Hⁱ(Vᵢ) with F and all other
periodic homology vanishes. In particular V_{d−1} has zero return
arrow and its last cokernel is canonically F.

Form W_{d−1} from V_{d−1} by replacing the entry in position zero by
E_{d−1}. Precompose the first differential with the surjection from
(8), and use as the return

    (V_{d−1})_{d−1} ↠ H^{d−1}(V_{d−1}) ≅ F ─a→ F ↪ E_{d−1}.

The first differential of V_{d−1} is injective. Hence W_{d−1}
is acyclic, using invertibility of a. The quotient to V_{d−1}
has kernel S F. Splicing gives (7) with T P_i=Wᵢ. Evaluation at
zero is (8) and the composite on periodic homology is a.

### Why this preserves cycles and acyclic complexes

The stalk S_i U goes to Vᵢ(U). In particular its cycles at zero
vanish for i≠0. The same is true of T P₀ U by the disk formula
for W₀. If Z(V)=0, the disk P₀ V₀ embeds in V, using its injective
first differential. The quotient has no entry at zero. Filter it
by stalks at nonzero positions, using the usual filtration of a
representation of the remaining line. Left exactness gives Z T V=0.
For arbitrary V first divide by S Z(V). The quotient has zero
cycles at zero, which proves (3).

For acyclicity, write any periodic complex V in the short exact sequence
whose subcomplex consists of the cycles at all positions and whose
quotient consists of the boundaries at the next positions. Both
have zero differential. After applying T, identify the homology of
Vᵢ(U) at i with F U by the preceding connecting maps. The connecting
map from the quotient at i to the subobject at i+1 is then F of
the inclusion of boundaries into cycles, with the invertible a on
the return. To see this, pull the extension back to the stalk at
i and push it out to the stalk at i+1. It is the pushout of the
disk sequence on the boundaries by that inclusion. These are the
only components contributing in these two homology positions.
If V is acyclic all these maps are isomorphisms, so T V is acyclic.

## 3. The other adjoint

For any lift with the cycle property there is a unique natural
identification

    L T ≅ F L

compatible with L→Z and (3) on projectives. Both sides are right
exact, and on projectives both differentials L→Z are invertible.
Use projective presentations. Compatibility with L→Z then holds on
every object by naturality and an epimorphism from a projective.
The identifications for Z and L compose with those for a second
lift. In particular all the preceding properties persist along paths.

One more consequence will be useful. Put r=d−1. Besides the stalk
isomorphism at zero, there is a natural map

    T S_r U → S_r F U                                                  (9)

by the L adjunction. Let u_U be the initial r steps of (6), as an
extension from S U to S_r U. Under T followed by (9),

    u_U ↦ a_U u_{F U}.                                                 (10)

Indeed the target group in degree r is just End_B(F U) times u,
by the disk resolution. Forget B and read its coefficient by homology
connecting maps. The last disk sequence in (6), after T, gives
an isomorphism Hʳ(T S_r U)→F U. This is exactly the map on homology
of (9). To check it, lift a cycle to position r of T P_r U and
apply the return differential. The result belongs to S F U.
On passing to L, the epimorphism T P_r U→T S_r U induces an
isomorphism, since L S F U=0. Compatibility of L→Z on T P_r U
identifies the lifted differential with (9). Composing with the
first r connecting maps therefore gives a_U as claimed.

## 4. Quivers of exact functors

Take a finite acyclic quiver with algebra A_i at vertex i and
an exact functor F_e:A_i-mod→A_j-mod on each arrow e:i→j.
A diagram X has structure maps f_e:F_e X_i→X_j. Write Γ for its
algebra. Explicitly the j,i block has one summand F_p(A_i) for
each path p:i→j, with product from composition. This follows
from the tensor description of exact functors. Replace A_i by
A_i⊗D and each arrow by a lift T_e with the cycle property, and
write Γ' for the new diagram algebra. We assume a_e=1 from here
on, allowing an arbitrary extension c_e on every arrow.

There are two exact functors from Γ-mod to Γ'-mod,

    j X   given by the stalks S X_i and the original arrows,
    j_r X given by the stalks S_r X_i and the arrows via (9).

They are fully faithful by inspection. They fit into adjunctions

    j ⊣ Z,                     L ⊣ j_r,

where Z and L are calculated at each vertex, using (3) and §3.
The two adjunctions follow from those on a single vertex by writing
the squares on arrows. There is a natural map L→Z, invertible for
diagrams of acyclic complexes.

Use [X,Y] for all graded derived maps. For bounded complexes put

    U(X)=RHom(X,regular),             I(X,Y)=U(X) ⊗ᴸ Y

over the algebra under consideration. Let top denote the highest
degree of nonzero cohomology, with value −∞ for the zero complex.

**Regular dual and comparison.** For finite Γ-modules X,Y,

    [jX,Γ'] ≅ [X,Γ]                       as graded vector spaces,       (11)
    top I_{Γ'}(jX,jY) = top I_Γ(X,Y) − r     if U_Γ(X) is bounded.       (12)

Every jX with X≠0 has infinite projective dimension. In particular
if X≠0, [X,Γ] is bounded, top I_Γ(X,X)≤d, and jX has no positive
self-extensions, then Ωʰ jX violates ARC for every

    h ≥ max(0, top U_Γ(X)).

The simpler sufficient condition top U_Γ(X)≤d implies the required test
on I. Vanishing of I_Γ(X,X) gives the stronger result that every
ordinary derived self-map of jX, in every degree, agrees with the
singular calculation.
For exceptional jX with bounded regular dual this threshold on I is
necessary as well. In every degree n>0 the singular self-maps
are H^{n+1}I_{Γ'}(jX,jX) by the triangle below, so (12) gives
the equivalence.

### Proof of the dual formula

Let J_i be induction at a vertex, left adjoint to restriction. It
is exact since all arrow functors are exact, and preserves projectives.
Use a prime for the new inductions. There are natural identifications

    j J_i M = J'_i S M,         Z Γ' ≅ L Γ' ≅ Γ   on the left.

Indeed an induced diagram has an entry for every path out of i.
Apply (3) or §3 on each path and observe that Z and L both take
the regular A_i⊗D-module to A_i. The only contributing disk starts
at r. All projectives of Γ' restrict to acyclic complexes at each
vertex, by preservation along paths. This proves infinite pd for
jX≠0, since an exact sequence of diagrams is exact on each vertex
and acyclic complexes are closed under two out of three in a short
exact sequence.

If W has acyclic entries, derived adjunction gives

    RZ(W) ≃ Z(W).

Indeed testing higher cohomology at i reduces to Ext from S A_i
into W_i, using j J_i=J'_i S. The disk resolution gives the
positive homology groups of the repeated complex W_i, all zero.
It follows that U_{Γ'}(jX)≃RHom_Γ(X,Z Γ') with the right Γ'
action retained. For example, take an injective resolution of
Γ' as a bimodule. Its terms are injective on the left, and Z
takes these to injectives since j is exact. This proves (11).

### Proof of the shift of the top degree

Put K=L Γ'=Z Γ' as a Γ–Γ' bimodule. The right exact functor L is
K⊗_{Γ'}−. As K is free of rank one on the left, the previous formula
gives

    U_{Γ'}(jX) ≃ U_Γ(X) ⊗_Γ K,
    I_{Γ'}(jX,jY) ≃ U_Γ(X) ⊗ᴸ_Γ LL(jY),                                (13)

where LL means the left derived functor of L. The first formula
uses a resolution of X by finite projectives. We claim that as
Γ-modules

    H^{−n} LL(jY) ≅ Y   for n=r+md with m≥0, and zero otherwise.         (14)

We prove at the same time

    RⁿZ(j_s N) ≅ N   for n=s+md with m≥0, and zero otherwise,             (15)

for s=0 or r and every Γ-module N, where j₀=j. At vertex i the
left side is

    Extⁿ_{C_d(A_i)}(S A_i, S_s N_i)

by the induced stalk calculation. This gives the groups claimed.
To see the arrows, represent v in N_i by the map A_i→N_i and
compose with t^m, or u t^m if s=r. Precomposing with the canonical
map J_j F_e A_i→J_i A_i for an arrow e:i→j applies T_e to this
extension and then the arrow of j_s N. This follows from exact
induction and adjunction, or by representing the extension as
a sequence and applying the path functors. By (2) and (10) the
leading term goes to the same period with coefficient

    F_e A_i → F_e N_i → N_j.

Any other terms have strictly positive degree on the A_j side.
On testing by all A_j→F_e A_i these terms vanish by projectivity.
These tests read the entire arrow map, since F_e on modules
is given by F_e A_i ⊗_{A_i}−. Thus the arrows are those of N.
This proves (15), naturally in N.

Take N the k-dual DₖΓ of the right regular module, injective over
Γ. Then

    Dₖ LL(jY) ≃ RHom_{Γ'}(jY,j_r N) ≃ RHom_Γ(Y,RZ(j_r N)).

The first adjunction uses L ⊣ j_r and the second uses j ⊣ Z.
The cohomologies of RZ(j_r N) are injective by (15). Thus the
cohomology in each indicated degree is Hom_Γ(Y,N)=DₖY, naturally
also for the right multiplications on N. Indeed the spectral
sequence from the truncations of this bounded-below complex has
only the column of ordinary Hom. Dualizing proves (14).

For (12), truncate (14) successively from the top. Each copy of Y
contributes I_Γ(X,Y) with its top lowered by r+md. If the latter
complex is nonzero, the unique highest degree contribution survives,
since the next one is d≥2 steps lower. If it is zero all finite
truncations give zero. In both cases the tails cannot affect any
fixed degree for sufficiently deep truncation. Indeed U_Γ(X) is
bounded above and derived tensor over an ordinary algebra adds upper
bounds. This proves (12) including the case of vanishing.

### Passage to modules

Recall the triangle I→RHom→singular maps for finite modules. One
can take bounded-above projective resolutions with finite terms.
The first complex is the subcomplex of maps of finite support
on each diagonal, and the quotient calculates the maps on tails.
See [the comparison used here](2026-12-25-182111-a-diagram-of-partial-injections-computes-the-maps-between-high-syzygies.md#4-what-changes-on-high-syzygies)
and [the syzygy criterion](../CLAIMS.md#7-arc-in-the-singularity-category-with-bounded-regular-dual).
Under the stated bound, (12) makes the top of I at most one.
The long exact sequence gives zero positive singular self-maps
if all ordinary positive ones vanish. The syzygy has the same
singular self-maps by the projective triangles. Its positive Ext
to Γ' vanishes by (11) and dimension shifting. Thus its own I
is supported in nonpositive degrees and its ordinary positive
self-Ext agrees with the singular answer. It is nonprojective
by infinite pd. This proves the assertion.

## 5. When does changing periods give an exceptional object?

Let X be any nonzero Γ-module, with maps f_e:F_e X_i→X_j as
above. Define graded vector spaces and a map

    Aⁿ = ⊕_i Extⁿ(X_i,X_i),        Bⁿ = ⊕_{e:i→j} Extⁿ(F_e X_i,X_j),
    δ(b)_e = f_e F_e(b_i) − b_j f_e.

Negative groups are zero. There is a natural injection of coker δᵈ
into Ext^{d+1}_Γ(X,X). Write θ_X for the image under this injection
of the class of the tuple

    ( f_e (c_e)_{X_i} )_e.                                             (16)

This is the obstruction to making the chosen local periods agree
on the arrows by adding arbitrary classes of degree d at the vertices.

**Criterion.** The module jX is exceptional, i.e. its graded
self-Ext is just k, exactly when all three conditions hold.

* The field has characteristic zero.
* X has self-Ext k in degrees zero and d+1 and zero elsewhere.
* θ_X≠0.

In particular a single nonzero top class suffices, provided it
comes from changing the periods on the arrows. There is no bound
on the individual vertex Ext groups in the criterion.

### Proof

Every X has the exact presentation

    0 → ⊕_{e:i→j} J_j F_e X_i → ⊕_i J_i X_i → X → 0.

For an arrow subtract the map into J_j X_j induced by f_e from
the canonical map into J_i X_i. At every vertex elimination by
the first arrow of each nonempty path leaves just the desired
entry. Mapping this sequence into X gives the short exact sequences

    0 → coker δ^{n−1} → Extⁿ_Γ(X,X) → ker δⁿ → 0.

For jX the same computation replaces δ by

    Δ:A[t] → B[t],
    Δ(b)_e = f_e F_e(b_i)(t+(c_e)_{X_i}) − b_j(t) f_e.                 (17)

The notation means apply F_e to the coefficients and then
substitute as in (2). In the first term the powers act on the
right of each coefficient. Equation (17) follows by adjunction
in the presentation, including precomposition from X_i. In
particular it works for structure maps which are not invertible.

The coefficient preserving the power of t is δ. Write 1 for the
tuple of identities. In degree zero we need δ⁰ onto with kernel
k·1. In positive total degrees we need Δ invertible. Here is
the full linear algebra test.

1. In degrees 0<n<d this requires δⁿ invertible. At n=d
   eliminate the leading coefficient by δ⁰. What remains is

       Aᵈ ⊕ k·t1 → Bᵈ,          (v,λt1) ↦ δᵈ(v) + λ (f_e (c_e)_{X_i})_e.

   Thus δᵈ must be injective with one-dimensional cokernel
   generated by (16).
2. In total degree md, m≥1, the leading two coefficients have the
   same test, with the last column multiplied by m. Indeed
   (t+c)^m has second coefficient m c. This uses only commutation
   with the even variable, and makes sense for endomorphism-valued
   c. Surjectivity onto these two coefficients is already impossible
   when m=0 in k. This proves the necessity of characteristic zero.
3. In characteristic zero the leading two coefficients at a multiple
   md now give an invertible block. At any other positive degree
   above d the first coefficient gives an invertible block with
   index between 1 and d−1. Removing these blocks leaves the
   positive-degree maps δⁿ for n>d, on the diagonal in descending
   powers of t. Induction on total degree shows that they must all
   be invertible, and conversely that this suffices.

These requirements on δ say precisely that [X,X] has the indicated
two lines and θ_X generates the second. This proves the criterion.

## 6. General sources of the extension on an arrow

Consider first a diagram of just two arrows into a common vertex.
Suppose the two images are identified with W and both maps are
the identifications. Suppose the restriction map on graded self-Ext
from the two ends into [W,W], taking the difference, has scalar
kernel and cokernel a single line in even degree d≥2. The criterion
asks exactly that the two chosen d-extensions differ on this line.
Moving both periods by a common end class which goes to zero in
the cokernel does nothing to the test.

For example take any finite posets with maps P←Z→Q and pullback
as the arrow functors. Use the constant lines and identity
comparisons. The three self-Ext algebras are the ordinary cohomology
of the three order complexes. Indeed the constant has a resolution
with a projective at the last vertex of each chain, with the
alternating boundary. Evaluation at a vertex contracts the augmented
resolution by appending that vertex. Applying Hom gives the usual
cochains and pulling back gives the usual restriction on cohomology,
also for weakly order-preserving maps by allowing repetitions
before normalization.

Now suppose the double mapping cylinder has the k-cohomology of
a (d+1)-sphere and its fundamental cohomology class comes from the
overlap. In other words the connecting map out of Hᵈ(Z,k) is
nonzero. The cochain exact sequence for the two mapping cylinders
gives exactly the kernel and cokernel just described. Represent a
preimage by an extension of the constant line on Z. Tensor it
pointwise with one of the pullback functors. This is a d-extension
of exact functors and evaluates to the chosen class, so over
characteristic zero the resulting stalk diagram is exceptional.

This by itself gives no ARC assertion. For a base diagram with
X perfect and [X,X] a (d+1)-sphere, I_Γ(X,X)=[X,X] at the level
of cohomology. The top in (12) is then two. In fact jX has a
nonzero singular self-map in degree one since jX is exceptional.
One must also control the original regular test. The next example
does this without a calculation of bimodule resolutions.

## 7. Tensor products and the characteristic-zero ARC example

Take modules M_i over R_i whose self-Ext consists of k and one
line k x_i in degree p_i>0. Let d=p₁+p₂ be even. Suppose

    Ext^n(M_i,R_i)=0  for n≥p_i.

Suppose x₁ is obtained by evaluating a p₁-extension of the identity
functor at M₁. No lift is needed for x₂.

Use the two exterior tensor functors into R₁⊗R₂-mod,

    F₁(V)=V⊠M₂,           F₂(U)=M₁⊠U.

At M₁,M₂ use the identity comparisons to W=M₁⊠M₂ in the middle.
Let X be this diagram. Tensoring projective resolutions shows
that the comparison from the ends to [W,W] misses precisely
x₁⊠x₂ and has just the common scalar kernel. Thus X has the
self-Ext of a (d+1)-sphere. The missing class already lives on
one arrow. Splice the p₁-extension on the variable of F₁ with
a representing p₂-extension on its constant factor. This is a
d-extension of F₁ through exact functors which evaluates to
x₁⊠x₂ up to sign. Use it for the translation at the first arrow.
On the second arrow simply apply F₂ term by term. The criterion
now gives an exceptional jX in characteristic zero.

The dual bound is a calculation on the original diagram. In its
presentation from §5 the two inductions from the ends test against
the regular algebras of those ends by adjunction. The induction
from W tests against

    R₁⊠R₂,          R₁⊠M₂,           M₁⊠R₂.

The three tops are at most d−2,d−1,d−1, by external products.
Allowing one degree for the presentation gives top U_Γ(X)≤d.
Therefore Ωᵈ jX violates ARC, over the ordinary algebra of the
two arrows between periodic module categories.

### A proof using just projective resolutions for this bound

In fact whenever top U_Γ(X)≤d the conclusion for an exceptional
jX can be seen without (12) or the singularity category. Use the
particular lifts from §2. A complex supported in positions 0,…,i
is sent to one supported in the same positions. Filter it by
stalks and use the support of V_l for l≤i. This holds along
paths too. A diagram supported through i has a projective
surjection from inductions of disks starting at positions ≤i
on projective coefficients. Indeed it suffices to surject at each
vertex and position by adjunction. These projectives are supported
through i+1 for i<r, and (11) with the individual column gives
zero maps from jX to them in every degree if i<r. In a minimal
resolution let Q_n be the projective in step n. It follows by
induction and the direct summand property of covers that

    [jX,Q_n]=0   for n<d−1,          [jX,Q_n]^{>d}=0   for all n.

Using 0→Ω^{n+1}jX→Q_n→ΩⁿjX→0 gives top [jX,ΩⁿjX]≤n for
0≤n≤d. Shift d times in the first argument. This proves the
positive self-Ext vanishing. Equation (11) gives regular vanishing
by the same shift, and restriction to the acyclic complexes on
projectives excludes finite pd. This elementary proof uses only
the single-column adjunction in §4.

### Starting with two arrows

For p₁=p₂=1 one can use the same module on both ends. Here are
the input and the exact functors explicitly. This example and
its syzygy bound were already obtained in the [elementary period
argument](2026-12-25-123234-two-syzygies-and-an-elementary-regular-test-for-the-change-of-period.md).
The interpretation above puts them in a general construction.

Let H be the Kronecker path algebra with arrows a,b:1→2. Take
σ(b)=b+a fixing the other generators and R=H⋉{}_σ DₖH, the
trivial extension whose left action on the dual is twisted by σ.
The functional (h,f)↦f(1) gives a nondegenerate associative
pairing, so R is Frobenius. Put M_s=(1,s) on two lines, with
the ideal acting by zero. Use M=M₀.

The H-presentation H e₂→H e₁→M_s has first map b−sa. On inducing
the two projectives to R, the map on the dual ideals is the
dual of the injection e₁H→e₂H given by the same path, with the
left action twisted. Its kernel before twisting has one line
at each vertex and the equation f(b)=s f(a) at the first vertex.
Consequently

    0 → M_{s+1} → R e₂ → R e₁ → M_s → 0

is exact. Maps to any M_v kill the displayed kernel inside the
ideal times R e₂. The first two terms of the Hom calculation
are therefore k→k by v−s. Thus [M,M]=k⊕k x with |x|=1,
by splicing and s+1,s+2,… all distinct from s in characteristic
zero. Regular Ext vanishes by the Frobenius property.

Use the derivation ∂b=a, zero on the other generators. It
commutes with σ and extends to R by ∂f=−f∘∂ on the ideal.
On each module V put the action on V⊕V with diagonal entries
the given action and upper right entry the action of ∂. This
is an exact functor E in a natural extension of the identity
by itself. On M the extension does not split, since b is zero
on the two copies separately and nonzero on the middle module.
Thus x is obtained by evaluation. Write Y=E(M).

In this example (8) on the first arrow is simply

    0 → V⊠M → E(V)⊠M → V⊠Y → V⊠M → 0.

At d=2 the two disks on V go, respectively, to the disk on
V⊠Y at zero and to the periodic repetition of the two middle
terms of this sequence. The maps are the ones in §2. There is
no cubic bimodule calculation. The two images of the period
differ by x⊠x. Their m-th powers differ by m(x⊠x)t^{m−1}.
In every odd degree the two distinct first extensions supply
a basis. The ordinary module giving ARC failure is the second
syzygy of the diagram of stalks with the identity comparisons.

More generally [every acyclic orientation of a cycle](2026-12-25-123234-two-syzygies-and-an-elementary-regular-test-for-the-change-of-period.md#any-acyclic-orientation-of-a-cycle)
supplies the input. Taking a unit of infinite order and scaling
one arrow provides the input in positive characteristic too.
The criterion in §5 shows exactly why this use of translations
still cannot prove ARC failure in positive characteristic. For
a prime p the top two coefficients already lose rank at t^p.
