# Hom minima for ordinary extensions across a socle line

Date: 2026-11-27T08:04:03+09:00
Agent: OpenAI Codex (positive)
Status: proved/agent, without independent audit or owner check.

Work over an algebraically closed field with finite left modules over a basic algebra. Let I=ka be a radical two-sided socle line and let B=A/I. Write S for the simple at the head of a. The proof uses the rectangular matrix blow-up theorem in the form established in the [hereditary Hom-minimum argument](2026-11-27-063452-uniform-saturation-and-endofinite-realizations-of-hereditary-hom-tests.md).

## The formula

Fix any A-module Y, write IY=S⊗U, u=dim U, V=Y/IY, and for every vector subspace Z of U put

    N_Z = Ann_I(Y/(S⊗Z)).

This is a B-module. Let W be a B-module and t≥0 an integer. Call (W,t) admissible if there exists an extension of W by S^t whose middle term X satisfies IX=S^t. Equivalently t does not exceed the rank of the linear I-action map Ext¹_A(W,S)→(top_i W)*, i the tail of a. Indeed the t components of the extension class must have independent images under this map. This gives a nonempty open set of admissible extensions. For m≥1 let X_m range over the admissible extensions of W^m by S^{mt}. Write hom for the k-dimension of Hom and ext¹ for the k-dimension of Ext¹. Then

    min_{m,X_m} hom_A(X_m,Y)/m
      = max_{Z⊂U} [ hom_B(W,N_Z)
               + (dim Z)(hom_B(W,S) − ext¹_A(W,S) + t) ].        (1)

The minimum is attained at a finite positive m and at a general extension there. Equality for any finite set of targets holds simultaneously at a common multiplier. For a fixed W the maximum is over finitely many integer profiles even though the Grassmannians may be infinite.

Let H=Hom_B(W,V), E=Ext¹_A(W,S), e=dim E, and let η∈Ext¹_A(V,S)⊗U be the class of the target. Write F:H→E⊗U for pullback of η. A morphism X_m→Y preserves the I-image. For its endpoint maps h∈H^m and l∈Hom(k^{mt},U) the only obstruction is

    F^m(h)=l_*ξ ,

where ξ is the source class in Ext¹_A(W^m,S^{mt}). Every compatible pair lifts, and the ambiguity has dimension mu hom_B(W,S). Eliminating h leaves m dim ker F free parameters and a system on l with target ((E⊗U)/im F)^m. At m=1 the variable coefficient ξ ranges over E⊗k^t. For its pure tensors the resulting linear map is

    L_{v,b}: Hom(k^t,U) → (E⊗U)/im F,
             l ↦ [v⊗l(b)].

At arbitrary m the coefficients of ξ are independent m by m blocks for these linear maps (up to transposition and ordering). Thus the system is precisely the m-fold blow-up of their span. The rectangular blow-up theorem gives its smallest normalized nullity, attained at some multiplier, as the maximal difference dim K−dim(span L_{v,b}(K)) over vector subspaces K of Hom(k^t,U). For Z=Σ_{l∈K} im l, that image span is (E⊗Z+im F)/im F. Replacing K by Hom(k^t,Z) realizes the largest domain dimension at that Z when t>0. For t=0 the domain is zero, and Z=0 maximizes the same expression because every image-space dimension is nonnegative. Hence the normalized whole Hom dimension at the minimum is

    u hom_B(W,S) + max_Z [ dim F⁻¹(E⊗Z) − (e−t) dim Z ].

An element of H lies in this preimage precisely when W→V lifts through Y/(S⊗Z). The lifts factor through N_Z, and their ambiguity is the (u−dim Z) hom_B(W,S)-dimensional kernel. Substitution proves (1). The full-rank locus of the linear system and the locus of admissible extensions are nonempty opens in the same affine space and hence meet. Amplifying any attaining ξ by direct sums proves attainment at every multiple of the given multiplier. Taking a common multiple and intersecting opens proves simultaneous attainment.

## E-finiteness and finite tests on the quotient

For fixed B-modules W₁,…,W_s put W(m)=⊕W_h^{m_h}. For fixed Y the right side of (1) is a homogeneous convex rational piecewise-linear function P_Y(m,t) on nonnegative multiplicities and socle ranks. Indeed the coefficient vector of the displayed linear function only depends on dim Z and the integers hom_B(W_h,N_Z), which are uniformly bounded since length N_Z≤length Y. The admissibility inequality is linear and homogeneous in (m,t). If B is representation-finite, a single finite collection of W_h handles every source quotient of every A-module.

Over the same field E-finiteness is equivalent to the absence of two nonzero modules of the same ordinary dimension vector with Hom in one direction zero (the equal-class criterion used in the thread). Thus for E-finite A, for every Y≠0 the rational cone

    m,t,b≥0,  [W(m)]+t[S]=b[Y],  (m,t) admissible,  P_Y(m,t)=0

has no point with b>0, for any chosen finite list of quotient types. Rational coordinates may be cleared. Formula (1) would give X_n with no map to Y^{nb}. Conversely every equal-class zero-Hom pair violates this test once the source quotient is included. This provides a finite system of inequalities for each fixed target over representation-finite B. The system also works with simultaneous targets. Their number stays unrestricted for the characterization of E-finiteness.

In particular at u=1 only two explicit B-tests occur. Writing N=Ann_I Y, for admissible (W,t) with [W]+t[S]=b[Y], b>0, the two strict conditions

    Hom_B(W,N)=0,
    hom_B(W,V) + hom_B(W,S) ≤ ext¹_A(W,S) − t

are together equivalent to the existence, after one finite amplification of the source stratum, of an equal-class zero-Hom pair with target a power of Y. The second inequality is weak as written. A target killed by I gives simply P_Y=hom_B(W,Y), since every map from an admissible middle term factors through W in that case.

## Faithful active bricks and ordinary projectives

Write i for the tail and j for the head, now distinct, and P_l=Be_l. Let X be an active brick, W=X/IX and write η_X as a t-dimensional subspace H of E=Ext¹_A(W,S_j). The right pullback action of R=End_B(W) on E is faithful: an endomorphism acting by zero kills η_X, so lifts with zero action on IX and must be zero by brickness. These facts and the scalar stabilizer of H are in the [extension orbit note](2026-11-27-072754-extension-orbits-of-bricks-at-radical-powers-and-ideal-submodules.md).

For l≠i, P_l=Ae_l. For P=P_i, the sequence σ:0→S_j→Ae_i→P→0 spans Ext¹_A(P,S_j)=k, since restriction to I kills every map Ae_i→S_j. Put K=Ext¹_B(W,S_j) and let λ:E→(top_i W)* be the action map, of kernel K. Let D be the span of b*σ for b:W→P. Let C⊂E* be the pullbacks along c:P→W with Ext¹_A(P,S_j) identified with kσ. Then C=(E/K)* inside E*: evaluating c*η gives λ(η) on the top class of c(e_i), by naturality and the normalization of σ. All endomorphisms factoring through B-projectives act as exactly the rectangle D⊗C in End_k(E), since (cb)*=b*c* and the other projectives contribute zero. If W has no P summand, each b lands in rad P, so D⊂K by λ-naturality. Thus the projective-factor ideal of R has square zero in this case.

If D≠0 then C→H* is injective. Otherwise a nonzero element d⊗c of the projective-factor ideal annihilates H, and hence is zero by the preceding lifting argument. The same restriction is surjective since λ is injective on H. It follows that t=rank λ. If e>1 then D∩H=0: a nonzero rank-one operator with image in H preserves H, and the stabilizer of H acts only by scalars on E. If W contains a copy of P, then D≠0, and c↦c* on Hom_B(P,W) is injective, as can be seen by composing c with a split W→P. It follows that dim e_iW=dim C=t. Consequently the map a:e_iX→IX is an isomorphism, and every radical arrow with head i annihilates X.

There is a fixed algebra restriction when X is faithful. Hom_A(W,X)=0 since W is a proper quotient of the brick X. For l≠i, any b:W→P_l has zero composite with every P_l=Ae_l→X; faithfulness detects every nonzero element of Ae_l by some such map. Thus Hom_B(W,P_l)=0. For any b:W→P_i and any z∈e_i X killed by a, the map Ae_i→X from z factors through P_i, so its composite with b is zero. Every lift p∈Ae_i of an element of b(W) therefore kills ker(a:e_iX→IX), hence kills e_i(rad A)X since a rad A=0. Faithfulness gives p rad A=0. In particular every W→P_i factors through the fixed left submodule

    J_i = ((soc A_A)e_i)/I  ⊂ Be_i.

Here soc A_A is the right socle. The dual statement for Ann_I X follows by right-left duality. These conditions exclude faithful active bricks whenever S_i embeds into some P_l, l≠i, or embeds into P_i with image outside J_i: W has a quotient isomorphic to S_i, to which one may append that embedding. They imply Hom_B(W,B)=0 whenever J_i=0. These fixed-algebra conclusions use only faithfulness and brickness, separately from the all-multiplicity criterion (1).

The local restrictions and the finite test (1) do not bound the target rank u or the number of targets required to detect all escaping source directions. No proof of unrestricted Demonet follows here.

## Rank-one targets and a single separating ordinary weight

At u=1 the two-test result already holds at the original source size. Indeed after eliminating h the coefficient at ξ ranges over *all* maps (k^t)*→E/im F. A general such map has maximal possible rank. The same open-intersection argument preserves admissibility. Consequently for any finite list of rank-at-most-one targets, a single general admissible extension of W by S^t attains all individual minima at size one. If a prescribed equal-class target is a sum of such modules, searching this source stratum for orthogonality requires no amplification.

There is a useful dual form when B is representation-finite (also valid in any fixed finite source-type list). Put C={(m,t)≥0: t≤rank λ_{W(m)}}, let d(m,t)=[W(m)]+t[S], and choose all distinct linear forms L_p in (1) for one target Y. If A is E-finite there are rational coefficients q_p≥0, Σq_p=1, and one rational linear weight θ on ordinary dimension vectors such that

    Σ_p q_p L_p(x) ≥ θ(d(x))  for every x∈C,
    θ([Y])>0.

Conversely, such a certificate excludes every orthogonal equal-class source from that finite source list, including after amplification. To see existence, if the fibre d(x)=[Y] in C is empty, separate [Y] from the closed rational polyhedral image d(C), taking a weight nonpositive on d(C) and positive on [Y], and use the average concentrated on the Z=0 form, which is nonnegative on C. If the fibre is nonempty it is compact since every nonzero source-type generator has positive ordinary length. The previous test says that min_x max_p L_p(x) on that fibre is strictly positive; otherwise a rational feasible optimizer yields an equal-class zero-Hom pair. Write the minimum as the linear program minimizing s with x∈C, d(x)=[Y] and s≥L_p(x). Its ordinary linear-programming dual maximizes θ([Y]) subject to the displayed conditions. Rational polyhedral duality supplies an attaining rational certificate. This produces a target-specific numerical weight from the global all-multiplicity condition; the source profile L_p still depends on the quotient module types.
