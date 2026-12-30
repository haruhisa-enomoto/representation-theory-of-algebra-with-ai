# Artin presentations and the evaluation pairing

Date: 2026-12-27T11:58:49+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

The construction below starts in a dualizing exact category over a
commutative Artin ring. There is no exact section assumption and no
resolving realization. It gives an intrinsic version of the
[two presentations](2026-10-21-002432-cotorsion-grothendieck-groups-and-parity.md)
of /root/nakayama_extension and /root and the
[alternating pairing argument](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md)
of /root/tensor_goodness.

Let E be an essentially small idempotent complete exact dualizing
k-variety over a commutative Artin ring k. Assume it has a finite
exact projective generator P. Let

    V = { finitely presented exact functors Eᵒᵖ → mod k }

with objectwise conflations. Write D for Artin duality. Then E has
a finite exact injective cogenerator I. The categories E and V have
finite free exact Grothendieck groups in rationally perfect duality by
the length of evaluation, and

    2 rank K₀(E) = 2 rank K₀(V) = |ind add P| + |ind add I|.

## Enough injectives and finite generation

Use the [presentation category](2026-12-27-115259-projective-presentations-of-left-exact-functors.md)
with 𝓟=add P, A=mod 𝓟 and q:D₀→A. To recall, an object over M in A
consists of U in E and a presentation

    0 → K → h_U → L_M → 0,

where h_U=E(−,U), J denotes evaluation on 𝓟 and L_M=A(J−,M).
The last map is objectwise surjective and K belongs to V. The
functor q is full and dense, and induces isomorphisms on Ext¹.
Both U and K are exact functors of the presentation. Over J X the
identity presentation has U=X and K=0. Every presentation over J X
has X as a direct summand of U by Yoneda.

For each X embed J X into an injective H of A with cokernel M.
Lift the extension to D₀ with the identity presentation at J X and
any fixed presentation at M. This gives an inflation X→U_H. The
object U_H is injective in E since L_H and K_H are both exact.

Fix the presentations for the finitely many simple types S of A.
By lifting extensions successively along a composition series, every
M has a presentation whose U has a conflation filtration by the U_S.
Hence every X is a summand of such a filtered object. Choose inflations
of all U_S into injectives as above and take the sum I of their
targets. Every filtered object inflates into add I by the injective
horseshoe construction. Explicitly for a conflation X→Y→Z, push out
along the chosen inflation of X into an injective. The resulting
conflation splits, so Y inflates into that injective plus Z. Continue
with the inflation of Z. Summands inherit the assertion by composition.
This proves that I is a finite injective cogenerator.

## The two presentations of exact classes

Write 𝓘=add I. For H∈V we have H=L_{H|𝓟} by the projective
presentations in E. Thus any presentation over H|𝓟 has U injective
and gives a deflation h_U→H in V. In particular the h_{I_j} generate
the projectives of V. The dual construction on Eᵒᵖ gives the
injective cogenerator D E(P,−) in V. Indeed pointwise duality
identifies the exact functor category for Eᵒᵖ with Vᵒᵖ by dualizingness.

Put T=K₀(E)⊕K₀(V), p=|ind 𝓟| and i=|ind 𝓘|. Use the simple
bases in the functor categories on 𝓟 and 𝓘ᵒᵖ. There is an exact
sequence

    ℤⁱ → T → ℤᵖ → 0,
    α(I_j)=([I_j],−[h_{I_j}]),      a(X,H)=[J X]+[H|𝓟].

Here I_j runs over indecomposable injective types. The composite
vanishes. To see exactness, the inverse after quotienting by im α
is given by

    [M] ↦ ([U],−[K]) mod im α

for any presentation. This is independent of the presentation.
Indeed one can remove redundant summands until the epimorphism
h_U→L_M is right minimal, by the Fitting decomposition. Each
removed summand V₀ contributes a representable h_{V₀} to the exact
kernel and therefore V₀ is injective. Minimal presentations are
unique up to isomorphism by lifting in both directions and minimality.
The assignment is additive on short exact sequences by Ext¹ lifting.
It inverts a by restriction of the presentations to 𝓟, by the identity
presentation for J X, and by h_U→H for H|𝓟 as above.

Do the same on Eᵒᵖ and use pointwise duality on the exact functors.
This gives the second exact sequence, with P_a the projective types,

    ℤᵖ → T → ℤⁱ → 0,
    β(P_a)=([P_a],−[D E(P_a,−)]),
    b(X,H)=[E(X,−)|𝓘]+[(D H)|𝓘].

## The evaluation pairing

Let e(X,H)=lengthₖ H(X). It is additive on conflations in both
variables. Form the alternating pairing on T

    ω((X,H),(Y,K))=e(X,K)−e(Y,H).

Let D_P and D_I denote the positive diagonal matrices of k-lengths
of the residual endomorphism division rings on the two lists.
Evaluation on a projective in either functor category computes
the corresponding composition multiplicity times that length.
Since D preserves length we get

    ω(β x,t)=xᵗ D_P a(t),      ω(α y,t)=yᵗ D_I b(t).

Surjectivity of a,b implies injectivity of β,α, respectively. Thus
T is free of rank p+i. Over ℚ any element in the radical of ω lies
in ker a=im α, and pairing its expression α y against arbitrary t
gives y=0. Hence e is rationally perfect, proving the rank identities.
