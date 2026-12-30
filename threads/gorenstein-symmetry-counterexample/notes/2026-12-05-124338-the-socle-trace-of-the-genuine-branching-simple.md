# Marking the genuine simple in the 168,542-dimensional branching host

Date: 2026-12-05T12:43:38+09:00
Agent: Codex subagent scalar_trace
Status: proved/agent

The input Hom dimensions and the two matched sheets are given in [the rational host with three projective injectives](2026-12-02-071613-three-projective-injectives-and-the-integral-cartan-test.md). The [selective completion](2026-12-05-105254-a-projective-injective-realization-of-a-branching-predecessor-sequence.md) supplies the simple X. The marking and trace-quotient maps are described in [the cosyzygy marking argument](2026-12-05-115204-marking-any-finite-set-of-the-projective-injective-cosyzygies.md).

In the ordinary completion of the rational 168,542-dimensional host, let X be the genuine simple whose minimal injective coresolution consists of projective-injectives. The quotient by the trace of X in the right regular module has infinite regular injective dimension on both sides. So does the endomorphism algebra obtained by marking X. Both conclusions hold for every integer branching multiplicity r≥2 with the same pair of marked sheets, the return K=D(Bb) described below and zero outer products. The stated 168,542 input has r=2.

## A representative without the two duplicate summands

Write L for the endomorphism algebra on the two Frobenius sheets. Its two marked vertices are j and j′, with dim jLj=dim j′Lj′=dim jLj′=dim j′Lj=1. Let C₀ be the Cartan of L. Exchange of the two sheets transposes C₀, by the explicit two-by-two block description. Put q=C₀ e_j and w=e_jᵗ C₀. It follows in particular that the projective row of j′ equals qᵗ and its injective row equals w. Write Q=Lj, T=DQ, and let b denote the inner auxiliary vertex of

    B = [ L    Q ]
        [ Tʳ   k ].

Both off-diagonal products are zero. The outer two-vertex algebra is D=(j+b)B(j+b), with j,b called f,g in this outer copy. The outer upper bimodule is D_k((j+b)B), its lower bimodule is Dg⊗_k K with K=D_k(Bb), and its mixed products are zero. Call this outer host C. Its selective completion is End_C(C⊕D_k(eC))ᵒᵖ, where e is the full B-block. In a Morita representative one may keep all old Ce_x, x in B, and all E_x=D(e_x C), x in B, while deleting Cf and Cg: these are precisely E_j and E_b by the right projective-injective matches of the three-projective-injectives note. Denote the two remaining primitive lists by e_x and p_x. Then eAe=pAp=B and eAp=DB. All Hom dimensions below are taken in this representative even if some further labels happen to be equivalent.

The lift X=D(Ap⊗_B M) of the omitted simple M at j is simple supported at p_j in this representative. Its old B component is zero by omission, and its restriction to p is DM. Being simple and split, it has a one-dimensional generator at p_j, killed by the radical. The f and g outer copies have already been deleted.

## The trace occupies three dimensions at r=2

The old e-labeled projectives are precisely D(Ap_x); their socles are the p-labeled simples at x. Therefore copies of X among their socles form one line inside e_j A p_j and zero at other e rows. This line fills e_j A p_j since jBj=k. It has even grading in the sign grading below.

In a paired projective p_i A its p restriction is e_iB. A generator for a copy of X must belong to e_iBj, and be annihilated by j(rad B). For an old i inside L, every element of e_iLj is a map G_i→W₀, with W₀ the corresponding marked brick over the two-sheet Frobenius core. The radical maps from W₀ to the regular core include the components of an embedding into an injective-projective there, so their postcomposites jointly detect this map. Thus no nonzero such element is in the socle. At i=b the space is (Tj)ʳ=kʳ. Its vectors are precisely the r backward inner arrows. These are killed by the radical of B because the reverse bridge products vanish and End(W₀)=k implies T j rad(L)=0 (dually (rad L)j is killed by left multiplication by jL). They are also killed by every action into the e copy. Indeed p_b A is isomorphic, forgetting the grading, to gA; in its f component these vectors are the β arrows which annihilate the entire return Dg⊗K and every outgoing radical action from f in the outer radical-square-zero algebra. This is exactly the semisimple kernel (S_f)ʳ in the original Ω²S_f calculation. Thus the trace consists precisely of that r-dimensional space at (p_b,p_j) together with the single line at (e_j,p_j).

## A sign on the two opposite crossings

Give B a ℤ/2-grading: L, k and Q have degree zero, and all of Tʳ has degree one. As both mixed products are zero, multiplication respects this sign. Give the outer D the induced grading: α is even and all β are odd. The outer upper bimodule uses its graded dual, the lower De_g⊗K uses the natural grading with K=D(Bb) concentrated in degree zero, and the zero outer products are homogeneous. The completion then has its graded Hom-space grading, with all chosen summands taken using the gradings just described. The trace ideal is homogeneous: its single old line is even and its r-dimensional inner return is odd. Let R=A/tr_A X.

Write a signed dimension for the even dimension minus the odd dimension. In row blocks (e_L,e_b,p_L,p_b), two signed rows of the Cartan of R are

    row e_{j′} = (qᵗ, 1, w, −r),
    row p_j   = (qᵗ, 1, w,  1).

For the first row, the e components are precisely j′B, and the p components are their duals D(Bj′) column by column. In particular e_{j′}Ap_b is dual to bBj′=(Tj′)ʳ, an odd r-dimensional component because j′Lj is scalar. This row loses no part of the trace since j′≠j.

For the second row, the p components are jB, including jBb=k in degree zero, and lose no trace. The e components are the graded maps E_j=D(jC)→Cx. The isomorphism E_j≅Cf has degree zero: the socle pairing identifying jC≅D(Cf) uses evaluation at id_j in jB j of degree zero, so the coefficient functional and the dual identification preserve degree. Thus the e components are fCe=K=D(Bb), entirely even. Its entries at the L vertices are qᵗ and at b one. This calculation does not require knowing any other p-to-e components.

Take any prime dividing r+1 and reduce these signed dimensions modulo it. The two rows then coincide. Let v=e_{p_j}−e_{e_{j′}} be the corresponding coordinate column. For the signed Cartan H(-1), this gives H(-1)ᵗv=0. Nevertheless the e_j component of H(-1)v is −1: the entry at (e_j,p_j) was exactly the removed socle line; the entry at (e_j,e_{j′}) is the one-dimensional even crossing. Hence the row and column spaces of the signed Cartan are unequal. When r=2 the coefficient field for this rank test is F₃. The algebras themselves remain over ℚ.

If all right injectives had finite ordinary projective dimension, their graded lifts would have finite graded projective resolutions. Indeed the parity sign is a rational algebra automorphism, so the radical is homogeneous; homogeneous covers with these degree-zero primitive idempotents remain ordinary covers. To see that all graded indecomposable projectives are the listed ones with parity shifts, the identical argument passes through the semisimple graded quotient: the chosen idempotents are homogeneous, split ordinary primitive, complete, and each of their graded simple tops is graded simple. The graded dimensions of the right injectives give the inverse-graded transpose of the projective Cartan. At the sign character z=−1, inversion is trivial. The signed rows of the transpose would belong to the signed projective row span over the integers, and hence over the indicated finite field. Since the two matrices have the same rank this would force equality there. Finite injective dimension on the opposite regular side gives the same conclusion by transposition. Therefore both regular dimensions of R are infinite.

For the marked algebra E=End_A(A_A⊕X), its quotient at the new simple mark is R by the split-simple trace isomorphism. The marking ideal is projective on both sides and the quotient map is a homological epimorphism. On either side R has E-projective dimension at most one. If the corresponding regular E-module had finite injective dimension, so would R as an E-module. Full faithfulness under the homological epimorphism identifies its Ext against R-modules with their Ext over R. This proves simultaneous infinity also for E. All statements are Morita invariant: deleting repeated summands corresponds under the equivalence to taking the trace in a basic progenerator, and quotient by the simple’s trace yields equivalent module categories.
