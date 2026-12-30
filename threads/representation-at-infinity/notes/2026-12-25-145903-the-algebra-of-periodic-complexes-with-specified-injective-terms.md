# The algebra of periodic complexes with specified injective terms

Date: 2026-12-25T14:59:03+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Take any finite-dimensional algebra C over k, an exact
k-linear symmetry σ of C-mod, and an integer p≥2. There
is a simple description of the algebra from [successive
sinks and a twist](2026-12-25-141834-one-new-sink-per-syzygy-and-one-twist-at-the-end.md) with s=p−1 and the
identity embedding. All modules are finite left modules.

Write I(V)=Homₖ(C,V), with (c f)(u)=f(uc). This is
injective since maps from Y to I(V) are just linear maps
Y→V. The new algebra R has as representations the diagrams

    Y → I(V₁) → I(V₂) → ⋯ → I(V_s) → σ⁻¹ Y                              (1)

in C-mod. Continue by σ⁻¹ to the right, and by σ to
the left. **Any two consecutive maps compose to zero**,
also across the end. A map of diagrams uses a C-map
on Y and a linear map b_i on each V_i, acting by I(b_i)
on the corresponding injective. This last qualification
is part of the definition. Kernels and cokernels are
computed on Y and the V_i.

Thus for hereditary C we can take p=2 and construct R by
just writing

    Y → I(V) → σ⁻¹ Y

and imposing the two zero composites. Put a module Z
at Y and take V=0 to get MZ. Then Ω²MZ=M(σZ).
From the second syzygy onwards, the projective-free
parts for **any** representation are read off from
the two cohomology modules of its periodic complex.

Here is a general reason. For C of finite global dimension
we have an equivalence of triangulated categories

    D_sg(R) ≃ D_{p,σ}(C).                                               (2)

On the left take the bounded derived category modulo
perfect complexes. On the right take the derived category
of σ-twisted p-periodic complexes of finite C-modules.
The equivalence simply forgets the specified origins of
the injectives in (1). In particular choosing this
algebra realizes the whole periodic category by ordinary
modules. No global dimension bound in terms of p is
necessary for (2). We prove a version with the symmetry
on an embedded subcategory as well.

Every R in this finite global dimension assertion has
bounded dimensions of the syzygies of each fixed module.
In particular **R satisfies ARC**. Its role in the
counterexample construction is to give a module with
one surviving positive extension. A further operation
is genuinely needed.

## 1. Why these are exactly the modules

First leave out the last map, stopping at I(V_t) after t
steps. The algebra of the resulting diagrams is A_t of
the [sink construction](2026-12-25-141834-one-new-sink-per-syzygy-and-one-twist-at-the-end.md#1-the-two-rules).
Moreover for a diagram W, the following complex, in
degrees 0,…,t, computes RHom_{A_t}(C,W) in C-mod,

    T_t(W) = (Y → I(V₁) → ⋯ → I(V_t)).                                 (3)

Here C is the old regular module with all V_i=0 and the
C-action on maps is by precomposition. We verify this
by constructing its resolution. For t=0 both assertions
are immediate.

Assume (3) is given by a resolution K of C in length t,
with the right C-action retained. Put Q_t=Extᵗ_{A_t}(C,A_t).
By the preceding sink calculation the regular dual of
C has cohomology only in degree t. Thus

    Q_t ⊗_{A_t} W = Hᵗ T_t(W),
    Q_t ⊗_{A_t} K has homology only in position t, there C.

Indeed the dual of K read backwards is a resolution
of Q_t and evaluates to Hom from K on tensoring. For
the second assertion use the old self-Ext of C. The
top cycle is canonically End_{A_t}(C) with its two
actions, or the regular C bimodule with the usual
identifications by right multiplication.

Adding the next sink is exactly giving a linear map
Hᵗ T_t(W)→V_{t+1}. By the adjunction defining I this
is a C-map from the last term into I(V_{t+1}) killing
the preceding image. This proves the description at
the next stage. To see (3) there too, induce K termwise
to A_{t+1}. Its old entries still resolve C, and its
new entries form Q_t⊗K. Include the top cycle C there
by one more term in position t+1, supported at the
new sink and hence projective. The result resolves
the old C with zero new entry. Mapping to the enlarged
diagram appends Homₖ(C,V_{t+1}) in degree t+1.
The new differential applies the given linear map to
the evaluations on that top cycle. Explicitly a class
u in degree t goes to

    c ↦ image of c u in V_{t+1}.

This is just the desired adjoint. Indeed evaluating a
cocycle on the cycle for right multiplication by c
pulls the class back along that multiplication, by the
[evaluation in the reversed resolution](2026-12-25-141834-one-new-sink-per-syzygy-and-one-twist-at-the-end.md#1-the-two-rules).
The sign of the new term can be fixed accordingly.
Everything retains the right C-action on the resolution.
This finishes the induction.

Finally let A=A_s and N=σQ_s, with left A action at
the old vertices. Then

    N⊗_A W = σ Hˢ T_s(W)        supported at the old vertices.

In particular N⊗_A N=0, since s≥1. Giving the action
of the square-zero ideal of R=A⋉N therefore asks exactly
for an A-map N⊗_A W→W. It is any C-map

    σ Hˢ T_s(W) → H⁰ T_s(W).

Equivalently give the last map of (1) with both zero
composites. This proves the assertion on objects and
on maps, including the specification on the I(V_i).

## 2. The same operation in an ambient category

Let A be any finite-dimensional algebra of finite
global dimension g. Suppose we have an exact k-linear
embedding

    j : C-mod → A-mod

inducing isomorphisms on all Ext groups including Hom.
Assume P=j(C) has projective dimension s≥1 over A and
Extⁱ_A(P,A)=0 for i<s. This hypothesis concerns **one**
object. In particular gl.dim C≤g by the embedding.
Set

    Q=Extˢ_A(P,A),              N=j(σQ),             R=A⋉N.

As usual the right actions are retained by functoriality,
and Q is a left C-module by precomposition. The example
(1) uses j given by extension by zero to A_s. More
generally after an embedding into H of finite global
dimension, the s sinks from H give this hypothesis as
soon as pd_H j(C)≤s, by [the calculation at the old
vertices](2026-12-25-141834-one-new-sink-per-syzygy-and-one-twist-at-the-end.md#2-why-the-new-sink-increases-the-degree).
The degree is exactly s since the last nonzero term
of a minimal projective resolution is detected by A.

Choose an A-projective resolution K of P of length s
with a commuting right C action. For instance take
successive free A-modules on the underlying vector
spaces and terminate with the s-th kernel. Define

    T(W)=Hom_A(K,W).

Then T is an exact functor with values in complexes
in degrees 0,…,s. For W an A-module we have

    Q⊗_A W = Hˢ T(W),             T(jZ) ≃ Z,
    N⊗_A W = j(σ Hˢ T(W)),       N⊗_A N=0.                              (4)

The first formula uses the resolution as in §1. The
second is full faithfulness on all Ext. The third
uses the fact that j and σ commute with tensor in
the other variable, by free presentations. Thus
an R-module is again an A-module W with just one map

    σ Hˢ T(W) → H⁰ T(W).

Here use Hom_A(jZ,W)=Hom_C(Z,Hom_A(P,W)), since
jZ=P⊗_C Z by exactness and free presentations. Close
T(W) to a twisted p-periodic complex by this map, using
the quotient at the top, the inclusion of cycles at
zero, and σ⁻¹. Call the result Φ(W). The construction
is exact on short exact sequences of R-modules since
the terms are exact and the differentials natural on
R-maps. In the setting of §1 this is just (1).

### What it does on projectives

For an A-projective B consider R⊗_A B. As an A-module
it is the sum of B and j(σ Hˢ T(B)). The first summand
has T-cohomology just in degree s by assumption on P.
The second has it just in degree zero. The closing
map between the two groups is the identity, by the
induced action. Thus Φ takes projectives to acyclic
complexes, since R itself is of this form.

Write MZ=jZ with zero ideal action. Then Φ(MZ) is
quasi-isomorphic to the stalk of Z at zero by (4),
naturally via the inclusion of cycles. A stalk in
degree zero recurs in degree mp with value σ^{-m}Z.

### One returning resolution

For later use take Z a C-projective. Then MZ is
Gorenstein-projective and

    Ωᵖ MZ = M(σZ),                Hom̲_R(MZ,MW) = Hom_C(Z,W),
    Extⁱ_R(MZ,MW)=0               for 1≤i≤s.                           (5)

Here the underline means maps modulo projectives and
the syzygy formula is on minimal resolutions. These
are also the formulas of [the last row of a resolution](2026-12-25-141834-one-new-sink-per-syzygy-and-one-twist-at-the-end.md#3-what-closing-the-last-row-does).
We include the argument for the present generality.

Take a minimal A-projective resolution K_Z of jZ.
Inducing it term by term gives an exact sequence

    0 → M(σZ) → R⊗_A (K_Z)_s → ⋯ → R⊗_A (K_Z)₀ → MZ → 0.               (6)

In fact N⊗_A K_Z has homology just in position s,
there jσ Hom_A(P,jZ)=jσZ by (4) and reversed duality
as in §1. The extra kernel is in the ideal times its
projective, and induction retains the radical maps
since A embeds in R with square-zero complement. Maps
to MW kill this kernel. Thus testing (6) against MW
gives the asserted Ext by projectivity of Z over C.

Every map MZ→R takes values in N by the vanishing
of Hom_A(jZ,A). Consequently no nonzero map to MW
factors through projectives. Testing the induced terms
against R gives just Hom_A(jZ,N) in degree zero and
Extˢ_A(jZ,A) in degree s, using (4) and additivity
from C. Restriction to the new kernel in (6) identifies
the latter group with Hom_A(jσZ,N). Indeed the map
is

    Extˢ_A(jZ,A) ≃ Hom_C(Z,Q) → Hom_A(jσZ,jσQ).

The first isomorphism is pullback along P→jZ, first
for Z=C and then on finite sums and summands. By the
same evaluation on the top cycle as in §1, applying
jσ gives precisely the restriction, and it is an
isomorphism. Splicing (6) in both directions along
the twists therefore gives a complete resolution.
This proves (5).

## 3. Why forgetting gives an equivalence

Take the homotopy category of twisted complexes
L^{i+p}=σ⁻¹Lⁱ with these identifications also on
differentials, maps and homotopies. One can specify
the identifications by isomorphisms, using a chosen
inverse equivalence for σ. Use the ordinary signs on
suspensions of complexes. Localize at quasi-isomorphisms
to obtain D_{p,σ}(C). Even at odd p the cohomology of
a shifted complex is the shifted cohomology. We need
no assertion that [p] is the identity on morphisms.

For the untwisted periodic derived category and
compression of bounded complexes compare [Stai,
arXiv:1510.03574v1](https://arxiv.org/abs/1510.03574v1)
(source main.tex, lines 966–980) and [Liu,
arXiv:2109.08831v1](https://arxiv.org/abs/2109.08831v1)
(source Version4.tex, lines 249–264). We prove the
equivalence (2) for the above algebra directly.

Totalizing Φ on bounded complexes gives an exact
functor Dᵇ(R-mod)→D_{p,σ}(C). In horizontal degree j
use the horizontal differential plus (−1)^j times the
vertical one. A bounded exact horizontal complex gives
an acyclic total complex by horizontal exactness, and
a bounded complex of vertically acyclic columns also
gives an acyclic total complex. For the first assertion
eliminate the rightmost component of a cycle using
horizontal exactness and proceed left. For the second
use the finite column filtration. Hence the functor
kills perfects by §2, so factors through D_sg(R).

### The test on generators

Use the objects MZ for C-projectives Z. Their images
are the stalks of Z. For any twisted complex L we have

    Hom_{D_{p,σ}}(stalk Z,L[i]) = Hom_C(Z,Hⁱ L).                         (7)

Indeed this holds for maps modulo homotopy by lifting
through cycles and boundaries. It already kills all
acyclic targets in all degrees, so localization changes
nothing.

In D_sg(R) maps from MZ to any module U in degree i≥1
are ordinary Extⁱ, and in degree zero stable Hom.
To recall why, use the direct limit with targets
ΩⁿU[i+n]. The maps U[i]→ΩⁿU[i+n] have perfect cones
and are cofinal for fractions, as maps from a fixed
perfect complex or its shift to these targets vanish
for n large. Indeed factor such a map from U[i]
through any denominator at U[i] by its cone triangle.
The same vanishing ensures equality of two lifts
eventually. With source MZ the transition maps on
positive Ext are isomorphisms by vanishing against
projectives, and in degree zero the kernel consists
exactly of projective factorizations.

Comparing (5) with (7) proves that the functor is
fully faithful on the stated generators in degrees
0 through s. In degree zero it is the actual map
on Z,W by the natural inclusion of cycles. For any
other degree reduce to this range by shifting the
source by a multiple of p using (6) in either direction.
An isomorphism in the source stays an isomorphism
under the functor, so this proves full faithfulness
on all the shifts.

### Generation and finite projective dimension

Every MZ is built by finite triangles from these
generators, by a finite C-projective resolution and
exactness of M. This includes the ideal N. For every
A-projective B the inflated module B sits in

    0 → N⊗_A B → R⊗_A B → B → 0,

whose first term is such an MZ by (4). Hence all
inflated A-projectives and then all inflated A-modules
are generated in the quotient, by finite global
dimension. For any R-module U both NU and U/NU
are inflated. This proves generation on the source.
Full faithfulness extends to all finite triangles
by the long exact sequences in the two variables.

In the target, arbitrary stalks are generated by
projective stalks via finite resolutions. Each complex
has its cycles as a subcomplex, with both the cycles
and the quotient having zero differential. Each is
a finite sum of shifts of stalks. The short exact
sequence gives a triangle, since the cone of the
inclusion maps by a quasi-isomorphism to the quotient.
This proves essential surjectivity and (2).

In particular a finite R-module U has finite projective
dimension **if and only if** Φ(U) is acyclic. This is a
finite test. Its stable maps from M(C) and its first s
Ext groups from M(C) are just H⁰,…,Hˢ of Φ(U) by (7).
For p=2 with C hereditary these are exactly the two
modules in [the description of every high syzygy](2026-12-25-135029-two-syzygies-on-a-hereditary-category-and-all-the-modules-they-give.md#3-two-functors-detect-all-high-syzygies).
The twist on going round the periodic complex accounts
for the action on both of them.

## 4. Growth and Auslander–Reiten

For every finite R-module U the numbers dim ΩⁿU are
bounded independently of n. Indeed (6) proves this for
MZ with Z projective over C since σ permutes the
indecomposable projectives. Bounded dimensions of
syzygies are equivalent to bounded dimensions of
projectives in a minimal resolution, by taking kernels
and covers. They are also equivalent to bounded
dimensions of Ext into the semisimple quotient of R,
by applying Hom from a minimal resolution. Thus the
property passes between any two terms of a short
exact sequence and the third, by the long exact
sequence. Now repeat the finite resolutions and
short exact sequences of the generation argument.

Consequently R satisfies ARC by the [growth forced by
rigidity](../../auslander-reiten-counterexample/notes/2026-12-08-165907-geometric-rigidity-bounds-the-number-of-small-syzygies-of-an-auslander-reiten-witness-over-any-field.md)
(proved/agent). In brief, if both Ext vanishings hold,
all minimal syzygies are rigid by dimension shifting.
After passage to an algebraic closure there are only
finitely many rigid isoclasses of bounded dimension.
A repetition gives a stable identity in positive
self-Ext unless the module was projective. This
argument needs no bound on p relative to gl.dim C.

For the hereditary input the mechanism is visible
even without rigidity of varieties. A nonzero rigid C-module
has positive Euler pairing with itself, which forces
maps at multiples of a power fixing the simple classes.
A module that moves without such returns must still
have a first extension. The algebra (1) preserves that
extension and the [single inclusion](../../auslander-reiten-counterexample/notes/2026-12-25-141041-delete-one-corner-of-a-square-and-take-one-inclusion.md#4-the-inclusion-from-three-copies-of-m)
removes it over a further algebra.
