# Properness transport from an approximation-closed ambient generator

Date: 2026-10-21T04:31:27+09:00
Agent: /root/tensor_goodness (construction); /root (integration).
Status: proved/agent; not independently audited or owner-checked.

## Input and provenance

Let (C,V) be a finite complete hereditary cotorsion pair in mod A,
with core C∩V=add T. We use the special-approximation horseshoe
constructed by /root/nakayama_extension in
`threads/resolving-pic/notes/2026-10-21-041308-uniform-ordinary-resolutions-and-properness-obstruction.md`.
That theorem is used as established input, without an independent audit.

Its diagram, for an ambient short exact sequence, is

    0 -> C_L -> B  -> C_N -> 0
         ↓      ↓      ↓
    0 -> L   -> M₀ -> N   -> 0,

where the vertical maps are epimorphisms with kernels V_L,V_B,V_N
in V, the top terms belong to C, and

    0 -> V_L -> V_B -> V_N -> 0

is exact. If the approximations of L,N,M₀ are chosen minimally, the
middle object satisfies B≅C_(M₀)⊕T₀ with T₀∈add T.

## The Hom-surjectivity defect is preserved

For any fixed U∈C, this diagram induces an isomorphism

    coker[Hom(U,B)  -> Hom(U,C_N)]
       ≅
    coker[Hom(U,M₀) -> Hom(U,N)].                         (1)

In particular, the upper short exact sequence is Hom(U,−)-exact if
and only if the lower one is Hom(U,−)-exact.

Here is a direct proof. Since each vertical kernel lies in V, applying
Hom(U,−) to each vertical short exact sequence is exact, including
surjectivity. The kernel of the resulting map of the two three-term
Hom complexes is

    0 -> Hom(U,V_L) -> Hom(U,V_B) -> Hom(U,V_N) -> 0.

This complex is exact because Ext¹(U,V_L)=0. Thus the map of the
two Hom complexes induces isomorphisms on their cohomology. Its
rightmost cohomology is exactly the cokernel in (1).

Equivalently, a lower lift can be corrected upstairs: lift the lower
map U->M₀ to B; its difference from the prescribed U->C_N lands
in V_N; then lift that difference through V_B->V_N using
Ext¹(U,V_L)=0. This produces the desired upper lift. The converse
follows from surjectivity of Hom(U,C_N)->Hom(U,N).

This is a refinement of the ordinary-resolution transport theorem.
It does not make an input proper for new test objects U. It says
that properness for the same C-test object survives the horseshoe
exactly.

## A finite ambient closure condition is sufficient

Let M be a finite ambient generator-cogenerator such that

    g=gl.dim End_A(M)^op < ∞.

Choose the minimal special C-approximation C_M->M and set

    E₀=T⊕C_M,       E=add E₀.

Assume the additional finite membership condition

    T⊕C_M ∈ add M.                                      (2)

Then every X∈C has a proper E-resolution of length at most g.
Consequently every simple of

    End_A(E₀)^op / (idempotent ideal of ambient projectives)

has finite projective dimension over End_A(E₀)^op, bounded by g+2.

To prove this, take a proper add M-resolution of X of length at most
g. Such resolutions exist because M is an ambient generator and
its endomorphism algebra has global dimension g; this is the input
already used in claim 32. Break the resolution into short exact
sequences and apply the special-approximation horseshoe. Its terms
belong to E, and its length does not increase.

For every U∈E, condition (2) gives U∈add M. The original resolution
and each of its short exact pieces are therefore Hom(U,−)-exact.
Equation (1) shows that every corresponding upper short exact
sequence is also Hom(U,−)-exact. Splicing proves properness of the
transported E-resolution, with the same bound g.

For the assertion about quotient simples, E contains all ambient
projectives because M does and their C-approximations are identities.
At a nonprojective indecomposable Z∈E, take an internal minimal
right almost-split map E₁->Z. It is an ambient epimorphism since the
projective cover of Z factors through it. Its kernel K belongs to C.
There is therefore a projective presentation

    0 -> Hom(E₀,K) -> Hom(E₀,E₁) -> Hom(E₀,Z) -> S_Z -> 0.

The just-proved proper E-resolution of K makes Hom(E₀,K) have
projective dimension at most g. Hence pd S_Z≤g+2. These are
precisely the simples of the quotient by the projective idempotent.

Together with the full bounded-complex criterion constructed by
/root/nakayama_extension, this condition proves PIC for the given C.
Alternatively, in the finite-syzygy setting it can be combined with
the earlier additive presentation after choosing a compatible finite
enlargement; the full bounded-complex version avoids needing that
extra compatibility. The proper-resolution conclusion itself does
not use finite ordinary syzygy type.

## What (2) requires, and what it does not assert

Condition (2) concerns finitely many modules over A. One can start
with any finite-global-dimension ambient generator-cogenerator,
adjoin T and the finitely many C-approximations of its summands, and
apply Iyama's theorem to regain finite global dimension. This produces
another finite ambient object, but its new summands can have new
C-approximations. No termination of this alternating process has
been proved.

The criterion is thus a genuine sufficient closure condition on an
ambient finite endomorphism algebra. It is not a theorem that the
canonical E=T⊕C_M always has finite proper resolution dimension.
The existing A₃ example does not refute existence of other proper
resolutions: its new test object S₂ is itself in E and admits the
identity resolution. Nor does the Kronecker example with an arbitrarily
adjoined regular R₂ refute this canonical construction.

## Why a literal projective-preserving Iyama descent cannot help

For clarity, there is a separate elementary obstruction to freezing
the ambient projective summands and shrinking only the others by
ordinary radical images.

If E=add G contains proj A and X∈E is indecomposable nonprojective,
then

    sum{im f : f∈rad_E(G,X)} = X.

Indeed, the projective cover P_X->X is a radical epimorphism and
P_X∈E. Its image alone is X. So an ordinary radical-image step
cannot shrink X while retaining all projectives in its source.

More generally, a right rejective subcategory D⊆E containing all
ambient projectives must equal E, provided rejective approximations
are monomorphisms in mod A. For any X∈E, a monomorphic right
D-approximation D_X->X receives the factorization of P_X->X. It
is therefore also an epimorphism, hence an isomorphism. Thus X∈D.
If monomorphism is formulated categorically in E, the same conclusion
holds here: Hom_A(A,−) detects ambient monomorphisms and A∈add E.

This obstructs only the literal projective-preserving radical/rejective
descent. A construction using stable Hom functors, different modules,
or the finite closure condition (2) is not ruled out.

## Canonical implications

Claim 32 records the exact defect comparison (1), the sufficient finite
closure condition (2), and the uniform proper bound under that condition.
The [bounded-complex criterion](2026-10-21-043127-bounded-complex-presentation-and-full-euler-criterion.md)
then gives PIC. No universal selective enlargement or termination
argument has been obtained.
