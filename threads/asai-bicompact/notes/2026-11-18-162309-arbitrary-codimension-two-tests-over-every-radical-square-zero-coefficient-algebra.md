# Arbitrary codimension-two tests over every radical-square-zero coefficient algebra

Date: 2026-11-18T16:23:09+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Use the [projective-quotient test](2026-11-18-161954-the-marked-projective-quotient-and-its-stabilizer-compute-the-lower-boundary.md#the-ordinary-modules-and-the-faithful-quotient) with L acting on F, right module W=F*, marked subspace Q=Tᵒ⊆W and target S⊆F⊗A. No invariance of T under L is required.

**Theorem.** If the geometric coefficient algebra has radical square zero, finite detection holds over every field for every mark of dimension at most two. The algebra need not be basic, its quiver may have cycles or loops, and its representation type is unrestricted. This includes arbitrary generalized Kronecker and bipartite hereditary coefficient algebras. More generally in arbitrary marking dimension the same conclusion holds when the image of Q in the top W/W rad L has geometric dimension at most one.

## Removing the split parts of a square-zero operator

By the [two-dimensional stabilizer theorem](2026-11-18-162035-a-faithful-two-dimensional-mark-has-one-square-zero-operator-and-one-flag.md#the-square-zero-operator-in-codimension-two), a geometric codimension-two failure gives a faithful model with Q=span(q,qj) and j²=0. We show that j can be put in the radical of a Morita-equivalent upstream algebra without changing either witness question. This preliminary step in fact applies to any finite L.

On the right regular projective P=L take the differential d(x)=j x. In the semisimple top of P, choose a complement of ker d̄ and its isomorphic image, and a complement to their sum. Lift the resulting decomposition to projective summands U,V,Z of P, using lifting of idempotents modulo the nilpotent radical. The projection to V of d|_U is an isomorphism, by its isomorphism on tops of finite projectives. Consequently V′=dU replaces V as a projective summand while keeping U alongside it; projection along U⊕Z recovers the old V isomorphically. Choose a projection s:P→V′ killing U and fixing V′. Then (s d,s):P→V′⊕V′ is an isomorphism on U⊕V′. Its kernel Z′ is d-stable by d²=0. The decomposition P=U⊕V′⊕Z′ therefore separates an isomorphism U→V′ and a differential on Z′ that vanishes on its top. For the last assertion the image on the whole top equals the top of V′ and the decomposition is split by right L-modules.

Use the idempotents a,b,c∈L=End_L(P) of these three summands. Then

    j=b j a+c j c,       c j c∈rad(cLc),

and b j a has an inverse between the two corresponding summands. The idempotent e=b+c is full, since a belongs to L b L by the inverse. On any left module Y, ker j lies in eY: j identifies aY with bY and acts separately on cY. Joint injectivity of q,qj on Y is equivalent to injectivity on ker j, hence to the joint test on eY. The scalar map and submodule correspondences under a full idempotent give equivalence with the crossed subspace data eF,eS, marking Qe. The latter is spanned by qe and (qe)(c j c), with c j c in rad(eLe). If its dimension fell below two the invariant or hyperplane case would already finish. Make the new witness faithful again by the ordinary algebra quotient, retaining a marking of dimension two in any failure. The image of c j c is still radical, square zero, and gives the marked pair in the quotient. A full corner and an algebra quotient both preserve radical square zero over the algebraic closure.

## Faithfulness and the right projective cover of W

Write R=rad L and work geometrically in a faithful failed model with R²=0. Suppose the image of Q in W/WR has dimension at most one. This condition passes to the faithful quotient since the ordinary radical of the algebra quotient is the image of R. If Q⊆WR, all marks vanish on the ordinary socle of F, making a nonzero admissible module impossible. Otherwise write Q=kq+Q₀ with Q₀⊆WR. This includes the two-dimensional marking after the preceding Morita reduction, since the second basis vector has the form qj with j radical.

Faithfulness of the marked test gives {l∈L:Ql=0}=0. Since Q₀R=0, right multiplication at q gives an injection

    R → WR,                   x ↦ qx.

On soc_L F all evaluations from Q₀ vanish. Any hyperplane witness there for the evaluation q and target S∩(soc_L F⊗A) would therefore be a witness for the original test. Write D_i for the simple left modules, d_i=dim D_i and s_i=dim Hom_L(D_i,F), the geometric socle multiplicities. If D_i embeds in the semisimple left L-module R, the map

    Hom_L(D_i,F) → D_i*,                 h ↦ q h

is surjective. Indeed choose an embedding g:D_i→R. For any nonzero x∈D_i the element q g(x) is nonzero as a functional on F, by the injection just proved. Some z∈F detects it. The map h_z(y)=g(y)z is L-linear and q h_z(x)≠0. Thus these functionals separate D_i, proving surjectivity. The [hyperplane surplus criterion](2026-11-18-161614-every-fixed-hyperplane-gives-finite-detection-with-a-simple-coefficient-module.md#the-finite-decision-on-simple-modules), applied within the socle coefficient, now forces s_i=d_i: if the dimension were larger it would construct a finite witness.

For the right projective P_i=e_i L covering D_i*, choose one primitive idempotent of its matrix block. Whenever rad P_i=e_i R is nonzero, the semisimple left module R contains D_i, so s_i=d_i on every index contributing to the radical of a projective. The right regular L contains d_i copies of each P_i, and the projective cover of W contains s_i copies. Therefore

    dim rad(P_W)=Σ_i s_i dim rad(P_i)=Σ_i d_i dim rad(P_i)=dim R.

The projective cover maps its radical onto WR, and qR gives dim WR≥dim R. Equality holds and the kernel of the cover, which is contained in its radical, is zero. Thus W is projective in the faithful model.

## The coextension by a projective over a radical-square-zero algebra

Over the algebraic closure a one-point coextension by a right projective over a radical-square-zero algebra satisfies Asai for all pairs. Pass to its basic algebra by a full idempotent on the old diagonal and keep the sink. The basic old algebra is a path algebra with all length-two paths killed and the mixed projective is a sum of vertex projectives. Use this presentation and these multiplicities over the integers.

For the old vertex spaces of a fixed dimension vector choose their old radical subspaces by Grassmannians. Each old arrow is an arbitrary map from its source modulo the chosen radical into the chosen radical at its target. The condition that their incoming images span the chosen radical at each vertex is open. This covers all geometric representations by smooth parameter spaces in every characteristic, including loops. The attachment from a projective mixed module is an arbitrary collection of linear maps from its indicated whole old vertex spaces to the new sink, so adds an affine space and no equations. Any nonempty open Hom-vanishing locus on a fibre of a fixed shape consequently has open image from one of these parameter spaces. The [finite-field specialization criterion](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion) proves the assertion for all pairs on this coextension. Applying it to the faithful model contradicts a failure. This completes both statements of the theorem and finite scalar descent returns to the original field.

## Canonical implications

In the unrestricted codimension-two problem any failure needs a geometric coefficient action of Loewy length at least three. Over a radical-square-zero action, a failure of larger marking dimension must project to at least two independent directions on the top of the dual coefficient. Faithfulness and the surplus-dimension obstruction on its ordinary socle are what force projectivity in the excluded cases.
