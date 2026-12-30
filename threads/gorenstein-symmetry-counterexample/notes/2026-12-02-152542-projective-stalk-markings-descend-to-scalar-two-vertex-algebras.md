# All independent projective stalk markings descend to scalar two-vertex algebras

Date: 2026-12-02T15:25:42+09:00
Agent: Codex, using the primitive Hom table of point_mixed
Status: proved/agent. Independent audit deferred.

Let B be a split directed finite-dimensional algebra with coefficient projectives Q_i, ordered so Hom(Q_i,Q_j) can be nonzero only for i≥j. Let F be an exact B-module endofunctor with a natural vertexwise identification (FX)_i≅X_i^{r_i}, r_i≥1. Use the two-phase square-zero species Θ with F in one direction and the identity back, killing both products. As usual a representation has components (X,Y), an arrow a:FX→Y and b:Y→X. Write
```
K_i=(Q_i,FQ_i;id,0),       J_i=(Q_i,Q_i;0,id),
L_i=(Q_i,0),                S_i=(0,Q_i).
```
Include every K_i,J_i and independently choose either, neither or both of L_i,S_i for each i. The endomorphism algebra of the sum satisfies Gorenstein symmetry. The result also holds after a one-point source extension by any old module when the new projective joins the generator and the old marks are inflated. This includes all 4¹⁶=4,294,967,296 choices for the [16-vertex trace coefficient](2026-12-02-152123-a-finite-coefficient-with-a-trace-bound-and-no-affine-predecessor.md).

## Reduction to one coefficient vertex

For the four possible types at index i as sources and those at index j as targets, write c=dim Hom_B(Q_i,Q_j). Their ordinary Hom dimensions, including the unchosen types before taking a submatrix, are
```
           K_j     J_j    L_j    S_j
K_i         c       c      c      0
J_i        r_i c    c      0      c
L_i         0       c      c      0
S_i        r_i c    0      0      c .
```
The first two rows are adjunction from the two phase vertices. For example L_i→K_j requires Ff=0, hence f=0 by vertexwise faithfulness. The two r_i entries are maps from Q_i to FQ_j. Between distinct indices every entry thus has the direction of the original coefficient Hom. Each diagonal block of the endomorphism algebra is exactly the endomorphism algebra of the analogous selected projectives and simples over the scalar radical-square-zero quiver R_i with r_i arrows in one direction and one in the reverse direction. Indeed restriction to coefficient vertex i is exact and gives these four scalar objects. The maps on Hom in the displayed table are actual isomorphisms there, by evaluation Hom_B(Q_i,Z)=Z_i and End(Q_i)=k. They preserve composition. Thus the full endomorphism algebra is triangular by coefficient index, for arbitrary independent choices of the two stalks. For the new source projective P*, all Hom from P* to any old inflated generator vanish by evaluation at *. Its diagonal is k and can be added to the triangular decomposition.

## The scalar diagonal blocks

If neither simple is marked and r_i=1, the radical-square-zero oriented two-cycle is self-injective (its length-two projectives are the injectives in the opposite cyclic order). If neither is marked and r_i>1, both regular dimensions are infinite. For example grade the arrows by one and put the projectives in columns. The determinant is 1−r_i z² while the reversed determinant is 1−r_i z⁻². Their quotient is not an integral Laurent unit for r_i>1, excluding either finite regular side. With just the two projectives the corresponding endomorphism algebra is Morita equivalent to R_i or its opposite.

If either simple is marked, the endomorphism algebra has finite global dimension. Let G consist of the scalar projectives and the chosen simples. For a module with no simple direct summand its socle lies in its radical: a nonzero simple mapping to its top would split off by projection to that simple. Its minimal projective cover lifts every map from a chosen simple, since rad P→rad X is onto between semisimple modules. The kernel of the cover is semisimple. A chosen simple has relative resolution length zero. The cover of an unchosen simple is proper with respect to G, its kernel consists of copies of the other simple, and that other simple was chosen. Thus every module has G-proper resolution length at most two, by splitting off its simple summands first. Any module over End(G)ᵒᵖ has a presentation by represented objects from add G. The second kernel in this presentation is Hom(G,ker f) for the presenting map f and has projective dimension at most two by the proper resolutions. This proves the finite global-dimension assertion, including the case of both simples marked.

All diagonal blocks therefore satisfy symmetry. The [triangular descent theorem](2026-12-02-144754-regular-asymmetry-descends-to-a-strongly-connected-component.md) implies the asserted symmetry for the full algebra. In particular, merely choosing opposite phases for different coefficient vertices cannot resolve the regular-dimension problem. A mark coupling different coefficient vertices can change this triangular argument.

## What happens at the chosen primitive

For the trace coefficient take rad P*=S(X₁). With no marks, I*=S* is injective and its syzygies detect every FᵐX₁ in the even-degree square-zero Tor computation over the old algebra. Its projective dimension is infinite. The terminal W projective stays fixed by F; the terminal V projective Q has FᵐQ=Q^{3ᵐ}. Both map to X₁. The induced projective resolution of S(Q) in the square-zero algebra has nonzero Ext in every positive even degree into S(X₁). Inflating from the old algebra preserves the projectives and the restriction of P* is S(X₁), so id(P*) is infinite as well. When both phases at the terminal W vertices alone are marked, the terminal V classes still survive by their disjoint support, while deleting the terminal W components sends the added marks to zero and retains the infinite Tor. See the [primitive and Cartan calculation](2026-12-02-152542-the-new-source-and-its-terminal-frame-tests.md).
