# Isolating one injective simple and every term of its projective resolution

Date: 2026-12-24T13:40:25+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Suppose one knows how to obtain an injective simple of infinite grade.
There could be other objects with similar vanishings over the same
algebra. We construct an algebra over which one can name **all** the
modules with zero positive regular Ext. The construction uses two
vertices with a single arrow and several loops, followed by one sink.
It will also work in the [family selected by a program](2026-12-24-132201-undecidability-of-auslander-reiten-and-the-two-nakayama-conditions.md).

Use left modules unless specified. For a finite-dimensional algebra
R let

    𝒳(R) = { M finite | Ext^i_R(M,R)=0 for all i>0 },
    𝒪(R) = { X bounded finite | RHom_R(X,R)=0 }.

In D_sg(R), the bounded finite derived category modulo perfects, write
ℰ(R) for the full subcategory of objects with **bounded** regular
dual. This is a condition on representatives, unchanged by perfect
cones. The subcategory is thick, meaning closed under shifts, triangles
and summands. For the summand assertion one can also use §2 below.

## 1. Construction and result

Let K be basic with a one-dimensional injective simple left module S
of infinite grade. Write eK=k e for the corresponding right projective
and f=1−e. As before, a basic presentation at the other vertices is
inessential. We have such an input over every field by the
[cycle construction](2026-12-24-104543-an-asymmetric-construction-from-reading-a-cycle-in-two-orders.md).

Take H with first vertex * and second vertex 0. Use one arrow
*→0 and r>dim K loops at 0 with all products of arrows zero.
Let N be the left simple at *, u=e_*, v=1−u. Write T_i for
the simple right H-modules. One can more generally use any H
as in [the tensor criterion](2026-12-24-132039-one-nonzero-tensor-tests-all-finite-projective-dimensions.md#1-statement)
satisfying, at the second vertex,

    rad(e₀H) ≃ T₀^r ⊕ T_*^a              with a≥1.                     (1)

Here r is the radical dimension of the second diagonal. Also
assume N has infinite pd. In the two-vertex choice the first
syzygy is simple at the loops and all higher syzygies repeat
it with growing multiplicities. For the [three-vertex H](2026-12-24-132039-a-fixed-resolution-with-any-enumerable-list-of-tensor-obstructions.md)
these properties hold too: the loops at 0 act as zero on
the new projective's radical, the 0-component of that radical
is nonzero, and all the stated syzygies X(V_n) are nonzero.

Write K₀,H₀ for the semisimple quotients and use

    A=K⊗ₖ H,                 U=S⊠N,                 p=e⊗u,
    V₀=(K₀ ⊠ vH) ⊕ (fK ⊠ H₀),                    V=V₀ ⊕ V₁.

The right A-module V₁ can be zero or **any** finite module
satisfying V₁ ⊗ᴸ_A U=0. Finally take

    B=( A   0 )           with sink idempotent c.
      ( V   k )

Use U also for the inflation to B. The following statements hold.

* U remains a one-dimensional injective simple of infinite grade.
  The complete list of indecomposable nonprojectives in 𝒳(B) is

      U, ΩU, Ω²U, … .

  There are no repetitions. A nonprojective module violates
  Auslander–Reiten precisely when its projective-free part is
  a nonempty sum of copies of **one** term of this list.
* In fact boundedness of RHom_B(X,Bc) alone detects ℰ(B) for
  all bounded finite complexes X. We have equivalences

      Dᵇ(k) ≃ 𝒪(B) → ℰ(B),

  sending k to U and then to its image in the singularity
  category. In particular the only indecomposable module of
  infinite grade is U.
* On the right, every bounded finite complex with bounded
  regular dual is perfect. Thus only projectives have zero
  positive regular Ext on the right.

This applies in the nonmatching case of the program construction:
its additional rows are V₁ of the allowed kind by the tensor
calculation there. In the matching case ℰ(B)=0 on both sides.
Thus that construction can switch between **exactly** Dᵇ(k)
and zero on the left. It is always zero on the right.

## 2. Maps in the singularity category

Here are the facts about ℰ we need. Every object of the
singularity category is a shift of a module by truncating a
projective resolution. Maps of modules there are the colimit
of stable maps after equal numbers of syzygies. Recall the
reason: represent objects by bounded-above projective complexes
with bounded homology. Modulo bounded complexes a chain map
can be taken on the tails, and two maps coincide when the
restrictions agree up to homotopy sufficiently far along.
Indeed a denominator with bounded cone up to homotopy is
invertible up to homotopy on a sufficiently far tail and
brutal truncations with the finite end removed give the
denominators in the other direction. Chain comparison on
each such resolution tail is comparison on its last cokernel,
and maps there through projectives disappear on one more
syzygy. Equivalently this is the usual stabilization formula
for the singularity category.

If Ext¹_R(M,R)=0 then syzygy on stable maps out of M is
bijective. Both sides calculate Ext¹_R(M,ΩN) for target N,
using the covers of N and M. The vanishing lets maps from
ΩM to projectives extend across its cover sequence. Thus for
M∈𝒳(R) maps from M to any module are stable maps already,
and maps to a shift by j>0 are ordinary Ext^j, by dimension
shifting. This applies also after common shifts.

Every object in ℰ(R) becomes such an M after sufficiently
many syzygies. More generally ℰ(R) is the union of the
successive shifts of the stable image of 𝒳(R). Each is
Krull–Schmidt and idempotent complete. Indeed remove projective
summands in the module category, when the remaining factorization
ideal lies in the radical, and use full faithfulness. Every
finite list of objects lies in a common such category. This
proves the asserted splitting and Krull–Schmidt statements.
For boundedness on isomorphic representatives one may just
apply the regular dual along the roofs with perfect cones.

For S as in §1, in D_sg(K) the maps from S to itself consist
of k in degree zero only. The positive ones vanish by injectivity,
the negative ones because there are no maps S→Ω^j S for j≥1
by the embedding in a projective. The same applies to U over A:
tensoring the resolutions gives infinite grade, and the dual
of pA is U. The two summands of V₀ kill U by derived tensor.
Induction to B therefore gives the inflation U, still of infinite
grade by adjunction, still injective by pB=k p. Thus the same
map calculation holds also over B.

## 3. What the two rows see

Take a bounded finite left A-complex X satisfying

    V₀ ⊗ᴸ_A X is bounded.                                               (2)

We will show that in D_sg(A) the object X belongs to thick(U).
One can replace X by a sufficiently high syzygy, allowing
a shift, so that X is an ordinary module with no positive Tor
against V₀. This says

    vX is K-projective,                 fX is H-projective,              (3)

by testing the respective radicals with the two rows.
Consequently for every finite right H-module T all the positive
Tor^H_j(T,X) are sums of S: applying f gives zero. Set

    M=uX=T_* ⊗_H X,                 Z=T₀ ⊗_H X,             J=e₀X.

By (1) and (3) we have

    0 → S^b → Z^r ⊕ M^a → J → Z → 0,             J K-projective.       (4)

The first term is Tor^H_1(T₀,X). The injection splits over
K by injectivity of S. Thus, up to projective summands,

    Z^r ⊕ M^a ≃ Ω Z ⊕ S^b.                                             (5)

There are two distinct uses of this equality. First put
z_i=dim Ext^i_K(Z,K), m_i=dim Ext^i_K(M,K). For i>0,

    r z_i + a m_i = z_{i+1}.

As in the [two recursions](2026-12-24-132039-one-nonzero-tensor-tests-all-finite-projective-dimensions.md#3-a-calculation-at-one-vertex)
successive free covers give z_i≤C (dim K)^i. Since r>dim K
all the z_i and then all m_i vanish. Hence Z and M are in
𝒳(K).

Second, count the indecomposable summands **outside the shifts
of S** in ℰ(K), using §2. The count for Z is unchanged by
syzygy, so r>1 and a>0 in (5) force the count to be zero for
both Z and M. In particular M is stably a sum of syzygies of
S with nonnegative indices. Indeed a summand S[j] for j>0
would give a nonzero map M→S[j], whereas Ext^j_K(M,S)=0 by
injectivity. Thus we may pick an actual map

    ⊕_j (Ω^j S)^{m(j)} → M                  (j≥0)

giving an isomorphism in D_sg(K). All sums here are finite.

## 4. Recovering the whole module from its first vertex

For X as in (3), restriction to the first vertex gives an
isomorphism

    RHom_A(U,X) ≃ RHom_K(S,M).                                         (6)

Indeed the natural map to the first-vertex quotient
X→M⊠N has kernel supported on v. It has no maps from U in
any degree: in the tensor of resolutions of S and N, first
take cohomology in the S direction, with all targets finite
K-projectives by (3). The first-quadrant calculation is
valid without a finite pd assumption. Adjunction with the
first-vertex quotient gives (6), as restriction X↦uX is exact
and its right adjoint sends M to M⊠N.

Restriction takes A-projectives to K-projectives and U to S.
For j>0 the maps Ω^j U→X in D_sg(A) are the degree j maps
in (6), by §2. At j=0 no maps from U through projectives
are nonzero, and similarly for S. Thus the chosen isomorphism
at M lifts to a singular morphism

    ⊕_j (Ω^j U)^{m(j)} → X.

Its cone satisfies (2), which is closed under triangles and
unchanged by perfect modifications. Its restriction to u
is perfect over K. Its restriction to v is also perfect by
(2), so it is perfect on restriction to K.

Any such cone is perfect over A. This last assertion is
exactly [§§3–4 of the tensor test](2026-12-24-132039-one-nonzero-tensor-tests-all-finite-projective-dimensions.md#3-a-calculation-at-one-vertex):
pass to a high syzygy so restriction to K is projective
and f times the module is H-projective. These are (5) and
(6) of that proof, the only inputs for the induction on
vertices. It follows that the displayed morphism is an
isomorphism. This proves the assertion after (2).
In using a cone in the singularity category, both restrictions
are well-defined there and (2) is tested on a representative,
or by applying the derived tensor modulo bounded complexes.

## 5. Passing to the sink

For a bounded finite B-complex Y with old restriction X, mapping
to Bc tests the dual of the cone of V ⊗ᴸ_A X→cY by the
[induction triangle](2026-12-24-132201-undecidability-of-auslander-reiten-and-the-two-nakayama-conditions.md#3-what-happens-at-the-sink).
Consequently boundedness of those maps gives (2). Restriction
to the old vertices is an equivalence on singularity categories
by the same triangle or by inflation modulo perfects as in that
note. Thus the image of Y is in thick(U), by §§3–4. Conversely
U has zero regular dual over B. The condition on Bc and the
condition on B are thick in the singularity category and both
hold throughout thick(U). These subcategories therefore coincide
with thick(U). Since the graded maps from U to itself are just
k, every object there is a finite sum of shifts of U: cones
reduce to cones of matrices over k. This gives Dᵇ(k).

For the statement on 𝒪(B), the singularity functor is fully
faithful on complexes with zero regular dual. Indeed they have
no maps to perfects in any degree, so mapping out of them sends
every denominator to an isomorphism. Thus the embedding is an
equivalence onto thick(U) since U and its shifts and sums are
already in its image.

For modules in 𝒳(B) repeat the last part of §3, ruling out
positive shifts of U by injectivity. The stable embedding of
§2 is fully faithful and the actual Ω^j U have no projective
summands. Such a summand in a syzygy would split inside the
radical of the preceding projective by vanishing of first
Ext into projectives. Hence the displayed list in §1 is exact.
Moreover for j,l≥0 and i>0 the maps give

    Extⁱ_B(Ω^j U, Ω^l U) ≃ k if l=j+i, and zero otherwise.

This proves the assertion about Auslander–Reiten witnesses.

## 6. Why the other side always has zero category

We strengthen [the opposite test](2026-12-24-133114-detecting-both-regular-duals-when-the-tensor-is-nonzero.md#2-testing-the-other-side).
Here K₀ ⊠ vH alone suffices for that test, since pd_H N=∞.
In the notation there take the minimal complex L of left
H-projectives in homological degrees ≤0. At all sufficiently
negative indices n its homology consists of copies of N.
Choose a fixed index m in that tail. For any n≤m the truncation
argument of [the window observation](2026-12-24-133114-detecting-both-regular-duals-when-the-tensor-is-nonzero.md#1-an-elementary-observation-about-complexes-of-projectives)
splits off **all** the injective homology groups in [n,m],
after retaining degrees ≥n−1 and taking homological truncation
at m. Tensor with H₀. It gives

    |H_m(H₀ ⊗_H L)| ≥ ∑_{i=n}^m c_i dim Tor^H_{m−i}(H₀,N),

where H_i(L)=N^{c_i}. Each Tor on the right is nonzero by
infinite pd and minimality, and the left hand side is finite
and independent of n. Hence only finitely many c_i can be
nonzero on this tail. The rest of the argument in the opposite
test now applies: exactness on the negative tail makes L stop,
by the diagonal loop counts, and after one right syzygy over
B the old resolution is tested by V. This proves the right
assertion regardless of any matching condition.
