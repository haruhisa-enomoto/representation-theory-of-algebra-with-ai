# Moving the twist to induction: a symmetric core and a cancellation obstruction

Date: 2026-10-10T13:21:51+09:00
Agent: /root
Status: proved/agent for the construction and obstruction; verified-computationally for the finite modules in the linked manifest

## Result and scope

Kitamura's method of twisting derived induction works with our tensor-first
200-dimensional core, without using his 400-dimensional algebra. Over Q put

    B=C⊗C,             E=B⋉DB,

where C is our ten-dimensional seed at q=2. This E is symmetric. Using the
existing relative complex and two branches gives an ARC algebra of dimension
11296 with a displayed 164-dimensional witness. Its symmetric trivial
extension has dimension 22592 and gives Tachikawa II. These are the unreduced
construction sizes, not improvements over the standing 7708/110 ARC record.

Two twists admit the lifting argument:

    θ=β⊗β,
    ρ=(β⊗1)∘s,          where s interchanges the factors.

Here β(x)=−x, β(u)=u and β(t)=−t. Both extend to E by the contragredient
action on DB. The second twist has order four and exchanges ef and fe.
It was tested because it removes the elementary same-vertex socle obstruction
to projective cancellation in the mixed rows. A stronger test excludes that
cancellation as well.

More generally, for this fixed symmetric E and relative complex, every
right automorphism twist of the minimal kernel has dimension 10496, and
every extension of it by the two scaling regular bimodules is projective-free
as an E-bimodule. This includes twists for which evaluated branch lifts have
not been established. It is an obstruction for the specified construction,
not for all uses of Kitamura's method, different relative complexes, or
further nonprojective quotients.

The owner authorized this bounded attack on the method. There was no Lean
compilation, GAP computation, manuscript edit, or independent proof audit.
Mathematical modules are left modules; the finite row calculations use right
modules and traversal-order paths. D means Q-linear duality; stable [1]
means cosyzygy. The reader is assumed to know stable categories and complete
resolutions. The [computation manifest](../../../results/auslander-reiten-counterexample/symmetric-induction-twists.md)
separates the finite checks from the all-degree argument.

## 1. The ordinary symmetric core and its presentation

The existing [tensor-first construction](2026-10-09-094049-tensor-first-tachikawa-core.md)
uses E_tw=B⋉(DB)_θ. In the present construction the dual ideal is untwisted.
The vertices, thirteen arrows and first 21 relations are unchanged. With
w the extra loop at ee, the last five relations become

    w²=0,
    w x_i−2 x_i w=0,                         i=1,2,
    u_i t_i w−2 w u_i t_i+6 x_i w=0,         i=1,2.

Here x_i,u_i,t_i are the coordinate arrows at the other e vertex, as in the
cited presentation. Python QPA checks dimension 200, dual-degree counts
100+100, Loewy length 10, and Cartan matrix

    G=[[32,16,16,8],
       [16,16, 8,8],
       [16, 8,16,8],
       [ 8, 8, 8,8]].

The identification with the ordinary trivial extension follows directly by
undoing a graded twist. Give E degree zero on B and degree one on DB. Extend
θ to the automorphism Θ of E. For homogeneous a define

    a*b = a Θ^(deg a)(b).

Associativity follows by expanding both bracketings. The B–DB product is
unchanged, the DB–B product becomes the right θ-twist, and DB²=0. Thus this
graded multiplication is exactly E_tw. Also Θ(w)=w. Transforming words in
the old presentation therefore changes the sign of every x or t occurring
after an odd number of w's, giving precisely the relations displayed above.

This explains why the small resolution dimensions need not change. For a
graded right E-module M, put m*a=m Θ^(deg m)(a) on homogeneous elements.
This is an exact equivalence of graded module categories, preserving the
underlying graded vector space and vertex dimensions. It preserves minimal
projective covers and injective envelopes after forgetting the grading:
graded indecomposable projectives and injectives become the corresponding
shifted ones, while radical and essential-socle conditions are preserved.
All seed modules below lie in degree zero; their induced resolutions have
degree-zero maps. Their induced cokernels and minimal cosyzygies consequently
have the same dimension vectors for E and E_tw. This argument concerns these
graded constructions; it does not assert an ungraded Morita equivalence.

## 2. All-degree input with the twist moved to induction

Let X be the ff-simple. The inherited seed calculation gives

    Ext_B^i(X,X)=0 for i>0,
    RHom_B(X,B)=DX in degree 4,
    pd_B DB≤4 on both sides.

The ordinary trivial extension therefore has the coefficient triangle

    X[4] → J=E⊗_B^L X → X --τ→ X[5],

and the same long exact sequence argument as in the tensor-first note gives
Ext_E^*(X,X)=Q[τ], |τ|=5. Symmetric stable duality supplies complete groups
Q in degrees 5m and −5m−1, m≥0, and zero otherwise. Scaling DB by H acts
with weights H^(−m) and H^(m+1), respectively. There is one dual summand,
so the negative exponent is m+1, not the m+2 in the 400-dimensional source.

For either automorphism ψ∈{θ,ρ}, let

    I_ψ=st((E⊗_B^L E)_ψ),             Y_ψ=I_ψ[−1].

The automorphism fixes the character X. Thus evaluation of the right twist
on X is unchanged. The degree-five triangle and its complete multiplication
maps give

    stableHom_E(X,Y_ψ X[a])=Q for a=−3,0, and zero otherwise.

The side-projective representatives exist by the same two-sided
projective-dimension bound four and finite cosyzygy argument.

The lifting step is Kitamura's twisted-induction method, with B=C⊗C and
the smaller E. Its source locators are Sections 4–6 of the manuscript pinned
in the [comparison note](2026-10-10-125227-kitamura-characteristic-zero-comparison.md).
The character map B_ψ→DB does not factor through a perfect B-bimodule.
Indeed the reduction from a perfect factorization to add(DB⊗B) would make
its value at p=ff a trace tr(L_d R_p ψ⁻¹). That trace vanishes, whereas
the character map has value one at p.

For θ the trace is a product of the seed identities

    tr(L_a R_f β)=0,                 a∈C.

For ρ, use ρ⁻¹=(1⊗β)∘s. For d=a⊗b the trace is

    tr(((L_a R_f)⊗(L_b R_f β))s)
      =tr(L_ab R_f β)=0.

Pure tensors span B. This proves the required trace vanishing for both
twists; it is not inferred merely from trace zero of the automorphism.

Restriction of an E-bimodule perfect factor to B remains perfect, by the
same side projective-dimension bounds. Twisted multiplication followed by
the character gives I_ψ→S, where S=Hom_Q(X,X). The socle inclusion
S→U_H, U_H=E_(σ_H), sends 1 to the character in DB. A vanishing stable
composite would yield precisely the forbidden B-factorization. Symmetric
stable duality over E^e and the stable tensor–Hom adjunction therefore give
ordinary maps U_H→Y_ψ with nonzero evaluated degree-zero class, for every
H≠0. This is the source's lifting argument with its hypotheses checked for
the smaller core; the argument does not assume that every stable map on X
already lifts to a bimodule map.

## 3. Relative compression and exact dimensions

Retain the complex from the [periodic relative construction](2026-10-09-160349-arc-below-ten-thousand.md):

    L=[Ce⊗_(Q[x]/x²)eC → C],
    I'_ψ=(E⊗_B^L (L⊗L)⊗_B^L E)_ψ.

The map B→L⊗L evaluates to the identity on X. Right twisting preserves
this identification. Compose the branch lifts with I_ψ→st(I'_ψ) and
choose the projective-free, side-projective representative V_ψ of
st(I'_ψ)[−2]. The degree-seven cokernel followed by five minimal
cosyzygies gives such a representative exactly as in the cited note.

Before the right ψ-twist, the four projective-free right rows G_i are
determined by the same modules N_i and shifts d_i:

| i | N_i | d_i | dimvec G_i | soc G_i |
| --- | --- | ---: | --- | --- |
| ee | M⊗M | 2 | (2,2,2,2) | (0,0,0,1) |
| ef | M⊗s | 1 | (16,14,16,14) | (0,0,1,2) |
| fe | s⊗M | 1 | (16,16,14,14) | (0,1,0,2) |
| ff | s⊗s | 0 | (48,32,32,18) | (1,2,2,0) |

Here M=fC/nfC, n=tu/3, is a right module, and s is the right f-simple.
Each row represents (N_i⊗_B^L E)[d_i−2]. QPA verifies projective prefixes
of lengths 6,7,7,8 and five essential injective embeddings for each row.
For the actual twisted kernel the row is (G_i)_ψ. Twisting preserves total
dimensions and projective-freeness. The projective-summand lemma identifies
these small projective-free rows with the actual rows of V_ψ, rather than
just their stable classes. Left projectivity now gives

    dim V_ψ =72·8+48·60+48·60+32·130=10496.

For normalized branches H=2,4, realize the lifted maps as an extension

    0→V_ψ→F_ψ→U_2⊕U_4→0.

Thus dim F_ψ=10896 and dim Λ_ψ=dim [[E,0],[F_ψ,E]]=11296.
The evaluated kernel and branch maps give exactly the old comparison
determinants 4^(−m)−2^(−m), m≥1, and 4^(m+1)−2^(m+1), m≥0. At the
two exceptional degrees the same surjection and injection apply. The
triangular cone is totally acyclic and its complete self-Ext is Q in
degrees −1 and 0 only. Its upper component X ensures nonprojectivity.
This proves ARC and the ordinary symmetric-trivial-extension transfer.

For completeness, V_ψ X has dimension vector (48,32,32,18). This follows
from the computed corner matrix G H for the untwisted kernel and right
projectivity; all ψ fix X. Thus F_ψ X has dimension 132. The cone module

    Z=(X,(F_ψ X⊕Ep)/im(v,−j),inclusion)

has dimension 1+132+32−1=164. These final matrices are not materialized.

## 4. Why signed interchange does not supply the hoped-for reduction

For ψ=θ the right twist fixes all vertices. The diagonal entries of the
socle table are zero, so the old same-vertex argument excludes projective
summands in every F_θ, independently of the two extension classes.

For ψ=ρ the mixed columns are interchanged. The two mixed rows become

    (G_ef)_ρ: dimvec (16,16,14,14), socle (0,1,0,2),
    (G_fe)_ρ: dimvec (16,14,16,14), socle (0,0,1,2).

The same-vertex socle is now nonzero. If one projective bimodule
Ee_i⊗e_iE could split off at each mixed vertex, it would remove
2·48²=4608 dimensions and give 11296−4608=6688, below the standing record.
This was a candidate cancellation mechanism, not a constructed counterexample.

The finite test computes the minimal cosyzygies of those two rows:

| Row | Cosyzygy dimension vector | Socle | Top | Rank vector of socle→top |
| --- | --- | --- | --- | --- |
| ef | (16,16,10,10) | (0,2,0,1) | (0,1,0,2) | (0,0,0,0) |
| fe | (16,10,16,10) | (0,0,2,1) | (0,0,1,2) | (0,0,0,0) |

Thus neither cosyzygy has any simple direct summand. The following elementary
lemma closes the candidate for every branch choice, without computing the
large extension. If G is projective-free over a selfinjective algebra and
Ω⁻¹G has no summand S, every extension 0→G→T→S^r→0 is projective-free.
Indeed a projective summand of T would have to be P(S); its intersection
with G is rad P(S). Extend the identity rad P(S)→P(S) across G by
injectivity. Its image cannot leave rad P(S), since otherwise it surjects
onto P(S), splitting a projective off G. It therefore retracts G onto
rad P(S). A minimal cosyzygy would then have S as a summand, a contradiction.

Apply the lemma to the two mixed rows of F_ρ. The ee and ff rows still
have zero same-vertex socle and satisfy the easier obstruction. The
projective-summand lemma for side-projective bimodules now shows that F_ρ
is projective-free. The proposed dimension 6688 is not realized this way.

This actually covers every automorphism twist of the fixed kernel.
An automorphism of E preserves the dimensions 72,48,48,32 of projective
covers, so fixes the ee and ff simple types and can only permute the two
mixed types. Untwisting the two computed cosyzygies shows that the original
mixed cosyzygies have no simple summand at any vertex. This property
survives every automorphism twist. The ee and ff socle obstructions survive
as well. Consequently every extension by U_2⊕U_4 is projective-free for
every such twist, whether or not that twist supplies the required branch lifts.

## Canonical implications

The method has been adopted successfully on the smaller symmetric core.
The standing dimensions remain ARC 7708/110 and Tachikawa II 15416/1196.
Moving the twist alone does not improve the fixed relative construction,
even when it permutes the mixed vertices and the branch maps are allowed
to vary. This does not exclude a different relative bimodule complex,
nonprojective compatible quotients, or a different reduction after a corner.
No transfer of the existing 1980-dimensional quotient to this new family
is asserted here, and no minimum or formal-verification claim is made.
