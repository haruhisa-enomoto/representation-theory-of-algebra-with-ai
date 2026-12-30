# Mutation orbits and a Gorenstein-projective approximation obstruction

Date: 2026-10-21T01:40:24+09:00
Agent: /root/nakayama_extension and /root; integrated by /root

Status: proved/agent; not independently audited or owner-checked.
This does not resolve self-injective PIC or the all-Artin target.

The construction of the perpendicular category and the orbit formulas
below is by this agent. The proposal to intersect it with C and use parity
to obstruct contravariant finiteness of Gorenstein-projectives, and its
extension to arbitrary retained generator summands, are due to /root;
this note develops the proofs.

The inputs are the established good-mutation theorem, the exact
Grothendieck rank/parity theorem, and the unchanged-lattice consequence.
Their proofs are not independently audited here:

- [Good mutation and the deletion limit](2026-10-21-012105-good-mutation-and-deletion-limit.md)
- [Exact ranks and parity](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md)
- [Mutation hearts and exact K_0](2026-10-21-012105-mutation-hearts-and-grothendieck-lattices.md)

All modules are finite left modules. Every exact subcategory used below
has the inherited exact structure. No different exact structure on
mod A is introduced.

## Setting and main conclusion

Let A be a self-injective Artin algebra. Let (C,V) be a complete
hereditary cotorsion pair in mod A with basic core

    U = U' direct-sum W,

where W is indecomposable and nonprojective, and U' contains a basic
projective generator. In particular U' is also an ambient injective
cogenerator. The good-mutation theorem supplies

    0 -> W_n -> U_n' -> W_{n+1} -> 0,       U_n' in add U',

with W_0=W, each first map a minimal left add U'-approximation, and
strictly increasing contravariantly finite resolving categories C_n
whose cores are add(U' direct-sum W_n).

Put

    B = End_A(U')^op,
    Z = { X : Ext_A^{>0}(U',X)=0=Ext_A^{>0}(X,U') }.

**Main conclusion.** The inherited exact category Z is equivalent to
Gproj B, but Gproj B is not contravariantly finite in mod B.
More generally, for any basic summand R of U containing a projective
generator, contravariant finiteness of Gproj End_A(R)^op would force

    |R| = |U| modulo 2.

In particular every indecomposable nonprojective summand J of U satisfies

    Gproj End_A(P direct-sum J)^op is not contravariantly finite,

where P is the basic projective generator.

This is a necessary property of the endomorphism algebra of EVERY
one-summand complement of a hypothetical nonprojective good core over
self-injective A. In particular, contravariant finiteness of Gproj A
(which here is all of mod A) does not automatically transfer to this
endomorphism algebra under the hypothetical starting assumptions.
Proving such a transfer under precisely these assumptions would rule
out the hypothetical core. No transfer is established here.

## The inherited perpendicular category is Frobenius

The following argument only needs U' to be a selforthogonal
generator-cogenerator over an Artin algebra.

The subcategory Z is extension closed and summand closed and contains
add U'. For X in Z, choose a right add U'-approximation U_X' -> X.
It is surjective since U' is a generator. In

    0 -> K -> U_X' -> X -> 0,

the approximation property gives Ext_A^1(U',K)=0. Dimension shifting
gives the higher Ext_A^r(U',K)=0 and all Ext_A^r(K,U')=0. Thus K is in Z.
Consequently Z has enough projectives in add U'.

Dually, a left add U'-approximation X -> U'^X is monic since U'
is a cogenerator. Its cokernel belongs to Z, so Z has enough injectives
in add U'. Orthogonality makes all objects of add U' both projective
and injective in Z. Every projective or injective splits off the
corresponding approximation. Therefore

    Proj Z = Inj Z = add U'.

Write S_Z for the suspension of its stable category. For X,Y in Z,

    Ext_Z^r(X,Y) = Ext_A^r(X,Y),       r >= 1.                    (1)

For r=1 this holds because Z is extension closed. For higher r,
dimension shift along the projective sequences just constructed.
Their middle terms are in add U', and Ext_A^{>0}(U',Y)=0, so the
ambient and exact-category shifts agree.

## The equivalence with Gorenstein-projectives

Let

    F = Hom_A(U',-): mod A -> mod B.

Since U' is a generator, F is fully faithful. One direct way to see
this is to choose a basic projective generator P in add U'. A
B-linear map between F(X) and F(Y) restricts on the P-component to
a module map X -> Y under the Morita equivalence Hom_A(P,-).
Compatibility with all maps P -> U' then forces its value on every
map U' -> X. Thus it is induced by that unique module map.

The functor F restricts to an equivalence add U' -> proj B. It is
exact on Z because Ext_A^1(U',Z)=0.

For X in Z, splice the projective and injective sequences above into
a two-sided exact complex of objects of add U'. Both Hom_A(U',-)
and Hom_A(-,U') take this complex to exact complexes. Applying F
therefore gives a totally acyclic complex of finite projective
B-modules with F(X) as a cycle. Hence F(X) is Gorenstein-projective.

Conversely, let L be a cycle of a totally acyclic complex P^bullet
of finite projective B-modules. Lift it through add U' -> proj B to
a complex U^bullet of objects of add U'. The P-component of
P^bullet is exact; it identifies with Hom_A(P,U^bullet).
Since P is a projective generator, this implies that U^bullet is
exact as a complex of A-modules. Moreover,

    Hom_A(U',U^bullet) = P^bullet

is exact, and full faithfulness on add U' identifies

    Hom_A(U^bullet,U') = Hom_B(P^bullet,B),

which is exact by total acyclicity.

Every cycle X of U^bullet belongs to Z. The exactness after both
Hom functors first gives the two Ext^1 vanishings for successive
cycles. Higher vanishings follow by dimension shifting along the
two-sided complex, using selforthogonality of U'. Left exactness
of F identifies the corresponding cycle of P^bullet with F(X).
This proves essential surjectivity.

Thus there is an exact equivalence

    Z ~= Gproj B.                                               (2)

The equivalence is for inherited exact structures. In particular,
it does not imply that Z or Gproj B is contravariantly finite in
its ambient module category.

## Intersecting with the given complete pair

Set

    D = C intersect Z,       E = V intersect Z.

For X in Z, take a special C-precover

    0 -> V_X -> C_X -> X -> 0.

Here Ext_A^{>0}(C_X,U')=0 because C_X is in C and U' is in V,
while Ext_A^{>0}(U',V_X)=0 because U' is in C and V_X is in V.
The two orthogonality conditions on X and the long exact Ext
sequences now imply

    Ext_A^{>0}(U',C_X)=0,
    Ext_A^{>0}(V_X,U')=0.

Thus C_X belongs to D and V_X belongs to E. The original
approximation remains a D-precover for maps from D. This proves
that D is contravariantly finite in Z.

The dual special V-preenvelope

    0 -> X -> V^X -> C^X -> 0

also stays in Z, by the same long exact sequences. Consequently
(D,E) is a complete hereditary cotorsion pair in Z; equality of
ambient and intrinsic Ext in (1) verifies the orthogonality
identities. This assertion concerns the exact category Z, not
all of mod B after transport.

The exact projectives of D are precisely add U'. Indeed, for
X in D, a right add U'-approximation has kernel in Z by the
Frobenius construction and in C by resolving closure. Hence it
is a projective deflation inside D. Enough such deflations and
splitting characterize all projectives.

The exact injectives of D are precisely add U. For X in D,
take an old C-injective inflation

    0 -> X -> U_X -> Y -> 0,       U_X in add U, Y in C.

Both X and U_X belong to Z. Since Y is in C, it is already
left orthogonal to U'. The sequence gives
Ext_A^{>0}(U',Y)=0 by dimension shifting, so Y is in Z as well.
This provides enough injectives in add U. Their injectivity
follows from C-orthogonality, and splitting identifies the full
injective class. Therefore

    |Proj D| = |U'|,       |Inj D| = |U'|+1.                    (3)

Under (2), the image F(D) is a resolving subcategory of mod B.
It contains proj B and is extension closed. Right add U'
approximations show that it is closed under B-syzygies.
Extension closure, summand closure, and syzygy closure imply
closure under kernels of epimorphisms. Its exact injective
cogenerator is F(U), with |U'|+1 summands; full faithfulness
preserves indecomposability and nonisomorphism.

## Parity forces failure of Gorenstein-projective approximation

Suppose Gproj B were contravariantly finite in mod B. Since
F(D) is contravariantly finite in Gproj B, approximation
transitivity would make F(D) contravariantly finite in mod B.
Explicitly, compose a Gproj B-precover of an arbitrary module
with an F(D)-precover of its source.

The parity theorem for contravariantly finite resolving
subcategories would then give

    |F(U)| = s(B) modulo 2.

But s(B)=|U'| and |F(U)|=|U'|+1, contradicting (3).
Therefore

    Gproj End_A(U')^op is not contravariantly finite.             (4)

The same argument shows directly that F(D) is not
contravariantly finite in mod B, although it is contravariantly
finite inside Gproj B. This distinguishes the two approximation
conditions which a further proof would have to bridge.

## Arbitrary retained generator summands

The preceding perpendicular and intersection construction does not
need the omitted part of U to be indecomposable. Let R be any basic
direct summand of U containing a basic projective generator P, and put

    B_R = End_A(R)^op,
    Z_R = { X : Ext_A^{>0}(R,X)=0=Ext_A^{>0}(X,R) },
    D_R = C intersect Z_R.

Because A is self-injective, R is a generator-cogenerator; because
R is a summand of U, it is selforthogonal and U belongs to Z_R.
Replacing U' by R in the proofs above gives

    Z_R ~= Gproj B_R,
    D_R contravariantly finite in Z_R,
    Proj D_R = add R,
    Inj D_R = add U.

In particular the relative projective and injective counts are |R|
and |U|. If Gproj B_R were contravariantly finite in mod B_R,
transitivity and parity for the resolving image of D_R would imply

    |R| = |U| modulo 2.                                        (4a)

Thus every retained generator summand of odd codimension has an
endomorphism algebra with non-contravariantly-finite
Gorenstein-projectives.

There is a useful special choice distinct from deleting one summand.
Write U=P direct-sum J_1 direct-sum ... direct-sum J_h, with the J_i
indecomposable and nonprojective. The original pair's parity theorem
gives h even. If h>0, then for EVERY i the summand

    R_i = P direct-sum J_i

has |R_i|=s(A)+1 of opposite parity to |U|. Therefore

    Gproj End_A(P direct-sum J_i)^op is not
    contravariantly finite in its finite module category.       (4b)

This conclusion holds for every self-injective Artin algebra A;
it uses no algebraic-closure hypothesis. It is a necessary consequence
of a hypothetical good core with a nonprojective summand, not a proof
that such a core exists.

## The mutation chain is a suspension orbit

Every W_n belongs to Z, by selforthogonality of U' direct-sum W_n.
Its exchange sequence has middle term projective-injective in Z.
Consequently

    W_n ~= S_Z^n W

in the stable category of Z.

Put

    Q = End_A(W)/[add U'](W,W).

This is a nonzero local Artin ring: W is indecomposable and does
not belong to add U'. Suspension gives, for all n,

    End_A(W_n)/[add U'](W_n,W_n) ~= Q.                          (5)

More generally, for a,b >= 0 and r >= 1, (1) gives

    Ext_A^r(W_a,W_b)
      ~= Hom_stable Z(W,S_Z^(b+r-a) W).                        (6)

Hence

    Ext_A^r(W_a,W_b)=0       if b+r>a,
    Ext_A^(a-b)(W_a,W_b) ~= Q       if a>b.                    (7)

The first assertion uses positive selforthogonality of W.
Negative suspension degrees in (6) are not controlled by that
selforthogonality.

The stable Hom groups also satisfy

    Hom_stable Z(W_a,W_b)=0       for a<b,
    End_stable Z(W_a) ~= Q.

Thus the unchanged finite ring Q is exactly what suspension
predicts. It does not provide a finite set of possible modules.
The nonzero Ext group in (7) moves to higher degree when W_a
is compared with a fixed earlier object.

## A precise finite-stage homological growth invariant

For n >= m,

    injdim_(C_n) W_m = n-m.                                   (8)

The mutation theorem gives Omega(C_{j+1}) contained in C_j.
After n-m ambient syzygies, an object of C_n lies in C_m.
Since W_m is injective in C_m, dimension shifting gives the
upper bound in (8). Exact Ext in the resolving category C_n
agrees with ambient Ext, using ambient projective resolutions.
For n>m, the group

    Ext_A^(n-m)(W_n,W_m) ~= Q != 0

gives the matching lower bound. At n=m the assertion is the
known injectivity of W_m in C_m.

Every fixed W_m therefore has infinite intrinsic injective
dimension in the union of the C_n. This growth is compatible
with the unchanged exact Grothendieck lattice.

## What the two Hom sequences measure

Define a left B-module and a right B-module by

    M_n = Hom_A(U',W_n),
    N_n = Hom_A(W_n,U').

Applying the two Hom functors to the exchange gives

    0 -> M_n -> Hom_A(U',U_n') -> M_{n+1} -> 0,                (9)
    0 -> N_{n+1} -> Hom_A(U_n',U') -> N_n -> 0.                (10)

The middle modules are projective on their indicated sides.
The map onto N_n in (10) is a projective cover: its right
minimality is exactly the left minimality of the original
approximation under the dual equivalence on add U'.

The map U_n' -> W_{n+1} is also right minimal. Otherwise it
has a nonzero add U' summand on which it is zero. That summand
then splits off its kernel W_n, contrary to indecomposability
of W_n and W_n not belonging to add U'. It is already a right
add U'-approximation by Ext_A^1(U',W_n)=0. Thus the map onto
M_{n+1} in (9) is a projective cover as well.

Consequently

    N_{n+1} ~= Omega_(B^op) N_n,
    M_n ~= Omega_B M_{n+1}.                                   (11)

The two-sided construction in Z proves that these modules are
Gorenstein-projective on their respective sides. For the
right-hand statement one applies the same construction to
the selforthogonal generator-cogenerator D(U') over A^op.
Their positive selforthogonality follows either by the exact
equivalences or by dimension shifting along these totally
acyclic resolutions and the full faithfulness of the Hom
functors.

Thus the proposed finite-dimensional endomorphism algebra
control leads to a selforthogonal, nonperiodic
Gorenstein-projective syzygy orbit over one fixed Artin algebra.
Finite dimensionality of that algebra supplies finite
projective covers at every step; it supplies no uniform bound
on their multiplicities in this argument.

## Growth over algebraically closed fields

Assume in this paragraph that A is finite-dimensional over an
algebraically closed field k. Then

    dim_k W_n tends to infinity as n tends to infinity.         (12)

Here “tends to infinity” means that for each fixed d, only
finitely many n have dim_k W_n <= d.

Indeed Ext_A^1(W_n,W_n)=0, so W_n has an open orbit in its
module variety. Each such variety has finitely many
irreducible components, and two distinct open orbits cannot
be dense in the same component. Thus there are finitely many
rigid isomorphism classes of each fixed dimension, and finitely
many of bounded dimension. The W_n are pairwise nonisomorphic
by the mutation theorem, proving (12).

The geometric input and its usual argument are recorded in:

- Amiot–Oppermann, *The image of the derived category in the
  cluster category*, arXiv:1010.1129v1, local source
  `references/items/arxiv/1010.1129v1/source/arxiv-source.tex`,
  lines 491–496: Ext^1(M,M)=0 implies an open orbit, citing
  Voigt §3.5. Giving an algebra the grading concentrated in
  degree zero makes the stated setting apply.
- Dugas, *On periodicity in bounded projective resolutions*,
  [arXiv:1203.2408v1](https://arxiv.org/abs/1203.2408v1), local
  source `references/items/arxiv/1203.2408v1/source/arxiv-source.tex`,
  line 206: the finite-component/open-orbit argument; lines
  210–214 record Dade's corresponding bounded-dimension
  finiteness result. The argument above only needs open
  orbits and does not apply Dugas's periodicity theorem to B.

Since A and DA belong to add U', fixed integers a,b satisfy
A in add((U')^a) and DA in add((U')^b). Therefore

    dim W_n <= a dim Hom_A(U',W_n),
    dim W_n <= b dim Hom_A(W_n,U').

Both Hom dimensions consequently tend to infinity. Equation
(10) also forces the terms in the minimal projective
resolution of N_0 to have dimensions tending to infinity.
This is stronger than unboundedness but gives no rate.

The argument as constructed above has algebraically closed scope.
There is now an arbitrary-field extension, contributed by `/root/ar_boundary`
and integrated here by `/root`: the
[bounded-dimensional rigidity lemma](2026-10-21-013939-heart-growth-and-loewy-generation.md#bounded-dimensional-rigidity-is-finite-over-an-arbitrary-field)
gives finiteness of bounded-dimensional rigid isomorphism classes over
every field. Applying it to these same pairwise nonisomorphic W_n proves
(12), and therefore the two Hom-dimension conclusions, for every
finite-dimensional self-injective algebra over a field. This uses that
agent's construction as an input without independently auditing it.
No analogous arbitrary-Artin-base length-growth claim is asserted.

## What remains missing

The finite quotient ring (5), the fixed K_0 lattice, and the
constant finite core count can all remain unchanged while the
actual modules and the finite-stage injective dimensions grow.
The positive Hom pairing gives no boundedness conclusion for
these changing classes from its nondegeneracy alone.

The new concrete obstruction is (4): the complementary
endomorphism algebra must fail contravariant finiteness of
Gorenstein-projectives. Showing that this failure is impossible
for the complements arising from a good self-injective core
would prove self-injective PIC. No such assertion follows
here from the self-injectivity of A, the finite-dimensionality
of End_A(U'), or positive selforthogonality. The full
all-Artin counting target remains open.

## Canonical implications

The inherited perpendicular reduction constructs a complete hereditary
pair inside Gproj End_A(R)^op with projective count |R| and injective
count |U|. Parity therefore obstructs ambient Gorenstein-projective
approximation whenever the omitted core has odd cardinality. In
particular each nonprojective summand J of a self-injective good core
forces this failure for End_A(P direct-sum J)^op.
The mutation orbit also has constant stable endomorphism ring but
precisely increasing finite-stage injective dimensions; over any field
its module and Hom dimensions tend to infinity. These are obstructions
and structural descriptions, not a proof of the count.
