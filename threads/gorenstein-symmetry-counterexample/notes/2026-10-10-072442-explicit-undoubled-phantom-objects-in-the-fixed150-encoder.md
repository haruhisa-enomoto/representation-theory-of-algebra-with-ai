# Explicit undoubled phantom objects in the fixed150 encoder

Date: 2026-10-10T07:24:42+09:00
Agent: /root; constructing agent /root/regular_ext_construction

Constructing agent: /root/regular_ext_construction.
Status: proved/agent; not independently audited or owner-checked.
No QPA run, expanded phantom endomorphism algebra, or data output.

## 1. Construction obtained

There is a specified compact generator X of the whole Liu–Shen phantom
and, for every n≥0, a finite perfect object Z_n over the unchanged
ordinary150-dimensional encoder D₁₅₀=C₆⊗A₂₅ such that

    L(Z_n)≅F_n external-tensor r(X).                       (1)

Here r is the existing phantom coefficient functor used by L, and
F_n=P r_n is the n-th graded Fock projective. No extra copy suspended
by one degree occurs in (1). In fact X is not isomorphic to Y⊕Y[1]
for any Y, as proved in Section4.

The construction is an actual finite matrix recipe: it uses the saved
seed projective map for the original exceptional E-module, the strict
dg phantom projection, and elementary polynomial matrix operations.
It does not use Thomason merely to assert that an unknown lift exists.
The matrices can be very large, and have not been expanded here.

The compact generator has been changed. The result is not a lift of
F_n⊗Id_(Perf E), and no input End(X) action on the Z_n is claimed.
It therefore does not conflict with the coherent-kernel obstruction
of canonical claim70. A finite return with the required eventual
counit remains missing.

## 2. Fixed seed maps and the strict projection

Use the left-module conventions of A=A₂₅ and the exceptional triple
(E,F,G). Write P_i=Ae_i. Their original E-resolution is

    P₃^12 --d₂→ P₂^10 --d₁→ P₁^3 → E →0,                (2)

with d₁d₂=0 strictly. The exact rational matrices are saved in

`data/gorenstein-symmetry-counterexample/liu_shen_phantom_seed_maps.json`.

The source record is canonical
[2026-10-10-003459-finite-projective-model-of-the-whole-phantom](2026-10-10-003459-finite-projective-model-of-the-whole-phantom.md),
Sections1–2 and7. It specifies the seed provenance, field, matrix
convention, hashes, and replay command. This note uses that input
without rerunning or independently auditing the computation.

Let Q=j l=L_E L_F L_G be the LEFT projection to
P=thick(E,F,G)^⊥. Use its unreduced dg cone model from that note:

    L_T(Y)=Cone(Hom_A^bullet(T,Y)⊗T --ev→Y).

The Hom differential is d(f)=d_Y f−(−1)^|f| f d_T and ev(f⊗t)=f(t).
On a chain map, the two blocks are the original chain map and
postcomposition on the Hom complex, with the usual cone shift sign.
Thus Q is an actual additive dg functor on the chosen bounded
projective models. All maps below can be computed by finite rational
path matrices. We use the unreduced model to retain functorial maps;
the smaller five-term complexes of the source note are optional
quasi-isomorphic replacements, not silently substituted into arrows.

Put K_i=Q(P_i). They are bounded complexes of finite A-projectives and
form a generator K₁⊕K₂⊕K₃ of P. The source proves Q(E)=0.
Applying Q to (2) therefore gives a quasi-isomorphism

    Cone(a)→K₁^3,       a=Q(d₂):K₃^12→K₂^10.             (3)

Indeed the map Cone(d₂)→P₁^3 has cone E, and exactness of Q kills
that cone. Its arrow is the map induced by d₁ and the strict relation
d₁d₂=0. Thus both a and (3) are specified by the seed matrices.

## 3. A square-zero chain map with a generating cone

For this section abbreviate

    A'=K₃^12,       B'=K₂^10,       W=A'⊕B'.

Define the degree-zero chain map

    N:W→W,       N=[[0,0],[a,0]].                          (4)

It is closed because a is a chain map, and N²=0 strictly. Set

    X=Cone(N).

Reordering its four summand blocks gives an actual decomposition

    Cone(N)≅A'⊕Cone(a)⊕B'[1].                            (5)

The only cross block in the cone differential is a from the shifted
domain A' to the target B'; the remaining target A' and shifted domain
B' are separate. Using (3),

    X≅K₃^12⊕K₁^3⊕K₂^10[1].                             (6)

Every K_i occurs up to shift, so X generates the whole phantom. Also
[X]=0 intrinsically in K₀(thick X)=K₀(P), already directly from its
presentation as Cone(N:W→W). This does not infer any splitting of N
or of the projected seed triangle.

The endomorphism dg algebra End_dg(X) is consequently another smooth
proper model of the same phantom. Under this changed Morita model,
X is the regular module. Our construction will give individual
regular-object lifts for this model, without its full endomorphism
action on those lifts.

## 4. X is not an accidental split odd double

The projection formulas in the source give

    H^i(K_j)=0 for i<0,       H^0(K_j)=P_j.                 (7)

For clarity, this also follows during their construction: at each of
the three mutations, its evaluation source is a sum of the ordinary
exceptional module shifted into degrees at least2. The mutation cone
therefore preserves degree-zero cohomology and introduces nothing
in negative degree. The exact coefficient degrees2,3,4 are supplied
in Section3 of the source note.

Left adjointness of l gives

    End_P(K_j)=Hom_A(P_j,jK_j)
              =Hom_A(P_j,H^0(K_j))=End_A(P_j)=k.            (8)

Thus each K_j is indecomposable. Their suspension orbits are distinct:
by (7), isomorphism of K_i[s] and K_j[t] forces their lowest nonzero
cohomology degrees −s and −t to agree; it then forces P_i≅P_j, so
s=t and i=j. None is periodic, since it is a nonzero bounded complex
in Db(A-mod).

In the Krull–Schmidt decomposition (6), the K₁-suspension orbit occurs
only at shift0, with multiplicity3. If X≅Y⊕Y[1], and m_s are the
finitely supported nonnegative multiplicities of K₁[s] in Y, those
in X would be m_s+m_(s−1). A nonzero such sequence cannot be supported
at just one index: its least and greatest nonzero indices are
separated by at least one. This contradicts (6). Hence no Y exists.

## 5. A direct perfect lift over the free algebra

Let S=k⟨u,v,t⟩ and use the explicit finite polynomials w_n representing
r_n in R. Their recursion, including replacement of the constant word
by uv, is recorded in
[2026-10-09-230958-finite-linearizations-and-integral-counit-obstruction](2026-10-09-230958-finite-linearizations-and-integral-counit-obstruction.md),
Section2. Define f_n=1−w_n and the chain map

    M_n=(right multiplication by f_n)⊗Id_W + Id_S⊗N
         : S⊗W → S⊗W.                                   (9)

The two operations commute and N is closed, so this is an actual
degree-zero chain map of left S⊗A-modules. Let

    V_n=Cone(M_n)∈Perf(S⊗A).

After S→R, split the free left R-module by right multiplication with
the idempotent r_n:

    R=Rr_n⊕R(1−r_n).

On the first summand (9) is N; on the second it is Id+N. The latter
has the explicit chain inverse Id−N, by N²=0. Hence

    R⊗_S^L V_n≅Rr_n⊗X.                                  (10)

The same argument after S→P, retaining the internal grading, gives

    P⊗_S^L V_n≅P r_n⊗X.                                 (11)

All S-tensor factors in (9) are free, so these computations use the
actual displayed complexes; no flatness of S→R is assumed. The
relations of R enter only to split the actual final idempotent.

Equivalently, (9) substitutes z=f_n into the finite polynomial family
Cone(z Id_W+N). Its z=0 fiber is X, and every nonzero scalar fiber is
contractible, with inverse (z Id+N)^−1=z^−1 Id−z^−2 N.
This explicitly realizes the individual-object escape from claim70.

## 6. Higman linearization with the actual chain-map coefficients

The polynomial map M_n can be stabilized and transformed by invertible
degree-zero chain maps to an affine-linear matrix H_n. The coefficient
ring here is the actual ring of closed chain endomorphisms of W,
together with right multiplication by S. Right multiplication reverses
the order when written as composition of operators; all factorizations
in the following rule are taken in that actual composition ring.

Here is a deterministic finite reduction rule. Suppose a square matrix
M has a monomial entry of word length≥2, factored as a product A B,
in position (i,j). Write M=M₀+E_i A B E_j. Replace it by

    M'=[[M₀,E_i A],[-B E_j,Id_W]].                         (12)

The two explicitly invertible elementary matrices give

    [[I,−E_i A],[0,I]] M' [[I,0],[B E_j,I]]
       =diag(M,Id_W).                                    (13)

Choose A to be one letter and B the remaining word in operator order.
Repeat on the first remaining nonlinear monomial in a fixed ordering
of entries and words. The sum of (word length−1) over nonlinear
monomials drops by one at every step. Thus this terminates with

    H_n=H₀+uH_u+vH_v+tH_t,

where the notation means the corresponding right-multiplication
operators and each H_• is a closed A-linear chain map on W^h. The
only non-scalar coefficient initially is the actual map N; it is
retained in H₀. Formula (13) proves

    Cone(H_n)≅Cone(M_n)                                   (14)

after discarding finitely many explicitly contractible identity cones.
Thus this is a chain construction, not just a presentation matrix
whose adjacent differentials would still require checking.

For n=0 one may avoid iteration entirely. In the right-multiplication
convention of the existing C₆ encoder, the block matrix

    [[N, u Id_W, v Id_W],
     [−v Id_W, Id_W,0],
     [−u Id_W,0,Id_W]]                                    (15)

has Schur complement N+(uv+vu)Id_W=M₀. Reversing every operator
composition convention merely interchanges the displayed u/v order
in the two symmetric terms, leaving the same sum.

## 7. The actual fixed150 object

Use the four arrows a,b,c,d of C₆ labelled under the existing encoder
by 1,u,v,t. Replace those four labels in H_n by the corresponding
arrows. This gives a degree-zero chain map

    Ĥ_n:(C₆e₀)⊗W^h → (C₆e₁)⊗W^h.                      (16)

Here we use the left-to-right path convention of the source
linearization: a,b,c,d lie in e₀C₆e₁ and represent maps C₆e₀→C₆e₁
by right multiplication. Their images under M₆ are right
multiplication by 1,u,v,t. Thus (16) has the same orientation as
the source's explicit two-term objects.

Set Z_n=Cone(Ĥ_n). This is a bounded complex of finite projectives
over C₆⊗A. Both its internal differential (from W) and cross matrix
(16) are specified. Every entry of (16) is closed, so its cone squares
to zero by the usual cone formula.

For n=0 the actual arrow block is

    [[a⊗N, b⊗Id_W, c⊗Id_W],
     [−c⊗Id_W, a⊗Id_W,0],
     [−b⊗Id_W,0,a⊗Id_W]].                                (17)

Let U implement the original phantom coefficient functor r, as in
claim29, so L=(M₆ external-tensor U)⊗_(C₆⊗A)^L−. Applying L to
(16) replaces its four arrows by 1,u,v,t and sends W,N to r(W),r(N).
All row and column transformations (13) remain chain isomorphisms.
Equations (11) and (14) then prove (1), with the actual coefficient
r(X). Since X lies in the phantom, r(X) corresponds to X itself under
the chosen Morita model and generates Perf(E).

No enlargement of the150-dimensional ordinary algebra was needed.
Only the sizes of its bounded projective complexes grow with n.

## 8. Dynamics presently obtained, and the exact missing action

The object construction is natural for closed maps of W commuting
with N. It is not asserted natural for every endomorphism of X=Cone N.
In particular it does not equip all Z_n with the full coherent right
End(X)-action. Canonical claim70 rules out precisely such a coherent
undoubled diagonal lift through this fixed encoder.

There is an exact lowering calculation for these complexes on the
free-algebra side, recorded separately in
[2026-10-10-072442-section-dynamics-on-the-undoubled-phantom-witnesses](2026-10-10-072442-section-dynamics-on-the-undoubled-phantom-witnesses.md). Its free-source
derived adjunction retains the earlier counit defect. No finite
perfect D₁₅₀-bimodule sending all Z_n to Z_(n−1), and no uniform
eventual counit or ordinary regular seed extinction, is supplied here.

The construction therefore advances the object-realization stage
from the old split odd double to an actual different compact generator.
It does not resolve Gorenstein symmetry.
