# Two ordinary right modules killing every first jet of a regular Kronecker module

Date: 2026-12-02T17:20:33+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred.

A first jet supported on two adjacent layers encodes differentiation of the coordinate of a regular Kronecker representation. It gives a nonzero common kernel of two ordinary right rows while retaining the vertex evaluations needed to advance the positive roots. This construction uses additional degree-one generators. Its Cartan matrix is therefore different from that of the unmodified 560-dimensional coefficient.

Use the [two-arrow Weyl presentation](2026-12-02-163118-additive-weyl-kronecker-boundary.md), with horizontal arrows a,g:L→V, central u,z and positive arrows b,h of degree one. Put X=gb, D=ah, H=u+gh. Adjoin degree-one endomorphisms w₂,w₃,s of V and the degree-one relations
```
w₂a=Hg,       w₃a=w₂g,       sa=Xg .
```
Write w₀=D,w₁=H, so w_i g=w_(i+1)a for 0≤i≤2. Keep ba=u, Dg=Ha, and the old degree-two relation (H−z)(u−ab)=0. Take the ordinary interval of layers 0,1,2. Before the degree-two relation the leading words ba, gha, w₂a, w₃a, sa have no overlaps (use higher first-letter order w₃>w₂>s>g>a). The coefficient is central-polynomial-free on normal words. At width two the old final relation contributes its two vectors q,qg of distinct source, with nonzero terms outside a-prefix words, as in the original calculation. No new degree-one symbol can multiply q within this width. Prefixing a remains monic on projectives. In width one modulo u it remains monic by the same normal forms. The algebra is finite and directed.

The original reflection extends to the new labels. In its notation π:V²→V′ is the quotient by the column (a,g). Use
```
w₂′π = π ((w₂+X,−H−u),(0,0)),
w₃′π = π ((w₃+s,−w₂−X),(0,0)),
s′π  = π ((s,−X),(0,0)).
```
Each displayed two-by-two block matrix kills the input column by the relations just imposed and Xa=ug. Since a′=πι₂ and g′=−πι₁, the three new identities follow from the second and first columns respectively, using the old H′π and X′π. This gives an ordinary bimodule on the finite interval with the same derived cone evaluations on projectives. The first root with all new labels zero and its successive ordinary images still have central weights n and horizontal dimensions (n,n−1) for n≥1; ordinary tensor computes each step by monicity of the horizontal column on these objects.

Let P_i be the horizontal K–B-bimodule of the two right projectives at layer i; K is the two-arrow Kronecker algebra. Let A_m be the right preprojective of horizontal dimensions (m,m+1), m≥1. Its m generators e_i at V satisfy e_i g=e_(i+1)a for 0≤i<m−1. For m=3,4 put Z_m=A_(m−2)⊗_K P₁. Writing e₀ for the first generator of A_(m−2), define a map f_m:A_m⊗P₀→Z_m by e_i↦e₀w_i. The identities w_i g=w_(i+1)a give well-defined right module maps. Define Y_m by the presentation
```
A_m⊗P₀  ──(f_m,u)──→  Z_m ⊕ (A_m⊗P₁)  →  Y_m  → 0 .
```
The first map is monic. Indeed u:P₀→P₁ is injective, and left a on its quotient is monic by the width-one calculation, including the horizontal diagonal block. The standard bidiagonal projective presentation of A_m gives Tor₁^K(A_m,P₁/uP₀)=0. The same argument for the P_i computes each horizontal tensor in this presentation by its derived tensor. Hence the displayed cone computes evaluation of the ordinary Y_m on arbitrary derived inputs.

Every positive Xₙ has invertible u between these layers, giving Y_m⊗ᴸXₙ≅A_(m−2)⊗ᴸ_K Rₙ. The latter is ordinary, of dimension n for m=3 and n+1 for m=4 (use the projective and single-column presentations, respectively). These are the L and V dimensions of the successor. They are evaluations as vector spaces only.

For each rational λ take horizontal modules at layers 0 and 1 with a=id and g the Jordan matrices J₂(λ)=[[λ,1],[0,λ]] and (λ), respectively. At layer 2 put zero. Between the first two layers take u=b=(0,1) on their indicated spaces, h=(1,0), z=0 and choose w₂=H J₂(λ), w₃=H J₂(λ)² and s=X J₂(λ), where H=u+λh and X=λb. The commutation hJ₂(λ)−λh=u gives the old width-one relation; the displayed definitions give all new ones. This yields a nonzero ordinary module C_λ. In A_j⊗ᴸ of either horizontal module the generator e₀ identifies the result with the original vector space in degree zero, by the right presentation and a=id. Under this identification f_m evaluates to D=h and the second component to u. Hence (f_m,u) is an isomorphism ℚ²→ℚ⊕ℚ, and Y₃⊗ᴸC_λ=Y₄⊗ᴸC_λ=0 for every λ.

The symbols are needed in this calculation. In the original width-one quotient, the equations defining f₃ would require a third symbol with w₂a=Hg. The normal word ghg in Hg has no a-prefix on the right and does not lie in the span of right products by a: the degree-one V,V normal basis consists of u,z,ab,gb,ah,gh, and multiplying by a and reducing never produces ghg. The additional relations supply exactly such maps. The two new rows have not been assembled into a return bimodule. In particular the natural two inclusions of A₁ in A₂ do not immediately give the two output arrows: the first overlap of the symbols satisfies e₀H=e₁D+e₀u in A₂⊗P₁, rather than equality of the first two terms.
