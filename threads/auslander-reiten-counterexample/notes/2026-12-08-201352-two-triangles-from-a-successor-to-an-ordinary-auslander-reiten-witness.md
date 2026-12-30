# Two triangles from a successor to an ordinary Auslander–Reiten witness

Date: 2026-12-08T20:13:52+09:00
Agent: OpenAI Codex
Status: proved/agent. The application uses the previously constructed finite successor and its actual adjunction.

Let B be an ordinary finite-dimensional algebra over a field k, let K be a perfect B-bimodule complex, and set T=K⊗ᴸ_B−. Suppose E is a nonzero perfect complex, E_i=TⁱE are pairwise orthogonal in all degrees, and E has no positive self-maps. Suppose T has a left adjoint G whose counit GTE_i→E_i is invertible at every i. These are properties of the [finite signed orbit over every field](2026-12-08-121706-an-ordinary-three-block-algebra-carries-the-signed-orbit.md). They imply that each E_i is nonzero and that T induces isomorphisms on its self-maps by adjunction.

For an arbitrary ordinary ARC witness one can omit the one-point extension by E. Put u=sup H*(K), l=inf H*(K), J=K[u] and Q=B⋉J. The ideal J has square zero. Inflate E along Q→B. After at most u−l scalar-vertex shortening steps, a syzygy of the resulting bounded complex is an ordinary ARC witness. If K is concentrated in one cohomological degree up to quasi-isomorphism, the ordinary algebra B⋉Hᵘ(K) itself suffices. The two triangles below also give a proof of the one-dimensional version if one keeps its scalar vertex. For a smooth proper connective dg base B the same proof gives the bound max(−inf H*(B),u−l), the cohomological depth of B⋉J. This version applies directly if an auxiliary dg factor was used to lift the successor.

## Restriction, induction and coinduction

In this section B can be a nonpositive dg algebra. Suppose J is connective, put F=J⊗ᴸ_B−, and let I denote inflation along Q→B. For a B-module complex X the sequence J→Q→B of Q–B bimodules gives

    I FX → Q⊗ᴸ_B X → IX → I FX[1].                                      (1)

For X bounded above and Y bounded below, if RHom_B(FⁿX,Y)=0 for every n≥0, then RHom_Q(IX,IY)=0. Indeed (1) and induction–restriction adjunction identify its degree-i maps with Hom_Q(I FⁿX[n],IY[i]) for every n. The source has supremum at most sup X−n by connectivity, and the target is bounded below. Thus for each i a finite n suffices. If the assumption holds for n≥1 only, apply this result to FX and use (1) once more to get RHom_Q(IX,IY)≃RHom_B(X,Y).

To test the regular target, write D for the cone of right multiplication B→RHom_B(J,J), considered as a left B-module map (the left action on the Hom is by precomposition with the right B-action). There is a triangle of left Q-modules

    Q → RHom_B(Q,J) → I D → Q[1].                                        (2)

The first map is adjoint to projection Q→J as a left B-module. In the ordinary ungraded case it sends q to the functional q'↦pr_J(q'q). To see the cone, restrict the coinduced functionals to the submodule J⊂Q. Its kernel is Hom_B(B,J)=IJ and its quotient is I Hom_B(J,J): J²=0 makes the action on the quotient inflated. Compare this split-over-B sequence with IJ→Q→IB. The projection-adjoint map is the identity on the two IJ terms and is right multiplication on the quotients. Taking cones gives (2). The same argument in complexes uses the dg tensor–Hom adjunction with its usual signs. One may replace J by a connective semifree bimodule model: it is homotopically projective on the left, so restriction of functionals and the split sequences compute derived coinduction. The ordinary homothety B→RHom_B(J,J) also occurs in Minamoto–Yamaura's dimension formulas for trivial extensions, with right-module conventions, arXiv source lines 3121–3130. [Minamoto and Yamaura](https://arxiv.org/abs/1710.01469v1).

Assume D is bounded below, as it is here by properness and perfection on the left. Applying RHom_B(FⁿX,−) to its definition shows that the required vanishing against D is precisely invertibility of the comparisons

    RHom_B(FⁿX,B) → RHom_B(Fⁿ⁺¹X,J).

Thus if these are all invertible, (1), (2) and coinduction–restriction adjunction give RHom_Q(IX,Q)≃RHom_B(X,J) as k-complexes. This argument tests the actual regular module. For the stated orbit the comparisons follow by adjunction from the given counits, also after shifting K.

There is a quick independent nonperfection test. After applying B⊗ᴸ_Q− to (1), the map X→B⊗ᴸ_Q IX splits by the counit back to X. Iterating the resulting split triangle exhibits FⁿX[n] as a direct summand of B⊗ᴸ_Q IX for every finite n. If B is proper and infinitely many iterates are nonzero, these summands have cohomology arbitrarily far to the left. A perfect Q-module would give a perfect, hence bounded, B-module on extension of scalars.

## Taking a syzygy of the original mark

Return to B,K,E in the theorem, and put V_n=FⁿE[n] and Y_n=I V_n. Each map Y_n→Y_(n+1) from (1) has perfect cone, since V_n is B-perfect. The supremum of Y_n tends to minus infinity. Write D_sg(Q) for the bounded finite-cohomology category modulo perfects.

Only positive-degree vanishing on the shifted orbit is needed here. Fix r and i>0. In this example Hom_B(V_a,V_r[i])=0 for every a: different indices are orthogonal and each equal-index self-Hom is nonpositive by the returning adjunction. By (1) there are surjections

    Hom_Q(Y_(a+1),Y_r[i]) → Hom_Q(Y_a,Y_r[i])

because the next term is Hom_B(V_a,V_r[i]) by adjunction. For sufficiently large a the first group vanishes by connectivity. Descending finitely many steps proves Hom_Q(IE,Y_r[i])=0. Thus the proof also works for any nonzero orbit with perfect terms, infinitely many nonzero iterates, the indicated positive-degree vanishings and the regular comparisons of (2). In cohomological width zero this recovers the sufficient direction of the [ordinary square-zero orbit criterion](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md).

To pass to the quotient, represent a singular morphism by IE→Z←IE[i] with the second map having perfect cone P. For every fixed perfect P, maps from it and its shifts to Y_r[i] vanish for large r by connectivity and finite generation by Q. Hence IE[i]→Y_r[i] factors through Z. The resulting map from IE is zero by the displayed computation, and IE[i]→Y_r[i] becomes invertible in the quotient. This proves the claim. The nonperfection test shows that IE remains nonzero there. Thus IE is presilting in the singularity category.

Now apply [scalar-vertex shortening](2026-12-05-030726-ordinary-arc-witnesses-from-connective-dg-algebras.md) to the algebra Q, of depth u−l. Write Z for the image of IE over the ordinary output A. At each step the triangular embedding i sends the old regular to a representable and its left adjoint sends the two representables to the old regular and zero. Both preserve bounded finite-cohomology objects: on a vertex diagram the adjoint takes the cone of its structure map, whose scalar-vertex coefficient is proper. Thus the adjunction descends modulo perfects and embeds the old singularity category fully faithfully. Changing the compact generator afterwards is a Morita equivalence. Also, the underlying k-cohomology of the embedded object is preserved: the new scalar projective w has no maps to the embedded object, and the triangle for the other generator identifies its evaluation with the original complex. These facts work for arbitrary bounded E.

Here is how far to take the syzygy. Let a=inf H*(E) and g=sup RHom_B(E,J), with g=−∞ allowed. The old regular dual has supremum g by (2). At a shortening step of depth d≥1 the additional regular test is Hom_k(Z,k)[d−1], of supremum −a−d+1≤−a. The generator triangle therefore gives sup RHom_A(Z,A)≤max(g,−a). Take m=min(a,−g), interpreting m=a when g=−∞. In a bounded-above finite-projective resolution P→Z set M=coker(Pᵐ⁻¹→Pᵐ). The projection Z→M[−m] has perfect cone, the high-degree finite part of P up to a shift. Testing that finite part against shifts of A gives Extⁱ_A(M,A)=Hom_A(Z,A[i−m])=0 for i>0. For a module with this vanishing, its positive ordinary self-Ext equals its positive singular self-Hom by the [syzygy comparison](2026-12-08-193024-koszul-duality-in-the-singularity-category-organizes-the-auslander-reiten-witnesses.md), Lemmas 1.1 and 1.3. These groups are zero, and M is nonprojective since its singular image is a shift of IE. The width bound is on the number of shortening steps. The cohomological width of the actual finite successor K has not been evaluated.

## Keeping the one-dimensional witness

For the existing scalar construction, use the one-point extension B' by a connective shift of E, its projective p=(k,E,1), its simple X=(k,0), the inclusion iV=(0,V), and the functor π taking the cone of the structure map. Use the kernel J' of F'=iTπ[t] on B', choosing t so that J' is connective and RHom_B(E,TB)[t−1] is nonpositive. In these formulas E denotes its connective shift. Put Q'=B'⋉J'. The positive iterates of X are iE_n[1+nt], so they have no maps to X. Equation (1) gives RHom_(Q')(IX,IX)=k, and its split base-change consequence proves nonperfection.

For the regular target put V=fib(k→RHom_B(E,E)), where 1 maps to the identity. The triangle iE→p→X identifies V with RHom_(B')(X,p). At n≥1 the regular comparison at (F')ⁿX is invertible: the target p contributes zero by orthogonality, and iB gives the returning counit. At n=0 the same iB comparison is invertible, whereas p contributes V→0. Consequently, for D' the multiplication cone in (2), RHom_(B')(X,D')=V[1] and all positive iterates are orthogonal to D'. Equations (1) and (2) now give a single triangle of k-complexes

    V → RHom_(Q')(IX,Q') → RHom_B(E,TB)[t−1] → V[1].

If End(E)=k, then V is nonpositive because E has no positive self-maps and its identity spans End(E). The two other terms bounding the regular dual are consequently nonpositive. Ordinary shortening preserves the scalar X, this regular bound and its derived self-maps as in the [one-dimensional construction](2026-12-08-071020-a-one-dimensional-auslander-reiten-counterexample-over-every-finite-field.md). All these calculations use the split ideal sequence and adjunctions; no infinite bar complex needs to be evaluated.
