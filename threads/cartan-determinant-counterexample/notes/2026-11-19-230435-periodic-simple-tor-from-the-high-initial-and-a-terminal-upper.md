# Exponential simple Tor in the degree-five-only repair

Date: 2026-11-19T23:04:35+09:00
Agent: /root/transport
Status: proved/agent, unaudited.

Use the winning degree-four checkerboard with both active quartics and the subsequent degree-five-only repair. There are two high initial left-leaf quotients p₄,p₅ of X at each old site. On the private detour i→v→j write

    A_iv = X_i⊗D_k B₀,v                      in degree four,
    B_vj = Y_v⊗D_k X_j                       in degree one,
    U_(v,l) = Y_v⊗D_k L_l,j                  in degree two, for each selected terminal l,
    G_(v,a) = L_a,i⊗D_k X_j                  in degree five, for a=4,5.

The G-product on A_iv and the terminal lower B_vj uses p_a at i, the private quotient Y→B₀ at v and the identity at j. Its coefficient is nonzero in both labels. The pure old second for the quartic A is represented through ker(X→L₄⊕L₅), as in the repair. The 38 terminal uppers keep their ordinary parallel-lower extensions. The reverse quartic and the other positive letters can have their specified operations.

Let N_ij count the physically chosen private terminals on i→v→j, with different labels at the same v counted separately. Let N^(b) count those of the single label b. For either initial label a and final label b in {4,5}, and every n≥1, the new algebra R satisfies

    dim Tor_(8n)^R(D_k L_a,i, L_b,j) ≥ (N^(n−1)N^(b))_ij.

The physical terminal-exchange incidence gives

    N = [[0,3,2,1,1],
         [2,0,2,2,1],
         [2,2,0,3,2],
         [2,2,2,0,1],
         [2,2,2,2,0]].

Thus for the split sum of simples E, dim Tor_(8n)^R(E,E)≥2∑_ij(Nⁿ)_ij≥10·7ⁿ. The same bound persists after square-zero paired simple-socle surgeries in degrees seven and eight.

## A quotient retaining the degree-five multiplication

Keep the ordinary algebra. Keep each high initial with its left factor projected to L₄,i⊕L₅,i by the two quotients. Denote its two external summands by A′_(v,a). Keep the terminal lower B_vj, each selected terminal upper U_(v,l), and the G_(v,a). Forget all other positive modules. The retained terminal η from B into U remains the given one, with arbitrary pure and mixed coefficients. The retained ordinary product A′_(v,a) B_vj→G_(v,a) uses the private quotient Y→B₀, multiplied by a nonzero scalar. These are all positive operations in this quotient.

Indeed the original individual extension into the high initial now projects to zero by the joint-kernel choice of its ordinary old representative. An extension into a terminal U has only its parallel terminal lower as possible positive input; it cannot be the product of two lowers since v exits only to j. The G-operation factors through the projected high initial, and every other operation has discarded output. This yields a strict projection in the stated representatives. Equivalently the earlier square-zero coefficient change for the initial quartic can be made before pulling back the degree-five operations.

## The normalized open bar on a fixed physical sequence

In this quotient, start and finish at old vertices. Split its positive open word according to successive visits to old vertices. Each portion from one old vertex to the next, with its physical v and initial label a recorded, has one of three forms:

    A′_(v,a) B_vj,        G_(v,a),        A′_(v,a) U_(v,l).

Ordinary radical chains are inserted at all cuts, including the open ends. The physical index v is part of the label on the singleton G. Thus the complex splits over the number n and the ordered sequence of old endpoints, physical sites and initial labels. The terminal extensions change only the choice of the third form and its terminal label. Ordinary actions preserve all physical labels.

Filter a fixed such summand by the number of terminal U's. Its differential preserves that number or increases it. In the associated graded fix the positions and labels already carrying U. At every other position the only positive operation changes A′B to the corresponding G. Take ordinary-cut homology first by filtering on the number of these contractions. The private cut in A′B is dual to RHom(Y,B₀), concentrated in degree zero, with its scalar spanned by the quotient Y→B₀. The contraction is therefore an isomorphism on the private factor. It leaves the two old exterior modules literally unchanged, including all marked cuts into adjacent portions. Distinct positions give the signed total tensor differential of two-term isomorphisms: after identifying the cut spaces across the choices, toggling a position is its scalar times the identity with the bar sign. Equivalently fix any available position and use its inverse as the contracting homotopy, with the Koszul position sign. This complex is acyclic whenever one or more positions lack U.

Only the all-U position survives on taking homology of this filtration. It has just ordinary cut differentials and its homology is the tensor product of the individual derived cut groups. The number of positions is finite, so no later differential can enter it. In particular a scalar all-U word whose ordinary cuts are nonzero gives an actual nonboundary in the quotient even with the terminal extensions active. Merely projecting away the terminal lower and its η would not establish this assertion.

## Cycles before projection and simple end conditions

Take any n-step physical itinerary with a selected terminal l_t at each step. In R the word has positive letters

    A_(i₀v₁), U_(v₁,l₁), A_(i₁v₂), U_(v₂,l₂), …, A_(i_(n−1)v_n), U_(v_n,l_n).

Use right coefficient D_k L_a,i₀ and left coefficient L_(l_n),i_n. At the first old cut choose a scalar functional on Hom(X,L_a) nonzero on p_a. At each later old cut before A choose a scalar functional nonzero on the quotient p_(l_(t−1)) to the preceding terminal label. At each private cut use the scalar functional nonzero on Y→B₀. At the final end use the leaf identity. All these ordinary cycles have bar length zero. After projection the summand with the initial A′-label equal to the preceding terminal label at every old visit has nonzero scalar cuts, now dual to the corresponding leaf identities. The preceding filtration proves its homology class nonzero. Distinct physical choices have either different direct physical summands or different labels in the all-U space on the last page.

In R the displayed chain is a cycle: no terminal or initial lower is present, so the positive operations of the two-stage model, the quartics and the active degree-five product all vanish on it. This point survives arbitrary further operations into square-zero socles of degrees seven and eight. There are no ordinary radical letters in the representatives. Every consecutive pair of positive letters has degrees 4 and 2, so binary output degree six. Every segment of length at least three has output degree at least 2+4+2+1=9, since an r-ary operation has homological degree r−2. A single positive input cannot produce either high socle degree. Consequently the same chains remain cycles, and projection forgetting the new socles sends them to the previously detected independent classes. In particular all-lower paired surgeries take no inputs from these chains.

Each step contributes the suspended degrees 5+3=8 with only scalar cuts. Counting choices with the indicated final label gives the stated bound at simple endpoints.
