# One hundred possibilities for left and right homological vanishing

Date: 2026-12-24T15:34:16+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use finite modules over a finite-dimensional algebra A. All tests
are on one side at a time. Use these conventions on the left.

* WG, weakly Gorenstein. If Extⁱ(M,A)=0 for i>0 then M is
  Gorenstein-projective, a cycle in a doubly infinite exact
  complex of finite projectives which stays exact on applying
  Hom(−,A).
* GARC, generalized Auslander–Reiten. For n≥0, if
  Extⁱ(M,M⊕A)=0 for i>n then pd M≤n.
* ARC, Auslander–Reiten. This is the case n=0.
* SNC, Strong Nakayama. If Extⁱ(M,A)=0 for i≥0 then M=0.
* GNC, Generalized Nakayama. This is the SNC test on simples.

Call an algebra CM-free on a side if the only finite
Gorenstein-projectives on that side are projectives.

**Theorem.** Over each field there are connected algebras,
CM-free on both sides, realizing every combination allowed
by the two chains

    WG ⇒ GARC ⇒ ARC,                   WG ⇒ SNC ⇒ GNC                  (1)

on **each side independently**. This gives ten possibilities
on one side, hence one hundred in total. They can be taken
with the same number of simples, the same left singularity
category, and the same right singularity category, up to
triangle equivalence on each side.

The CM-free hypothesis in this assertion matters for WG ⇒
GARC. Under that hypothesis, WG gives projectivity of
Ωⁿ M in the GARC test, and of M in the SNC test. No
projective except zero has zero regular dual. This proves
all the necessary implications in (1).

One further result of the proof concerns symmetric algebras.
For them the three pairs of answers allowed by GARC ⇒ ARC
can be produced by the same construction over every field.
In the middle case there is a simple whose only nonzero
positive self-extension group is one-dimensional in degree
two, but **every** nonprojective has a positive self-extension.

## 1. Three small inputs

Take C to be the product of the following algebras.

1. The field k, with its simple T₁.
2. The two-cycle 0→1→0, killing the path of length two
   from 0 to 0, with T₂ the simple at 0.
3. The two-cycle with one loop added at 1, killing all
   paths of length two, with T₃ the simple at 0.

For i=1,2,3 take the right projective W=(1−e_i)C where
e_i is the idempotent of the specified vertex of that factor.
The test W⊗ᴸ_C X=0 selects exactly the full subcategory
𝒟_i of Dᵇ(C-mod) with cohomology sums of T_i. There is
no loop at a selected vertex. The following is the
distinction that matters, writing H^s(X,X)=Hom(X,X[s]).

    i   Nonzero X in 𝒟_i
    1   T₁ has no positive self-maps.
    2   Every X has a positive self-map, but T₂ has none past 2.
    3   Every X has self-maps in every sufficiently high degree.

For i=2 use the indecomposable projectives P₀,P₁ with bases
the nonzero paths starting at the respective vertices. We
have rad P₀=T at 1 and rad P₁≃P₀. Thus T₂ has minimal
resolution P₀←P₁←P₀, with the rightmost term in degree
−2. It has self-Ext k in degree 2 and zero in degree 1.
The factor has global dimension two. For X with extreme
nonzero cohomology degrees l,u we get

    H^{u−l+2}(X,X) ≃ Ext²_C(H^l X,H^u X) ≠ 0.                            (2)

In fact the truncation triangles remove the source in
degrees ≥l+1 and the target in degrees ≤u−1. Each discarded
pair has maximum possible map degree ≤u−l+1, by further
truncation into stalks and the dimension bound. The long
exact sequences at degrees u−l+2 and u−l+3 give (2).

For i=3 we give details since the assertion involves
**all** complexes. Put T=T₃. Its derived endomorphism
algebra is quasi-isomorphic to the dg algebra

    E=k⟨x₂,x₃,x₄,…⟩,             |x_n|=n,               d=0.            (3)

Indeed in the minimal resolution of T the projectives in
degree −j are indexed by paths of length j starting at 0
in the quiver before imposing the relations. The differential
removes the last arrow and uses it between the projectives.
This is exact by radical square zero. A returning path of
length n gives a degree n chain map, deleting that prefix
when present, zero otherwise, with sign (−1)^{n(j−n)} on
the term in degree −j for j≥n. The signs give the chain
map rule at adjacent terms. Each composition gives, up to
sign, the map for concatenated prefixes. The first returns
are unique in each length n≥2, namely go to 1, use n−2
loops and go back to 0. Sending the generators in (3) to
their maps gives a quasi-isomorphism, since composing into
T computes cohomology and yields the basis indexed by all
returns.

Every X in 𝒟₃ is obtained by shifts, finite sums and cones
from T, by truncations. Hence it is represented over E by a
finite free graded right module with differential of degree
one, with maps computed up to dg homotopy. To see this
directly tensor successively built free modules with the
resolution just used, via (3). This preserves the Hom
groups between shifts of free generators by (3), hence
between their iterated cones by the triangle sequences.
It also reaches every required cone by that fullness.

Cancel any nonzero scalar entry of the differential by a
change of homogeneous basis and removal of a contractible
pair. Indeed such an entry joins two different generators,
and one can replace the target by the differential of
the source. This gives a free two-generator contractible
submodule with graded free quotient. The quotient is a
homotopy equivalent module, since a graded splitting can
be corrected to a chain splitting using the contraction.
After finitely many cancellations all entries lie in the
augmentation ideal. They involve only a finite set of x_n.
They must strictly lower the degrees of the free generators
since all positive degrees in E are ≥2.

If X≠0 there is still a generator. Send one of largest
degree to one of smallest degree times x_n, and all others
to zero. This is closed, since the first has no incoming
and the latter no outgoing differential. For n large this
map cannot be a boundary. Every word in a boundary contains
at least one letter from the finite set in the differential.
The degree of our map is n plus a fixed constant. This
proves the last row and completes the calculation.

## 2. How to use the inputs

Use the [selection theorem](2026-12-24-152915-selecting-the-category-of-exceptions-by-an-enumerable-list-of-maps.md)
with just the test W from §1. Take the three choices
L=∅, {0}, {1} in formula (1) there. Keep its K,A fixed.
Here and below write 𝒪 for the bounded objects whose
derived regular dual vanishes, and ℰ for singular objects
whose regular dual is bounded. On the left of the output B,

    𝒟_i ≃ 𝒪(B) ≃ ℰ(B).

On the right ℰ is zero. Modules with zero positive regular
Ext, up to projectives, correspond on the left to X with
JX nonnegative in cohomology. Stable Hom and all positive
Ext on these modules are their derived Hom in 𝒟_i. Every
object becomes eligible by sufficiently many shifts [−1].

All the algebras B are CM-free on both sides. More generally
if 𝒪→ℰ is onto, a Gorenstein-projective module corresponds to
a nonnegative Z in 𝒪, and every Z[j], j≥0, must also be
nonnegative. Indeed each such shift is represented singularly
by a further cycle of its complete resolution, and the
projection on 𝒪 is fully faithful. Thus Z=0 and the module
is projective, by the stable identification. Consequently
WG on the left now fails whenever 𝒟_i≠0.

The two independent tests give the tables

    i       GARC     ARC           L          SNC     GNC
    1        no       no           ∅           no      no
    2        no       yes          {0}         no      yes
    3        yes      yes          {1}         yes     yes

Indeed the ARC test uses exactly the positive self-maps of
§1. For GARC, a sufficiently shifted T₁ or T₂ gives a
module of infinite pd with only finitely many degrees of
nonzero positive self-Ext. Conversely take M with the
vanishing in GARC for i=3. Then Ωⁿ M has zero positive
regular Ext and eventually zero self-Ext. In detail first
shift the source to Ωⁿ M, then use the short exact
syzygy sequences in the target, since all positive regular
Ext from this source vanish. The last row of §1 therefore
forces Ωⁿ M projective.

For the Nakayama tests, a module in 𝒪 must come from an
X concentrated in degree zero by restriction to A. For
L=∅ we have the simple JT_i. For L={0} the image of
every nonzero X of degree zero has a nonzero proper
submodule at the extra vertex. For L={1} there is also
cohomology in degree −1, so there is no nonzero module
in 𝒪. This proves all nine rows combined. The tenth
possibility, all affirmative, is given by W=C, so ℰ=0
on both sides. We can take L empty in this case.

For the symmetric assertion use the same three W in
the symmetric part of the selection theorem. Outside
a=0 all high self-extension groups are nonzero for
nonprojectives. Within a=0, every nonzero stable object
has data (X,ξ) with X nonzero in 𝒟_i. High self-maps
agree with those of X. In case 2 the group in (2) lifts
onto the stable self-maps in the sense that reduction
onto that group is surjective. The possible obstruction
is dual to H^{−(u−l+2)−2}(X,X), zero since there are no
self-maps below l−u. Thus ARC holds in cases 2,3.
The inflated simple T_i has the same positive self-Ext
as before, giving both negative answers in case 1 and
the GARC failure in case 2. These modules are nonprojective
by the stable description. Every finite-pd module over
a symmetric algebra is projective, so the high-degree
claim for case 3 proves GARC there.

## 3. Join two independent choices

Take L to be any of the ten ordinary algebras in §2,
reusing the letter, and take H to be the opposite of
another. As in the [joining construction](2026-12-24-113833-all-nine-left-and-right-nakayama-possibilities-in-one-derived-equivalence-class.md#2-joining-two-chains)
use the algebra

    G = ( L   0 ),                   U=Hq⊗ₖpL
        ( U   H )

with p,q nonzero old idempotents supported away from the
marked simple S in the K factor, for instance (1−p_K)⊗1
where p_K K=k p_K gives S. They kill the respective
images of J in the sense of acyclic restriction.
The bimodule is projective on both sides and nonzero, so
G is connected.

Any bounded left complex Z has an induction triangle

    I X=(X,U⊗_L X,1) → Z → (0,F) → ,

for X its left component over L, and F the cone of the
structure map. Mapping into (0,H) tests precisely F
against H. If Z has bounded regular dual then F is
perfect since ℰ(H)=0. If Z has zero regular dual then
F=0, since a perfect complex is detected by its regular
dual. By adjunction I X has bounded or zero regular
dual exactly when X does. Thus I identifies 𝒪(L) with
𝒪(G) and ℰ(L) with ℰ(G). On 𝒪(L) the H-component vanishes,
by the choice of p. This preserves ordinary modules,
simples and the full nonnegative condition. The same
argument on the right uses q and Hᵒᵖ. This proves that
the tables and CM-freeness carry over independently.

Finally the singularity category on the left is the
product of those of L,H. Indeed both inductions have
the respective restrictions as right adjoints, all
preserve perfects, and on one crossing the restriction
is zero while on the other it gives U⊗_L X, a perfect
complex over H. Both adjunctions therefore give zero
cross maps in every degree, and the induction triangle
splits in the quotient. Likewise on the right. The sink
step in §2 kept both singularity categories fixed and
added just one simple. This proves the last assertions
of the theorem.
