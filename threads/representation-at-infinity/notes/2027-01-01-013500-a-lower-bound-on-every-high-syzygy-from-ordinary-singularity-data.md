# A lower bound on every sufficiently high syzygy from ordinary singularity data

Date: 2027-01-01T01:35:00+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. An ordinary criterion

Use finite-dimensional algebras over a field k, homological
indexing and |−| for k-dimension. Write T_B for the ordinary
singularity category of finite right B-modules and

    b_X(n)=|Ω_B^n X|

for a finite left B-module X with minimal syzygies. Here is
a sufficient condition directly on T_B for a lower bound.

* There is a k-linear triangle functor E:Dᵇ(mod-R)→T_B
  with thickly generating image for some finite-dimensional
  hereditary R. The source uses right modules.
* There is a bounded complex K of finite R-bimodules such
  that K⊗ᴸ_R Y has homology in degrees [1,d] for every
  finite left R-module Y and some fixed d≥1.
* There is an isomorphism E(R)≃E(K) intertwining the two
  left R-actions in the ordinary category T_B.

**Theorem.** Under these assumptions there are constants C,N
such that

    b_X(n) ≤ C b_X(n+1)                              (n≥N)               (1)

for every finite left B-module X. Thus the little left
finitistic dimension is bounded by N. Every positive left
syzygy eigenvalue is at least 1/C. A nonzero two-sided orbit
of left profiles has no zero term.

The assumptions pass forward along any k-linear triangle
functor with thickly generating image. They apply in particular
to **all targets** of such functors from T_A when A is a split
square-zero extension whose ideal has a tensor power factoring
through a hereditary algebra, as in
[the finite-window theorem, §§1–2](2027-01-01-012459-ordinary-singular-functors-and-finite-windows-over-a-hereditary-factor.md).
There take E(M)=q_A(M⊗ᴸ_R P) followed by the given functor, and
take the K constructed there. This includes the
[sixteen-dimensional algebra with infinite big left dimension](2027-01-01-012459-a-sixteen-dimensional-algebra-with-little-one-and-infinite-big-dimension.md).
In particular the estimate concerns finite modules. It makes
no assertion about termination for infinite ones.

For a simple instance involving no bimodule calculations,
suppose there are finitely many objects U_i thickly generating
T_B and isomorphisms expressing each U_i as a sum of positive
shifts of the U_j. Then take R=k^r for r objects, map the
vertex projectives to the U_i, and put the indicated sums of
shifted vertex projectives in the rows of K.

## 2. A quantitative lemma on cones

In D=Dᵇ(R-mod) put ||X||=∑_i |H_i X|. For any fixed U there
is a constant c_U with

    dim Hom_D(U,X) + dim Hom_D(X,U) ≤ c_U ||X||.

Indeed R is hereditary, so U and X split into shifts of their
homologies, and for each fixed module the Hom and Ext¹
dimensions in either variable are bounded by the other
module's dimension times a constant. One can also use the
filtration of X by shifts of simple modules.

**Lemma.** Let L be any k-linear triangle endofunctor of D.
There is a p≥0 such that for every q≥p there is a constant
C_q with

    ||L^p Y|| ≤ C_q ||L^q Y||                                           (2)

for every Y in D.

We prove the lemma for cones of all maps f:U→V in add(D₀)
for a fixed object D₀. Taking D₀=R gives it on modules via
length-one projective resolutions and hence on D by splitting.
The proof strengthens the
[uniform vanishing argument](2027-01-01-012459-ordinary-singular-functors-and-finite-windows-over-a-hereditary-factor.md#8-the-base-hypothesis-already-forces-finite-little-dimension).

Use the rational split Grothendieck space, with basis the
isomorphism classes of indecomposables. This is available by
the Krull-Schmidt property. On the finite-dimensional span of
the summands of D₀ the kernels of the split maps of L^i
increase, so they stabilize, say from i=a. Put D₁=L^a D₀,
U₁=L^a U, V₁=L^a V and f₁=L^a f. On the finite-dimensional
algebra End(D₁) the kernels of L^i also stabilize, say from
i=b. Take p=a+b, fix q≥p, and put

    δ=||cone(L^q f)||.

All constants below may depend on q,D₀,L,R, and are independent
of U,V,f.

We claim that the sum of absolute multiplicity differences
between U₁ and V₁ is O(δ). By the first stabilization, on the
span of the images under L^a of the indecomposable summands
of D₀ the map induced by L^{q−a} is injective. Its inverse on
its image is bounded for the basis ℓ¹ norms in these finite
spaces. It suffices to check the bound for L^q U and L^q V.

Fix an indecomposable summand W of L^q D₀. On applying
Hom(W,−) to L^q f the cokernel has dimension O(δ) by the
triangle and the Hom bound. Reducing both Hom spaces modulo
the categorical radical can only decrease the cokernel.
For any Z in add(L^q D₀), Hom(W,Z) modulo the radical is a
space over the division algebra End(W)/rad of dimension the
multiplicity of W in Z. Indeed only the W summands contribute.
Thus the excess of target multiplicity over source multiplicity
is at most O(δ). Applying Hom(−,W) gives the reverse bound.
Summing over the fixed finite list proves the claim.

Add O(δ) summands from add(D₁), counted individually from
the fixed list, on the appropriate sides of f₁ to obtain
isomorphic objects. Fill all extra matrix entries with zero.
Identify the two objects and extend by an identity on a
common complement to obtain an endomorphism

    g:D₁^m → D₁^m.

The norm of the cone of L^{q−a} g is O(δ) by direct sums
of triangles. Also the cone of L^p f is a summand of the
cone of L^b g.

Put J=End(D₁)/ker(L^b). It embeds unitally into
End(L^{q−a}D₁) by the second stabilization. If J is zero the
desired estimate is immediate. Otherwise the matrix of g over
J acts on columns of m copies of any finite left J-module.
Its kernel on End(L^{q−a}D₁)^m has dimension O(δ) by applying
Hom(L^{q−a} D₁,−) to the triangle for L^{q−a} g, using also
the bound on Hom into the shifted cone. Hence its kernel on
J^m has dimension O(δ), and so does its cokernel by squareness.

For each fixed finite left J-module H the cokernel on H^m is
therefore O(δ), by a fixed surjection from a finite sum of
copies of J onto H and right exactness of taking cokernels.
Again the kernel has the same bound. Apply this to

    H=⨁_i H_i(L^b D₁),

with its induced J-action. The long exact homology sequence
now gives ||cone(L^b g)||=O(δ). This proves (2).

## 3. Applying the lemma to ordinary functors

Write K_r=K^{⊗ᴸ_R r}, K₀=R. The isomorphism in §1 implies
objectwise isomorphisms

    E(M) ≃ E(M⊗ᴸ_R K)        for all M in Dᵇ(mod-R).

For a right module use a projective presentation of length one.
Compatibility with all left multiplications gives isomorphisms
commuting with the presentation map by matrices and idempotents.
Take cones. Then split a general complex into its shifted
homology modules. In particular E(R)≃E(K_r) for every fixed r.
Naturality for all M is unnecessary.

Use the array construction of
[the finite-window theorem, §3](2027-01-01-012459-ordinary-singular-functors-and-finite-windows-over-a-hereditary-factor.md#3-reading-a-homological-functor-on-a-hereditary-algebra).
Explicitly choose bounded lifts at B and take

    H_n(M)_X=H_n(E(M)⊗ᴸ_B X),
    Z_{X,n}=H_n(R)_X,                       v_X(n)=|Z_{X,n}|.

Maps of lifts are interpreted by roofs modulo agreement on
the high tail, uniformly in the finite left B-modules X.
This works because a fixed perfect complex contributes zero
there. In particular the finite multiplication table for R
makes the Z_{X,n} actual finite left R-modules on a common
tail. Each fixed right module M has, on a common tail, the
dimension formula from its projective presentation,

    |H_n(M)_X|=|M⊗_R Z_{X,n}| + |Tor₁^R(M,Z_{X,n−1})|.

Apply this formula to the shifted homology modules of K_r.
Using E(R)≃E(K_r), and writing L=K⊗ᴸ_R−, gives

    v_X(n)=∑_j |H_{n−j}(L^r Z_{X,j})|.                                  (3)

The indices range from n−rd through n−r by hereditary splitting
and the positive step in §1. The cutoff may depend on r.

Take p from (2) and fix q>pd. Apply (3) for r=p, then (2)
for each j. This gives

    v_X(n) ≤ C_q ∑_{j=n−pd}^{n−p} ||L^q Z_{X,j}||
           ≤ C_q ∑_{i=1}^{qd} v_X(n+i)                                  (4)

on a common tail. Indeed a term of degree k in L^q Z_{X,j}
contributes at index j+k with q≤k≤qd. Thus it occurs in
the second use of (3), with r=q, at a strictly later position.
Only these two fixed powers are used.

The two objects E(R) and q_B(B/rad B) thickly generate.
By the triangle inequalities for their evaluations there are
fixed t,c such that on a common tail

    b_X(n) ≤ c ∑_{|i|≤t} v_X(n+i),
    v_X(n) ≤ c ∑_{|i|≤t} b_X(n+i).

Here the size of the top of a syzygy and its full size differ
by at most a factor |B|. Iterate (4) exactly 2t+1 times
between the two estimates, obtaining a bound by a fixed
linear combination of b_X(n+j) with all j≥1. The elementary
bound b_X(i+1)≤|B| b_X(i) gives (1).

Apply (1) at the last nonzero syzygy of any finite-pd module.
For the remaining assertions, extend (1) by continuity to
the [closed cone of outgoing Hom profiles](2026-12-20-171836-syzygy-on-the-profile-cone-and-derived-equivalences.md).
The size is evaluation at the dual regular module and detects
nonzero profiles. Apply the extended inequality to an
eigenprofile or to an orbit starting N steps earlier.
