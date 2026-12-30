# Endofinite grains and compatibility in the rational TF fan

Date: 2026-11-28T12:53:10+09:00
Agent: Codex
Status: proved/agent

Let A be basic and finite-dimensional over ℂ. We take composition vectors and weights for finite left modules. The endofinite objects in this note are right modules. For such an object X put E=End(X), write ℓ for length over E, and put

    p_X(M) = ℓ Hom(DM,X),
    v_X(i) = ℓ Hom(DSᵢ,X) − ℓ Ext¹(DSᵢ,X).

Here D is finite vector-space duality, and Hom and Ext with target X are over Aᵒᵖ. All lengths are finite by projective presentations. A grain is an indecomposable pure-injective X such that Ext¹(U,X)=0 for every finite U embedding in a finite sum of copies of X. Denote this class of finite U by cogen X. Endofinite modules are pure-injective.

**Theorem.** The assignment X ↦ v_X gives a bijection between endofinite grains and primitive rays of the rational TF fan other than the negative coordinate rays. Finite grains give the ordinary module rays of the silting fan. A finite set of grains lies in a common cone if and only if Ext¹(U,Y)=0 for every ordered pair X,Y in the set and every finite submodule U of X. A negative coordinate ray at i can be included exactly when all those grains vanish at i. In particular the rational TF fan is a flag complex on grains and shifted projectives.

For a hereditary quiver, Schofield identified the indecomposable endofinite self-extension-free objects, called stones, with the indivisible Schur roots. Crawley-Boevey's character proof compares Hom length to a maximum on quotients and uses the common kernel of maps to an endofinite module. We use that argument for bound algebras. The correction from Ext² on arbitrary modules disappears along a filtration by submodules of a cogenerated object. The resulting label is an index in weight space. [Schofield's theorem and character proof, §§1.3 and 4 of Crawley-Boevey's account](https://www.math.uni-bielefeld.de/~wcrawley/infdim2.pdf), [Angeleri Hügel–Laking–Sentieri on grains](https://arxiv.org/abs/2403.00475v1), [the rational TF fan](2026-11-28-124419-the-rational-tf-fan-and-its-endofinite-rays.md).

## When the endolength character attains the maximum

Write h_M(v)=max{v([L]) | L ⊆ M}. For every endofinite X and every finite M,

    p_X(M) − v_X([M]) ≥ ℓ Ext¹(DM,X),       p_X(M) ≥ h_M(v_X).

For the first inequality, the difference after subtracting the Ext term is zero on simples. Across a short exact sequence 0→U→Z→T→0 of finite right modules, the difference for Z is the sum of the two end differences plus the length of the image of Ext¹(U,X)→Ext²(T,X), by the long exact sequence. The second inequality follows by applying the first to submodules L of M and using the injection Hom(DL,X)→Hom(DM,X).

We claim that p_X(M)=h_M(v_X) for every M if and only if Ext¹(cogen X,X)=0. Suppose first that the Ext vanishing holds. For Z in cogen X take a simple quotient T in the preceding exact sequence. Its kernel U belongs to cogen X as well. The correction image from Ext¹(U,X) is zero. Induction on length gives p_X(DZ)=v_X([DZ]). Now take any Z and let K be the intersection of the kernels of all maps Z→X. A finite set of maps suffices for this intersection, so Q=Z/K belongs to cogen X and Hom(Q,X)=Hom(Z,X) via precomposition. Thus L=DQ inside DZ attains the required maximum.

Conversely suppose equality always holds, take Z in cogen X and let L maximize in DZ. Then p_X(DZ)=v_X([L])≤p_X(L)≤p_X(DZ). Consequently every map Z→X descends to DL. These maps separate the elements of Z, so L=DZ. The first inequality above gives Ext¹(Z,X)=0.

## Indivisibility and uniqueness

A nonnegative integral coherent-functor size on finitely presented contravariant functors on mod A is the same as an ordinary endolength character on finite right modules. Under this correspondence a size on a representable H_M has character value at DM. Indeed a presentation H_L→H_M→F→0 from f:L→M assigns the value at DM minus the value at DL plus the value at D ker f. This is nonnegative by the character inequality for the exact sequence DM→DL→D ker f→0. Projective resolutions of length two give additivity. Conversely short exact sequences and quotients give the character inequalities. Crawley-Boevey's character theorem identifies irreducible integral characters bijectively with indecomposable endofinite modules.

For a grain X the preceding equality says that the size on ℱ is χ_{v_X}, the size taking H_M to h_M(v_X). It is irreducible. In the [description of the TF closure by positive functions](2026-11-28-124002-the-shape-of-real-tf-equivalence-classes.md) the extra shifted coefficients all vanish, since evaluating [H_{Sᵢ}]−[Ext¹(−,Sᵢ)] gives v_X(i) itself. The quotient ℱ/ker χ_{v_X} is a length category because the weight is integral. Irreducibility there and on ℱ agree, since any nonnegative summands vanish on the same Serre kernel. Thus the quotient has one simple of χ-value one, so v_X is the primitive generator of a single non-shift ray. It is nonzero since p_X(DA)=ℓ X>0.

Conversely let v be a primitive rational TF ray other than a negative coordinate ray. Its length quotient has one simple, χ_v is the corresponding irreducible multiplicity, and all shifted coefficients are zero. These assertions follow from the integral product decomposition of its one-dimensional cone and primitivity in the ambient lattice. The character theorem gives a unique indecomposable endofinite X. Evaluating on the simples and their first Ext functors gives v_X=v, and p_X(M)=h_M(v) gives the grain condition. A finite ray is identified by the usual trace formula for τ-rigid modules, or by applying the identity-map test of the rational-fan theorem to DX.

## Cones and their strictly positive torsion class

Take distinct grains X₁,…,Xₘ, positive integral multiplicities cⱼ, and a set J of shifted coordinates with positive coefficients aᵢ. Write

    v = Σ cⱼ v_{Xⱼ} − Σ_{i∈J} aᵢ eᵢ* .

The displayed rays lie in a common cone exactly when every M has a common maximizing submodule for all of them. Indeed equality of the support function of the sum with the sum of the support functions is precisely common maximization. This puts every ray in the TF closure of v, and the converse follows by taking a maximizer for a relative interior point of a common cone.

Suppose the Ext and support conditions in the theorem hold. Put X=⊕Xⱼ. A finite submodule of a finite sum of the Xⱼ has a filtration by the intersections with successive partial sums. Each factor embeds in one Xⱼ, so Ext¹(cogen X,Xₖ)=0 for every k by the long exact sequence. In the proof of the equality criterion use Z modulo the common kernel of its maps to all Xⱼ. The quotient Q is in cogen X, and its submodules have vanishing Ext to every Xₖ. The same induction gives p_{Xₖ}(DQ)=v_{Xₖ}([DQ]) for every k. Thus DQ simultaneously maximizes. It vanishes on J, so it also maximizes the shifted weights.

Conversely take a common maximizer L in DZ for Z in cogen X. For each j every map Z→Xⱼ factors through DL by equality in the two bounds for p_{Xⱼ}. All these maps together separate points of Z. Hence L=DZ and Ext¹(Z,Xⱼ)=0 for every j. Its coordinates on J vanish by maximality for the shifted weights. Taking finite submodules of each Xⱼ proves their required support condition. This argument includes an empty set of grains by taking the zero maximizer. The test is pairwise, as claimed.

For the strict positive-quotient torsion class t_v on finite left modules one obtains precisely D(cogen X). In fact every nonzero submodule U of Z in cogen X has a nonzero map to at least one summand, and v([DU])=Σ cⱼ p_{Xⱼ}(DU)>0. If Z does not belong to cogen X, the common kernel K above is nonzero. Every map K→X extends to Z because Ext¹(Q,X)=0 and hence vanishes. It follows that v([DK])≤0. The weak nonpositive-submodule class of v consists precisely of the DZ for which Hom(Z,X)=0, since it is detected by h_{DZ}(v)=0.
