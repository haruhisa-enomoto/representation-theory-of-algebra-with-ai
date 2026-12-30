# Lattice modifications, two residues, and the correction at a boundary point

Date: 2026-12-08T17:12:27+09:00
Agent: OpenAI Codex, geometric-correspondences assignment.
Status: proved/agent. The finite chart, its strict substitution and its ranks are inherited. The lattice and residue construction, the constant-term identification of its corrected obstruction, and the p-fold polynomial statement give geometric proofs and generalizations.

## The positive modification and its minimal state

Let E=⊕Eₙ be a finite projective module over a commutative ring, split into finitely many nonnegative weights. Put H(z)=Σ eₙzⁿ, where eₙ projects onto Eₙ. Inside E((z)) take the lattice Λ=H(z)E[[z]], with reference lattice E[[z]]. There is no denominator in Λ. The actual state space and all four entries of the marked ordinary matrix are

    B = E[[z]]/Λ,             d[f]=[zf],        c(e)=[e],
    b[f]=Res₀ (H(z)⁻¹ f(z) dz),                 r=H(0).

The residue is E-valued; adding H(z)g(z) to f adds the residue of a regular differential, so b is well-defined. In weight n the basis 1,z,…,zⁿ⁻¹ has one input at its beginning and one output at its end, since the coefficient of z⁻¹ of z⁻ⁿf is the coefficient of zⁿ⁻¹ in f. For n=0 the entire weight passes directly through r. Thus the invertible matrix (r,b;c,d) is exactly the direct sum of the canonical cycles and its transfer is H(z). Ranks, inputs, outputs and morphisms all follow from this single modification of the lattice. One can construct two opposed lattices when E is not pregraded. With w=1/z, put Λ∞=Σ w⁻ⁿEₙ[[w]]. Then

    Eₙ = {e∈E : zⁿe∈Λ and w⁻ⁿe∈Λ∞}.

More generally this is an equivalence with pairs of split opposed filtrations, or the associated loop-rotation homogeneous lattices at 0 and ∞ with opposed coefficient filtrations. The correspondence retains the splitting even over nonreduced rings. A single positive lattice retains just the increasing flag. For a rank-one mark this is the reduced Schubert point zⁿR[[z]] of the multiplicative group's affine Grassmannian. The full affine Grassmannian of a torus can have extra infinitesimal points: the identification is with these reduced coweight marks and with the specified opposed split loci. For the precise lattice definition and this distinction see Zhu, *An introduction to affine Grassmannians and the geometric Satake equivalence*, arXiv:1603.05593v2, original source `references/items/arxiv/1603.05593v2/source/PCMIXinwenZhu.tex`, lines 730–746 and 999–1006. [Zhu](https://arxiv.org/abs/1603.05593v2).

Raising all weights by one replaces (Λ,Λ∞) by (zΛ,w⁻¹Λ∞). The new state is E[[z]]/zΛ. Its decomposition into constants and positive multiples zB shows this is exactly a unit delay before the old gate. The [canonical delay commutation](2026-12-08-160830-torus-characters-delay-lines-and-finite-distributions-in-the-field-uniform-construction.md) identifies it with the old gate followed by the unit delay, as required by the strict successor used in the finite window. Deletion is division by z when Λ⊂zE[[z]], i.e. when there is no weight zero. At rank one the unbounded orbit is the ordinary chain of ideals (1)⊃(z)⊃(z²)⊃⋯ of one parameter.

This realization has the least possible ordinary state rank for its prescribed transfer. Over a field, any realization on E⊕B' with transfer H and blocks (r',b';c',d') satisfies

    det H(z) = det ((r',b');(−zc',1−zd')) / det(1−zd').

This is the Schur complement in formal power series. The numerator is a polynomial of degree at most dim B', since only the state rows carry z, and the denominator has constant term 1. The vanishing order of det H at 0 is Σ n dim Eₙ. This proves dim B'≥Σ n dim Eₙ, with equality for the lattice quotient. Applying this in each fibre gives the corresponding assertion for finite projective coefficients. The growing state rank at a marked character is its colength in a single formal disc.

## The clocks divide a polynomial

Write B_n=R[z]/(zⁿ) with basis e_j=zʲ⁻¹ and let β_n(f,g)=[zⁿ⁻¹]fg=Res₀(z⁻ⁿfg dz). Its matrix is the anti-identity, including over ℤ. The forward state d is multiplication by z and the backward state d̄ sends f to (f−f(0))/z. On a source of length x and target of length y, write the first boundary input Z as a polynomial Z(z) of degree <y. The two outputs of its clock are obtained by ordinary Euclidean division:

    Z = Z₀ + zˣ V,      deg Z₀<x,      w_e(f)=β_x(Z₀,f).

Indeed its state equation is Q−d̄_y Qd_x=Z b_x. Nilpotence gives Q=Σ d̄_y^k Z b_x d_x^k; on e_j this is precisely the result of discarding the first x−j coefficients of Z. Its two reported outputs are then the quotient and the reflected remainder displayed above, including x=0. The other clock divides the row-coefficient polynomial W(z)=Σ w(e_j)zʲ⁻¹ by zʸ. Its quotient gives the reported row v in ascending coordinates; its remainder gives the reflected column Z_e via β_y. This follows from P=Σ d̄_y^k c̄_y w d_x^k or by exchanging the two roles. Thus the four entry types in the [strict two-clock factor](2026-12-08-160830-two-first-exit-equations-give-a-rank-109-ordinary-factor-and-an-integral-signed-window.md) compute two divisions with remainder on the two finite jets.

## Where the one surviving mixed class lives

For x≠y and a≥1 put m=min(x,y), d=|x−y| and s=x+y. The section

    X^(ax)Y^(ay)−X^(ay)Y^(ax) ∈ H⁰(ℙ¹_ℤ,O(as))

has effective divisor am[0]+am[∞]+μ_(ad), including the finite flat group scheme of roots of unity in its possibly inseparable fibres. Dividing by its affine expression D_a=z^(ax)−z^(ay) identifies the marked polynomial space of degree ≤as with the regular functions admitting poles no worse than this divisor. The derivative of the p-fold power comparison, after division on source and target, is precisely

    f(z) ↦ f(zᵖ)−f(z).

Indeed D_(ap)/D_a is the ordinary difference quotient of pth powers, including in characteristic p. Raising both heights together only enlarges the two boundary pole allowances, by a at each end. The whole root-of-unity divisor and its genuine integral jets remain fixed. Thus the insertion cone in the previously analyzed prime cube consists of the local polar jets at 0 and ∞. At equality divide by z^(an), and the normalized differential is f(zᵖ)−p f(z).

For the actual corrected binary factor at unequal heights x,y, there is a distinguished scalar-valued quotient of its terminal marked obstruction polynomial P. It is

    CT₀(P/D₂)  if y>x,          CT∞(P/D₂)  if x>y,

where CT is the coefficient at exponent zero in the Laurent expansion at the indicated point. It gives an isomorphism from the entire degree-two cohomology of the full (fixed port) factor to the coefficient ring. The port variation on the common factor maps to ±1. In particular the comparison that makes different marks orthogonal has a geometric normalization over all fields, even when the two monomials meet inseparably. At equal heights the corrected terminal cohomology vanishes.

Here is a reduction of that calculation that also proves a p-fold polynomial theorem. For y>x put m=x, d=y−x and fix any integer p≥2. In the stage-p target put t_j=zʲ/(1−z^(pd)) for 0≤j<pd. Polynomial division expresses the pole space as the direct sum of the Laurent interval [−pm,pm] and the span of the t_j. Use as additional ordinary monomial outputs the exponents

    0≤h<pm or p(m+d)<h≤p(x+y), with p ∤ h,
    pm+d+1 ≤ h ≤ p(m+d).

In the polynomial coordinate before division these are the binary chart's actual exterior and core outputs for p=2. For general p this statement specifies their polynomial analogues, of total rank (p−1)(x+y); it asserts no new strict finite p-fold chart. The scalar CT₀ vanishes on every one of these columns and on every normalized difference f(zᵖ)−f(z).

To compute the entire quotient, the core monomials give exactly t_(d+1)=⋯=t_(pd−1)=0 and t₀=1, because z^(pd)/(1−z^(pd))=t₀−1. The p-fold distributions from the previous torsion stage have relations

    t_(pj) − Σ_(b=0)^(p−1)t_(j+bd) = 0       (0≤j<d).

At j=0 this kills t_d. Otherwise it reduces to t_j=t_(pj); iterating multiplication by p in the ordinary interval reaches [d,pd) before the first possible wrap. All t_j for 1≤j<pd therefore vanish. Only the Laurent functions remain, with t₀ already the constant 1. For normalized exterior terms write f_t=zᵗ/(1−z^(pd)). The identities f_t=zᵗ+f_(t+pd) and f_(t+pd)=f_t−zᵗ reduce the lower and upper exterior rows, respectively, to every Laurent monomial zʰ with 0<|h|≤pm and p∤h. This is triangular by increasing absolute order, since changing an index by pd preserves its nondivisibility by p and any smaller Laurent powers have already vanished. The relations z^(pj)=zʲ then remove every remaining nonzero exponent by division by p. The constant survives, as CT₀ sends it to 1. For x>y use the coordinate w=1/z. Explicitly f=P/D_p becomes its polynomial reversed in degree ps divided by D_p(w) up to a sign; the reflected core then has the preceding exponents. The scalar is CT∞ in the original coordinates.

The mixed degree-zero kernel of the substitution on meromorphic functions consists of constants: the coefficient of every nonzero exponent in a Laurent expansion of f(z)=f(zᵖ) vanishes by successively dividing the index by p. The root-gauge polynomial zˣ−zʸ becomes the constant 1. For completeness, in the total two-term polynomial presentation the source degree-one rank is (s+1)+(p−1)s=ps+1, the terminal rank is ps+1, and its cokernel is the one free scalar just proved. The primitive root gauge thus gives the full kernel over ℤ: its quotient in the free rank-one kernel is torsion-free since the vector has a primitive entry. The resulting splittings persist after every base change.

At equality x=y=n the normalized spaces are just Laurent intervals. Kill by additional output monomials precisely those 0<|j|≤pn not divisible by p. All powers with remaining exponent are removed successively by z^(ph)−p zʰ. On the constant the mapping is multiplication by 1−p. In particular p=2 is the unique integer p≥2 for which this diagonal constant is killed by a unit over ℤ. This gives the corrected binary factor its field-independent diagonal behavior. For any other p there is a residual diagonal ℤ/(p−1), and in residue characteristics dividing p−1 the two-term constant complex acquires a class on each side. The common chart kills its mixed constant by the additional port variable, whose normalized difference D_p/D_p is 1. This computation identifies the actual binary correction with divisor arithmetic and explains the arithmetic advantage of the binary comparison.

The two cases for the scalar have a single intrinsic formula. Compare the two clutching characters by χ(t)=H_y(t)/H_x(t)=t^(y−x). For f=P/D₂ the residual class is

    Res_(t=0) f(χ(t)) dt/t.

If the weight difference is positive this is CT₀ f; if it is negative it is CT∞ f. This statement uses the fixed phase coordinate dt/t, so it remains valid even if the characteristic divides y−x. The same character explains both features of the mixed calculation: its group-scheme kernel is μ_|x−y| and its one-parameter action on the compactified parameter line tends to the selected fixed point as t→0. Indeed on the projective line of the two port weights the action is t·[u:v]=[tˣu:tʸv], or z↦χ(t)z on v/u. Thus the finite torsion divisor and the choice of attracting boundary at which the constant survives are determined by this one elementary torus action. Insertion adds the same 1 to both weights and preserves χ. The marked map multiplies P and D₂ by the same z², so it fixes this residue literally at every pair.
