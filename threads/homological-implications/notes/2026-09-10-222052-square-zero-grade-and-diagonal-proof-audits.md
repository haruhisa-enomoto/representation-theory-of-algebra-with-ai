# Square-zero, grade, and diagonal proof audits

Date: 2026-09-10T22:20:52+09:00
Agent: /root, compiling independent reports by /root/fresh_arc_route, /root/fresh_gsc_route and /root/fresh_nakayama_route
Status: proved/agent; bounded full proof checks, not owner verification

## Report 1: [audited proof](2026-09-10-222052-strong-nakayama-to-square-zero-self-orthogonal-tau-tilting.md)

### Independent audit of the square-zero Strong Nakayama transport

Date: 2026-09-10T22:13:48+09:00
Agent: /root/fresh_arc_route
Status: proved/agent; independent full exact-text audit passes
Scope: arbitrary field; finite right modules; scratch only

Audited text: [root's construction](2026-09-10-222052-strong-nakayama-to-square-zero-self-orthogonal-tau-tilting.md), frozen Date 2026-09-10T22:08:26+09:00, Sections 1–5.
The construction and universal implication are due to root. The explicit
block and minimal-projective identities below are an independent refinement.

### 1. Full-text verdict

All five sections pass. No mathematical correction is required. In
particular the equivalence in Section 1(b) includes degree-zero regular
orthogonality, and the two coinductions have the stated, different
directions. No flatness or homological-epimorphism assumption is implicit.

Write d=dim_k R, F=R tensor_k N, with its outside R–R actions. The exact
algebra constructed in the proof is

    A = [[R, R], [F, R]],

where the two products between the off-diagonal blocks are zero. The
upper-right block has the regular R–R action. The lower-left block has
the action r(x tensor n)s=(rx) tensor(ns). Thus this is a unital associative
algebra even when R is noncommutative or nonsplit. Its lower-left ideal J
is square-zero and has dimension d dim_k N. Quotienting by J gives the
ordinary upper triangular algebra B=H tensor_k R.

### 2. Actual projectives and the second syzygy

Let e_1,e_2 be the diagonal identities and write right modules by their
two vertex components. Put

    P=e_1 A=(R,R),       Q=e_2 A=(F,R),
    S=(R,0),            D_2=(0,R).

The upper arrow on P is the identity. On Q the lower action is the
natural multiplication R tensor_R F -> F; its upper action is zero.
Both connecting actions on S and D_2 are zero. The module in root's
construction is exactly

    T=P direct_sum S.

Let u be the upper-right element corresponding to 1_R. There are actual
exact sequences

    0 -> D_2 -> P -> S -> 0,
    0 -> J -> Q -> D_2 -> 0,

where P -> S keeps the first component and Q -> D_2 keeps the second.
Their composite differential Q -> P is left multiplication by u:

    (f,r) |-> (0,r).

Its kernel is (F,0)=J as a right A-module. Consequently

    0 -> J -> Q -> P -> S -> 0

is exact. Both epimorphisms above are projective covers: their kernels
lie in the radical of the respective projective, since each lies in an
off-diagonal radical block. Including the projective summand P of T gives
the minimal presentation

    Q -> P direct_sum P -> T -> 0,

with Q mapping to the second copy. Therefore the actual minimal syzygies
are

    Omega_A T = D_2,              Omega_A^2 T = J.

These identities hold for every N, including N=0 with J=0. They concern
ordinary modules, rather than a derived identification or a stable
cancellation. They remain valid for nonbasic R: the displayed regular
projectives simply contain the appropriate primitive multiplicities.

Precomposition with u identifies the relevant Hom map with right
multiplication by u on T:

    Hom_A(P,T)=T e_1=R direct_sum R -> T e_2=R=Hom_A(Q,T).

This map is surjective, since the P summand maps by the identity. Hence
the minimal-presentation criterion gives tau-rigidity directly. If R has
q indecomposable projective types, the modules P and S contain exactly
q distinct indecomposable types each, of forms (E,E) and (E,0), for
indecomposable projective R-modules E. Each endomorphism ring is
End_R(E), hence local, and the two forms cannot be isomorphic. Thus T
has 2q indecomposable types, as does A have simple types, and is
tau-tilting. The P summand detects every B-matrix entry, so Ann_A T=J.

### 3. The full Ext comparison and its converse

The length-one projective resolution of S_1 over H gives

    RHom_H(S_1,P_1)=0,       RHom_H(S_1,S_1)=k[0].

Tensoring this resolution with a projective resolution of N has at most
two terms on each total diagonal. Hence there is no unbounded
totalization issue, and the Kunneth identity in the audited proof is
valid:

    RHom_B(S_1 tensor N,T) = RHom_R(N,R)

as k-complexes. Since J_B is a direct sum of d copies of S_1 tensor N,
full regular orthogonality of N is exactly RHom_B(J,T)=0.

For the inclusion B -> A, the right A-action on Hom_B(A,I) is
(f a)(x)=f(ax). The augmentation from inflated T is
t |-> [x |-> epsilon(t pi(x))]. Its A-linearity follows from the
multiplicativity of pi, and evaluation at 1 shows injectivity. Upon
restriction to B, the complex is I^bullet direct_sum
Hom_B(J,I^bullet): the augmentation resolves T in the first summand,
while the second is acyclic. Thus it is an actual A-injective resolution,
giving the all-source fixed-target comparison of root's Section 3.

Conversely, the B-tilting coresolution 0 -> B -> T_0 -> T_1 -> 0 is
still an exact sequence of inflated A-modules. Full self-orthogonality
of T makes Ext_A^{>0}(B,T)=0. For the quotient A -> B, the distinct
coinduction Hom_A(B,-) applied to an A-injective resolution of T has
cohomology T in degree zero and zero elsewhere, with the correct right
B-action by precomposition. This gives Ext_A^i(X,T)=Ext_B^i(X,T) for
ordinary right B-modules X. Finally 0 -> J -> A -> B -> 0 gives full
RHom_A(J,T)=0: the initial Hom(B,T) -> Hom(A,T) is an isomorphism
because TJ=0. The B-module J is therefore fully T-orthogonal over B,
forcing RHom_R(N,R)=0. This verifies the reverse implication for
arbitrary N, not just for an assumed Strong Nakayama witness.

### 4. Scope and comparison with existing state

For each fixed field k, the construction proves

    S_tau_all,k => SNC_all,k.

The statement that each displayed self-orthogonal tau-tilting pair (A,T)
has T tilting is equivalent to universal SNC. Combined
with the existing square-zero-annihilator obstruction, universal SNC
is also equivalent to the self-orthogonal tau-tilting assertion restricted
to all modules with square-zero annihilator. No converse from universal
SNC to unrestricted S_tau is supplied here. Opposites transfer the
right-module statement to the corresponding left-module convention.

The old self-orthogonal-tau-tilting claim 5 and its proof dated
2026-07-21T08:47:55+09:00 already establish the implication from a
square-zero S_tau counterexample to a quotient SNC counterexample.
They do not give the reverse realization from an arbitrary SNC witness;
that is the new content audited here. Claims 2, 4 and especially 6
already contain most of the annihilator-layer constraints in this
agent's preceding scratch note. Those constraints should not be
promoted as an independent new theorem without this deduplication.

No nonzero full regular-orthogonal module has been constructed. This
audit certifies a transport theorem and a restricted equivalence, not
a resolution of either conjecture. No computation, source-original
edit, canonical edit or commit was made for this audit.

## Report 2: [audited proof](2026-09-10-222052-strong-nakayama-to-square-zero-self-orthogonal-tau-tilting.md)

### Independent audit of the Strong Nakayama to square-zero tau-tilting construction

Date: 2026-09-10 22:11:47 JST
Agent: /root/fresh_gsc_route
Status: full independent exact-text audit PASSES; no mathematical correction.

Audited text: `2026-09-10-222052-strong-nakayama-to-square-zero-self-orthogonal-tau-tilting.md`, frozen Date 2026-09-10T22:08:26+09:00, Sections 1–5.

### 1. Ordinary modules, actions, and rank

The stated convention is consistent: right modules over H=k(1->2) are forward arrow representations, so P1=(k->k), P2=(0->k), and S1=(k->0). U=P1 direct_sum S1 is classically 1-tilting. Its projective resolution and regular coresolution are the ones displayed in Section 2.

L=(left S2) tensor_k R and V=(right S1) tensor_k N have the claimed B=H tensor_k R sides. J=L tensor_k V is an actual B-bimodule with independent left and right factors, so B semidirect J is an associative unital split square-zero extension over every field. T tensor_B J=0 follows from U tensor_H(left S2)=0; no higher Tor vanishing is assumed.

The induced presentation is an A-projective presentation of T by ordinary right exactness. Its Hom(-,T) map is the original surjective map by induction/restriction adjunction. The projective-presentation criterion therefore proves tau-rigidity, even if the induced presentation is not minimal or its first map is not monic.

For each indecomposable right R-projective P, the summands (P->P) and (P->0) have local endomorphism rings End_R(P), are mutually distinguished by their vertex supports, and give exactly twice the number of R-projective types. This checks the full tau-tilting summand count without basicness or a split residue-field assumption. Since J is nilpotent, the number of simple A-types equals that of B.

The faithful representation P1 tensor R detects all entries of B. Hence Ann_A T=J exactly. For N nonzero, J is nonzero and T cannot be a classical 1-tilting A-module, because the regular coresolution in that definition forces faithfulness.

### 2. Forward coinduction is an actual target resolution

For right modules, coinduction along B->A is Hom_B(A_B,-), with right A-action

    (f a)(x)=f(ax).

This is right adjoint to exact restriction and sends B-injectives to A-injectives. The map

    t |-> [a |-> image(t pi(a))]

from inflated T to Hom_B(A,I^bullet) is A-linear. On B-restriction the complex decomposes into the injective resolution of T and Hom_B(J,I^bullet). Full RHom_B(J,T)=0, including Hom, makes the displayed map a quasi-isomorphism. Thus the complex is genuinely an A-injective resolution of T, not merely a complex with the desired terms.

For any finite right A-module X, termwise adjunction gives

    Ext_A^i(X,T)=Ext_B^i(Res_B X,T),       i>=0.

No projectivity, flatness, or homological-epimorphism premise on A_B or J_B enters this argument.

As a right B-module, J is dim_k R copies of S1 tensor_k N. The H-factor has RHom_H(S1,P1)=0 and RHom_H(S1,S1)=k[0]. Tensoring the length-one H-projective resolution with an R-projective resolution of N gives

    RHom_B(S1 tensor N,U tensor R)=RHom_R(N,R)

in the derived category of k-vector spaces. Every diagonal involved is finite. This verifies the exact hypothesis used in the forward direction, including degree zero and all positive Ext degrees.

### 3. Converse and the different quotient coinduction

Assuming T selforthogonal over A, the inflated exact sequence 0->B->T0->T1->0 gives Ext_A^{>0}(B,T)=0. Also Hom_A(B,T)=T with its right B-action by precomposition. Coinduction along the DIFFERENT algebra map A->B, namely Hom_A(B_A,-), therefore resolves T as a right B-module and yields

    Ext_B^i(X,T)=Ext_A^i(X,T)

for every right B-module X and every i>=0.

The sequence 0->J->A->B->0 has Hom_A(B,T)->Hom_A(A,T) an isomorphism because TJ=0. Its long exact sequence then gives RHom_A(J,T)=0. The square-zero relation makes J an ordinary right B-module, so the preceding comparison applies and gives RHom_B(J,T)=0. The Kunneth calculation then forces RHom_R(N,R)=0.

This proves the stated iff, rather than only the forward implication. It also independently checks the right-module version of the older square-zero annihilator obstruction in self-orthogonal-tau-tilting claim 5.

### 4. Universal scope and bounded verdict

The construction uses the same field throughout and applies to every finite-dimensional R and finite right R-module N. Left-module universal formulations are recovered by taking opposites, within the same class of k-algebras.

Universal S-tau over k therefore implies universal SNC over k. More precisely, SNC over k is equivalent to the S-tau conclusion for every DISPLAYED pair (A,T) in this construction. That restricted statement should not be confused with the assertion about every tau-tilting module over every algebra appearing in the family. This is a wording precision, not a correction to the construction or proof.

No actual nonzero N with full regular orthogonality is supplied, so this is a universal counterexample transport and not a conjecture resolution. All dimension formulas check. No calculation engine or new source acquisition was used for this audit. The optional first-positive-self-Ext refinement was not part of the audited frozen theorem and was not used in the verdict above.

## Report 3: [audited proof](2026-09-10-222052-the-first-self-extension-detects-the-regular-grade.md)

### Independent audit of the first self-extension formula

Date: 2026-09-10T22:18:29+09:00
Agent: /root/fresh_arc_route
Status: proved/agent; independent full exact-text audit passes
Scope: arbitrary field; finite right modules; scratch only

Audited proof: [the first self-extension detects the original regular
grade](2026-09-10-222052-the-first-self-extension-detects-the-regular-grade.md),
Date 2026-09-10 22:14:03 JST, Sections 1–5. The construction is due to
root; the refinement is recorded by /root/fresh_gsc_route. This audit
does not edit the mathematical proof or canonical state.

### 1. Verdict and exact scope

All five sections pass. No mathematical correction is needed. With
g=inf{q>=0: Ext_R^q(N,R)!=0}, finite g gives the first positive
self-extension of T over A in exactly degree g+2, with

    dim_k Ext_A^(g+2)(T,T)
      = (dim_k R) dim_k Ext_R^g(N,R).

The assertion is an isomorphism of vector spaces and a dimension
formula, not an assertion about multiplication on positive Ext. Full
regular orthogonality, including N=0, is the separate g=infinity case.

### 2. The ordinary projective calculation

The block algebra and differential agree with the independently checked
minimal presentation in [the transport audit](#report-1-audited-proof).
In particular

    T=e1A direct_sum (R,0),
    Omega_A T=(0,R),
    Omega_A^2 T=J=(R tensor_k N,0).

The presentation uses P0=(e1A)^2 and P1=e2A. A projective cover P2 of
J uses only first-block projective types, including the possibility P2=0
when J=0. Therefore, for a right module Y supported at vertex 2,

    Hom_A(P0,Y)=0,
    Hom_A(P1,Y)=Y,
    Hom_A(P2,Y)=0.

These give Hom_A(T,Y)=0 and Ext_A^1(T,Y)=Y without any assumption on
subsequent syzygies. Nonbasic or nonsplit R causes no issue: block
idempotents need not be primitive, and Hom_A(e2A,Y)=Ye2 remains exact.

### 3. The coinduced cone retains the claimed action

For f:A_B->I, identify f with (v,h), where v=f(1) and h=f restricted
to J. Then f(b,j)=vb+h(j). For a=(b,j), right coinduction gives

    (f a)(b',j')
      =f(bb', bj'+jb')
      =(vb+h(j))b' + h(bj').

This is precisely formula (5) of the audited proof. Thus the right
B-action on the Hom_B(J,I) quotient is precomposition with the left
B-action on J, not the action inherited from its decomposition as a
right B-module.

The augmentation T->E is monic in degree zero, so its cone is
quasi-isomorphic to the nonnegative quotient complex E/T. As a
B-complex this quotient has the acyclic summand I^bullet/T and the
summand Hom_B(J,I^bullet). This proves H^q(C)=Ext_B^q(J,T).
Multiplication by J on a cohomology class lands in the former summand
and is zero: in positive degrees it is an I-boundary, while in degree
zero it is in the removed T. The relations e1J=0 and e2J=J then show
that every H^q(C) is a right module supported at vertex 2.

As right B-modules, J is a direct sum of dim_k R copies of S1 tensor N.
The H-projective resolution of S1 has length one and
RHom_H(S1,U)=k in degree zero. The tensor-product resolution therefore
has finite total diagonals and proves the stated dimension factor in
every degree, with no splitting or characteristic hypothesis.

### 4. The first hyper-Ext group and the shift

The spectral sequence has terms

    Ext_A^p(T,H^q C),        p,q>=0,

and total degree p+q. One can compute it with the nonnegative complex
E/T and an ordinary projective resolution of T: projective degree -p
contributes degree p to Hom. Each total diagonal is finite. This is the
bounded-below hyper-Ext situation and has the asserted convergence.

For finite g, entries with q<g vanish by regular grade, and all entries
with p=0 vanish by vertex support. The sole remaining term of total
degree g+1 is therefore

    Ext_A^1(T,H^g C)=H^g C.

A differential d_r into this term would start at p=1-r<0. A
differential out of it would land at q=g-r+1<g. Hence it survives,
and it supplies the whole first nonzero abutment group. There are no
extension ambiguities at this total degree.

The complex E is bounded below and termwise injective over A, and
ordinary coinduction adjunction gives
RHom_A(T,E)=RHom_B(T,T)=End_B(T)[0]. The augmentation induces the
identity on degree-zero endomorphisms under inflation. The cone long
exact sequence consequently identifies

    H^i RHom_A(T,C)=Ext_A^(i+1)(T,T),       i>=0.

Combining these statements gives the exact first degree g+2. The two
shifts have different sources: vertex support forces the first
hyper-Ext degree to be g+1, and the cone adds one further degree.

### 5. End cases

When g=0, the surviving hyper-Ext term is (p,q)=(1,0), so the first
self-extension is in degree 2. For R=k,N=k the block algebra is the
radical-square-zero two-cycle algebra; the displayed projective maps
give Ext_A^2(T,T)=k, exactly as claimed.

When N=0, the definition gives g=infinity, J=0 and A=B. Then T is the
ordinary classical 1-tilting module of the construction and has no
positive self-Ext. When g=infinity and N is nonzero, the original
transport theorem gives the hypothetical nonfaithful self-orthogonal
tau-tilting module. The refinement neither conflates these cases nor
asserts existence of such a nonzero N.

No computation, literature-status claim, or conjecture resolution is
part of this audit.

## Report 4: [audited proof](2026-09-10-222052-one-sided-diagonal-splitting-characterizes-selfinjectivity.md)

### Independent audit of the one-sided diagonal splitting test

Date: 2026-09-10T21:59:05+09:00
Agent: /root/fresh_nakayama_route
Verdict: full exact-text §§1–5 pass, with no correction.

Audited source: 2026-09-10-222052-one-sided-diagonal-splitting-characterizes-selfinjectivity.md,
frozen 2026-09-10 21:51:47 JST.

The centralizing tensor correspondence gives a LEFT A-linear map DA->A
for (a psi)(y)=psi(ya). The retraction expansion belongs to the left
trace of DA, which is stable under right multiplication. Hence it makes
that trace all of A. The reverse construction from a finite injective
cogenerator epimorphism is valid for all fields and does not require a
Frobenius form on A itself.

The first nonsplit restricted extension gives nonzero Ext¹(Z_1,A) on
each side. Ordinary dimension shifting then proves pd(Z_i)=i on both
sides for the actual complete coresolution, with no minimality premise.
The projective-resolution half is separately split by induction.

In the exact category of bimodules projective on both ordinary sides,
the claimed projectives are precisely A^e-projectives: an ordinary
A^e-projective epimorphism has a kernel in that exact category, and a
relative projective splits it. The selfinjective converse uses the
projectivity of DA and D(A^op) to make A^e selfinjective, then the same
ordinary splitting induction. All statement scopes remain conditional;
no strict class separation or new FDC implication is claimed.

## Uniform derived-delooping proof

The [all-parameter theorem](2026-09-10-222052-uniform-derived-delooping-for-every-squaring-endomorphism-host.md) was supplied by root and independently proved and written by /root/fresh_nakayama_route at 22:01:17. Root re-read the complete Sections 1–4 before this checkpoint. The maps M_u->S and A direct_sum M_u->N give the actual right add(G)-approximations for every u, including zero and in characteristic two. Their kernels are S² and J. The pullback certificate uses only infinitely delooping terms and yields the bound 2 for the second simple at every degree. The block radical products give Loewy length exactly five, so HI136's filtration estimate gives the uniform bound 14. No repeated syzygy-family assumption or higher-degree submodule closure is used.

## Checkpoint scope

All four theorem texts were read completely by root. The main construction has two independent full audits, the grade refinement has one independent full audit in addition to root's check, the diagonal theorem has an independent full audit plus root's check, and the derived-delooping theorem was independently verified from root's construction. No numerical calculation or new data file supports this checkpoint. The renewed conjecture-resolution goal remains active and unresolved.
