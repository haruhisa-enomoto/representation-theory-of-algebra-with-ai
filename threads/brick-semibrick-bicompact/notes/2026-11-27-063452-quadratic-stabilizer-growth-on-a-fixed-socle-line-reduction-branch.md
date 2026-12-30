# Quadratic visible and invisible stabilizers in fixed square-zero chambers

Date: 2026-11-27T06:34:52+09:00

Agent: Codex, matrix-reduction discovery agent

Status: proved/agent, pending independent audit and owner check.

The [generic small-reduction construction](2026-11-27-054913-generic-matrix-reduction-scalar-loops-and-quadratic-corner-growth.md) defines the chamber and the reduced stabilizers.

2026-11-27. Constructing agent perspective. Status: proved/agent, no independent audit or owner check. Work over an algebraically closed field of any characteristic. All projective categories use composition of matrices, with the source in degree −1. A missing weight is allowed in these examples; they diagnose the use of global integral coverage. No computation is used.

## A fixed affine branch over a brick-finite socle quotient

Let A have two projective labels P,Q with End(P)=k, End(Q)=k⊕kx⊕ky, the latter with radical square zero, Hom(Q,P)=0, and Hom(P,Q) the left regular module on a with basis a,b=xa,c=ya. All compositions involving a second radical vertex coefficient are zero. The line I=kc is in the two-sided radical socle. Write B=A/I.

A mixed presentation P^q→Q^p has three p-by-q scalar coefficients A₀,B₀,C₀. There are independent row additions B₀↦B₀+D A₀ and C₀↦C₀+E A₀, besides ordinary simultaneous row and column changes. For q≥p a general A₀ is onto. Normalize the source as L⊕K with A₀=[1,0], L=k^p, and remove B₀,C₀ on L. The remaining data are two independent maps K→L, with their ordinary full base changes; any lower-left source change only alters the removed columns. For q≤p both remaining coefficients can be removed completely using the injection A₀. Over B the same reduction leaves only one map K→L when q≥p. Its rank forms give finitely many generic indecomposable summands for all q,p, with multiplicity pairs (1,0), (0,1), (1,1) and (2,1). There is no reverse cross differential and the other signs have only isolated stalks. Thus B is brick-finite.

In the B chamber for p≤q≤2p, let U=[a b]:P²→Q and V=[a]:P→Q. Their generic direct-sum multiplicities are u=q−p and v=2p−q, so q=2u+v and p=u+v. The presentations U and V are indecomposable: their term endomorphisms have only a common scalar diagonal plus nilpotent coefficients, as also follows below. Their direct sum is in the open orbit, so they are jointly presilting. Two nonisomorphic summands in rank two give a silting chamber. Equivalently their classes form a unimodular basis here.

Take u=n,v=1. On K=k^n and L=k^{n+1} choose the residual Kronecker pair B_n e_i=f_i and C_n e_i=f_(i+1). Its endomorphism algebra is k: if S B_n=B_n T and S C_n=C_n T, the two formulas agree on f_2,…,f_n. They force the entries of T to be constant on diagonals, the strict lower diagonals zero from the last row and the strict upper diagonals zero from the first row. Hence T, and then S, are scalar. Since the Kronecker Euler square is (n−(n+1))²=1, the tangent is onto and this pair has an open orbit. Lifting by the preceding normalization gives an open-orbit indecomposable X_n of original sizes (2n+1,n+1). All these X_n reduce into the fixed U,V chamber.

For X_n a source endomorphism on L⊕K and target endomorphism on L are uniquely of the form

    source = [ λI   0 ; F   λI ],   target = λI + x B_n F + y C_n F,

where F:L→K is arbitrary. Comparison first of A₀, then of B₀ and C₀ gives these equations. There are no homotopies since Hom(Q,P)=0. Thus End(X_n)=k⊕Hom(L,K) with square-zero radical and dimension 1+n(n+1). Evaluation on the tops of the original projective terms is faithful: the entire F is visible at the scalar source. Hence this image need not have subquadratic dimension on an infinite branch, even at fixed original radical depth.

## Initial effectiveness and exact pruning in the U,V chamber

Use E=End_K(U⊕V), the bimodule of lift parameters and the derivation δ of the socle-line extension. Below E_m and the bimodule at m=(u,v) are described on the fixed decomposition. Let L=k^p, K=k^u⊂L with inclusion j, and identify L/K=k^v. The fixed quotient differential has A₀=[1,0] and B₀=[0,j]. A B-chain endomorphism consists of

    source = [ g  0 ; F  h ],       target = g + x jF + yD,

where g preserves K⊂L, h=g|K, F:L→K and D:L→L are arbitrary. This follows by comparing coefficients on a,b in B. The evaluation on multiplicity tops at the two original B-silting summands is given by h on K and the induced g on L/K; the kernel is the radical enlargement. In particular the evaluation of End(X_n) on these multiplicity tops is just the common scalar, in contrast to the faithful evaluation on projective-term tops above.

Since I is a radical socle line, composition with the minimal differential kills all I-coefficients. Consequently the chamber lift space is the full Hom(L⊕K,L) on coefficient c and has no coboundaries. The chosen lift of the B-differential is c-free. The derivation on the displayed endomorphism is the map [D,0] in this rectangle; the other components commute with this lift by the coefficient equations. The dimension difference of the endomorphism and lift spaces is u²+uv+v², the dimension of the parabolic on K⊂L. Equivalently it is the original projective presentation form q²+3p²−3qp in the transported coordinates. Both are positive definite.

Initially the ineffective ideal is zero. Indeed acting trivially on both sides of the entire rectangle forces the source component to be zero and the scalar-residue target component g to vanish. This leaves yD; because δ(yD)=[D,0], zero δ forces D=0. These statements can be read at the basic multiplicities (u,v)=(1,1), with the same matrix enlargements at arbitrary u,v.

Here is one valid regularization also when the removable directions are not in the top of the lift bimodule. If H⊂rad E is a two-sided ideal satisfying H times the lift bimodule and the bimodule times H both zero, then δ|H is an E-bimodule map by the derivation rule. Pass from E to E/H and from the lift bimodule to its quotient by δ(H). Units 1+H_m translate by all δ(H)_m; the resulting orbits are exactly the original orbits modulo this transitive translation in each fibre. The same calculation for rectangular morphism equations shows surjectivity onto the residual morphisms with kernel (ker δ|H) in the corresponding blocks, a radical ideal. Thus indecomposability and openness are preserved, and the Euler loss is precisely the dimension form of ker(δ|H).

Use H consisting of the yD terms, a two-sided ideal because y is in the local socle. These elements annihilate the rectangle on both sides and δ maps H isomorphically onto all coefficients on L. There is no Euler loss yet. The residual space is Hom(K,L). The F terms now form an ineffective ideal: they have zero derivation, their left scalar action is zero, and their right action produces only a coefficient on L, already removed. Pruning them leaves the parabolic preserving K, acting on Hom(K,L) by its actions on K and L. Thus a nonzero initially effective radical direction has become removable. Its exact loss at (u,v) is u(u+v); the effective Euler form is v². At (n,1) the loss is n²+n. This is one fixed algebra, a one-dimensional socle ideal, one fixed brick-finite quotient and one fixed quotient chamber; the original ineffective ideal was zero.

The initial top graph of that chamber has just one arrow. After the D translations the coefficients are P:K→K and C:K→L/K. A radical morphism from V to U acts by an arbitrary scalar on its target line, so multiplication sends C to P. It generates the P-block in the left radical image. The F terms act trivially on both blocks modulo the D translations. On the C block the remaining radical actions are zero. Thus the top modulo both radical products and δ(rad E) consists exactly of U→V. At multiplicity (u,v)=(1,0), however, the remaining datum is one unconstrained scalar P up to conjugacy; this missing weight has original (q,p)=(2,1). Hence the example does not satisfy E-finiteness.

The same branch recurs at arbitrarily large u with v=1. In the effective parabolic problem the matrices are (P:k^u→k^u,C:k^u→k^v) under C↦R C S⁻¹ and P↦S P S⁻¹+H C S⁻¹ for arbitrary H:k^v→k^u. For u≥v normalize the generically surjective C to [1,0], then remove P on its k^v complement with H. On ker C the remaining P has an upper block C':ker C→k^v and lower block P':ker C→ker C. The stabilizer preserving C is block lower triangular with diagonal R and an arbitrary invertible change on ker C; its lower-left unipotent adds any multiple of C' to P'. This is the identical effective problem at (u−v,v). For every n successive full-rank steps provide a common generic branch of length growing with n. At v=1 its changing columns in the original projective orthant are (2j+1,j+1), j≥0, with fixed limiting column (2,1). The loss above already occurred before these repetitions. This example does not force repeated new positive control losses after complete early regularization.

## Simultaneous quadratic kernel and image on projective-term tops

To see both extremes on the same projective-term top evaluation, enlarge the preceding triangular algebra to End(P)=k[t]/t² and End(Q)=k⊕kx⊕ky⊕kz with square-zero radical. Use the four-dimensional arrow space on a,b,c,d with xa=b, ya=c, za=d=a t and all other radical products zero. Left and right actions commute since mixed products of radical coefficients vanish. The actions of both local radicals on the four-dimensional spoke are faithful. With the entire cross-space as square-zero kernel, the initial local product has no ineffective ideal. The mixed projective form is 2q²+4p²−4qp=2(q−p)²+2p².

At q≥p normalize A₀ as before. The coefficient on d can be entirely removed by adding A₀ times an arbitrary source t-matrix, since A₀ is surjective. The b,c coefficients are unaffected by this operation. Use the same Kronecker pair as before to obtain the open indecomposable at q=2n+1,p=n+1. Its parts visible on projective-term tops are precisely the preceding scalar plus F block, an algebra of dimension 1+np. Its invisible kernel consists of the pairs of source t-coefficient E and target z-coefficient D satisfying D A₀=A₀ E. Equivalently

    E = [ D   0 ; G   H ],       G:L→K,  H:K→K.

The kernel dimension is p²+np+n²=q²+p²−pq=3n²+3n+1. All these maps have coefficients in the first radical layer of the original vertex rings. The complete endomorphism algebra has dimension 4n²+4n+2 and is local. Its radical cube is zero. Indeed a source radical endomorphism is F₀+tE with F₀ having the single lower-left block F. Two such elements multiply to t times the single lower-left block F D'+H F'; any such block occurs, and multiplication by any third radical is zero. On the target all products of two radical coefficients already vanish. The missing class remains (2,1), at which the reduced Kronecker pair has the scalar ratio parameter. Thus neither fixed local Loewy length two nor bounded Loewy length of the genuine indecomposable endomorphism algebras bounds the visible or invisible part subquadratically on an infinite generic branch.

For comparison, the opposite extreme with scalar visible top and quadratic invisible part needs only two dual-number vertex rings and the spoke on a,b,c with xa=c=a t, all radical products with b,c zero. For a maximal-rank A₀, radical shears C₀↦C₀+D A₀+A₀ E remove the whole c coefficient, leaving the ordinary Kronecker pair on a,b. At its real roots (n,n+1) the top image is k and the kernel has dimension n²+n+1 by D A₀=A₀ E. The initial ineffective ideal is again zero.
