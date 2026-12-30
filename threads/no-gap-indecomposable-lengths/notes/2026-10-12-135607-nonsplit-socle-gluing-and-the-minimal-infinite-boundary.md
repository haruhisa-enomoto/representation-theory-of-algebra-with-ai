# Nonsplit socle gluing and the minimal representation-infinite boundary

Date: 2026-10-12T13:56:07+09:00
Agent: OpenAI assistant in pi (constructing agent)
Status: proved/agent for the stated constructions and reductions; the general representation-infinite no-gap target remains open here; no independent audit, owner verification, or novelty claim

## Scope and conclusions

The owner requested an attack on representation-infinite no-gap over perfect
fields, explicitly permitting development of new theory. This is a directed
investigation in the existing thread. All modules below are finite left
modules, and length means composition length.

The main progress is a division-ring version of the consecutive-length
construction in Bongartz's non-distributive argument:

**Theorem A.** Let B be a basic finite-dimensional algebra over any field.
Suppose it has nonzero two-sided ideals I₁,I₂ with I₁∩I₂=0, annihilated on
both sides by J=rad B, and supported at the same primitive pair:

    I₁=e I₁ f,       I₂=e I₂ f,       I₁+I₂ ⊂ J.

Then B has an indecomposable module of EVERY positive composition length.
The ideals need not be isomorphic as bimodules. The conclusion transports
through quotient inflation and Morita equivalence.

**Theorem B.** Let A be basic finite-dimensional over a perfect field. If
some corner eAf is not uniserial as an (eAe,fAf)-bimodule, then A has an
indecomposable module of every positive length. In particular this holds
whenever the two-sided ideal lattice of A is nondistributive.

Theorem B covers a strictly larger class than nondistributive algebras over
nonsplit fields; Section 5.1 gives a real local example with distributive
ideal lattice. It is not a solution of the remaining case in which all corner
bimodules are uniserial. Section 5.2 exhibits a minimal representation-infinite
algebra already inside that remaining case.

Sections 6–7 give an exact finite extension-matrix description of a nonlocal
minimal infinite algebra over arbitrary fields and a semisimple-layer
realization lemma over perfect fields. The latter controls indecomposability
but retains the actual endpoint-length weights; it is not itself no-gap.

## 1. Compressing two socle ideals to two simple socles

Put P=Bf and T=top P. Let S be the simple at e. Each I_a, viewed as a left
module, is a nonzero finite sum of S, so choose an epimorphism
π_a:I_a→S and put K_a=ker π_a, for a=1,2. Set

    U=P/(K₁⊕K₂),       d=l(U).

U has simple top T and hence is indecomposable. It contains two independent
simple socle submodules V,W, images of I₁,I₂, identified with S via π₁,π₂.
They lie in rad U, so d≥3. Let x be the image of f, a generator of U.

The elementary detection property needed below is this:

> If y has nonzero image in top U, then I_a y=S_a (a=1,2), where
> S₁=V and S₂=W. Both ideals annihilate JU.

For proof, let D=fBf/fJf, a division ring, and write the top coordinate of y
as c≠0 in D. The action of I_a on y is the image under π_a of I_a c.
Right multiplication by c is an automorphism of the right D-module I_a.
Consequently I_a c=I_a and π_a(I_a c)=S. This uses no embedding D→fBf:
all products on I_a depend only on the residue class because I_a J=0.

For a direct sum of copies of U this gives coordinate detection: if all
I₁-images of a vector have zero component in a selected V-coordinate, its
corresponding top coordinate must be zero. This remains true in a quotient
in which the selected V-coordinates survive independently.

This compression is the first change from the split proof. A whole simple
bimodule can have left length larger than one; we take a simple LEFT-module
quotient, not an unsupported one-dimensional k-subspace.

## 2. Chain quotients and the idempotent argument

For n≥2 let M=U^n, with generators x_i and copies V_i,W_i of S. Use the
chosen identifications with S to define

    Z₀ = Σ_(i=1)^(n−1) im(S → W_i⊕V_(i+1), s ↦ (s,−s)),
    H  = V₁⊕⋯⊕V_n.

Then Z₀≅S^(n−1), Z₀⊂JM, Z₀∩H=0, and (Z₀+W_n)∩H=0.
Consider any submodule Z with

    Z₀⊂Z⊂JM,       Z∩H=0,
    and either Z=Z₀ or W_n⊂Z.

We prove that N_Z=M/Z is indecomposable. Continue to use V_i,W_i for their
images. In N_Z, W_i=V_(i+1) for i<n; W_n is either independent of H or zero.

For a subspace L of N_Z set

    R(L) = {y : I₁ y ⊂ I₂ L},

where I₂ L means the sum of its ideal-action images. The coordinate detection
in Section 1 gives

    R^j(N_Z)/JN_Z = the last n−j top coordinates,   0≤j≤n.

Indeed I₂ applied to the tail starting at coordinate j+1 spans V_(j+2),…,V_n,
possibly together with W_n. Since I₁ maps into H, taking its inverse-image
condition deletes precisely the first remaining top coordinate. Both ideals
annihilate JN_Z.

Every B-endomorphism preserves this flag: h(I_a y)=I_a h(y) in the required
inclusion sense, and induction gives hR^j(N_Z)⊂R^j(N_Z). Its induced top matrix
is therefore triangular over End_B(T), a division ring (with the appropriate
opposite convention).

Now take an IDEMPOTENT h. Each diagonal entry of this triangular matrix is
an idempotent in a division ring, hence is ε_i∈{0,1}. This avoids the false
nonsplit step of subtracting a common k-scalar from an arbitrary endomorphism.

The same diagonal ε_i occurs in h on V_i modulo the later V-coordinates.
To see this directly, express an arbitrary s∈V_i as a x_i with a∈I₁. Apply h,
use that I₁ kills the radical error, and use the triangular top matrix. Its
diagonal contribution is ε_i s. Applying I₂ gives the same assertion for W_i.
The seam W_i=V_(i+1) therefore forces ε_i=ε_(i+1). All diagonal entries agree.

If they are all zero, h is nilpotent on top N_Z and therefore nilpotent on
N_Z. Explicitly h^rN_Z⊂JN_Z implies h^(ra)N_Z⊂J^aN_Z. Since h is idempotent,
h=0. If they are all one, apply the same argument to 1−h to get h=1.
There is no nontrivial idempotent, so N_Z is indecomposable.

No identification of the two bimodule coefficient actions was needed. Only
0 and 1 were compared along seams. In particular I₁ and I₂ need not be
isomorphic as bimodules.

## 3. Filling ALL lengths, not an arithmetic progression

Choose Z_* maximal among submodules of JM containing Z₀+W_n and disjoint
from H, and put N=M/Z_*. It is indecomposable by Section 2. Its socle is H.

For this last assertion, a simple submodule outside JN splits off: its image
in the semisimple top is nonzero, and a projection of the top onto that image
composed with N→top N gives a retraction. This contradicts indecomposability,
since top N has length n≥2. A simple submodule of JN not contained in H would
have an inverse image in JM properly containing Z_* and disjoint from H,
contrary to maximality. Thus soc N=H.

Let N₀ be the submodule generated by x₁,…,x_(n−1). It contains H, since
W_(n−1)=V_n. For every submodule L with

    N₀ ⊂ L ⊂ N₀+JN

we claim L is indecomposable. Its socle is H. Its characteristic submodule

    K={y∈L:I₁y=0} = L∩JN

is also killed by I₂. Coordinate detection proves the equality. The same
R-flag as in Section 2, now on L/K, forces triangularity on its n−1 top
coordinates. For an idempotent, the diagonal entries are again 0 or 1.
The internal seams force them to agree. On V₁,…,V_(n−1) the induced socle
matrix is triangular with that diagonal; on V_n=W_(n−1) the last generator
forces the same diagonal. Thus h or 1−h is nilpotent on soc L. By Fitting's
lemma it is nilpotent on L: its invertible summand would otherwise have a
nonzero socle. Idempotence implies h=0 or 1, proving the claim.

Put L_n=nd−(n−1)=n(d−1)+1. A composition-series refinement from Z₀ to Z_*,
with prescribed FIRST step Z₀+W_n, gives indecomposable quotients of M in
every length from l(N) through L_n. This first step ensures that all later
quotients satisfy the hypothesis of Section 2.

A composition-series refinement from N₀ to N₀+JN gives indecomposables in
every length from l(N₀) through l(N)−1. The upper endpoint has codimension
one in composition length because it misses exactly the last top simple T.
Finally

    l(N₀) ≤ (n−1)d−(n−2) = L_(n−1),

since n−1 copies of U generate N₀ and the n−2 internal seams already lie in
the kernel. Hence these two flags cover the entire interval [L_(n−1),L_n].
For the start, the local module U has indecomposable quotients of all lengths
1,…,d=L₁. The intervals cover every positive integer, proving Theorem A.

This is a genuine consecutive-length argument. The sequence L_n alone would
not suffice. None of it assumes that a simple has k-dimension one.

## 4. Nonuniserial corners reduce to Theorem A over perfect fields

Let k be perfect, A basic, J=rad A, R=eAe, Q=fAf, and M=eAf. The algebra
Λ=R⊗_k Q^op has

    rad Λ=(rad R)⊗Q^op + R⊗(rad Q)^op,

because the displayed ideal is nilpotent and its quotient is a tensor product
of separable semisimple k-algebras, hence semisimple. Thus the radical layers
of the corner bimodule are given by

    M₀=M,       M_(r+1)=(eJe)M_r+M_r(fJf).

If each nonzero layer M_r/M_(r+1) is simple, M is uniserial. Indeed, for a
nonzero subbimodule N take its first nonzero layer r. Its image generates the
simple top of M_r, and Nakayama applied to M_r/N gives N=M_r. Thus if M is not
uniserial, some layer has at least two simple summands.

Choose a subbimodule K with M_(r+1)⊂K⊂M_r and

    M_r/K ≅ W₁⊕W₂

for two nonzero simple bimodules, possibly nonisomorphic. Here M_r⊂J: this is
automatic if e≠f; if e=f, the zeroth layer is the division algebra R/rad R,
simple as its own bimodule, so r≥1.

Let I be the two-sided ideal generated by K, JM_r and M_rJ. Then I⊂J and

    eIf=K.

To check the nontrivial containment, sandwich each generator by eA and Af.
The K term gives R K Q=K. The JM_r term gives (eJe)M_r Q⊂M_(r+1), and the
M_rJ term gives R M_r(fJf)⊂M_(r+1). The reverse inclusion is immediate.

In B=A/I, the image of M_r is a two-sided socle ideal isomorphic to W₁⊕W₂,
supported at (e,f). Its two summands are ideals with zero intersection. Theorem
A applies to B, and inflation proves Theorem B for A.

If all corners are uniserial bimodules, the map sending a two-sided ideal L
to the tuple (eLf) embeds the ideal lattice into a finite product of chains,
preserving sums and intersections. The ideal lattice is then distributive.
Its contrapositive proves the asserted nondistributive case. Morita reduction
preserves composition lengths and the ideal lattice.

Perfectness is used in the corner reduction, not in Theorem A. No claim here
removes it from that tensor-radical argument.

## 5. Two examples delimit the improvement

### 5.1 A distributive ideal lattice is not the remaining condition

Over R let D=C and let

    B = D ⋉ (D_id ⊕ D_conj)

be the square-zero extension, with the usual left D-action on both radical
summands, usual right action on the first, and conjugate right action on the
second. The two summands are nonisomorphic simple D-D-bimodules: a bimodule
map between them would force i=-i on a nonzero image.

As a real algebra B is local of dimension six. The radical's bimodule
submodules are exactly 0, the two summands, and their sum, because
C⊗_R C^op≅C×C and the two simple types occur once each. Any ideal not in the
radical contains a unit, so the ideal lattice consists of these four ideals
and B. It is distributive. Nevertheless Theorem A applies and gives every
positive composition length. This is a strictly nonsplit improvement over
an ideal-nondistributivity-only criterion.

### 5.2 Uniserial corner bimodules still allow minimal infinity

Over R consider

    A = [ H  H ]
        [ 0  R ],

where H is the real quaternion division algebra and the off-diagonal entry
is its natural H-R-bimodule. Every nonzero corner is simple as a bimodule,
hence uniserial. The radical J is the single off-diagonal simple bimodule.
Every nonzero ideal contains J: multiplication of any element with a nonzero
diagonal component by a suitable radical element gives a nonzero element of
J, and J is simple as a bimodule. Thus every proper quotient is semisimple.

For each complex subfield L=R+Ru of H, with u²=-1, take the representation
with sink H, source R², and arrow map H⊗_R R²→H specified by (1,u).
An endomorphism on H is right multiplication by q. Compatibility says
Lq⊂L, so q∈L, and its source map is uniquely determined. The endomorphism
ring is L, a division ring, and the module is indecomposable of length three.
An isomorphism between the modules for L,L' would give Lq=L'. Then q∈L'
from 1∈L, so q⁻¹∈L' and L=L'. There are infinitely many such complex
subfields. Therefore A is minimal representation-infinite.

This is NOT a no-gap counterexample. It shows that the remaining uniserial-
corner class contains genuine nonsplit minimal infinite species, even with
only two simples. The argument above does not extract all lengths from a
single large simple bimodule.

## 6. The form of a minimal counterexample and its finite torsion halves

Fix a perfect field. If no-gap fails, choose a counterexample of least
k-dimension and then take its basic connected representative. Let m be a
missing length with some indecomposable of larger length. By the preceding
finite-type result this algebra A is representation-infinite.

Every proper quotient satisfies no-gap by minimality. If one were
representation-infinite, Brauer–Thrall I would give unbounded indecomposable
lengths in it, and no-gap would then give length m, a contradiction. Thus A is
minimal representation-infinite. Moreover every indecomposable over a proper
quotient has length <m, since otherwise that quotient's no-gap gives m.
Theorem B forces every corner bimodule of A to be uniserial.

There are finitely many ideals: if c_ij is the composition length of e_iAe_j
as an (e_iAe_i,e_jAe_j)-bimodule, the component map gives the bound

    number of ideals ≤ ∏_(i,j)(c_ij+1).

Thus only finitely many indecomposables are nonfaithful, as they are the union
of the finite lists for nonzero proper quotient ideals. Each has length <m.
Every indecomposable of length at least m is faithful. These are necessary
conditions, not a contradiction or a resolution.

The following finite description does NOT need perfectness. Let A be a basic
minimal representation-infinite algebra over any field with at least two
simples. Choose a nonzero bimodule-simple ideal I⊂J, killed by J on both
sides, supported at (p,q). Such an ideal exists inside the last nonzero
radical power. Pick a nonempty proper set Σ of vertices containing p.

Let T consist of modules supported on Σ, and let F consist of modules with
no simple Σ-supported submodule. The largest Σ-supported submodule t(M)
gives a functorial exact sequence

    0 → t(M) → M → M/t(M) → 0,       t(M)∈T, M/t(M)∈F.

T is the module category of the proper quotient by the complementary vertex
ideal, so has finitely many indecomposables. For N∈F, IN is a semisimple
submodule supported at p and hence zero. Thus F is a full additive subcategory
of mod(A/I), also with finitely many indecomposables. Hom(T,F)=0.

Every extension of F∈F by T∈T has T=t(M). The resulting functor to triples
(T,F,ξ∈Ext¹_A(F,T)), with endpoint-compatible morphisms, is full and
essentially surjective. Its kernel on Hom(M,M') is Hom_A(F,T'), embedded
via quotient and inclusion; composition of two kernel maps is zero. It
preserves and reflects isomorphism classes and indecomposability: endpoint
isomorphisms lift by Yoneda compatibility and the short five lemma; an
idempotent pair splits both endpoints, and compatibility kills the two
off-diagonal extension classes, giving a direct sum of middle terms.

Hence the remaining nonlocal problem is an EXACT extension-matrix problem
between two finite lists. Its length is

    l(M)=Σ_i a_i l(T_i)+Σ_j b_j l(F_j).

The weights are genuine composition lengths, not all one. This extends the
previous split torsion-gluing construction without any one-dimensional-ideal
assumption. Local minimal infinite algebras are not excluded by this argument.

## 7. Lifting semisimple extension matrices over perfect fields

Here is a usable sufficient construction inside such finite matrix problems.
More generally let T=⊕T_i and F=⊕F_j be finite sums of distinct indecomposables
with Hom_A(T,F)=0. Put

    R=End_A(T), Q=End_A(F), E=Ext¹_A(F,T).

Let E'⊂E be an R-Q-subbimodule and put

    W=E'/((rad R)E'+E'(rad Q)).

For perfect k choose semisimple complements R₀⊂R and Q₀⊂Q, compatible with
the summand idempotents. Since R₀⊗Q₀^op is semisimple, the quotient E'→W
has an R₀-Q₀-bimodule section s.

A matrix w of elements of the corresponding blocks of W, with endpoint
multiplicities a_i,b_j, specifies an extension matrix s(w) and hence a
middle module M_w. Define End_W(w) to be its endpoint-matrix stabilizer over
R₀,Q₀: pairs (a,b) satisfying a w=w b, with the natural block conventions.
Then

    End_A(M_w) → End_W(w)

is surjective with nilpotent kernel. Indeed every middle map induces endpoint
maps because Hom(T,F)=0. Reducing their compatibility modulo endpoint radicals
gives the displayed homomorphism. Conversely a stabilizing pair over R₀,Q₀
stabilizes s(w), by bimodule linearity, and lifts to a middle map by Yoneda.
Pairs trivial in the semisimple quotient form an ideal of the nilpotent
endpoint radicals; the additional kernel of passing from middle maps to
pairs is square-zero. Their combined kernel is therefore nilpotent.

Consequently M_w is indecomposable if and only if the finite-dimensional
stabilizer algebra End_W(w) is local. Isomorphic M_w's give isomorphic W-matrices
on reduction; conversely an isomorphism of W-matrices lifts via s and the short
five lemma. Thus this realizes and reflects the matrix isomorphism classes,
with exact length

    l(M_w)=Σ_i a_i l(T_i)+Σ_j b_j l(F_j).

This is an object-level realization and endomorphism-ring theorem; no exact
functor on an unspecified source category is claimed. When W is interpreted
as a semisimple bipartite matrix problem it supplies a species-type source
of indecomposables, but the displayed weights must still be addressed to get
consecutive A-lengths.

The sufficient condition is not asserted necessary for representation infinity.
The earlier split counterexamples to detection by one fixed Ext top or one
Hom-separated pair remain in force. In particular this lemma is not a claim
that every remaining minimal infinite algebra contains an ordinary Kronecker
embedding with simple endpoints.

## 8. Sources, attempted routes, and precise remaining obstruction

The interval construction is an adaptation of Bongartz, *Indecomposables live
in all smaller lengths*, arXiv:0904.4609v2, Section 1, Lemma labelled `nondis`.
Checked local TeX: `references/items/arxiv/0904.4609v2/source/arxiv-source.tex`,
lines 91–159. That source assumes splitness (explicitly at line 91). The
[earlier split reconstruction](../../multiplicative-basis-conceptual-proof/notes/2026-09-09-084030-two-socle-elements-give-consecutive-lengths-and-families.md)
is the prior repository comparison. The changes here are compression to two
simple left-module socles, ideal-valued detection flags, and the triangular
idempotent argument. Credit for the chain-and-two-flags mechanism stays with
Bongartz. No BTII representation embedding or parameter-rank conclusion is
asserted by Theorem A.

Brauer–Thrall I is used only for the minimal-counterexample reduction, at its
artin-algebra scope. Checked source: Idun Reiten, *The use of almost split
sequences in the representation theory of artin algebras*, Theorem 2.1.4,
printed p. 42, PDF p. 14, visually checked in
`references/derived/pages/the-use-of-almost-split-sequences-in-the-representation-theory-o_p14.png`.
The source attributes the field result to Roiter and the artin-ring version
to Auslander; these are classical inputs, not session proofs.

The finite torsion-gluing mechanism is the arbitrary-field extension of
[the earlier finite-halves note](../../multiplicative-basis-conceptual-proof/notes/2026-09-09-105135-finite-torsion-halves-and-canonical-extension-gluing.md).
Section 7 uses Wedderburn–Malcev over perfect fields and semisimplicity of
tensor products of separable semisimple algebras. The construction and its
nilpotent-kernel argument are given here in full; no new priority claim is made.

The finite-type companion argument does not immediately exhaust the infinite
case: maps in the infinite categorical radical may disappear under associated
grading, and an infinite category does not provide the finite abelian-realization
step used previously. Positive grading alone also does not force directed
covering intervals, as the existing Kronecker example in the finite-type note
already shows.

The residual issue is therefore specific. One must obtain consecutive ORIGINAL
composition lengths in minimal infinite algebras with uniserial corner
bimodules, including single simple bimodules of nontrivial left/right valuations.
Section 5.2 shows why repeating the two-independent-ideals construction does
not exhaust these. The finite extension description and Section 7 give a
controlled place to construct modules, but do not remove the endpoint-length
weights or prove that an appropriate semisimple matrix subproblem must occur.
The general representation-infinite target remains unresolved.

All arguments and examples in this note are symbolic. There was no QPA run,
computational search, data certificate, manuscript change, or independent audit.

## Canonical implications

- Add the nonsplit two-socle/corner criterion and minimal-counterexample
  reduction to this thread's catalog, retaining the unrestricted question open.
- Strengthen the existing finite torsion-gluing claim
  `multiplicative-basis-conceptual-proof:52` to arbitrary fields, with its older
  split-specific refinements kept at their original scope.
- Add the semisimple extension-matrix realization lemma here as a reusable
  sufficient construction, not an equivalent-strength resolution.
- Keep the older split two-socle claim :49: it additionally gives a specific
  representation embedding and parameter families not claimed in this note.
- Record the owner's new representation-infinite directed investigation and
  current uniserial-corner boundary; do not mark the full target solved.
