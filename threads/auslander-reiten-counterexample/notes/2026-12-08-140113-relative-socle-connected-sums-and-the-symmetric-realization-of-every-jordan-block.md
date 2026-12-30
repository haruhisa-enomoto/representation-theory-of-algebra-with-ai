# Which symmetric homological quotients have the same nonunital kernel?

Date: 2026-12-08T14:01:13+09:00
Agent: OpenAI Codex, symmetric strict-point assignment.
Status: proved/agent, without independent or owner review.

Work over a field k. Fix a finite symmetric algebra C with a stratifying ideal I, quotient H=C/I, and Ann_C I=L_C⊂I. Write τ_C for its trace. The trace identifies DH with L_C via d_C:DH→C, where τ_C(d_C(f)c)=f(c mod I). The normalized all-field symmetric example C=T(A) has H=k[δ]/δ². The [outer multiplier theorem](2026-12-08-134049-the-outer-multiplier-algebra-and-the-hochschild-obstruction-of-a-symmetric-quotient.md) identifies H canonically with the outer multiplier algebra of I.

## Gluing along H

Let B be ANY finite symmetric algebra with a surjection π:B→H and such that L_B=Ann_B K lies in K=ker π. Set d_B:DH≅L_B by its trace pairing. Then

    P=C×_H B,
    E=P / {(d_C(f),−d_B(f)): f∈DH},             Q=B/L_B.

Here E is symmetric, the literal embedding i↦[(i,0)] of I into E is stratifying, and the second projection induces E/I≅Q. We have dim E=dim C+dim B−2 dim H=dim C+dim Q−dim H. Its regular quotient has stable endomorphism algebra H and the shared stable dg algebra H⋉DH[1] determined by I.

Indeed in C×B with the sum trace, the displayed antidiagonal is precisely P^⊥: pairing against (c,b) evaluates f on q_C(c)−π(b), and dimensions agree. It lies inside P. It is an ideal of P by the bimodule identification with DH. Thus the quotient trace is symmetric and nondegenerate. A pair in the kernel to Q can be written uniquely as [(i,0)], since its B component belongs to L_B. If I=CeC, the three bimodules Ee, eE and eEe are the old ones (any necessary pair representing a left/right factor has B component zero after multiplying by e), so stratification is exactly that in C. The annihilator of I in E consists of classes [(0,b)] for b∈K: a representative annihilating I has first component in L_C, and the antidiagonal absorbs that component. This identifies Ann_E I with K and its map to Q with the native K→B/L_B. Thus H=Q/(K/L_B), as asserted. Enhanced formality follows from the fixed nonunital I and the zero differential model for C.

Importantly every Q-module Y,Z satisfies

    Hom_E(Y,Z)=Hom_B(Y,Z)=Hom_Q(Y,Z),
    stable Hom_E(Y,Z) = stable Hom_B(Y,Z),      Ext_E^{>0}(Y,Z)=Ext_Q^{>0}(Y,Z).

The stable degree-zero identification is composition-preserving and the identity modulo the same ideal. Indeed maps through the regular module E are sums of Y→Ann_E I=K→Q→Z, with the last map arbitrary; maps through B use Ann_B(L_B)=K by symmetric double annihilation, with exactly the same map K→Q. The positive Ext comparison is homologicality. It is this combination that turns simple finite symmetric companion algebras into entire families of self-orthogonal modules in the sources.

## Recovering the symmetric companion

Suppose E' is another finite symmetric algebra containing the same nonunital I as a stratifying ideal, Q=E'/I. Initially suppose its trace τ_E' agrees with τ_C on I. Then the construction above recovers E' from a symmetric B of dimension dim Q+dim H.

Indeed left and right multiplication give surjections E'→Mult(I) and C→Mult(I) from the multiplier proof. Form

    W=E'×_{Mult(I)} C,            B=W/ΔI.

In E'×C with trace τ_E'−τ_C one has W=(ΔI)^⊥. Equal multiplications give equal trace pairings with I, and conversely lift the first factor's multiplier to an element c' of C. Equality of trace pairings implies τ_C((c'−c)I)=0, hence c'−c∈Ann_C I. The diagonal ΔI is an ideal of W and contained in W. Therefore B is symmetric. The map B→Q from the first factor is onto with kernel consisting of classes [(0,l)], l∈L_C. Composing with Q→H=OutMult(I) gives π:B→H. Its kernel is isomorphic to J'=Ann_E' I via j↦[(j,0)]: after removing a diagonal I, a pair with trivial outer action has its second component in L_C, and [(0,l)]=[(−l,0)]. The kernel of B→Q annihilates J' and has dimension dim H. Symmetry gives precisely that dimension for Ann_B J', so B→Q kills exactly L_B=Ann_B(ker π), lying within ker π. The trace identifies d_B(f)=[(0,−d_C(f))].

Conversely send a∈E' to [(c,[(a,c)])] in the relative connected sum of C and this B, choosing c with its same multiplier. Changing c by l=d_C(f) changes the pair by (d_C(f),−d_B(f)), hence nothing after passage to the sum. The formula is a unital homomorphism. If its image is zero then c=d_C(f) and [(a,c)]=−d_B(f)=[(0,c)], whence a=0. Dimensions agree. It preserves the traces and the fixed embedding of I.

If H is generated as an algebra by one element, the initial agreement of traces can always be arranged while keeping τ_E' fixed. Indeed choose a lift t∈C of its generator and put ℓ=τ_E'|I. Every commutator in C is a sum of commutators from [I,I] and [p(t),I] because polynomials in t commute. The first have zero ℓ, and commutators [p(t),i] have zero ℓ by lifting the multiplier of p(t) to E'. Any linear extension of ℓ to C is therefore a trace. The induced pairing on C against I has annihilator L_C: compare each multiplication to a lift in E', where E'/Ann_E' I→DI is perfect. On L_C and C/I the pairing is perfect because L_C=Ann_I I=I∩Ann_E' I pairs perfectly in E' against its outer multiplier quotient H, and the two actions on I agree. The extended trace on C is nondegenerate.

In particular for the all-field fixed kernel I with outer multiplier algebra H=k[δ]/δ² there is an iff for Q without any splitting assumption on Q→H. It has a symmetric stratifying realization with kernel isomorphic to I exactly when it is B/Ann_B(ker π) for a symmetric B admitting such a π:B→H with Ann_B(ker π)⊂ker π. No regular witness of dimension less than two occurs for this I. Such a target can yield a strict point precisely when it has a one-dimensional positive-self-orthogonal module which stays nonprojective over B, by the stable comparison.

## The split case as a criterion on Q alone

Let Q→H have an algebra section, so Q=H⊕K with K an ideal. For any symmetric realization with the fixed abstract I having the given outer map Q→H, form C'=q^{-1}(H), where H means the chosen section. The restricted trace is symmetric by the earlier pullback argument: C' orthogonal to I lies in Ann I, its image in Q is in H∩K=0, and the resulting element of Ann_I I=DH is detected by H. Hence E=C'⊥-orthogonally-split as C'⊕U, where U=(C')^⊥. The latter lies in Ann_E I and maps isomorphically to K in Q, by the orthogonality against C' of no nonzero element of Ann_I I and dimension comparison. Transport its trace pairing to a nondegenerate symmetric bilinear form β on K. For a∈Q and x,y∈K it satisfies

    β(ax,y)=β(x,ya),              β(xa,y)=β(x,ay).

Indeed compute the trace upstairs; the possible C' component of a product is orthogonal to both U representatives. These identities include associative invariance on K itself.

Conversely these two identities, symmetry and nondegeneracy of β suffice, starting with ANY minimal symmetric C→H as in the beginning. With h=c mod I, h'=d mod I, write

    ω(x,y)∈DH,       ω(x,y)(a)=β(ax,y)  for a∈H,
    (c,x)(d,y) = (cd+d_C(ω(x,y)), h y + x h' + xy)

on C⊕K. The quotient is Q by (c,x)↦(h,x). Associativity can be checked by the number of inputs from K. For one input the H-actions are a bimodule. For two, the identities ω(hx,y)=hω(x,y), ω(x,yh)=ω(x,y)h, ω(xh,y)=ω(x,hy) follow from β-invariance and the dual bimodule actions (h f)(a)=f(ah), (f h)(a)=f(ha). For three, ω(xy,z)=ω(x,yz) by the K-invariance, and every correction d_C(ω) annihilates K. The trace τ_C extended by zero on K gives the orthogonal nondegenerate pairing τ_C⊕β and is symmetric. The old e-corner is unchanged, so its kernel is stratifying. In the necessary construction this same formula follows because mixed products in C'×U lie in U by trace invariance and pairing a product from U with C' determines the correction d_C(ω). Thus β is exactly the target test for a unital split Q→H. Equivalently K carries a symmetric Q-bimodule isomorphism K≅DK. This test can be assessed directly in finite-dimensional linear algebra over the original field.

For an input source G and any right module N over a symmetric algebra G, put T=G⊕N, Q=End_G(T), and K=maps through projectives. Then K always has such an invariant metric. Write V=T⊗_G Hom_G(T,G) with evaluation ∂:V→Q, whose image is K. The symmetrizing trace gives the perfect Q×V pairing ⟨d,t⊗p⟩=τ_G(p(dt)). It satisfies ⟨∂v,w⟩=⟨∂w,v⟩ by the cyclic trace on products of two rank-one maps. Consequently β(∂v,∂w)=⟨∂v,w⟩ is well defined, symmetric and nondegenerate. The evaluation and pairing are Q-bimodule maps, yielding both invariances. Thus any such gendo-symmetric Q with a splitting of its map to a marked H≅stable End_G(N) is a target, without requiring self-orthogonality of N over G.

## Explicit all-field targets

1. For n≥2, take B=k[t]/t^{n+2}, π its quotient modulo t², with τ_B the coefficient of t^{n+1}. Its K=(t²) and L_B=(t^n), so Q=k[t]/t^n. The resulting regular nilpotent Jordan block of length n is a nonprojective indecomposable self-orthogonal module over the symmetric E, with ordinary end ring k[t]/t^n and stable end dual numbers. For the whole uniserial class Y_l=Q/(t^l) (1≤l≤n), all stable degrees zero are read in the symmetric B. In particular End_st,E(Y_l)=k[t]/t^min(l,n+2−l), because a map factoring through B sends 1 to a multiple of t^{n+2−l}. The usual two-periodic resolution over Q, with alternating t^l and t^{n−l}, gives a nonzero Ext²_Q(Y_l,Y_l) for l<n: in the Hom complex the even group contains the identity modulo the image of t^{n−l}. Thus precisely Y_n among them is self-orthogonal. The simple's flat rank-one deformations over commutative local Artin algebras are exactly local maps k[t]/(t^n)→S: the kernel I=I² is sent into the nilpotent maximal ideal, hence to zero. The elementary section criterion does not apply when n>2 because every lift of δ in Q has square with nonzero t² coefficient.

2. Set H=k[δ]/δ² and take K=k^{r−1} with zero multiplication and scalar H-actions (r≥1), β any nondegenerate symmetric form, e.g. the identity matrix in every characteristic. Then Q=k⊕k^r with radical square zero. Every radical rank is realized over every k, including even r, in dimension dim C+r−1. Its regular indecomposable has stable end dual and dimension r+1. This differs from a construction realizing odd radical rank while retaining every ordinary map stably. For r>1 this also gives a pair of distinguished mutually nonisomorphic witnesses, its projective cover and injective hull. The injective is positive-self-orthogonal, and over the companion B associative Frobenius duality identifies the stable end of DQ with the opposite of that of Q (apply B-duality to the opposite/right statement). Both are thus nonprojective with stable end dual, though their ordinary dimensions coincide. In this commutative Q their tops/socles have exchanged multiplicities. The simple Yoneda algebra is the free associative algebra on r degree-one generators by the reduced bar.

3. A ten-dimensional gendo-symmetric target, for example, is End_{k[x]/x^4}(k[x]/x^4⊕k[x]/x²); here the second end ring is k[x]/x² and all its finite-projective-factor endomorphisms vanish, so the outer quotient has the given section (a diagonal lift must also act nilpotently on the first summand; take δ↦diag(0,x)). This yields a two-vertex target with two loops as well as the inclusion and projection of the length-two module. Relation pi=0 and ip=x², together with commutation of x through p and i. Its distinguished nonprojective quotient-regular summand at the length-two vertex has dimension four. The same-ideal argument makes any quotient-projective summand at the other vertex E-projective.

4. For any augmented R with m=ker ε take V=R×_k k[h]/h² and B=T(V), the ordinary trivial extension. The functional h satisfies r h=h r=ε(r)h. There is a surjection B→H given by (r+ah,φ)↦ε(r)+φ(h)δ. For the standard trace of T(V), L_B is spanned by (h,0) and (0,ε_V); both belong to the kernel. Thus B/L_B=R⋉D(m⊕kh). In particular all ordinary projective-factor relations in the two-vertex Kronecker target of the earlier augmentation-filtration family can be computed in a symmetric algebra of dimension 2 dim R+2.

In fact example 4 reproduces the original source T(A×_k R) itself when C=T(A), with A its normalized ordinary seed carrying a central augmentation socle h_A. In T(A)×_H T(V) the algebra-coordinate condition is ε_A(a)=ε_V(v) and the dual-coordinate condition is φ(h_A)=ψ(h). The antidiagonal identifies h_A with h and identifies the two scalar covectors. Hence the quotient of the algebra coordinates is W=(A×_k V)/k(h_A,−h)≅A×_k R via (a,r+bh)↦(a+bh_A,r). The space of dual coordinates is exactly DW: the sum pairing (φ,ψ)(a,v)=φ(a)+ψ(v) identifies (A×_k V)^* with (DA⊕DV)/k(ε_A,−ε_V), and vanishing on (h_A,−h) is precisely the displayed equality. The two cross actions are the ordinary contragredient operations, and dual products vanish. Thus the relative connected sum is T(W) with its standard trace and its original homological quotient. The stable Hom computation over the companion B of dimension 2 dim R+2 therefore applies to the original T(A×_k R), including the older Kronecker family.
