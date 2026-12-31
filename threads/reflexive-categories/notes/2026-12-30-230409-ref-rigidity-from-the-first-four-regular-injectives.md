# Ref-rigidity from the first four regular injectives

Date: 2026-12-30T23:04:09+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check. No priority claim.

## The criterion

Let A be a nonzero finite-dimensional algebra over any field k, J its
Jacobson radical and D the k-dual. Use finite right A-modules in the
definition of ref A. Below, complexes use **left** projectives, with
differentials lowering degree. All algebras and homomorphisms are
unital over k, and a base change A→B need neither be injective nor flat.

Dualize the first four terms of an injective resolution of the right
regular module:

    P₃ ─d₃→ P₂ ─d₂→ P₁ ─d₁→ P₀ ─π→ DA → 0.

Choose a finite free left module L surjecting onto soc DA = D(A/J).
Lift the composite L→soc DA→DA to g:L→P₀. This is the only extra datum.

Define a chain map σ_A as a direct sum of two maps. In the first use
the identity on the overlapping terms and zero elsewhere. In the second
use g in degree zero.

    degree             3       2       1       0

                         0  →  P₂  →   P₁  →   P₀
                         ↓      ‖       ‖       ↓
                        P₃  →  P₂  →   P₁  →   0

                                        0  →   L
                                        ↓      ↓ g
                                       P₁  →   P₀

The target condition is nonvanishing of a morphism in the homotopy
category, with no requirement on the dimensions of homology modules.

**Theorem.** The following are equivalent.

1. Every finite reflexive right A-module is projective.
2. For every homomorphism A→B to a nonzero finite-dimensional algebra,
   B⊗_A σ_A is nonzero in Kᵇ(proj B) on the left.
3. The same holds with B any nonzero algebra satisfying a nontrivial polynomial
   identity (PI), without a finiteness hypothesis.
4. In the single finitely presented algebra U defined below, the values
   of the alternating polynomial of degree m generate the unit ideal for
   every m≥1.

In (2) it suffices to use full matrix algebras over k. In (3) one may
even allow any B admitting a nonzero PI quotient. In (4) one can use
any unbounded sequence of m. The conditions are independent of the
resolution, the free cover of the socle and the lift. The map itself is
only needed up to the stated tests.

Thus there is a homological criterion with a fixed input from the
regular resolution and an internal version using only products and linear
spans. The universal quantifier in (4) cannot in general be cut off by
a computable function of the multiplication table. The
[undecidability theorem](2026-12-30-225424-stable-reflexives-and-undecidable-recognition.md)
rules out a decision procedure even on prime-field inputs.

## Why this map detects the obstruction

For a finite right A-module X,

    X⊗_A σ_A is null-homotopic over k
      ⇔ Ext¹_A(X,A)=Ext²_A(X,A)=0 and X has no projective summand.     (1)

Indeed, over a field a map of bounded complexes is null-homotopic
exactly when it induces zero in homology, by splitting cycles and
boundaries. The first map induces the surjection onto Tor₂(X,DA)
in degree two and the injection out of Tor₁(X,DA) in degree one.
In detail the two maps are

    ker(1⊗d₂) ↠ ker(1⊗d₂)/im(1⊗d₃),
    ker(1⊗d₁)/im(1⊗d₂) ↪ (X⊗P₁)/im(1⊗d₂).

These Tor groups are the k-duals of the indicated Ext groups. The
second map induces X⊗L→X⊗DA on degree zero. It vanishes exactly when
X⊗D(A/J)→X⊗DA vanishes. Dually this says every X→A has image in J.
If a component to an indecomposable projective has image outside
its radical, it is surjective by Nakayama's lemma and splits. Conversely
any projective summand gives a map with image outside J. This proves (1).

By [the degree-one and degree-two test](2026-09-13-170407-ext-tests-and-extension-closure.md#the-projectivity-test)
(reflexive-categories:18, Ringel–Zhang), failure of ref-rigidity
is equivalent to a nonzero X as in (1), after removing projective
summands. In one direction Ω²X is nonprojective reflexive. In the other,
dualizing a projective presentation of the dual of a nonprojective
reflexive gives X before removing summands.

If a nonzero finite-dimensional B kills σ_A up to homotopy, forgetting
the B-action gives (1) for X=B_A. Conversely let a nonzero X satisfy
(1). Its right action gives A→B=End_k(X)^op. As a right A-module B
is a sum of dim X copies of X, by the row description of matrices.
Hence B⊗_A σ_A induces zero in homology. Since B is semisimple, the
splittings giving a homotopy can be made B-linear. This proves (1)⇔(2)
of the theorem, including the full-matrix assertion.

## An internal calculation in one algebra

For any map σ:C→F between bounded complexes of finite left projectives,
there is a finitely presented algebra U over A representing choices of
a null-homotopy of its base change. Here is a construction without
projective bases. Use the complex of A-bimodules

    V = C ⊗_k Hom_A(F,A).

The dual complex has the usual Hom differential. Pair σ with the dual
to get the bimodule chain map t:V→A[0] corresponding to σ, using the
standard symmetry sign when switching the two tensor factors.
For every A-bimodule W the identification of complexes

    Hom_{A-A}(V,W) ≅ Hom_A(C, W⊗_A F)

is tensor–Hom adjunction and biduality of finite projectives. For
W=B under A, the latter complex is Hom_B(B⊗_A C,B⊗_A F).
The composite V→A→B corresponds to the induced chain map. Its
null-homotopies are exactly bimodule maps h:V_{−1}→B satisfying

    h ∂₀ = (A→B) t₀,                  ∂₀:V₀→V_{−1}.                   (2)

Let T be the tensor algebra of the finite bimodule V_{−1} over A.
Let U be T modulo the two-sided ideal generated by

    ∂₀(v) − t₀(v)                 for v in a k-basis of V₀,           (3)

where the two terms have tensor degrees one and zero respectively.
Then A→B admits such a homotopy iff it factors through U. The universal
property follows from (2). All bimodules and maps used in (3) are finite
linear data. Equivalently one can choose projective summands of free
modules, adjoin entries of homotopy matrices in the corresponding
corners and impose d h + h d = σ. Both presentations represent the
same functor. Use σ=σ_A from now on.

Write

    s_m(x₁,…,x_m) = Σ_{ρ∈Sym(m)} sign(ρ) x_{ρ(1)}⋯x_{ρ(m)}.

Let I_m be the ideal generated by the s_m-values in U. Here is a
linear-span version of (4), entirely in the tensor algebra T.
For each m require that 1 belong to the k-span of

    u (∂₀(v) − t₀(v)) w,           u s_m(w₁,…,w_m) w,                 (4)

where u,w,w_i run through words in fixed bases of A and V_{−1},
including the empty word. This is equivalent to I_m=U by multilinearity.
For each m a membership uses finitely many tensor degrees. One never
needs a list of candidate A-modules in this formulation.

If U maps to a nonzero finite-dimensional algebra B, it cannot satisfy
(4) for m>dim B since alternating multilinear maps with m inputs on
that space vanish, also in characteristic two. If some I_m is proper,
U/I_m itself is nonzero PI. Finally, suppose U maps to a nonzero PI
algebra. The image is a finitely generated PI algebra. Pass to a nonzero simple quotient of
that image by a maximal proper two-sided ideal. By Posner's theorem this
simple PI algebra is finite-dimensional over its center, a field.
Indeed every nonzero central element of a simple unital ring is invertible.
Use its regular representation over the center and specialize the
commutative k-algebra generated by the finitely many matrix entries of
a set of k-algebra generators of U at a maximal ideal. The residue field
is finite over k by Zariski's lemma, and the unit and all relations
survive. This produces a nonzero finite-dimensional target over k.
This proves the remaining equivalences and the unbounded-subsequence
assertion. The PI input is [Brešar, §4](https://arxiv.org/abs/1003.5275v1),
version 1, source lines 267–277. Compare the
[one-sided PI argument for pairs of Hom tests](../../asai-bicompact/notes/2026-11-18-130703-one-sided-polynomial-identities-give-finite-common-orthogonals.md).

## Exact size information and limits on truncating the test

For an exact size version replace s_m in (4) by the Capelli polynomial

    c_m(x,y) = Σ_{ρ∈Sym(m)} sign(ρ) y₀ x_{ρ(1)} y₁ ⋯ x_{ρ(m)} y_m.

Write K_m for the ideal generated in U by its values. For each n≥1,

    K_{n²+1} ≠ U
      ⇔ σ_A dies in matrices of some size 1≤r≤n over a field
         extension of k.                                             (5)

Equivalently r can be taken over the algebraic closure or over some
finite extension. The forward implication uses a simple quotient of
U/K_{n²+1}. By Posner as above, after extending its center to an
algebraic closure it is a matrix algebra. The identity persists by
multilinearity. In Mat_r with r>n take m=n²+1 distinct matrix units
x_j=E_{a_j b_j}. Set y₀=E_{1 a₁}, y_m=E_{b_m 1} and
y_j=E_{b_j a_{j+1}} between them. The identity permutation is the only
nonzero term, and gives E_{11}, a contradiction. Specialization as
above preserves the size. Conversely c_m is alternating in the x slots
so it vanishes on all matrices of size ≤n. This proves (5).

If J remains the radical after scalar extension, the least n in (5)
is precisely the least geometric dimension of a projective-free,
nonzero module satisfying the two Ext vanishings in (1). In general
the lifted map g always tests the original quotient A/J after scalar
extension. One must not silently replace it by the semisimple quotient
of the extended algebra. In particular ref-rigidity is invariant under
any field extension k⊆K for which rad(A⊗K)=J⊗K. Indeed σ_A extends
to admissible data for the extended algebra, and (5) has the same
answer over either field by specialization of the matrix equations
for the action and homotopy. This covers all field extensions of
split algebras.

For prime-field multiplication tables the test at each n is decidable:
use the polynomial equations for a homomorphism to Mat_r and the
homotopy, for 1≤r≤n, and test for a solution over the algebraic closure
by the weak Nullstellensatz and ideal membership. The radical for the
split basic family of the undecidability theorem is given by the
presentation. Thus no computable cutoff for n exists, even in that
family. The assertion about s_m follows as well. A proper I_m has a
simple PI quotient as before. In the split matrix algebra of size r
over an algebraic closure of its center, s_m cannot vanish identically
if r≥m: take the first m entries of the list
E₁₁,E₁₂,E₂₂,E₂₃,E₃₃,… . Only the displayed ordering has nonzero
product. Hence a computable cutoff for m would give a computable
matrix size cutoff in (5).

## Scope

The proof separates an old reformulation, the two Ext vanishings,
from a test internal to the regular resolution. It does not claim a
finite decision procedure. Nor does it identify a nonzero U with a
finite-dimensional witness. The [extension generation comparison](2026-12-30-230409-extension-generation-and-the-finite-restriction.md)
shows exactly how the two tests differ.

## Canonical implications

The change-of-scalars and alternating-polynomial criteria apply to
arbitrary finite-dimensional algebras. They use the first four
regular injective terms, their maps and the canonical projection to
the top. The internal criterion has no unknown modules. Its unbounded
size requirement is intrinsic to the decision obstruction.
