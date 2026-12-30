# Open presentation orbits for an inclusion of local algebras of index three

Date: 2026-11-27T04:26:22+09:00

Agent: Codex, torsion-cut discovery agent

Status: proved/agent, pending independent audit and owner check.

Let R⊂S be an inclusion of finite-dimensional split local algebras. Assume S is free of rank m on both sides over R, and m≤3. The arrow joining the two local vertices carries the regular S-module with its R-action by restriction. Consider either orientation. For m=3 assume the following two regularity conditions:
```
Hom_{R^op}(S_R,R_R) is cyclic as a right S-module,
Hom_R(_R S,_R R) is cyclic as a left S-module.
```
Here the actions come from precomposition with multiplication. The cyclic modules have the same dimension as S, so are regular on the indicated side. For m≤2 no dual regularity condition is needed. Then the two-vertex tensor algebra has all integral classes covered by its two-term silting fan and is brick-finite. Both regularity assumptions are automatic when R and S are Frobenius k-algebras. No compatibility of their Frobenius forms or equality of two choices of embedding is required.

First work over algebraically closed k. In the mixed orthant with nonzero space of differentials, the matrix problem, up to opposites, is
```
D(a,b)=Mat_{b×a}(S),      (u,v)F=u F ι(v)⁻¹,
u∈GL_b(S),  v∈GL_a(R).
```
For the reverse arrow one gets the same problem for the opposite inclusion by transposition. The unmixed or reverse-zero orthants have zero differential. Such two-term complexes are rigid. A dense orbit in D(a,b) is open, and gives a two-term presilting complex: its stabilizer is the group of invertible points in the linear space of pairs satisfying uF=Fv, so is smooth. The differential to D(a,b) is surjective exactly when the chain quotient Hom(P^{-1},P^0)/(end(P^0)F+F end(P^{-1})) vanishes. Thus it suffices to find dense orbits.

For a≤b, an open nonempty locus of F:S^a→S^b consists of split injections of free right S-modules with free cokernel, where F is extended from its entries. GL_b(S) alone is transitive on them by completing a frame. For a≥mb instead regard F as a right R-linear map R^a→S_R^b, with the target free of rank mb. Split surjections are a single GL_a(R)-orbit. Both loci are open by reduction modulo the radical of the respective local algebra, and they include elementary matrices after choosing bases.

There are two complementary matrix descriptions. Over nonempty split-injection/split-surjection loci, the pairs consisting of an injective frame and a surjective coframe with exactly its image as kernel project onto each locus. The fibres are precisely independent changes of frame by invertible domain or target matrices. Both projections are locally trivial in the Zariski topology, as one may choose a full minor after reduction modulo the radical and extend to a basis. Hence the common space gives equivalent existence of an open orbit, including after restricting the action on the middle space to any of the groups indicated below. This is only a comparison on the two dense open loci.

1. For a≥b first view F as S-linear S^a→S^b and take a frame of its kernel. Its new matrix has a rows and a−b columns over S, with left group GL_a(R) and right group GL_{a−b}(S). Transposition over S^op therefore gives the original problem on the **opposite inclusion** with parameters (a,b')=(a,a−b). This step uses no dual hypothesis.
2. For a≤mb first regard F as a split injection R^a→S_R^b, and set a'=mb−a. A frame of the cokernel is a surjection S_R^b→R^{a'}, so its coefficient matrices are Mat_{a'×b}(N) for N=Hom_{R^op}(S_R,R_R), with GL_{a'}(R) acting on the left and GL_b(S) on the right by precomposition. If N is cyclic as a right S-module then N≈S_S. Under this identification its left R-action induces an embedding ρ:R→S: left multiplication on N is faithful since N is left R-free of rank m, and End_{S^op}(S_S)≈S. The transformed coefficient problem uses ρ, which may differ from ι. When a'≤b, GL_b(S) alone already has an open orbit in Mat_{a'×b}(S): surjective row matrices are one orbit by precomposition. This dense orbit intersects the nonempty open locus of original R-cokernel frames. No further dual regularity for the new embedding ρ is required.

For m=2, every remaining b<a<2b satisfies a≥2(a−b). Use step 1 and then the outer split surjection on the opposite inclusion, whose right freeness follows from the given left freeness. For m=3 and 2b≤a<3b, step 2 gives 0<a'≤b. The remaining b<a<2b go through step 1. With b'=a−b we have a>2b'; if a≥3b' we are in an outer region, and otherwise step 2 applied to the opposite inclusion finishes. This uses the second regularity assumption on the opposite side. Thus all presentation classes are covered. The rank-two theorem (Claim 1) gives brick-finiteness. If the initial field is not algebraically closed, split localness, separate freeness, and cyclicity of the specified finite duals all persist on extension to the algebraic closure, since S_R and _R S are finite free. Brick-finiteness descends (Claim 10).

For Frobenius R choose R_R≈D(_R R) as right R-modules. Then Hom_{R^op}(S_R,R_R)≈Hom_{R^op}(S_R,D(_R R))≈D(_S S) as right S-modules. For Frobenius S the last module is right regular. Dualize the proof for the other regularity condition. In fact if both vertex algebras are Frobenius, the reflected ρ-version is again free on both sides: N left R-free gives _ρ S left R-free, and S_S≈D(_S S) then makes S_ρ right-free by Frobenius duality for R. Restriction of these identifications requires no compatibility of Nakayama automorphisms. Genuine Frobenius extensions, defined by paired bimodule isomorphisms for both duals, also meet the hypotheses even if the vertex algebras themselves are not Frobenius.

## Limitation of diagonal normal-element reduction at index three

Over algebraically closed k choose C=k[x]/x³ and V=k^d. On the right free C-module W=V⊗C define the commuting left C-action with left x=B x+D x², where B∈GL(V), D∈End(V), and x on the right is multiplication. This defines a C–C-bimodule since the indicated endomorphism cubes to zero. Let S=C⋉W with W²=0 and R=k⊕(V⊗1) (square-zero radical). The elements 1,x,x² are a basis of S over R on either side: right multiplication by powers of x gives the three independent layers of W, while applying left x and its square to V yields leading coefficients B and B² in degrees one and two. S is local; S/(rad R)S=C, and (rad R)S=S(rad R)=W. For nonzero z∈rad R=V one has zS=Sz exactly when Bz and Dz lie in kz. For instance take d=2, B diagonal with distinct nonzero entries and D interchanging the basis vectors. There is then no such z. This diagnoses the obstruction to the index-two normal-socle proof; it does not assert failure of integral coverage for the example.

In the original separate-freeness hypotheses, Frobenius of S alone suffices for the Frobenius-vertex case. Restrict the right S-isomorphism S_S≈D(_S S) to R. The left freeness _R S≈R^m yields D(_R S)≈D(_R R)^m, whereas right freeness S_R≈R^m. Krull–Schmidt cancellation gives R_R≈D(_R R), so R is Frobenius as well.

The nonnormal example above in fact **does** satisfy both cyclic-dual tests, even though neither ring is Frobenius for d≥2. Indeed the right regular socle of S is Vx²: annihilation by W first forces the C-component to vanish, since the left C-action on W is faithful, and annihilation by right x gives precisely Vx². Let f:S_R→R extract the coefficient of x² in the right-R expansion on basis 1,x,x². As x² z=(B² z)x², we have f(zx²)=B⁻²z, so f is injective on the right regular socle. The right S-linear map s↦f(s−) from S to Hom_{R^op}(S_R,R_R) therefore has zero kernel, since each nonzero right ideal meets that socle, and is an isomorphism by dimension. Dually the left socle is also Vx², since the left x on W has invertible degree-one coefficient; extracting the coefficient of x² in the left-R expansion is injective there, giving the other cyclic dual. Thus the orbit proof covers the entire displayed two-matrix family, including the example with no common invariant line.

## A positive index-three form with a serial quotient and a missing weight

Over any field put C=k[x]/(x³). Let W=k[t,u]/(t³,u³) as a vector space, with commuting left x-action by t and right x-action by u. Define S=C⋉W, with W²=0, and R=k⊕L⊂S, where
```
l₀=1_W,     l₁=t+u,     l₂=t²+u²,     L=span_k{l₀,l₁,l₂}.
```
The symbol 1_W denotes the indicated vector of W, whose square is zero in S. Both rings are split local. Projecting L modulo tW gives the basis 1,u,u², and projecting L modulo Wu gives 1,t,t². Since W is C-free on each side, these give a C-basis on each side by Nakayama. It follows that 1,x,x² form a basis of S both as a left and as a right R-module. We have S(rad R)=(rad R)S=W and S/W=C. The locally free Euler form at this single inclusion edge is 4r²+12s²−12rs, strictly positive definite. Nevertheless the matrix problem D(2,1) has no dense orbit.

Work over the algebraic closure for the orbit assertion. Apply the small-vertex split-injection/cokernel frame correspondence from step 2. Generically a pair of entries of S gives a split injection R²→S_R=R³, with rank-one free cokernel. Thus a dense orbit in D(2,1) would give a dense orbit on the space of surjective rows f:S_R→R (an open set in N=Hom_{R^op}(S_R,R_R)), under the action f↦r f(s−), r∈R^×, s∈S^×. On the nonempty open set where f(x²) is a unit, denote the residue scalars of f(1),f(x),f(x²) by a₀,a₁,a₂. The update s=c₀+c₁x+c₂x²+w, w∈W, changes these scalars, apart from the common multiplier from r, to (c₀a₀+c₁a₁+c₂a₂,c₀a₁+c₁a₂,c₀a₂). Thus the open set is invariant, and all its points can be normalized to residue triple (0,0,1) by a change rational (regular on a₂≠0) in that tuple. The remaining transformations on this slice have c₁=c₂=0 and the residue of r equal to c₀⁻¹.

Write w=Σ_{j=0}² t^j(A_j l₀+B_j l₁+C_j l₂). On the normalized slice, since f is right R-linear and the L-elements square to zero, f(w) has L-coordinates (A₂,B₂,C₂). Right multiplication by x on W is multiplication by u. The identities
```
u l₀=l₁−t l₀,       u l₁=t l₁+l₂−2t²l₀,       u l₂=t²l₁
```
give the L-coordinates of f(wx) as (−A₁−2B₀,A₂+B₁+C₀,B₂). The residual radical part of r does not affect f(1) or f(x), because these have zero residues. Hence a change on the normalized slice adds c₀⁻¹f(w) to f(1) and c₀⁻¹f(wx) to f(x). The coefficient of l₂ in f(x) minus the coefficient of l₁ in f(1) is invariant under every such change. It takes every value on the slice. Applied after the rational normalization it gives a nonconstant rational invariant on the full dense open set, precluding a dense orbit there. The argument works in characteristic two as well.

For the small-to-large arrow and finite left modules with P_v=Ae_v, the relevant presentations P_S→P_R² have row matrix in D(2,1), so 2[P_R]−[P_S] is missing. A presilting representative of this class over the original field would remain presilting after scalar extension by the two-term Hom calculation. Thus the same weight is missing over every field. This example shows why strict positivity and even the serial residue S/(rad R)S at the rank-three extension do not suffice once the cyclic-dual or comparable hypotheses are omitted.
