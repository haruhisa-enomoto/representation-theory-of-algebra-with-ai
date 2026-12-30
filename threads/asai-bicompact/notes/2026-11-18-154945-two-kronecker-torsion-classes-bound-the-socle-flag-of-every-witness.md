# Two Kronecker torsion classes bound the socle flag of every witness

Date: 2026-11-18T15:49:45+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let R act faithfully on E. Take a nonzero square-zero element p spanning a two-sided ideal, with p=ιπ for π:E→H and ι:H→E as in [the socle reduction](2026-11-18-154641-removing-a-socle-direction-of-arbitrary-rank-by-a-kronecker-source.md). Put B=ιH, L=ker π and R'=R/kp. Write S=(U,V) for a normalized module over the r-arrow Kronecker quiver, where r=dim H and U⊆H⊗V is its joint arrow image. A map between normalized modules is determined by its map on V. Write S₁=(k,0) for the source simple, whose Hom into an arbitrary Kronecker module detects the kernel of the joint arrows.

Fix finite scalar tests M=(V_M,P), N=(V_N,Q) with zero cross Hom. Suppose there is no nonzero finite witness. Four finite Kronecker modules specified below give nested functorially finite torsion classes T_b⊆T_t. Every choice of intermediate flag on *every* witness, of arbitrary dimension, belongs to the directed unions of finite modules in

    W = T_t ∩ F_b,       F_b = T_b^⊥.

There are reduced incoming and outgoing tests whose source modules both belong to W. If W=0 there is no nonzero witness of any dimension. If geometrically W=add D for a single brick D, the two resulting witness questions are precisely a *scalar test* on the R'-module G(D), where G is the connecting functor of the socle reduction. The new finite tests are cross-orthogonal. This reduction in action-algebra dimension holds for every r. In particular in a geometric scalar failure of smallest action-algebra dimension, for every eligible p this interval contains at least two indecomposable types. In rank one both normalized projective types must occur.

## Two restrictions with the same middle space

The bottom and top configurations attached to S are

    K_b(S)=(ι⊗1)U,         K_t(S)=(π⊗1)⁻¹U          inside E⊗V.

Both are R-invariant because R acts by characters on H at the two ends. For a witness (V,K) one may use any U with (π⊗1)K⊆U⊆(ι⊗1)⁻¹K. Then K_b(S)⊆K⊆K_t(S). In both inclusions the map on V is the identity.

On bottom configurations the two Hom tests are the ordinary Kronecker tests M_b,N_b. Form ̄V_M by dividing V_M by the multiplicity support of the projection of P in (E/B)⊗V_M. Here the support is the span of the contractions by functionals on E/B. The image ̄P of P in E⊗̄V_M lies in B⊗̄V_M. Set

    M_b=((ι⊗1)⁻¹̄P, ̄V_M),          N_b=((ι⊗1)⁻¹Q,V_N).

A scalar map from M into a bottom configuration must kill the discarded multiplicity support, and the remaining condition is exactly the Kronecker map equation. A scalar map from a bottom configuration to N must carry U into the indicated bottom space of N. Moreover every Kronecker map M_b→N_b composes with the quotient of V_M to give a scalar map M→N and is zero.

On top configurations the modules are M_t,N_t. Put V_N⁰={v:L⊗v⊆Q}, and define

    M_t=((π⊗1)P,V_M),        N_t=((π⊗1)(Q∩(E⊗V_N⁰)),V_N⁰).

Incoming compatibility requires just preservation of the projected P. An outgoing map must have image in V_N⁰ on multiplicities. Above that space Q contains L⊗V_N⁰, so its projection gives the remaining equation. Again a Kronecker map M_t→N_t would give a scalar cross map and hence vanishes.

For ε=b,t append S₁ to M_ε. There is still zero cross Hom by normalization of N_ε. Any finite common orthogonal is normalized, and its bottom or top configuration respectively would be a finite scalar witness. Thus the two Kronecker tests each generate a bicompact pair (T_ε,F_ε), and both pairs are functorially finite by hereditary Asai. There is an ordinary inclusion N_t→N_b, because applying p to Q shows that its projected space in H⊗V_N⁰ is carried by ι into Q. Hence T_b={}^{perp}N_b⊆{}^{perp}N_t=T_t. [Finite common orthogonals and torsion pairs](../CLAIMS.md#27-a-torsion-pair-is-functorially-finite-iff-no-module-of-any-dimension-is-orthogonal-to-both-classes) and [hereditary Asai over every field](2026-11-12-030533-hereditary-asai-over-every-field-by-common-presentations.md)

For a witness and any of its intermediate flags S, a nonzero map M_b→S would give an incoming map into K through K_b(S). A nonzero map S→N_t would give an outgoing map from K by restricting a map on K_t(S). Its source-space map stays nonzero. Thus Hom(M_b⊕S₁,S)=Hom(S,N_t)=0. The second vanishing makes S a directed union of finite T_t-submodules by functorial finiteness of the upper pair. Indeed Hom(S,N_t)=0 implies Hom(S,F_t)=0 by the cogenerator filtration, and the union assertion is the [big torsion-pair argument](2026-11-11-145955-infinite-dimensional-common-orthogonals-detect-functorial-finiteness.md#2-the-criterion). Every finite submodule of S belongs to F_b by the first vanishing. This proves the asserted location with no dimension bound on the witness.

## Replacing the two test modules inside the interval

On the original tests in the triangular construction the upstream spaces are M_t and N_b. Write ̃P⊆G(M_t) and ̃Q⊆G(N_b) for their attachment kernels. For the torsion radicals t_b,t_t put

    M₀=M_t/t_b(M_t),       N₀=t_t(N_b).

Both belong to W: M_t is in T_t, N_b is in F_b, and the two halves have quotient and submodule closure respectively. Put P₀=G(q)(̃P) and Q₀=G(j)⁻¹(̃Q), where q:M_t→M₀ is the quotient and j:N₀→N_b the inclusion. For S a directed union of finite W-submodules, every map M_t→S factors uniquely through M₀. This follows from Hom(T_b,S)=0, using finite presentation of the finite torsion modules and the directed union. Every map S→N_b has image in N₀ by restriction to those finite T_t-submodules. For an attachment kernel K'⊆G(S) these two factorizations identify the original map tests exactly with the ones using P₀,Q₀. Conversely any such S and K' with both vanishings recover a scalar witness by the inverse-image construction, since S is normalized. Every compatible map from the new incoming to the new outgoing test gives a compatible map from the old one by q and j. The latter is zero and the new map is zero as q is epic and j monic.

If W has just one indecomposable D, the image of an endomorphism of D lies in W by quotient closure of T_t and submodule closure of F_b. Every nonzero such image must be D by dimension, so D is a brick. Work now with End(D)=k, as over the algebraic closure. All directed unions of objects in add D are D⊗V' for vector spaces V'. A directed system of sums of D is obtained by applying D⊗− to its diagram of multiplicity spaces, and tensor commutes with direct limits. In particular M₀ and N₀ are powers of D. Their maps into or out of D⊗V' are precisely the scalar maps on multiplicity spaces, also for infinite V'. The functor G takes these objects to G(D)⊗V' and these maps to identity on G(D) tensored with the scalar map. Thus P₀,Q₀ give finite cross-orthogonal scalar tests over R', with the two claimed equivalences. Any nonzero D in W has positive V at the second vertex. For a geometric failure one works over the algebraic closure, uses the faithful image of R' on G(D), and descends a resulting finite witness by finite restriction. This image has dimension at most dim R−1. In rank one the joint injective representations of the arrow split into copies of (0,k) and (k,k,id); either alone is a brick. The minimal-dimension assertion follows.

## Canonical implications

The socle reduction can return directly to a scalar test of strictly smaller action-algebra dimension, with no arithmetic openness hypothesis, whenever the source interval has a single brick type. A minimal failing coefficient therefore requires a larger interval for every socle direction.
