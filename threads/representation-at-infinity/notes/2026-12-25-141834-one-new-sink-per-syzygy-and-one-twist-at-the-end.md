# One new sink per syzygy and one twist at the end

Date: 2026-12-25T14:18:34+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let C be a finite-dimensional algebra over any field k and
σ a k-linear exact autoequivalence of C-mod. We use finite
left modules. The [construction for hereditary algebras](2026-12-25-135029-two-syzygies-on-a-hereditary-category-and-all-the-modules-they-give.md)
is the first step of the following general procedure.

Choose s≥1. Adjoin **s sinks** to C, by the same rule each
time. Finally add a square-zero ideal using σ. Let R be the
result and MZ the old Z with all additions acting as zero.
For every Z of projective dimension ≤s and all W over C,

    Ω^{s+1} MZ ≃ M(σ Z),                  Ext^{>0}_R(MZ,R)=0,
    Ext^{m(s+1)+i}_R(MZ,MW) ≃ Extⁱ_C(σ^m Z,W)                            (1)

for m≥0 and 0≤i≤s. Every MZ in this range is
Gorenstein-projective. Stable maps between such modules
are exactly the original maps. Thus **any symmetry of a
module category of finite global dimension can be done by
a fixed number of syzygies**. For gl.dim C≤s, the output
R has regular injective dimension ≤s+1 on both sides.

There is also a version inside another algebra. All statements
about the images in (1) still hold for an exact k-linear
embedding j:C-mod→H-mod inducing isomorphisms on all Ext,
including Hom, provided

    pd_H j(C)≤s,               pd_H j(σ^m Z)≤s    for every integer m.    (2)

For this version first adjoin the sinks to H. The old module
underlying MZ is jZ. For example if pd_H j(C)≤p then one
may take all Z of projective dimension ≤s−p. The symmetry
only acts inside C-mod. The bound on both injective dimensions
is max(s,gl.dim H)+1 if gl.dim H is finite and (2) holds for
all Z. The identity embedding gives the initial assertion.
The condition on Z involves just its projective dimension
in that case, since equivalences preserve projectives.

Write [X,Y] for the graded space of all Ext groups including
Hom. All identifications with projective syzygies use minimal
resolutions, or hold modulo projectives on arbitrary resolutions.

## 1. The two rules

Start with A₀=H, using H=C if there is no ambient algebra.
In the following formulas we extend all old modules by zero
at new vertices. Recursively put

    Q_t = Extᵗ_{A_t}(H,A_t),         A_{t+1} = ( A_t    0 )     (0≤t<s).
                                              ( Q_t    k )

Here H in the Ext formula means the original regular module, carried
unchanged through all stages. Use the right A_t action of
Q_t in adding the new sink. For example Q₀=H, so for a
path algebra the first sink receives an arrow from every
old vertex. Later rows are again computed by an ordinary
projective resolution of the same module.

For the last step put

    A=A_s,        P=j(C),        Q=Extˢ_A(P,A),        R=A⋉j(σQ).          (3)

Precomposition with the right action of C on P makes Q
a left C-module. Thus the new ideal has a left A action
through j and a right A action by functoriality from Q.
Products inside it are zero. When H=C and j is the
identity, Q=Q_s. We simply use the next row as the ideal
and let the original algebra act on the left with the
chosen twist.

We prove both rules using the following elementary fact.
Suppose U over D has a projective resolution of length t
and [U,D] is concentrated in degree t. Set U'=Extᵗ_D(U,D).
Then

    Tor_i^D(U',Y) ≃ Ext^{t−i}_D(U,Y)                                     (4)

for 0≤i≤t, with higher Tor zero. Indeed applying
Hom_D(−,D) to the resolution and reading it backwards
gives a right projective resolution of U'. On projectives,
tensoring the dual with Y gives Hom into Y. The
identification is natural in both variables. In particular
if U has a right action, the action on the right side of
(4) is by precomposition.

In particular, suppose K resolves Y in length t. Restricting
a map K_t→D after tensor with U' to the kernel
Tor_t(U',Y) gives precisely

    Hom_D(U,Y) → U',                 f ↦ f*α,

where α is represented by K_t→D and f* is pullback.
To see this, let J resolve U in length t and lift f to
maps f_i:J_i→K_i. In the tensor of the reversed dual of
J with K, the sum of the f_i in total degree t, using
the usual signs, is a cycle. The two projections onto
the complexes with one factor augmented give f on one
side and the image of f_t in U'⊗K_t on the other.
Composing with K_t→D gives the stated pullback. An
overall sign can be fixed by the choice of (4) in
degree t. This is the evaluation in (4) that we will
use twice.

## 2. Why the new sink increases the degree

We claim for every stage t that

* Ext between old modules agrees with Ext over H,
* pd_{A_t} Y≤max(t,pd_H Y) for every old Y,
* [Y,A_t] vanishes in degrees <t for every old Y,
* [H,A_t] is concentrated in degree t.

The assertions hold at zero. Assume them for D=A_t and
write B=A_{t+1}, Q'=Q_t. For any D-module Y write Y⁰ for
extension by zero. A B-module is an old module U, a vector
space V at the sink, and a map Q'⊗_D U→V. Let S be the
simple projective at the sink. The induction of a projective
K is

    J K=(K, Q'⊗_D K, 1).

Mapping to Y⁰ is adjoint to restriction, which is exact
and takes projectives to projectives. This gives the first
assertion at the next stage, even for arbitrary old
D-modules at this step.

For Y from H take a D-projective resolution K_• of Y. Term
by term the following sequence is exact.

    0 → S⊗ₖ(Q'⊗_D K_•) → J K_• → K_•⁰ → 0.                             (5)

The left complex has homology only in position t, where
it is S⊗ₖ Y. Indeed (4) for H gives [H,Y] over D, which
is just Y in degree zero by the first assertion.
The cone of the first map is a projective resolution
of Y⁰. The left complex splits as its homology and
contractible pairs since it comes from vector spaces.
Dropping the pairs gives the desired projective dimension
bound at t+1.

Mapping (5) to B compares [Y,D] with a single space
in degree t, namely Homₖ(Y,Q'⊕k). These are the tests
from the middle and left complexes, respectively. For
the middle one uses restriction of the regular module,
and for the left one the space of B at the sink. For
Y=H the only map to examine is

    Q' → Homₖ(H,Q'⊕k),             α ↦ (u ↦ (uα,0)).

Indeed the homology of Q'⊗_D K_• in degree t identifies
with End_D(H) by (4). Restriction of a representative
K_t→D of α to this homology gives pullback along an
endomorphism, which for right multiplication by u is
uα by the evaluation following (4). Taking u=1 proves
injectivity. This test and the bound
just proved give concentration in degree t+1 for H.

Every old Y has a surjection from a finite sum of H
with old kernel. Applying Hom into B, the concentration
for H implies vanishing below t+1 on **all** old Y, by
induction on the degree. Start with injectivity into
Hom from the copies of H. In degree i>0 use the previous
degree for the kernel. This proves the assertions for
the next stage.

For later use, if gl.dim H is finite then

    gl.dim A_t ≤ max(t,gl.dim H).

Indeed (5) works for an arbitrary module over the
previous algebra. Its left complex is supported in
homology degrees 0 through t by (4), since Q_t has
right projective dimension ≤t. The bound on projective
dimension therefore increases at most to the maximum
of the old bound and t+1. Finally every module for
the enlarged algebra has the part at the newest sink
as a projective submodule with old quotient.

## 3. What closing the last row does

Use (3), and write N=jσQ. For Z satisfying (2), we have

    [jZ,A] concentrated in degree s,
    Extˢ_A(jZ,A) ≃ Hom_C(Z,Q),                   Ext^{>0}_C(Z,Q)=0.       (6)

Indeed the first assertion follows from §2 and (2).
Take a projective resolution of Z over C and apply j.
It is finite, since the embedding preserves Ext and (2)
bounds pd_C Z as well. Testing each term into A gives
only the single row in degree s. That row is Hom_C(−,Q)
by additivity from C. More elementarily, each syzygy in
the resolution is carried to a module of projective
dimension ≤s by the short exact sequences and (2) for Z
and C. Thus the row is exact above position zero by the
long exact sequences. Its identification in (6) sends a
class to all its pullbacks along P→jZ. We may use (6)
also for every σ^m Z.

Apply (4) to P and use the Ext isomorphisms on the image
of j. This gives

    Tor_i^A(N,jZ)=0 for i≠s,             Tor_s^A(N,jZ)≃jσZ.              (7)

Indeed [P,jZ]=[C,Z], and jσ is exact and commutes with
tensor against a module on the other side by using free
presentations. Apply R⊗_A− to a minimal A-projective
resolution K_s→⋯→K₀ of jZ. Since R=A⊕N, (7) gives

    0 → M(σZ) → R⊗_A K_s → ⋯ → R⊗_A K₀ → MZ → 0.                        (8)

The extra kernel lies in N⊗_A K_s since the map on the
A parts is injective at position s. Thus N acts trivially
on it. It lies in the radical of the projective, and
the intermediate differentials remain radical. This
proves the syzygy assertion on minimal resolutions.

Concatenate (8) at successive times. Applying Hom into
MW kills every map between consecutive segments, since
each such differential takes values in the ideal times
a projective. Within one segment the tests give just
the original resolution over A mapped to jW. This
proves the Ext formula in (1).

### The regular target

Every map MZ→R has image in N, by the vanishing in
degree zero in (6). Thus maps between MZ and MW which
factor through projectives are zero. Moreover

    Hom_R(MZ,R)=Hom_C(Z,σQ)≃Extˢ_A(jσ⁻¹Z,A)                             (9)

as right modules inflated from A. To test the projectives
of (8) against R, we have the two summands [jZ,A] and

    [jZ,N]=[Z,σQ]=Hom_C(Z,σQ),

using (6) for σ⁻¹Z. Hence in positive degrees the only
possible error in (8) is at the last map out of the
projectives and the following position. The long exact
sequences give

    0 → Extˢ_R(MZ,R) → Extˢ_A(jZ,A) → Hom_A(jσZ,N)
      → Ext^{s+1}_R(MZ,R) → 0.

The middle map is (6) followed by jσ, so is invertible.
Indeed a representative K_s→A restricts on the extra
kernel by tensoring with N. Before applying jσ this is
pullback along P→jZ by (4), exactly as in (5). This
proves all the required vanishing by iteration. Splicing
(8) also at every negative time gives a doubly infinite
exact complex of projectives which remains exact upon
mapping to R. This proves Gorenstein-projectivity.

### The bounds on R

Assume (2) for all Z, and put g=max(s,gl.dim H)<∞.
On the left N=M(σQ) has zero positive regular Ext.
On the right Hom_R(M(C),R)=σQ has the same property
by dualizing the complete resolution just constructed.
Indeed its dual is an exact complex of finite right
projectives with exact double dual, and the right
regular dual of the cycle is again a cycle. The right
modules Q and σQ generate the same additive closure.
To see this, σ is tensoring with σ(C), right projective
by exactness. Apply also the inverse. Similarly j is
tensoring with a right projective, so the right module
N is a summand of a sum of copies of σQ.

For any A-projective K inflated to R there is a sequence

    0 → N⊗_A K → R⊗_A K → K → 0.

The first term is a summand of copies of N on the left.
Thus K has regular Ext zero above one. The same proof
works on the right. Resolve over A, and then filter any
R-module by the image of N and the corresponding quotient.
As gl.dim A≤g, this gives both asserted regular bounds.

## 4. The rows on an orbit

For Z and W satisfying (2) and m≥0, 0≤i≤s, we have

    Tor_{m(s+1)+i}^R(Hom_R(MZ,R),MW) ≃ Ext^{s−i}_C(Z,σ^{m+1}W).         (10)

Indeed tensor the concatenated resolution of MW with
(9). The maps between segments become zero since N acts
trivially on (9). In the segment at time m≥0, (4) gives
Ext^{s−i}_A(jσ⁻¹Z,jσ^m W). This proves (10). One can
also read it as the negative half of (1). If (8) runs
in both directions, maps modulo projectives from the
j-th syzygy of MZ to MW, for j=m(s+1)+i, are
Extⁱ_C(σ^m Z,W) for **all integer** m. Indeed one
starts (8) instead at σ^m Z and uses the first i
steps. Projection to stable maps agrees with Ext for
i>0 by the positive regular vanishing on all cycles.

Now suppose [Z,σ^m Z]=0 over C for m>0. Formula (10)
for W=Z says that the row of Hom from MZ to the
projectives in its own resolution is exact, with no
term MZ appended on the right. This uses evaluation on
finite projectives. The higher rows vanish by (1).
If [σ^m Z,Z] is also zero for m>0, the only self-extensions
of MZ are those of Z in the initial segment. In particular
a brick with one first self-extension and no higher ones
gives the input for the [ordinary inclusion construction](../../auslander-reiten-counterexample/notes/2026-12-25-141041-delete-one-corner-of-a-square-and-take-one-inclusion.md#4-the-inclusion-from-three-copies-of-m).
A line at an idempotent is retained when present on jZ.
For a brick without a line one can use the [divided
power and determinant](../../auslander-reiten-counterexample/notes/2026-12-25-132001-a-circle-supplies-its-own-line-over-any-field.md) since (9) has zero
Tor with MZ in any degree.

For s=1 this recovers the [hereditary case](2026-12-25-135029-two-syzygies-on-a-hereditary-category-and-all-the-modules-they-give.md),
including the input from the extending leaf of a tree.
The classification of all high syzygies there uses
heredity of C. Formula (1) here concerns the indicated
exact image for arbitrary C. No nonzero object of
this image satisfying (2) can itself violate ARC.
Otherwise all its positive self-Ext over C would
vanish. Then its Euler pairing with itself would be
dim End_C(Z)>0. Some power of σ fixes all simple
classes. The same pairing between that power applied
to Z and Z is still positive, contradicting (1).
This is why we use the inclusion construction to pass
from the orbit to an ARC witness.
