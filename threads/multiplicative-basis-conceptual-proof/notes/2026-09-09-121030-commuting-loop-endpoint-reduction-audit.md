Date: 2026-09-09T12:10:30+09:00
Agent: Codex, independent subagent extension_criterion_audit

# Audit of the commuting-loop endpoint reduction

**PASS.** The candidate exhausts the possible Hom-separated detector orientations for every p,q≥m≥1. The local-ring Ext identifications and their actual endpoint actions are correct. Every detector has the asserted common diagonal socle annihilator when p,q>m. For the full triangular ring, the projective-injective argument gives a common bridge socle annihilator and proves that the ring is never minimal representation-infinite. No repair is required.

I checked `2026-09-09-121030-commuting-loop-endpoint-reduction.md` directly. The positive comparison was matched to the endpoint definitions in `2026-09-09-121030-commuting-loop-extension-detector.md`; its detector-existence proof is not being re-audited here. No classification, computation, or universal-detection assertion is used.

## 1. Presentation and the Hom cases

The corner rings are R_p and R_q, and the bridge is L_m with its two actions given by multiplication by t. Thus the presentation gives a finite-dimensional algebra of dimension p+q+m. The common R_N description, for N=max(p,q), is correct: the commuting relation makes f R_N-linear, the corner relations give t^pX=t^qY=0, and the remaining bridge relation is f t^m=0.

Every nonzero finite R_N-module has a quotient and a submodule isomorphic to the unique simple k. Therefore any two such modules admit a nonzero homomorphism, by composing a simple quotient with a simple inclusion.

Suppose U=(X→Y,f) and V=(X'→Y',g) both have full support. If f is not surjective, a nonzero map coker f→Y' produces a morphism with zero source component. If g is not injective, a nonzero map X→ker g produces a morphism with zero target component. These are R_N-linear maps and satisfy the arrow equation. In the remaining case choose nonzero h:Y→X'; then (hf,gh) is a morphism and is nonzero because f is onto and g is injective. Consequently two full-support modules cannot have Hom_A(U,V)=0.

The cases with exactly one pure endpoint are also as stated:

- For U=(L_i,0), Hom_A(U,V)=Hom_RN(L_i,ker g), which vanishes exactly when g is injective.
- For V=(0,L_j), Hom_A(U,V)=Hom_RN(coker f,L_j), which vanishes exactly when f is surjective.
- A full-support U maps nontrivially to any source-pure V, since the source map is unrestricted by the zero target component of V.
- A sink-pure U maps nontrivially to a full-support V, since the target map is unrestricted by the zero source component of U.
- Pure modules on the same vertex have nonzero Hom.

These alternatives include all cases, because a nonzero two-vertex module is either pure or has full support.

## 2. Both endpoints pure

If U is source-pure and V is sink-pure, resolve V by projectives supported at the sink. Every Hom from those projectives to U is zero. Thus Ext_A^1(V,U)=0 in this orientation.

For the other orientation write U=(0,L_i), V=(L_j,0), with i≤q and j≤p. The projective cover of V has source R_p, target L_m, and quotient arrow R_p→L_m. Its kernel has source t^jR_p, target L_m, and arrow image t^jL_m. The description includes j=p, when the source kernel is zero.

A map from this kernel to U is exactly an R_N-map from L_m to L_i that kills t^jL_m. No nonzero map from the projective itself to U exists, because its arrow is onto. Therefore the projective-cover sequence gives

Ext_A^1(V,U)≅Hom_RN(L_m/t^jL_m,L_i).

Put ell=min(j,m). The Hom space is identified with the submodule ann_(L_i)(t^ell), by evaluating at 1. This has dimension d=min(i,j,m) and is a single nilpotent Jordan module of length d under multiplication by t.

The left radical action is multiplication by t on the value in L_i. A lift of the right endpoint's multiplication by t acts by t on the projective and its kernel, giving precomposition by t. For an R_N-linear map these two operations agree. Thus the entire endpoint bimodule is uniserial, including all boundary values of i,j,m. It cannot be a detector.

This proves that a detector must have exactly one pure endpoint, in one of the two surviving orientations.

## 3. Ext formulas and the strict endpoint bounds

For form (i), evaluation at vertex 1 is exact and carries the primitive A-projectives to R_p and zero, respectively. It therefore carries a projective A-resolution of V to a projective R_p-resolution of X. The natural identity

Hom_A(M,(L_i,0))=Hom_Rp(M_1,L_i)

identifies the resulting Hom complexes. Hence Ext_A^1(V,(L_i,0))≅Ext_Rp^1(X,L_i), naturally in both arguments. The right action of End_A(V) is its restriction to the source X, and the left action is End_Rp(L_i). It is not permissible to enlarge the right acting algebra to all of End_Rp(X) without a separate argument.

The coefficient-of-t^(p−1) pairing on R_p is associative and nondegenerate over every field. It identifies the regular module with its k-dual, proving self-injectivity. Therefore i=p makes the displayed Ext group zero. A detector of form (i) must satisfy i<p.

For form (ii), an R_q-projective resolution of L_j, inflated at the sink, is an A-projective resolution of (0,L_j), because e_2A=(0,R_q). Applying Hom_A(−,U) is the same as applying Hom_Rq(−,Y). Thus

Ext_A^1((0,L_j),U)≅Ext_Rq^1(L_j,Y).

The left endpoint action is the restriction of End_A(U) to Y, and the right endpoint action is End_Rq(L_j). For j=q the first argument is projective, so the Ext group vanishes. Thus j<q is necessary.

These are natural Hom-complex identifications, so their endpoint actions follow at the same time as the vector-space formulas. They require no assertion that the restrictions from full-module endomorphisms are surjective onto the endomorphism rings of X or Y.

## 4. Diagonal socle annihilators

In form (i), injectivity of the arrow g and g t^m=0 imply t^mX=0. If p>m, then p−1≥m, so a^(p−1) kills the source of V. It also kills U=L_i because i<p. Since this element acts only at vertex 1, both endpoints are annihilated by I_1=k a^(p−1).

The line I_1 is a nonzero two-sided socle ideal: multiplication by the source loop gives a^p=0; multiplication by the outgoing bridge gives a^(p−1)b=0 because p−1≥m; all other possible radical products vanish by the vertex conditions. These checks concern both left and right radical actions.

In form (ii), surjectivity of f and R_N-linearity imply t^mY=0 from f t^m=0. If q>m, the line I_2=k c^(q−1) therefore kills U and also kills V=(0,L_j), since j<q. It is nonzero and is a two-sided socle ideal. In particular the incoming-arrow product is

b c^(q−1)=a^(q−1)b=0,

while multiplication by c gives c^q=0; the other products vanish by their vertices.

Thus, when p,q>m, each detector has both endpoints in one of the two specified proper quotient module categories. If A is additionally minimal representation-infinite, both quotients are representation-finite. The reduction to their finite lists is therefore valid, provided the extension space and its endpoint actions are still computed over A. Being quotient modules does not identify Ext_A with Ext over either quotient.

The comparison at the end of this section is correct. The pair in `2026-09-09-121030-commuting-loop-extension-detector.md`, lines 24–35, has U=(L_2,0) and an injective map V with source L_3⊕L_1. For A(4,4,3), it is of form (i) and both sources are killed by a³, as also recorded there at lines 107–120. This checks the claimed orientation and annihilator, independently of any representation-type conclusion about the quotient.

## 5. The full triangular ring

For p=q=m=n, the bridge is R_n and the algebra is T_2(R_n). The right projective e_1A is P=(R_n→R_n,id).

The right injective D(Ae_2) has vertex spaces D(e_1Ae_2)=D R_n and D(e_2Ae_2)=D R_n. Its arrow is the dual of the natural bridge identification, hence the identity after identifying the two copies. The associative symmetric pairing on R_n identifies both dual components with R_n and respects the loop actions. Therefore D(Ae_2)≅P, proving injectivity as well as projectivity.

The socle of P has zero source component, since its arrow is injective and any socle element must be killed by the bridge. Its target component is ann_Rn(t)=k t^(n−1). Thus its socle is the single simple module represented by

I=k a^(n−1)b⊆e_1A.

This socle is essential: every nonzero submodule of a finite-length module contains a simple submodule, and P has only this one simple submodule. The displayed line is also a nonzero two-sided socle ideal of A, by multiplying with a on the left and c on the right. For n=1 it is simply kb, and the same statements hold.

Let M be indecomposable with MI≠0. Choose m∈Me_1 with m a^(n−1)b≠0. The map e_1A→M determined by e_1↦m is nonzero on the simple socle of P, so its kernel has zero intersection with that socle. Essentiality forces the kernel to be zero. Since P is injective, the inclusion splits. Indecomposability of M therefore gives M≅P.

Conversely PI≠0, so P is not an inflated A/I-module. Every other indecomposable is annihilated by I. Inflation preserves indecomposability and isomorphism classes, so the indecomposable isomorphism classes of A are exactly those of A/I together with the single additional class P.

Projectivity and injectivity give Ext_A^1(P,−)=Ext_A^1(−,P)=0, so P cannot be an endpoint of a detector. Consequently every detector of T_2(R_n) has both endpoints annihilated by I.

The one-class difference also proves that A is representation-infinite if and only if the proper quotient A/I is representation-infinite. If A is infinite, this quotient violates minimality; if A is finite, it is not minimal representation-infinite by definition. Thus the full triangular ring is never minimal representation-infinite, for every n≥1, without a classification of which n give finite or infinite type.

## Scope and disposition

The endpoint orientation theorem applies for all p,q≥m≥1. The common-annihilator statement has been proved for p,q>m and for p=q=m. In the boundary range p=m<q, the diagonal argument still handles form (ii) alone; in q=m<p it handles form (i) alone. The candidate correctly does not claim complete coverage of those boundary ranges or of general distributive minimal representation-infinite algebras.

None of the necessary forms asserts existence of a detector for every parameter choice, and none asserts that every module of the displayed form has nonuniserial Ext. All arguments remain valid in characteristic two: nilpotent-module calculations, the associative pairing, and the injective splitting require no division by two.

No mathematical or scope repair is required. A durable version should link the exact positive-pair construction when mentioning it. Only this scratch report was created; no candidate, canonical file, manuscript, or data/ output was changed or produced.
