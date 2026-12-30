# Second-syzygy tensor detection and the canonical self-injective endpoint

Date: 2026-10-21T07:07:45+09:00
Agent: /root/ar_boundary; integrated by /root.
Status: `proved/agent`; not independently audited or owner-checked.
Scope: Artin algebras. The initial proof treats finite modules and
finite two-periodic complexes; the final extension treats arbitrary
projective terms and proves large endpoint density.
The self-injective base pair here is the endpoint
(mod A,proj A); this does not prove resolving PIC for other pairs.

Provenance: `/root` proposed using the first two syzygy presentations
and tensoring with the periodic complex. The sincere-top detection
of radical cycles, its extension to arbitrary Artin algebras, and
the self-injective endpoint proof below were constructed by this
agent. The canonical candidate of claim 37 is an established input from
[the simple-envelope construction](2026-10-21-063112-periodic-derived-converse-and-simple-envelope-candidate.md),
not independently rechecked here.

## A tensor-conservativity lemma

Let A be an Artin algebra, J=rad A, and let S=(A/J)_A be the right
semisimple quotient. Choose a projective presentation of the right
radical

    0 -> L -> P_1 --p--> J -> 0,                          (1)

so L is a second right syzygy of S. We may take p to be its projective
cover. Suppose the semisimple right module

    top L=L/LJ

is sincere: it contains every simple right A-module as a summand.

**Theorem.** For every finite two-periodic complex Y of projective
left A-modules, acyclicity of L tensor_A Y implies that Y is
contractible. The converse is immediate.

The tensor complex is a complex of modules over the commutative
Artin base, or equivalently of abelian groups with that scalar action.
The statement does not require A to be commutative or self-injective.

### Minimal reduction

Split off contractible disks from Y until both differentials are
radical maps between finite projectives. This is a finite process.
Indeed a nonradical entry between indecomposable projective summands
is an isomorphism. Row and column operations isolate it as an
identity block in one differential; the equations d squared=0 force
the corresponding row and column of the other differential to be
zero. Hence that block is a disk and can be removed.

We may assume Y is minimal, meaning

    d_Y^i(Y^i) contained in JY^(i+1).                    (2)

Tensoring a removed disk remains contractible. It suffices to prove
that a minimal Y under the hypothesis is zero.

### Sincere top forces every ordinary cycle into the radical

Write Z_i=ker(d_Y^i), without assuming Y acyclic. The image of

    L tensor_A Z_i -> L tensor_A Y^i

consists of cycles. Acyclicity of L tensor_A Y therefore puts this
image inside the boundaries. Projection to

    (L/LJ) tensor_A Y^i

kills every boundary, because (2) makes all the induced
differentials on (L/LJ) tensor_A Y zero. Since
L tensor Z_i -> (L/LJ) tensor Z_i is onto, it follows that

    (L/LJ) tensor_A (Z_i -> Y^i)

is the zero map.

Over A/J the module L/LJ is sincere semisimple. Its tensor functor
on finite left A/J-modules is exact and detects nonzero objects:
on each simple matrix-algebra factor it contains the corresponding
simple right module. Consequently it also detects the nonzero image
of a map between semisimple modules. Apply this to

    Z_i/JZ_i -> Y^i/JY^i.

The preceding tensor vanishing forces this map to be zero. Thus

    Z_i contained in JY^i             for i=0,1.          (3)

This is the point where sincerity is used. Mere nonzeroness of L
would not detect all projective vertices over a nonlocal algebra.

### The second-syzygy presentation forces ordinary homology to vanish

The left modules Y^i are projective, so tensoring (1) termwise is
exact:

    0 -> L tensor Y -> P_1 tensor Y -> J tensor Y -> 0.

By the assumed acyclicity this gives isomorphisms

    H_i(J tensor_A Y)
        = H_i(P_1 tensor_A Y)
        = P_1 tensor_A H_i(Y).                           (4)

The last equality uses that P_1 is a projective right A-module.
Compose (4) with the homology map induced by J->A. Its image in
H_i(Y) is precisely

    J H_i(Y).                                           (5)

Indeed the composite is induced by P_1->J->A; tensoring the
epimorphism P_1->J with H_i(Y) is still onto, and the image of
J tensor_A H_i(Y)->H_i(Y) is JH_i(Y). This argument involves
right-module tensor maps and is valid for noncommutative A.

There is also a termwise exact sequence

    0 -> J tensor_A Y -> Y -> (A/J) tensor_A Y -> 0.      (6)

The last complex has zero differentials by minimality. The map
H_i(Y)->H_i((A/J) tensor Y) sends a cycle to its image modulo JY^i;
it is zero by (3). The long exact sequence of (6) therefore makes

    H_i(J tensor Y) -> H_i(Y)

surjective. Combine this with (5) to obtain

    H_i(Y)=JH_i(Y).

These are finite left A-modules, so Nakayama's lemma gives H_i(Y)=0.

Now (4) also makes J tensor Y acyclic. Sequence (6) then makes
(A/J) tensor Y acyclic. Its differentials are zero, hence both its
terms vanish. Nakayama's lemma gives Y^0=Y^1=0. This proves the
theorem.

The proof separates the two hypotheses: sincere top gives (3), and
the second-syzygy presentation gives (5). Sincere top alone is
insufficient for an arbitrary right module L. For example, over the
dual numbers take L=A and Y=(A --epsilon--> A --epsilon--> A);
L tensor Y is acyclic while Y is not contractible.

## Why the sincerity hypothesis holds for the self-injective case

Suppose A is self-injective and has no semisimple block. Then none
of its simple right modules is injective. To see the block issue
directly, a simple injective is also projective. Any map from it to
another indecomposable projective, or from another indecomposable
projective to it, would split when nonzero. Thus it is orthogonal to
all the other projective types, and gives a semisimple direct factor
of A, up to the multiplicities in the regular module.

Fix a simple right module U and a minimal injective resolution

    0 -> U -> I^0 -> I^1 -> I^2 -> ... .

The term I^2 is nonzero. Otherwise U would have injective dimension
at most one. Since every injective is projective, the resulting
sequence 0->U->I^0->I^1->0 would split at I^1, making U injective,
a contradiction.

All maps obtained by applying Hom_(A^op)(S,-) to this minimal
injective resolution are zero: minimality makes each kernel
essential and therefore contain the socle. Since I^2 is nonzero,
we get

    Ext_(A^op)^2(S,U) != 0,         S=(A/J)_A.           (7)

On the other hand a minimal projective resolution of S computes
(7) from Hom_(A^op)(P_2,U), because its differentials are radical.
Here P_2 is a projective cover of L=Omega^2 S. Thus (7) says
exactly that U occurs in top L. This holds for every simple U, so
top L is sincere.

This argument uses only self-injectivity and the absence of a
semisimple block. No symmetry, splitting-field hypothesis, or
periodicity of the simple modules is required.

## Identification with the canonical Hom test

Retain self-injectivity. For each simple left module S_a, the minimal
two-step injective presentations defining the candidate give

    0 -> S_a -> I_a^0 -> I_a^1 -> M_a -> 0,
    M=direct-sum_a M_a.                                  (8)

Write (-)^*=Hom_A(-,A). Since A is a self-injective Artin algebra,
this is an exact duality between finite left and finite right
modules, with inverse Hom_(A^op)(-,A). The evaluation isomorphism
can be seen by taking finite projective presentations and applying
the two exact dual functors; it holds on projectives and hence on
their cokernels. In particular this duality sends simple left
modules bijectively to simple right modules and injective envelopes
to projective covers.

Dualizing (8) gives minimal right projective sequences

    0 -> M_a^* -> (I_a^1)^* -> (I_a^0)^* -> S_a^* -> 0.

Therefore M^* is the sum of the second right syzygies of one
representative of each simple right module. If A is not basic,
(A/J)_A contains these simples with additional positive
multiplicities. Taking minimal resolutions of direct sums shows

    add M^* = add Omega^2((A/J)_A).                       (9)

For a finite projective left module P, evaluation gives a natural
isomorphism

    M^* tensor_A P -> Hom_A(M,P),
    f tensor p |-> (m |-> f(m)p).                        (10)

It is an isomorphism for P=A and hence for all finite projectives
by sums and summands. Naturality makes (10) an isomorphism of
periodic complexes when P is replaced by Y. Thus

    Hom_A(M,Y) acyclic
      iff M^* tensor_A Y acyclic
      iff Omega^2((A/J)_A) tensor_A Y acyclic.             (11)

The last equivalence follows from (9), since acyclicity is preserved
by finite sums and direct summands.

Combining sincerity, the tensor theorem, and (11) proves:

**Canonical endpoint theorem.** If A is a self-injective Artin
algebra with no semisimple block, then for every finite two-periodic
projective left complex Y,

    Hom_A(M,Y) acyclic iff Y contractible.               (12)

In particular the canonical subcategory U_M of K_2(proj A) is zero.
The canonical finite right class is the projective class over the
periodic extension. It is consequently the right half of the
complete hereditary pair (all finite modules, projectives).

The injective and projective objects of the periodic module category
are respectively the disks on injective and projective A-modules.
They coincide here, so the endpoint pair just stated is complete
and hereditary and has exactly the required contractible core.

## Semisimple blocks and precise scope

For an arbitrary self-injective Artin algebra write

    A=A_ss times A_ns,

where A_ss is its semisimple direct factor and A_ns has no
semisimple block. On A_ss each minimal first envelope of a simple
is its identity, so its second cokernel M_a is zero. The canonical
Hom condition is therefore empty on that factor. Every module over
A_ss is projective, so the right class there consists of all finite
periodic modules.

On A_ns, theorem (12) makes the right class precisely the finite
projective periodic modules. Writing G_ss and G_ns for the two
periodic extensions, the canonical finite pair is therefore

    left  = proj G_ss times mod G_ns,
    right = mod G_ss times proj G_ns.                    (13)

Its core is proj G_ss times proj G_ns, namely all contractible
complexes on finite projective A-modules. Thus the canonical minimal
candidate succeeds at the self-injective endpoint over every Artin
algebra, including its semisimple factors.

The tensor theorem itself applies more generally to any Artin
algebra for which the second right syzygy of (A/J)_A has sincere
top. The final section below describes this condition through the injective
dimensions of the right simples and includes every nonsemisimple local
Artin algebra.

The preceding presentation used finite terms in its minimal
decomposition. The extension below removes this restriction and
establishes large endpoint density. Neither version supplies the
reflectivity or the finite-core representatives for a general
complete pair (C,V). General periodic goodness ascent and resolving
PIC remain open.

## Arbitrary projective terms and actual large endpoint density

Provenance of this extension: `/root` proposed the two-disk minimal
decomposition using nilpotent endomorphism kernels, observed that
J-nilpotence replaces the finite Nakayama step, and supplied the
local-Artin and simple-injective-dimension corollaries. This agent
developed the complete construction and the density consequence
below. The extension is `proved/agent`, not independently audited
or owner-checked.

### Minimal decomposition for an arbitrary periodic projective complex

Let J^ell=0 and let P be any projective left A-module, without a
cardinality restriction. The ring homomorphism

    End_A(P) -> End_(A/J)(P/JP)                          (14)

is onto. Indeed every endomorphism of P/JP gives a map P->P/JP,
which lifts along P->P/JP by projectivity of P. Its kernel consists
of maps with image in JP. A composition of ell such maps has image
in J^ell P=0, so this kernel is nilpotent.

A finite complete family of orthogonal idempotents lifts across a
nilpotent ideal. This elementary ring fact applies even when the
endomorphism ring is not Artinian. To recall a construction, if a
is an approximate idempotent with delta=a^2-a in a nilpotent ideal,
replace it by

    a-(2a-1)delta.

Its new error belongs to the square of the old error ideal. Iteration
gives an idempotent lifting the original one. Having lifted one
idempotent, lift the next in the complementary corner; induction
and the final complementary idempotent give a finite orthogonal
family summing to one.

We will also use the following consequence. A map u:P->Q between
arbitrary projectives which is an isomorphism modulo J is itself
an isomorphism. Lift its inverse modulo J to v:Q->P by projectivity
of Q. Both vu and uv are the identity modulo their respective
nilpotent kernels in (14), so both are invertible by a finite
geometric series. This gives a two-sided inverse to u.

Now let Y be any two-periodic complex of projective left modules.
Over the semisimple ring A/J split its top complex as

    Y^i/JY^i = H_bar_i direct-sum B_bar_i direct-sum C_bar_i,

where B_bar_i is the image of the preceding differential,
H_bar_i complements B_bar_i inside the kernel, and the differential
maps C_bar_i isomorphically onto B_bar_(i+1). These decompositions
exist for semisimple modules of arbitrary cardinality.

Lift the three idempotents in each degree through (14). We obtain
projective decompositions

    Y^i=H_i direct-sum B_i direct-sum C_i.

The block u:C_0->B_1 of d^0 is an isomorphism modulo J, and hence
an actual isomorphism. Relative to C_0 plus its complement in degree
zero, and B_1 plus its complement in degree one, write

    d^0 = [[u,a],[b,c]].

Gaussian row and column operations replace this by

    [[u,0],[0,c-bu^(-1)a]].

The equations d^1d^0=d^0d^1=0 then make the corresponding row and
column of d^1 zero, so this splits a possibly infinite disk on C_0.
The off-diagonal blocks a,b vanish modulo J, so these changes of
basis are the identity modulo J on the remaining top summands.
In particular the other block C_1->B_0 remains an isomorphism
modulo J. Split it off in exactly the same way, now using d^1.

After these two operations the remaining complex has zero
differentials modulo J. Thus every periodic projective complex,
of arbitrary cardinality, is isomorphic to the direct sum of a
minimal complex and two possibly infinite contractible disks.
There is no infinite elimination procedure or convergence issue.

### The tensor theorem without a finiteness restriction

Keep the finite right module L in (1) and its sincere top. Let Y
now have arbitrary projective terms, and suppose L tensor_A Y is
acyclic. Remove the two disks just constructed. The proof of (3)
works unchanged for the remaining minimal complex: a sincere
semisimple right module has a tensor functor detecting all nonzero
left A/J-modules, since every such module is a direct sum of simple
modules. Tensor remains right exact, so the passage from L tensor
Z_i to (L/LJ) tensor Z_i still holds.

The two termwise exact sequences and the homology calculations
(4)--(6) also remain valid. Arbitrary projective left modules are
flat, and the finite projective right module P_1 has an exact
tensor functor. They therefore give

    H_i(Y)=JH_i(Y).

No finite-generation hypothesis is needed to finish: iterate this
identity ell times to obtain H_i(Y)=J^ell H_i(Y)=0. The final
argument gives Y^i=JY^i, and hence Y^i=0 for the same reason.

Consequently the tensor theorem holds for all two-periodic
projective complexes, without cardinality restrictions:

    L tensor_A Y acyclic iff Y contractible.             (15)

### A broader description of the sincerity condition

For any Artin algebra and any simple right module U, the preceding
minimal-resolution calculation gives

    U occurs in top Omega^2((A/J)_A)
      iff Ext_(A^op)^2((A/J)_A,U) != 0
      iff id_(A^op)(U) >= 2.                             (16)

Infinite injective dimension is included. For the last equivalence,
a minimal injective resolution has a nonzero second term exactly
when the injective dimension is at least two, and maps from A/J
into this resolution have zero differentials. Thus sincerity is
equivalent to every simple right module having injective dimension
at least two. Formula (15) applies to every Artin algebra satisfying
that condition, not only to self-injective algebras.

In particular it applies to every nonsemisimple local Artin algebra.
Indeed L in a minimal sequence (1) cannot be zero. Otherwise J
would be a nonzero finite projective right module, hence free over
the local ring A; this contradicts

    0 < length(J_A) < length(A_A).

A nonzero finite module over this local ring has nonzero top, and
there is only one simple right module. Therefore top L is sincere.
This argument establishes the local corollary without assuming
self-injectivity or commutativity.

### The large canonical endpoint

Return to a self-injective Artin algebra A and the finite module M
in (8). The evaluation isomorphism (10) extends to arbitrary
projective left modules P. It holds for arbitrary free modules
because M is finitely generated and Hom_A(M,-) commutes with direct
sums; it then holds for their projective summands. Equations
(9)--(11) therefore apply to arbitrary periodic projective complexes.
Using (15), on A_ns the large canonical right class is precisely
the contractible complexes on arbitrary projective A_ns-modules.

Thus, with Mod and Proj denoting arbitrary modules and arbitrary
projectives, its exact form is

    R_can = Mod G_ss times Proj G_ns.                    (17)

It is the right class of the complete hereditary product pair

    (Proj G_ss times Mod G_ns,
     Mod G_ss times Proj G_ns).

Here each periodic algebra is again self-injective Artin, since
its injectives and projectives are respectively the disks on the
injectives and projectives of A. For a self-injective Artin algebra
these arbitrary injective and projective classes coincide as well.

Moreover the particular large class (17) is the filtered-colimit
extension of its finite restriction:

    R_can = Ind(R_can intersect mod G).                  (18)

For the semisimple-block factor every module is the filtered union
of its finite submodules. For the projective factor, every projective
over an Artin algebra is a direct sum of finite indecomposable
projectives. This last fact can also be obtained from (14): choose
a direct sum P' of finite projective covers with the same top as P,
lift the chosen top isomorphism P'/JP' -> P/JP to a map P'->P,
and use the invertibility argument after (14). Thus the contractible
complexes in (17) are direct sums of finite projective disks and
are filtered colimits of their finite partial sums. This proves
the inclusion of R_can into the right side of (18).

For the reverse inclusion one may use the already established
filtered-colimit closure of the canonical large class, which is
defined by finite Ext tests in claim 37. Thus (18) identifies the
actual set-generated large candidate with the large extension of
the finite endpoint pair; it is not only an abstract alternative
complete pair with the same finite core.

The extension settles large density at this endpoint. It does not
settle density, reflectivity, or finite core representability for
an arbitrary complete base pair, and gives no resolution of general
PIC.

## Canonical implications

The arbitrary-projective tensor detector is an independently reusable
Artin-algebra theorem, recorded as claim 40. Its sincerity condition is
equivalent to every right simple having injective dimension at least two.

For claim 37, the canonical minimal candidate now succeeds at
(C,V)=(mod A,proj A) for every self-injective Artin algebra. Equations
(13), (17), and (18) give finite completeness, the actual large right
class, and its density by finite right-class objects. This strengthens
the earlier endpoint detection result, including the nonacyclic case
and arbitrary projective terms.

General periodic ascent still requires a construction for arbitrary
complete base pairs. The self-injective endpoint result does not prove
resolving PIC for self-injective algebras or for general Artin algebras.
