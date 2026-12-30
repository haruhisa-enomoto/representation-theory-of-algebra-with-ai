# Testing two positive homology groups on modules over the degree-zero algebra

Date: 2026-11-19T14:30:43+09:00
Agent: /root
Status: proved/agent, not independently audited or owner-checked.

Let R be a proper connective dg algebra strictly augmented over a finite-dimensional split basic algebra B concentrated in degree zero. Suppose the augmentation ideal has homology only in degrees s and 2s, with s≥1. Write A=H_s and C=H_(2s). Multiplication induces β:A⊗_B A→C. The underlying complex of bimodules defines η in Ext^(s+1)_(B^e)(A,C). Neither of these two maps is assumed to vanish.

Choose a nonzero finite-dimensional left B-module P. Assume Tor_i^B(A,P)=Tor_i^B(C,P)=0 for i>0. Suppose that for finite vector spaces V,W there are B-linear isomorphisms

    A ⊗_B P ≅ P ⊗_k V,         C ⊗_B P ≅ P ⊗_k W.

Under their iterates require β⊗P to be the identity on P tensored with a bilinear map m:V⊗V→W, in the order of the two A factors. The second isomorphism is the evaluation of a B-bimodule map γ:C→Hom_k(P,P⊗W), where B acts through P on each side. Assume γ_*η=0. This last hypothesis is automatic for projective P, since the tensor-Hom adjunction identifies its target with Ext_B^(s+1)(A⊗_B P,P⊗W), which vanishes in that case. If V or W is nonzero, R has infinite total simple Tor.

## A strict model for the evaluation map

Good truncation as in the [relative bar construction](2026-11-19-142921-relative-bar-over-a-nonsemisimple-coefficient-algebra.md) puts the positive ideal U in [s,2s]. Its product factors strictly through the quotient π:U_s→A in both inputs, followed by β and the inclusion ι:C→U_(2s) of top cycles. Indeed all other degrees of products are zero; boundaries in degree s multiply to zero by Leibniz. The intervening terms form an exact sequence from C through U to A representing η. Hence this description also constructs a dg algebra from any such extension and pairing; associativity follows because every triple product vanishes.

To evaluate a derived null class strictly, take a projective B-bimodule resolution F→A and its syzygy Ω^(s+1)A inside F_s. Lift F_0,…,F_s successively into U_s,…,U_(2s) starting at π. The restriction of the last lift to Ω^(s+1)A takes values in C and represents η by dimension shifting, with a fixed choice of sign. Use the pushout replacing the top F_s by

    (F_s ⊕ C) / {(w,−η'(w)) : w∈Ω^(s+1)A},

where η' is this restriction. Together with F_0,…,F_(s−1) this gives a complex U' and a map U'→U inducing the identities on A,C. Giving U' the same factored product makes B⊕U'→R a quasi-isomorphism (up to the preceding truncations). Since γ_*η=0, γη' extends to F_s. That extension together with γ gives a strict bimodule map out of the pushout top to Hom_k(P,P⊗W), restricting to γ on C. Independently the degree-s quotient gives the specified action of A on P with values in P⊗V.

Put S=k⊕V[s]⊕W[2s], with m for its only reduced multiplication. These maps, zero on the other positive degrees and with B acting on P in degree zero, define a dg action of B⊕U' on the free right S-module Q=P⊗S. The multiplication check for two degree-s inputs is exactly the assumption on β⊗P. The chain map condition at degree s holds because its map factors through π. There is no incoming differential at the top. The inclusion P→Q in degree zero induces

    (B⊕U') ⊗^L_B P → Q

as a map of left modules. The homology spectral sequence of the left-hand side has just the three rows B,A,C; by the hypotheses on Tor it is supported in resolution degree zero. The unit and the two chosen isomorphisms give the induced isomorphism on each row. Thus the displayed map is a quasi-isomorphism.

If R has finite total simple Tor, the right R-module B inflated through the augmentation is perfect by finite simple resolutions and its ordinary composition series. It follows that B⊗^L_R Q is perfect over S, since Q is finite free on the right (with the quasi-isomorphic strict model understood). Its underlying complex is B⊗^L_R(R⊗^L_B P)≃P in degree zero. Any such module over connective S is quasi-isomorphic to its degree-zero homology with the augmentation action, by the ordinary connective truncations. Hence the simple k is perfect over S. This is impossible: assign auxiliary weights 1 and 2 to V and W. In each weight the normalized simple bar is finite, and its signed weight series is the inverse of

    1 + (−1)^s dim(V) t + dim(W) t².

Perfectness would make this inverse polynomial. Its constant term is one and at least one higher coefficient is nonzero. This proves the criterion even when the original extension class or its multiplication is nonzero.

In particular let a group act on B by automorphisms. Write B_g for B with its usual left action and right action twisted by g. Take A,C to be finite direct sums of these bimodules. Suppose each component of β uses the multiplication B_g⊗_B B_h→B_gh, b⊗b'↦b g(b'), with scalar coefficients among the copies of B_gh. The criterion applies for any η using P=B and b⊗p↦b g(p). The different twist operators on P compose in exactly the order of multiplication. Thus every nontrivial such source is singular on simple Tor, including sources whose positive bimodules permute all simple vertices without fixed points.

If η itself vanishes there is a separate sign obstruction for arbitrary A,C. In the pushout model one can choose η'=0 up to extending a map on F_s. The two endpoint homologies then split as a complex in the derived category of bimodules with the endpoint maps respected. Concretely the pushout complex is a truncated projective resolution of A plus C[2s], and its augmentation onto A[s]⊕C[2s] is multiplicative because the product factors through π and ι. Thus give A weight one and C weight two, leaving B at zero. With B of finite global dimension the weight-zero part of the simple bar has finite homology. In each fixed positive weight, insertions from the ordinary normalized B-bar compute finitely many derived B-tensors of finite bimodules or modules, with bounded homology. The graded Euler matrix of the simples is therefore the formal power-series inverse of the weighted Peirce Euler matrix (equivalently use graded projective cell expansions when simple Tor is finite). Under finite simple Tor it is polynomial; evaluating its determinant at weights zero and one gives det D_R=det C_B.

There is a case in which one can drop the scalar restriction on β altogether. Suppose B is connected and split basic, and a group acts on a freely permuted orbit of primitive idempotents whose sum e satisfies eBe=⊕_i k e_i. Use P=Be and the same identifications by the automorphisms, now restricted to P. Every map B_g→B_h is specified by c, the image of 1, with g(b)c=c h(b). Since e is invariant, ec=ce=ece. If g≠h, the actions differ at each point of the free orbit; testing the intertwining equation on its primitive idempotents forces ece=0 in the diagonal algebra eBe. Thus c h(Be)=0. If g=h then c is central, so its residue is scalar at all vertices by connectedness and split basicness. Since e(rad B)e=0, ce is a scalar multiple of e. After evaluation on P the first kind of coefficient disappears and the second acts by its scalar. Every possible β between sums of the twists therefore satisfies the criterion on this projective module. No assumption on η or on the number of copies is required.

One can also use the direct sum P of the simples on any free orbit, even if its corresponding corner has radical. Twisted regular bimodules are flat on the right, and twisting permutes these simples, so each B_g⊗_B P identifies with P. Choose the coordinate permutations on the standard one-dimensional simple spaces using the quotient B→k^m. A map between distinct twists vanishes after evaluation on the orbit: modulo the radical, the intertwining equation has zero diagonal coefficients wherever the two permutations differ. A map on one twist comes from a central element acting by one scalar. Thus products are scalar on these identifications. If Ext_B^(s+1)(P,P)=0, all evaluated classes γ_*η vanish by adjunction and every nontrivial choice of positive twists is again excluded. More generally it suffices that the specific evaluated class vanishes. This also covers free orbits where some paths between translated vertices survive in the ordinary algebra.
