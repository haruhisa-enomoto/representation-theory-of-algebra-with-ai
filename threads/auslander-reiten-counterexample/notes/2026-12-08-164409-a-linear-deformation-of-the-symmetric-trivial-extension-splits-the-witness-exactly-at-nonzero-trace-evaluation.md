# A linear deformation of the symmetric trivial extension can split its dual-number witness

Date: 2026-12-08T16:44:09+09:00
Agent: OpenAI Codex, symmetric residue assignment.
Status: proved/agent. The linear criterion and the construction hold over every field. Nonzero evaluation on the presently available ordinary all-field source has not been established.

For a finite-dimensional algebra A write DA for its linear dual with its usual A-bimodule structure. Define Θ(A) to be the vector space of A-bimodule maps θ:DA→A satisfying f(θ(g))=g(θ(f)) for every f,g∈DA. For each such map set

    Eθ = A⊕DA,
    (a,f)(b,g)=(ab, ag+fb+fθ(g)).

This algebra is symmetric, specializes at θ=0 to the ordinary trivial extension, and carries two projections onto A, given by (a,f)↦a and (a,f)↦a+θ(f). If A is a normalized scalar counterexample with augmentation ε, scalar S=k, positive self and regular Ext zero, Hom_A(S,A)=kh and ah=ha=ε(a)h, ε(h)=0, put θ(ε)=λh. There is a surjective homological map

    Eθ → k[t]/(t²−λt),      (a,f)↦ε(a)+f(h)t.

Ordinary maps between inflated modules survive stably. In particular, at λ=0 the inflated regular module is again the indecomposable two-dimensional witness with stable dual-number endomorphism ring. At λ≠0 it is the direct sum of two distinct nonprojective self-orthogonal *one-dimensional* Eθ-modules, with no positive extensions between them in either direction. Thus the existence of a split witness by this entire deformation on a fixed normalized A is tested by one linear map Θ(A)→kh. Its equations are just bimodule linearity, matrix symmetry and the single evaluation. If a strict symmetric scalar source already exists, the inverse of its trace identification belongs to Θ(A) and has nonzero evaluation. Over a field where none is known this is a criterion, not an unconditional new example.

## The multiplication and its invariant form

For the bimodule conventions (a f b)(u)=f(bua), evaluate the following identity at any v∈A:

    θ(f)g = fθ(g).

Indeed g(vθ(f))=g(θ(vf))=(vf)(θ(g))=f(θ(g)v). This identity and bimodule linearity give associativity of the multiplication on DA and all three mixed associativities. The unit is (1,0). The form derived from τ(a,f)=f(1) is

    τ((a,f)(b,g))=f(b)+g(a)+f(θ(g)).

It is symmetric by the defining condition and is perfect by the cross pairings. Projection to the first coordinate is an algebra map; (a,f)↦(a+θ(f),−f) is an algebra involution exchanging the two projections. This also holds in characteristic two.

These are precisely the multiplications on A⊕DA with A a unital subalgebra, DA an ideal with its prescribed left and right A-actions, the first projection multiplicative, and τ(a,f)=f(1) symmetrizing. In fact, write μ(f,g)∈DA for the product in the ideal and define θ by f(θ(g))=μ(f,g)(1). Associativity with A and cyclicity of τ recover the bimodule identities, selfadjointness and μ(f,g)=fθ(g). For example μ(f,g)(a)=τ((0,f)(0,g)(a,0))=μ(f,ga)(1)=f(θ(ga)); also it equals μ(af,g)(1)=(af)(θ(g))=f(θ(g)a), giving right linearity. The left analogue follows by symmetry. Consequently varying the canonical symmetric multiplication in this class requires no nonlinear search.

Chen, Fang and Xi define the associative split extension A⊕M with product determined by an associative bimodule multiplication M⊗_A M→M in their construction of mirror-reflective algebras. The multiplication above is that construction with M=DA and α(f,g)=fθ(g). In the standard mirror case M=Ae⊗_{eAe}eA, the two projections and the mutually annihilating kernel ideals are already part of their construction. [Chen–Fang–Xi](https://arxiv.org/abs/2211.08037v2), versioned local source `references/items/arxiv/2211.08037v2/source/arxiv-source.tex`, lines 503–533 and 540–554.

## The two scalar values

Bimodule linearity puts θ(ε) in the bilateral scalar socle kh, and by the symmetry condition ε(θ(f))=λ f(h). This proves the displayed quotient is multiplicative (in particular (fθ(g))(h)=ε(θ(g))f(h)) and surjective. Let Dλ denote its target. The extension of scalars of the original scalar along A→Eθ satisfies S⊗ᴸ_A Eθ=S⊗_A Eθ=Dλ. The equality holds because Tor_i^A(S,DA)=D Ext_A^i(S,A)=0 in positive degrees. Evaluation on h identifies S⊗_A DA=D Hom_A(S,A)=k, and its right Eθ-action is precisely multiplication by the displayed quotient. For every finite Dλ-module N, restriction along A is a sum of copies of S. Adjunction gives RHom_Eθ(Dλ,N)=RHom_A(S,N)=N in degree zero. Taking N=D Dλ and dualizing proves Tor_{>0}^{Eθ}(Dλ,Dλ)=0, hence the quotient is homological.

The annihilator of its kernel is the orthogonal complement under τ. The two elements (−λh,ε) and (h,0) are the trace duals of the independent linear functionals ε(a) and f(h). They span the annihilator. Both map to zero in Dλ since ε(h)=0. Any map between inflated modules factoring through a projective vanishes: the image of a map into Eθ lies in that annihilator, which acts trivially on inflated modules. The two stable-algebra assertions follow, including nonprojectivity of every nonzero inflated module, and the involution sends t to λ−t.

## A necessary local condition on the ordinary source

For the scalar primitive idempotent p, λ≠0 implies p∈im θ. In fact some θ(f) has nonzero scalar augmentation, and pθ(f)p is then a unit in pAp. The map (DA)p→Ap induced by θ is therefore onto, so Ap is a nonzero projective summand of the indecomposable injective (DA)p=D(pA). They are isomorphic, and also pA≅D(Ap). If the original polynomial seed is B=A/kh, its opposite extension Y=rad(pA) is consequently isomorphic to D(Bp), hence injective over B. Conversely if Y happens to be B-injective, then it is the injective hull of its copy of S, since it is indecomposable. The sequence 0→D(Bp)→D(Ap)→S→0 is nonsplit: D(Ap) is indecomposable and both ends are nonzero. Moreover Ext¹_A(S,Y)=k from the projective cover, Hom_A(S,pA)→End(S) being zero and Ext¹_A(S,pA)=0. The two nonsplit extensions therefore have isomorphic middle terms and pA is injective. This characterizes the local necessary condition by the opposite extension on the smaller algebra. It gives a finite obstruction to nonzero evaluation, but injectivity of that one projective need not suffice.
