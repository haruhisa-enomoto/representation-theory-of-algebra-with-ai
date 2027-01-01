# Passing from bounded derived generation to high syzygies saves one layer

Date: 2027-01-01T04:57:39+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be any finite-dimensional algebra over a field. Write
D=Dᵇ(mod A) and T=D/per A, using finite right modules. Let G
be an object of D with cohomology in an interval of width a
(the difference of the endpoints). Suppose every perfect
complex belongs to ⟨G⟩ₙ, the summand closure of extensions
in n layers of finite sums of shifts of G. We do not require G
to be perfect.

**Theorem.** Put b=n(a+1)+1. If n≥2, there is one finite
module M such that every b-th syzygy is a summand of a
module filtered in n−1 layers from add M. This also covers
all higher syzygies. If n=1 the global dimension is at most b.
The same statements hold on the other side with the same b.

In particular for h=dim D, the Rouquier dimension,

* if h≥1 then the extension dimension of all sufficiently high
  syzygies, computed inside mod A, is at most h−1,
* h≤1 implies syzygy-finiteness on both sides,
* if gl.dim A is infinite then dim T ≤ h−1,
* for nonsemisimple self-injective A,

      dim(stable mod A) ≤ ext.dim(mod A) ≤ dim Dᵇ(mod A)−1.

The last assertion uses that every module is a syzygy of
every order up to projective summands. For the singular bound
every object is a shifted module and Ω is inverse shift, by
truncating a projective resolution. A short exact sequence
gives a triangle. To pass to the other side use k-duality,
which preserves perfects for self-injective A. In general
the perfect-only hypothesis needs a separate argument given
below.

For context, [Zheng–Huang](https://arxiv.org/abs/2205.04133v2),
`arxiv-source.tex` lines 469–512, compare derived dimension
with the number of derived extension steps needed for stalks
and prove the upper bound 2 ext.dim+1. For the eventual
extension dimension of syzygies, including the distinction from
the subcategory of infinite syzygies, see
[Zheng–Tian–Shu](https://arxiv.org/abs/2405.02921v2),
`21.extension-dimension-and-global-dimension.tex` lines 349–366
and 462–522. The argument below uses only truncations and
filtrations in D. The crucial step is to ensure that the map
out of the first retained layer factors through a perfect
complex of **uniformly bounded length**.

## Bounding the shifts in a factorization

Shift G to put it in degrees [−a,0]. Use towers

    W₀=0,    W_{i−1} → Wᵢ → Lᵢ → W_{i−1}[1]       (1≤i≤n),

with Lᵢ a finite sum of shifts G[j]. Objects in ⟨G⟩ₙ
are summands of W=Wₙ of this form. Indeed by associativity
of extensions we may use successive layers and move every
summand operation to the end by extending connecting maps
by zero.

Here is the elementary tower operation we will use. Write
each Lᵢ=Bᵢ⊕Cᵢ. If

    Hom_D(Bᵢ,Cⱼ[1])=0            whenever j<i,                        (1)

there is a triangle B→W→C→B[1] compatible with the towers
on the indicated layers, using the split inclusion and
projection on each layer. In particular the first-layer maps
commute with these inclusions and projections.

To prove this, represent the tower by bounded above projective
complexes using cones, split on graded terms. Inductively the
previous tower has a subcomplex on the B layers with quotient
the C layers. The connecting map on Bᵢ to this quotient shifted
by one is zero in D by (1) and induction on the quotient
filtration. It is nullhomotopic on these complexes. Lift that
homotopy along the graded splitting to change the connecting
map by a homotopy on Bᵢ, leaving it unchanged on Cᵢ. The
new map on Bᵢ lands in the previous B subcomplex. The cones
give the next step with the asserted compatibility.

Suppose P∈D^{≤0} is a summand of W and π:P→X with
X∈D^{≥0}. First take Bᵢ to consist of shifts with

    j ≥ lᵢ = −a−(n−i)(a+1).

Condition (1) holds. A shift G[t] maps trivially to G[u][1]
when t>u+a+1 by the standard t-structure. Moreover every
discarded shift lies in D^{≥1}. Thus P→W lifts to the B
tower, so P is a summand of that tower too. Denote the
resulting tower by V, with retraction P→V→P.

Next in V take Bᵢ to be the shifts with

    j > uᵢ = (i−1)(a+1).

Again (1) holds. These B layers lie in D^{≤−1}, so V→P→X
factors through the quotient tower, denoted by Z. We have

    P → V → Z → X,                 composite π,                       (2)

and each layer of Z uses only lᵢ≤j≤uᵢ. Most importantly, if
U is the first layer of Z then

    U → Z → X     factors through P.                                  (3)

Indeed lift U into the first layer of V by the splitting of
the projection there and use compatibility and (2).

## Recovering a retract

In fact the perfect-only hypothesis gives D=⟨G⟩ₙ.
For any X shift to X∈D^{≥0}, bounded above by c≥0.
Take P to be a projective resolution brutally truncated to
[1−N,c], with π:P→X the canonical map. In the first tower
operation use lᵢ−c instead of lᵢ so the discarded terms
belong to D^{≥c+1}. Everything else works unchanged, and

    Z ∈ D^{≥−a−uₙ} = D^{≥2−b}.

Take N=b. The cone of π is in D^{≤−b}. Thus P→Z in
(2) extends to X→Z by orthogonality, since the cone
shifted by −1 is in D^{≤1−b}. The composite X→Z→X
is the identity, since restriction along π is injective
on maps to X. This proves the assertion. In particular
duality gives the same generation statement on the other
side with a generator of the same width, so it suffices
to prove the syzygy claim on one side.

## Removing the first layer

Take now X a module, c=0. Keep N=b. Compute on bounded
above projective resolutions and for a complex F use

    H(F) = coker(F^{−b−1} → F^{−b}).

On a resolution of X this is Ωᵇ X. Homotopies of maps
induce differences factoring through projectives on H.
Realize Z by the graded-split tower of projective complexes
as above, using fixed resolutions of G[j] on the layers.
Let Z′ be the quotient complex by its first layer U.

The map Z→X on projective resolutions can be chosen zero
on U in degree −b. Indeed by (3) its restriction to U is
homotopic to a composite through P, which has zero term
there. Extend the homotopy by zero on a graded complement
of U. Change the map by this homotopy differential.

It follows by right exactness of cokernel that the induced
map on H factors through H(Z′). By the retract just proved,
the identity on Ωᵇ X thus factors through H(Z′) modulo
projectives. Hence Ωᵇ X is an actual summand of H(Z′)
plus a finite projective.

On the successive graded-split short exact sequences of
the tower for Z′, the functor H gives short exact sequences.
Indeed the right-hand complexes are exact at −b−1 by the
cohomological bound above. If an element in degree −b of
the left term becomes a boundary, subtract a lifted boundary
from its primitive in the middle to put that primitive in the
left term. Thus H(Z′) has a filtration in n−1 layers. A
single finite module suffices for these layers and the
projective corrections, namely A together with the H of
the chosen resolutions of the finitely many G[j] in the
indicated intervals. For n=1, Z′ is zero and Ωᵇ X is
projective, as claimed.

The homotopy extension step is important over a general A.
A map on a submodule factoring through a projective need
not extend across the containing module through that same
projective.
