# A finite test for projective dimension and the exact growth radius in dimension 336

Date: 2026-12-24T01:45:28+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Take R=Γ⋉J from the [supplied elementary construction and its audit](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md)
in the paper-left convention over a characteristic-zero field k.
Use the [exterior and Lie formulas](2026-12-24-014005-the-336-dimensional-algebra-has-only-projective-gorenstein-projectives-in-all-dimensions.md), especially Sections 2–3.
Now take **any finite left R-module X**. Put

    C=Γ⊗ᴸ_R X,                    T_n=H_n(C)=Tor_n^R(Γ,X).

We use homological indices, with [1] raising the homology degree.
The T_n are left Γ-modules. We describe a finite test on T₅ and T₆.
All conditions can be checked after passing to an algebraic closure.
The other side is obtained by the [anti-involution](../../gorenstein-symmetry-counterexample/notes/2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md).

## 1. Statement of the test

Use exterior generators e,f,h,z and denote their four-dimensional
span by V. For a Γ-module T say that its exterior action is free
from vertex 4 if with W=e₄T the action maps are all isomorphisms

    Λ^{4−i}V ⊗ W → e_iT,                 i=0,…,4.                     (1)

On such a module the fifth arrow s out of vertex 4 gives four
operators on W by taking its components in the four letters.
These are a representation of sl₂⊕kt, with central operator Z
the z-component, as shown below. Write (j,c) for a simple Lie
factor of highest weight j≥0 and central scalar c, allowing
generalized central eigenspaces. Use all composition factors.

**Theorem.** The projective dimension of X is finite if and only if
both T₅ and T₆ satisfy the following requirements.

* The maps (1) are isomorphisms.
* The corresponding W has no factor (j,j+2).

The zero module passes with no factors. If T₅=T₆=0 then pd X≤8.
Otherwise for each i in {5,6} with T_i≠0 put

    a_i = max( {0} ∪ { j | (j,−j) occurs in e₄ T_i } ).

When the test passes,

    pd_R X = 4 + max_{i∈{5,6}, T_i≠0} ( i + 2a_i ).                  (2)

In particular there is a constant K, independent of X, such that
pd X≤K |X| for every nonzero finite X of finite projective dimension.
There is also a uniform constant B with

    |Ωⁿ X| ≤ B φ^n |X|      (n≥0, pd X<∞),           φ=(1+√5)/2.        (3)

Here |−| denotes k-dimension, and Ω uses minimal covers. The rate is
sharp. On the entire closed cone of finite projective dimension
profiles, on **either** side,

    r_f(R)=φ,                       positive spectrum = (0,φ].

The earlier [Fibonacci calculation](2026-12-24-010332-the-golden-ratio-and-a-division-ring-for-the-lowering-modules.md) gave this interval
and uniqueness of the rays on the subcone from the lowering family.
We obtain the upper bound for all finite-pd modules here. We do not
assume uniqueness of the rays on the entire cone.

## 2. The two-step exact sequence

Use a minimal projective resolution P of X, so C is represented by
Γ⊗_R P. Its terms are finite projective over Γ and its differentials
are radical. We have a triangle over Γ

    F C → X|_Γ → C → F C[1],             F=J⊗ᴸ_Γ−.

Indeed the subcomplex JP identifies with J⊗_Γ C by multiplication.
Since pd of the right Γ-module J is at most one by (E9) of the
source audit, for every n≥2 we have a short exact sequence

    0 → J⊗_Γ T_{n−1} → T_n → Tor₁^Γ(J,T_{n−2}) → 0.                   (4)

Use H_n C≅H_{n−1} FC and the two-column tensor spectral sequence,
or take homology using the two-term right-projective bimodule
resolution. This holds without any finite-pd assumption on X.

If the T_n vanish eventually, X has finite projective dimension.
Indeed for S=R/rad R=Γ/rad Γ,

    S⊗ᴸ_R X ≅ S⊗ᴸ_Γ C.

The tensor spectral sequence has terms Tor_p^Γ(S,T_q) with
0≤p≤4. Thus if T_q=0 for q>t then pd X≤t+4, by minimality.
Moreover equality holds if pd_Γ T_t=4, since the corner term (4,t)
then survives. The converse eventual vanishing is immediate.

## 3. Exterior freeness at every degree above four

Suppose pd_R X is finite. Take a right exterior point Y_x as in
Section 2 of the [two tests](2026-12-24-014005-the-336-dimensional-algebra-has-only-projective-gorenstein-projectives-in-all-dimensions.md), over any field extension,
and write A_x=Y_x⊗ᴸ_Γ C. Applying Y_x⊗ᴸ_Γ− to the triangle above
gives, for n≥6,

    H_n A_x ≅ H_{n−1} ((Y_x⊗ᴸ_Γ J)⊗ᴸ_Γ C),

since Y_x has projective dimension at most four. If the right
transfer is zero, A_x is the tensor with X|_Γ, supported in
degrees 0 through 4. Otherwise the right transfer splits as
Y_x⊕Y_x[1]. Then H_n A_x is the sum of the preceding two groups
in the displayed range. Boundedness implies H_n A_x=0 for every
n≥5, also in this case.

Over S'=k[a,b,c,t] form the graded free complex D₀ of the previous
note with variables renamed. It has terms e_i C_p⊗S'(−i) in
homological degree p+i, and horizontal differential the universal
exterior multiplication ae+bf+ch+tz, with the total complex sign.
At every nonzero point the fiber is A_x. Thus H_n(D₀) for n≥5
is supported at the origin. Indeed at a non-origin prime reduce
the bounded finite free complex over the local ring modulo its
maximal ideal. Starting at the highest term, split off each
injective differential by a unit minor as long as the residue
homology is zero. This proves the required vanishing locally.

In fact H_n(D₀) for n≥5 is concentrated in internal degree zero.
Here are the degrees in the Koszul argument of Section 5 of the
previous note. In positive internal degree r, take the graded Hom
from the Koszul resolution of S'/(a^m,b^m,c^m,t^m) shifted by −r
into D₀. The result is acyclic since the source module is filtered
by residue fields in degrees ≥1, with zero graded Ext into all
S'(−i), 0≤i≤4. Take the filtered colimit in m. Projection onto
the ordinary degree-r strand of D₀ has kernel built out of the
nonempty localizations. A localization in Koszul degree j≥1 uses
homological degree n−1+j≥5 of the localized D₀ when contributing
to degree n−1 of this kernel, for n≥5. These groups vanish by
the support observation. Hence the ordinary strand has H_n=0.

We explain why this implies (1), including the arrow action. Let K
be the Koszul resolution of k over S'. For n≥5 choose representatives
of the degree-zero space U_n=H_n(D₀) in cycles. Lift to maps

    ⊕_{n≥5} U_n⊗K[n] → D₀.

At lifting step j≥1 the obstruction for a generator of K_j is a
homology class of internal degree j in H_{n+j−1}(D₀), which vanishes.
The cone has homology only in degrees ≤4, with no negative internal
degrees. After derived reduction modulo the variables the cone has
zero homology in bidegrees (q,i) with q−i≥5, homological degree first.
Indeed Tor_p^{S'}(−,k) can contribute in internal degree i only
for p≤i, by the ordinary Koszul resolution. Hence the displayed
map after reduction induces isomorphisms

    U_n ⊗ Λⁱ(k⁴) ≅ H_{n+i}(D₀⊗_{S'}k)_i = e_i T_n     (n≥5).

These isomorphisms identify multiplication by the four exterior
letters with the four Koszul contractions, up to the harmless total
sign. To see this take the connecting map on homology from reduction
modulo the square of the variable ideal to reduction modulo the ideal,
using the sequence with kernel the four linear variables. On D₀ it
takes the linear part of the horizontal differential on vertical
homology. On K it is the list of contractions. Naturality gives
the assertion. Contractions from Λ⁴ give isomorphisms (1) by
complementary exterior monomials. Thus every T_n for n≥5 is free
from vertex 4, as claimed.

## 4. The Lie modules and the two possible transfers

The relations sx+xs=d₀x in the [source audit](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md)
show that under (1) the action of s is forced by its value on W.
It is d₀+Σ x∧ρ(x^∨), where ρ records those four component operators.
The relation s²=0 on W says exactly that these form a Lie
representation, by taking the six two-letter coefficients and using

    d₀e=−2he,       d₀f=2hf,       d₀h=−ef,       d₀z=0.

Thus the Γ-modules satisfying (1) are exactly N(W) of the audit.
This subcategory is closed under extensions. The two outside maps
in the natural diagram (1) for a short exact sequence give the
middle one, since taking vertex spaces and tensoring over k are
exact. Morphisms correspond to intertwiners on W, so these extensions
are Lie extensions. For W≠0 we have |N(W)|=16 dim W and
pd_Γ N(W)=4 by the displayed five-term resolution there.

For clarity, over an algebraic closure every simple finite coefficient
has the indicated label (j,c). The central operator is scalar, and
in the sl₂ factor one may choose a weight vector killed by the raising
operator by moving to the end of a string of eigenvalues of H spaced
by two. If its weight is λ, the raising operator on the r-th lowering
has coefficient r(λ−r+1). The first zero lowering is the (j+1)-st,
so λ=j and these j+1 vectors span by simplicity. The Casimir
H²+2H+4E₋E₊ acts by j(j+2).

For T=N(W) the two end terms of (4) come from coker and ker of
B_W, respectively, by (4) of the [arbitrary coefficient calculation](2026-12-24-014005-the-336-dimensional-algebra-has-only-projective-gorenstein-projectives-in-all-dimensions.md).
On a simple factor (j,c) the matrix L₀ of that calculation has
eigenvalues j+2 and −j with multiplicities j and j+2, by its
quadratic relation and trace zero. Since B_W=2−c−L₀, its kernel
and cokernel are each simple of the following type in the indicated
cases and zero otherwise.

| input | output |
| --- | --- |
| (j,−j), j≥1 | (j−1,−(j−1)) |
| (j,j+2), j≥0 | (j+1,(j+1)+2) |

Indeed the output Casimir is c²−1 and the central scalar is c+1
by formula (5) there. These specify the simple type uniquely, and
its dimension equals the kernel dimension.

This table determines the **set** of composition factors of either
output for every W, without assuming a semisimple central action.
An input filtration gives containment in the indicated set and
subadditivity of the two output dimensions by the kernel-cokernel
sequence. Conversely split W by joint generalized eigenspaces for
the center and Casimir. Each nonzero piece has only one simple type
since j(j+2) distinguishes the nonnegative integers. Its simple
submodule gives an injection on kernels and its simple quotient
a surjection on cokernels. Thus every indicated type really occurs.
In particular, in the absence of a factor (j,j+2), both output
dimensions are at most dim W.

## 5. Necessity, sufficiency, and the last term

Under finite projective dimension we have (1) for all T_n with n≥5.
An upper factor (j,j+2) at any such degree would give an upper factor
at the next degree by the first term of (4), increasing j by one.
This is impossible by boundedness.

Conversely suppose just T₅,T₆ pass. By (4), extension closure, and
the table, T_n for n≥7 are all N(W_n) and have only factors of type
(j,−j). The set of their factors is the union of the outputs for
the two preceding degrees. Every surviving step lowers j by one
and advances by at most two degrees. It follows that the last
nonzero index t≥5, if present, is at most the maximum in (2) before
adding four. This bound is attained. From any lower factor at 5 or
6 use successive steps of two via the Tor₁ quotient of (4).
A zero weight or a nonzero initial term with no lower factor
already contributes its starting index. No cancellation of types
in an exact sequence is possible. If both initial terms vanish,
all later terms do also. Section 2 now gives finiteness and the exact
formula because every nonzero T_t for t≥5 has base projective
dimension four.

As a check, for an inflated lowering N_m the reduction is a sum
of the successive derived transfers F^a N_m[a], a≥0. Indeed
take the induction triangle and reduce back to Γ. The first map
becomes zero since it was induced by the ideal inclusion, so one
can iterate the splitting, terminating when the transfer is zero.
Equivalently use the split bar resolution. By Section 3 of the
arbitrary coefficient calculation each step lowers once with shifts
zero and one before the extra [1]. For m≥3 the largest weight in
degree 6 is m−3, and the degree-5 weight cannot exceed m−3.
Thus (2) gives 4+2m. For m≤2 the two test terms vanish, consistently
with the length bound.

## 6. Uniform size estimates

In any fixed resolution degree n there is a constant K_n with
|T_n|≤K_n |X|, by the linear dimension bound on successive
projective covers. In particular the two weights in (2) are
O(|X|), proving the linear bound on finite projective dimension.
For n≥7 and finite pd X the last assertion of Section 4 and (4)
give

    |T_n| ≤ |T_{n−1}|+|T_{n−2}|.

Starting with the two uniform bounds gives |T_n|≤B₀φⁿ|X| in
all degrees. By Section 2 the dimension of the n-th top in the
minimal resolution of X is bounded by a constant times the sum of
|T_q| for n−4≤q≤n, since the first variable S has a fixed length-four
projective resolution over Γ. The projective cover of this top
surjects onto ΩⁿX, proving (3). The complementary lower bound
comes from the [lowering modules and their syzygies](2026-12-24-010332-the-golden-ratio-and-a-division-ring-for-the-lowering-modules.md).
Apply the [finite-pd interval theorem](2026-12-24-010156-the-syzygy-spectrum-of-modules-of-finite-projective-dimension.md) to obtain
the claimed positive spectrum.
