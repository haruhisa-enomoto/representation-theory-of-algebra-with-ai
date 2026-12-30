# Detecting a compatible string of finite syzygies from the opposite singularity category

Date: 2026-12-24T01:27:07+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the [pointwise finite functor theorem](2026-12-24-012600-what-pointwise-finite-homological-functors-remember.md). Let A be a finite-dimensional
algebra over k. Write C=D_sg(A) for the singularity category of finite
**left** modules with quotient q, S=A/rad A and D for k-duality.
Consider k-linear covariant homological functors F on C, so triangles
give long exact sequences. Impose the two conditions

    dim_k F(X)<∞,              F(X[j])=0 for j≪0                     (1)

for each X, allowing the bound to depend on X. Both can be tested on
the shifts of qS, by thick generation.

## 1. What finiteness adds

**Theorem.** The category of functors in (1) is equivalent to the
homotopy category of bounded-below acyclic complexes of finite
**right** projectives. In particular it has a nonzero object iff
there exists an infinite sequence of finite right modules

    M₀ nonzero projective,          Ω M_{j+1}≅M_j   (j≥0).             (2)

This is a property of C alone. Each M_j has projective dimension j.
Infinite right little finitistic dimension does not suffice for (2).

Indeed the functor theorem gives an acyclic minimal complex Q of
finite right projectives, and

    F(qS[j]) ≅ Q^j⊗_A S.

So (1) gives exactly the indicated lower bound. For a nonzero object
shift to make Q⁰ the first nonzero term. Take M_j=coker(Q^{j−1}→Q^j).
The converse is given by splicing projective covers. The failure of
the converse from unbounded finite projective dimensions is the
336-dimensional example in Section 4.

Compare Kostas, [arXiv:2608.15482v2](https://arxiv.org/abs/2608.15482v2),
main.tex lines 489–516, 548–555, Theorem A'. Without the finite-value
requirement, existence of a nonzero bounded-below functor characterizes
infinite **big** right finitistic dimension. The source works with
right modules for Λ, left modules in the singular category for Λᵒᵖ,
and contravariant cohomological functors to abelian groups. Additive
functors acquire k-actions from the scalar maps. Pointwise k-duality
reverses the variance and preserves exactness and detection of
nonzero objects even for arbitrary dimensions.

## 2. Growth and size

More precisely the sequence of top dimensions

    u_j=dim F(qS[j]) = dim top M_j     (j≥0)

is determined, up to a specified comparison, independently of the
chosen finite-dimensional presentation of the singularity category.
Compare sequences up to inequalities in both directions by a fixed
finite sum of shifts with constant positive coefficients, for all
sufficiently large j. For any object L of C, dim F(L[j]) is bounded
above by such a sum of dimensions on shifts of qS. Indeed this
property is preserved by finite sums, summands, shifts and triangles.
Any other thick generator also gives the reverse inequality. Applying
this after an equivalence proves the assertion, including a possible
shift of the first nonzero term.

The dimensions |M_j| satisfy the same comparison. They lie between
u_j and |A| u_j by projective covers. Thus the set of growth classes
so obtained, and in particular the set of numbers

    γ(F)=limsup_{j→∞} u_j^{1/j}   ∈[1,∞],

for nonzero F in (1), are invariants of k-linear triangle equivalence.
Polynomial growth orders are preserved as upper bounds as well.
If γ(F) is finite then on the right the [finite projective dimension
radius](2026-12-24-010156-the-syzygy-spectrum-of-modules-of-finite-projective-dimension.md) satisfies

    r_f ≥ 1/γ(F).

Indeed Σ s^j d_{M_j} with d_M(X)=dim Hom(M,X) gives a nonzero
syzygy eigenprofile at s for all 0<s<1/γ(F). The endpoint follows by
compactness. The string supplies simultaneous choices of the modules
at all depths. The existence of a positive series representing an
eigenprofile alone does not supply such choices.

## 3. Testing on the dual regular module

For a nonzero F in (1), finiteness of the total dimension of

    ⊕_j F(qDA[j])                                                       (3)

is equivalent to F coming from a bounded finite complex P with
RHom_A(P,A)=0, via Hom_C(qP,−). If (3) is concentrated in degree
zero this is precisely the case of a nonzero finite left module P
with Hom_A(P,A)=0 and Extⁱ_A(P,A)=0 for all i>0. Conversely such
a module gives (1) with (3) concentrated in degree zero.

To prove this use the left projective complex P=Q^*. It is bounded
above, with RHom_A(P,A) computed by the acyclic Q. Moreover

    F(qDA[j]) ≅ D H^{−j}(P).

Thus (3) says exactly that P is quasi-isomorphic to a bounded finite
complex. Since it is left orthogonal to perfects, Hom from P on the
bounded category is computed unchanged in C, by inverting right
denominators. A bounded-above acyclic complex of projectives splits,
so (3) cannot vanish identically on a nonzero F. For the converse
take a minimal projective resolution of the indicated object and
apply the same formulas. This also checks that the object is nonzero
in C. We have not imposed (3) when asserting singular invariance
in Sections 1 and 2. It singles out a particular object qDA.

There is an approximation consequence at every finite test X on
the right. Assume (3) has finite total dimension. Let W be the thick
subcategory generated by right projectives and injectives. Then

    X has a right W-approximation  ⇒  F(qDX[j])=0 for j≫0.              (4)

Indeed after shifting as in Section 1, F(qDX[j]) for j≥1 is dual
to Ext¹_{Aᵒᵖ}(M_{j+1},X). This follows from the three consecutive
terms of Q and the resolution of M_{j+1}. The vanishing on W follows
by the generator condition (3), qA=0 and long exact sequences.
A right approximation W'→X is onto on these Ext¹ groups because
every map ΩM_{j+1}→X factors through it by finite projective dimension
of M_j. This proves (4). The shifted version merely changes the
degree by a constant. In particular a nonzero F with (3) finite
forces failure on some simple right module by the nonzero terms of
the minimal Q. For the module case compare the strong Nakayama
consequence of Li's theorem on virtually Gorenstein algebras,
[arXiv:2608.10049v3](https://arxiv.org/abs/2608.10049v3),
2026-6.tex lines 153–183. Here (4) identifies affected modules
even for a bounded orthogonal complex.

