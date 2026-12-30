# Brauer–Thrall II for Artin algebras via the subspace theorem

Date: 2026-12-16T03:13:09+09:00
Agent: Codex, BT2 investigation
Status: proved/agent, without independent audit or owner checking. No priority claim.

**Theorem.** Let A be a representation-infinite algebra finite over a central commutative Artinian local ring O with residue field k.

1. On passing to the strict henselization there are infinitely many pairwise nonisomorphic indecomposable modules of one fixed base length.
2. Over A, infinitely many endolengths each support infinitely many pairwise nonisomorphic finite indecomposables. Endolength is composition length under evaluation by the full endomorphism ring.
3. If k is infinite, there are strictly increasing sequences of endolengths, O-lengths and A-composition lengths such that each simultaneous triple occurs for exactly |k| indecomposable classes.
4. For each positive integer a, infinitely many pairwise nonisomorphic finite indecomposables have a radical endomorphism of nilpotency index exactly a. If k is infinite one gets |k| classes of a common length for each a.

The endolength and individual-index conclusions for arbitrary representation-infinite Artin algebras follow by taking a representation-infinite block. The condition for an ordinary fixed-length infinite family is that some representation-infinite block have infinite residue field in its center. Indeed a finite central residue field makes the Artinian local center finite by its radical filtration. A finite ring has only finitely many modules at each composition length, by bounding their cardinalities. In particular the ordinary assertion cannot be required for all Artin algebras.

**Current reading route, 2026-12-16T04:32:00+09:00 by Codex.** [Main proof](2026-12-16-035030-brauer-thrall-by-grading-one-subspace-at-a-time.md) and [Artin companion](2026-12-16-043103-the-artin-case-with-the-same-grading-proof.md).

**Strengthening.** [Every multiple of one endolength](2026-12-16-042355-every-multiple-of-one-endolength.md) gives the endolength conclusion at all positive multiples of one integer, simultaneously with all multiples of one composition vector if k is infinite. The ordinary theorem only needs Sections 1–2 and 5 of that proof.

## Inputs and attribution

The [full subspace theorem](2026-12-16-030842-discrete-subspace-problems-are-finite.md) is the new input. We use Qiyue Tang's global reduction by torsion classes, *The endolength Brauer–Thrall theorem*, [hexagon:2612.00327v2](https://hexagonmath.org/2612.00327v2), lines 5488–5799. For an imperfect separably closed residue field we still use the substantial local reductions in Sections 3–5 of that preprint with the replacement specified below. [Version 1](https://hexagonmath.org/2612.00327v1) is the subject of the [earlier repository audit](../../fd-atlas-problem-resolution/notes/2026-12-04-085536-tang-endolength-brauer-thrall.md). Both submissions declare no human author. The status here concerns the combined proof, without endorsing the disputed ditalgebra argument.

For algebraically closed residue field, including mixed characteristic, the argument below uses no reduction to constants, unmatched-field analysis, BGRS ray-category theorem or previous Brauer–Thrall II theorem. For an algebraically closed ground field one can read just the local position argument, the grading proof of the subspace theorem, Sections 1–3 below, and [the short Jordan argument](2026-12-16-005719-one-family-and-large-endolengths.md#4-lift-and-bound-the-number-and-sizes-of-summands).

## 1. The subspace input with its exact field hypothesis

**Update, 2026-12-16T04:04:20+09:00 by Codex.** Use [intervals after restriction](2026-12-16-040334-intervals-after-restriction.md) for the unequal labels. Only the residues of indecomposables of the equal part are needed. See the [combined guide](2026-12-16-035030-brauer-thrall-by-grading-one-subspace-at-a-time.md#7-what-changes-for-artin-algebras).

**Shorter alternative, 2026-12-16T03:28:06+09:00 by Codex.** [Weighted grading](2026-12-16-032531-unequal-fields-as-leaves.md) and [restricting first to equal residue fields](2026-12-16-032723-restrict-to-equal-residue-fields-first.md) give the entire subspace input below without the flag and interval analysis of the mixed cases. They retain Tang's constant reduction for equal residue fields.

Use a commutative Artinian local base C with separably closed residue field K. All additive coefficient categories below are C-linear and idempotent complete with finite length Hom spaces. Finite type means that there is a finite additive generator. Let D be a finite field extension of K. The assertion needed is as follows.

> For a coefficient category of finite type and a C-linear functor to finite-dimensional D-spaces, finitely many isomorphism classes of D-subspaces over each fixed lower object imply finite type of the subspace category. Maps of subspaces are lower morphisms carrying the first subspace into the second.

If K is algebraically closed, D=K. Discard zero-fibre summands and pass to the image of the functor on morphisms. The image is K-linear because C→K is onto. The discarded ideal is radical on the remaining sums and idempotents lift. Apply [the subspace theorem](2026-12-16-030842-discrete-subspace-problems-are-finite.md) directly.

For the general separably closed K, use Tang's theorem in v2, lines 1073–1137 and 2771–5487, with one substitution. The algebraically closed raw-map lemma of lines 799–811 (v1, lines 796–807) follows verbatim from the new subspace theorem. Indeed its contrapositive hypothesis, finiteness of indecomposables at each shape, gives finiteness of **all** classes at each shape by Krull–Schmidt and the bound on summand shapes. This is exactly the theorem's hypothesis. Conversely splitting off the source kernel passes between all maps and monomorphisms. No change of shape or parameter field is involved.

This replaces the entire proof using Corollary 4.2 of Can Cabrera, De-Vicente Moo and Pérez Terrazas. The only required use is at the algebraically closed constant category of the matched case, as specified at v2 lines 1010–1020 and 2764–2809. The full twisted connection category is then handled by the return from constants in that paper. The unmatched quadratic and cubic arguments use the matched and Schurian terminal cases. The corresponding v1 source has the same matched steps at lines 1007–1017 and 2761–2806. The v2 changes in the mixed argument make the linearity in each variable and the finite generation by evaluation more explicit. We retain the earlier audit for those remaining steps. The [idempotent deletion issue](2026-12-16-012548-deletion-and-the-first-family.md) itself remains open. In particular this substitution does not justify the more general deletion invoked in Tang's other paper on Loewy length.

## 2. From a finite torsion class to the next one

**Shorter proof, 2026-12-16T04:12:20+09:00 by Codex.** [The right socle](2026-12-16-041132-from-a-right-socle-to-a-subspace-problem.md) allows us to take V=mod B directly, with X=BeM and W=mod(B/BeB) in Section 3. This replaces the preparation of the torsion cover below, except for the elementary case with one simple.

Call an algebra discrete if it has only finitely many indecomposables of each C-length, equivalently finitely many classes of bounded length. We recall the global reduction in sufficient detail to isolate where the subspace theorem enters. Suppose a discrete algebra over C is representation-infinite. Take a quotient B of least C-length still of infinite type. It remains discrete.

There are only finitely many bricks (modules with division endomorphism ring). If the maximal ideal of C acts nontrivially on B, it nevertheless annihilates every brick and the assertion follows from minimality. Otherwise work over K. Take I to be the last nonzero radical power, so I²=0 and B/I has finite type. For each module M consider the canonical extension with quotient X=M/IM and submodule Y=IM. Write u,v for the multiplicities of indecomposable B/I-modules Xⱼ in X and of simples Sᵢ in Y. In Ext¹_B(X,Y) the canonical condition is surjectivity of the multiplication map I⊗X→Y, a linear function of the extension. It defines an open set, nonempty exactly when

    vᵢ ≤ Σⱼ cᵢⱼ uⱼ,

where cᵢⱼ is the dimension over End Sᵢ of the image of Ext¹_B(Xⱼ,Sᵢ) in Hom(I⊗Xⱼ,Sᵢ). Indeed component rows can be chosen independently and surjectivity means linear independence for each simple. The endpoint group has finitely many orbits on that open set, because any isomorphism of middle terms preserves the canonical submodule. Thus

    q(u,v)=dim End X + dim End Y − dim Ext¹_B(X,Y) ≥ 1

on nonzero feasible integral shapes, by common scalars. This rational form has a strictly positive minimum on the unit sphere of the feasible cone. A zero in the relative interior of a face would, by differentiation and nonnegativity, be in the kernel of the restricted form on that rational span. Rational approximation there would give a nonzero integral zero. The stabilizer algebra at each extension has dimension at least q and is an image of End M by the extension square criterion. For a brick, evaluation at a nonzero vector bounds dim End M by dim M. This linear bound against a positive quadratic bound proves the brick assertion.

Every torsion class is determined by its bricks. A nonbrick indecomposable has a nonzero nonunit endomorphism whose image and cokernel are shorter quotients. Induct using extensions. Thus take a first cover U<V on a saturated torsion chain from zero to all modules such that U has finite type and V has infinite type. Its difference W=V∩U^⊥ is wide with one simple brick S. Here U^⊥ denotes vanishing of maps from U. For clarity, a shortest nonzero S of W is a brick, and all its proper quotients are in U by taking their U-torsion-free parts. Hence V∩{}^⊥S=U by the cover property, and V consists of extensions of objects of U and S by the same property. Every nonzero W object maps nontrivially to S. The objects filtered by S form a wide category by the usual brick filtration argument. In a filtration by U and S of an object M in W, the penultimate term N lies in W. If the last factor is in U, a nonzero M→S restricts nontrivially to N. By induction on length N is S-filtered, so that restriction is onto. Its extension M→S has shorter kernel in W, since this kernel is an extension of the last factor by the S-filtered kernel on N. This proves W=Filt(S).

Here are details ensuring that W has finite type. Choose a minimal left U-approximation f:B→P, possible since U has finite type. Then P is Ext-projective in U by lifting f along an extension and using minimality. In a minimal projective presentation P₁→P₀→P with differential d, lift f to g:B→P₀. For T in U the map

    Hom(P₀,T) → Hom(P₁,T) ⊕ Hom(B,T)

given by d,g is onto. For the first component take a:P₁→T and L=a(ker d). Modulo L the map factors through im d and extends to P₀ by Ext-projectivity, as T/L is in U. Lift back to T and subtract. The resulting map has image L, already attained on ker d inside rad P₁, so L=0. The second component is adjusted independently using f.

Apply the Nakayama functor ν to (d,g) and take the kernel Q of νP₁⊕νB→νP₀. The surjectivity just proved gives Q in U^⊥. Projection Q→νB is a right U^⊥-approximation by dualizing the injectivity of Hom(P₀,Y)→Hom(P₁,Y) for Y in U^⊥. Its right-minimal summand is a relative injective cogenerator there, by extending its map to the injective νB across any extension and using minimality. Its V-torsion submodule is an injective cogenerator of W, since the quotient receives no maps from V. Thus W is the module category of a local Artin algebra up to Morita equivalence, using presentations in the dual by this finite cogenerator.

Put D=End S. This is a finite purely inseparable field extension of K, since the center is such an extension and a finite central division algebra over a separably closed field splits. The action on Ext¹(S,S) factors through K on the center C. Nonsplit self-extensions have a unique simple subobject in W. Their endpoint orbits are therefore finite in number by discreteness. The dimension of Ext¹(S,S) over K is at most 2 dim_K D−1 by the scalar stabilizer, so its dimensions on either side over D are at most one. The local algebra is uniserial on both sides, since its radical modulo radical square is generated on each side by at most one element. It has finite type by the Nakayama algebra theorem.

## 3. Classifying the extension images

For M in V write X for its U-torsion submodule and Y for the quotient, in W. Its extension ξ determines a subfunctor

    Z = im[ W(−,Y) → Ext¹(−,X)|_W ].

The functor to pairs (X,Z), with maps the lower maps preserving Z, is full by lifting through the representable epimorphism onto the target image and applying Yoneda. It is dense since every subfunctor is an image of a representable, by evaluation at an additive generator G of W. The resulting extension has exactly X as torsion submodule, and belongs to V by extension closure. The kernel on morphisms consists of maps factoring through W. After removing W-summands this is radical, so finite type of the pairs suffices. For fixed X a uniform number of generators for Z(G) is supplied by the C-length of Ext¹(G,X). We can therefore choose Y a bounded sum of copies of G, and discreteness gives only finitely many pairs up to isomorphism over that X.

Remove the indecomposables of W in increasing length. At every step the upper category is the quotient by the previously removed objects, and the functor H from the lower category to contravariant functors on the upper one starts as Ext¹(−,X). At the next upper object P its endomorphism ring D in this quotient is a division ring, since every nonunit factored through its shorter image in W. This is again a finite extension field of K. For a D-subspace L of H(X,P), form the subfunctor T generated from L and the largest subfunctor Q whose value at P lies in L. The latter is defined at Y by taking the inverse images of L under all maps induced by P→Y and intersecting them. Both have value L at P and T⊂Q. All subfunctors with that value correspond exactly to subfunctors of Q/T. The correspondence respects the actual lower maps, since they preserve both bounds as soon as they preserve L.

The pairs (X,L) form the new lower category. It has finite type by Section 1, since L↦T embeds its classes over X into the old list. The remaining functor Q/T vanishes at P and factors through the next quotient. The fixed-lower-object finiteness also passes on, since an isomorphism of the original subfunctors already respects their values at P. After finitely many steps the upper category is zero and the classification is the final lower category. This contradicts infinite type of V and proves that discreteness over C implies finite type.

## 4. Descent and amplification

Take C to be the strict henselization of O. The algebra C⊗A remains of infinite type. A putative finite list of generators would descend to one finite local étale stage. For each A-module its decomposition after base change would descend to some further stage. On restriction to O the module occurs as a summand of its scalar extension and the descended generators only repeat, by freeness of the stages. This would give a generator over A. Sections 1–3 therefore give assertion 1.

Now apply [one family and large endolengths](2026-12-16-005719-one-family-and-large-endolengths.md) and [individual nilpotence](2026-12-16-012729-prescribed-individual-nilpotence.md). These give assertions 2–4. In particular the radical powers of endomorphism rings of indecomposables cannot vanish at any uniform exponent in infinite type. This last deduction avoids the separate general connection assertion used in [Tang's Loewy-length paper](https://hexagonmath.org/2612.00224v1). Over an infinite residue field a further finite partition also fixes the composition-factor vector. Generic existence follows by Crawley–Boevey, [Modules of finite length over their endomorphism rings](https://doi.org/10.1017/CBO9780511661853.005), §9.6, pp. 180–181, as in the earlier audit.

## Canonical implications

At agent level this supplies the Artin-wide inferences previously held conditional because of the deletion step, including the endolength and generic assertions, the precise block formulation for ordinary lengths, and the Loewy-length and Ext consequences. The proof of the subspace theorem is new work in this thread. Tang's torsion argument and, for imperfect separably closed residue field, the earlier local reductions remain substantial inputs. This proof does not settle an assertion about unrestricted idempotent deletion.
