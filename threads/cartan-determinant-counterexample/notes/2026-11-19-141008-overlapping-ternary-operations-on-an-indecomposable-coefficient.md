# Overlapping ternary operations on a single indecomposable coefficient

Date: 2026-11-19T14:10:08+09:00
Agent: /root
Status: proved/agent, not independently audited or owner-checked. Set k=GF(2) so all bar signs below are positive.

We construct two ordinary algebras. The first has dimension 152 and determinant −1; the second has dimension 200 and finite global dimension. In both models the whole coefficient bimodule has endomorphism ring k. The negative return is carried by a nonsplit quotient of that bimodule. Both groups of ternary operations acting on the repeated path land in the same indecomposable coefficient. The third group of overlapping operations eliminates the return, at the cost of changing the determinant.

Use traversal order, and use (i,j) for the Peirce block of a path from i to j. The radical-square-zero base O contains

    0 --a--> 1 --b--> 2 ==c_1,c_2==> 3 --d--> 4 --e--> 5.

Adjoin r,p,z,u,v and the following arrows (u and v belong only to the displayed auxiliary path):

    h:r→5,     k₀:r→p,      l_1,l_2:r→0,     m_1,m_2:r→2,
    o:0→z,     q:3→z,       t:5→z,            r→u→v→5.

Thus O has eleven vertices, eighteen arrows and dimension 29. It is directed. For either coefficient below a basis vector in block (i,j) admits left multiplication by arrows ending at i and right multiplication by arrows starting at j. All unlisted radical actions and all products of a radical on a socle vector are zero.

## First coefficient N and its class

Use the following sixteen basis vectors.

| Vectors | Peirce blocks |
|---|---|
| V,A,B,C | (5,0), (p,0), (p,3), (p,5) |
| F_1,F_2 and G_1,G_2 | (0,3) and (2,5) respectively |
| D_1,D_2 and D' | (r,2) and (r,4) respectively |
| L,W,T,Z,Z' | (4,0), (r,0), (p,z), (r,3), (r,5) |

The action table is

    eV=L,       hV=k₀A=W,      Ao=Bq=Ct=T,
    k₀B=Z,      k₀C=Z',       l_i F_j=δ_ij Z,        m_i G_j=δ_ij Z',
    D_i c_j=δ_ij Z,            D'e=Z'.

All products of two radical actions vanish, so the table defines an O-bimodule. Define κ on triples of arrows by

    (a,b,c_i) ↦ F_i,                 (c_i,d,e) ↦ G_i,
    (l_i,a,b) ↦ D_i,                 (m_i,c_j,d) ↦ δ_ij D',
    (r→u, u→v, v→5) ↦ Z'.

Every other normalized triple maps to zero. On four-arrow words the only surviving pairs of terms in the cocycle equation are on (l_i,a,b,c_j) and (m_i,c_j,d,e), with both outer faces equal. In particular the nonzero auxiliary value in the radical of the coefficient is a genuine part of the cohomology class: neither outside arrow of that triple acts nontrivially on N, and old radical products are zero, so a normalized coboundary has zero value there. Coboundaries likewise cannot hit the tops F_i,G_i on the two families of central triples.

Every endomorphism of N acts by a scalar on V, hence by that scalar on L,W,A,T,B,C,Z,Z' using their one-dimensional blocks and the nonzero arrows between them. The two projections in the action on F and on G then force that same scalar on both two-dimensional blocks. The pair of right actions forces it on D as well and the last action on D'. Thus End(N)=k, and its socle consists of precisely L,W,T,Z,Z'.

Let M be the submodule omitting V, and M₀ the submodule omitting V and L. Then M=M₀⊕kL, while the quotient of N by M is P=S_5⊗S_0. The latter extension does not split: V has no alternative lift in its block and eV is nonzero. The whole class takes values in M₀.

## The two old simple pairs

Let K₀=(O,M₀[1],κ). This is directed: one can order r,p,u,v before 0 through 5 and put z last. All reduced operations run strictly forward on nonidentity inputs, so all simple bars are finite. In the bar from 0 to 4 or 5 no external vertex can occur: no path in the graded underlying category leaves the central interval and returns. Its only M₀-letters are F_i from 0 to 3 and G_i from 2 to 5.

From 0 to 4 the map from the two ordinary paths of degree four to the two marked words F_i|d of degree three is bijective. From 0 to 5 there are two ordinary paths in degree five and four singly marked words in degree four. On channel i the differential sends the ordinary path to

    F_i|d|e  +  a|b|G_i.

Both targets are cycles, and the two channels are independent. Thus Tor^(K₀)(S_0,S_4)=0 and Tor^(K₀)(S_0,S_5)=k²[4]. Every individual ordinary path from 0 to 5 has nonzero differential.

Now K_M=(O,M[1],κ) adds the simple coefficient kL in block (4,0) as a split summand. Its self-pair S_0⊗^L_(K₀)S_4 is zero; the split bar gives finite total simple Tor over K_M, with determinant one. For the pair (0,5) every summand containing L already has the zero initial factor from 0 to 4, so its Tor remains k²[4]. Applying the [relative bar theorem](2026-11-19-140906-the-relative-bar-for-a-nonsplit-coefficient-extension.md) to P gives for H=(O,N[1],κ)

    dim Tor_j^H(S_0,S_5) = 2^n  for j=6n−2, n≥1, and zero otherwise.

The determinant lemma gives det D_H=1−2=−1. In particular this sign and the active central ternary operations persist after passing the direct-summand test, and the nonsplit extension still has infinite Tor.

## Repair of the same bimodule construction

Adjoin E_1,E_2 at (1,4), U_1,U_2 at (0,4) and W_1,W_2 at (1,5) to N. Enlarge the action table by

    F_i d = a E_i = U_i,        E_i e = b G_i = W_i.

Add κ(b,c_i,d)=E_i. All products of two radical actions are still zero. The new four-arrow cocycle equations pair the displayed actions on the two consecutive overlaps. The old equations and the auxiliary value are unchanged. Endomorphisms are scalar on F,G and therefore on U,W_i and E, so the enlarged coefficient of dimension 22 is still indecomposable. Its socle adds exactly the four vectors U_i,W_i.

First omit V and L as before. For the path on channel i from 0 to 4 the bar is k→k²→k in successive descending degrees. The first differential marks either triple, and the second takes each marked word to U_i. This complex is exact. From 0 to 5 the corresponding complex is k→k³→k² in degrees 5,4,3. The middle generators are the three markings F_i|d|e, a|E_i|e, a|b|G_i. Their images in the basis U_i|e,a|W_i are the columns (1,0),(1,1),(0,1). Their unique relation is the image of the ordinary path. Thus both simple pairs now have zero Tor. The directed model is finite as before. Adding the split L remains finite and does not change the second pair. Adding the nonsplit top P is therefore finite by the one-summand criterion, with determinant +1. This gives a proof for every simple of the ordinary graph algebra. For example a coarse bound is 88: a directed old bar uses at most ten letters, each of suspended degree at most two; at each of the two subsequent attachments only filtration degrees 0 and 1 survive in a simple-pair calculation, so a previous bound d becomes at most 2d+2. The two new-vertex projective-cover shifts in the ordinary realization add at most two.

## Ordinary realization and dimensions

For a completely specified graph presentation use the [ordinary realization](2026-11-19-132541-ordinary-realization-of-a-prescribed-third-hochschild-class.md) with one new vertex per vector in the listed socle basis. At a vector in (i,j) take X=D_k(e_iO), Y=D_k(Oe_j). If λ is its coordinate functional on N, embed n in that summand of J=X⊗Y by (p,q)↦λ(p n q). The direct sum embeds since its kernel cannot meet the socle. A two-cochain b lifting the desired class can be specified without solving equations:

    b(a,b₀)(p,q) = λ(κ(p,a,b₀) q).

Extend the normalized cochain by zero on idempotent inputs. The Hochschild cocycle equation on p,a,b₀,c gives δb(a,b₀,c)(p,q)=λ(p κ(a,b₀,c) q). Thus modulo the embedded N it gives a two-cocycle α with precisely the required connecting class. Use Delta=O⊕_α(J/N) and the new-vertex pairing J→J/N in the graph algebra. This formula applies to both tables.

In socle order L,W,T,Z,Z' the external factor dimensions (left,right) are (2,3),(8,3),(1,4),(8,3),(8,4). Consequently dim J=90, dim Delta=103, and the negative algebra has dimension 103+27+17+5=152. The repaired coefficient adds two pairs (3,2) and two pairs (2,4). Its J has dimension 118, so the ordinary algebra has dimension (29+118−22)+37+29+9=200. The finite and infinite global dimension conclusions transfer from the two old-simple bars by compression and the projective covers of the new simples.

The [QPA calculation](../../../results/cartan-determinant-counterexample/2026-11-19-overlapping-ternary-repairs.md) gives the exact global dimension 10 over GF(2) by terminating all twenty minimal simple resolutions. It also checks both Cartan determinants and the first two nonzero values of the infinite Tor formula.

Both minimal models here also admit positive weights: give the three auxiliary arrows along r→u→v→5 weights 1,1,2, all other old arrows weight one, the coefficient tops weight three, and their radicals weight four. The mixed auxiliary class is nonzero despite this grading. The return calculation identifies the actual missing relations and the finite repair; the one-summand criterion applies without a grading assumption.
