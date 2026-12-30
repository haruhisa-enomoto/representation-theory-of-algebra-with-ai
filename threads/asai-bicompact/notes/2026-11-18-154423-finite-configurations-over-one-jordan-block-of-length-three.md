# Finite configurations over one Jordan block of length three

Date: 2026-11-18T15:44:23+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

**Theorem.** Over any field put L=k[t]/(t³) with its regular action. The configurations K⊆L⊗V stable under t, up to linear changes of the multiplicity space V, are sums from a single finite list with integral representatives. As a consequence the scalar test has every-field finite detection with arbitrary test multiplicities whenever, in the geometric basic action, the radical of the coefficient is uniserial of length three. The top is unrestricted. The dual condition also suffices.

## Matrices for a three-step flag

Write L⊗V=V+tV+t²V. For an invariant K its top projection, its middle projection after intersection with tV+t²V, and its pure bottom give a flag F₃⊆F₂⊆F₁⊆V. Choose V=U⊕B⊕C⊕D splitting this flag in the stated order, so F₃=U, F₂=U⊕B and F₁=U⊕B⊕C. Besides t²F₁, the middle generators of K take the form

    t(u+b)+t²(Xu+Yb),              X:U→D,     Y:B→D.

Subtract middle and bottom generators to put its top generators in the form

    u+t(Lu+Xu)+t²Hu,              L:U→C,     H:U→D.

Here L in a matrix formula denotes the indicated map. The D-part of the middle coefficient must be Xu by t-invariance, and all displayed choices give invariant subspaces. A direct-sum decomposition of these matrices, using compatible decompositions of the four spaces, is a scalar direct-sum decomposition of K.

For clarity consider a change of scalar frame preserving the flag,

        P  p  r  s
        0  G  u  v
        0  0  C₀ w
        0  0   0 D₀.

The transformed data satisfy

    X'P=D₀X,             Y'G=D₀Y−X'p,             L'P=C₀L+wX,
    H'P=D₀H−X'(rL+sX)−Y'(uL+vX).

These formulas follow by subtracting the lift of the U⊕B component of the changed top generator's t coefficient. In particular the adjustments p,w to normalize Y,L have no further effect on H when r,s,u,v=0.

## Two reductions by rank

Split U=Z⊕U₀ and D=Z⊕D₀' so that X is the identity on Z and zero elsewhere. Change p,w to make Y take values in D₀' and L vanish on Z. While keeping X fixed, the diagonal changes P,D₀ of the previous display can add arbitrary maps Z→U₀ on the input side of H and D₀'→Z on its output side. Any resulting components of Y in Z and of L on Z are removed again by p,w.

Write H in this splitting as H₁₁:Z→Z, H₁₀:U₀→Z, H₀₁:Z→D₀', H₀₀:U₀→D₀'. The arbitrary off-diagonal changes just described add a multiple d H₀₀ to H₁₀ and a multiple H₀₀ a to H₀₁ with independent d,a. They leave H₀₀ fixed, apart from its ordinary input and output basis changes. They may alter H₁₁ freely for this argument, as the term X'sX removes that entire block without affecting the other three.

Now split U₀=W⊕U₂ and D₀'=W⊕D₂ so that H₀₀ is the identity on W and zero elsewhere. The changes d,a leave only maps H₁₀:U₂→Z and H₀₁:Z→D₂. In the stabilizer of H₀₀ we may add a map W→U₂ on the U₀ side and a map D₂→W on the D₀' side. The first changes L|W by any map factoring through L|U₂. The second changes the W-component of Y by any map factoring through its D₂-component. These frame changes preserve X and H₀₀ and keep Y inside D₀' and L zero on Z. They may put a W-input back into H₁₀ or a W-output into H₀₁. Repeating the d,a changes removes precisely these components, preserving H₁₀ on U₂ and H₀₁ modulo W. Restoring the prescribed Y and L blocks by p,w and removing H₁₁ by s completes the reduction.

In particular choose C=C₁⊕C₂ with C₁=im(L|U₂), so that L maps W into C₂. Write B=B₁⊕B₂ with B₂ the kernel of the D₂-component of Y. Arrange Y(B₁)⊆D₂ and Y(B₂)⊆W. The remaining data are two ordinary path representations:

    B₂ → W → C₂,                      C₁ ← U₂ → Z → D₂ ← B₁.

The first uses the identification H₀₀ on W. The second uses the identification X on Z. Any changes of frame at W and Z are made simultaneously on their two occurrences in U and D. All changes at the other vertices are independent. Both quivers are paths of type A, so their representations over any field are sums of interval representations with zero or identity arrows. Applying this decomposition to the display splits all the original scalar data. The rank conditions on some displayed arrows only discard possible intervals. Unused complement vectors give vertex intervals. Reconstructing K on these finitely many intervals gives integral representatives in the original three-step flag. Full faithfulness of the path description is unnecessary for the finite list assertion.

## Extending by a semisimple top

Let R be the geometric basic action, E its coefficient and J its radical. Suppose J E has three one-dimensional uniserial layers. Choose a radical element acting nontrivially on both adjacent layers of J E, by avoiding two proper hyperplanes. Its action on J E has a single Jordan block of size three. Fix a Jordan basis there and spread it, the element, the radical and the relevant dimensions over one arithmetic localization.

For any invariant K⊆E⊗V the configuration K₀=K∩(J E⊗V) is a sum from the preceding list for this element, after a scalar change of frame alone. Each summand of that decomposition is invariant under the whole R action when K₀ is: projections to its source summands commute with the action on J E. For each entry of the finite list the condition of R-invariance is a fixed finite matrix system. By retaining one nonzero entry for each failed condition on the generic fibre, we keep exactly the relevant list across all remaining fibres. For each remaining entry (V_i,K_i), keep the dimensions of the idempotent parts of the socle of (E⊗V_i)/K_i by ordinary ranks of the radical actions.

For a sum K₀ of these entries, the quotient (E⊗V)/K₀ and its socle are the corresponding direct sums. All choices for K/K₀ are semisimple submodules in this socle disjoint from (J E⊗V)/K₀. Indeed JK⊆K₀, and conversely any such semisimple submodule lifts to an invariant K with the prescribed intersection. Independent subspaces at the vertex idempotents of the socle are parametrized by products of Grassmannians, and the disjointness is open. Together with arbitrary frames on V these give uniformly open covers of every desired Grassmannian, in every multiplicity on the one localization. The [arithmetic finite-detection argument and its dual form](2026-11-18-132533-invariant-subspaces-of-powers-of-every-four-dimensional-coefficient.md#extending-a-configuration-from-a-uniserial-radical-of-length-two) apply.

## Canonical implications

The uniserial radical criterion for unrestricted tests extends from length two to length three. The finite list concerns scalar frames on the multiplicity space, as required for adjoining the semisimple top.
