# Single columns and Kronecker dg quotients

Date: 2026-10-15T15:11:14+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: the dg square-zero dual criterion, its Kronecker consequence, and
a single-column exclusion for two-term crossed algebras. All fields are
allowed. The existing Kronecker adjunction theorem is used with its
constructing-agent provenance, without an independent re-audit.

## 1. The actual dual criterion for a dg square-zero extension

Let C be a finite-dimensional algebra of finite global dimension. Let X
be a finite nonpositive complex of C-bimodules, perfect over C^op⊗_k C,
and form the split dg algebra

    T=C⋉X,       X²=0.                                (1)

The differential preserves X; this is not a crossed differential X→C.
All tensor products below are derived unless an actual model is specified.
Put

    K_r=Cone(DX⊗_C X → DC),
    K_l=Cone(X⊗_C DX → DC),                            (2)

using the canonical graded evaluation maps, with their usual Koszul signs.
Then

    DT right-perfect over T iff K_r⊗_C X^a=0 for some a≥0,
    DT left-perfect over T  iff X^a⊗_C K_l=0 for some a≥0. (3)

Here X^a is the derived tensor power, with X^0=C. This extends the
ordinary square-zero criterion of claim2 to a complex coefficient.

### 1.1 Inflation and the relative bar construction

For a proper right C-complex Z, write iZ for its inflation to T, on
which X acts by zero. The relative bar resolution gives

    iZ⊗_T C ≃ ⊕_(n≥0) (Z⊗_C X^n)[n].                (4)

After augmentation to C, every horizontal bar differential is zero:
the action on Z, multiplication of two X factors, and the terminal
action on C all vanish. Internal differentials and derived C-tensors
remain in (4).

One may compute this using a bounded projective C-bimodule replacement
of X supported in nonpositive degrees and a bounded projective right
C replacement of Z. Replacing X in (1) is a dg algebra quasi-isomorphism.
The resulting relative bar complex is the usual free filtered resolution;
its summands move to lower cohomological degrees with increasing bar
length. This also justifies the direct-sum totalization in (4).

If iZ is T-perfect, the left side of (4) is C-perfect and has finite
total cohomology. Cohomology commutes with the displayed direct sum, so
only finitely many of its summands can be nonzero. Hence Z⊗_C X^a=0
for some a.

Conversely, for every proper Z there is an actual derived triangle

    i(Z⊗_C X) → Z⊗_C T → iZ.                         (5)

It comes from the split C-complex T=C⊕X; the kernel of augmentation
has trivial X-action. If Z⊗_C X^a=0, apply (5) successively to
Z⊗_C X^(a-1),...,Z. Every middle term is T-perfect, since its C
coefficient is proper and C has finite global dimension. Thus iZ is
T-perfect. We have proved

    iZ is T-perfect iff Z⊗_C X^a=0 for some a.         (6)

### 1.2 The dual has the actual evaluation cone as an inflated remainder

Choose a bounded projective right C-complex P→DX. Induction and the
summand inclusion DX→DT give a right T-map

    P⊗_C T → DT.                                     (7)

As C-complexes its source is P⊕(P⊗X), and its target is DC⊕DX.
The first component is P→DX and the second is the actual evaluation
P⊗X→DC. Inside its cone, the subcomplex

    DC⊕(P⊗X)[1]

is precisely iK_r: it is stable under T, with X acting by zero. The
quotient is the acyclic cone of P→DX. Thus the cone of (7) is
quasi-isomorphic, as a T-module, to iK_r. This uses an inclusion of
the inflated cone, not a generally non-T-linear projection obtained
by cancelling the two DX terms.

The induced object in (7) is perfect. Hence DT is right-perfect exactly
when iK_r is, and (6) gives the first assertion of (3). The opposite
construction gives the second assertion.

## 2. Complex coefficients over a Kronecker base still have symmetric tests

Suppose now that C is the ordinary path algebra with two vertices and
m≥1 parallel arrows from the first to the second. For every X as in
Section 1, the dg algebra C⋉X has symmetric dual perfection.

Indeed F=-⊗_C X has compact right adjoint R on Perf(C). Its counit
on the generator DC is the first map in (2), because R(DC)=DX.
Since DC generates Perf(C), the first condition of (3) is equivalent
to invertibility of the natural transformation F^a ε on the whole
perfect category. Apply the same observation on the opposite side and
then field duality. The opposite counit becomes the actual unit of
F⊣R, and the second condition is invertibility of R^b η for some b.
The
[Kronecker adjunction theorem](2026-10-10-035351-graded-kronecker-orthogonality-and-adjunction-symmetry.md),
with its
[tame and finite-type boundary](2026-10-10-035739-tame-kronecker-kernel-stabilization-and-adjunction-symmetry.md),
makes these two eventual tests equivalent. Both kernels are perfect:
the ordinary Kronecker algebra and its enveloping algebra have finite
global dimension, and the kernels in question are proper.

This argument keeps the differential of X. It is not a formality claim
for the square-zero extension. Additional seeds in more elaborate
ordinary realization constructions are not covered by this statement.

## 3. Only one projective negative column is needed

Let E be a finite-dimensional dg algebra concentrated in degrees -1,0,
with split basic degree-zero algebra and radical differential image.
Put B=H^0(E), K=H^(-1)(E), and let e be a degree-zero idempotent.
Assume

    eBe=k,
    Ke≅Be⊗_k V as B--eBe bimodules,
    Be⊗_k eB → B is injective,
    C=B/BeB is the ordinary m-arrow Kronecker algebra, m≥1. (8)

The finite vector space V may be zero. No condition is imposed on the
other columns of K. Then

    DE right-perfect iff DE left-perfect.             (9)

If dim V≥2, neither dual is perfect. In particular every ordinary
crossed context over a finite-global-dimension base satisfying (8)
satisfies GSC.

### 3.1 The proper derived quotient has only two negative degrees

Put F=eEe and r=dim V. As in
[claim137](2026-10-15-143731-stratifying-negative-columns-and-the-shorter-pairing.md),
the inclusion k e⊕eKe→F is a quasi-isomorphism from
k⊕k^r[1]. The proof that Ee is right-F free up to quasi-isomorphism
uses only the column Ke: lift a basis of Be and multiply on the right
by F. Thus

    Ee≃F^d as right F-modules,       d=dim Be.          (10)

Let Q be the actual derived quotient killing e. Its underlying triangle is

    J=Ee⊗_F^L eE → E → Q.                            (11)

The idempotent tensor description of the derived quotient retains the
multiplication map. From (10), J≃(eE)^d as right E-objects, so Q is
proper and E-perfect on the right. The map on degree-zero cohomology
is the injective multiplication in (8). If

    μ:Be⊗_k eK → K

is the actual left multiplication, the long exact sequence of (11) gives

    H^0(Q)=C,
    H^(-1)(Q)=coker μ=:W,
    H^(-2)(Q)=ker μ=:U,                               (12)

with no other cohomology. In particular every class in H^(-1)(Q)
lifts to a negative cycle in E. Two such cycles have product zero
in E, so the product W⊗W→U is zero in H(Q).

### 3.2 The quotient is a square-zero extension with a complex coefficient

Take a minimal A-infinity model on H(Q), relative to the semisimple
vertex algebra k² of C. It is strictly unital over those idempotents.
There are no composable pairs of radical arrows in C. Consequently
all higher operations involving only degree-zero radical inputs vanish.

For an operation of arity n≥3 with at least two negative inputs, the
output degree is at most -2+(2-n)≤-3, outside (12). The binary product
of two degree -1 inputs is also zero, by the lifting argument above.
Thus every operation with at least two negative inputs vanishes.
The only possibly nonzero higher operation is of the form

    m_3(rad C,W,rad C) → U.                            (13)

All multiplication and higher action data on W[1]⊕U[2] therefore form
an A-infinity C-bimodule, with square-zero multiplication of the
negative ideal. Strictify that bimodule to an object of D(C^op⊗C),
and choose a bounded projective bimodule representative X supported
in nonpositive degrees. Such a finite representative exists because
C^op⊗C has finite global dimension. The entire A-infinity algebra
is then represented by

    C⋉X.                                             (14)

In particular this step keeps (13) as differential and bimodule data;
it does not replace X by W[1]⊕U[2] with zero differential. There are no
additional operations involving two ideal inputs to be lost under
bimodule strictification. Thus Q has symmetric dual perfection by
Section 2.

### 3.3 The quotient symmetry transfers back to E

The two compact objects Q,eE generate Perf(E), and
RHom_E(eE,Q)=Qe=0. The derived quotient identifies RHom_E(Q,Q) with
Q. Hence the associated directed dg gluing gives a Morita model

    T=[[Q,0],[L,F]],       L=RHom_E(Q,eE).             (15)

Keep the actual bimodule L. If r≥2, neither dual of F is perfect,
by its local square-zero model. Right perfection of DT would force
right perfection of DF by the triangular lemma in claim86, and is
therefore impossible. Left perfection would first force left
perfection of DQ. Section 2 then gives right perfection of DQ as well;
the second part of the opposite triangular lemma would force left
perfection of DF, again impossible.

If r=0 or1, both duals of F are perfect and generate. If neither dual
of Q is perfect, the same triangular tests exclude both duals of T.
If both duals of Q are perfect, they too generate: dualizing a perfect
resolution on the opposite side puts the regular Q-module in thick(DQ).
The four triangular tests in each orientation now reduce to the same
two conditions,

    L is left-perfect over F and right-perfect over Q. (16)

For example right perfection requires DL to be right F-perfect and
DF⊗_F^L L to be right Q-perfect. Duality over the two-sided Gorenstein
corner F gives the first condition of (16); the fact that DF and F
generate one another gives the second. The evaluation cone is then
perfect. On the opposite side, duality over Q and the same generation
argument give exactly (16). This proves (9).

The passage back to the ordinary context uses the finite-base conversion
of claim88. No numerical bound for a finite regular dimension is asserted.

## 4. The branched mixed-path deletion has two infinite sides

Use the three-vertex base of claim137,

    S=k(0 --a_0,...,a_(m-1)-->1 --b-->2 --c-->0)/(ca_i),
    B=S/(a_(m-1)b),       e=e_2.

Let M be generated as a bimodule by x∈e_0Me_2, with h(x)=a_(m-1)b,
and impose the additional relation

    b c x c=0.                                       (17)

The kernel is

    K=(Be_2⊗e_2B)/(B b⊗k c).                         (18)

Its right e_2-column is still Be_2, although its whole left coefficient
is no longer projective. The derived quotient of Section 3 has W=0 and

    U=(C e_1/k a_(m-1))⊗L_0

in degree -2, where C is the m-arrow Kronecker algebra. Degree and
idempotent arguments make this quotient formal. Its underlying ungraded
algebra has arrows a_i:0→1 and z:1→0 with

    z a_i=0 for every i,       a_(m-1)z=0.

Its Cartan matrix, with projectives as rows, is

    [[m,m],[1,1]].                                    (19)

For m≥2 its rational row and column spaces differ. Either finite regular
injective dimension would force these spaces to agree, so both ordinary
regular dimensions are infinite. The zero-differential graded-resolution
argument of claim86 transfers this to failure of both dg dual-perfection
conditions of Q. The two-sided Gorenstein corner F then forces both
dual failures for E by (15), and claim88 gives

    id(_A A)=id(A_A)=infinity for every m≥2.            (20)

This is an all-field proof, closing the previously unresolved
dimension-42 branched deletion and its entire displayed family. The m=1
quotient in (19) is the radical-square-zero two-cycle, so that obstruction
does not apply; the known dimension-32 GF(5) example has both regular
dimensions equal to two. Section 3 nevertheless excludes asymmetry for
every compatible replacement preserving its distinguished projective
negative column.

## Canonical implications

Claim2 now has an actual dg square-zero version, so the Kronecker
adjunction theorem also applies to complex coefficients with nonzero
differential. Claim138 strengthens the three-vertex screening step from
an entire projective negative bimodule factor to only one projective
negative self-column, when the ordinary quotient is Kronecker.

A counterexample in this setting must change that distinguished column,
the injective corner multiplication, or the quotient category. Altering
only the other negative columns, including nonsplit couplings which create
(13), cannot suffice. This does not classify a nonprojective distinguished
column or a quotient beyond the Kronecker category. No GSC counterexample
is established.
