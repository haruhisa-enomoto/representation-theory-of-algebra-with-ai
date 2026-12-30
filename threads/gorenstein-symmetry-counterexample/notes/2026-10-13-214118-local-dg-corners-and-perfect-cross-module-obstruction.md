# Local dg corners and the perfect cross-module obstruction

Date: 2026-10-13T21:41:18+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked

## Result

Let E be a finite-dimensional nonpositive dg algebra. Assume E^0 is split
basic, d(E^(-1))⊂rad E^0, and 1=e+f is its decomposition into two primitive
idempotents. If either

    fEe is right-perfect over eEe,
    eEf is left-perfect over eEe,                          (1)

then DE is right-perfect if and only if it is left-perfect. The same
criterion applies with e and f exchanged. No Gorenstein hypothesis on
the primitive corner eEe is needed.

In particular a primitive corner quasi-isomorphic to k always excludes
asymmetry: its finite-dimensional cross-modules are perfect. Having
negative cohomology on both diagonal corners is not sufficient to escape
this obstruction. A two-vertex counterexample must have nonperfect cross-
modules in **all four** indicated orientations around its local corners.
This is a necessary condition, not a construction theorem.

The proof uses a local dg duality statement in arbitrary negative amplitude,
not just the two-term sincere-socle criterion.

## 1. Local nonpositive dg algebras have symmetric dual perfection

Let C be finite-dimensional and nonpositive, with C^0 local and split and
with d(C^(-1))⊂rad C^0. Put

    m=-min{i:H^i(C)≠0}.

Then

    DC right-perfect  ⇔  DC≃C[-m] as right dg modules.     (2)

In particular right perfection implies left perfection. The opposite
argument proves symmetry.

First quotient the acyclic dg ideal below degree -m, including the boundaries
in degree -m. This gives a finite model concentrated in [-m,0], with the same
degree-zero local algebra when m>0; if m=0 use H^0(C). The bottom cohomology
is now the nonzero submodule ker(d:C^(-m)→C^(-m+1)).

A perfect right module has a finite minimal model with shifted free graded
C-modules and external differential entries in the dg radical
rad(C^0)⊕C^<0. One obtains it by cancelling scalar isomorphisms. For a
perfect summand, lift its homotopy idempotent through the nilpotent ideal of
null-homotopic endomorphisms of such a minimal model, and split it. Its
graded projective summand is graded free over this graded local algebra.
This is the minimal-model argument used in the two-term socle note; it does
not require formality.

Apply it to DC. If g is the lowest generator degree, a nonzero left-socle
element of the bottom cohomology produces a closed element in degree g-m.
Degree-zero radical coefficients kill it, negative coefficients multiply
it below the algebra's bottom degree, and no element exists one degree
lower to bound it. Since H^*(DC) is supported in [0,m], this forces g≥m.
A highest-degree generator t is closed and survives modulo the dg radical,
so t≤m. All generators therefore have degree m and there is no external
differential. Thus DC is a direct sum of copies of C[-m].

Its derived endomorphism ring in degree zero is H^0(C)^op, which is local:
DC is the dual co-representable and is homotopically injective. Hence DC
is indecomposable and the direct sum has one summand. This proves (2).
Duality now gives C≃DC[m] on the left, so the left dual is perfect as well.

## 2. Triangular gluing of two such local categories is symmetric

For proper dg algebras Γ,C and a proper C-Γ bimodule L, let

    T = [[Γ,0],[L,C]].

A right module is a pair (X,Y) with the actual structure map
Y⊗_C^L L→X. Its perfectness is equivalent to Y being C-perfect and
Cone(Y⊗_C^L L→X) being Γ-perfect. This follows from the triangle given by
induction of Y from the lower projective and the remaining upper component.
The two dual co-representables are (DΓ,DL) with its evaluation map and
(0,DC). Consequently DT is right-perfect exactly when

    DC, DL are right-perfect over C,
    DC⊗_C^L L is right-perfect over Γ,
    Cone(DL⊗_C^L L --evaluation--> DΓ) is Γ-perfect.         (3)

These are actual tensor and evaluation conditions, not cohomology profiles.

Suppose Γ and C each have symmetric dual perfection, and whenever a dual
is perfect it generates the corresponding perfect category. If (3) holds,
DC is perfect on both sides and generates perf(C_right). Tensoring its
generation statement with L shows that L is Γ-perfect. Duality also gives
L left-perfect over C from right perfection of DL. Now DL⊗_C^L L is
Γ-perfect, so its evaluation cone forces DΓ to be right-perfect. The
hypothesis on Γ gives both of its duals perfect. With both diagonal duals
perfect and L perfect on both module sides, the opposite version of (3)
proves DT left-perfect. The converse follows by the same argument for T^op.

The local dg algebras in Section 1 satisfy both hypotheses. They need not
initially be Gorenstein: one-sided perfection of DT first forces the relevant
corner dual, and the local result supplies generation and the other side.

## 3. A perfect cross-module supplies a finite local complement

It suffices to assume the first condition in (1); take the opposite for
the second. Put

    C=eEe,       P=eE,       F=fE,       V=RHom_E(P,F)=fEe.

Choose a finite minimal cell model of the perfect right C-module V. Since
V has no positive cohomology, its generator degrees can be taken ≤0: a
highest positive-degree generator in a minimal model would survive in
positive cohomology. The actual evaluation gives a triangle of finite
perfect E-modules

    V⊗_C^L P → F → Q.                                    (4)

Applying RHom_E(P,-) shows RHom_E(P,Q)=0. The pair P,Q generates perf(E).
Let Γ=RHom_E(Q,Q). Applying RHom_E(-,Q) to (4) and using this vanishing
identifies Γ, as a complex, with RHom_E(F,Q). In particular it fits the
actual evaluation cone

    Γ ≃ Cone(fEe⊗_(eEe)^L eEf → fEf).                    (5)

All three inputs before taking the cone are connective (nonpositive).
Derived tensor of connective modules over a connective dg algebra remains
connective, for example by the nonpositive bar resolution. Thus Γ has no
positive cohomology. It is proper and has a finite dg endomorphism model
because Q is a finite perfect object and E is finite-dimensional.
Moreover

    H^0(Γ)=fH^0(E)f / (fH^0(E)e H^0(E)f),

which is a nonzero local algebra. The product ideal is radical, since e,f
are distinct primitive vertices in the split basic H^0(E).

The finite model can be made nonpositive by taking degree-zero cycles and
omitting positive degrees. It then satisfies the local hypotheses in
Section 1. Indeed (4) is a minimal E-cell model: its internal coefficients
are radical in the local corner, and its evaluation coefficients are
cross-vertex or negative-degree elements, hence graded radical. Boundaries
in its degree-zero endomorphism algebra have coefficients in the nilpotent
graded radical of E. They form a nilpotent ideal. Since their quotient
H^0(Γ) is local and split, the degree-zero cycle algebra is local and split,
and its boundary ideal is radical.

The full dg endomorphism algebra on P,Q is quasi-isomorphic to the triangular
subalgebra that omits the acyclic Hom(P,Q) block. Its diagonal entries are C
and Γ, and its other off-diagonal entry is the actual finite complex
RHom_E(Q,P). Replacing Γ by its nonpositive model does not change this
proper dg Morita type. Both diagonal algebras satisfy Section 1, so Section 2
proves symmetry. Right and left perfection of the dual are separately
invariant under proper dg Morita equivalence. This proves the result.

## 4. Consequences for the small crossed constructions

For two-term E with H^0(E)=k(0⇄1)/(ab,ba), a vanishing diagonal
e_iH^(-1)(E)e_i makes the corresponding primitive corner quasi-isomorphic
to k. Hence every such corner is now excluded as a GSC target, regardless
of the multiplicities or the other negative actions. This includes the
six-core normal forms with core 0,A_1,D_1 and arbitrary zero-pairing
summands from A_0,A_1,B_0,B_1,C_0,D_1. It does not subsume the mutation
criterion, which also applies when both negative diagonals are nonzero.

The branched base

    S=k(0 --a_0,a_1--> 1 --b--> 0)/(ba_0,ba_1)

has dimension seven and global dimension two. Its 27- and 29-dimensional
scratch contexts had e_1Ee_1=k. Their explicit sincere right negative
socles already obstructed the opposite dual; the present theorem forces
the intended finite side to fail as well, independently of their parameters.
Their finite resolution prefixes were not the proof.

A subsequent 28-dimensional construction had C=e_1Ee_1=k⊕ky[-1], y²=0,
and e_0Ee_1 free of rank two as a right C-module. Thus even adding a
negative diagonal did not escape (1). Its opposite obstruction likewise
forces both sides infinite. This identifies the needed change in mechanism:
retain a nonperfect cross-module in BOTH directions, rather than merely
making both primitive corners nonexceptional.

The [31-dimensional construction](2026-10-13-214312-nonperfect-cross-modules-and-a-thirty-one-dimensional-family.md)
implements that change. Its finite side is still unproved.

## Canonical implications

Record the local/perfect-cross result as claim93. It neither subsumes the
general multi-vertex sincere-socle theorem nor is subsumed by the earlier
single-arrow mutation test. It closes perfect-cross reductions, not all
two-vertex dg algebras or all crossed contexts. No GSC counterexample is
obtained; the next finite-side mechanism must survive nonperfect corner
coefficients instead of descending to proper local gluing.
