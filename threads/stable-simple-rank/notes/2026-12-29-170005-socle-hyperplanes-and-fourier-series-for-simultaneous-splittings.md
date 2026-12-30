# Socle hyperplanes and Fourier series for simultaneous splittings

Date: 2026-12-29T17:00:05+09:00
Agent: Codex /root/sections
Status: proved/agent. No independent audit or owner check.

Use the normalized simultaneous splitting setup of [Claims 106–108](../CLAIMS.md).

Use split basic symmetric A,B without simple projectives. Assume normalized inverse biadjoint stable-Morita functors F:B→A, G:A→B with compatible projective traces τ on both sides vanishing on distinguished primitive idempotents. Thus the partial contractions are transpose to applying the functors under the traces, and τ_{GX}(G a)=τ_X(a) for projective X, likewise for F. Write C_A,C_B for the Cartan matrices, F_P,G_P for the induced maps of projective multiplicity columns, n,m for the numbers of primitive idempotents. Use finite-dimensional left modules throughout.

## Choosing hyperplanes

Consider the category of triples U=(X,Y,u:GX→Y) with X,Y projective, and ordinary commuting squares. A triple is admissible if

    τ_X(a)=τ_Y(b)    whenever    u G a=b u.                     (1)

For α,β central socle elements with coordinates τ(e_iα), τ(f_jβ), respectively, count lifts to simultaneous splittings at parameter (1+α,1+β), i.e. maps v:Y→GX satisfying

    u v=1+β,           ∂_A(v u)=1+α.                            (2)

A lift exists exactly when U is admissible and every indecomposable summand after base extension to an algebraic closure, of multiplicities (p,q), satisfies

    α·p=β·q.                                                     (3)

Proof. By projective trace duality the transpose of (a,b)↦u G a−b u is v↦(∂_A(vu),−uv). Thus (2) says precisely that the functional τ_X((1+α)a)−τ_Y((1+β)b) vanishes on End U. Base extension does not affect this vanishing or ordinary admissibility. The socle terms are traces on the vertex tops, so vanish on the radical of End U. Both the ordinary and socle terms are cyclic. If their sum vanishes then ordinary trace kills the radical and factors through a linear combination of matrix traces on the split semisimple quotient. For the idempotents onto indecomposable summands ordinary trace is zero by the chosen primitive normalization, while socle trace gives (3). This proves the criterion.

In particular any admissible U has u split epic and adjoint σ:X→FY split monic. This follows from (2) at zero socle parameter and both adjunctions. The corresponding projective complements T=ker u and V=coker σ have multiplicities

    t=G_P p−q,           w=F_P q−p.

For rational strictly positive columns r_A,r_B the line α=G_Pᵗ r_B+z r_A, β=r_B+z F_Pᵗ r_A has hyperplanes occurring at r_B·t=z r_A·w. In characteristic zero, assuming Q=ker ε_A is faithful, there are no nonzero triples with t=w=0. Consequently there are no projective-component lifts for negative rational z other than the zero object. At z=0 precisely the pure triples with u invertible occur, giving exactly n indecomposables. At infinity use α=r_A, β=F_Pᵗ r_A. Precisely the triples with σ invertible occur, giving exactly m indecomposables. Indeed both pure forms satisfy (1) by normalization and in the pure forms all direct summands have the required vanishing. There are no other hyperplanes than the indicated nonnegative rational values on this line. At finite positive z the projective-component extension in [Claim 108](../CLAIMS.md) gives examples, with t and w determined by its labels.

## A zero-parameter reflection of the admissible triples

Reflecting at B identifies an admissible triple with (T,X,h:FT→X), where h is adjoint to the inclusion i:T→GX. The criterion becomes

    τ_T(c)=0     whenever    a h=h F c.                           (4)

Indeed a preserves the original kernel exactly when the displayed relation holds for some c, and τ_X(a)=τ_{GX}(G a)=τ_Y(b)+τ_T(c) in that case. Conversely (4) implies i split monic, by testing all c with i c=0 and using projective trace duality, and the inverse triple is obtained by taking coker i. These are inverse equivalences for the ordinary commuting morphisms.

At this stage the A-parameter is zero. Removing the direct summands with T=0, the remaining objects are classified up to isomorphism by T and an arbitrary submodule K⊂FT such that

    τ_T(c)=0    for every c∈End_B T with (F c)K⊂K.                  (5)

Use the kernel K of h, and take X to be the injective envelope of M=FT/K. Additional copies of A-projectives in X split off. Every c preserving K extends on the injective envelope, so (5) is equivalent to (4). The kernel of the surjection from the commuting endomorphisms to the c stabilizing K lies in the radical because an endomorphism zero on an essential submodule acts nilpotently. Isomorphisms of the submodule data extend to the injective hulls and induce isomorphisms there.

There is also a description by maps g:X'→FT with X' the projective cover of K, and g the cover onto K followed by the inclusion. Exactly the same condition (5) is equivalent to τ_T vanishing on all endomorphisms of g. In this orientation the adjoint GX'→T is split epic, by the dual argument. Again the endomorphism residue fields and decomposability are preserved, using the superfluous kernel of the projective cover. Reflecting again at B therefore gives the reversed admissible triple (Y',X',u':FY'→X'), for Y'=ker(GX'→T) and u' adjoint to its inclusion. This gives a bijection on isoclasses of admissible triples in the two orientations with no T=0 summands, preserving T and decomposition, including residue fields. Dualizing gives the corresponding bijection preserving V.

To state the rank change let M=M₀⊕W with W projective and M₀ projective-free. Then

    p+p'−F_P t = top ΣM₀ + top ΩM₀ − top M₀.                      (6)

Indeed FT is the sum of the cover of M and extra projectives, K the sum of ΩM and those extra projectives. The hull of M₀ covers ΣM₀ and X' covers K. Thus the zero-parameter reflection has an explicit error depending on the nonprojective labels.

Finally (5) is equivalent to the existence of c'∈End_A(FT) such that

    im c'⊂K⊂ker c',  ∂_B(c')=1_T,                            (7)

and such that its induced map FT/K→K factors through a projective. Indeed use the injective envelope X in the proof, and apply the transpose under projective traces to (a,c)↦a h−h F c. This gives a map r:X→FT with h r=0 and ∂_B(r h)=1_T, so c'=r h has the required properties. Conversely if the induced map factors through a projective then the map to that projective extends along M↪X by injectivity, giving r as required. The factorization condition matters: the orthogonal complement of all c' with im c'⊂K⊂ker c' in End_A(FT) is the sum of maps killing K and maps with image in K. This sum need not be the full stabilizer of K. The formula follows by taking the orthogonal complement of an intersection, using that the maps killing K and those with image in K are each other's orthogonal complements by cyclicity, trace duality and dimension.

## Finite-field series

Let k be finite of size l, ψ a nontrivial additive character, and p,q the fixed multiplicities for X,Y. Write g=dim End_A X+dim End_B Y and d=dim Hom_B(GX,Y). Count all pairs (u,v) satisfying (2) on fixed X,Y, with count N_{p,q}. Then

    Σ_{p,q} l^{g−d} N_{p,q} x^p y^q / (|Aut X| |Aut Y|)
       = ∏_U ∏_{j≥0} (1−l^{−j d_U} x^{p_U} y^{q_U})^{−1},         (8)

where U ranges over isoclasses of indecomposable admissible triples satisfying (3) on their geometric summands, and d_U is the residue degree of End U. In fact, over a given such u the v-fiber has size l^{d−g+dim End U} by the transpose calculation. After orbit counting this gives the reciprocal unit density of End U. For any finite endomorphism algebra this density is the product over the indecomposable types of ∏_{i=1}^r (1−l^{−i d_U}) where r is the multiplicity of that type, by reduction modulo the radical. The Euler product follows by the usual geometric expansion or the recursion obtained by replacing the monomial by l^{−d_U} times itself.

A related series uses nilpotents in End_A X and End_B Y:

    H(x,y)=Σ_{p,q} x^p y^q / (|Aut X| |Aut Y|)
                  · Σ_{a,b nilpotent} ψ(τ_X(a)−τ_Y(b)) l^{D(a,b)},
    D(a,b)=dim { u:GX→Y | u G a=b u }.

Then

    H(x,y)= ∏_{U admissible indec} ∏_{j≥1}
                    (1−l^{−j d_U} x^{p_U} y^{q_U})^{−1}.             (9)

Indeed for fixed u the nilpotent pairs are the nilpotent elements of End U. Each fiber over the residue matrices is a coset of the radical. The phase sums vanish unless (1) holds on that radical, hence everywhere by the split-base change and idempotent argument above. The nilpotent density in a matrix algebra of size r over a field of size h is h^{−r}. For a short proof let f(r)=∏_{i=1}^r(1−h^{−i}) and N_r the number of nilpotents. The Fitting decomposition on all matrices gives 1/f(r)=Σ_{i=0}^r N_i/|GL_i|, by first choosing the ordered complementary stable subspaces and then arbitrary nilpotent and invertible matrices. Subtracting the formula at r−1 proves the density. Thus the same Euler product now starts at j=1. Socle parameters could have been added to the phases without changing any nilpotent terms.

For fixed p the coefficient in H is a polynomial in y because all admissible u are epic. It satisfies

    [x^p] H(x,y)= 1/|Aut X| · Σ_{a nilpotent}
                Σ_{T⊂GX} y^{G_P p−[T]} ψ(τ_T((G a)|_T)),            (10)

where T runs over the G a-invariant projective direct summands. To see this sum first over b nilpotent in the defining expression, fixing u and a. If u is not epic one may add to b arbitrary maps supported from top Y to soc Y killing im u. These preserve nilpotence since soc Y⊂rad Y. By the top of im u being proper, the variation in trace is surjective, so these terms cancel. Otherwise b is forced and exists exactly when the kernel is G a-invariant. The choices of the quotient identification cancel |Aut Y|. Additivity on the split kernel sequence gives the asserted phase. The other orientation gives a dual formula by injectivity and using the adjoint to u.

The pure A and B factors in (8),(9) are elementary, but deleting all other contributions simultaneously while retaining a balance between the two endpoints remains open.

## Two Fourier presentations by reduced diagrams

Use the notation and assumptions of the preceding projective calculation. Consider

    D=(X,Y,i:Y→GX),           h:FY→X   the adjoint of i,

where the ordinary modules X,Y are arbitrary, diminishing the restrictions on their stable labels. Require i split monic with projective cokernel T and h split epic with projective kernel V. Use commuting squares. The stable isomorphism condition is automatic for either map once its projective complement and splitting are imposed. In particular T,V are both projective if either is and both maps have the indicated ranks. Endomorphisms of D induce endomorphisms of T,V. Write g:GX→T for the quotient with adjoint z:X→FT, j:V→FY for the kernel inclusion with adjoint n:GV→Y.

There is a natural exact sequence

    0→V→QX→FT→0,

since h is the composition FY→FGX→X and the kernel QX of the latter projection surjects onto FT. Dually 0→T→PY→GV→0. The first sequence gives a sign identity

    τ_T(c)=−τ_V(d)

on the induced endomorphisms. Indeed the action on QX has trace zero since Q is external and the traces vanish on primitive idempotents, and F preserves projective traces. Call D admissible if this common signed value vanishes for every endomorphism. For projective X,Y this is precisely the original condition since τ_T(c)=τ_X(a)−τ_Y(b) for maps a,b on X,Y.

## Unrestricted maps

Admissible D are equivalent to triples

    (X,T,z:X→FT),    T projective,

such that τ_T(c)=0 whenever z a=(F c) z. Indeed g:GX→T is split epic by testing maps c annihilating g and using duality of traces. Its kernel Y therefore has inclusion i a stable isomorphism. The adjoint h is surjective. To prove this take any f:X→P' to a projective killing h. Then G f kills i, so G f=r g for some r:T→G P'. For arbitrary k:P'→X, the endomorphism a=k f induces c=g (G k) r on T. The condition gives

    0=τ_T(c)=τ_{G P'}(r g G k)=τ_{P'}(f k),

so f=0 by nondegeneracy against the projective P'. Projectives cogenerate, proving the epimorphism. Now h is also a stable isomorphism by the adjoint equivalence, so its kernel V is projective and the sequence splits. These constructions preserve all commuting morphisms and are inverse up to natural isomorphism. Dually we may use (Y,V,n:GV→Y) with V projective and trace-zero condition at V. All k-linear claims apply over any field where the assumed normalization holds.

The subcategory with z monic is equivalently the submodule category K⊂FT of the preceding projective calculation. In particular the projective-component admissible triples, in the original orientation, without any pure A summands are in decomposition-preserving bijection with these admissible D with z monic, preserving residue fields and T. In the other orientation projective-component admissible triples without any pure B summands are given by the analogous n epic test, interchanging the roles as necessary.

Write t,v for the multiplicity vectors of T,V and D_Q,D_P for the exterior multiplicity matrices of Q,P. Then

    v=D_Q c_A(X)−F_P t,               t=D_P c_B(Y)−G_P v.

Here c denotes ordinary composition multiplicities. Reflecting a z-monic admissible D by replacing X↪FT by FT↠X'=FT/X gives the reversed orientation with that quotient epic, with T fixed, via the dual description just proved. Thus the v coordinates change without an extra term:

    v+v'=(F_P G_P−3) F_P t.

Indeed D_Q C_A=F_P G_P−1, where C_A is the Cartan matrix. The dual reflection preserving V has the other formula. Again the endomorphism rings agree, since they both identify with the stabilizer in End T of the same submodule.

## Finite-field comparison

Suppose the ground field has size l. Assume P,Q faithful so the t,v grading is locally finite by the two rank formulas. Use rank monomials r^t s^v and a nontrivial additive character ψ. Form

    S(r,s)=Σ_D r^t s^v / |Aut D| · Σ_{d nilpotent in End D} ψ(τ_T(d_T)).

Then by the same argument as (9) of the preceding projective calculation there is an Euler product over admissible indecomposable D with factors ∏_{j≥1}(1−l^{−j d_D}r^t s^v)^{−1}, d_D the residue degree. There is an unrestricted Fourier presentation

    S(r,s)=Σ_{X,T} r^t s^{D_Q c_A(X)−F_P t} / (|Aut X||Aut T|)
               · Σ_{a,c nilpotent} ψ(τ_T(c)) l^{dim Hom((X,a),(FT,F c))}.

The sum uses arbitrary A-modules X and B-projectives T. Hom means intertwining morphisms over A. This follows by expanding as a sum over all z:X→FT and grouping by orbits. The phase cancels except on admissible triples, just as above. In particular negative exponents give zero. The dual formula uses arbitrary Y, projective V and maps (GV,Gd)→(Y,b), with phase ψ(−τ_V(d)). Without a prior finiteness convention for the exponents in a reordering, use coefficientwise summation.

For the restriction S_{z mono} the corresponding formula is

    Σ_T r^t / |Aut T| Σ_{c nilpotent} ψ(τ_T(c))
                      Σ_{K⊂FT, F c(K)⊂K} s^{D_Q c_A(K)−F_P t}.

The action on K is now forced by c. Thus it is a polynomial in s for fixed t, and admits the exact reflection relation above at fixed t. The dual formulas for S_{n epic} are obtained in the same way.

## Endpoint extensions

Here a(L) denotes the diagram (L,GL,1) and b(N) the diagram (FN,N,η_B). For every reduced D the kernel L of z gives a unique largest subobject of the form a(L), and N=coker n gives a unique largest quotient b(N). Indeed a map a(L')→D corresponds to a map L'→X killed by z by adjunction, and dually for b(N'). The quotient by a(L) is reduced: Y contains GL, so the quotient has the same T, and the new V is the quotient of V by QL. That summand splits since QL is injective. The new z is monic. Likewise the kernel of D→b(N) is reduced with n epic.

For fixed reduced D₀ with z monic the extensions by a(L),

    0→a(L)→D→D₀→0,

are exactly the ordinary A-extensions of X₀ by L. Indeed take the A-extension X with quotient π and form g=g₀ Gπ. It is epic with unchanged T. Taking its kernel gives precisely Y with the prescribed extension. The corresponding h is epic by the diagram and has projective kernel an extension of V₀ by QL. Conversely every such extension must have this g. The same construction works on all morphisms of extensions. The maximal a-subobject of D is the prescribed one by the z-monic condition. There is a dual description using B-extensions for the n-epic orientation.

Consequently S admits the alternative formula

    Σ_{D₀:z mono} r^{t₀} s^{v₀} / |Aut D₀|
        · Σ_{d₀ nilpotent} ψ(τ_{T₀}((d₀)_{T₀}))
            · Σ_L s^{D_Q c_A(L)} / |Aut L|
                · Σ_{a nilpotent} l^{dim Ext¹_A(X₀,L)^{d₀,a}}.

The superscript denotes the subspace of extension classes whose pullback by the X₀-component of d₀ equals their pushforward by a. Indeed each endomorphism of the extension preserves its maximal subobject. It is nilpotent precisely when both induced ones are. Existence with given d₀,a is the indicated pullback/pushout criterion, and the space of lifts is a torsor under Hom_A(X₀,L), canceled by the automorphisms inducing identities at the ends. The formula follows by the groupoid count. The dual gives the same S via the n-epic diagrams with Ext¹_B(N,Y₀). In these formulas one keeps every D₀ of the indicated shape, without requiring admissibility, because the extra factor may obstruct the previous character cancellation.

The innermost series factors off the pure A-projective series

    ∏_{i=1}^n ∏_{j≥1} (1−l^{−j} s^{D_Q C_A e_i})^{−1},

since Ext¹ depends only on the stable L and its stable endomorphism. To verify this, for L=L₀⊕P_A^p with projective-free L₀, the map End L→stableEnd L₀ × ∏ M_{p_i}(k) is surjective with nilpotent kernel inside the radical. The kernel is nilpotent since the map retains the entire semisimple quotient. Thus summing nilpotent endomorphisms over any fixed nilpotent stable endomorphism and dividing by |Aut L| gives the product of the analogous quantity for L₀ and ∏_i l^{-p_i}/∏_{j=1}^{p_i}(1−l^{-j}). This proves the factorization. The other presentation has the analogous m factors. Specialization of those separate pure factors at unit monomials converges, but no exchange of the remaining summations at that specialization has been established.
