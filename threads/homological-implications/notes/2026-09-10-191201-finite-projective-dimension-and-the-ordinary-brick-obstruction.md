# Finite projective dimension and the ordinary-brick obstruction

Date: 2026-09-10T19:12:01+09:00
Agent: /root/fresh_arc_route
Status: proved/agent; complete independent proof audits by /root and /root/fresh_nakayama_route

All modules are finite-dimensional, over an arbitrary fixed field k. A brick has a division ordinary endomorphism ring. A stable brick is a nonzero projective-free module whose endomorphism ring modulo maps factoring through projectives is a division ring. These conditions are different even for modules of projective dimension one.

## 1. A tensor operation preserves every finite projective dimension but removes all ordinary bricks of finite projective dimension

Let A be any nonzero finite-dimensional k-algebra, put R=k[epsilon]/(epsilon^2), and put B=A tensor_k R.

Then

    findim B = findim A,
    pd_B(X tensor_k R) = pd_A X

for every finite A-module X, including infinite projective dimension in the second equality. Moreover, B has NO nonzero ordinary brick of finite projective dimension.

For the dimension statements, A subset B is a split Frobenius extension. The exact HI92 proof identifies pd_B M with pd_A Res M whenever the former is finite. Conversely, exact induction preserves projective resolutions, and Res(X tensor R)=X^2 gives the reverse projective-dimension inequality. This proves the equality of little finitistic dimensions. The split induced-module argument also gives the second formula with infinite values.

For the brick assertion, let M be a nonzero B-brick. Multiplication by 1 tensor epsilon is a central square-zero endomorphism of M. A division ring has no nonzero nilpotent elements, so epsilon M=0. On the other hand, restriction along R subset B preserves projectives because B is free as a left R-module. If pd_B M were finite, then pd_R M would be finite. Since R is self-injective, M would be R-projective, and hence free. A nonzero free R-module is not annihilated by epsilon. This is a contradiction.

The argument needs neither an algebraically closed field nor splitness or basicness of A. It even excludes projective ordinary bricks over B.

## 2. Exact universal scope and finite counterexamples

Fix k, and consider the following proposed universal reduction:

    For every finite-dimensional k-algebra A, if finite projective
    dimensions are unbounded, then the projective dimensions of
    finite-pd ordinary A-bricks are unbounded.

This assertion is equivalent to the universal little FDC over k. FDC implies it vacuously. Conversely, apply the assertion to B=A tensor R from Section 1: B has no finite-pd ordinary bricks at all, so the assertion forces findim B to be finite. The equality findim B=findim A proves FDC for A. This is an equivalent-strength statement, not a solution.

There are also concrete finite counterexamples to equality of finitistic dimension with the supremum detected by finite-pd ordinary bricks. For n>=1 let A_n be the radical-square-zero line algebra

    0 -> 1 -> ... -> n,
    all paths of length two zero.

Use left representations with the displayed arrow directions. Each nonterminal simple has the next simple as its first syzygy, and the terminal simple is projective. Thus gldim A_n=n. The algebra B_n=A_n tensor R has dimension 4n+2 and findim B_n=n, but has no nonzero finite-pd ordinary brick. In particular B_1 has dimension six and finitistic dimension one.

All these are finite statements and do not give an algebra of infinite finitistic dimension. They show that an ordinary-brick argument would have to supply precisely the missing global FDC input, even on a family with an empty finite-pd brick class.

## 3. Stable bricks always detect the first positive projective dimension

For every finite-dimensional A, the following are equivalent:

1. findim A>0;
2. there is a projective-free left stable brick of projective dimension one;
3. some simple right A-module S has Hom_right-A(S,A)=0;
4. A is not right Kasch.

Here right Kasch means that every simple right module embeds in A_A. The equivalence of 3 and 4 is the definition, because a nonzero map from a simple is injective.

For 1 implies 3, taking a suitable syzygy supplies a nonprojective module M of projective dimension one. Choose its minimal resolution

    0 -> P_1 --u-> P_0 -> M -> 0.

Its transpose Q=coker(u*:P_0*->P_1*) is a nonzero right module and Q*=0: dualizing the cokernel identifies Q* with ker u under projective evaluation. Q is nonzero because surjectivity of u* would split, forcing u to split and M to be projective. Choose a simple quotient Q->S. Precomposition embeds S* in Q*=0, giving 3.

For 3 implies 2, take a minimal right projective presentation

    Q_1 -> Q_0 -> S -> 0.

Its dual is exact

    0 -> Q_0* -> Q_1* -> Tr S -> 0.

Thus Tr S has projective dimension at most one. Transpose is the standard contravariant equivalence of stable module categories, and S*=0 makes every projective-factor endomorphism of S zero. Consequently

    End_st-left-A(Tr S) = End_right-A(S)^op

is a division ring. Remove any projective summands of Tr S. Its remaining part is nonzero and indecomposable, has the same stable endomorphism ring, and has projective dimension exactly one. The remaining implication 2 implies 1 is immediate.

In particular, findim_left A=0 iff A is right Kasch. This criterion does not bound higher finite projective dimensions. The transposition argument loses the original higher projective dimension when it chooses the simple quotient.

## 4. The ordinary obstruction does not extend to stable bricks

In the six-dimensional algebra B_1=R tensor k(1->2), write left modules as maps of R-modules. The indecomposable projectives are

    P_1=(R --id-> R),  P_2=(0 -> R).

Let M=(R --epsilon-> R). There is an exact projective resolution

    0 -> P_2 -> P_1 direct-sum P_2 -> M -> 0,

where the epimorphism is the identity at vertex 1 and (epsilon,1):R^2->R at vertex 2. Its kernel is (0->{(x,-epsilon x):x in R}), which is P_2. The module is not projective, since its arrow is not a split monomorphism. Hence pd M=1.

Its endomorphism algebra is

    {(u,v) in R^2 : v epsilon=epsilon u} = R fiber-product_k R.

This is a three-dimensional local algebra. Its radical consists of the pairs (a epsilon,b epsilon). A factorization through P_1 supplies (epsilon,epsilon), and a factorization through P_2 supplies (0,epsilon). These two elements span the radical. Conversely no endomorphism with nonzero residue factors through projectives, since it is invertible and such a factorization would make M projective. Therefore

    End_st-B_1(M)=k.

Thus M is a projective-free stable brick of projective dimension one, even though B_1 has no nonzero finite-pd ordinary bricks. In particular central nilpotents can vanish stably on a nonprojective finite-pd module.

The same separation holds at EVERY finite height in the family of Section 2. Over B_n put R at each vertex 0,...,n and let every arrow act by multiplication by epsilon. Call the resulting module M_n. The defining length-two relations hold because epsilon^2=0.

As a differential A_n-module, the differential given by the central epsilon is acyclic, and its cycle module is the semisimple A_n-module direct sum_i S_i: every arrow kills epsilon R. The exact HI92 periodic-cycle formula, reproduced in Section 3 of its cited proof note, consequently gives

    pd_(B_n) M_n = pd_(A_n)(direct sum_i S_i) = n.

This uses the actual cycle criterion, not the false converse that finite projective dimension upon restriction alone implies finite projective dimension upstairs.

The endomorphisms of M_n are tuples (u_0,...,u_n) in R^(n+1) whose scalar residues all agree. This is a local algebra of dimension n+2, with radical epsilon k^(n+1). For each i<n, the projective supported at adjacent vertices i,i+1, with its identity arrow, supplies a factorization whose composite has epsilon at these two positions and zero elsewhere. Explicitly the map into this projective has components epsilon and 1, and the map out has components 1 and epsilon. The boundary conditions at both neighboring arrows hold by epsilon^2=0. The terminal projective supplies the factorization with epsilon in coordinate n only. These n+1 composites span the entire radical over every field. No invertible endomorphism factors through projectives because pd M_n=n>0. Hence

    End_st-(B_n)(M_n)=k.

Thus B_n has a projective-free stable brick of projective dimension n while having no nonzero finite-pd ordinary bricks. This is an all-n family of finite examples; it makes no fixed-algebra unboundedness assertion.

## 5. What a nilpotent repair does preserve, and what remains missing

Let M have finite projective dimension d>=1. Let alpha:M->M be nilpotent, choose a projective epimorphism p:P->M, and take the actual kernel

    0 -> K -> M direct-sum P --(alpha,p)-> M -> 0.

Then pd K=d. The usual projective-dimension inequality gives pd K<=d. Put E=Ext_A^d(M,A), which is nonzero by minimality of a finite projective resolution. The source long exact sequence gives

    Ext_A^d(K,A) = coker(alpha*:E->E).

The operator alpha* is nilpotent, so it is not onto the nonzero finite-dimensional E. Thus Ext_A^d(K,A) is nonzero and pd K=d.

The same proof works when the stable class of alpha is nilpotent: its sufficiently high power factors through projectives and consequently acts trivially on positive Ext.

This is a genuine finite-pd preservation statement. It does not show that K is indecomposable, that its stable endomorphism ring is smaller, or that a summand retaining projective dimension d has division stable endomorphism ring. Indeed dim K=dim P, so the construction supplies no module-length descent. Neither an endomorphism-dimension descent nor a different termination invariant has been established here. The unrestricted stable-brick unboundedness question remains unresolved by this bounded test.

There is a concrete countertest to strict stable-endomorphism-dimension descent under this very repair. Take B_n from Section 2 with n>=2, and let X have R at vertex 0 and zero at every other vertex. It is acyclic as a differential A_n-module with cycle S_0, so pd X=n. Its endomorphism ring is R. Moreover Hom_(B_n)(X,B_n)=0: any map into the only projective meeting vertex 0, namely P_0, is killed by compatibility with P_0's outgoing identity arrow. Thus End_st X=R too.

Let alpha be multiplication by epsilon, and take the projective cover p:P_0->X. The kernel of (alpha,p):X direct-sum P_0->X is the module

    K=(R --(-epsilon)-> R -> 0 -> ... -> 0).

It is indecomposable, since End K=R fiber-product_k R is local, and it has pd n by the preceding preservation result. A projective-factor endomorphism of K can involve only P_0: a map K->P_1 is zero because the identity arrow in P_1 from vertex 1 to vertex 2 forces its vertex-1 component to vanish, and the other projectives have disjoint support. The composites through P_0 span the single radical vector (epsilon,epsilon); the minus sign changes no such span. Hence

    End_st K = (R fiber-product_k R)/k(epsilon,epsilon)
             isomorphic to k[eta]/(eta^2).

Both X and K therefore have the same two-dimensional nondivision stable endomorphism ring and the same finite projective dimension n, while dim K=2 dim X. This refutes strict descent in either of these two quantities for the actual repair. It does not exclude a longer sequence of repairs or a different invariant; Section 4 already gives stable bricks of the same projective dimension elsewhere over B_n.

## 6. Deduplication and source scope

The HI catalog, its finite-pd exact-category warnings, and HI92 were checked before discovery. The Frobenius equality in Section 1 is the already checked theorem and direct proof in

    threads/homological-implications/notes/
    2026-09-09-185059-positive-syzygy-nilpotence-and-frobenius-transport.md,
    Sections 5-6.

Its primary source is Nakayama--Tsuzuku, On Frobenius Extensions I, Nagoya Math. J. 17 (1960), Theorems 8 and 9', with the exact page/derivative locators recorded there. No new Frobenius-transport claim is made.

The local catalog query combining finitistic dimension and bricks found Xu--Zhang, tau-tilting modules, depth and delooping level, arXiv:2606.11684v4. The actual source `references/items/arxiv/2606.11684v4/source/dell-0817.tex`, lines 298-355 and 590-640, concerns selected semibricks attached to support tau-tilting modules, relative grades/delooping levels, and additional finite-type assumptions. Those statements do not supply the unrestricted reduction asked for here. No claim from that paper is used in the proofs above.

Targeted primary-source searches for finitistic dimension together with stable bricks or division stable endomorphism rings supplied no applicable general reduction during this bounded check. This is a search report, not a claim that no such theorem exists. All new algebra calculations above are symbolic and over every field; no QPA census or numerical evidence is used.

## Canonical implications

Claim 132 records the distinction between ordinary and stable bricks for FDC, the exact first-positive-dimension detection and the failure of strict descent under the specified nilpotent repair. The general stable-brick unboundedness reduction and FDC remain open. The lead and Nakayama agent independently checked the complete proof, including both all-n families. No publication novelty is asserted.
