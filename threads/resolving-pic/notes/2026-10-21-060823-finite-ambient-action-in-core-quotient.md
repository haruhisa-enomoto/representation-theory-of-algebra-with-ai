# A finite ambient action in the core quotient

Date: 2026-10-21T06:08:23+09:00
Agent: /root/nakayama_extension; integrated by /root
Status: proved/agent, using the recorded derived-quotient construction
and Iyama theorem as inputs. Not independently audited or owner-checked.
Scope: arbitrary Artin algebras and finite complete hereditary pairs.

## Setup

Let (C,V) be a complete hereditary cotorsion pair in mod A with core
add T. Write

    D=D^b(mod A),   X=D^b(C),   Y=D^b(V),   S=K^b(add T).

Use the established fully faithful derived inclusions, identify X,Y,S
with their images in D, and use the established facts

    X∩Y=S,
    D/S=(X/S)*(Y/S),   Hom_{D/S}(X/S,Y/S)=0.

The resulting exact projection is denoted

    π_C:D/S→X/S.

For a special precover 0→V_N→C_N→N→0, it sends qN to qC_N. Here q
denotes the appropriate quotient functor. These are inputs from
[the supporting note](2026-10-21-054033-derived-core-quotient-and-singularity-localizations.md),
not independent rechecks.

Choose an ambient generator-cogenerator M containing A and T, with

    Γ=End_A(M)^op,       g=gl.dim Γ<∞.

Such M is provided by the recorded Iyama enlargement theorem, starting
with A⊕DA⊕T.

## An exact, essentially surjective finite-algebra construction

There is an exact essentially surjective functor

    F:D^b(mod Γ)→X/S,                                     (1)

with

    F(Γ)≅qC_M.                                           (2)

To construct it, use the A–Γ-bimodule M. Since A is a summand of M,
the right Γ-module M is the idempotent projective eΓ selecting that
summand: Hom_A(A,M) identifies it with M. Thus evaluation

    ε=M⊗_Γ−:mod Γ→mod A

is exact. The counit

    M⊗_Γ Hom_A(M,N)→N

is an isomorphism for every finite A-module N. In idempotent notation
this is e Hom_A(M,N)=Hom_A(A,N)≅N. These identifications are natural.

Apply Hom_A(M,−) termwise to any bounded A-complex Z. The resulting
bounded Γ-complex evaluates termwise to Z. Consequently the exact
derived functor

    ε:D^b(mod Γ)→D

is essentially surjective. Exactness of Hom_A(M,−) is neither assumed
nor needed for this object-lifting argument. Now put

    F=π_C q ε.

Both quotient and projection are essentially surjective onto their
specified targets, so F is essentially surjective. Its value on Γ is
π_C qM=qC_M, proving (2).

Since Γ has finite global dimension, its source is also
K^b(proj Γ), and hence K^b(add M) under the usual additive equivalence.
Thus (1) gives compatible values on every finite complex and every
morphism of finite projective Γ-complexes. In particular it induces a
ring homomorphism

    Γ^op=End_Γ(Γ)→End_{X/S}(qC_M).                        (3)

This is an action in the quotient supplied by a single triangulated
functor, not merely separately chosen lifts of generators of the ring.
No dg-enhanced strict Γ-action on a bounded C-complex is claimed here.
Nor is an enhancement or a lift of F through X→X/S being assumed.

## Uniform strong generation in the quotient

For a triangulated category, ⟨G⟩_n denotes objects obtained using shifts,
finite sums, existing summands, and at most n successive extension
layers from G. Then

    X/S=⟨qC_M⟩_{g+1}.                                    (4)

Indeed, D^b(mod Γ)=⟨Γ⟩_{g+1}. One direct proof is to choose projective
epimorphisms onto all nonzero cohomology modules of a bounded complex
and lift them to a map from a finite sum of shifts of projectives.
The cone has, up to shifts, the corresponding first syzygies as its
cohomology. Repeat. After g steps all cohomology is projective, and
the remaining complex splits in the derived category as the finite sum
of its cohomology shifts. Applying F and using essential surjectivity
proves (4).

There is also a bound independent of the chosen ambient endomorphism
algebra. Let J=rad A and J^ℓ=0. Then

    X/S=⟨qC_(A/J)⟩_ℓ.                                   (5)

For any bounded A-complex, the termwise radical filtration is a
filtration by subcomplexes with ℓ semisimple-complex factors. Each
bounded complex over A/J splits into its cohomology shifts, so

    D^b(mod A)=⟨A/J⟩_ℓ.

Apply the essentially surjective functor π_Cq. The other component
likewise satisfies

    Y/S=⟨qV_(A/J)[1]⟩_ℓ,

using the same special precover of A/J and the second projection.

These are strong generation results for the relative cosingularity
and singularity components. They strengthen finite classical generation
there. They do not bound the number of terms in an actual add T
resolution or give proper resolutions in C.

## The obstruction to preserving the ambient comparison upstairs

Choose the special precover of M,

    0→V_M→C_M→M→0.                                      (6)

The following conditions are equivalent:

1. V_M belongs to S=K^b(add T), as an object of D.
2. M belongs to X=D^b(C).
3. X=D^b(mod A).
4. Every finite A-module has a finite C-resolution.

For 1⇔2, the triangle from (6) and C_M∈X show that M∈X exactly when
V_M∈X. Since V_M∈Y and X∩Y=S, this is exactly condition 1.

For 2⇒3, evaluation above shows that M classically generates D: every
object of D is the image of a bounded projective Γ-complex and is
therefore built from add M. Since X is thick, M∈X forces D=X. The
reverse implication is immediate. Equivalence 3⇔4 is the established
derived-inclusion criterion; it can also be seen by eliminating positive
terms in a bounded C-complex representing a stalk, using that C is
resolving.

In this situation a uniform C-resolution bound follows as well. If d
is a C-resolution bound for M, every module has an add M-resolution
of length at most g. Dimension shifting along that resolution gives
Ext_A^n(N,V)=0 for n>d+g and every V∈V. Hence Ω^{d+g}N∈C, so the
C-resolution dimension is at most d+g for every finite N.

Thus a proposed bounded rectification that also gives an ambient map
E→M, with E∈X and cone in S, already forces the finite-resolution
case. The same holds for a functorial lift whose comparison with
evaluation has its cone in bounded core complexes on Γ: its value at
that one object is enough. There is no need to assume a universal
adjoint in order to encounter this obstruction.

The special comparison in (6) has cone V_M[1] in Y. It becomes the
correct projection after the core quotient, but that does not make
V_M[1] belong to S. Finite Γ-global dimension does not remove this
distinction.

## A finite-global-dimension ambient example with an infinite correction

Take A=k[t]/(t²), S₀=A/(t), C=proj A, V=mod A, T=A, and

    M=A⊕S₀.

This is an ambient generator-cogenerator containing T. Its endomorphism
algebra Γ has global dimension two. For a direct check, write
H_Z=Hom_A(M,Z). The simple at the A-vertex has projective resolution

    0→H_(S₀)→H_A→L_A→0,

because the radical maps into A factor through its socle inclusion
S₀→A. The simple at the S₀-vertex has resolution

    0→H_(S₀)→H_A→H_(S₀)→L_(S₀)→0,

coming from 0→S₀→A→S₀→0. These are the two simples, and the latter
resolution is minimal, so gl.dim Γ=2.

The minimal C-precover of M is

    A⊕A --(1,π)→ A⊕S₀,

with kernel V_M=S₀. Since ΩS₀≅S₀, this kernel does not belong to
K^b(add T). Thus the compatible finite core correction required above
does not exist, despite the finite ambient global dimension.

This example does not refute a bare lift of (1). Here X/S=0, so the
quotient functor itself has the zero lift. It refutes adding the
ambient comparison condition needed to interpret that lift as a finite
core correction of (6). Proper generators for C certainly exist here,
namely A itself.

## Why the direct finite-module lift also encounters this boundary

For completeness, the most direct preimage under evaluation is

    C'={N∈mod Γ : εN∈C}.

It is extension closed and closed under kernels of epimorphisms, because
ε is exact and C is resolving. It contains all projective Γ-modules
if and only if εΓ=M belongs to C. Hence it is resolving exactly under
that additional condition. With g finite, M∈C already gives every
ambient module a C-resolution of length at most g.

Taking an adjoint of evaluation does not automatically repair this:
the right adjoint Hom_A(M,−) is exact only if M is projective as a
left A-module. No balanced accounting of additional relative
projective and injective vertices has been constructed by replacing
these preimages or adjoints. In particular, the new quotient functor
does not yet certify finite projective dimensions of quotient simples
for an internal endomorphism algebra, or the required Euler rank.

## Provenance and boundary

The quotient decomposition and its exact projection are inputs from
the constructing work of `/root/ar_boundary`, cited above. The ambient
Iyama theorem is checked in [the internal-generator literature note](2026-10-21-052145-internal-proper-generators-and-relative-gr-obstruction.md);
the ordinary-resolution results are the inputs in claims 32–33. The exact evaluation construction, strong generation
bounds, and the single-kernel finite-correction criterion are developed
here. The observation about the direct preimage C' was proposed by
`/root` and is included with its elementary proof.

This gives a finite-algebra action and uniform generation after killing
the core. A bounded lift upstairs that retains only the weaker quotient
action, and yields selective properness or enough Euler relations
without imposing the ambient comparison condition, remains open.

No independent audit, computation, new source fetch or data/ output was used.

## Canonical implications

Claim 36 gains uniform strong-generation bounds for both core-quotient
components and an essentially surjective exact functor from a finite
global-dimension ambient algebra. A bounded lift retaining the ambient
comparison requires finite C-resolution dimension, detected by a
single special approximation kernel. The weaker selective-lift problem
and the required count remain open.
