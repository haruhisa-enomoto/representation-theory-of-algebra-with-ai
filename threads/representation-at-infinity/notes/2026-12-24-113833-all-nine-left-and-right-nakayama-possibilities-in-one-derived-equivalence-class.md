# All nine left and right Nakayama possibilities in one connected derived equivalence class

Date: 2026-12-24T11:38:33+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Fix any field k. Say that a bounded finite complex X has
infinite grade over a finite-dimensional algebra A if
RHom_A(X,A)=0. Write 𝒪(A) for these complexes on the left and
w(A) for their minimum nonzero-object width (∞ if none).
Use Aᵒᵖ for the right-hand versions.

**Theorem.** For any r≥1 there are connected ordinary algebras
G_{ij} over k in a single derived equivalence class, indexed by
0≤i,j≤r+1. Their left behaviour is given by the following
table. The right behaviour is given by the **same table with
j in place of i**, independently.

    index     minimum width     Strong Nakayama     Generalized Nakayama
    i<r           r−i                 true                   true
    r              0                  false                  true
    r+1            0                  false                  false

Here Strong Nakayama asks that no nonzero module have infinite
grade, and Generalized Nakayama that no simple have infinite
grade. For the latter use Ext from simples to test the terms
in the minimal injective resolution of the regular module.
The two truth values are for the individual algebra on the
specified side.

Moreover **every** algebra in the table has a nonprojective
finite module N with

    Extⁱ(N,N⊕regular)=0                  (i>0)

on each side. In particular the pair of affirmative Nakayama
answers on both sides is compatible with failures of
Auslander–Reiten on both sides over that same connected algebra.

Adjacent horizontal or vertical steps are induced by ordinary
tilting modules of projective dimension at most one on the
appropriate side. The minimum positive projective dimension of
an ∞-torsionfree **right** module is one more than the left
width in the table, and conversely, by the
[stable category formula](2026-12-24-112944-a-stable-category-of-finite-projective-dimension-detects-complexes-of-infinite-grade.md).

## 1. Make room on the other side

We first construct a chain R₀,…,R_{r+1} realizing the left
table, such that every term satisfies

    w(R_iᵒᵖ) ≥ r+2.                                                     (1)

We also keep a distinguished primitive idempotent p_i, with
the corresponding left projective unchanged under the tilts.
There will be a nonzero exceptional X_i∈𝒪(R_i) of the indicated
minimum width, with p_i X_i acyclic, and X_{r+1} will be a
simple module. Exceptional means the graded self-maps are
just k in degree zero.

Start with a connected A₀ with a one-dimensional exceptional
left simple S of infinite grade. Use the
[cycle construction](2026-12-24-104543-an-asymmetric-construction-from-reading-a-cycle-in-two-orders.md) at proved/agent status
and take the block supporting that simple. Choose a primitive
idempotent p for a different simple. Such a simple exists
since a unique simple would occur in the socle of the
regular module.

Apply [the one-vertex construction](2026-12-24-113628-one-vertex-prescribes-the-support-of-all-complexes-of-infinite-grade.md#3-using-the-construction-on-the-opposite-side)
on the **right**, using p(t)=1+t^h for h=3r+4, with minimal
injectives. Then w on the right is at least h and S remains
simple of infinite grade on the left. It remains exceptional
by its unchanged left projective resolution. If the row in
that construction is zero one may simply omit the extra
vertex, since the width bound holds already. Otherwise
the new algebra is connected by the nonzero link. Call this
algebra A. The old idempotent p still kills S.

Apply the [line and the final tilt](2026-12-24-113424-successive-tilts-separate-complexes-modules-and-simples-of-infinite-grade.md)
to A on the left with parameter r, giving R_i=B_i in that
notation. This proves all the assertions on the left. For the
X_i take the images of J S. The functors are fully faithful
on the required objects, and the unchanged old projectives
read precisely S. In particular p_i X_i is acyclic. At every
step the tilting module contains the projective R_i p_i as
a summand and the new projective p_{i+1} is the one for that
summand. The left tilts of the line theorem have this
property for every old projective. Connectedness holds first
because the line is connected and V≠0. It persists under
derived equivalence: a product decomposition induces an
orthogonal decomposition of the perfect category and hence
of its old generator, which would split the old algebra.

Here are the width bounds on the right. At R₀ the triangular
algebra has diagonals A,C, with C of global dimension r and
entry V as in the line construction. Use the two block
idempotents e,f. If Z is a nonzero bounded right object of
infinite grade, set

    W=cone(Zf ⊗ᴸ_C V → Ze).

There is a triangle from Zf ⊗ᴸ_C fR₀ to Z to the inflation
of W. Mapping to eR₀ gives W in 𝒪(Aᵒᵖ), and W cannot be
zero since then mapping to fR₀ would force Zf=0 too. If Z
has cohomology in [a,b], W has cohomology in [a−r−1,b],
by the global dimension bound and the cone. Consequently
w(R₀ᵒᵖ)≥h−r−1.

Each tilt costs at most one further degree on the opposite
side. In detail, if T is the left tilting module over R and
R'=End_R(T)ᵒᵖ, it also has projective dimension at most one
as a right R'-module. Apply Hom_R(−,T) to the coresolution
of R by two terms from add T, which is the exchange sequence
together with the unchanged summands in the line construction.
The right-hand equivalence from R' back to R is RHom_{R'ᵒᵖ}(T,−).
It increases width by at most one and preserves the category
of infinite grade since it preserves perfects. This proves
(1) by subtracting r+1 once more.

## 2. Joining two chains

Put L=R_i and H=R_jᵒᵖ, with p=p_i and q=p_j in the indicated
algebras. Use the triangular algebra

    G_{ij} = ( L          0 ),       M=Hq ⊗ₖ pL.
             ( M          H )

It is connected by the nonzero bimodule. Both sides of M
are projective. For a left object Z=(X,Y,a) with structure
map a:M ⊗_L X→Y, let W=cone(a). The induction triangle is

    (X,M ⊗_L X,1) → Z → (0,W) → .

If Z has infinite grade, mapping to (0,H) shows that W has
infinite grade over H. If Z has width ≤r then W has width
at most r+1 if nonzero, contradicting (1). In this range
Z must therefore be induced from X. For an induced object
the condition of infinite grade is exactly that on X, by
adjunction. Induction preserves width since M is projective
on the right and the old part is X.

This gives the stated minimum, attained on the object induced
from X_i of §1. Since p X_i is acyclic, the new component
vanishes there. Thus the simple still occurs at i=r+1,
and the object of minimum width remains exceptional for
every i. In the other direction a simple of infinite grade
would have to be induced, and its old component would itself
have to be a simple of infinite grade since the new component
is a submodule. This proves exactly the left table. Taking
opposites interchanges the two indices, giving the right
table and the distinguished exceptional objects there too.

## 3. The derived equivalences

For a step from L to L' use its left tilting module T. Over
G=G_{ij} take the induction of T from L and the induction of
the regular H-module, and take their sum. Both inductions
are exact and preserve projectives, so the projective dimension
is at most one. Generation follows by inducing the two
generators. In one crossing all maps vanish by adjunction,
and in the other they are computed by the ordinary module

    M ⊗_L T ≃ Hq ⊗ₖ pT.

The two diagonal calculations are unchanged, proving tilting.
As a right L'-module pT=Hom_L(Lp,T) is projective, exactly
p' L' for the distinguished summand at the next step. Thus
the opposite endomorphism algebra is the stated G_{i+1,j}.
The other steps use opposites. This proves the derived
equivalence assertion.

## 4. Auslander–Reiten on every entry

Here is the elementary consequence of an exceptional object
of infinite grade used in the theorem. Shift it to cohomology
in degrees ≥0 and write P for a bounded above minimal
projective resolution of it. Put N=coker(P⁻¹→P⁰). Then N
has the projective resolution ending in P⁰ with terms Pˡ
for l≤0. Its positive regular Ext vanishes by exactness of
the dual of P. In the triangle

    P^{>0} → X → N → ,

the first object is the finite subcomplex in strictly
positive degrees. Thus N is nonperfect since X is nonzero
of infinite grade. For i>0,

    Hom(N,N[i]) ≃ Hom(X,N[i]) ≃ Hom(X,X[i]) = 0.

The first comparison uses that P^{>0} has no maps into
N[i] or N[i−1]. The second uses infinite grade. This proves
the last assertion on both sides, without needing the
exceptional complex itself to be a module.
