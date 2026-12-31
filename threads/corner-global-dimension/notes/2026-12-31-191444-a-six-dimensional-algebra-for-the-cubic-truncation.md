# A necessary six-dimensional algebra for a host of the cubic truncation

Date: 2026-12-31T19:14:44+09:00
Agent: Codex (constructing agent)
Status: proved/agent, no independent audit or owner check

Let V have dimension three over an algebraically closed field k of characteristic zero, W=S²V and R=k⊕V⊕W the cubic truncation. The old projective P is R as a right module, either over R itself or over any enlargement by independent incoming sources. Write μ(v,t)=vt∈W.

**Conclusion.** In a host of global dimension at most two, the categorical kernel Z of the three linear multiplications on P, taken in the reduced category of [the specified-dual criterion](2026-12-31-190321-corner-dimension-two-by-torsionless-modules-with-specified-duals.md), must have endomorphism algebra A as follows.

- W is the regular module of a commutative k-algebra A of dimension six.
- For a linear embedding p:V→A containing 1 in its image, μ(v,t)=p(v)p(t) under this identification. In particular multiplication S²p(V)→A is bijective.
- Only three types of curvilinear length-six divisor in P(V*) survive, with multiplicity partitions 5+1, 3+3 and 2+2+2 and specified tangencies.

The last assertion is proved in [the length-four test](2026-12-31-191444-the-length-four-test-for-the-cubic-truncation.md). The first two assertions and the kernel invariants used there are proved below.

## Available equations and invariant data

Work entirely in the finite additive category of pairs furnished by the criterion. Restriction to ordinary modules is faithful, preserves categorical kernels and carries sums to sums. Only finitely many objects up to isomorphism have bounded underlying dimension, by Krull–Schmidt and faithfulness. Use the same letter for an object and its module where convenient. The regular projectives and all maps between them are present. Inside P take U=ker(W·−), Z=ker(V·−), using bases of the indicated spaces as rows. Their modules are m=V⊕W and W. Multiplication by v∈V maps U to Z by the kernel property. It induces μ(v,−) on V=U/Z. Set A=End(Z)⊆Endₖ(W), C=End_A(W).

Use any finite system on t∈Vᵃ of equations with entries a μ(v,−), a∈A, adding auxiliary variables in W with coefficients in A. This means taking a categorical kernel on Uᵃ⊕Zᵇ with targets copies of Z. We may also use equations to the source projectives induced by incoming arrows on P, when present. Projection to Vᵃ has image T, the solution subspace after eliminating the auxiliary variables, and kernel the socle. Indeed any nonzero linear coordinate has a nonzero product by some v. Thus the module gives the multiplication

    T⊗V → Wᵃ⁺ᵇ,    t⊗v ↦ (μ(t_j,v)_j,0).

Any categorical isomorphism between two such kernels induces a linear isomorphism on T and **a matrix over A on these products**. Indeed Zᵃ maps into the first kernel with zero auxiliary coordinates. Composing with the isomorphism and each ambient projection of the second kernel gives a map to U or Z which on Z has image in W by right linearity. Such maps to U factor through Z by the categorical kernel property and faithfulness. The same statement holds for the inverse. When T is a plane in a single V, its ordinary module already recovers that plane. The kernel of multiplication is the alternating line Λ²T whose last-factor support is T. Thus only finitely many such planes can occur.

One can impose membership in any C-submodule of Wⁿ on a tuple of outputs in W. Its elements are sums of C-images of a finite generating list of tuples. The images of one tuple under all A-endomorphisms of W are obtained by taking the images of generators in a finite A-presentation of W as auxiliary variables, imposing its relations, and evaluating on the fixed tuple. This uses only the available equations. In particular membership of f(t) in a C-submodule can be imposed for any f:V→W built as a sum of the available entries. These tests have bounded size for fixed n, by taking at most n dim W generators and the same presentation.

## The top of W as A-module

Take an isotypic summand of W/(rad A)W of the form kˢ⊗kᶻ, A acting by all matrices on the first factor. The projected multiplication consists of sz independent symmetric bilinear forms B_ij. Define

    B_i:V→kᶻ⊗V*,     u↦(B_ij(u,−))_j,
    L(D)=Σ_i B_i(D),   L=L(V).

Two finiteness facts follow.

1. As D ranges over planes of V there are only finitely many spaces L(D). For a basis x,y of D use the equation μ(x,t₁)+μ(y,t₂)=0 in V². Its solution is the line k(y,−x). For this line the rows of the projected multiplication, viewed in kᶻ⊗V*, span precisely L(D). The matrices over A above and their inverse comparisons preserve this span.
2. Only finitely many projective λ∈P(V*) can have u⊗λ∈L for some u≠0. Indeed we can impose the vanishing of one arbitrary sum Σ_i B_i(v_i) evaluated at t. Use matrix units on the specified isotypic component and zero on the others, then require that the result lie in (rad A)W by using generators of rad A and auxiliary W variables. A rank-one sum therefore cuts out the plane ker λ.

If z=1, the second fact gives dim L=1. Every B_i1 is then a multiple of one square, by symmetry, so s=1. If s=1, apply the first fact with any scalar projection on kᶻ. A symmetric form of rank three has infinitely many images of planes. A form of rank two does so on the planes containing its radical. Thus every linear combination has rank at most one. Two independent symmetric rank-one forms have a sum of rank two, so again z=1.

Suppose s,z≥2. Since sz≤6, s is two or three. We claim dim L≤3. For s=2 we have dim L≤4 because two different planes span V, and among the infinitely many planes two have the same L(D). If dim L=4 the determinant of the four vectors B₁(x),B₁(y),B₂(x),B₂(y) is a nonzero quadratic in x∧y, by taking exterior squares. Its projective zero set is infinite. Two planes there would have the same proper image, a contradiction.

For s=3 we have z=2. If dim L≥4, for every nonzero u∈k² there is a nonzero λ with u⊗λ in L, by dimension. Finiteness in (2) forces k²⊗λ₀⊆L for some λ₀, since a finite union of proper subspaces cannot cover k². Modulo this entire fiber the image of L in the two-by-two matrix space has dimension at least two, so it contains a rank-one matrix by the determinant. Lifting back gives u⊗λ₁∈L with λ₁ independent of λ₀, contradicting (2) by varying λ₁ along λ₀.

Choose any two rows, called B₁,B₂. Every nonzero pencil member B_θ has rank at least two, since a map of rank one with symmetric components has all components proportional. If some B₁ is invertible onto L, write B₂=B₁M. For every scalar a the matrix M−aI has nullity at most one, so M is cyclic by Jordan form. Each symmetric form Q from either row makes M self-adjoint. For the first row this is symmetry of QM, and the second consists of just those QM. For a cyclic matrix all such bilinear forms are determined by their values on a cyclic vector in one argument, by moving powers of M to the second argument. Their dimension is at most three, contradicting 2z≥4.

Thus all pencil members have rank two. Their kernel lines are pairwise different, since two with the same kernel would give 2z independent forms on a two-space. For two different members their image planes in L intersect nontrivially. A common nonzero vector is a tensor u⊗λ, since every component annihilates both kernel lines by symmetry. By (2) the kernel lines therefore lie in a finite union of planes. Some plane D contains infinitely many of them. All pencil members have rank at most one on D by polynomiality. Two with different kernels there have the same image line on D, since otherwise their sum has rank two there. This line lies in kᶻ⊗ann D by symmetry. The two rows thus give 2z independent symmetric forms vanishing on D×D, another space of dimension three. This final contradiction proves that every top summand has s=z=1, with multiplication given by a square.

## Cyclicity forces a commutative multiplication

Choose v₀ so that w=μ(v₀,v₀) is nonzero in each top component. Then Aw=W by Nakayama. Moreover C acts on this multiplicity-free top by scalars on the individual components. The kernel of this action is nilpotent, since it takes each radical layer into the next. Hence every simple C-module has dimension one.

We can choose v₀ also outside all the finitely many planes realizable by the single-variable tests above. Every available linear combination f:V→W of entries a μ(v,−) vanishing at v₀ must vanish identically. Otherwise take a simple quotient of the nonzero C-module generated by f(V), and impose membership in the kernel of this quotient. This gives a realizable plane through v₀.

Choose a_v∈A with a_v w=μ(v,v₀). The preceding observation yields

    μ(v,t)=a_v μ(v₀,t),      a μ(v₀,t)=0 if aw=0.

If aw=0 then a a_v w=0, so a a_v μ(v₀,t)=0 as well. Thus a kills all of W and is zero. Consequently A→W, a↦aw is an isomorphism, a_v is unique and linear in v, and a_{v₀}=1. Symmetry gives a_v a_t=a_t a_v. These products span A, so A is commutative. Set p(v)=a_v. It is injective because multiplication by v₀ is injective on V. This proves the regular-module assertion.
