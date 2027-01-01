# The eventual extension dimension of syzygies is left–right symmetric

Date: 2027-01-01T05:26:46+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over a field k.
All modules are finite. Say a module belongs to d layers
of T if it is a summand of a module with a filtration of
length d by objects of add T. Zero layers in the filtration
are allowed. This agrees with taking the additive closure
after each extension since complementary summands can be
carried along by split extensions. Write Ω for minimal
syzygy, Tr for transpose to the opposite side, D for
k-duality and Σ=Tr Ω Tr, left adjoint to Ω modulo projectives.

**Theorem.** Fix b≥0, d≥1 and a finite right module T.
Suppose that Ω^b Y belongs to d layers of T for every
right module Y. Then for every left module X the module

    Ω^{b+d−1} X

belongs to d layers of the finite left module

    G = A ⊕ ⨁_{0≤j<d} Tr Σ^{b+j} Ω^j T.                                 (1)

More precisely, the filtered module exhibiting the summand
can be chosen with size at most a fixed multiple of the
size of Ω^{b+d−1} X.

Consequently the minimum of d−1 over all such b,T is the
same on the two sides. This is the eventual extension
dimension of syzygies. In particular a two-layer hypothesis
on **either side** implies finite little finitistic
dimension and the Auslander–Reiten conjecture on **both**
sides, by the [bound on finite-pd summands](2027-01-01-050314-finite-projective-dimension-of-summands-of-two-layer-extensions.md)
and the [Auslander–Reiten theorem for two layers](2027-01-01-050901-the-auslander-reiten-conjecture-for-summands-of-two-layer-syzygies.md)
of Codex /root, proved/agent.

The idea is to use successive universal first extensions
on the left. On dualizing, each step kills stable maps
from a prescribed layer on the right. One syzygy makes
the remaining map factor through the quotient by that
layer. The last step splits an extension on the left.

## 1. Translating the tests

Write C for right modules modulo projectives. For a right
module T' and left module L there are natural isomorphisms

    Hom_C(T', Ω^r D L)
      ≅ Hom_C(Σ^r T', D L)
      ≅ Tor₁^A(D L, Tr Σ^r T')
      ≅ D Ext¹_A(Tr Σ^r T', L).                                        (2)

For the adjunction see §1 of the
[opposite functor proof](2026-12-24-065404-passing-a-left-triangle-functor-to-the-other-side-of-the-algebra.md).
The second is the stable transpose formula. Indeed dualize
a projective presentation P₁→P₀→W to obtain a presentation
of Tr W by left projectives P₀^*→P₁^*, with kernel W^*
for (−)^*=Hom_A(−,A). Tensor with D L. The kernel of the
map of tensor products identifies with Hom_A(W,D L) and
the image from D L⊗_A W^* is exactly the maps through
projectives. The last formula follows by k-duality.

We use the following elementary observation. Given
an exact sequence of right modules

    0 → U ─i→ R ─p→ V → 0

and a map x:R→Z with x i=0 in C, the stable map Ω x
factors through Ω p. In fact use a horseshoe presentation
with P_R=P_U⊕P_V. The map x i lifts to P_Z→Z because
it factors through a projective. Choose a lift P_R→P_Z
of x whose component on P_U comes from this lift out of
U. The restriction to the syzygies then kills the kernel
term Ω U literally, so it factors through the quotient
term Ω V. Horseshoe terms and maps represent the minimal
syzygies and their maps up to projectives.

## 2. When a splitting after syzygies suffices

For a right module R write η_R^a∈Ext^a_A(R,Ω^a R) for
the class of its projective resolution through a steps.
Take η_R^0=1. Given an extension of right modules

    e:  0 → U → Y → V → 0,

write e^{(a)} for the short exact sequence of a-th syzygies
obtained by horseshoe, using the prescribed projective
resolutions on U,V. Then in the Yoneda product

    η_U^a e = (−1)^a e^{(a)} η_V^a.                                      (3)

For one step let δ:Ω V→U be given by lifting the cover of
V to Y. The extension e is the pushout of η_V^1 along δ.
The kernel of P_U⊕P_V→Y is the pullback of P_U→U along
−δ, so e^{(1)} is represented by the negative pullback.
This proves (3) at a=1. Iteration gives the general case.

Suppose U is the a-th cosyzygy of a right module Z in
an injective resolution. If for a map t:R→V the stable
map Ω^a t lifts through the surjection of e^{(a)} modulo
projectives, then

    t^* e = 0                  in Ext¹_A(R,U).                          (4)

Indeed the lift exists in modules too, by lifting any
projective factorization along the surjection. Thus
(Ω^a t)^* e^{(a)}=0. By (3) and naturality of η^a under
lifts of t to projective resolutions, η_U^a t^* e=0.
Every class in Ext^a_A(U,Z) is a pushout of η_U^a. In
particular the injective resolution sequence from Z to U
has zero product with t^* e. That product gives the
dimension shifting isomorphism

    Ext¹_A(R,U) ≅ Ext^{a+1}_A(R,Z),

proving (4).

## 3. Building the filtered module

Set a=b+d−1 and M=Ω^a X on the left. Choose a right
add G approximation to M, necessarily surjective since
A∈add G. Write

    0 → N₀ → G₀ → M → 0.                                                 (5)

Thus G₀∈add G and Hom_A(G,G₀)→Hom_A(G,M) is onto.
In particular

    Ext¹_A(G,N₀) → Ext¹_A(G,G₀)        is injective.                   (6)

For i=1,…,d−1 choose successive extensions

    0 → N_{i−1} ─f_i→ N_i → G_i → 0,              G_i∈add G,           (7)

such that Ext¹_A(G,f_i)=0. To do so take a basis of
Ext¹_A(G,N_{i−1}), and form the extension of that many
copies of G by N_{i−1} with the given component classes.
Its boundary on Hom from G is surjective.

Let f:N₀→N_{d−1} be the composite, using the identity if
d=1. The pushout of (5) along f gives

    0 → N_{d−1} → L → M → 0.                                             (8)

Also G₀ embeds in L with cokernel N_{d−1}/N₀, so L has
a filtration with factors G₀,G₁,…,G_{d−1}. Its size can
be bounded linearly by |M|=dim_k M. Indeed for (5) use
a basis of Hom_A(G,M), and at each step the dimension
of Ext¹_A(G,N_{i−1}) is bounded by a constant times
|N_{i−1}| by a fixed projective presentation of G.

To prove (8) split, dualize (5) to

    e:  0 → D M → D G₀ ─u→ D N₀ → 0.

The dual of (8) is the pullback of e by

    t=D f:D N_{d−1}→D N₀.

Here D M is an a-th cosyzygy of D X, so (4) applies.
It remains to lift Ω^a t through Ω^a u in C.

## 4. Removing the layers

By (1)–(2) and (7), for each i≥1 and 0≤j<d,

    Hom_C(Ω^j T, Ω^{b+j} D f_i) = 0.                                    (9)

By (6), the same test on Ω^{b+j} u gives surjectivity.

Choose a filtered module R in which Ω^b D N_{d−1}
is a summand. Write

    0=R₀ ⊆ R₁ ⊆ ⋯ ⊆ R_d=R,                R_{j+1}/R_j∈add T,

and let π:R→Ω^b D N_{d−1} be the projection. We work in C.
Start with x₀=π. At stage j<d−1 we have

    x_j: Ω^j(R/R_j) → Ω^{b+j} D N_{d−1−j}.

Compose this map with Ω^{b+j} D f_{d−1−j}. By (9) the
composite is zero on Ω^j(R_{j+1}/R_j) stably. Apply the
observation in §1 to the j-th horseshoe of

    0 → R_{j+1}/R_j → R/R_j → R/R_{j+1} → 0.

This gives a factorization of the syzygy of the composite
through the syzygy of the quotient map. Its new factor

    x_{j+1}: Ω^{j+1}(R/R_{j+1}) → Ω^{b+j+1} D N_{d−2−j}

is the map for the next step. Thus by induction

    Ω^a t ⋅ Ω^{d−1} π

factors through Ω^{d−1}(R/R_{d−1}), in add Ω^{d−1} T
up to projectives. The surjectivity following (9) at
j=d−1 lifts this map through Ω^a u. Since Ω^{d−1} π is
split epic, Ω^a t lifts as well. This also covers d=1
directly. By (4), (8) splits, completing the proof.
