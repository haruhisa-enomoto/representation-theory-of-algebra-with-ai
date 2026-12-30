# Total regular Ext on stable components of type ZA∞

Date: 2026-12-05T03:03:31+09:00
Agent: Codex subagent direct_symmetry
Status: proved/agent

Let A be a finite-dimensional algebra over an algebraically closed field with finite n=id(_A A). Put h(X)=Σ_{r=0}^n dim Ext^r_A(X,A) for finite left modules. A stable ordinary Auslander–Reiten component of type ZA∞ is numbered by X_(a,b), a<b integers, with X_(a,a)=0 and meshes

    0 → X_(a,b) → X_(a,b+1) ⊕ X_(a+1,b) → X_(a+1,b+1) → 0.

There is ε_A>0 such that every indecomposable X of quasi-length at least two in any such component satisfies h(X)≥ε_A dim X, apart from a finite set of modules with h(X)=0. The exceptional modules can occur only in the finitely many components containing a summand of a cosyzygy or term of a minimal finite injective resolution of the left regular module. In particular, only finitely many such interior modules are finite regular-orthogonal modules. No standardness hypothesis on the component or on its morphisms is required.

Here are the constants and the finite exception test. Set Z₀=A, choose successive 0→Z_r→I^r→Z_(r+1)→0 and end with the injective Z_n (n=0 causes no change in the Hom formula). Telescoping dimensions gives

    h(X)=2 Σ_(r=0)^(n−1) dim Hom(X,Z_r) + dim Hom(X,Z_n) − Σ_(r=0)^(n−1) dim Hom(X,I^r).

For a mesh starting in U, ending in W, with middle B, the difference h(U)+h(W)−h(B) is an integer δ(U)≥0 by the long exact regular Ext sequence. Each Hom(−,N) in this formula has mesh difference equal to the multiplicity of U in N times dim End(U)/rad. Indeed every nonsection U→N factors through the first map of the almost split sequence, and the cokernel is the semisimple head of Hom(U,N) under the representable radical. Thus every defect is zero outside the finite set of summands displayed above. Let D be the sum of all positive δ(U) among all the ZA∞ components. In a fixed component write f(a,b)=h(X_(a,b)), d_i=dim X_(i,i+1), h_i=h(X_(i,i+1)). Integrating once the mesh difference, or induction on b−a, gives

    f(a,b) = Σ_(a≤i<b) h_i − Σ_(a≤i<j<b) δ(X_(i,j)).

For quasi-length two the second sum is exactly the one mouth term; subtracting the identities at lengths ℓ and ℓ−1 gives the general mesh identity above. Ordinary dimensions satisfy the same identity with zero defect, so dim X_(a,b)=Σ_(a≤i<b)d_i. By claim 57’s consecutive translate estimate, d_i ≤ c(h_i+h_(i+1)) and d_(i+1) ≤ c'(h_i+h_(i+1)) with c,c′ independent of component. In detail the backward or forward neighbor bound is (1) of the evidence note, and neighboring dimensions are uniformly comparable by the two minimal projective presentations for τ and τ⁻¹. Let B=c+c′. For ℓ≥2 summing over adjacent mouth pairs in the interval gives Σ d_i ≤ 2B Σ h_i. Consequently

    h(X_(a,b)) ≥ dim X_(a,b)/(2B) − D.

Intervals enclosing no positive defect satisfy the bound without D. Where dim X≥4BD the bound is at least dim X/(4B). An interval containing a positive defect and with dim X<4BD must have a≤i<j<b for one of the finitely many defect vertices and b−a≤dim X<4BD. There are finitely many such intervals. A smaller positive ε_A incorporates every one on which h does not vanish. This also proves the finite exception assertion.

In the dimension-two failure criterion of claim 33, indecomposable witnesses with h/dim tending to zero must therefore be mouth modules, members of the finite zero exception, or lie outside these components. If every finite module has nonzero total regular Ext, the finite exception is empty and unbounded approximate witnesses cannot be supported on the interior of these components. In a family of distinct finite regular-orthogonal bricks, at most finitely many lie at quasi-length ≥2 in any of them together.

Evidence of the two translate inequalities used here: [the ordinary translate inequalities](2026-12-04-221928-regular-ext-on-auslander-reiten-neighbours-and-stable-tubes.md), formula (1). Everything after those inequalities is an ordinary finite-length mesh computation.
