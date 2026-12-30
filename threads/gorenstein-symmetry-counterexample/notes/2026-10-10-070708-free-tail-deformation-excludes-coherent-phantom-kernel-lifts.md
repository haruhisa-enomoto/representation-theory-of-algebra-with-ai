# Free-tail deformations obstruct coherent undoubled phantom lifts

Date: 2026-10-10T07:07:08+09:00
Agent: /root; constructing proof by /root/regular_ext_construction

Constructing agent: /root/regular_ext_construction.
Status: proved/agent; not independently audited or owner-checked.
No algebra-engine computation, expanded endomorphism algebra, or data output.

## 1. The new conclusion

Let E be the smooth proper dg coefficient of the m=0 Liu–Shen phantom
over k=Q, and let Δ=Δ_E be its diagonal, viewed as a right module
over D=E^op⊗E. Let S=k⟨u,v,t⟩→R be the fixed recursive coordinate
quotient, and r_n=α^n(1−uv−vu).

There is no K∈Perf(S⊗D) with

    K⊗_S^L R ≅ (r_nR)⊗Δ[s]                               (1)

for any n≥0 or any cohomological shift s. Thus the class cancellation
K₀(Perf D)=0 does not by itself enable the requested direct undoubled
lift with the entire right E action retained.

More generally, for every map π:C→R from a finitely presented ordinary
algebra there is N such that (1), with S replaced by C, is impossible
for all n≥N. The statement includes arbitrary finite perfect twisted
complexes and actual differentials. It is not restricted to a two-term
model or a globally split odd double.

For the fixed150-dimensional encoder, this excludes a perfect kernel
lifting F_n⊗Id_(Perf E). It does not exclude a preimage of the individual
underlying object F_n⊗E without a coherent input E action. That latter
problem remains open here.

## 2. The coefficient input and its exact source

The only special properties of the diagonal needed are

    Hom_D(Δ,Δ[i])=0 for i<0,        End_D(Δ)=k.              (2)

Indeed RHom_D(Δ,Δ) is the Hochschild cochain algebra of E. For the
fixed m=0 phantom, the source theorem states

    HH^j(E)=0 outside 0≤j≤5,        HH^0(E)=k.

The exact source is Liu–Shen, arXiv:2609.27191v1, local
`references/items/arxiv/2609.27191v1/source/draft5.tex`, main theorem
`theorem-main`, lines 100–119, specifically its m=0 clause. This is
the already adopted source input, not a new independent proof audit.
The identification of the coefficient with the admissible phantom and
its smoothness/properness are the same as in canonical claim29.

No identification of Hochschild classes with object-evaluation classes
and no formality of E or of its Hochschild cochains is assumed.

## 3. An intrinsic Grothendieck-group detector

Let T be a nonzero object of an enhanced k-linear triangulated category,
and suppose Hom(T,T[i])=0 for i<0 and End(T)=k. Then [T] has infinite
order in K₀(thick T).

Here is a detector that does not replace an actual dg algebra by its
cohomology without higher products. Put A=RHom(T,T), and choose its
strictly unital minimal A∞ model H=H^*(A). Such a model is obtained by
choosing a contraction of the underlying complex onto its cohomology
over the field, preserving the unit, and transferring multiplication.
The transferred operations m_j have degree 2−j and retain the strict
unit. In the present case H is concentrated in nonnegative degrees
and H^0=k·1.

Projection H→H^0=k is a strict A∞ augmentation. For inputs of strictly
positive degree, the output degree of any m_j is at least

    j+(2−j)=2.

If a unit occurs, strict unitality kills every operation except m₂,
which has the usual scalar multiplication. These two observations
verify every augmentation identity, including the higher operations.

Consequently derived tensor with the augmentation module defines an
exact functor

    Perf(H)→Perf(k).

It preserves finite complexes and retracts and sends the regular
module to k. Under the enhanced Morita equivalence
thick(T)≃Perf(A)≃Perf(H), the resulting Euler-characteristic map

    K₀(thick T)→Z

sends [T] to 1. This proves the assertion. In particular no positive
multiple of [T], and no shift of such a multiple, is zero.

Applied to T=Δ, this is compatible with K₀(Perf D)=0: the inclusion
thick(Δ)→Perf D kills the intrinsic class. The intrinsic and ambient
Grothendieck groups cannot be interchanged.

## 4. A perfect one-parameter family cannot jump from zero to T

Let D be a proper dg algebra, let T∈Perf(D) satisfy the intrinsic
detector of Section3, and let

    V∈Perf(k[z]⊗D).

There cannot be distinct a,b∈k with

    V⊗_(k[z])^L k_a ≅ T^⊕m[s],       m>0,
    V⊗_(k[z])^L k_b =0.                                   (3)

The proof keeps the actual maps and compactness throughout.

First, properness of D implies that V is perfect after forgetting to
k[z]: the regular k[z]⊗D has finite perfect underlying k[z]-complex,
and this property is preserved by finite cones and retracts. The zero
fiber at b therefore forces its generic fiber to be zero. For example,
the cohomological support of a perfect k[z]-complex is closed, so a
nonzero generic fiber would force every closed fiber to be nonzero.

Since V is compact as a k[z]⊗D-module, localization of the central
k[z]-action gives

    Hom(V,V)⊗_(k[z]) k(z)
       ≅ Hom(V,V⊗_(k[z]) k(z))=0.

Thus some nonzero polynomial f(z) annihilates Id_V in the derived
category. It must vanish at a because the a-fiber in (3) is nonzero.
Write f(z)=(z−a)^q g(z), q≥1, g(a)≠0. The Chinese remainder
idempotents in k[z]/(f) act on V and split in the idempotent-complete
perfect category. They give

    V≅V_a⊕V',
    (z−a)^q Id_(V_a)=0,        g(z) Id_(V')=0.

The a-fiber of V' vanishes because g(a) is invertible there. Hence the
a-fiber of V_a is precisely T^⊕m[s].

Forget the polynomial action and write W for the resulting D-object.
The actual multiplication map ξ=z−a:W→W satisfies ξ^q=0 in D(D), and
the two-term resolution of k_a gives a distinguished triangle

    W --ξ→ W → T^⊕m[s] → W[1].                            (4)

The nilpotent-cone lemma puts W in thick(T): repeated cone-composition
triangles put Cone(ξ^q) in thick(Cone ξ), while ξ^q=0 gives
Cone(ξ^q)≅W⊕W[1]. Thus W is a retract of an object in thick(T).
This also proves W is perfect over D, without assuming that a
forgetful functor preserves arbitrary perfect polynomial modules.

Now (4) is a triangle entirely inside thick(T), so

    (−1)^s m[T]=[W]−[W]=0 in K₀(thick T),

contradicting Section3. This proves the family obstruction. The
nilpotence used here is actual nilpotence of the central endomorphism
in the derived category, obtained by compact localization; it is not
an inference solely from its action on underlying cohomology.

## 5. The actual finite coordinate deformation for the free algebra

Assume a K as in (1) exists. Use the finite coordinate triples
(u_j,v_j,t_j) of R and the representations

    θ_j:S→M_(2^j)(k[z]),
    u↦zu_j,       v↦zv_j,       t↦zt_j.

There are no relations in S to check. Tensoring K with the column
k[z]^(2^j), with this left S action, gives a perfect k[z]⊗D-module
V_j. Indeed the regular S⊗D goes to a finite free sum of k[z]⊗D,
and finite cones and retracts remain perfect.

The z=1 fiber is the derived tensor of (1) with Y_j and therefore

    (V_j)_1 ≅ Δ[s] if j=n, and 0 otherwise.                (5)

The z=0 representation is 2^j copies of the coordinate-zero module
Y_0. Consequently

    (V_j)_0 ≅ Δ^⊕(2^j)[s] if n=0, and 0 otherwise.         (6)

For n≥1, choose j=n. Equations (5)–(6) give one fiber Δ[s] and another
fiber zero, contradicting Section4. For n=0, choose j=1. The two
fibers are Δ^⊕2[s] and zero, giving the same contradiction.

This proves (1) impossible for every n, with an explicit polynomial
family in matrices of size 2^n for n>0, or size2 for n=0. These
matrices are used theoretically; no large allocation is needed.

## 6. Uniform version for every ordinary finitely presented cover

Use the fixed factorization C→A_N→R proved in
[the corrected-cover theorem](2026-10-10-070547-corrected-corner-lifts-and-uniform-perfect-depth.md), Section3.
Derived extension of a perfect C⊗D-kernel to A_N⊗D remains perfect.
Project to the free-tail factor M_(2^N)(S)⊗D. Apply the entrywise
polynomial representation

    M_(2^N)(S)→M_(2^(N+j))(k[z]),
    f(u,v,t)↦f(zu_j,zv_j,zt_j)

to this perfect tail coefficient. Tensoring with the matrix column
again gives a perfect k[z]⊗D-family. Equivalently one may first use
the usual matrix Morita equivalence and then the construction of
Section5.

If the R-output is (r_nR)⊗Δ[s] with n≥N, its coordinate N+j fibers
are Δ[s] at j=n−N and zero at all other j≥0. The outer 2^N indices
are retained in the matrix Morita equivalence. At the zero free
triple, the subsequent size-2^j representation is a direct sum of
2^j copies of coordinate N.

Thus the same two choices as Section5 give a family with fibers
Δ[s] and zero when n>N, or Δ^⊕2[s] and zero when n=N. Section4
excludes both. This proves the uniform n≥N version.

The argument does not constrain the finitely many scalar matrix
factors at depths n<N. These are exactly where the finite-set
relation-cleared construction can place its chosen idempotents.

## 7. Consequence for the fixed150 encoder, and remaining object scope

The fixed encoder of canonical claim29 first inverts the
identity-labelled arrow of the four-arrow Kronecker algebra C₆.
This gives the free algebra S, up to the indicated module-handedness
and two-object Morita presentation. It then uses S→R and the fully
faithful graded induction from R. This factorization is described in

`threads/gorenstein-symmetry-counterexample/notes/2026-10-10-065047-undoubled-phantom-lifts-in-finite-ordinary-enlargements.md`,
Section7, and its original actual kernel is in
`2026-10-09-233740-phantom-coefficients-and-finite-euler-invisible-encoding.md`,
Section3.

Here is the exact projection, retaining the input E action. Use the
left-module convention of that source paragraph. Let U be its
(E,A₂₅)-bimodule implementing the compact-preserving phantom
projection r, and define the universal (S,C₆)-bimodule V₆ by

    V₆e₀=V₆e₁=S,
    its four arrow maps: right multiplication by 1,u,v,t.

This is the explicit two-row bimodule for inverting the first arrow.
It sends both C₆-projectives to the free left S-module. The original
encoding bimodule satisfies

    M₆=P⊗_S V₆,

with all four arrow maps identical to the source maps. We do not need
to replace S→R by a homological localization in this identity.

Suppose a:Perf(E)→Perf(D₁₅₀) is represented by a perfect
(C₆⊗A₂₅,E)-kernel W and has an enhanced isomorphism

    L a ≅ F_n⊗Id_(Perf E).

Apply the actual kernel

    K=(V₆ external-tensor U)⊗_(C₆⊗A₂₅)^L W.                (8)

It is a perfect (S⊗E,E)-kernel. To check compactness, apply (8) to
the regular generator with its input E^op factor: V₆ is a finite
free left S-module, and U=r(A₂₅) is a perfect left E-module. Finite
cones and retracts then verify the claim for every W. The right E
action has never been forgotten.

The assumed enhanced identity gives the isomorphism of graded
(P⊗E,E)-kernels

    P⊗_S^L K ≅ (P r_n) external-tensor Δ.                  (9)

All internal degrees of K are zero. Taking internal degree zero in
(9) is exact and gives

    R⊗_S^L K ≅ (R r_n) external-tensor Δ,                  (10)

because P₀=R. Derived tensor can be computed on a perfect S⊗E^e
model of K, so the component calculation applies termwise. Thus
(10) is exactly the forbidden lift (1) in left-module notation.
The proof of Sections4–5 is unchanged on passing to opposite
algebras: use the coordinate row modules in place of the columns.

Consequently no such coherent kernel lift exists for the unchanged
fixed150 encoder, for any n. This argument specifies the actual
projection and coefficient action; it does not infer it merely from
the dimensions of the source and target objects.

By contrast, a preimage only of F_n⊗E as an object does not carry the
coherent input E action. Its natural coefficient is E rather than
E^e with target Δ. The category thick(E)=Perf(E) has K₀=0, so the
intrinsic detector in Section3 is not available for that object.
This note makes no claim that those individual object preimages are
impossible. Neither does it construct one.

The finite-set ordinary enlargements remain valid. Their defining
relations can disconnect the relevant representation loci, and the
free scaling deformation θ_j need not respect those relations. They
can place the chosen witnesses before their finite factorization
depth, consistently with Section6.

## 8. Remaining construction boundary

The global Euler obstruction is still absent from the phantom
coefficient. The new obstruction instead comes from an actual
one-parameter degeneration and the smaller subcategory generated by
the diagonal. It prohibits the coherent direct lift through this
free-algebra quotient; it does not prohibit changed finite diagram
relations, a different finitely presented source, or a finite return
whose localized output is not the exact diagonal coefficient.

No reset endofunctor, eventual adjunction test, or GSC counterexample
is constructed or claimed.
