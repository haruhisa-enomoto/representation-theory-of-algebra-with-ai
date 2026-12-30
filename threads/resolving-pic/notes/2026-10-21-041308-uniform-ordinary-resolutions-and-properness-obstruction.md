# Uniform finite ordinary resolutions and failure of properness transport

Date: 2026-10-21T04:13:08+09:00
Agent: /root/nakayama_extension (construction); /root/tensor_goodness (Iyama source check); /root (integration)
Status: `proved/agent`, not independently audited or owner-checked.

The general construction below concerns finite modules over an Artin
algebra. The explicit example works over every field. No computation is
used. The example refutes transport of given proper resolutions; it does
not refute existence of a different finite proper resolution.

**Theorem.** Every contravariantly finite resolving subcategory C of
finite modules over an Artin algebra has a finite object E₀∈C and
an integer d≥0 such that every X∈C has an ordinary exact resolution

    0 → E_d → ... → E₀' → X → 0,       E_i∈add E₀.

One can require E₀ to contain an ambient projective generator and the
relative injective cogenerator T. This does not assert that these
resolutions remain exact after applying Hom(E₀,−).

The proof combines the special-approximation horseshoe established
below with Iyama's finite enlargement theorem, using the source check
supplied by `/root/tensor_goodness`. The pair-theoretic transport,
uniform-bound deduction, and explicit properness counterexample are
constructed here.

## Setup

Let (C,V) be a complete hereditary cotorsion pair in mod A, with C
resolving and core C∩V=add T. Choose minimal special right C-approximations

    0 → V_Y → C_Y → Y → 0

for finite A-modules Y. Thus C_Y∈C and V_Y∈V. If Y∈C, use the identity
approximation. A proper add M-resolution is an exact resolution whose
image under Hom_A(M,−) remains exact.

Given a finite module M, put

    E = add(T⊕C_M).

If M contains an ambient projective generator P, then so does C_M.
The question is whether
finite proper add M-resolutions of C-objects transport to finite proper
E-resolutions by approximating their terms.

Ordinary finite resolutions admit the following transport. Properness
does not survive in general.

## The special-approximation horseshoe

For an exact sequence

    0 → L → M₀ → N → 0,

and chosen special right C-approximations of L and N, there is a
commutative diagram of short exact rows

    0 → C_L → B → C_N → 0
        ↓      ↓     ↓
    0 → L   → M₀ → N   → 0

whose three vertical maps are epimorphisms with kernels in V. Moreover

    B ≅ C_(M₀) ⊕ T₀

for some T₀∈add T.

To construct the diagram, pull the lower extension back along C_N→N.
The resulting sequence

    0 → L → W → C_N → 0

lifts along C_L→L: in the long Ext sequence, the obstruction to lifting
its class from Ext¹(C_N,L) to Ext¹(C_N,C_L) lies in
Ext²(C_N,V_L), which vanishes by heredity of the cotorsion pair.
Choose a lifted extension

    0 → C_L → B → C_N → 0.

Its pushout along C_L→L is W, and the induced epimorphism B→W has
kernel V_L. The pullback projection W→M₀ is an epimorphism with
kernel V_N. Consequently the composite B→M₀ has a kernel V_B in
an exact sequence

    0 → V_L → V_B → V_N → 0.

Thus V_B∈V. Also B∈C by extension closure. Hence B→M₀ is a special
right C-approximation.

It remains to justify the assertion about its extra terms; their
membership in add T is essential here. Let c:C_(M₀)→M₀ be the chosen
minimal approximation and b:B→M₀ the constructed one. The approximation
properties give maps

    i:C_(M₀)→B,       q:B→C_(M₀)

with bi=c and cq=b. Since cqi=c, right minimality makes qi invertible.
After adjusting i, take qi=1. Thus B=C_(M₀)⊕D, and b=(c,0) in this
decomposition. Its kernel is V_(M₀)⊕D. Since V_B∈V and B∈C,
summand closure gives D∈C∩V=add T. Take T₀=D.

In particular this construction does not assert that the special
approximation kernels V_Y themselves lie in E. They need not. It is
the redundant summand of B, after comparing two approximations of the
same middle module, that lies in add T.

## Finite ordinary resolutions transport

Suppose X∈C has an ordinary exact add M-resolution

    0 → M_n → M_(n−1) → ... → M₀ → X → 0.

Choose special right C-approximations of every kernel in this resolution,
using the identity for X. Apply the preceding construction to each
successive short exact sequence. Splicing the resulting short exact
sequences gives

    0 → C_(M_n) → B_(n−1) → ... → B₀ → X → 0,

where

    B_i ≅ C_(M_i)⊕T_i,       T_i∈add T.

Minimal right approximations respect finite direct sums and summands.
Since M_i∈add M, each C_(M_i) belongs to add C_M. Therefore this is
an ordinary E-resolution of length at most n.

If the input ordinary resolution lengths have a common bound d, this
construction supplies the same bound d for the output ordinary
resolutions. It supplies no bound for proper E-resolution dimension.

## Uniform finite ordinary resolution dimension for C

Let now C be any contravariantly finite resolving subcategory of mod A.
Use its established finite complete hereditary pair (C,V) and finite
core add T.

Iyama's finite enlargement theorem supplies a finite
generator-cogenerator M with

    g = gl.dim End_A(M)^op < ∞.

For example, apply the theorem to A⊕DA, where D is the usual Artin
duality: enlarge it by finitely many modules so that the endomorphism
algebra is quasi-hereditary. The resulting M still contains A⊕DA.

The checked input supplied by `/root/tensor_goodness` is Osamu Iyama,
*Representation dimension and Solomon zeta function*,
[arXiv:math/0308010v2](https://arxiv.org/abs/math/0308010v2),
Theorem 3.4.1 and Corollary 3.4.2. Its local source is
`references/items/arxiv/math-0308010v2/source/arxiv-source.tex`,
lines 650–660, with theorem-label definitions at lines 164–165.
The source check is preserved in the
[Iyama radical-image boundary note](2026-10-21-040916-iyama-radical-image-boundary.md).
It explicitly covers arbitrary Artin algebras. That checked literature
input is used here without an independent audit.

Every finite A-module X has a proper add M-resolution of length at
most g. Indeed, take successive right add M-approximations. They are
epimorphisms since M contains A. Applying H=Hom_A(M,−) gives a
projective resolution of H(X) over End_A(M)^op. After at most g
steps the resulting H(K) is projective. Since M is a generator, H
is fully faithful, and its projective objects among these represented
modules are exactly H(add M). Hence K∈add M and the resolution
terminates. This uses g as a safe bound; no sharper numerical
representation-dimension formula is needed.

Now set

    E₀ = T⊕C_M.

This is a finite C-object. Since A is a summand of M, its identity
right C-approximation occurs in C_M, so E₀ contains an ambient
projective generator. Apply the preceding ordinary-resolution
transport to every X∈C. It gives an ordinary add E₀-resolution
of length at most g, uniformly in X.

The uniform bound is therefore finite for every contravariantly
finite resolving C, without a finite ordinary projective-dimension
or syzygy-finiteness assumption on C. It controls resolutions by
the selected nonprojective modules E₀; it is not a bound on
ambient projective dimensions.

This theorem does not prove resolving PIC. In particular it does
not give finite projective dimensions for Hom(E₀,K) over End(E₀)^op,
which require proper add E₀-resolutions. The following example
shows exactly why properness cannot be inferred from the construction.

## A₃: properness fails even for the exact minimal construction

Let k be any field. Use the category of representations of

    1 → 2 → 3

as the left module category of A. Equivalently, if paths are multiplied
in traversal order, take A to be the opposite of that path algebra.
Write [i,j] for the interval representation supported from i to j.
The projectives and injectives are

    P₁=[1,3],   P₂=[2,3],   P₃=S₃=[3,3],
    I₁=S₁,     I₂=[1,2],   I₃=P₁.

Take

    C=add(P₁⊕P₂⊕P₃⊕S₂).

This is resolving and contravariantly finite. One direct description
of C is the representations for which the composite map from vertex 1
to vertex 3 is injective. Inspection of the six interval indecomposables
gives this description. The condition is closed under submodules and
extensions, and all three projectives satisfy it. Finite type gives
contravariant finiteness.

Its relative injective cogenerator is

    T=P₁⊕P₂⊕S₂.

Indeed, the only nonprojective indecomposable of C is S₂, with resolution

    0 → P₃ → P₂ → S₂ → 0.                         (1)

Applying Hom(−,Y) for the four indecomposables Y of C shows that
Ext¹(S₂,Y) vanishes except when Y=P₃, when it is k.
This identifies the relative injectives. The sequence (1) embeds P₃
into the relative injective P₂ with cokernel in C, and the other
indecomposables are already relative injective.

Let the ambient finite-resolution generator-cogenerator be

    M=A⊕DA,
    add M=add(P₁⊕P₂⊕P₃⊕S₁⊕I₂).

The only ambient indecomposable missing from add M is S₂. Sequence
(1) is a proper add M-resolution of S₂: maps from projective summands
lift through P₂→S₂, while

    Hom(S₁,S₂)=0=Hom(I₂,S₂).

Every other indecomposable has a trivial add M-resolution. Hence
every ambient module has proper add M-resolution dimension at most one.
In particular End_A(M) has global dimension at most three. For
completeness, a presentation of any module over End_A(M)^op lifts to
a map M₁→M₀ with M_i∈add M; its second syzygy is Hom(M,K), where
K is the kernel of that map. A proper add M-resolution of K of
length at most one gives the bound three.

Now compute the minimal right C-approximations of M's summands.
They are identities on the projectives. The approximation of S₁ is
the quotient P₁→S₁. For I₂ it is

    p:P₁⊕S₂ → I₂,      p=(q,j),                   (2)

where q is the usual quotient P₁→I₂ and j is the socle inclusion
S₂→I₂. Every map from a projective lifts through q, and every map
S₂→I₂ is a multiple of j, so p is a right C-approximation.

It is minimal: Hom(P₁,S₂)=Hom(S₂,P₁)=0 and both summands have
endomorphism ring k; an endomorphism u with pu=p must have both
diagonal scalars equal to one. The kernel of p is P₂. In coordinates
at vertex 2, p is (u,v)↦u+v; its kernel line maps isomorphically
along the arrow to the vertex-3 space. This is exactly [2,3].

Thus

    add C_M=C,
    E=add(P⊕T⊕C_M)=C.

The terms P₂,P₃ in the proper M-resolution (1) already belong to C.
Their minimal right C-approximations are therefore identities.
Nevertheless the resulting sequence (1) is not E-proper:

    id_(S₂) does not lift through P₂→S₂.

Such a lift would split the nonsplit sequence (1). Equivalently,
Hom(S₂,P₂)=0 whereas Hom(S₂,S₂)=k.

The change in test objects is explicit. The ambient generator did not
contain S₂, so properness imposed no lifting condition for its identity.
Approximating the different summand I₂ recruits S₂ through (2), and
E-properness imposes precisely that new condition. This failure occurs
even though every term of the original resolution is already fixed by
the approximation operation.

There is no claim here that S₂ has infinite proper E-resolution
dimension. It has dimension zero, since S₂∈E. A different resolution
repairs the failure. The example refutes preservation of properness
under the proposed transport, not the existence of some other finite
proper E-resolution or some suitable finite enlargement.

## Terminology: a dimension-minimizing Auslander generator

On representation-finite A₃, M=A⊕DA is not an Auslander generator
if that term requires attaining representation dimension: the minimum
is two and the displayed M omits S₂. The example above concerns the
finite-resolution generator-cogenerator needed for an Iyama-type
transport argument.

If the stricter terminology is desired, the same failure also occurs
with a dimension-minimizing generator after a harmless direct product.
Let K be the Kronecker algebra and set

    A'=A×K,
    C'=C×mod K,
    M'=M⊕(K⊕DK).

Over a hereditary Artin algebra H, every quotient of an injective is
injective: dimension shifting gives Ext¹(−,Q)=0. Therefore every
module Y splits as its injective trace plus a module Y' receiving
no nonzero maps from injectives. The identity on the trace together
with a projective cover of Y' is a proper add(H⊕DH)-approximation
whose kernel is projective. Thus all these proper resolutions have
length at most one, and the endomorphism global dimension is at
most three. It follows that End_(A')(M') has global dimension at
most three.

For clarity, the lower bound does not require a source-specific
representation-dimension formula. If a generator-cogenerator N
has endomorphism global dimension at most two, embed any module Y
into an injective and then embed the cokernel into another injective.
Applying Hom(N,−) makes Hom(N,Y) a second syzygy, hence a projective
endomorphism-module. The fully faithful functor Hom(N,−) then gives
Y∈add N. The algebra is representation-finite. The Kronecker algebra
is representation-infinite over every field, for example by its
indecomposable preprojectives of unbounded dimension. Thus A' has
representation dimension three and M' attains it.

Approximations over a product are componentwise. On the A₃ component,
the proper resolution (1) and its failure of E-properness are unchanged.
This supplies the same counterexample to transport with an Auslander
generator in the strict sense. It remains a counterexample to
transported properness, not to finite proper-resolution existence.

## What remains open in this attack

The special-approximation horseshoe gives a finite ordinary E-resolution.
For each of its conflations

    0 → L' → E₀ → N' → 0,

the missing properness condition is exactly vanishing of its connecting
map

    Hom_A(E,N') → Ext_A¹(E,L').

The example realizes a nonzero such map. Completeness and heredity
control Ext from C to V; they do not kill this Ext group between two
C-objects. No argument here bounds the number of further E-approximation
steps needed to repair the defect.

No computational data outputs were produced. The construction does not
use an Auslander–Solberg relative exact structure.

## Canonical implications

Claim 32 records uniform finite ordinary resolution dimension for every
contravariantly finite resolving category over an Artin algebra, together
with the length-preserving transport through special approximations.
The A₃ example separates this theorem from proper-resolution transport.
The [criterion in claim 27](2026-10-21-040329-finite-syzygy-euler-relations-and-resolution-criterion.md)
requires proper resolutions, so the new ordinary-resolution bound does
not establish it or resolve PIC. The lead integrated the constructing
agent's proof without an independent mathematical audit.
