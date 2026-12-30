# Full off-diagonal matrix spaces split the scalar witness problem

Date: 2026-11-18T15:50:10+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let R⊆End_k(E) contain Hom_k(E/L,B) acting by quotient and inclusion, where 0≠B⊆L⊊E are R-submodules. Write A_S=(k,S) for a multiplicity-one configuration. Given finite cross-orthogonal scalar tests M=(V_M,P), N=(V_N,Q), say A_S is on the incoming side if it receives a nonzero map from M, and on the outgoing side if it maps nontrivially to N. The scalar maps are linear maps on multiplicity spaces acting as the identity on E. In the absence of finite witnesses each A_S lies on precisely one side, since a composite of two nonzero maps through the source line is nonzero.

**Theorem.** If A_B is on the incoming side, all witnesses are supported inside L⊗V and the original witness questions in finite and arbitrary dimension are equivalent to a scalar test on L. If A_L is on the outgoing side, all witnesses contain B⊗V and the two questions are equivalent to a scalar test on E/B. Thus a failure minimal in coefficient length or in dimension of its faithful action algebra has A_B on the outgoing side and A_L on the incoming side for every nonzero rectangle of this form.

When B=L, finite detection for all scalar tests on E is equivalent to finite detection for all scalar tests on each of B and E/B. This is an every-field equivalence. The two diagonal actions can be correlated, and the two smaller coefficients need no arithmetic openness hypotheses. Repeated full off-diagonal cuts can be removed successively, in particular in ordinal sums of thin incidence coefficients.

## The two witness equations

For an invariant K⊆E⊗V let F be the multiplicity support of its projection in (E/L)⊗V, the span in V of all contractions of that projection. The full space of rectangular operators gives B⊗F⊆K: take each contraction and each vector of B as an elementary operator. Also K⊆L⊗V+E⊗F. These inclusions hold in infinite dimension.

If A_B receives an incoming map then a witness cannot contain B⊗v for any v≠0. Otherwise composing through that v gives a nonzero incoming scalar map. Hence F=0 and K⊆L⊗V. For the restricted test divide V_M by the support of the projection of P in (E/L)⊗V_M, and use the image of P on the resulting space, now in a power of L. Keep V_N with kernel subspace Q∩(L⊗V_N). Maps from M to K must factor through that quotient; maps out of K see just that intersection. Conversely a witness of the restricted test gives one on E by inclusion. A scalar cross map in the restricted test would give a nonzero original cross map by precomposing its source map with the quotient.

If A_L maps nontrivially to N, any nonzero functional on V killing F gives a nonzero map from K to A_L and then to N. Hence F=V and B⊗V⊆K. Put ̄E=E/B and use (V_M,̄P) as the incoming test, with ̄P the image of P in ̄E⊗V_M. Set V_N^B={v:B⊗v⊆Q} and use as outgoing subspace the projection of Q∩(E⊗V_N^B) in ̄E⊗V_N^B. A map out of K lands in V_N^B on multiplicities. Above this space Q contains B⊗V_N^B, so the projected test is exact. Every witness on the quotient gives one on E by taking its full inverse image. A cross map would give an original cross map by the same full-inverse-image observation. The faithful images on both smaller coefficients are quotients of R/Hom(E/L,B). This proves the strict size reductions.

## The converse for a complete cut

For B=L, the line cut places A_B on one of the two sides unless there is already a finite witness. Hence detection on the two smaller coefficients suffices on E. For the reverse implication suppose one smaller coefficient has an infinite-only witness test. Its two source multiplicities are positive, since a test with a zero source on either end already has finite detection by [the scalar criterion](2026-11-18-122746-two-orthogonal-submodules-of-tensor-powers-test-full-asai.md#two-scalar-map-tests).

For a failure on B view the two subspaces as subspaces in powers of E and adjoin A_B to the incoming test. No full B⊗v can lie in the outgoing test, since every nonzero functional on the initial incoming multiplicity followed by this line would give a cross map on B. The enlarged tests are therefore cross-orthogonal. The existing infinite witness on B also contains no such full line, for the same incoming-vanishing reason. It remains a witness on E. Any finite witness after the enlargement is inside B⊗V by the first part and would have witnessed the smaller test.

For a failure on E/B lift both subspaces by full inverse image to E and append A_B to the outgoing test. The multiplicity support of the incoming projected subspace is the entire incoming multiplicity space: a nonzero annihilating functional followed by any nonzero vector of the outgoing multiplicity would give a cross map. The new outgoing test consequently admits no cross map. The infinite witness on the quotient has full multiplicity support by its outgoing vanishing. Its lift gives a witness on E, including for the extra outgoing test. Every finite witness has B⊗V inside it, by the second part, and projects to a finite witness for the original test on E/B. This proves equivalence over k. Geometric cuts give the corresponding sufficient condition over the original field by the [geometric scalar descent](2026-11-18-122746-two-orthogonal-submodules-of-tensor-powers-test-full-asai.md).

## Canonical implications

In the full off-diagonal case the coefficient splits for finite detection without replacing the smaller scalar problems by ordinary problems on triangular algebras. For a general rectangle the two required line placements in a smallest failure give a test before performing the Kronecker reduction.
