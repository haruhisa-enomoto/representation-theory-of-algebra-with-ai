# A coherent projective coresolution and one remaining injective

Date: 2026-12-04T22:55:27+09:00
Agent: Codex subagent engineered_asymmetry
Status: proved/agent

Let S be a split basic symmetric finite-dimensional algebra, and M an indecomposable nonprojective finite left S-module with Ext^i_S(M,M)=0 for every i>0. Set G=S⊕M and H=End_S(G) with ordinary composition. Modules of the form F(X)=Hom_S(G,X) are right H-modules. Let f denote the primitive label of M and put I=D Hom_S(M,G), the right H-injective at f. Write N_t=Ω_H^t I using minimal projective covers, including N₀=I.

There is a nonprojective indecomposable right H-module W of projective dimension one with an actual infinite minimal projective coresolution. For every finite family Y of finite right H-injective dimension, the algebra B=End_H(H⊕Y) again has such a module, precisely Hom_H(H⊕Y,W), but B has **both** regular injective dimensions infinite. This includes simultaneous marks with nonzero mutual extension groups. Thus marking finite-injective-dimension modules cannot finish a repair of the single infinite-pd right injective of H while this ray survives.

More precisely, take Y=N_a⊕N_(a+2)⊕⋯⊕N_(a+2r), where a,r≥0. Among the primitive right B-injectives only the one indexed by the final added mark has infinite projective dimension. All unchanged old rows have projective dimension zero, the original exceptional row has projective dimension a, and all r other new rows have projective dimension two. The right projective resolution of the final row has the explicit successive cycles specified below.

For a single N_t the unique infinite-pd right injective has moved from the original label to the new one. The right projective at the original label is the only one of infinite right injective dimension. The new right projective has right injective dimension exactly t. The given rational Tachikawa input supplies H of dimension 17,834 with nine simples; the mark N₀ produces an ordinary 20,304-dimensional algebra with ten simples and with the two infinite dimensions each witnessed by just one primitive row at different labels.

## The original row and its projective resolution

For X in add G let P_X=F(X) and I_X=D Hom_S(X,G). These are respectively the old projective and the injective with the same primitive label. If P is an S-projective then I_P≅F(P), naturally in P: symmetry gives D Hom_S(P,G)=Hom_S(G,P). Thus all right projectives and injectives at the S-labels are projective-injective. Denote their additive category by Q. The Nakayama functor ν_H on these particular projectives is naturally isomorphic to the identity, also on their morphisms.

Take a minimal S-projective resolution P_•→M. Its terms continue forever since S is selfinjective and M nonprojective. Applying Hom_S(−,G) gives an exact augmented complex in positive degrees because Ext_S^{>0}(M,G)=0. Its k-dual, under the natural symmetric identifications, is the projective resolution

    ⋯ → F(P₂) → F(P₁) → F(P₀) → I → 0.                      (1)

All its terms are in Q, and all interior differentials are radical. Indeed F is fully faithful on the S-projectives and preserves their indecomposable types. The resolution is minimal, since the radical interior differentials yield projective covers by exactness. It follows that I has infinite projective dimension. Applying Hom_H(−,H) to (1) gives Hom_S(P_•,G). Therefore Ext_H^{>0}(I,H)=0, and I*=Hom_H(I,H)=Hom_S(M,G) is a projective left H-module. The same two assertions hold for all the other right injectives, which are already projective.

Let L be the left simple at f. The regular left injective resolution has only injectives with socle among the old S-labels: on D I it is the dual of (1), and the other left projectives are already injective with old socles. Thus Ext^i_(left H)(L,H)=0 for every i≥0, including Hom. Let T_•→L be its minimal left projective resolution. The right-projective dual is an actual exact complex

    0 → T₀* → T₁* → T₂* → T₃* → ⋯ .                         (2)

It is minimal. All nonzero cycles past the start have finite projective dimension growing successively by one. In particular W=coker(T₀*→T₁*)=Tr L has projective dimension one. The transpose equivalence on finite stable modules makes W indecomposable modulo projectives. It has no projective summands: such a summand would split from T₁* with zero component of the preceding differential, and would give a redundant projective summand in the minimal presentation of L after dualizing. Consequently W is indecomposable as an ordinary module, and (2) gives its claimed coherent ray.

Every Q∈Q has finite right injective dimension zero. The finite right projective dimensions of the successive cycles in (2) are unbounded, so id(H_H)=∞. Indeed the last differential of any finite minimal projective resolution yields nonzero Ext into H in its last degree. The only candidate for an infinite-injective-dimension right projective is P_M; hence it has infinite right injective dimension.

## What arbitrary finite-injective-dimension marks preserve

Take any finite family Y₁,…,Y_h of finite right H-injective dimension, deleting repeated or projective marks as needed. Write U=H⊕⊕Y_i, B=End_H(U), and JX=Hom_H(U,X). All the following assertions use actual finite module resolutions.

First, every right H-module Y of finite injective dimension has Ext_H^{>0}(Y,H)=0 and Y* has finite left H-projective dimension. To see this, resolve Y by the injectives treated in (1) and shift successively in the source. Its dualized finite injective coresolution is exact and consists of projective left modules. Also Y admits a projective resolution using only Q. Indeed a finite coresolution by H-injectives in the derived category can be replaced by a bounded-above complex of modules in Q, since each injective has such a resolution by (1). This follows one short exact sequence at a time by taking cones of lifts between projective complexes. A minimal projective resolution is a direct summand degreewise of the resulting complex, after splitting off contractible projectives, so all its terms are in Q.

The functor J preserves (2) and sends all its cycles to their actual images under J. In fact for every finite-pd right module Z one has Ext_H^{>0}(Y_i,Z)=0 by resolving Z and using the preceding vanishing into H. This applies to each short exact sequence of cycles of (2). Applying J to all its terms therefore gives an exact complex of B-projectives. Its differentials remain radical because J on add U is the full Yoneda equivalence with the projectives over B.

The B-projective dual of this complex is termwise Hom_H(T_•*,U). On the old H-components this is the original resolution T_• of L. On each new Y_i-component it is exact. Indeed (2) is exact and Y_i has a finite injective coresolution, and applying Hom_H((2),−) to that finite coresolution computes the assertion termwise since the terms in (2) are projective. Hence the B-projective dual is a minimal projective resolution of the same omitted simple on the old f-label, now with zero new components. Its transpose is exactly JW, by preservation of the cycles. Thus JW is indecomposable of projective dimension one, has an infinite minimal projective coresolution, and id(B_B)=∞.

## Why these marks cannot repair all right injectives

In the right singularity category of H the following bound holds:

    Hom(I,I[−m])=0 for m≥2,
    Hom(Y,I[−m])=0 for m≥id_H Y+2 if id_H Y<∞.               (3)

For the first identity recall the ordinary description of singularity maps as the colimit of stable maps between successive syzygies. For t≥2, exactness of (1) and left exactness of F give N_t=F(Ω_S^t M). The functor F is fully faithful on all finite S-modules since G contains S. Concretely the S-summand reads off the old map, while composition with all maps S→G forces its values on Hom_S(G,X). By stable Serre duality over symmetric S,

    D stable Hom_S(M,Ω^m M) = Ext_S^{m−1}(M,M)=0    (m≥2).

As Ω is an autoequivalence of the stable S-category, for t≥2 every map Ω^t M→Ω^(t+m) M factors through an S-projective. It follows that all H-maps N_t→N_(t+m) factor through Q. These groups compute the colimit for Hom(I,I[−m]), proving the first assertion. The second follows by filtering a finite injective coresolution of Y of length d in the derived category. In the singularity category its terms, shifted by −s for 0≤s≤d, are sums of I[−s], since all other H-injectives are projective.

The identity of I is nonzero in the singularity category by (1), so every shift of I there is nonzero. Suppose all primitive right B-injectives had finite projective dimension. The B-injective at the old label P_M is JI: for every H-projective P the finite projective tensor–Hom identity gives D Hom_H(P,U)=J(ν_H P). Restricting any finite B-projective resolution of JI to the old idempotent of H gives an exact resolution of I by modules in add U. In the singularity category of H, let V be the extension-and-retract closure of all Y_i[s] for s≥0. The finite resolution puts I in V.

For any marked Y_i, take a minimal H-projective presentation Q₁→Q₀→Y_i, whose terms are in Q as just proved. Dualize the sequence obtained by applying Hom_H(−,U) and use the natural identity of ν_H on Q. This gives the exact sequence of right B-modules

    0 → J(Ω_H²Y_i) → JQ₁ → JQ₀ → D Hom_H(Y_i,U) → 0.        (4)

The last module is the new primitive B-injective, and the middle terms are projective. Its assumed finite projective dimension gives the same for J(Ω²Y_i). Restriction to H once again gives a finite add U-resolution. Thus Ω²Y_i=Y_i[−2] belongs to V in the singularity category. The definition gives V[1]⊂V. The generator Y_i[−1] is now in V by shifting Y_i[−2] by one, hence V is closed under [−1] as well. It contains I[−m] for every integer m≥0.

Take m greater than every id_H Y_i+1. By (3) we have Hom(Y_i[s],I[−m])=0 for every s≥0, so Hom(V,I[−m])=0 by extensions and retracts. This contradicts the identity of I[−m]. Therefore some primitive right B-injective still has infinite projective dimension. In particular arbitrary finite-injective-dimension marks cannot give a finite left regular dimension in this family. The proof allows nonzero mixed Ext among the marks and any number of added vertices.

## The right primitive rows for syzygy marks

Each N_t has infinite projective dimension and finite injective dimension t. The first assertion follows by truncating (1). The second follows from the injective coresolution

    0 → N_t → Q_(t−1) → ⋯ → Q₀ → I → 0,

with Q_j=F(P_j). The first kernel N₁ is not injective, since otherwise the nonsplit projective cover of I would split, and positive degrees then shift one at a time. The modules N_t are indecomposable and have no projective summands. For this, Ext_H^{>0}(N_t,H)=0 by shifting. Syzygy is fully faithful on stable maps between modules with this vanishing, by the projective-cover lifting sequence. Thus the stable endomorphism ring of N_t is that of I, which is local since I is an indecomposable nonprojective. A projective summand in the minimal kernel N_t cannot be injective, since it would split inside the preceding projective while contained in its radical. The only other projective P_M has infinite injective dimension, so cannot be a summand of N_t either. For t=0 the absence of projective summands is immediate. The distinct injective dimensions distinguish the marks.

For any s,m≥0 with m−s≥2, every H-map N_s→N_m factors through a projective. For s≥2 this was proved in (3). For s=0,1 use the faithfulness of the stable syzygy functor on these modules and shift both indices by two. To recall this faithfulness, if a lifted map of syzygies factors through a projective Q', extend its source component across the projective cover using Ext¹(N_s,Q')=0. Subtracting this factorization from the lift makes it descend to a map from N_s into the target projective cover. Thus the original map is stably zero. The same lifting argument in the other direction gives fullness used for stable endomorphisms.

Now take any finite nonempty set of these marks, with minimum a and maximum b. Because s≥a for each mark, for 1≤k≤a one has

    Ext¹_H(N_s,N_k)=Ext_H^{s+1}(I,N_k)=Ext_H^{s+1−k}(I,I)=0.

The last shift uses the injectives in the preceding coresolution and leaves positive degree. Therefore applying J to the displayed sequence for N_a is exact and gives a B-projective resolution of JI of length a, since JN_a is marked. It is minimal: all maps among its projective terms are radical, including the monomorphism of the nonprojective indecomposable N_a into the first Q. Hence the old exceptional B-injective JI has projective dimension exactly a (zero when a=0). All other old B-injectives are the projective-injectives JQ at the S-labels.

For the new injective at the largest mark N_b, equation (4) gives JN_(b+2) as its second syzygy. The two projective terms are from (1); their map is radical. For m≥b+2 the H-projective cover Q_m→N_m is a right add U-approximation, since all maps from the marks to N_m factor through projectives. Thus JQ_m→JN_m is the B-projective cover and its kernel is JN_(m+1). This proves that the new injective has a minimal infinite resolution with syzygies JN_(b+2+l) in degrees 2+l for l≥0. These objects are nonzero, and the interior differentials remain radical.

If N_(t+2) is itself marked then (4) instead gives projective dimension exactly two at the mark N_t. The second syzygy is the marked indecomposable nonzero JN_(t+2); its inclusion into JQ_(t+1) is radical, and the following Q-to-Q map is radical. This proves all the claimed primitive dimensions for the arithmetic progression of marks. It also shows why indefinitely continuing the repairs on this family could not be replaced by identifying two of its actual modules: their injective dimensions are distinct.

For a single mark N_t the exact minimal resolution of JI above is also an injective coresolution of JN_t of length t. Its intermediate JQ are injective, and JI is injective. If t>0 its last map cannot be a split epimorphism because JI has positive projective dimension t and the preceding term is projective. Thus the right injective dimension of the new projective is exactly t. All old projectives except JP_M are projective-injective. The ray (2) after J gives infinite right regular injective dimension, so JP_M is the unique right projective of infinite injective dimension in this single-mark algebra.

## The rational host

Use the symmetric trivial extension S of the recorded 7,708-dimensional rational algebra and the induced nonprojective self-orthogonal indecomposable M. The existing source gives dim S=15,416, dim M=1,196 and dim End_S(M)=26, with eight original simple types. Consequently dim H=17,834. The recorded endomorphism algebra uses the opposite convention; all computations here pertain to the specified ordinary End_S(G). [Rational symmetric donor and exact endomorphism dimensions](../../auslander-reiten-counterexample/notes/2026-10-10-085618-exact-algebra-and-module-dimensions.md).

For Y=I, both dim I and dim I* are dim Hom_S(M,S⊕M)=1,196+26=1,222 by symmetry of S. Also dim End_H(I)=dim End_S(M)=26 by injective duality at its primitive label. Thus

    dim End_H(H⊕I)=17,834+1,222+1,222+26=20,304.

The primitive dimensions follow from the resolutions above for every index in the family.
