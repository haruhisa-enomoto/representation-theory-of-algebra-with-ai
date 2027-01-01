# Exact corner dimensions of the symmetric and exterior Koszul chains

Date: 2027-01-01T02:44:20+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Use m≥2 successive vertices and n≥2 arrows from each vertex to the
next, over an arbitrary field k. Write A=A(m,n) for the algebra with
commuting squares, meaning the two letters in a length-two word may
be interchanged. Let D=D(m,n) impose the exterior relations instead,
so each repeated letter gives zero and interchanging two letters
negates the word.

These are Koszul dual up to reversing the vertex numbering and taking
the appropriate dual arrow space. The **corner global dimension and
generator dimension agree** on each algebra, with values

    A(m,n)      min(m−1,n−1)     if m≤2n−2,
                n                if m≥2n−1,
    D(m,n)      min(m−1,n+1).

In particular the Beilinson algebra of projective r-space and its
Koszul dual both have value r. On the other hand Koszul duality can
change the answer by two, for example for n≥4 and n+2≤m≤2n−2.
This addresses CGD-012(a) for this family.

The upper bound for the symmetric chain in the range n<m≤2n−2
uses an explicit generator with endomorphism algebra of global
dimension at most n−1. Its extra summands are different syzygies
of different simples, all generated at the same vertex.

## Conventions and parameter classes

Use right modules. Put V=kⁿ and Pᵢ=eᵢA, taken as zero beyond the
last layer. The space from i to i+j in the symmetric chain is
Symʲ V. The simple Sᵢ has the ordinary polynomial Koszul resolution

    ⋯ → ∧ʲV ⊗ Pᵢ₊ⱼ → ⋯ → V ⊗ Pᵢ₊₁ → Pᵢ → Sᵢ → 0,

by checking each layer. This proves Koszulity and
gl.dim A=min(m−1,n). Orthogonal quadratic relations give the exterior
chain. Its simple resolutions are linear as well, with terms
(Symʲ V*)* tensored with the corresponding projective, using V
now for its arrow space. Exactness is the dual of the homogeneous
polynomial Koszul complex at each positive degree.

We use the [lifting argument for parameter families](2026-12-05-010919-lifting-parameter-families-in-projective-presentations.md).
A polynomial family detecting a nonzero r-fold product of parameter
self-extensions at every scalar tuple forces c.gldim≥r. If the
family is the kernel of a polynomial projective map it forces
c.gldim≥r+2, for r>0. Over finite fields one can specialize over a
finite separable extension inside the required open set, as in the
[incidence argument](2026-12-05-001113-incidence-algebras-and-subspace-flags.md#every-level-occurs-on-a-finite-poset).
All our parameter calculations work after arbitrary field extension.

## The exterior chain

Directedness and the [Loewy length bound](2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md#families-attaining-the-bounds)
give gen.dim D≤min(m−1,n+1). For m=2 the algebra is hereditary
nonsemisimple. For m=3 the nonzero quadratic relations exclude
heredity and hence also a hereditary host.

For m≥4 write r=min(m−3,n−1), use basis x₀,…,xₙ₋₁ for the arrows
and set

    ℓ=x₀+∑_{i=1}^r tᵢ xᵢ.

Let Yₕ be the family obtained by dividing the projective at h by the
image of left multiplication by ℓ from the next projective. The
projective resolution of Yₕ uses the successive projectives starting
at h, with every differential left multiplication by ℓ. Indeed ℓ
is part of a basis over the polynomial ring, and its annihilator
is its ideal in the exterior algebra. These families are free over
the parameter ring.

At every fiber the resolution computes self-Ext of Y₃ with zero
cochain differential. Varying the ith parameter by ε on the dual
numbers gives the class of ±xᵢ in degree one, by lifting the
relation ℓ at that point. Multiplication by xᵢ lifts this class
throughout the resolution because it anticommutes with multiplication
by ℓ. The r-fold product is ±x₁⋯xᵣ, nonzero modulo ℓ at layer 3+r.
But Y₃ is the kernel of the first differential presenting Y₁.
Thus c.gldim D≥r+2, as required.

## Lower bounds for the symmetric chain

For q≤min(m,n), take the free line family supported on the first q
layers, with transitions

    (1,t₁,…,t_{q−1},0,…,0).

After restricting to the first q layers and forgetting the extra
arrows we have the same family over A(q,q). On a fiber at a it is
the graded polynomial quotient by the independent linear forms
xᵢ−aᵢx₀ for 1≤i<q, restricted to the q layers. The Koszul resolution
on those forms gives zero differential after Hom into the fiber.
The ith parameter extension gives the ith dual coordinate in the
space of relations, times x₀. It lifts by contraction on the wedge
terms and multiplication by x₀ on projectives. Their product in
degree q−1 sends the top wedge to ±x₀^{q−1}, nonzero. The restriction
and forgetting functors are exact, so nonvanishing already holds
on the original chain. With q=min(m,n) this gives the lower bound
min(m−1,n−1).

We will use the following vanishing, also needed for the generator
construction. Whenever i+n≤m,

    Extᵃ_A(Sᵢ,A)=0       for 0≤a<n.                     (1)

Indeed the simple resolution includes the full top Koszul term.
Evaluating its dual at a projective Pⱼ gives, up to determinant
and reversal, the homogeneous polynomial Koszul complex of total
degree i+n−j. Its only possible homology is at cohomological
degree n.

Now suppose m≥2n−1 and n≥3. Set q=n−1. All the support vertices
satisfy (1). Thus the same nonzero parameter product in degree n−2
is preserved on passing to a family of second syzygies, by the
[syzygy transfer argument](2027-01-01-023951-full-corner-dimension-of-large-grids-and-type-a-higher-auslander-algebras.md#passing-to-syzygies-without-losing-the-product).
Explicitly choose finite free projective presentation terms for
the family by successive vertexwise free covers. On each fiber M
the two boundary maps identify Extⁿ⁻²(M,M) with a subspace of
Extⁿ(M,Ω²M), since (1) holds on M by its composition series. The
parameter product on Ω²M commutes up to sign with those boundaries,
so is nonzero. The kernel bound gives c.gldim A≥n. If n=2 and
m≥3 the same numerical bound follows from nonheredity.

## A generator on the remaining symmetric chains

Assume now n<m≤2n−2. Put

    p=m−n,      u=p+2,      W=V*.

For 1≤a≤p+1 consider Xₐ=ΩᵃS_{u−a}, generated at layer u. We
will also use Xₐ for p+1<a≤n by the same Koszul formula on the
tail. Explicitly Xₐ is the cokernel

    ∧^{a+1}V ⊗ P_{u+1} → ∧ᵃV ⊗ Pᵤ,

with the Koszul map. Continuing this resolution shows
pd_A Xₐ≤n−a. All these modules vanish before u. Take

    G=A ⊕ ⨁_{a=2}^{p+1} Xₐ,       B=End_A(G),       H=Hom_A(G,−).

We prove gl.dim B≤n−1 by resolving its simples.

### Maps out of the added summands

For 2≤a≤p+1 and any target Y, maps Xₐ→Y modulo those extending to
the preceding term ∧^{a−1}V⊗P_{u−1} are given by

    Extᵃ_A(S_{u−a},Y).

By (1) every map to a projective extends, because u−a≤p and a<n.
For Y=ΩʲSₕ with j≥1 the displayed Ext group is
Ext^{a−j}(S_{u−a},Sₕ) if j≤a. It is zero for j>a, by shifting a
times to Hom from S_{u−a} into a positive syzygy, which vanishes
by (1) and torsionlessness. Thus unless h+j=u all such maps factor
through projectives. This uses the simple Koszul resolutions for
the Ext groups between simples.

For the targets Xᵦ we have

    Hom(Xₐ,Xᵦ) = ∧^{a−b}W    if a≥b, and zero otherwise.       (2)

Indeed for b≤p+1 the preceding description applies and the maps
factoring through projectives vanish by support and the extension
property. For b>p+1, a<b, shift through the first a steps of
the Koszul description of Xᵦ as the bth syzygy in a longer chain
if necessary. More explicitly, when the formal vertex u−b is
nonpositive, enlarge the chain to the left to include that vertex.
The modules Xₐ,Xᵦ supported on the old vertices and their Hom
spaces are unchanged, and (1) still applies at u−a. This proves
the asserted dimension in all cases.

Contraction by a wedge of a−b covectors induces these maps because
it commutes up to sign with the Koszul differential. These contractions
are independent already on ∧ᵃV at u, as seen by extending any
(a−b)-element index set to one of size a. This proves (2), with
composition given by exterior multiplication up to the order of the
factors. In particular the new summands have scalar endomorphisms.
They are pairwise nonisomorphic and nonprojective, the latter since
a<n and the first relation term at u+1 is nonzero.

For h≥u there are no maps Xₐ→Pₕ. In particular H takes the ordinary
projective resolution of Xᵦ for b>p+1 to an exact projective
resolution, by (2) and support. Consequently

    pd_B H(Xᵦ) ≤ n−b       for b>p+1.                         (3)

### A second resolution on the tail

Put Lⱼ=(Symʲ V)*, the divided powers of W. For 1≤s<n there is an
exact sequence

    0 → ∧ⁿV ⊗ P_{u+n−s} → Xₙ ⊗ L_{n−s} → ⋯
      → X_{s+1} ⊗ L₁ → Xₛ → 0.                               (4)

The differentials after the first term use Lⱼ→W⊗Lⱼ₋₁ dual to
multiplication, followed by contraction. The term with projective
index beyond m is interpreted as zero.

Here is a proof also valid in small characteristic. For the layer u+q
write F(s,q) for the complex with term X_{s+j}(u+q)⊗Lⱼ in degree j,
including degree zero. By the Koszul description there is a short
exact sequence of complexes

    0 → F(s+1,q−1) → C(s,q) → F(s,q) → 0,

with F(s+1,−1)=0, and

    C(s,q)ⱼ = ∧^{s+j}V ⊗ Symᵠ V ⊗ Lⱼ.

The left map is induced by the Koszul differential, multiplied by
(−1)ʲ because contraction anticommutes with that differential.
The middle complex is exact for s<n. In fact identifying the wedge
with ∧^{n−s−j}W⊗∧ⁿV turns it into the dual of the homogeneous
polynomial Koszul complex of degree n−s tensored with the other
fixed factors, up to signs.

It follows that Hⱼ F(s,q) is Hⱼ₋₁ F(s+1,q−1). At s=n the complex
has only its degree-zero term ∧ⁿV⊗Symᵠ V. Therefore for s<n the
only possible homology is at j=n−s and equals

    ∧ⁿV ⊗ Sym^{q−(n−s)}V,

with negative powers interpreted as zero. The identifications
commute with multiplication in the layer index q, so the top
homology gives precisely the leftmost projective of (4). This
proves exactness.

### Simple resolutions over B

First take the simple belonging to Xₛ, 2≤s≤p+1. Apply H to (4).
Evaluation at old projectives preserves exactness. At a new summand
Xₐ the first term gives zero, and the remaining terms give

    ∧^{a−s−j}W ⊗ Lⱼ

in degree j by (2), with negative wedge powers zero. This is the
dual homogeneous Koszul complex of degree a−s when a≥s. Hence it
is exact for a>s, zero for a<s, and gives precisely k in degree
zero for a=s. The cokernel at H(Xₛ) is thus its simple top and the
sequence is otherwise exact. In position j the term from X_{s+j}
is projective or has projective dimension at most n−s−j by (3).
The first term is projective in position n−s+1. Resolving the
terms, or using the long exact Ext sequences, bounds the projective
dimension of this simple by n−s+1≤n−1.

For s=1 the same evaluation gives exactness also at H(X₁), since
all new summands have a>1. The leftmost term vanishes because
u+n−1=m+1. In the resulting resolution of H(X₁), the term from Xᵦ
for b≥2 is in position b−2. Thus pd_B H(X₁)≤n−2. All maps from
the new summands to P_{u−1} land in its radical X₁ by support.
Consequently the simple belonging to P_{u−1} has projective
dimension at most n−1.

For h≤p stop the simple Koszul resolution of Sₕ at Ω^{u−h}Sₕ=X_{u−h}.
Applying H yields a projective resolution of the simple belonging
to Pₕ. Indeed all maps from Xₐ into Pₕ land in its radical, and for
every 1≤j<u−h all maps from Xₐ into ΩʲSₕ factor through projectives
and so lift to its projective cover. These are exactly the needed
surjectivities. The length is u−h≤p+1≤n−1.

Finally for h≥u there are no maps from the added summands into any
term of the projective resolution of Sₕ. Applying H to the projective
terms and taking the simple top at H(Pₕ) thus gives a resolution
of length at most m−u=n−2. This covers every simple and proves the
upper bound.

Combining with the parameter lower bounds proves the formulas.
