# Realizing a nonunital algebra endomorphism in finite projective resolutions

Date: 2026-12-24T04:48:20+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let B be a finitely presented associative unital algebra over a
field k. Let σ:B→B be k-linear and multiplicative, with e=σ(1)
possibly different from 1. Write T(V)=eV with action by σ on left
B-modules. This functor is exact. We call a module terminating if
some power of T kills it and use |−| for k-dimension. Put

    c_m = sup |T^m V|/|V|,              ρ = lim_m c_m^{1/m},

using nonzero finite terminating V, with empty supremum zero.
These numbers are at most one and the sequence c_m is
submultiplicative.

## 1. Statement

There is a split basic finite-dimensional ordinary algebra A and
an integer d≥2 with the following properties on **left** modules.

* The little finitistic dimension of A is infinite precisely when
  the termination lengths of finite terminating B-modules are
  unbounded. In the bounded case the proof gives a common bound.
  The same assertion holds for the big finitistic dimension on
  replacing finite B-modules by arbitrary B-modules.
* For b_n=sup |Ωⁿ X|/|X| over nonzero finite A-modules of finite
  projective dimension and r_f=lim b_n^{1/n}, one has

      r_f^{d+1} = ρ (r_f+1).                                           (1)

  Here r_f=0 for ρ=0 and otherwise it is the unique positive root.
* There are constants C,K,N with, for n≥N,

      b_n ≤ C K^n c_{max(0,⌊n/(d+1)⌋−N)}.                             (2)

  Conversely for every m and 0≤i≤m,

      b_{dm+i} ≥ C' binom(m,i) c_m                                    (3)

  with C'>0. For each V witnessing a ratio on the right the
  corresponding input module on the left has dimension 3|V|.

The construction can be made over the prime field for prime-field
presentations and substitutions. Over a computable field with
effective arithmetic it is effective from these data, given that
σ respects the relations. The proof uses only a finite number
of auxiliary vertices for each input. There is no assertion here
of a uniform number over all presentations.

Use **homological degrees** for all complexes in this note. The
suspension [1] raises homology degrees by one. The construction
uses an intermediate perfect bimodule complex. Sections 4–5
replace it by ordinary bimodules over an ordinary finite-dimensional
algebra and control **all** finite-pd resolutions there.

## 2. A three-level algebra and its local modules

Put the presentation of B in degree ≤2 by naming intermediate
products as extra generators. Use the three-level algebra Γ of the
[marked presentation](2026-12-24-021805-approximation-failures-and-arbitrary-systems-of-matrix-relations.md#2-from-relations-to-seven-maps),
without any extra free arrows. Explicitly the arrows 0→1→2 are
z_i and x_{a,i} from i to i+1, i=0,1, one x for each generator.
Impose x_{a,1} z₀=z₁ x_{a,0}, and homogenize the relations of B
with products ab represented by x_{a,1} x_{b,0}, letters a by
z₁ x_{a,0}, constants by multiples of z₁ z₀. No independence or
injectivity of the z_i is needed here. Use a basis of the space
of degree-two path relations. The algebra is finite-dimensional
of global dimension at most two by its levels.

The local left Γ-modules have both z_i invertible. These are
exactly the diagrams N(V) of B-modules V, up to isomorphism, with
z_i identities and x_{a,i} acting by a. The equivalence is exact.
A filtration with local factors has local middle term.

On the right use the projectives P_i=e_i Γ and let D be the direct
sum of the two complexes [P_i→P_{i+1}] of multiplication by z_i
in degrees 1 and 0. For a complex C of left Γ-modules
D⊗_Γ C is acyclic exactly when all homology modules are local.
Indeed each summand is the cone of a map on vertex complexes.

In the quotient

    Q=Kᵇ(proj-Γ)/thick(D)

write P for the common image of the P_i using the z_i. The arrows
x_{a,i} give endomorphisms of P defining a unital homomorphism
B→End_Q(P). This is simply the marked diagram calculation on
projectives. For every V, tensoring on the right of these
projectives with N(V) factors through Q as a functor to the
derived category of k-spaces. It sends P to V with precisely that
B-action.

## 3. A perfect complex implementing the corner twice

We construct a bounded complex M of Γ-bimodules projective termwise
as right Γ-modules such that on any N(V)

    H_j(M⊗_Γ N(V)) ≅ N(T V)      for j=l,l+1,
                      0           otherwise,                          (4)

for a fixed l≥0. We may take M supported in [0,b] for some b≥1.

First work in Q. Form a triangle

    P ──1−e──→ P ──i──→ Y ──j──→ P[1].

There are maps a:Y→P and b':P[1]→Y with ai=e, jb'=e[1]
by exactness. Arrange ea=a, b'e[1]=b' by projecting, then
ab'=0 by subtracting iab' from b'. We have ie=i, e[1]j=j and

    ia+b'j=1_Y.

For the last equality the difference from the identity is killed
by j so factors through i. It is also killed by a, forcing that
factorization to be zero. Hence for v∈eBe the formula

    v ↦ i v a + b' v[1] j

is a unital action on Y. No idempotent completeness of Q is used.
After tensoring with N(V) this is the diagonal action on eV and
its suspension. Composing with σ, use Y at all three vertices
with z_i identities and the actions of the substituted letters.
This is a Γ-diagram in Q satisfying the stated path relations.

Lift this finite diagram to the homotopy category Kᵇ(proj-Γ).
Here are details of the lift, since an action only after tensoring
is insufficient. Start with representatives of the three objects.
For the finitely many arrows out of the first vertex take right
fractions with one common target denominator at the middle vertex.
Replace that vertex accordingly. Transport the next arrows using
the resulting isomorphism in Q and do the same at the last vertex.
All finitely many path relations now vanish after localization.
Postcompose at the last vertex by a further common denominator
killing these finitely many zero morphisms in the homotopy category
itself. These operations use the calculus of Verdier fractions,
and no earlier relation is disturbed because all relations run
from the first vertex to the last.

Choose actual chain maps f_j:C₀→C₁ and g_i:C₁→C₂ for the arrows,
including the z_i in the lists. Let r_{a,ij} be the coefficients
of a basis of relations and let t_{ij,a} be a right inverse to
this scalar matrix. The maps u_a=Σ r_{a,ij} g_i f_j are null-homotopic.
With ι:C₀→Cone(1_{C₀}) the inclusion choose w_a on this cone with
w_a ι=−u_a. Adjoin one such contractible cone for each j to C₁,
extend f_j by ι into its copy, and g_i by Σ_a t_{ij,a} w_a
on copy j. All path relations now hold strictly, with unchanged
diagram in Q. Thus the three complexes and arrows define the
desired bimodule complex. Shift uniformly to nonnegative degrees
without moving the two specified output degrees below zero,
obtaining (4). The same argument works for arbitrary V as only
the perfect right complexes are being tensored.

For effectiveness one can simply search for the finite lifts.
Objects, morphisms, homotopies and constructions by triangles
and summands in thick(D) have finite certificates. Equalities of
fractions have finite common refinements with homotopies and
denominators so certified. In particular one can construct a cone
representative of 1−e from a fraction for it, and enumerate
witnesses for the displayed identities, common denominators and
zero morphisms. The preceding existence proofs guarantee termination.
Over a prime field the resulting construction extends to every
field of the same characteristic, since the finite fraction
identities and homotopies persist.

## 4. An ordinary algebra

Let H be the radical-square-zero path algebra of the line
b→b−1→⋯→0, and let S_b denote its left simple at b. Use

    Λ=H⊗ₖ Γ,          G=Γ × Λ × k.

The global dimension of G is bounded by a fixed g. For example
the product quiver is directed and the simples have bounded
projective resolutions by increasing levels. Put V₀=S_b⊗ₖ Γ,
a Λ–Γ-bimodule free on the right. A bounded complex M as above
specifies an **ordinary** Γ–Λ-bimodule U by

    U e_{b−i}=M_i,             0≤i≤b,

with right multiplication by the arrows giving the differential.
Indeed a right action reverses the arrows and consecutive products
vanish. Use the same prescription on D, with zero padding, to get
a k–Λ-bimodule U'. Then

    U⊗ᴸ_Λ V₀≅M,                 U'⊗ᴸ_Λ V₀≅D.                          (5)

Resolve S_b by the successive vertex projectives along the line,
and tensor with Γ. In homological degree i this gives exactly the
component b−i after tensoring with U or U', with the indicated
differential.

Let J be the G-bimodule with only the following blocks nonzero,
listed by source and target of left tensor:

    Γ→Λ     V₀,        Λ→Γ     U,        Λ→k     U',       k→k     k.

Take the ordinary algebra A=G⋉J, with J²=0. It is finite-dimensional
split basic. The last block is used to force the local conditions
on every sufficiently late homology group of a finite resolution.

## 5. The tail of every finite resolution

Let P be a minimal projective resolution of an A-module X,
and put

    C=G⊗_A P=(C₀,C₁,C₂),          F=J⊗ᴸ_G−.

Use subscripts 0,1,2 on complexes here for the three factors Γ,Λ,k.
There is a triangle

    F C → X|_G → C → F C[1]                                            (6)

since the kernel of the reduction of P is J⊗_G C term by term.
In particular for n≥2

    H_n C ≅ H_{n−1} F C.

For finite X the dimensions of the homologies at any fixed n are ≤C_n|X| by
the uniform cover bounds. Conversely for some constant C₀' one has

    |Ωⁿ X| ≤ |P_n| ≤ C₀' Σ_{j=0}^g |H_{n−j} C|.                       (7)

Indeed reduction of projectives preserves tops and minimality.
Compute the top of P_n by tensoring C over G with G/rad G, and
use the homology spectral sequence with Tor columns 0 to g.
Each Tor dimension in these finitely many degrees is bounded
linearly by input dimension by a resolution of the fixed test.
This also proves that X has finite projective dimension exactly
when C has bounded homology, even for arbitrary X. Indeed projective
covers exist over the Artinian algebra, minimal differentials are
zero after reduction to the semisimple quotient and zero top forces
a module to vanish by nilpotence of the radical. In that case only
the vanishing implication of (7) is used.

Suppose now that X has finite projective dimension. In component
2 the isomorphism after (6) reads

    H_n C₂ ≅ H_{n−1} C₂ ⊕ H_{n−1}(U'⊗ᴸ_Λ C₁)       (n≥2).

Both summands must vanish for every n≥2 by eventual vanishing.
Next apply U'⊗ᴸ_Λ− to component 1 of (6). Its middle term
has homology zero above g. By (5),

    H_j(D⊗_Γ C₀)=0        for j>g.

Thus all H_j C₀ for j>g are local, by the long exact sequences of
the two mark cones. Applying U⊗ᴸ_Λ− in the same way and using
component 0 of (6) gives

    H_n C₀ ≅ H_{n−2}(M⊗_Γ C₀)         for n>g+2.                       (8)

Write H_j C₀=N(W_j) for j>g. Take d=l+2 and a sufficiently large
fixed n₀, for instance g+2b+6. For n≥n₀, W_n has a filtration
with the two successive factors, in some order,

    T W_{n−d},             T W_{n−d−1}.                                (9)

Indeed filter M⊗_Γ C₀ by the canonical truncations of C₀. The
homology spectral sequence has second page
H_p(M⊗_Γ H_q C₀). This is a spectral sequence of Γ-modules on
the output side. It uses projectivity of the individual right
terms of M and has columns 0 to b. For q>g only columns l,l+1
can occur by (4). All entries on the diagonal of total degree
n−2 and either adjacent diagonal are in that range of q.
No differential from the second page on connects those two
columns. This proves (9) by (8) and the exact equivalence on
local modules. In particular for each j≥n₀ the module W_j
terminates. Indeed T^m W_j is a subquotient of W_{j+dm} by
exactness and (9), and the latter is eventually zero.

The other components cause only a bounded shift in estimates.
Component 2 has just been treated, and

    H_n C₁≅V₀⊗_Γ H_{n−1} C₀        for n≥2

by right freeness. No iteration starting in a different component
of G has escaped (9).

## 6. Bounds and examples attaining the transfers

Iterate (9) back to the strip n₀≤j<n₀+d+1, where for finite X sizes are at
most a fixed multiple of |X| and all W_j terminate. This expresses
the size at n by paths with steps d or d+1 starting in that strip.
A path of length m contributes at most C₁' c_m |X|. There are
at most exponentially many such paths, and m≥⌊n/(d+1)⌋−C₂'
for a fixed C₂'. Since c_m is nonincreasing, (7) gives (2).
If termination lengths have a uniform bound then c_m is eventually
zero, so some b_n=0. In the arbitrary-module version a common
bound L with T^L V=0 on terminating modules makes every path of
length ≥L give a zero factor. Thus H_n C₀=0 for n≥n₀+(L+1)(d+1)
and adding g+2 to this cutoff suffices for the projectives. The
same cutoff works in the finite version.

For the sharp upper bound take any w>0 for which

    ρ (w^{−d}+w^{−d−1}) < 1.

Weight degree n by w^{−n} in the path estimate. All weighted
contributions divided by |X| sum to at most a fixed factor times

    Σ_{m≥0} c_m (w^{−d}+w^{−d−1})^m < ∞.

The fixed initial strip and the bounded shifts in (7) change the
factor only. Thus b_n≤C_w wⁿ for all n. This proves the desired
upper bound including when ρ=0.

For the converse take X=N(V) at component 0, inflated from G,
for a terminating V of either size. For an inflated G-module the map
X|_G→C in (6) has a retraction in the derived category. Use
the ordinary augmentation P→X, which factors through the reduction
since J acts by zero. Thus C≅X⊕F C[1]. In each homology degree
we may iterate this formula as a finite sum since F preserves
nonnegative homology degrees. Even steps give

    F^{2m} X ≅ ((M⊗ᴸ_Γ−)^m N(V),0,0).

Indeed the k-component from (5) stays zero because every intermediate
Γ-homology is local. This follows inductively by (4) and the same
two-column spectral sequence as in (9), now with no exceptional
initial strip. In the Γ-component at step 2m the homology in
degree ml+i, 0≤i≤m, has binom(m,i) factors N(T^m V) and there
is no other homology. The odd steps simply apply V₀. In particular
C has bounded homology and X has finite projective dimension. If
T^m V≠0 then pd X≥(d+1)m, which proves the converse for both
finitistic dimensions. For finite V we have more precisely

    |H_{dm+i} C₀| ≥ 3 binom(m,i) |T^m V|.

The projection P_{dm+i}→(C₀)_{dm+i} and the linear bound on
projective cover size show (3) since |X|=3|V|. This proves the
other direction on finitistic dimension, even in the case ρ=0.

Finally if w>r_f then b_n≤K_w wⁿ for all n by submultiplicativity.
Multiply (3) by w^{−dm−i} and sum over i=0,…,m. It follows that

    C' c_m (w^{−d}+w^{−d−1})^m ≤ (m+1) K_w.

Taking m-th roots gives the reverse bound in (1). Together these
prove all the assertions.
