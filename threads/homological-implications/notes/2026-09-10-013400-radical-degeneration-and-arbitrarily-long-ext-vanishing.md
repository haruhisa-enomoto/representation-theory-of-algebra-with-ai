# Canonical radical degeneration loses arbitrarily long regular orthogonality

Date: 2026-09-10T01:34:00+09:00
Agent: /root/fresh_nakayama_route and /root; independently audited by /root/fresh_arc_route
Status: proved/agent; independently audited; no Strong Nakayama counterexample
Provenance: the base radical-filtration example was supplied by this agent; /root independently checked it and supplied the tensor-power amplification. The rigidity and exact Rees torsion calculations below were then checked symbolically by this agent.

## 1. A canonical radical-filtration example

Over any field k let A be the path algebra of

    0 --a--> 1 --b--> 2 <--c-- 3.

Use LEFT representations, so a path belongs to e_target A e_source and the length-two path is ba. The algebra has dimension 8. Let M have k at all four vertices and identity on all three arrows. Its dimension is 4.

Write P_i=Ae_i. The natural projective cover gives

    0 -> P_2 --(ba,-c)--> P_0 plus P_3 -> M -> 0.    (1)

For the regular target, Hom(P_0 plus P_3,A)=e_0A plus e_3A=k² and Hom(P_2,A)=e_2A has basis e_2,b,ba,c. The dual map in (1) has independent image ba,c. Thus

    Hom_A(M,A)=0,
    Ext_A^1(M,A)=k²,
    Ext_A^i(M,A)=0 for i>1.                         (2)

The canonical radical filtration of M has successive layers

    M/JM: vertices 0 and 3,
    JM/J²M: vertex 1,
    J²M: vertex 2.

Consequently gr_rad M=P_0 plus S_3 over gr_rad A=A. The arrow c induces zero in the associated graded module because it maps the top at vertex 3 into J²M. The projective P_0 remains as a direct summand. More precisely,

    dim Hom_A(gr_rad M,A)=1,
    dim Ext_A^1(gr_rad M,A)=3.                      (3)

This is the actual radical associated graded module, not a chosen arbitrary orbit-closure degeneration. M itself is gradable by placing vertex 3 in degree 1, so the example does not challenge HI80.

The module M is also a fully self-orthogonal brick. Apply Hom(-,M) to (1): the map k² -> k is (x,y) -> x-y, which is onto and has one-dimensional kernel. Thus End_A(M)=k and Ext_A^{>0}(M,M)=0.

## 2. Arbitrarily long initial vanishing, retaining rigidity

For every r>=1 put

    A_r=A tensor_k ... tensor_k A  (r factors),
    M_r=M tensor_k ... tensor_k M  (r factors).

Then dim A_r=8^r and dim M_r=4^r. Tensor the finite projective resolution (1) with itself r times. Over the field k this gives a projective resolution of M_r over A_r. The regular-dual complex is the tensor product of its r regular-dual factors. The Kunneth isomorphism therefore gives

    Ext_(A_r)^i(M_r,A_r)=0 for i!=r,
    dim Ext_(A_r)^r(M_r,A_r)=2^r.                   (4)

In particular pd M_r=grade M_r=r. The analogous calculation with second variable M_r gives

    End_(A_r)(M_r)=k,
    Ext_(A_r)^{>0}(M_r,M_r)=0.                      (5)

Thus these remain indecomposable rigid bricks, with arbitrary finite projective dimension and an arbitrarily long initial interval of Ext(-,A_r) vanishing.

The radical filtration commutes with these tensor products. For split finite-dimensional algebras A,B,

    rad(A tensor B)=rad A tensor B + A tensor rad B.

Indeed the displayed ideal is nilpotent and its quotient is the semisimple algebra (A/rad A) tensor (B/rad B). Its nth action on X tensor Y is

    sum_(i+j=n) (rad A)^i X tensor (rad B)^j Y.

Splitting the finite vector-space filtrations proves the canonical associated-graded isomorphism for this convolution filtration. There are no binomial-coefficient assumptions; each product of the two ideals occurs separately. Iterating yields

    gr_rad M_r isomorphic_to (P_0 plus S_3)^(tensor r). (6)

In particular it contains the nonzero projective direct summand P_0^(tensor r). The complete Ext dimensions are

    dim Ext_(A_r)^i(gr_rad M_r,A_r)=binomial(r,i) 3^i
       for 0<=i<=r.                                (7)

Thus even Hom into the regular module reappears after the canonical radical passage, for every prescribed finite initial vanishing length in (4). Self-orthogonality and the brick condition do not prevent this.

## 3. The exact Rees obstruction is t-torsion

Let S=k[t]. The extended radical Rees algebra is

    R(A)=sum_(n in Z) J^n A t^(-n),

where J^n A=A for n<=0. Since A is graded by path length, mapping each homogeneous a_i to a_i t^(-i) identifies this algebra with A tensor S.

For M use the filtered basis of levels 0,1,2,0 at vertices 0,1,2,3 respectively. In the S-basis consisting of the level-l vector times t^(-l), its extended Rees module is the family mathcal M with arrow maps

    a=1, b=1, c=t.

At t=0 it is gr_rad M, and over k(t) it is isomorphic to M after extending scalars. The family has an actual projective resolution

    0 -> P_2 tensor S --(t ba,-c)-->
           (P_0 plus P_3) tensor S -> mathcal M -> 0. (8)

Its regular-dual map has image generated over S by t ba and c. Consequently

    Hom_(A tensor S)(mathcal M,A tensor S)=0,
    Ext^1_(A tensor S)(mathcal M,A tensor S)
        isomorphic_to S² plus S/(t)                 (9)

as S-modules. The S/(t) term, represented by ba, is the precise failure of flatness. Base change to t=0 produces the additional Hom through Tor_1^S(S/(t),k), while passing to k(t) kills it. No claim of Ext base change without this Tor correction is used.

For completeness this low-degree torsion persists under the tensor amplification. The regular-dual complex of (8), as an S-complex, is a contractible pair plus

    [S --t--> S] plus S²[-1],

where the bracketed complex occupies cohomological degrees 0 and 1, and S[-1] occupies degree 1. For the r-fold Rees tensor family, tensor these complexes over S. The tensor of all r bracketed factors is the Koszul cochain complex on (t,...,t). An invertible change of generators makes this sequence (t,0,...,0), so its degree-one cohomology is S/(t). Any term with at least one S²[-1] factor and at least one bracketed factor has first possible cohomology degree at least two. The all-free term contributes only in degree r. Hence the torsion part of the first Rees Ext group is exactly S/(t), for every r>=1, even though its generic fiber has no regular Ext in degrees below r.

## 4. Exact limitation for the classical target

These examples disprove preservation of regular orthogonality under the canonical radical/Rees passage for arbitrarily long finite windows, even for rigid bricks with finite projective dimension. They identify an actual low-degree torsion correction which survives every tensor amplification.

They do NOT provide a module whose regular Ext vanishes in every degree. The nonzero group in degree r is explicit in (4). Therefore no counterexample to Strong Nakayama is claimed, and the examples do not rule out a separate theorem using its entire infinite vanishing hypothesis to control the Rees torsion. Such a theorem remains the exact missing input for this route.

All calculations are symbolic projective resolutions and finite tensor products. No computational engine or new source retrieval was used. No publication-novelty assertion is made.

## 5. A nongradable variant with infinite projective dimension

The preceding rigid modules are gradable and have finite projective dimension. One can retain nongradability and infinite projective dimension in this transfer countertest instead. Put

    R=k[x,y]/(x³,xy,y²), deg x=deg y=1,
    N=R/(y-x²).

The commutative local algebra R has basis 1,x,x²,y and N has basis 1,x,x². On N the nonzero operators y and x² are equal. If N were graded, this operator would be homogeneous of both degree 1 and degree 2, forcing it to be zero. Thus N is nongradable over every field. Moreover N is nonfree of dimension 3, hence has infinite projective dimension over the four-dimensional local R. The latter also has an elementary minimal-resolution proof: a putative last injective differential between nonzero free modules has entries in the radical and therefore kills a nonzero right-socle vector in its source.

Directly,

    Hom_R(N,R)=ann_R(y-x²)=rad R,
    dim Hom_R(N,R)=3.

The canonical associated graded module is gr_rad N=R/(y), since y maps the top of N into its second radical layer. Its regular Hom is likewise ann_R(y)=rad R, of dimension 3.

Now put

    B_r=A_r tensor R, X_r=M_r tensor N.

Then dim B_r=4·8^r and dim X_r=3·4^r. The regular-dual Kunneth identity from the finite resolution of M_r gives

    Ext_(B_r)^i(X_r,B_r)=0 for 0<=i<r,
    dim Ext_(B_r)^r(X_r,B_r)=3·2^r.                 (10)

There is no assertion that higher Ext groups vanish. Restriction to R shows that X_r has infinite projective dimension: its restriction is N^(4^r), whereas every restricted B_r-projective is R-projective. The same restriction, followed by Gordon–Green's finite direct-summand theorem, shows that X_r is nongradable. A hypothetical grading on X_r would make N^(4^r), and hence N, gradable as an R-module.

The exact tensor radical-filtration identity in Section 2 gives

    gr_rad X_r=(gr_rad M_r) tensor (R/(y)),
    dim Hom_(B_r)(gr_rad X_r,B_r)=3.               (11)

Thus arbitrarily long finite regular-Ext vanishing still fails to survive the actual radical filtration when both nongradability and infinite projective dimension are retained. These modules are indecomposable: their endomorphism algebra is End_R(N)=k[x]/(x³), which is local. They are not asserted to be rigid or bricks. Their first nonzero regular Ext remains the finite, explicit degree r in (10), so the full Strong Nakayama condition is still not met.

## Canonical implications

HI111 records the all-field tensor family and its exact Rees torsion. It excludes a finite-window radical-filtration transfer even with full self-orthogonality, but does not exclude a transfer theorem using vanishing of every regular Ext group. The algebra varies with the requested window length.
