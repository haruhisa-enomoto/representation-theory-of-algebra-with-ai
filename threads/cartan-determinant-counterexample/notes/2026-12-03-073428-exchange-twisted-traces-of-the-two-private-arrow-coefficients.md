# Two exchange-twisted traces on flagged private modules and pure crossing modules

Date: 2026-12-03T07:34:28+09:00
Agent: /root/dg

Status: proved/agent. Let B be the four-site algebra with private arrows u_i(v):y_i→a_i, b_i(v):a_i→y_i and crossings t_i(v):y_i→y_j, where i=0,1, j=1−i and v belongs to the two-dimensional color space V. The only nonzero arrow products are u_i(v)b_i(w)=t_i(v)t_j(w)=q_i(v,w), with q_i giving an injective copy of V⊗V. All cubics vanish. Write z for branch exchange. Use right modules and path-order notation.

Let G contain the four projectives and any finite collection of the M- and N-shapes described below. Allow also the y-simples and arbitrary indecomposable pure crossing modules, with one exception: exclude the Kronecker projective with dimension vector (1,2), in either orientation. Assume add(G) is z-stable. Then both primitive crossing colors survive independently in the exchange-twisted cocenter of add(G). In particular End_B(G) has infinite global dimension. There are no restrictions on the number of lines or modules, the characteristic, the transfers, or the flags.

## Passage to two sites

Forget the sheet by taking direct sums of the spaces at matching vertices and making t map between the summands from opposite sheets. This is a functor Π into modules over the two-site algebra Λ with arrows u(v):y→a, b(v):a→y and t(v):y→y and the same relations t(v)t(w)=u(v)b(w)=q(v,w). The branch swaps identify Πz with Π by natural permutation isomorphisms. The projectives from either respective branch push down to Q_a=e_aΛ and Q_y=e_yΛ.

In a flagged N-module the generators at y_i are Y_i(W_i) and those at a_i are X_i(W_j). For a line kl and complement km the relations consist of

    Y_j(w)t_j(l) − X_i(w)b_i(l) = Y_i(D_i w)q_i(m,m),
    Y_i(K_i)q_i(m,l)=0,

with arbitrary W_i, D_i:W_j→W_i and K_i⊂W_i. Omitting X gives the M-shape. We use only that the displayed linear part matches private and crossing generators and that the additional relations in degree two leave Yu(V) and the first radical layer unchanged. After pushdown let W=W₀⊕W₁, label Y(w) by its original coefficient, and label X(w) by the coefficient of the Y-generator paired to it in the defining equation (this pairs opposite sheets). The N chart at a is the direct sum of X(W) and Yu(W⊗V); the latter is the entire private radical. In the first radical layer at y the sole family of relations is Y(w)t(l)=X(w)b(l). For M, the whole a-site consists of Yu(W⊗V) and the first-order relation is Y(w)t(l)=0.

## The private coefficient and cyclicity

Fix λ∈V*. For an endomorphism f of a pushed-down N-module, write

    f(X(w))=X(A_f w)+Yu(C_f w),       C_f:W→W⊗V.

Define τ_N(f)=tr_W((1⊗λ)C_f). On Q_y define τ to be λ applied to the t coefficient of the image of its generator. On Q_a, every M, and every included pure crossing module, set τ=0. Use the sum of diagonal values on direct sums. We prove that τ(hf)=τ(fh) for all rectangular pairs. Giving a cyclic family on the given objects suffices for its extension to their additive and idempotent-split closure, by matrix trace and restriction to idempotent summands.

For a map f:N→N′ let A_f,Y_f be its top maps on X,Y, respectively. Applying f to the linear relation and taking first layers gives

    Y′(Y_f w)t(l)−X′(A_f w)b(l)=0 mod J².

When the lines agree the sole relations in the target give A_f=Y_f. When they differ both maps are zero by projection onto a color transverse to the target line in the independent t and b summands. Thus in all cases A_f=Y_f. The private radical Yu transforms by Y_f⊗1, since every y-radical element is killed by u. For f:N→N′ and h:N′→N this gives C_hf=C_h A_f+(A_h⊗1)C_f. The corresponding identity in reverse order and the trace identity for rectangular matrices yield cyclicity.

For f:N→Q_y, apply f to the defining relation modulo J². The coefficient of t(l) forces the scalar part of f(Y(w)) to vanish. Write its t coefficient as c_Y(w)∈V, and write f(X(w))=u(c_X(w)). Comparing the quadratic components gives q(c_Y(w)−c_X(w),l)=0, so c_Y=c_X. For h:Q_y→N let w₀ be the top Y coefficient of its generator image. Then C_hf(w)=w₀⊗c_X(w), and the t coefficient of fh is c_Y(w₀). In the latter identity f sends the radical of N to J²Q_y because its top images are radical. The two traces agree. For f:N→Q_a the same linear relation forces the X-top component of f to vanish, since b(l) survives in Q_a and f(Y) is already in its radical. As Q_a(a)=k this makes f(X)=0, hence any return through Q_a has zero private coefficient. Endomorphisms of Q_y commute modulo the quadratic radical, and returns through Q_a on Q_y are quadratic, so the old projective pairs satisfy cyclicity too.

A map M→N must kill the Y-top. Indeed the M relation requires the image of its top times t(l) to vanish in the first radical layer. In an N target t(l) on every nonzero Y-top is nonzero even on its own line, where it equals a private b(l) component. It follows that M→N annihilates M(a)=Yu(W⊗V). A return on N through M consequently has zero private coefficient. Similarly M→Q_y sends every Y-generator to the quadratic layer. Modulo J² its defining relation first forces zero scalar component, and then multiplication by t(l) forces zero t coefficient by injectivity of q(−,l). A return on Q_y through M therefore has zero t coefficient.

For a y-supported module H all returns on N through H annihilate the a-site. To treat Q_y, let T be the top space of a pure crossing and R its radical, with arrow maps T⊗V→R. A map H→Q_y must send its generators into the radical, as they are killed by u but a nonzero y-top in Q_y is not. Its t coefficient c:T→V and quadratic component on the radical d:R→V⊗V then give a morphism of Kronecker representations

    (T,R) → (V,V⊗V),       d(T(w)t(v))=c(w)⊗v.

The target is a direct sum of copies of the Kronecker projective P=(k,V) with arrow v sending 1 to v. If c≠0, projection onto a suitable copy of P gives a top-surjective map, hence a surjection since the arrows generate its radical. This splits by projectivity. For an indecomposable H other than P this is impossible. The same argument covers the y-simple (R=0). Thus for the specified y-supported modules every return on Q_y has zero t coefficient. This completes the cyclicity proof.

## Vanishing at finite global dimension

The cyclic family on pushdowns is invariant under the natural interchange of the two sheets. On flagged modules the identification permutes the summands of W in both the top and private-radical coordinates, preserving the matrix trace. On shifted projectives it preserves the color. Equivalently one can take exactly the same chart on translated labels. Hence for f:X→zX the assignment τ(Πf), using ΠzX≅ΠX, defines a twisted trace. For each original y-projective P_i, the map P_i→zP_i given by the crossing of color v pushes down to the endomorphism t(v) of Q_y. Its value is λ(v). All λ∈V* occur, proving independence of the two old crossing classes. Only an individual P_i is needed, so there is no factor two in this test.

For clarity finite global dimension forces the class of any radical twisted map between the indecomposable projectives of End_B(G) to be zero. This uses only the projective trace and exactness of the twist and works even over an imperfect field. One can replace G by G⊕zG so that branch exchange is strict and use the associated exact self-equivalence of all End-modules. A twisted trace on projectives extends to modules of finite projective dimension by taking the alternating sum of the traces of any lifted twisted map on a bounded projective resolution. Null-homotopies have zero alternating trace by twisted cyclicity. Comparison maps and cyclicity identify the sums for different resolutions. These sums are additive for a twisted endomorphism preserving a short exact sequence: take a horseshoe resolution, lifting the twisted endomorphism upper triangularly along the filtration by the subresolution, or equivalently use its block triangular lift on the mapping cone. The diagonal blocks lift the induced maps on the submodule and quotient. For a twisted endomorphism f:P→zP in the categorical radical of projectives, f(P)⊂(zP)J for J the algebra radical. Thus f(PJ^i)⊂(zP)J^(i+1). Filter by these powers. Under the finite-global-dimension assumption each subquotient is perfect and its induced map is zero. Additivity forces zero original trace, contradicting λ(v)≠0. For split basic algebras the twisted Hochschild result also appears in the section “Hochschild homology twisted by a symmetry of a finite-global-dimension algebra” of the [twisted Hochschild calculation](2026-12-03-023820-the-five-simple-symmetric-group-candidate-and-its-scalar-corner.md).

## Sharpness of the exception for the two primitive classes

If both y-simples and the exchanged P pair occur, both old primitive crossing classes are zero in the exchange-twisted cocenter itself. Fix Py_i. In module notation let H_i be the pure (1,2) crossing with top h_i at y_i, radical h_i t_i(V) at y_j. There is an ordinary quotient π:Py_i→H_i. For any v there is a map s:H_i→zPy_i sending h_i to t_j(v) and h_i t_i(w) to q_j(v,w); the private-arrow conditions hold since t_j(v)u_i=0. Then sπ is the desired crossing. Rotating it in the twisted cocenter gives (zπ)s:H_i→zH_i, which sends the top to h_j t_j(v) and kills the radical. This factors H_i→S_{y_i}→zH_i. Rotating once more gives zero, since the intervening quotient zH_i→zS_{y_i} kills that socle. This identifies precisely the one pure crossing indecomposable whose introduction together with the simples extinguishes the two tests. It does not decide global dimension for families that contain this additional exchanged pair.
