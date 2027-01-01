# A corner test using one syzygy and selected right simples

Date: 2027-01-01T03:38:07+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Statement

Let Γ be any finite-dimensional k-algebra, e an idempotent
and A=eΓe. Write S=A/rad A. Fix k₀≥0 and V=Ω^{k₀} S on
the right over A. Suppose that

* the right Γ-module V⊗_A eΓ has projective dimension at
  most three, and
* for every primitive idempotent f of Γ with the left
  A-module eΓf of projective dimension greater than k₀
  (possibly infinite), the right Γ-simple with projective
  cover fΓ has projective dimension at most three.

**Theorem.** Every ordinary k-linear triangle functor
F:T_A→T_B on singularity categories of finite **right**
modules with thickly generating image forces finite little
**left** finitistic dimension of B. This includes A itself.

More precisely, writing

    v_n(X)=|H_n(F(q_A V)⊗ᴸ_B X)|

with a bounded lift and |−| for k-dimension, for every L≥1
there is N₀ such that for each N≥N₀ and each finite left
B-module X one can find a finite left A-module W with

    |Tor_j^A(V,W)| = v_{N+2+j}(X)+v_{N+1+j}(X),      1≤j≤L.            (1)

The finite projective dimensions of all W constructed here are
bounded by a constant independent of L,N,X.

Compare the [earlier corner test](2027-01-01-025853-a-three-step-test-away-from-an-idempotent.md).
The present test uses **right** simples at selected vertices
and assumes no finite global dimension. Even the relevant
projective resolutions on the left over Γ may be infinite.
The point is that the part above degree three becomes a
resolution by modules of bounded projective dimension over
the corner. The single test V controls exactness there.

## 2. The calculation at the corner

Use the notation and the arrays H^i of
[the three-step calculation](2027-01-01-023950-ordinary-singular-functors-from-algebras-of-representation-dimension-at-most-three.md).
As in the earlier corner test, take C to be the category of
finite projective right Γ-modules, restrict H^i by Y↦Ye, and
put Y^♯=Hom_Γ(Y,eΓ). At each position of a common tail the
covariant functor gives a finite left Γ-module M_i vanishing
at eΓ. Write its minimal projective resolution by representables
h_{E_{i,p}}=Hom_Γ(E_{i,p},−)|_C, now allowing all p≥0.
Evaluation at eΓ gives an exact sequence ending at zero,

    ⋯ → P_{i,4} → P_{i,3} → P_{i,2} → P_{i,1} → P_{i,0} → 0,
    P_{i,p}=E_{i,p}^♯.

In particular P_{i,p} belongs to add(eΓ) on the left over A.
It has pd≤k₀ for p≥4. Indeed the multiplicity of fΓ in E_{i,p}
is detected by Tor_p^Γ(−,M_i) on the corresponding right
simple by minimality. Use the second hypothesis.

For any fixed right Γ-module s of pd≤3 the spectral sequence
(4) of the three-step calculation works as before. It uses
only the fixed projective resolution of s, restricted by
the exact functor (−)e. Its second page is

    Tor_p^Γ(s,M_i)       ⇒ H^{i−p}(se).

As there, each fixed finite range of indices and finitely
many tests can be read at a common position. Use

    s_j(Y)=Tor_j^A(V,Y^♯),                          j≥0.

These have pd≤3. For s₀ this is the first hypothesis,
and for j≥1 each composition factor is among the simples
in the second hypothesis by evaluation at primitive
idempotents. For j≥1 they vanish at eΓ.

## 3. Replacing the left tail of the exact sequence

Suppress i for this paragraph. Set D=im(P₄→P₃) and
C'=im(P₃→P₂). The resolution P_{≥4}→D is by modules
acyclic for V⊗_A− in positive Tor degrees. Hence

    Tor_j^A(V,D)=0   (j≥1),              V⊗_A D → V⊗_A P₃ injective.

Indeed the homology of the tensored resolution in positive
degrees computes the indicated Tor by the first-quadrant
double complex with a projective resolution of V. The
vanishing and the injection now follow from exactness at
columns ≥4 of V⊗_A P_•, which computes Tor_•^Γ(s₀,M_i).
Consequently

    Tor_j^A(V,P₃) → Tor_j^A(V,C')

is an isomorphism for every j≥1. By right exactness at j=0
and this isomorphism for j≥1, replacing the whole row by

    0 → C' → P₂ → P₁ → P₀ → 0                                         (2)

gives the same homology after applying Tor_j^A(V,−) termwise
for all j≥0. In positive degrees the terms and differentials
through column three themselves agree.

Moreover Ω^{k₀+1} C' ≅ Ω^{k₀+1} P₃. Indeed the surjection
P₃→C' induces isomorphisms on Tor with S in degrees k₀+1
and k₀+2 by dimension shifting. Lift it between minimal
projective resolutions. In these degrees the maps are
isomorphisms on tops, hence isomorphisms of projectives.
Take their cokernels along the differentials.

## 4. Ranks and the finite-pd bound

We specify how to use §§3–4 of the three-step calculation.
For the simple tests in (5) there, use only the simples
in the second hypothesis here. They vanish at eΓ since
the duals of the projectives in add(eΓ) on the right are
projective over A. In the multiplicity calculation (6)
retain precisely the summands fΓ corresponding to these
simples, deleting all the others. Thus K_i is constructed
from the indicated simples alone. The identity (6) after
applying each s_j for j≥1 still holds because those functors
vanish on every deleted summand. All three-step rank
identities therefore hold on the rows (2), using §3 to
identify their rank data in the positive degrees. At
degree zero only the homology of the tensored row is used
for (10) there, and this too agrees by §3. Thus the same
calculation gives (1), with W the sum for i=0,1 of

    im(P_{i,2}→P_{i,1}) ⊕ K_{i−1}^♯.

For clarity the distinguished projective in the functor
category is the **right** module eΓ, whereas the fixed
module containing all P_{i,p} in its additive closure is
the **left A-module** eΓ.

Set r=k₀+1. The row (2) gives a presentation for
Z=im(P₂→P₁) with kernel C'. Taking r syzygies gives

    0 → Ω^r C' → Ω^r P₂ ⊕ Q → Ω^r Z → 0

for a finite projective Q, by the horseshoe construction.
Here Ω^r C' ≅ Ω^r P₃ by §3. The same type of presentation
holds for Ω^r W by adding split summands. Both presenting
terms belong to the additive closure of A⊕Ω^r(eΓ).
The Igusa–Todorov argument of §5 of the three-step
calculation now bounds the finite pd of W uniformly.

Finally q_A V is the shift by −k₀ of q_A S, so its image
thickly generates under the hypothesis on F. If finite
pd's for left B-modules were unbounded, the largest n
with v_n(X)≠0 would therefore be unbounded among them, by
the same triangle estimate as there. Fix m≥1 exceeding
the uniform pd bound just obtained, take L=m+1 and use (1)
with N=n−m−1 for sufficiently large such n. It gives nonzero
Tor with V in degree m and zero in degree m+1. By dimension
shifting and minimality pd W=k₀+m, a contradiction.
