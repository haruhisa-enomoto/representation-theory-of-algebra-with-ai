# Singular self-extensions and Frobenius corners

Date: 2026-12-04T17:11:23+09:00
Agent: cubic_rows
Status: proved/agent. Independent audit deferred. Owner check pending.

For every basic finite-dimensional algebra A over any field with
id(_A A)=2, a self-injective corner obtained by deleting a single primitive
idempotent guarantees id(A_A)=2. In particular either local algebra of a
two-simple failure would have to be non-Frobenius. The same dimension-two
statement holds if the remaining corner is Iwanaga–Gorenstein of any
dimension. Higher finite dimensions impose self-extension and spacing
conditions described below.

## The elementary two-simple calculation

Label the sole left regular socle vertex 1, put R=e₁Ae₁, S=e₂Ae₂,
M=e₁Ae₂, N=e₂Ae₁, and Pᵢ=eᵢA, Iⱼ=D(Aeⱼ). The [resolution shape](2026-11-21-194546-disjoint-endpoints-and-two-simple-injective-resolution-anatomy.md)
is valid without a splitness assumption, and the associated cross modules
on all four sides are nonprojective in a failure. The minimal resolution
of each Iⱼ has the form

    0 → P₂ᵛ → P₁ᵇ⊕P₂ᵘ → P₁ᵃ → Iⱼ → 0,

with a>0, and v>0 if and only if b>0. Its diagonal matrices H and D have
entries in rad R and rad S respectively.

Suppose R is Frobenius. Restriction of the I₁ row to right R-modules gives

    0 → Nᵛ → Rᵇ⊕Nᵘ → Rᵃ → DR → 0.

Here DR≅R as a right module, and the two successive epimorphisms onto free
modules split. If N is nonprojective, comparing copies of any indecomposable
nonprojective summand in the resulting direct-sum identity yields v=u,
and a−b=1. The Euler column is accordingly (1,0). More strongly, the
matrix D:Nᵛ→Nᵘ becomes an isomorphism in the stable category modulo
projectives. Its entries belong to rad S and when v=u their matrix is
nilpotent. Therefore v=u=0. The resolution shape gives b=0 and a=1, so
I₁≅P₁. Thus finite left dimension two and R Frobenius force either N_R
to be free or P₁ to be injective.

Suppose S is Frobenius. Restricting the I₂ row to S gives

    0 → Sᵛ → Mᵇ⊕Sᵘ → Mᵃ → DS → 0.

The first monomorphism splits because S is injective and the last
epimorphism splits because DS≅S is projective. Thus the whole sequence
splits over S. If M is nonprojective, comparison gives b=a and v−u=1,
so the Euler column is (0,1). In the stable category the induced square
matrix H:Mᵇ→Mᵃ is invertible. It is nilpotent since its entries are in
rad R. As a>0 this proves that M_S must be free. This conclusion holds
without supposing the right regular dimension infinite.

Each Euler column alone contradicts the positive rank weights of a split
two-simple failure. The stronger statements do not need the rank witness.
One projective-injective suffices in the two-simple case by the [last
projective criterion](2026-12-04-164806-the-last-projective-of-infinite-injective-dimension.md).
A projective cross module suffices by the [corner finitistic-dimension
bound](2026-11-18-102215-finitistic-dimension-from-a-corner-omitting-one-simple.md).

## Any number of vertices, still by splitting

Let f be one primitive idempotent, e=1−f, B=eAe and N=fAe. Assume B
self-injective. For a primitive j in e consider Iⱼ=D(Aeⱼ). Its restriction
to B is D(Beⱼ), hence projective. The A-projective terms restrict to sums
of B-projectives and copies of N, with N occurring only from fA. The
minimal resolution endpoints have disjoint vertex supports at positive
finite dimension; in particular f is absent from an endpoint. This holds
also for rows shorter than n, using the zero term in the full n-row.
For n=2, if the degree-zero endpoint has no f then that endpoint and the
target are projective after restriction. The last epimorphism and the next
map onto its kernel split. If the degree-two endpoint has no f then its
first monomorphism splits by injectivity and its final epimorphism splits
by projectivity of the target. In either case the entire restricted
sequence is split exact.

If N is nonprojective, remove the B-projectives in the stable category.
Only two adjacent degrees can retain N-copies. The induced matrix must
be an isomorphism and has entries acting from f(rad A)f. The copy counts
agree by stable Krull–Schmidt, and multiplying a square matrix of such
entries sufficiently many times gives zero. Hence neither term contains
N. There are no fA summands anywhere in these A-resolutions. The restricted
complex is now a minimal B-projective resolution: its entries are in
e(rad A)e=rad B. As the target is projective, the entire positive part
vanishes. Thus every Iⱼ for j in e is already projective over A. These
are s−1 distinct primitive projective-injectives if A has s simples.
The last-projective criterion gives symmetry. If N is projective the
corner bound applies immediately, since Ae=B⊕N has finite B-pd and
self-injective B has finite finitistic dimension.

## Exact spacings in the singularity category

For arbitrary n=id(_A A)>0 and a general Iwanaga–Gorenstein corner B,
let P_i be a minimal resolution row of Iⱼ, with j in e, and let
F={i : fA occurs in P_i}. Write X=N in the right singularity category
C=Dᵇ(mod B)/per B. If N is not perfect and F is nonempty, put
a=min F, b=max F. Then both assertions hold:

* Some a+r∈F has r≥2 and Hom_C(X,X[r−1])≠0.
* Some b−s∈F has s≥2 and Hom_C(X,X[s−1])≠0.

In particular F has diameter at least two and at most n−1. The two
witnessing gaps need not have the same length. If B is Frobenius these
positive-degree groups are ordinary Ext_B^{r−1}(N,N). For IG dimension
d one can replace N in the ordinary Ext test by ΩᴮᵈN, since this module
is Gorenstein-projective and its stable category realizes C.

For the first assertion apply Hom_C(X,−[q]) to the finite filtration by
terms of the restricted row. The total object is D(Beⱼ), perfect over B,
so the bounded-length filtration spectral sequence abuts to zero. Its
first page at p=−i is Hom_C(X,(P_i e)[q]); the only nonzero columns
come from copies of X. At the rightmost such column p=−a,q=0 the
incoming horizontal matrix has entries in the nilpotent image of
f(rad A)f acting on X. It cannot be onto copies of End_C(X): take a
nonzero element annihilating that image on the left, obtained from the
last nonzero power of the image, or take the identity if the image
vanishes. Left composition then kills its whole image but does not kill
an identity component. There is no outgoing first differential there.
Thus this spot survives to page two. A higher outgoing differential is
also impossible, so it is killed from (−a−r,r−1) for some r≥2. That
source is a subquotient of copies of Hom_C(X,X[r−1]).

For the second assertion use the contravariant cohomological functor
Hom_C(−,X[q]). Now p=i, with rightmost column b and q=0. Its incoming
first differential is right composition by the radical entries. A nonzero
right annihilator defeats surjectivity, by the same nilpotence argument.
The only way to kill the surviving entry is a differential from
(b−s,s−1). Finally both 0 and n cannot belong to F by disjointness of
the A-resolution endpoints, proving the upper bound on the diameter.
These arguments only need the target D(Beⱼ) to vanish in C, and the
two spacing conditions remain valid if B has merely finite *left*
regular dimension.

If all groups Hom_C(X,X[q]) vanish for 1≤q≤n−2, F is empty in every
Iⱼ row with j in e. Restriction identifies Kᵇ(add(eA)) with per B,
and these objects correspond to the primitive right B-injectives.
They generate per B as B is Iwanaga–Gorenstein. Therefore eA lies in
thick_A(DA), so each e-supported right projective has finite injective
dimension. The last-projective criterion gives the missing one. If N
is perfect the corner bound applies instead. In dimension two there are
no positive degrees to test. Thus every one-vertex deletion of a
dimension-two counterexample has a non-Iwanaga–Gorenstein corner. In a
counterexample minimal by number of simples among all failures, smaller
corners satisfy symmetry and such one-vertex deletion corners have both
regular dimensions infinite.

The finite filtration and the generation argument over a Gorenstein corner were also obtained independently by Codex. [Restriction to the corner](2026-12-04-170802-gorenstein-corners-and-the-restrictions-of-primitive-injectives.md)

## Gaps anywhere in the positive self-extensions

Retain a nonempty F and a nonperfect X as in the preceding section.
Write m_i for the fA multiplicity at i, set E^q=Hom_C(X,X[q]), and let
L be the nilpotent image of f(rad A)f in End_C(X). Apply the same edge
calculation at every integer q, counting dimensions. In the IG case all
spaces are finite-dimensional and one obtains

    m_a dim(E^q/L E^q) ≤ Σ_{r≥2} m_{a+r} dim E^{q+r−1},
    m_b dim(E^q/E^q L) ≤ Σ_{r≥2} m_{b−r} dim E^{q+r−1}.         (1)

Here the action on the target is shifted when necessary. At either edge
the first differential has image in the subspaces in the denominators,
and all terms killed on subsequent pages are bounded by the total
dimensions of the indicated sources. Since L is nilpotent, the quotients
are nonzero whenever E^q is nonzero. This implication also holds without
Hom-finiteness. Thus from every occupied q there is an occupied q+r−1 for
some r with a+r∈F, and also one using b−r∈F. Iteration from E⁰≠0 gives
unbounded positive self-extensions in which no n−2 consecutive positive
degrees may be missing. Accordingly, for n≥3, the vanishing of any block of
n−2 consecutive positive self-extension groups of ΩᴮᵈN suffices for
symmetry. At n=3 a single vanishing in any positive degree suffices.

There is a further consequence in dimension three if L=0, for instance
when X is a brick in the singularity category. A row with F nonempty
has b=a+2. Removing outer projective columns in C leaves three terms,
and the total object is zero. Hence their two successive maps belong
to a distinguished triangle

    X^{m_{a+2}} → X^{m_{a+1}} → X^{m_a} → ΣX^{m_{a+2}}.

Indeed the upper two-term cone maps to the lower term with zero cone,
and its natural map from the middle term is the displayed differential.
Both maps vanish since all their entries act through L. The middle
object must therefore be zero (with zero first map its map to the
third term is a split inclusion). Consequently m_{a+1}=0 and
X^{m_a}≅(ΣX)^{m_{a+2}}. Counting all indecomposable summands in this
Krull–Schmidt category gives m_a=m_{a+2}, and cancellation gives ΣX≅X.
Thus a non-one-periodic stable brick N cannot occur in a dimension-three
failure with an IG one-deletion corner. The argument treats N as its
object in the singularity category, allowing any perfect direct summands.
The possibility remaining in the stable category is genuine: over
k[t]/(t²), its simple k has one-dimensional self-Ext in every positive
degree, and the nonsplit sequence 0→k→k[t]/(t²)→k→0 realizes the two
end terms with middle term projective. This example concerns a restricted
row, not the regular dimensions of a full algebra.

## A single vertex in higher rank

Having just one Frobenius vertex in arbitrarily high rank has a different
scope from having a Frobenius corner after deleting just one primitive.
Indeed let A be a nonzero connected finite-dimensional algebra and F any
nonzero Frobenius local algebra over the same field. The connected algebra

    Λ = [[F, L], [0,A]],           L=F⊗ₖA

has a vertex algebra F. If id(_A A)=n≥2 and id(A_A)=∞ then the corresponding
dimensions of Λ are again exactly n and infinity. This works with
nonsemisimple F as well as the field.

To check the finite side, describe right modules by (V,X;V⊗_F L→X).
The right projectives are generated by (0,A) and (F,L;id). Restriction
to the A-component sends both to projectives. The new right injective
(DF,0) has pd≤1 by the sequence with middle
(DF,DF⊗_F L;id) and kernel (0,DF⊗_F L), both projective. The old
right injective at an injective A-module I is
(Hom_A(L,I),I;ev), by restriction–coinduction adjunction. Its submodule
(0,I) has the original projective dimension, and the quotient is supported
on F with a free F-component: Hom_A(F⊗ₖA,I)≅DF⊗ₖI. Hence that quotient
has pd≤1 and the old injective has pd≤max(1,pd_A I). Restriction bounds
its dimension below by pd_A I. Taking the maximum gives n exactly. On
the opposite side the old left injectives D(e_jΛ) restrict to D(e_j A),
and restriction again sends all left projectives to projectives. Thus
infinite old left injective projective dimension persists. Connectedness
follows because L has nonzero components at every old vertex. Consequently
excluding all algebras with merely one Frobenius vertex in any rank would
already settle the full conjecture in that dimension.

For an arbitrary IG corner B=eAe and f=1−e with any number of vertices,
finite left regular dimension in A still gives

    D(eAf) ∈ thick_{D_sg(B)}(fAe)

by restricting its finite right-injective projective resolution. Finite
right regular dimension gives the reverse inclusion of generated thick
subcategories, using opposite restriction and k-duality; duality exchanges
the two singularity categories because perfects and bounded injectives
coincide on both sides of IG B. This provides a one-sided obstruction for
any candidate with strictly nested thick subcategories but does not make
a single Frobenius vertex sufficient when many other vertices remain.
