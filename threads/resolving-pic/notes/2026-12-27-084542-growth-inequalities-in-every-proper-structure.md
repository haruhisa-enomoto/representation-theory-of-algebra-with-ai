# Simultaneous rank bounds on maps between relative projectives

Date: 2026-12-27T08:45:42+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Work over an algebraically closed field with a contravariantly finite
resolving C in finite left A-modules. Let H be **any** basic object
of C containing the projectives up to summands. Write H_j for its
indecomposable types and put

    Γ=End_A(H)ᵒᵖ,       L=Hom_A(H,−),       h(U,V)=dim Hom_A(U,V).

For a radical map f:P→P' in add H take the following two columns

    m_j = multiplicity of H_j in P,
    a_j = h(P,H_j) − h(P',H_j) + h(coker f,H_j).

In particular a_j is the codimension of the image of precomposition
with f. Use all such maps subject to one test.

* The ambient cokernel of f admits a left C-approximation by an
  object in add H.

All epimorphisms qualify, as do maps with cokernel in add H. Zero
maps P→0 are allowed. Tests are closed under direct sum.

**Theorem.** If counting fails, there is a real number ρ≥1 and a
single nonnegative real column w with Σ_j w_j=1 such that, for
every test simultaneously,

    Σ_j w_j a_j  ≥  (1+ρ) Σ_j w_j m_j.                         (1)

Here ρ is the exponential growth rate of the projective multiplicities
in a minimal resolution of a special precover of Γ/rad Γ in L C.
Their sum is unbounded. Both w and ρ may depend on H.

A single test with m_j>0 and a_j≤2m_j for all j suffices for counting,
even in the case of equality throughout (1). Equivalently one may
use a nonnegative rational combination of tests with these inequalities.
In this sufficient condition one can ignore the vertices whose
Γ-simples belong to the right class of L C.

## The presentation test

The [proper realization](2026-12-16-101142-persistent-hom-relations-on-relative-syzygies.md)
gives the resolving class L C with complete pair and right class V_H.
Its count discrepancy equals that of C by
[additive invariance](2026-12-26-115644-discrepancy-under-finite-additive-changes.md).
Associate to f the right Γ-module

    Q = coker(Hom_A(P',H) → Hom_A(P,H)).

Its coordinate dimensions are a_j, and the coordinates of its top
are m_j by radicality. Every right module occurs this way by a minimal
projective presentation. In fact the test is equivalent to D Q∈V_H,
where D is vector space duality.

To see this put Z=coker f and choose g:Z→P'' a left add H-approximation.
This gives an epimorphism from Hom_A(P'',H) onto Hom_A(Z,H), the
kernel of the presentation arrow. Tensoring this start of a projective
resolution with L X gives the complex

    Hom_A(P'',X) → Hom_A(P',X) → Hom_A(P,X).

The homology at the middle is Hom_A(Z,X) modulo the maps factoring
through add H. It is Tor₁^Γ(Q,L X), which vanishes for all X∈C
exactly when g is a left C-approximation. This proves the equivalence.

The [large socle criterion](2026-12-27-082224-a-large-socle-criterion.md)
applied to D Q proves the sufficient condition. Clear denominators
by direct sum for rational combinations. If a Γ-simple belongs to
V_H, its dual is represented by a test with a=m the corresponding
unit vector. Adding enough such tests proves the assertion about
ignoring vertices.

## Simultaneous inequalities

Let Z₀ be a special precover domain of Γ/rad Γ in L C. Put
Z_n=Ω_Γⁿ Z₀, write β_n for the column of projective multiplicities
in the cover of Z_n and b_n for their sum. If counting fails,
[bounded syzygies](2026-12-27-082224-specializing-bounded-syzygies.md)
force b_n unbounded. In particular every b_n is positive.

For any test put u_n=dim(Q⊗_Γ Z_n). Then

    mᵗ β_n ≤ u_n,        u_n + u_{n+1} = aᵗ β_n.

Projecting Q onto its top gives the inequality. The equality uses
vanishing of Tor₁ against the cover sequence for Z_n. Hence

    mᵗ β_{n+1} ≤ (a−m)ᵗ β_n.                                   (2)

There is a constant c>0 such that b_{n+l}≤c b_n b_l for all n,l.
Indeed dim Z_n≤c b_n with c the largest dimension of a projective
indecomposable. A special precover built along a composition series
of Z_n from the individual simple precovers has Z_n as a summand.
Each minimal simple precover is a summand of Z₀. The projective
horseshoe on this filtration gives the bound on the l-th Betti
number, using the [special horseshoe](2026-10-21-031616-finite-completeness-certificates.md)
for the filtration itself.

It follows that ρ=lim b_n^{1/n}=inf_{n>0}(c b_n)^{1/n}. This is
finite and at least one. For 0<t<1/ρ form

    B(t)=Σ_{n≥0} tⁿ β_n,          b(t)=Σ_{n≥0} tⁿ b_n.

The lower bound b_n≥ρⁿ/c gives b(t)→∞ at the right endpoint.
Take a limit w of B(t)/b(t) along a sequence tending to that
endpoint. Summing (2), dividing by b(t) and taking this same limit
for every f proves (1).

In fact (1) holds also for any radical presentation satisfying

    Ext_Γ^n(Z₀,D Q)=0   for n≫0,

since this gives (2) after discarding a finite prefix. Thus the
support of w avoids every vertex whose simple has eventual vanishing.
A presentation with that eventual vanishing, m>0 and a≤2m
coordinatewise also suffices for equality by eventual monotonicity
of the positive weighted sums mᵗ β_n.

## Interpretation over A

For example one may take H=A⊕M up to basic summands, where M is the
[minimal ordinary generator of first syzygies](2026-12-26-162325-the-minimal-ordinary-generator-of-the-syzygies.md).
[Detection on those syzygies](2026-12-26-152328-deletion-down-to-a-single-syzygy.md)
means the weights can have support only on summands of M.
The inequalities constrain maps with arbitrary projective summands
in the source and target, while the positive weight test needs to
cover only the types in M.

For each f the condition on its cokernel is finite. One can compute
a left add H-approximation g and test surjectivity of precomposition
by g into a single object of C lifting Z₀. Indeed vanishing of
Ext¹ from that precover to D Q suffices by the filtration construction
above. No existence of a sufficient test for arbitrary C has been
proved.
