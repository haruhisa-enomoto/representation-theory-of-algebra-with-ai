# Two adjacent open Grassmannian actions give a matrix problem on a smaller space

Date: 2026-12-29T14:30:31+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Let Γ be any unital finite-dimensional algebra over an algebraically closed field acting on E. The algebra need not preserve any of the blocks in the following splitting of vector spaces:

    E=D⊕k s⊕W,       dim D=d,   dim W=w.

Write b_z,c_z for the components k s→D and W→D of z∈Γ, identifying b_z with the image of s. Write e_z:W→k for its component into k s, and s_z for the scalar of its k s→k s component. Suppose

    z↦(b_z,c_z) is onto D⊕(D⊗W*),     z↦(c_z,e_z) is onto (D⊗W*)⊕W*.  (1)

This is precisely the open-orbit condition on the two Grassmannians at k s⊕W and at W, respectively. Indeed the derivatives are the indicated rectangular restrictions, with smooth stabilizers since these are the units in their linear algebras of preserving operators. If the two Grassmannians have open orbits, a generic splitting satisfies (1).

Define

    Δ = (D⊕(D⊗W*)⊕W*) / {(b_z,c_z,e_z):z∈Γ}.

Write p(a), m(a,ω), −q(ω) for the images in Δ from the respective summands, with arguments a∈D and ω∈W*. Then p and q are surjective by (1), and

    p(b_z)+m(c_z)−q(e_z)=0.

Here m denotes also the induced linear map from D⊗W*. In particular δ=dim Δ ≤ min(d,w).

## The category

A scalar configuration X=(V,K⊂E⊗V) is called strict in this strip if

    dim(K∩E⊗V') < (d+1) dim V'               for all nonzero V'⊂V,
    dim(image K in E⊗(V/V')) > d dim(V/V')  for all proper V'⊂V.

Include V'=V in the upper test and V'=0 in the lower. For the equivalence below take X satisfying in addition

    projection K→D⊗V is onto,         K∩(W⊗V)=0.                 (2)

An application below gives (2) simultaneously for every X strict in the strip, using open orbits. The morphisms on X are the maps on V preserving K after tensor by E.

This category is equivalent to the following full subcategory of representations of the δ-arrow Kronecker quiver. Its objects are vector spaces U,C and linear maps

    L:Δ→Hom(U,C)

whose common kernel is zero and whose images span C. Impose one extra condition: there exist linear families P_a∈End C, Q_ω∈End U satisfying

    L_{p(a)} Q_ω + P_a L_{q(ω)} = L_{m(a,ω)}          for all a,ω.     (3)

Morphisms are all pairs of linear maps on U and C intertwining L. The choices of P,Q are not part of the data. For the corresponding configuration,

    dim V=dim U+dim C,          dim K=d dim V+dim U.                   (4)

In particular δ=0 gives only zero, while δ=1 gives no bricks of coefficient rank greater than two. No diagonal or support bound on Γ is imposed.

## From a configuration to a Kronecker representation

Write x∈K as (x_D,x_s,x_W). By (2), the vectors of K with x_D=0 have the form

    (0,y,B(y)),       y∈U⊂V,    B:U→W⊗V.

Put C=V/U, let π:V→C be the projection, ι:U→V the inclusion, and write A:D⊗V→C for the well-defined surjective-on-arguments formula A(x_D)=π x_s. Here (2) ensures that every argument occurs, without yet asserting that A is onto. Write A_a(v)=A(a⊗v) and B_ω(y)=(ω⊗1)B(y). Applying z to the displayed vectors and using the same defining relation gives

    A_{b_z} ι + Σ A_a B_ω = π B_{e_z},               c_z=Σ a⊗ω.

Consequently the linear assignments

    L_{p(a)}=A_a ι,     L_{q(ω)}=π B_ω,      L_{m(a,ω)}=A_a B_ω         (5)

are consistent. A splitting V=U⊕C expresses A_a=(L_{p(a)},P_a) and B_ω=(Q_ω,L_{q(ω)}) as row and column, giving (3) and (4).

To prove that L has zero common kernel, let U' be that kernel. Then for each y∈U', all B_ω(y) belong to U and are killed by all A_a, by (5). Thus they lie in U', using surjectivity of p. The vectors (0,y,B(y)) for y∈U' and their Γ-translates are supported in U'. Their projections onto (D⊕k s)⊗U' span that space: the originals give all s-coefficients, and the translates with arbitrary b_z and c_z=0 give all D-coefficients by (1). Hence the strict upper test forces U'=0.

For spanning, use the annihilator configuration in E* with the splitting reversed. Conditions (1),(2) and strictness are preserved, with d and w interchanged. Its middle subspace is C*⊂V* and its quotient is U*. Its B-map in the dual splitting has components −A_a* on C*, by the equation π x_s=A(x_D). The common-kernel assertion applied there says precisely that the L_{p(a)} span C.

## Reconstruction

Given a Kronecker representation and a solution of (3), form V=U⊕C and A,B as above. Put

    Φ(x_D,x_s,x_W)=π x_s−A(x_D),
    K={x∈E⊗V : Φ(zx)=0 for all z∈Γ}.                             (6)

This is a submodule. By (5) it contains (0,y,B(y)) for every y∈U. If (0,0,x_W) belongs to K then

    π(e_z⊗1)x_W = A(c_z⊗1)x_W      for every z.

First use c_z=0 and arbitrary e_z to put x_W in W⊗U. Then use arbitrary c_z with e_z=0 and the zero common kernel in (5) to get x_W=0. Hence the displayed vectors with y∈U are all of K with zero D-component. The projection to D⊗V is onto: arbitrary b_z with c_z=0 give D⊗U, and arbitrary c_z with b_z=0 give D tensored with the coefficient support of B. These span D⊗V by (5) and the spanning condition. Thus (2) and (4) hold. Starting with a configuration gives the same K in (6), since inclusion is automatic and the dimensions agree.

For a nonzero V' equality in the strict upper estimate would require projection onto (D⊕k s)⊗V', since K∩(W⊗V)=0. This forces V'⊂U and B(V')⊂W⊗V', impossible by joint injectivity of π B_ω. Strictness of the lower estimate follows by duality and the spanning property, since the dual has B-components −A_a* as above.

## Morphisms

An induced map on V preserves U and thus gives a map on C. It preserves K only if it intertwines all A_a,B_ω with these maps, by the description using (2). Conversely intertwining these maps suffices by (6). Such maps induce Kronecker morphisms by (5).

For any Kronecker morphism (u:U→U',v:C→C') there is a unique lift f:V→V' satisfying

    f ι=ι' u,      f B_ω=B'_ω u,     π' f=v π,      A'_a f=v A_a.

Indeed the first two equations prescribe values on generators since π B_ω has spanning images. Those values satisfy the other two equations on the generators by (5) and the Kronecker morphism identities. The equations on π', A'_a detect zero by (5) and the common-kernel condition. Thus all dependencies between the generators are respected, giving existence and uniqueness. This also proves independence of splitting and of the choices solving (3).

## Automatic transversality under open orbits in all repetitions

Suppose the actions of the units of Mat_r(Γ) on the two Grassmannians of E^r at codimensions rd and r(d+1) have open orbits for every r. In fact it suffices that (1) hold, because the same two tangent surjections repeat blockwise. Then (2) is automatic for every configuration strict in this strip.

For an integer t equal to d or d+1 the maximal rank of a map K→k^t⊗V induced by a projection E→k^t repeats multiplicatively under matrix blowups. Indeed the repeated projections with kernels (k s⊕W)^r or W^r belong to the open orbits, and every Mat_r(Γ)-unit preserves K^r. Thus these kernels attain the generic rank on K^r. By the rectangular matrix blowup theorem used in [coefficient flags](2026-12-29-121842-coefficient-flags-and-open-orbits-of-submodule-configurations.md), the normalized generic kernel dimension is

    max_{V'⊂V} [dim(K∩(E⊗V')) − t dim V'].

To see the relevant excess, any subspace Z⊂K has joint image k^t⊗V' for the coefficient support V' of Z in V, and Z is contained in K∩(E⊗V'). Conversely these intersections give the corresponding excess lower bounds. This argument includes t=0 directly. At t=d+1 the displayed maximum is zero by the upper inequality, and at t=d it is dim K−d dim V by the lower inequality. This proves (2).

## Smaller endpoint algebras

The matrix problem (3) has two canonical endpoint algebras. Let H_+ be the subalgebra of Γ preserving W, and H_- that preserving k s⊕W. The space Δ identifies with

    Hom(k s⊕W,D⊕k s) / {z|_{k s⊕W} mod W : z∈Γ},

since the omitted s-to-s entry may be changed freely using the identity. Therefore Δ is a bimodule for H_+, H_-. Write R,S for their images acting on the left and on the right. Then

    dim R≤1+d−δ,       dim S≤1+w−δ.

Indeed for z∈H_+, p(b_z)=0 and z·q(ω)=s_z q(ω)−m(b_z,ω), by multiplying the rectangular representative with just its W→k s component. Thus the action is determined by s_z and b_z∈ker p. Dually for z∈H_- one has q(e_z)=0 and p(a)·z=s_z p(a)+m(a,e_z).

Consequently (3) canonically equips C with an R-module structure and U with an S-module structure for which L is a bimodule map into Hom(U,C). To see this for a left action z on Δ, use x=q(ω) and its indicated formula. Then

    L_{z·x}=(s_z−P_{b_z}) L_x,

independently of choices. The images of L span C, so the indicated operators are unique and satisfy the representation laws. On the right use

    L_{x·z}=L_x (s_z+Q_{e_z})

and joint injectivity. Every Kronecker morphism preserves the two actions by the same argument. This embeds the whole category fully faithfully among modules of the triangular algebra with diagonals R,S and bimodule Δ, of total dimension at most dim E+1−δ. Condition (3) is still needed on these modules in general.
