# One new vertex prescribes the cohomological support of every complex of infinite grade

Date: 2026-12-24T11:36:28+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Take a finite-dimensional k-algebra A and write 𝒪(A) for the
bounded finite complexes X of left modules with RHom_A(X,A)=0.
Write w(A) for their minimum nonzero-object width, with w=∞
when 𝒪=0, as in [the tilting construction](2026-12-24-113424-successive-tilts-separate-complexes-modules-and-simples-of-infinite-grade.md).
We use one sink in the convention of [the approximation
calculation](2026-12-24-022416-making-a-specified-approximation-problem-intrinsic-by-adjoining-one-sink.md).

## 1. Choosing the support

Choose any polynomial

    p(t)=1 + ∑_{j≥0} a_j tʲ,              a_j nonnegative integers.

There is an ordinary algebra B adding one vertex to A and a
triangle equivalence 𝒪(A)→𝒪(B) carrying the polynomial

    h_X(t)=∑_i dim Hⁱ(X) t^{−i}

to p(t) h_X(t) for every object. In particular

    w(B)=w(A)+deg p.

The two singularity categories separately, and also the bounded
derived category modulo projectives and injectives, are unchanged
up to equivalence. The number of simple modules increases by one.
The Loewy length increases by at most one.

Use

    B = ( A   0 ),              V = ⊕_{j≥0} W_j^{a_j},
        ( V   k )

where W_j is the j-th cosyzygy of the right regular module, using
its minimal injective resolution. In particular W₀=A. One can
add an arbitrary finite injective right summand to V without
changing the assertion. Let e,f select the first and second
diagonal entries. A left B-object is a pair X,Y with a map
V ⊗ᴸ_A X→Y, where Y is a k-complex. As in
[the line of injectives](2026-12-24-113424-successive-tilts-separate-complexes-modules-and-simples-of-infinite-grade.md#2-a-line-of-injectives),
mapping into Bf forces this map to be invertible for every
object of 𝒪(B). Mapping into Be then gives the condition
X∈𝒪(A). Conversely every such X has

    W_j ⊗ᴸ_A X ≃ X[j]                      over k

by the injective resolution, since all its injective terms
give zero. Thus the derived induction Be ⊗ᴸ_A − is bounded
on 𝒪(A) and gives the equivalence, with inverse restriction.
This proves the polynomial formula.

For the left singularity category use restriction, and for the
quotient by projectives and injectives also use that DV belongs
to thick(A⊕DA), as follows by dualizing the defining sequences.
These equivalences are the ones in the approximation calculation.
On the right use inflation M↦(M,0). It is fully faithful
on the derived categories, sends projectives to projectives
and preserves their radicals. Stable maps are unchanged since
all maps from fB to (M,0) vanish. The syzygies of an inflated
module are the same inflated syzygies. Taking stable maps
after arbitrarily many common syzygies therefore proves full
faithfulness in the singularity category. Every first right
syzygy is supported at e since a projective cover is invertible
at f. This proves density. These equivalences lift to the
natural enhanced quotients by the same exact functors. Finally
the radical has entries rad A and V and its m-th power for
m≥1 has entries radᵐ A and V rad^{m−1}A.

By [the stable category formula](2026-12-24-112944-a-stable-category-of-finite-projective-dimension-detects-complexes-of-infinite-grade.md) this is also
a prescription on finite right modules M of finite pd with
Extⁱ(Tr M,A)=0 for i>0. Up to projectives these categories are
equivalent for A and B: the lowest cohomology degree of each
corresponding complex is unchanged. Under the equivalence
the polynomial

    ∑_{i≥0} dim Extⁱ⁺¹(M,A) t^{−i}

is multiplied by p(t), and the pd of each nonprojective
object increases by deg p. In particular take as A an algebra
with a simple of infinite grade, available over every field
by [the cycle example](2026-12-24-104543-an-asymmetric-construction-from-reading-a-cycle-in-two-orders.md). Starting with that
simple shifted by −deg p gives an indecomposable of positive
finite projective dimension deg p+1 whose positive regular
Ext dimensions are the coefficients of p in reverse order,
times the dimension of the simple. Indeed the stable category
equivalence preserves indecomposability, and one takes the
projective-free representative. This realizes any prescribed
finite list of nonnegative dimensions starting and ending
with a positive entry when one starts with a one-dimensional
simple.

## 2. Removing the category altogether

There is also a choice of one sink making both categories of
complexes of infinite grade zero, still preserving both
singularity categories. Take V=A/rad A as a right module.
If V ⊗ᴸ_A X is bounded, a minimal projective resolution of
X is bounded by testing its tops. Thus a left X as above is
perfect, hence zero.

On the right, for a bounded finite B-object Z write Y=Zf
and W=cone(Y ⊗ₖ V→Ze). There is a triangle

    Y ⊗ₖ fB → Z → (W,0) → .

If Z has infinite grade then RHom_A(W,A)=0 by mapping to
eB. Mapping to fB gives

    RHom_A(W,V) ≃ D Y[−1].

In particular this is bounded, so W is perfect by mapping
its minimal resolution into the semisimple quotient. Hence
W=0 and Y=0, proving the assertion. The equivalences on
singularity categories in §1 did not use the choice of V.

This exhibits a limit of using just the two singularity
categories. It also explains the role of qDA in
[the three tests](2026-12-24-112944-a-stable-category-of-finite-projective-dimension-detects-complexes-of-infinite-grade.md#5-identifying-the-objects-in-the-singularity-category).
If 𝒪(A)≠0, one can either preserve it with an arbitrary
change of minimum width, or remove it altogether while
retaining both singularity categories. For the latter
operation we do not assert preservation of the quotient
by projectives and injectives or of finite left regular
injective dimension.

## 3. Using the construction on the opposite side

One preservation fact will be useful. Every **right simple**
T of infinite grade over A stays simple of infinite grade
on inflation to the right over B in §1 **when no injective
summand is added**. In fact RHom_{Aᵒᵖ}(T,W_j)=0 for every
j. This holds at j=0 by assumption. Each injective term of
the minimal resolution of the right regular module has no
maps from T, since the differentials of the resolution kill
the socles and the regular Ext groups vanish. The assertion
follows successively from the cosyzygy sequences. Now use
the same resolution for (T,0) and restrict B on the right
to obtain the two targets A and V. This proves the fact.

Consequently the width on one side can be forced arbitrarily
large while a given simple of infinite grade on the other
side remains a simple of infinite grade. The use of minimal
injectives here concerns the simple, not the support formula.
