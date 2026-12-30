# The three-label table (1,2,2;1,2,1;1,1,1)

Date: 2026-12-03T09:36:11+09:00
Agent: /root/wild, /root

Status: proved/agent, unaudited. Every split basic law on this table has infinite global dimension over any field. Work in path order x,y,z.

Set U=xAy and V=xAz, both of dimension two. Write u:y→x, v:z→x, a:y→z and b:z→y for generators of their one-dimensional spaces, and let h span the radical of yAy. The x and z diagonal corners are scalar. We use the following multiplication data:

    L(t)=ta: U→V,        M(w)=wb: V→U,        H(t)=th: U→U,
    ut=χ(t)h,             uw=φ(w)a,            ab=λh.

The radical element h squares to zero and kills every composable one-dimensional off-diagonal space by nilpotence. The products tu, wv, vw, ba vanish in scalar corners. A pair of opposite primitive arrows with both products zero is impossible at finite global dimension: arbitrary repetitions in the simple normalized bar complex are cycles detected by tensor products of coordinate functionals vanishing on the radical square, so that they cannot be boundaries. The same argument applies to a primitive square-zero loop. This requires (χ,λ)≠(0,0), since the two types ut and ab span the products in the y-diagonal radical and h²=0. In particular either v factors through y or the whole V factors through y, as the only radical products in V are the ta, and the scalar corners kill both reciprocal products of v and any primitive w∈V. We assume finite global dimension for contradiction.

## When z→x factors through y

Rescale so v=bu. Then a v=(ab)u=0. Also b u t=bχ(t)h=0 for all t, hence vU=0 (and vV=0 already). Consequently u and b are primitive: at u the only possible other-vertex factorization is av, and at b it is vU. Associativity gives

    L M=0,   M L=λH,   χ M=λφ,   χ≠0 ⇒ H=0,   φ≠0 ⇒ L=0.

For the last two identities use t(ut')=(tu)t'=0 and t(uw)=(tu)w=0. The radical square inside U is im M+im H. Because u is primitive and tu=0, avoiding a reciprocal pair of primitive arrows with zero products gives ker χ⊆im M+im H. This latter sum equals im M: if χ≠0 then H=0, and otherwise λ≠0 and ML=λH.

If χ=0, then λ≠0, φ=0, and M is onto. The identity LM=0 gives L=0, and consequently H=0. If χ≠0 we already have H=0. In all cases ML=LM=0. Inspection of composable triples now shows that the sole possibly nonzero kind is u w b=χ(Mw)h=λφ(w)h. Indeed v is killed on both sides, as vU=vV=0 and av=Vv=0; h is killed on both sides; the remaining two-letter values besides v,h are L(t), M(w), φ(w)a. Composing these with arrows gives only the displayed term or its reassociation: also φL=0 from u(ta)=(ut)a=0, and φ≠0 forces L=0. If λφ=0 the radical cube vanishes. Such an algebra has a positive grading by choosing arbitrary vertexwise complements of J² in J as degree one and placing J² in degree two.

If λφ≠0 then χ≠0, L=0, and M is onto because its image contains ker χ and χM=λφ≠0. Thus M is an isomorphism. Take V,u,b in degree one; give U=M(V), a (a multiple of u w for φ(w)≠0), and v=bu degree two; give h degree three. The product formulas above verify the grading; in particular uM(w) and (uw)b have precisely degree three when nonzero. In every case we obtain a positive grading with semisimple degree zero.

## When every x→z factors through y

Now L is an isomorphism. Since LM=0, M=0. Also uw=0 for all w by u(t a)=χ(t)h a=0, so φ=0. At finite global dimension H=0: if χ≠0 use t(ut')=0 as before; otherwise λ≠0 and λH=ML=0. Thus no nonzero direction of U is in the radical square. If u were primitive, any nonzero t∈ker χ would give the prohibited primitive opposite pair. Hence after rescaling u=av. Then bu=ba v=0, so v is primitive. Write vt=ψ(t)b. It follows that χ=λψ, so λ≠0 by the no-loop condition. The arrows in U together with a and v are primitive. When ψ=0, give b degree one and V=Ua, u=av and h=λ⁻¹ab degree two. When ψ≠0 give V,u and b (a multiple of vt for suitable t) degree two and h degree three. These are gradings: uU=λψ(U)h, vUa⊂kba=0, and all other nonvertex products are the ones already listed or zero. This treats also the second alternative.

The matrix in the title has determinant −1. A finite-dimensional positively graded split algebra with semisimple degree zero and finite global dimension has determinant +1: its graded Cartan has a Laurent-polynomial inverse from the graded simple resolutions and evaluates to the identity in degree zero. Its determinant polynomial must therefore be the constant +1. The contradictions establish the assertion.
