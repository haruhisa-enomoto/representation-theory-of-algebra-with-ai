# Higher Serre returns: a five-pair discriminator and tensor-composition boundary

Date: 2026-10-10T00:05:31+09:00
Agent: /root/cotilting_construction; assembled by /root.
The computation started on2026-10-09 and completed on2026-10-10 (Asia/Tokyo).
Status: `proved/agent`, using the exact finite computational certificate
below; not independently audited or owner-checked.
This note continues claim30 for the fixed ordinary25-dimensional rational
Liu–Shen source. It does not assume an unrestricted pattern from finitely
many Serre powers.

Outcome: the five-pair test is complete. Both U_3 and U_(-2) are
conservative. Thus the844-dimensional ordinary algebra Lambda_3 in
claim30 cannot have exactly one finite regular injective dimension.
The result does not determine whether both are finite or both infinite.
No uniform assertion for m≥4 is made.

## Conventions and prior inputs

Use D=Perf(A-left), T=E⊕F⊕G, B=thick(T), P=B^⊥, j:P→D, r=j^R,
and S=S_D as in the canonical note
`2026-10-09-233740-phantom-projectors-and-two-serre-twist-boundaries.md`.
In particular B is modeled by the formal dg algebra B_dg=R⊕J, where
R=k³, J is in degree2, J²=0, and arrow multiplicities are5,31,7.
For d≥1 write

    N_d=RHom_A(T,S^(-d)T).

Its left B_dg action is induced on the target and its right action is by
precomposition on the source. We display its entries with source E,F,G
as rows and target E,F,G as columns. Prior exact evidence gives N_1 pure
in cohomological degree4 with full positive matrix

    [[100,288,1647],[23,67,384],[4,13,76]].

## One row and one column suffice

The nine-entry purity condition used for N_1 can be weakened. Suppose some
row N_d e_i is pure in a single degree and is nonzero at every left vertex.
It is formal as a left B_dg-module with zero radical action. Indeed a
minimal higher operation with n≥1 nonidentity inputs has degree1−n;
degree-two inputs would raise the module degree by n+1, which is absent.
Thus this row is a shifted direct sum containing every simple left
R-module. If M⊗^L_(B_dg)N_d=0, its e_i-component vanishes; hence
M⊗^L_(B_dg)R=0. The triangle J→B_dg→R and J²=0 then give M=0.

Dually, if some column e_jN_d is pure in a single degree and is nonzero
at every right vertex, RHom_(B_dg)(M,N_d)=0 implies RHom(M,R)=0,
then RHom(M,B_dg)=0 and M=0 for perfect M. The degrees of the chosen
row and column need not be equal. No purity assertion on the other four
entries is required.

These two tests imply, respectively,

    P ∩ S^(-d)B=0,      P ∩ S^(d+1)B=0.

The first follows from the tensor model for RHom(T,S^(-d)X), X∈B.
The second follows by Serre duality from RHom(X,S^(-d)T).
Consequently U_(d+1)=rS^(d+1)j and U_(-d)=rS^(-d)j are conservative.
For F_(d+1)=jrS^(d+1), its right-adjoint return is
U_(-d)S_P^(-1), also conservative. Both kernel filtrations stabilize at
the first power. The actual-adjunction stabilization lemma in the prior
note therefore implies that either eventual adjunction test forces the
other. Claim30 then excludes Lambda_(d+1) as a GSC counterexample.
This conclusion does not decide whether its two regular dimensions are
finite or infinite.

## The d=2 test without large second inverse-Serre modules

The rational QPA computation here establishes

    SX=M_X[2],       S^(-1)Y=N_Y[−2],

for X,Y∈{E,F,G}, with ordinary modules of dimension vectors

    M_E=(119,50,12), M_F=(28,12,3), M_G=(6,3,1),
    N_E=(2,5,12),    N_F=(4,12,33), N_G=(21,66,187).

The N_Y concentration was also proved in the prior finite computation.
Here their actual matrices are retained, together with the M_X matrices.
Positive concentration is checked by computing Hom(X,P_i) and Ext¹(X,P_i)
for all nine pairs and finding zero; Ext² is recovered from the checked
projective resolutions. The actual M_X is the kernel after applying
Nakayama to the last projective-resolution map. The actual N_Y is the
cokernel after applying opposite Nakayama to the final injective-resolution
map. Thus no inference from dimension vectors alone defines these modules.

Serre equivalence gives

    RHom_A(X,S^(-2)Y)
      ≃ RHom_A(SX,S^(-1)Y)
      ≃ RHom_A(M_X,N_Y)[−4].

It is enough to compute the five pairs with X=G or Y=E. Vanishing of
Ext⁰ and Ext¹ in these pairs makes the chosen row and column pure in
degree6. Their Ext² values from the ordinary Euler form are

    (G,E):243, (G,F):696, (G,G):3976, (F,E):1224, (E,E):5248.

The first two triples were computed directly over Q and were (0,0,243)
and (0,0,696). Hom(M_G,N_G)=0 was also computed over Q. The direct Rust
Ext¹ routine for that third pair reached the32GiB memory guard while
attempting a25,055,686,656-byte allocation; it produced no Ext¹ result.
The owned process was stopped. This resource event is not mathematical
nonvanishing or a completed pair. The remaining three pairs were completed
by the exact prime-reduction certificate below. GAP/QPA over F_101 returned
(0,0,3976), (0,0,1224), and (0,0,5248) for (G,G),(F,E),(E,E), respectively.
Therefore every required rational vanishing holds, and the conservative-
return criterion excludes Lambda_3. All owned processes have finished or
were stopped.

## Why prime reduction certifies the required rational vanishing

All six modules above are first constructed over Q. Their complete rational
arrow matrices are recorded in `higher_serre_modules.json`. Choose p=101.
Every denominator in that file is prime to101, as checked by the serializer
and listed in `higher_serre_specialization_manifest.json`.
Use the local coefficient ring O=Z_(101). The seven relation vectors of A
have rank7 modulo101, equivalently the checked QPA algebra over F_101 has
dimension25. Hence a7×7 minor is a unit in O. The length-two relation
quotient is free of rank13 over O; together with the three idempotents and
nine arrows this proves A_O is free of rank25, with the same path-space
basis ranks over Q and F_101. There are no paths of length three.

The saved matrices define O-free representations and satisfy the defining
relations in O; reduction is checked again by GAP/QPA's module constructor.
For two such modules M,N, the bound-quiver Hom/Ext¹ complex has finite-free
terms

    C⁰=⊕_vertices Hom_O(M_i,N_i),
    C¹=⊕_arrows Hom_O(M_source,N_target),
    C²=⊕_seven relations Hom_O(M_1,N_3).

Its first differential is the commutator with arrow actions, and the
second linearizes the seven quadratic relations. This computes Hom and
Ext¹ after either base change: equivalently, a module extension is given
by its off-diagonal arrow matrices satisfying the linearized relations,
modulo the vertexwise changes of splitting. Thus no implementation of
this complex in scratch code is needed; the actual dimensions are obtained
from GAP/QPA's HomOverAlgebra and ExtOverAlgebra.

The ranks of these two matrices over Q are at least their ranks over F_101.
Their compositions vanish over O. If both H⁰ and H¹ vanish modulo101,
rank(d⁰)=dim C⁰ and rank(d⁰)+rank(d¹)=dim C¹ there. The rank inequalities,
together with d¹d⁰=0, force both equalities over Q as well. This proves
the required simultaneous rational Hom/Ext¹ vanishing. The argument does
not infer arbitrary higher Ext behavior by specialization.

After that vanishing, Ext² over Q follows from gl.dim A≤2 and the exact
Euler form

    χ(M,N)=m1*n1+m2*n2+m3*n3−4*m1*n2−5*m2*n3+7*m1*n3.

## Why the verified N_1 cannot simply be tensor-iterated

There is a natural composition morphism

    N_1 ⊗^L_(B_dg) N_1 → N_2.

Its source has cohomology only in degrees≥8. This follows directly from
the normalized bar complex: N_1 has degree4 on both ends and each radical
factor J[1] has degree1. But S^(-2)T has cohomology in degrees0..4 and
gl.dim A≤2, so N_2 has cohomology only in degrees0..6. The composition
map is therefore null even as a dg/A∞ bimodule morphism. To see that this
is stronger than forgetting actions, pass to strictly unital minimal
models: an n-input component of such a morphism has degree−n, while its
degree-two arrow inputs raise the source degree by2n. Its output would
have degree≥8+n, outside the target support.

Likewise the natural r-fold composition N_1^⊗r→N_r is null for every
r≥2: the source starts in degree4r, while the target ends at2r+2, and
4r>2r+2. Thus tensoring the verified semisimple N_1 does not compute the
higher inverse-Serre bimodule or propagate its conservativity.

The missing term is an actual phantom contribution. Let i:B→D and let ρ
be its right adjoint; let l be the left adjoint of j. The decomposition
triangle iρ→Id→jl, applied to S^(-1)T and then to RHom(T,S^(-1)(−)),
gives a triangle of B_dg-bimodules

    N_1⊗^L_(B_dg)N_1 → N_2
      → RHom_A(T,S^(-1)j l S^(-1)T).

The first map is zero by the degree argument. Therefore the last term
splits as N_2 ⊕ (N_1⊗^L_(B_dg)N_1)[1]. This locates the extra higher
return in an explicit phantom passage; it does not impose vanishing or
conservativity on N_2 by itself.

## Reproduction and status

The tracked [computation manifest](../../../results/gorenstein-symmetry-counterexample/liu-shen-higher-serre.md) gives durable paths, full regeneration commands and the archived inputs. The original scratch filenames below name members of that archive. Source construction and exact
first-pair computations use qpa-rust0.1.0 through Python `qpa`.
The finite-field fallback uses original GAP/QPA1.36. Both appropriate
preflight profiles passed in this continuation.

The actual matrix bundle SHA256 is
`d011cf6373d12a095bb499984b95c6ef0d89ae886bb13170c589b6012ae2a9bf`.
The GAP serializer does not perform module operations: it only reduces
the saved rational coefficients and calls QPA.

The finalized default of the first program constructs and saves all six
rational modules and computes only the two small rational pairs. It also
writes the separate shifted-module construction record. Its explicit
`--build-only`, `--load-modules`, and `--pair` options support targeted
replay. It no longer attempts the memory-heavy third rational pair by
default. The GAP serializer's `--run` option records the complete log,
sets the32GiB process guard and verifies the terminal completion marker.
These orchestration edits were made after completion; no completed
mathematical scope was rerun merely to exercise the revised defaults.
In the actual discovery run, the two rational results were persisted in
`higher_serre_five_pairs.json` before its third pair reached the guard.
The GAP command's output was captured in `higher_serre_pending101.log`.
The completed finite-field job had observed resident memory around3.2GB;
its process guard was32GiB and GAP workspace limit24GiB.

The promoted `record_liu_shen_higher_serre.py` checks and consolidates the existing
rational pair output, rational shifted-module construction, denominator
manifest and completed GAP log. It performs no new module calculation.
Its output is `higher_serre_five_pair_certificate.json`, SHA256
`4c0f8587f1ab76c56813f8ec13fb104db7c65c75e88e340d8b69b9ca019a7a3f`.
That certificate covers precisely the chosen sourceG row and targetE
column of N_2. The other four entries were not computed.

No uniform result for m>=4 follows from this five-pair certificate.

## Canonical implications

The ordinary844-dimensional Lambda_3 satisfies GSC. Its two regular
injective dimensions are not assigned finite or infinite values here.
The original fixed-source family remains open for m>=4. Tensor iteration
of the first inverse-Serre bimodule cannot establish higher purity.
