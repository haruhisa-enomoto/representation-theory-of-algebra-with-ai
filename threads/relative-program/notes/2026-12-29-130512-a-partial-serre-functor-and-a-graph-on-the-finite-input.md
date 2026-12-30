# A partial Serre functor and a graph on the finite input

Date: 2026-12-29T13:05:12+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let T be finite deflation-closed with hull B and injectives I of B
as in [the two defect classes](2026-12-29-125106-two-torsion-classes-on-a-finite-deflation-closed-subcategory.md).
Use the [two embeddings](2026-12-29-125106-two-embeddings-and-every-subsequent-deletion.md)
in A=mod T, with contravariant modules and Artin duality D. Thus

    Ψ : F₁ ≃ W

is exact, F₁ is the Serre subcategory of modules vanishing on I,
and W is wide. Its values make sense without enough projectives in
B or an ambient AR hypothesis.

## 1. The two sides of the same resolution

For N∈F₁ take any presentation of DN in the covariant modules.
Its differential is induced by an inflation a→b in T. Complete to

    a → b → c,        a,b,c in T.

Write P_x=T(−,x) and I_x=D T(x,−). With M=ΨN we have

    P_a → P_b → P_c → M → 0,             0 → N → I_a → I_b → I_c.   (1)

These sequences are exact up to the unspecified ends. Thus for
every X in A,

    D Ext¹_A(M,X) ≅ Ext¹_A(X,N).                                     (2)

Both groups are the dual of the middle cohomology of

    X(c) → X(b) → X(a).

Naturality follows by lifting maps to squares and completing them
to morphisms of conflations. This is [the finite-type defect calculation](2026-12-16-111738-equidistribution-from-two-serre-subcategories-and-first-extensions.md#2-why-these-three-supports)
on T. The input T need not itself carry the ambient conflations as
an extriangulated structure. In particular W need only be wide.

If B is exact, (1) is exact also at the two unspecified ends after
adding zero. One obtains all three dualities

    D Extⁱ_A(M,X) ≅ Ext²⁻ⁱ_A(X,N)      for 0 ≤ i ≤ 2.                 (3)

Equivalently Ψ⁻¹ on W is the derived Nakayama functor shifted by
−2. This means precisely that the finite projective resolution of M
is sent termwise by P_x↦I_x to a complex with sole cohomology N
in degree −2. Its inverse on F₁ is computable by the inverse
operation on injective resolutions. In particular these operations
do not require finite global dimension of A.

More generally the derived Nakayama equivalence between bounded
complexes of projectives and of injectives, shifted by −2, identifies
the full thick subcategories of Dᵇ(A) with cohomology in W and F₁
respectively, and is t-exact there. Indeed wideness makes the indicated
subcategories thick by cohomology sequences. Truncation builds them
from the two classes by cones. All objects on the first side are
perfect and all those on the second side have bounded injective
resolutions. The termwise equivalence and (1) therefore suffice.
This concerns subcategories of Dᵇ(A), with no assertion of derived
fullness of the inclusions of the two abelian categories.

## 2. What information beyond T and I is needed?

Here B may be extriangulated. On objects Ψ is recovered from the
additive category T, the subset I and the partial suspension on
T∩S(0). Here S(0) denotes the objects admitting an inflation into
zero and Σa is the third term of a→0→Σa.

Indeed remove split contractible pairs from (1) on the injective
side. The kernel of P_b→P_c need only be the image of P_a. But
in the reverse calculation the cokernel of P_b→P_c is determined
by the first three terms of a minimal injective resolution of N
up to projectives. To see this directly, make I_a and I_b minimal
by splitting off identity pairs, using injective envelopes. Then
I_c can have extra summands hit by zero. On the projective side
the corresponding summands of P_c split off M. Thus if N is
indecomposable and noninjective, M is also indecomposable and
nonprojective by (2), and one just uses the minimal resolution.
This is the inverse higher translation τ₂⁻ on these objects.

An indecomposable injective of A in F₁ is I_a with B(a,I)=0.
Equivalently a belongs to S(0), by the injective test. Now the
conflation with middle zero gives

    Ψ I_a = P_{Σa}.

This accounts for all remaining types. In the exact case the
partial suspension contributes nothing. In both cases the rule
is on isoclasses, so no choice of comparison maps in resolutions
is needed.

## 3. The entire sequence of boundary sizes by distances

Write S_x for the contravariant simple at x∈ind T. On this finite
vertex set draw

    x → y   with multiplicity [Ψ S_y : S_x]         for y outside I. (4)

There are no arrows into I. An arrow is also characterized by y
being a summand of σx, where σ is relative AR translation. Indeed
Ψ S_y is obtained by restriction along σ, so evaluate at x. The
multiplicities in (4) are composition multiplicities, allowing
different residue rings.

**The deletion number of x is its directed distance from I**,
infinite for the vertices never deleted. To prove this let Fⱼ
be the Serre category on the vertices remaining after j steps.
By the [iteration theorem](2026-12-29-125106-two-embeddings-and-every-subsequent-deletion.md),
Fⱼ₊₁ consists of the objects of F₁ whose image lies in Fⱼ.
Thus y survives the next step precisely if it is outside I and
every predecessor survives the previous step. This is the distance
rule. On the unreachable vertices Ψ is an autoequivalence, so each
has one predecessor there with multiplicity one and the induced
graph is a union of cycles. In particular after determining the
injectives I, even the infinite-type problem needs only **one
finite graph** for the successive boundary numbers of T.

For exact B and a split basic T over a field, the graph can also
be computed numerically if the Cartan matrix C is nonsingular.
Put C_{xy}=dim T(x,y), with columns giving the projectives. If
v records the alternating multiplicities in the injective resolution
of S_y from (1), the columns of Cᵗ give the injectives. Thus

    e_y = Cᵗv,                [Ψ S_y] = C v = C(Cᵗ)⁻¹ e_y.

Only columns outside I are used. Without nonsingularity use the
actual resolution. In particular these columns of the negative
inverse Coxeter transformation, with Coxeter matrix −CᵗC⁻¹, are
nonnegative integral.

## 4. One small example

Take ordinary representations of 1→2 and T the whole category.
The three indecomposable types are S₁, S₂ and P=(k→k) with identity
arrow. Here the subscripts on S denote quiver vertices. Injectives
are S₁,P and projectives are P,S₂. Only S₂ remains on the first
side after deletion. Its minimal radical map to T gives the sequence

    S₂ → P → S₁.

Formula (1) sends the functor simple at S₂ to that at S₁.
The graph consists of the arrow from S₁ to S₂ and the isolated
vertex P. Thus the two successive boundary numbers are 2,1.
The two embeddings differ even in this example.
